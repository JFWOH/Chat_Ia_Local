import aiohttp
import json
import asyncio
from typing import AsyncGenerator, List, Dict, Optional
import logging
from utils.logger import setup_logger

try:
    import pynvml
    _PYNVML_AVAILABLE = True
except ImportError:
    _PYNVML_AVAILABLE = False


class OllamaClient:
    def __init__(self, model_name: str = "phi3-mini"):
        self.logger = setup_logger()
        self.base_url = "http://localhost:11434/api"
        self.model = model_name
        self.temperature = 0.7
        self.max_tokens = 2048
        # Histórico de conversa: lista de {"role": ..., "content": ...}
        self.history: List[Dict[str, str]] = []
        # ClientSession reutilizada — criada na primeira chamada
        self._session: Optional[aiohttp.ClientSession] = None
        self.setup_gpu_monitoring()

    def setup_gpu_monitoring(self):
        """Initialize GPU monitoring"""
        if not _PYNVML_AVAILABLE:
            self.has_gpu = False
            self.logger.warning("pynvml not available, GPU monitoring disabled")
            return
        try:
            pynvml.nvmlInit()
            self.has_gpu = True
        except Exception:
            self.has_gpu = False
            self.logger.warning("No NVIDIA GPU detected, falling back to CPU mode")

    def check_gpu_memory(self) -> bool:
        """Check if GPU has enough memory"""
        if not self.has_gpu:
            return False
        try:
            handle = pynvml.nvmlDeviceGetHandleByIndex(0)
            info = pynvml.nvmlDeviceGetMemoryInfo(handle)
            return info.free > 2 * 1024 * 1024 * 1024  # 2 GB
        except Exception:
            return False

    async def _get_session(self) -> aiohttp.ClientSession:
        """Retorna a ClientSession existente ou cria uma nova."""
        if self._session is None or self._session.closed:
            self._session = aiohttp.ClientSession()
        return self._session

    async def generate(self, prompt: str) -> AsyncGenerator[str, None]:
        """Generate response from Ollama with streaming, mantendo histórico."""
        if self.has_gpu and not self.check_gpu_memory():
            self.logger.warning("GPU memory low, falling back to CPU mode")

        # Adiciona mensagem do usuário ao histórico
        self.history.append({"role": "user", "content": prompt})

        # Constrói o prompt com histórico para o modelo
        full_prompt = self._build_prompt_with_history()

        payload = {
            "model": self.model,
            "prompt": full_prompt,
            "stream": True,
            "options": {
                "temperature": self.temperature,
                "num_predict": self.max_tokens,
            }
        }

        session = await self._get_session()
        full_response = ""
        try:
            async with session.post(f"{self.base_url}/generate", json=payload) as response:
                if response.status != 200:
                    raise Exception(f"Ollama API error: {response.status}")

                async for line in response.content:
                    if line:
                        try:
                            data = json.loads(line)
                            if "response" in data:
                                chunk = data["response"]
                                full_response += chunk
                                yield chunk
                        except json.JSONDecodeError:
                            continue

        except Exception as e:
            self.logger.error(f"Error in generate: {str(e)}")
            # Remove a mensagem do usuário do histórico em caso de falha
            if self.history and self.history[-1]["role"] == "user":
                self.history.pop()
            yield f"Error: {str(e)}"
            return

        # Armazena resposta do assistente no histórico
        if full_response:
            self.history.append({"role": "assistant", "content": full_response})

    def _build_prompt_with_history(self) -> str:
        """Constrói o prompt concatenando o histórico de conversa."""
        parts = []
        for msg in self.history:
            role = "User" if msg["role"] == "user" else "Assistant"
            parts.append(f"{role}: {msg['content']}")
        parts.append("Assistant:")
        return "\n".join(parts)

    def clear_history(self):
        """Limpa o histórico de conversa."""
        self.history.clear()

    def set_temperature(self, temp: float):
        """Set model temperature"""
        self.temperature = max(0.1, min(1.0, temp))

    def set_model(self, model_name: str):
        """Set model name"""
        self.model = model_name

    async def close(self):
        """Fecha a ClientSession."""
        if self._session and not self._session.closed:
            await self._session.close()
