import sqlite3
from sentence_transformers import SentenceTransformer
import numpy as np
from typing import Optional
from utils.logger import setup_logger
import os

# Limite de entradas no cache para evitar crescimento unbounded
CACHE_MAX_ENTRIES = 500


class SemanticCache:
    def __init__(self, db_path: str = "cache/chat_cache.db", similarity_threshold: float = 0.85):
        os.makedirs(os.path.dirname(db_path), exist_ok=True)
        self.logger = setup_logger()
        self.similarity_threshold = similarity_threshold
        self.db_path = db_path
        self.model = SentenceTransformer('all-MiniLM-L6-v2')
        # Conexão persistente — evita overhead de abrir/fechar por operação
        self._conn = sqlite3.connect(self.db_path, check_same_thread=False)
        self.setup_database()

    def setup_database(self):
        """Initialize SQLite database and create tables"""
        try:
            cursor = self._conn.cursor()
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS cache (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    prompt TEXT NOT NULL,
                    response TEXT NOT NULL,
                    embedding BLOB NOT NULL,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                )
            ''')
            self._conn.commit()
        except Exception as e:
            self.logger.error(f"Error setting up database: {str(e)}")

    def get_embedding(self, text: str) -> np.ndarray:
        """Generate embedding for text"""
        return self.model.encode(text)

    def cosine_similarity(self, a: np.ndarray, b: np.ndarray) -> float:
        """Calculate cosine similarity between two embeddings"""
        norm_a = np.linalg.norm(a)
        norm_b = np.linalg.norm(b)
        if norm_a == 0 or norm_b == 0:
            return 0.0
        return float(np.dot(a, b) / (norm_a * norm_b))

    def get(self, prompt: str) -> Optional[str]:
        """Get cached response if similar prompt exists"""
        try:
            prompt_embedding = self.get_embedding(prompt)
            cursor = self._conn.cursor()
            # Carrega apenas embeddings e respostas — não prompts completos
            cursor.execute("SELECT response, embedding FROM cache")
            results = cursor.fetchall()

            best_similarity = 0.0
            best_response = None
            for response, cached_embedding_bytes in results:
                cached_embedding = np.frombuffer(cached_embedding_bytes, dtype=np.float32)
                similarity = self.cosine_similarity(prompt_embedding, cached_embedding)
                if similarity > best_similarity:
                    best_similarity = similarity
                    best_response = response

            if best_similarity >= self.similarity_threshold:
                self.logger.info(f"Cache hit with similarity {best_similarity:.2f}")
                return best_response

            return None

        except Exception as e:
            self.logger.error(f"Error retrieving from cache: {str(e)}")
            return None

    def add(self, prompt: str, response: str, embedding: Optional[np.ndarray] = None):
        """Add new prompt-response pair to cache.

        Aceita embedding pré-computado para evitar recalcular quando já foi
        gerado em get().
        """
        try:
            if embedding is None:
                embedding = self.get_embedding(prompt)

            cursor = self._conn.cursor()
            cursor.execute(
                "INSERT INTO cache (prompt, response, embedding) VALUES (?, ?, ?)",
                (prompt, response, embedding.tobytes())
            )
            self._conn.commit()
            self._evict_if_needed(cursor)
        except Exception as e:
            self.logger.error(f"Error adding to cache: {str(e)}")

    def _evict_if_needed(self, cursor):
        """Remove entradas mais antigas quando o cache passa do limite."""
        try:
            cursor.execute("SELECT COUNT(*) FROM cache")
            count = cursor.fetchone()[0]
            if count > CACHE_MAX_ENTRIES:
                excess = count - CACHE_MAX_ENTRIES
                cursor.execute(
                    "DELETE FROM cache WHERE id IN "
                    "(SELECT id FROM cache ORDER BY created_at ASC LIMIT ?)",
                    (excess,)
                )
                self._conn.commit()
        except Exception as e:
            self.logger.error(f"Error during cache eviction: {str(e)}")

    def clear(self):
        """Clear all cached entries"""
        try:
            cursor = self._conn.cursor()
            cursor.execute("DELETE FROM cache")
            self._conn.commit()
        except Exception as e:
            self.logger.error(f"Error clearing cache: {str(e)}")

    def close(self):
        """Fechar conexão com o banco."""
        try:
            self._conn.close()
        except Exception:
            pass
