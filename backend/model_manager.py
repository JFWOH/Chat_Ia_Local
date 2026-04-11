"""
model_manager.py
----------------
Gerencia modelos disponíveis no Ollama:
  - Catálogo de perfis conhecidos (context window, VRAM, capacidades)
  - Consulta a lista de modelos instalados via API
  - Seleção automática baseada em VRAM livre
  - Recomendações por tipo de tarefa
"""

import json
import requests
from typing import List, Dict, Optional, Any
from dataclasses import dataclass, field
from utils.logger import setup_logger


# ------------------------------------------------------------------ #
#  Perfis de modelos conhecidos                                        #
# ------------------------------------------------------------------ #

@dataclass
class ModelProfile:
    name: str                          # Nome exato no Ollama (ex: "qwen2.5:latest")
    display_name: str                  # Nome legível na UI
    vram_gb: float                     # VRAM mínima recomendada em GB
    context_window: int                # Tamanho máximo de contexto em tokens
    best_temperature: float            # Temperatura recomendada
    capabilities: List[str]            # Ex: ["chat", "code", "reasoning"]
    description: str = ""              # Descrição curta para a UI
    is_moe: bool = False               # Mixture-of-Experts?
    active_params_b: Optional[float] = None  # Parâmetros ativos (MoE)


KNOWN_PROFILES: List[ModelProfile] = [
    ModelProfile(
        name="phi3-mini:latest",
        display_name="Phi3 Mini",
        vram_gb=2.0,
        context_window=4096,
        best_temperature=0.7,
        capabilities=["chat", "reasoning"],
        description="Modelo ultra-leve, ideal para hardware limitado.",
    ),
    ModelProfile(
        name="phi3:latest",
        display_name="Phi3",
        vram_gb=2.2,
        context_window=4096,
        best_temperature=0.7,
        capabilities=["chat", "reasoning"],
        description="Versão completa do Phi3, bom equilíbrio velocidade/qualidade.",
    ),
    ModelProfile(
        name="qwen2.5:latest",
        display_name="Qwen 2.5 7B",
        vram_gb=5.0,
        context_window=32768,
        best_temperature=0.7,
        capabilities=["chat", "code", "reasoning", "multilingual"],
        description="Uso geral, excelente em múltiplos idiomas e código.",
    ),
    ModelProfile(
        name="qwen2.5:3b",
        display_name="Qwen 2.5 3B",
        vram_gb=2.5,
        context_window=32768,
        best_temperature=0.7,
        capabilities=["chat", "multilingual"],
        description="Versão leve do Qwen 2.5, rápido com boa qualidade.",
    ),
    ModelProfile(
        name="qwen3:latest",
        display_name="Qwen 3",
        vram_gb=5.0,
        context_window=32768,
        best_temperature=0.6,
        capabilities=["chat", "code", "reasoning", "multilingual"],
        description="Geração mais recente Qwen, alta qualidade.",
    ),
    ModelProfile(
        name="qwen3:30b-a3b",
        display_name="Qwen 3 MoE 30B-A3B",
        vram_gb=4.0,
        context_window=32768,
        best_temperature=0.6,
        capabilities=["chat", "code", "reasoning", "multilingual", "math"],
        description="MoE: 30B parâmetros totais, apenas 3B ativos. Qualidade de modelo grande com velocidade de modelo pequeno.",
        is_moe=True,
        active_params_b=3.0,
    ),
    ModelProfile(
        name="deepseek-coder:6.7b-instruct-q4_K_M",
        display_name="DeepSeek Coder 6.7B",
        vram_gb=4.5,
        context_window=16384,
        best_temperature=0.3,
        capabilities=["code"],
        description="Especialista em código — melhor escolha para programação.",
    ),
]

# Mapa nome → perfil para acesso rápido
_PROFILE_MAP: Dict[str, ModelProfile] = {p.name: p for p in KNOWN_PROFILES}


# ------------------------------------------------------------------ #
#  ModelManager                                                        #
# ------------------------------------------------------------------ #

