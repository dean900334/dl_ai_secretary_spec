"""TodoItem persistence for Phase 4 US2."""

from __future__ import annotations

import sqlite3
from pathlib import Path
from typing import Any, Dict, List, Optional


DEFAULT_DB_PATH = Path(__file__).resolve().parents[2] / "ai_secretary.db"


def _get_connection(db_path: Optional[str] = None) -> sqlite3.Connection:
    path = db_path or str(DEFAULT_DB_PATH)
    conn = sqlite3.connect(path)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys = ON;")
    return conn


def init_todo_table(db_path: Optional[str] = None) -> None:
    with _get_connection(db_path) as conn:
        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS todo_items (
              id INTEGER PRIMARY KEY AUTOINCREMENT,
              user_id INTEGER NOT NULL,
              title TEXT NOT NULL,
              description TEXT,
              is_completed INTEGER NOT NULL DEFAULT 0,
              due_date TEXT,
              created_at TEXT NOT NULL,
              updated_at TEXT NOT NULL,
              FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
            );
            """
        )
        conn.execute("CREATE INDEX IF NOT EXISTS idx_todo_items_user_id ON todo_items(user_id);")
        conn.execute(
            "CREATE INDEX IF NOT EXISTS idx_todo_items_user_completed ON todo_items(user_id, is_completed);"
        )


def create_todo_item(
    *,
    user_id: int,
    title: str,
    description: Optional[str],
    is_completed: int,
    due_date: Optional[str],
    timestamp: str,
    db_path: Optional[str] = None,
) -> Dict[str, Any]:
    with _get_connection(db_path) as conn:
        cursor = conn.execute(
            """
            INSERT INTO todo_items (user_id, title, description, is_completed, due_date, created_at, updated_at)
            VALUES (?, ?, ?, ?, ?, ?, ?)
            """,
            (user_id, title, description, is_completed, due_date, timestamp, timestamp),
        )
        todo_id = int(cursor.lastrowid)

    return get_todo_item_by_id(user_id=user_id, todo_id=todo_id, db_path=db_path)  # type: ignore[return-value]


def list_todo_items(*, user_id: int, db_path: Optional[str] = None) -> List[Dict[str, Any]]:
    with _get_connection(db_path) as conn:
        rows = conn.execute(
            """
            SELECT id, user_id, title, description, is_completed, due_date, created_at, updated_at
            FROM todo_items
            WHERE user_id = ?
            ORDER BY id DESC
            """,
            (user_id,),
        ).fetchall()

    return [dict(row) for row in rows]


def get_todo_item_by_id(*, user_id: int, todo_id: int, db_path: Optional[str] = None) -> Optional[Dict[str, Any]]:
    with _get_connection(db_path) as conn:
        row = conn.execute(
            """
            SELECT id, user_id, title, description, is_completed, due_date, created_at, updated_at
            FROM todo_items
            WHERE id = ? AND user_id = ?
            """,
            (todo_id, user_id),
        ).fetchone()

    return dict(row) if row else None


def update_todo_item(
    *,
    user_id: int,
    todo_id: int,
    title: str,
    description: Optional[str],
    is_completed: int,
    due_date: Optional[str],
    timestamp: str,
    db_path: Optional[str] = None,
) -> Optional[Dict[str, Any]]:
    with _get_connection(db_path) as conn:
        cursor = conn.execute(
            """
            UPDATE todo_items
            SET title = ?, description = ?, is_completed = ?, due_date = ?, updated_at = ?
            WHERE id = ? AND user_id = ?
            """,
            (title, description, is_completed, due_date, timestamp, todo_id, user_id),
        )
        if cursor.rowcount == 0:
            return None

    return get_todo_item_by_id(user_id=user_id, todo_id=todo_id, db_path=db_path)


def delete_todo_item(*, user_id: int, todo_id: int, db_path: Optional[str] = None) -> bool:
    with _get_connection(db_path) as conn:
        cursor = conn.execute(
            "DELETE FROM todo_items WHERE id = ? AND user_id = ?",
            (todo_id, user_id),
        )
        return cursor.rowcount > 0

