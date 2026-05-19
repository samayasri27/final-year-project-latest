import sqlite3
import json
import os
from pathlib import Path
from datetime import datetime
from typing import Any, List, Dict, Optional

class SharedMemoryLayer:
    """
    A unified shared memory layer using SQL (SQLite) and a Vector layer structure.
    This replaces the simple file-based memory for multi-agent collaboration.
    """

    def __init__(self, workspace: Path):
        self.workspace = workspace
        self.db_path = workspace / "memory" / "shared_memory.db"
        self.db_path.parent.mkdir(parents=True, exist_ok=True)
        self._init_db()
        self._init_vector_db()

    def _init_db(self):
        """Initialize SQL tables for structured memory."""
        with sqlite3.connect(self.db_path) as conn:
            conn.execute("""
                CREATE TABLE IF NOT EXISTS memory_entries (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    agent_id TEXT,
                    role TEXT,
                    content TEXT,
                    metadata TEXT,
                    timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
                )
            """)
            conn.execute("""
                CREATE TABLE IF NOT EXISTS global_facts (
                    key TEXT PRIMARY KEY,
                    value TEXT,
                    last_updated DATETIME DEFAULT CURRENT_TIMESTAMP
                )
            """)

    def _init_vector_db(self):
        """
        Placeholder for ChromaDB/pgvector initialization.
        Actual vector ops would go here.
        """
        try:
            import chromadb
            from chromadb.config import Settings
            self.vector_client = chromadb.PersistentClient(path=str(self.workspace / "memory" / "vector_db"))
            self.collection = self.vector_client.get_or_create_collection(name="agent_memory")
            self.has_vector = True
        except ImportError:
            self.has_vector = False
            print("ChromaDB not installed. Vector memory will be disabled.")

    def add_entry(self, agent_id: str, role: str, content: str, metadata: Dict = None):
        """Add a memory entry to both SQL and Vector layers."""
        # SQL layer
        with sqlite3.connect(self.db_path) as conn:
            conn.execute(
                "INSERT INTO memory_entries (agent_id, role, content, metadata) VALUES (?, ?, ?, ?)",
                (agent_id, role, content, json.dumps(metadata or {}))
            )
        
        # Vector layer
        if self.has_vector and content:
            self.collection.add(
                documents=[content],
                metadatas=[metadata or {}],
                ids=[f"{agent_id}_{datetime.now().timestamp()}"]
            )

    def search(self, query: str, limit: int = 5) -> List[Dict]:
        """Search memory using vector similarity (if available) or SQL fallback."""
        if self.has_vector:
            results = self.collection.query(query_texts=[query], n_results=limit)
            return [{"content": d, "metadata": m} for d, m in zip(results['documents'][0], results['metadatas'][0])]
        
        # Fallback to SQL keyword search
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.execute(
                "SELECT content, metadata FROM memory_entries WHERE content LIKE ? ORDER BY timestamp DESC LIMIT ?",
                (f"%{query}%", limit)
            )
            return [{"content": row[0], "metadata": json.loads(row[1])} for row in cursor.fetchall()]

    def set_fact(self, key: str, value: str):
        """Set a global fact shared across all agents."""
        with sqlite3.connect(self.db_path) as conn:
            conn.execute(
                "INSERT OR REPLACE INTO global_facts (key, value, last_updated) VALUES (?, ?, CURRENT_TIMESTAMP)",
                (key, value)
            )

    def get_fact(self, key: str) -> Optional[str]:
        """Get a global fact."""
        with sqlite3.connect(self.db_path) as conn:
            row = conn.execute("SELECT value FROM global_facts WHERE key = ?", (key,)).fetchone()
            return row[0] if row else None
