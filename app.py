import threading
from datetime import datetime
from typing import Optional

import customtkinter as ctk
from tkinter import filedialog, messagebox
from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas

from backend.ollama_client import OllamaClient
from backend.semantic_cache import SemanticCache
from backend.voice_handler import VoiceHandler
from backend.model_manager import ModelManager
from backend.session_manager import SessionManager
from gui.chat_window import ChatWindow
from utils.config import Config
from utils.logger import setup_logger


class ChatApplication:
    def __init__(self):
        self.logger = setup_logger()
        self.config = Config()
        self._setup_theme()

        # ── Backend ───────────────────────────────────────────────────
        self.model_manager = ModelManager()
        self.session_manager = SessionManager()
        self.ollama_client = OllamaClient(model_name=self.config.get_model())
        self.semantic_cache = SemanticCache()
        self.voice_handler = VoiceHandler()
        self.rate_limiter = RateLimiter(max_requests=10, time_window=60)

        # Inicia nova sessão ao abrir o app
        self.session_manager.new_session(model=self.config.get_model())

        # ── GUI ───────────────────────────────────────────────────────
        self.root = ctk.CTk()
        self.root.title("Local Chat IA")
        self.root.geometry("1200x800")
        self.root.protocol("WM_DELETE_WINDOW", self._on_close)

        self.chat_window = ChatWindow(self.root, self)

        # Carrega modelos instalados em background após a UI estar pronta
        self.root.after(500, self._load_installed_models)

    # ------------------------------------------------------------------ #
    #  Setup                                                               #
    # ------------------------------------------------------------------ #

    def _setup_theme(self):
        ctk.set_appearance_mode(self.config.get_theme())
        ctk.set_default_color_theme("blue")

    def _load_installed_models(self):
        """Consulta Ollama em thread separada e atualiza o dropdown."""
        def _worker():
            models = self.model_manager.fetch_installed_models()
            if models:
                self.root.after(0, lambda: self.chat_window.update_model_dropdown(models))

        threading.Thread(target=_worker, daemon=True).start()

    # ------------------------------------------------------------------ #
    #  App lifecycle                                                       #
    # ------------------------------------------------------------------ #

    def run(self):
        self.root.mainloop()

    def _on_close(self):
        """Encerra o app de forma limpa."""
        self.ollama_client.close()
        self.root.destroy()

    # ------------------------------------------------------------------ #
    #  Model                                                               #
    # ------------------------------------------------------------------ #

    def change_model(self, model_name: str):
        """Troca de modelo: atualiza cliente, config e sessão."""
        try:
            self.ollama_client.set_model(model_name)   # já limpa histórico
            self.config.set_model(model_name)
            self.session_manager.update_session_model(
                self.session_manager.current_session_id, model_name
            )
            self.logger.info(f"Modelo alterado para: {model_name}")
        except Exception as e:
            self.logger.error(f"Erro ao trocar modelo: {e}")

    def get_available_models(self) -> list:
        """Retorna modelos instalados (ou fallback para lista da config)."""
        installed = self.model_manager.get_installed()
        if installed:
            return installed
        return [
            "phi3-mini:latest",
            "phi3:latest",
            "qwen2.5:latest",
            "deepseek-coder:6.7b-instruct-q4_K_M",
            "qwen3:30b-a3b",
        ]

    # ------------------------------------------------------------------ #
    #  Session                                                             #
    # ------------------------------------------------------------------ #

    def new_conversation(self):
        """Inicia nova conversa: nova sessão + limpa histórico do LLM."""
        self.ollama_client.clear_history()
        session_id = self.session_manager.new_session(
            model=self.config.get_model()
        )
        self.logger.info(f"Nova conversa iniciada: {session_id}")

    def save_message(self, role: str, content: str):
        """Salva mensagem na sessão ativa e gera título automático."""
        self.session_manager.add_message(role, content)
        # Gera título com base na primeira mensagem do usuário
        if role == "user":
            msgs = self.session_manager.get_messages()
            if len([m for m in msgs if m["role"] == "user"]) == 1:
                self.session_manager.auto_title(
                    self.session_manager.current_session_id
                )

    # ------------------------------------------------------------------ #
    #  Generation entry point (chamado por ChatWindow)                    #
    # ------------------------------------------------------------------ #

    def generate_response(self, message: str):
        self.chat_window.generate_response(message)

    # ------------------------------------------------------------------ #
    #  PDF export                                                          #
    # ------------------------------------------------------------------ #

    def export_chat_to_pdf(self):
        file_path = filedialog.asksaveasfilename(
            defaultextension=".pdf",
            filetypes=[("PDF files", "*.pdf")],
            title="Salvar relatório do chat como PDF",
        )
        if not file_path:
            return

        chat_text = self.chat_window.chat_display.get("1.0", "end-1c")

        try:
            c = canvas.Canvas(file_path, pagesize=letter)
            width, height = letter
            margin = 40
            y = height - margin
            for line in chat_text.split("\n"):
                c.drawString(margin, y, line)
                y -= 14
                if y < margin:
                    c.showPage()
                    y = height - margin
            c.save()
            messagebox.showinfo("Sucesso", f"Relatório salvo em:\n{file_path}")
        except Exception as e:
            messagebox.showerror("Erro", f"Erro ao gerar PDF: {e}")


# ------------------------------------------------------------------ #
#  RateLimiter                                                         #
# ------------------------------------------------------------------ #

class RateLimiter:
    def __init__(self, max_requests: int, time_window: int):
        self.max_requests = max_requests
        self.time_window = time_window
        self.requests = []
        self._lock = threading.Lock()

    def check(self) -> bool:
        with self._lock:
            now = datetime.now()
            self.requests = [
                r for r in self.requests
                if (now - r).total_seconds() < self.time_window
            ]
            if len(self.requests) >= self.max_requests:
                return False
            self.requests.append(now)
            return True


# ------------------------------------------------------------------ #
#  Entry point                                                         #
# ------------------------------------------------------------------ #

if __name__ == "__main__":
    app = ChatApplication()
    app.run()
