"""Todo business logic with ownership enforcement for Phase 4 US2."""

from __future__ import annotations

from datetime import datetime, timezone
from typing import Any, Dict, Optional

from ..models.todo_model import (
    create_todo_item,
    delete_todo_item,
    init_todo_table,
    list_todo_items,
    update_todo_item,
)


def _iso_now() -> str:
    return datetime.now(timezone.utc).isoformat()


def _normalize_optional_text(value: Any, *, max_length: int) -> Optional[str]:
    if value is None:
        return None
    if not isinstance(value, str):
        raise ValueError("VALIDATION_ERROR")
    normalized = value.strip()
    if len(normalized) > max_length:
        raise ValueError("VALIDATION_ERROR")
    return normalized or None


def _to_todo_response(todo: Dict[str, Any]) -> Dict[str, Any]:
    return {
        "id": todo["id"],
        "title": todo["title"],
        "description": todo.get("description"),
        "isCompleted": bool(todo["is_completed"]),
        "dueDate": todo.get("due_date"),
        "createdAt": todo["created_at"],
        "updatedAt": todo["updated_at"],
    }


def create_todo(*, auth_user_id: int, payload: Dict[str, Any]) -> Dict[str, Any]:
    title = (payload.get("title") or "").strip() if isinstance(payload.get("title"), str) else ""
    if not title or len(title) > 200:
        raise ValueError("VALIDATION_ERROR")

    description = _normalize_optional_text(payload.get("description"), max_length=2000)
    due_date = _normalize_optional_text(payload.get("dueDate"), max_length=100)

    raw_completed = payload.get("isCompleted", False)
    if not isinstance(raw_completed, bool):
        raise ValueError("VALIDATION_ERROR")

    init_todo_table()
    created = create_todo_item(
        user_id=auth_user_id,
        title=title,
        description=description,
        is_completed=1 if raw_completed else 0,
        due_date=due_date,
        timestamp=_iso_now(),
    )
    return _to_todo_response(created)


def list_todos(*, auth_user_id: int) -> Dict[str, Any]:
    init_todo_table()
    items = list_todo_items(user_id=auth_user_id)
    return {"items": [_to_todo_response(item) for item in items]}


def update_todo(*, auth_user_id: int, todo_id: int, payload: Dict[str, Any]) -> Dict[str, Any]:
    title = (payload.get("title") or "").strip() if isinstance(payload.get("title"), str) else ""
    if not title or len(title) > 200:
        raise ValueError("VALIDATION_ERROR")

    description = _normalize_optional_text(payload.get("description"), max_length=2000)
    due_date = _normalize_optional_text(payload.get("dueDate"), max_length=100)

    raw_completed = payload.get("isCompleted")
    if not isinstance(raw_completed, bool):
        raise ValueError("VALIDATION_ERROR")

    init_todo_table()
    updated = update_todo_item(
        user_id=auth_user_id,
        todo_id=todo_id,
        title=title,
        description=description,
        is_completed=1 if raw_completed else 0,
        due_date=due_date,
        timestamp=_iso_now(),
    )
    if not updated:
        raise LookupError("RESOURCE_NOT_FOUND")
    return _to_todo_response(updated)


def delete_todo(*, auth_user_id: int, todo_id: int) -> Dict[str, Any]:
    init_todo_table()
    deleted = delete_todo_item(user_id=auth_user_id, todo_id=todo_id)
    if not deleted:
        raise LookupError("RESOURCE_NOT_FOUND")
    return {"success": True}