class ModelManager:
    def __init__(self, base_url: str = "http://localhost:11434"):
        self.logger = setup_logger()
        self.base_url = base_url
        self._installed: List[str] = []   # Nomes dos modelos instalados

    # ---------------------------------------------------------------- #
    #  Consulta ao Ollama                                               #
    # ---------------------------------------------------------------- #

    def fetch_installed_models(self) -> List[str]:
        """
        Consulta /api/tags e retorna lista de nomes de modelos instalados.
        Síncrono — deve ser chamado de uma thread de background.
        """
        try:
            resp = requests.get(f"{self.base_url}/api/tags", timeout=5)
            if resp.status_code == 200:
                data = resp.json()
                self._installed = [m["name"] for m in data.get("models", [])]
                self.logger.info(f"Modelos instalados: {self._installed}")
            else:
                self.logger.warning(
                    f"Não foi possível listar modelos: HTTP {resp.status_code}"
                )
        except Exception as e:
            self.logger.error(f"Erro ao consultar modelos Ollama: {e}")

        return self._installed

    def get_installed(self) -> List[str]:
        """Retorna a lista cacheada de modelos instalados."""
        return list(self._installed)

    # ---------------------------------------------------------------- #
    #  Perfis                                                           #
    # ---------------------------------------------------------------- #

    def get_profile(self, model_name: str) -> Optional[ModelProfile]:
        """Retorna o perfil conhecido para o modelo, ou None se desconhecido."""
        return _PROFILE_MAP.get(model_name)

    def get_display_name(self, model_name: str) -> str:
        """Retorna nome legível; usa o nome bruto se desconhecido."""
        profile = self.get_profile(model_name)
        return profile.display_name if profile else model_name

    def get_all_profiles(self) -> List[ModelProfile]:
        """Retorna todos os perfis conhecidos."""
        return list(KNOWN_PROFILES)

    def get_installed_profiles(self) -> List[ModelProfile]:
        """Retorna perfis apenas dos modelos instalados."""
        return [
            _PROFILE_MAP[name]
            for name in self._installed
            if name in _PROFILE_MAP
        ]

    # ---------------------------------------------------------------- #
    #  Seleção automática por VRAM                                      #
    # ---------------------------------------------------------------- #

    def recommend_model(self, vram_free_gb: float) -> Optional[str]:
        """
        Recomenda o melhor modelo instalado que caiba na VRAM disponível.
        Ordena por VRAM decrescente (prefere o mais capaz que ainda cabe).
        """
        candidates = [
            p for p in self.get_installed_profiles()
            if p.vram_gb <= vram_free_gb
        ]
        if not candidates:
            # Fallback: menor VRAM de todos os instalados
            all_installed = self.get_installed_profiles()
            if all_installed:
                return min(all_installed, key=lambda p: p.vram_gb).name
            return None

        best = max(candidates, key=lambda p: p.vram_gb)
        return best.name

    def models_for_task(self, task: str) -> List[str]:
        """
        Retorna modelos instalados com suporte à tarefa informada.
        Tasks válidas: 'chat', 'code', 'reasoning', 'multilingual', 'math'
        """
        return [
            p.name
            for p in self.get_installed_profiles()
            if task in p.capabilities
        ]

    # ---------------------------------------------------------------- #
    #  UI helpers                                                       #
    # ---------------------------------------------------------------- #

    def build_dropdown_options(self) -> List[str]:
        """
        Retorna lista de nomes de modelos para o dropdown da UI.
        Prioriza modelos com perfil conhecido; adiciona desconhecidos ao final.
        """
        with_profile = [
            name for name in self._installed if name in _PROFILE_MAP
        ]
        without_profile = [
            name for name in self._installed if name not in _PROFILE_MAP
        ]
        return with_profile + without_profile

    def profile_summary(self, model_name: str) -> str:
        """Retorna string de resumo para tooltip/status da UI."""
        p = self.get_profile(model_name)
        if not p:
            return model_name
        moe = f" | MoE {p.active_params_b}B ativos" if p.is_moe else ""
        caps = ", ".join(p.capabilities)
        return (
            f"{p.display_name} — {p.vram_gb}GB VRAM | "
            f"ctx {p.context_window // 1024}K{moe} | {caps}"
        )
