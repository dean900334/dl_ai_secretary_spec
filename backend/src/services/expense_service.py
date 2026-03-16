"""Expense business logic with ownership enforcement for Phase 5 US3."""

from __future__ import annotations

from datetime import datetime, timezone
from typing import Any, Dict, Optional

from ..models.expense_model import (
    create_expense_record,
    delete_expense_record,
    init_expense_table,
    list_expense_records,
    update_expense_record,
)


ALLOWED_EXPENSE_CATEGORIES = {"Food", "Transportation", "Entertainment", "Study", "Other"}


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


def _normalize_amount(value: Any) -> float:
    if isinstance(value, bool):
        raise ValueError("VALIDATION_ERROR")
    if not isinstance(value, (int, float)):
        raise ValueError("VALIDATION_ERROR")
    amount = float(value)
    if amount < 0:
        raise ValueError("VALIDATION_ERROR")
    return round(amount, 2)


def _normalize_category(value: Any) -> str:
    if not isinstance(value, str):
        raise ValueError("VALIDATION_ERROR")
    category = value.strip()
    if category not in ALLOWED_EXPENSE_CATEGORIES:
        raise ValueError("VALIDATION_ERROR")
    return category


def _normalize_expense_date(value: Any) -> str:
    if not isinstance(value, str):
        raise ValueError("VALIDATION_ERROR")
    date_text = value.strip()
    if not date_text or len(date_text) > 100:
        raise ValueError("VALIDATION_ERROR")
    return date_text


def _to_expense_response(expense: Dict[str, Any]) -> Dict[str, Any]:
    return {
        "id": expense["id"],
        "amount": float(expense["amount"]),
        "category": expense["category"],
        "note": expense.get("note"),
        "expenseDate": expense["expense_date"],
        "createdAt": expense["created_at"],
        "updatedAt": expense["updated_at"],
    }


def create_expense(*, auth_user_id: int, payload: Dict[str, Any]) -> Dict[str, Any]:
    amount = _normalize_amount(payload.get("amount"))
    category = _normalize_category(payload.get("category"))
    note = _normalize_optional_text(payload.get("note"), max_length=1000)
    expense_date = _normalize_expense_date(payload.get("expenseDate"))

    init_expense_table()
    created = create_expense_record(
        user_id=auth_user_id,
        amount=amount,
        category=category,
        note=note,
        expense_date=expense_date,
        timestamp=_iso_now(),
    )
    return _to_expense_response(created)


def list_expenses(*, auth_user_id: int) -> Dict[str, Any]:
    init_expense_table()
    items = list_expense_records(user_id=auth_user_id)
    return {"items": [_to_expense_response(item) for item in items]}


def update_expense(*, auth_user_id: int, expense_id: int, payload: Dict[str, Any]) -> Dict[str, Any]:
    amount = _normalize_amount(payload.get("amount"))
    category = _normalize_category(payload.get("category"))
    note = _normalize_optional_text(payload.get("note"), max_length=1000)
    expense_date = _normalize_expense_date(payload.get("expenseDate"))

    init_expense_table()
    updated = update_expense_record(
        user_id=auth_user_id,
        expense_id=expense_id,
        amount=amount,
        category=category,
        note=note,
        expense_date=expense_date,
        timestamp=_iso_now(),
    )
    if not updated:
        raise LookupError("RESOURCE_NOT_FOUND")
    return _to_expense_response(updated)


def delete_expense(*, auth_user_id: int, expense_id: int) -> Dict[str, Any]:
    init_expense_table()
    deleted = delete_expense_record(user_id=auth_user_id, expense_id=expense_id)
    if not deleted:
        raise LookupError("RESOURCE_NOT_FOUND")
    return {"success": True}

