"""User persistence and lookup rules for authentication (Phase 3 US1)."""

from __future__ import annotations

import sqlite3
from pathlib import Path
from typing import Any, Dict, Optional


DEFAULT_DB_PATH = Path(__file__).resolve().parents[2] / "ai_secretary.db"


def _get_connection(db_path: Optional[str] = None) -> sqlite3.Connection:
    path = db_path or str(DEFAULT_DB_PATH)
    conn = sqlite3.connect(path)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys = ON;")
    return conn


def init_user_table(db_path: Optional[str] = None) -> None:
    with _get_connection(db_path) as conn:
        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS users (
              id INTEGER PRIMARY KEY AUTOINCREMENT,
              username TEXT NOT NULL UNIQUE,
              email TEXT NOT NULL UNIQUE,
              password_hash TEXT NOT NULL,
              created_at TEXT NOT NULL,
              updated_at TEXT NOT NULL
            );
            """
        )


def create_user(*, username: str, email: str, password_hash: str, timestamp: str, db_path: Optional[str] = None) -> Dict[str, Any]:
    with _get_connection(db_path) as conn:
        cursor = conn.execute(
            """
            INSERT INTO users (username, email, password_hash, created_at, updated_at)
            VALUES (?, ?, ?, ?, ?)
            """,
            (username, email, password_hash, timestamp, timestamp),
        )
        user_id = cursor.lastrowid

    return {
        "id": user_id,
        "username": username,
        "email": email,
    }


def find_user_by_email(email: str, db_path: Optional[str] = None) -> Optional[Dict[str, Any]]:
    with _get_connection(db_path) as conn:
        row = conn.execute(
            "SELECT id, username, email, password_hash, created_at, updated_at FROM users WHERE email = ?",
            (email,),
        ).fetchone()

    if not row:
        return None

    return dict(row)


def find_user_by_username(username: str, db_path: Optional[str] = None) -> Optional[Dict[str, Any]]:
    with _get_connection(db_path) as conn:
        row = conn.execute(
            "SELECT id, username, email, password_hash, created_at, updated_at FROM users WHERE username = ?",
            (username,),
        ).fetchone()

    if not row:
        return None

    return dict(row)

