import customtkinter as ctk
import asyncio
import threading
from typing import Optional
import logging
from datetime import datetime

from backend.ollama_client import OllamaClient
from backend.semantic_cache import SemanticCache
from backend.voice_handler import VoiceHandler
from gui.chat_window import ChatWindow
from utils.config import Config
from utils.logger import setup_logger


class ChatApplication:
    def __init__(self):
        self.setup_logging()
        self.config = Config()
        self.setup_theme()

        self.ollama_client = OllamaClient(model_name="phi3-mini")
        self.semantic_cache = SemanticCache()
        self.voice_handler = VoiceHandler()

        self.root = ctk.CTk()
        self.root.title("Local Chat IA")
        self.root.geometry("1200x800")
        self.root.protocol("WM_DELETE_WINDOW", self._on_close)

        self.chat_window = ChatWindow(self.root, self)
        self.setup_performance_monitoring()

    def setup_logging(self):
        self.logger = setup_logger()

    def setup_theme(self):
        ctk.set_appearance_mode(self.config.get_theme())
        ctk.set_default_color_theme("blue")

    def setup_performance_monitoring(self):
        self.performance_mode = self.config.get_performance_mode()
        self.rate_limiter = RateLimiter(max_requests=5, time_window=60)

    def run(self):
        self.root.mainloop()

    def _on_close(self):
        """Libera recursos antes de fechar."""
        self.semantic_cache.close()
        # Fecha a ClientSession do aiohttp numa thread com event loop próprio
        loop = asyncio.new_event_loop()
        loop.run_until_complete(self.ollama_client.close())
        loop.close()
        self.root.destroy()


class RateLimiter:
    def __init__(self, max_requests: int, time_window: int):
        self.max_requests = max_requests
        self.time_window = time_window
        self.requests = []
        self._lock = threading.Lock()

    def check(self) -> bool:
        """Check if request is within rate limits (thread-safe)."""
        with self._lock:
            now = datetime.now()
            self.requests = [
                req for req in self.requests
                if (now - req).total_seconds() < self.time_window
            ]
            if len(self.requests) >= self.max_requests:
                return False
            self.requests.append(now)
            return True


if __name__ == "__main__":
    app = ChatApplication()
    app.run()
