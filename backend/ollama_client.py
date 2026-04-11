"""
ollama_client.py
----------------
Cliente HTTP síncrono para a API Ollama.
Usa `requests` com streaming — sem asyncio, sem event loop, sem aiohttp.
Compatível com threading simples no Windows + Tkinter.
"""

import json
import traceback
import requests
from typing import Generator, List, Dict, Optional
import pynvml
from utils.logger import setup_logger


class OllamaClient:
    def __init__(self, model_name: str = "phi3-mini:latest"):
        self.logger = setup_logger()
        self.base_url = "http://localhost:11434/api"
        self.model = model_name
        self.temperature = 0.7
        self.max_tokens = 2048
        self.system_prompt: Optional[str] = None
        self.history: List[Dict[str, str]] = []
        self.setup_gpu_monitoring()

    # ------------------------------------------------------------------ #
    #  GPU                                                                 #
    # ------------------------------------------------------------------ #

    def setup_gpu_monitoring(self):
        try:
            pynvml.nvmlInit()
            self.has_gpu = True
        except Exception as e:
            self.has_gpu = False
            self.logger.warning(f"GPU monitoring disabled: {e}")

    def check_gpu_memory(self) -> bool:
        if not self.has_gpu:
            return False
        try:
            handle = pynvml.nvmlDeviceGetHandleByIndex(0)
            info = pynvml.nvmlDeviceGetMemoryInfo(handle)
            return info.free > 2 * 1024 * 1024 * 1024
        except Exception:
            return False

    def get_gpu_vram_free_gb(self) -> float:
        if not self.has_gpu:
            return 0.0
        try:
            handle = pynvml.nvmlDeviceGetHandleByIndex(0)
            info = pynvml.nvmlDeviceGetMemoryInfo(handle)
            return info.free / (1024 ** 3)
        except Exception:
            return 0.0

    # ------------------------------------------------------------------ #
    #  History                                                             #
    # ------------------------------------------------------------------ #

    def _build_prompt(self, user_message: str) -> str:
        parts: List[str] = []
        if self.system_prompt:
            parts.append(f"System: {self.system_prompt}\n")
        for turn in self.history:
            role = "User" if turn["role"] == "user" else "Assistant"
            parts.append(f"{role}: {turn['content']}")
        parts.append(f"User: {user_message}")
        parts.append("Assistant:")
        return "\n".join(parts)

    def add_to_history(self, role: str, content: str):
        self.history.append({"role": role, "content": content})

    def clear_history(self):
        self.history = []

    def set_system_prompt(self, prompt: Optional[str]):
        self.system_prompt = prompt

    def load_history(self, history: List[Dict[str, str]]):
        self.history = list(history)

    # ------------------------------------------------------------------ #
    #  Core generation — síncrono, sem asyncio                            #
    # ------------------------------------------------------------------ #

    def generate(self, prompt: str) -> Generator[str, None, None]:
        """
        Gera resposta em streaming via requests síncrono.
        Deve ser chamado de uma thread de background (não a thread da UI).
        Yields: chunks de texto conforme chegam.
        """
        if self.has_gpu and not self.check_gpu_memory():
            self.logger.warning("GPU memory low — consider a lighter model.")

        full_prompt = self._build_prompt(prompt)
        payload = {
            "model": self.model,
            "prompt": full_prompt,
            "stream": True,
            "options": {
                "temperature": self.temperature,
                "num_predict": self.max_tokens,
                "repeat_penalty": 1.1,
                "top_k": 40,
                "top_p": 0.9,
            },
        }

        full_response = ""

        try:
            with requests.post(
                f"{self.base_url}/generate",
                json=payload,
                stream=True,
                timeout=120,
            ) as response:
                if response.status_code != 200:
                    error_body = response.text
                    self.logger.error(f"Ollama {response.status_code}: {error_body}")
                    yield f"⚠️ Erro na API Ollama ({response.status_code}). Verifique se o modelo '{self.model}' está disponível."
                    return

                for line in response.iter_lines():
                    if line:
                        try:
                            data = json.loads(line)
                            chunk = data.get("response", "")
                            if chunk:
                                full_response += chunk
                                yield chunk
                        except json.JSONDecodeError:
                            continue

        except requests.ConnectionError:
            msg = "⚠️ Não foi possível conectar ao Ollama. Verifique se o serviço está rodando."
            self.logger.error(msg)
            yield msg
            return

        except Exception as e:
            tb = traceback.format_exc()
            self.logger.error(f"Error in generate: {e}\n{tb}")
            print(f"\n{'='*60}\nDEBUG TRACEBACK:\n{tb}\n{'='*60}\n")
            yield f"⚠️ Erro inesperado: {e}"
            return

        if full_response:
            self.add_to_history("user", prompt)
            self.add_to_history("assistant", full_response)

    # ------------------------------------------------------------------ #
    #  Config                                                              #
    # ------------------------------------------------------------------ #

    def set_temperature(self, temp: float):
        self.temperature = max(0.1, min(1.0, temp))

    def set_model(self, model_name: str):
        if model_name != self.model:
            self.model = model_name
            self.clear_history()
            self.logger.info(f"Model switched to {model_name} — history cleared.")

    def close(self):
        """No-op — mantido para compatibilidade de interface."""
        pass
