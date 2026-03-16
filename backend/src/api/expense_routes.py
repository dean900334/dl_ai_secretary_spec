"""Expense CRUD endpoints for Phase 5 US3."""

from __future__ import annotations

from flask import Blueprint, jsonify, request

from ..services.auth_service import verify_auth_token
from ..services.expense_service import create_expense, delete_expense, list_expenses, update_expense


expense_bp = Blueprint("expenses", __name__, url_prefix="/api/expenses")


def _error_response(code: str, message: str, status: int, details: dict | None = None):
    return (
        jsonify(
            {
                "error": {
                    "code": code,
                    "message": message,
                    "details": details or {},
                }
            }
        ),
        status,
    )


def _require_user_id() -> int:
    auth_header = request.headers.get("Authorization", "")
    if not auth_header.startswith("Bearer "):
        raise PermissionError("AUTH_REQUIRED")
    token = auth_header.replace("Bearer ", "", 1).strip()
    return verify_auth_token(token)


@expense_bp.post("")
def create_expense_endpoint():
    payload = request.get_json(silent=True) or {}
    try:
        user_id = _require_user_id()
        result = create_expense(auth_user_id=user_id, payload=payload)
        return jsonify(result), 201
    except PermissionError as exc:
        if str(exc) == "AUTH_REQUIRED":
            return _error_response("AUTH_REQUIRED", "Authentication token is required.", 401)
        return _error_response("AUTH_SESSION_EXPIRED", "Session is invalid or expired.", 401)
    except ValueError:
        return _error_response("VALIDATION_ERROR", "Invalid expense payload.", 422)


@expense_bp.get("")
def list_expenses_endpoint():
    try:
        user_id = _require_user_id()
        result = list_expenses(auth_user_id=user_id)
        return jsonify(result), 200
    except PermissionError as exc:
        if str(exc) == "AUTH_REQUIRED":
            return _error_response("AUTH_REQUIRED", "Authentication token is required.", 401)
        return _error_response("AUTH_SESSION_EXPIRED", "Session is invalid or expired.", 401)


@expense_bp.put("/<int:expense_id>")
def update_expense_endpoint(expense_id: int):
    payload = request.get_json(silent=True) or {}
    try:
        user_id = _require_user_id()
        result = update_expense(auth_user_id=user_id, expense_id=expense_id, payload=payload)
        return jsonify(result), 200
    except PermissionError as exc:
        if str(exc) == "AUTH_REQUIRED":
            return _error_response("AUTH_REQUIRED", "Authentication token is required.", 401)
        return _error_response("AUTH_SESSION_EXPIRED", "Session is invalid or expired.", 401)
    except ValueError:
        return _error_response("VALIDATION_ERROR", "Invalid expense payload.", 422)
    except LookupError:
        return _error_response("RESOURCE_NOT_FOUND", "Expense record not found.", 404)


@expense_bp.delete("/<int:expense_id>")
def delete_expense_endpoint(expense_id: int):
    try:
        user_id = _require_user_id()
        result = delete_expense(auth_user_id=user_id, expense_id=expense_id)
        return jsonify(result), 200
    except PermissionError as exc:
        if str(exc) == "AUTH_REQUIRED":
            return _error_response("AUTH_REQUIRED", "Authentication token is required.", 401)
        return _error_response("AUTH_SESSION_EXPIRED", "Session is invalid or expired.", 401)
    except LookupError:
        return _error_response("RESOURCE_NOT_FOUND", "Expense record not found.", 404)

