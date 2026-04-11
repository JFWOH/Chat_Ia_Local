"""
session_manager.py
------------------
Persistência de conversas em SQLite.

Cada "sessão" é uma conversa completa identificada por UUID.
As mensagens são armazenadas em ordem com role (user/assistant/system).

Schema:
  sessions  (id TEXT PK, title TEXT, model TEXT, created_at, updated_at)
  messages  (id INTEGER PK, session_id FK, role TEXT, content TEXT, created_at)
"""

import sqlite3
import uuid
from datetime import datetime
from typing import List, Dict, Optional, Tuple
from utils.logger import setup_logger

DB_PATH = "data/sessions.db"


class SessionManager:
    def __init__(self, db_path: str = DB_PATH):
        import os
        os.makedirs(os.path.dirname(db_path), exist_ok=True)
        self.db_path = db_path
        self.logger = setup_logger()
        self._current_session_id: Optional[str] = None
        self._setup_db()

    # ------------------------------------------------------------------ #
    #  Setup                                                               #
    # ------------------------------------------------------------------ #

    def _setup_db(self):
        """Cria tabelas se não existirem."""
        with self._conn() as conn:
            conn.executescript("""
                CREATE TABLE IF NOT EXISTS sessions (
                    id         TEXT PRIMARY KEY,
                    title      TEXT NOT NULL DEFAULT 'Nova conversa',
                    model      TEXT NOT NULL DEFAULT '',
                    created_at TEXT NOT NULL,
                    updated_at TEXT NOT NULL
                );

                CREATE TABLE IF NOT EXISTS messages (
                    id         INTEGER PRIMARY KEY AUTOINCREMENT,
                    session_id TEXT NOT NULL REFERENCES sessions(id) ON DELETE CASCADE,
                    role       TEXT NOT NULL,
                    content    TEXT NOT NULL,
                    created_at TEXT NOT NULL
                );

                CREATE INDEX IF NOT EXISTS idx_messages_session
                    ON messages(session_id);
            """)

    def _conn(self) -> sqlite3.Connection:
        conn = sqlite3.connect(self.db_path)
        conn.row_factory = sqlite3.Row
        conn.execute("PRAGMA foreign_keys = ON")
        return conn

    @staticmethod
    def _now() -> str:
        return datetime.now().isoformat(sep=" ", timespec="seconds")

    # ------------------------------------------------------------------ #
    #  Sessões                                                             #
    # ------------------------------------------------------------------ #

    def new_session(self, model: str = "", title: str = "Nova conversa") -> str:
        """Cria e ativa uma nova sessão. Retorna o ID."""
        session_id = str(uuid.uuid4())
        now = self._now()
        with self._conn() as conn:
            conn.execute(
                "INSERT INTO sessions (id, title, model, created_at, updated_at) "
                "VALUES (?, ?, ?, ?, ?)",
                (session_id, title, model, now, now),
            )
        self._current_session_id = session_id
        self.logger.info(f"Nova sessão criada: {session_id}")
        return session_id

    def activate_session(self, session_id: str):
        """Ativa uma sessão existente como atual."""
        self._current_session_id = session_id

    @property
    def current_session_id(self) -> Optional[str]:
        return self._current_session_id

    def list_sessions(self, limit: int = 50) -> List[Dict]:
        """Retorna sessões mais recentes primeiro."""
        with self._conn() as conn:
            rows = conn.execute(
                "SELECT id, title, model, created_at, updated_at "
                "FROM sessions ORDER BY updated_at DESC LIMIT ?",
                (limit,),
            ).fetchall()
        return [dict(r) for r in rows]

    def delete_session(self, session_id: str):
        """Remove sessão e suas mensagens (CASCADE)."""
        with self._conn() as conn:
            conn.execute("DELETE FROM sessions WHERE id = ?", (session_id,))
        if self._current_session_id == session_id:
            self._current_session_id = None
        self.logger.info(f"Sessão removida: {session_id}")

    def rename_session(self, session_id: str, new_title: str):
        """Renomeia uma sessão."""
        with self._conn() as conn:
            conn.execute(
                "UPDATE sessions SET title = ?, updated_at = ? WHERE id = ?",
                (new_title, self._now(), session_id),
            )

    def update_session_model(self, session_id: str, model: str):
        """Atualiza o modelo associado à sessão."""
        with self._conn() as conn:
            conn.execute(
                "UPDATE sessions SET model = ?, updated_at = ? WHERE id = ?",
                (model, self._now(), session_id),
            )

    # ------------------------------------------------------------------ #
    #  Título automático                                                   #
    # ------------------------------------------------------------------ #

    def auto_title(self, session_id: str):
        """
        Gera título automático a partir da primeira mensagem do usuário
        (primeiros 50 caracteres).
        """
        with self._conn() as conn:
            row = conn.execute(
                "SELECT content FROM messages "
                "WHERE session_id = ? AND role = 'user' "
                "ORDER BY id ASC LIMIT 1",
                (session_id,),
            ).fetchone()
        if row:
            title = row["content"][:50].strip()
            if len(row["content"]) > 50:
                title += "…"
            self.rename_session(session_id, title)

    # ------------------------------------------------------------------ #
    #  Mensagens                                                           #
    # ------------------------------------------------------------------ #

    def add_message(self, role: str, content: str, session_id: Optional[str] = None):
        """
        Salva uma mensagem na sessão informada (ou na atual).
        Atualiza updated_at da sessão.
        """
        sid = session_id or self._current_session_id
        if not sid:
            self.logger.warning("add_message chamado sem sessão ativa.")
            return
        now = self._now()
        with self._conn() as conn:
            conn.execute(
                "INSERT INTO messages (session_id, role, content, created_at) "
                "VALUES (?, ?, ?, ?)",
                (sid, role, content, now),
            )
            conn.execute(
                "UPDATE sessions SET updated_at = ? WHERE id = ?",
                (now, sid),
            )

    def get_messages(self, session_id: Optional[str] = None) -> List[Dict]:
        """
        Retorna todas as mensagens de uma sessão em ordem cronológica.
        Formato: [{"role": str, "content": str, "created_at": str}, ...]
        """
        sid = session_id or self._current_session_id
        if not sid:
            return []
        with self._conn() as conn:
            rows = conn.execute(
                "SELECT role, content, created_at FROM messages "
                "WHERE session_id = ? ORDER BY id ASC",
                (sid,),
            ).fetchall()
        return [dict(r) for r in rows]

    def get_history_for_llm(self, session_id: Optional[str] = None) -> List[Dict[str, str]]:
        """
        Retorna histórico no formato esperado pelo OllamaClient:
        [{"role": "user"|"assistant", "content": str}, ...]
        Exclui mensagens system.
        """
        messages = self.get_messages(session_id)
        return [
            {"role": m["role"], "content": m["content"]}
            for m in messages
            if m["role"] in ("user", "assistant")
        ]

    def clear_messages(self, session_id: Optional[str] = None):
        """Remove todas as mensagens de uma sessão (mantém a sessão)."""
        sid = session_id or self._current_session_id
        if sid:
            with self._conn() as conn:
                conn.execute(
                    "DELETE FROM messages WHERE session_id = ?", (sid,)
                )
