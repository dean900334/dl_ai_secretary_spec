"""ExpenseRecord persistence for Phase 5 US3."""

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


def init_expense_table(db_path: Optional[str] = None) -> None:
    with _get_connection(db_path) as conn:
        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS expense_records (
              id INTEGER PRIMARY KEY AUTOINCREMENT,
              user_id INTEGER NOT NULL,
              amount REAL NOT NULL CHECK(amount >= 0),
              category TEXT NOT NULL CHECK (category IN ('Food', 'Transportation', 'Entertainment', 'Study', 'Other')),
              note TEXT,
              expense_date TEXT NOT NULL,
              created_at TEXT NOT NULL,
              updated_at TEXT NOT NULL,
              FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
            );
            """
        )
        conn.execute("CREATE INDEX IF NOT EXISTS idx_expense_records_user_id ON expense_records(user_id);")
        conn.execute(
            "CREATE INDEX IF NOT EXISTS idx_expense_records_user_date ON expense_records(user_id, expense_date DESC);"
        )
        conn.execute(
            "CREATE INDEX IF NOT EXISTS idx_expense_records_user_category ON expense_records(user_id, category);"
        )


def create_expense_record(
    *,
    user_id: int,
    amount: float,
    category: str,
    note: Optional[str],
    expense_date: str,
    timestamp: str,
    db_path: Optional[str] = None,
) -> Dict[str, Any]:
    with _get_connection(db_path) as conn:
        cursor = conn.execute(
            """
            INSERT INTO expense_records (user_id, amount, category, note, expense_date, created_at, updated_at)
            VALUES (?, ?, ?, ?, ?, ?, ?)
            """,
            (user_id, amount, category, note, expense_date, timestamp, timestamp),
        )
        expense_id = int(cursor.lastrowid)

    return get_expense_record_by_id(user_id=user_id, expense_id=expense_id, db_path=db_path)  # type: ignore[return-value]


def list_expense_records(*, user_id: int, db_path: Optional[str] = None) -> List[Dict[str, Any]]:
    with _get_connection(db_path) as conn:
        rows = conn.execute(
            """
            SELECT id, user_id, amount, category, note, expense_date, created_at, updated_at
            FROM expense_records
            WHERE user_id = ?
            ORDER BY expense_date DESC, id DESC
            """,
            (user_id,),
        ).fetchall()

    return [dict(row) for row in rows]


def get_expense_record_by_id(
    *, user_id: int, expense_id: int, db_path: Optional[str] = None
) -> Optional[Dict[str, Any]]:
    with _get_connection(db_path) as conn:
        row = conn.execute(
            """
            SELECT id, user_id, amount, category, note, expense_date, created_at, updated_at
            FROM expense_records
            WHERE id = ? AND user_id = ?
            """,
            (expense_id, user_id),
        ).fetchone()

    return dict(row) if row else None


def update_expense_record(
    *,
    user_id: int,
    expense_id: int,
    amount: float,
    category: str,
    note: Optional[str],
    expense_date: str,
    timestamp: str,
    db_path: Optional[str] = None,
) -> Optional[Dict[str, Any]]:
    with _get_connection(db_path) as conn:
        cursor = conn.execute(
            """
            UPDATE expense_records
            SET amount = ?, category = ?, note = ?, expense_date = ?, updated_at = ?
            WHERE id = ? AND user_id = ?
            """,
            (amount, category, note, expense_date, timestamp, expense_id, user_id),
        )
        if cursor.rowcount == 0:
            return None

    return get_expense_record_by_id(user_id=user_id, expense_id=expense_id, db_path=db_path)


def delete_expense_record(*, user_id: int, expense_id: int, db_path: Optional[str] = None) -> bool:
    with _get_connection(db_path) as conn:
        cursor = conn.execute(
            "DELETE FROM expense_records WHERE id = ? AND user_id = ?",
            (expense_id, user_id),
        )
        return cursor.rowcount > 0

