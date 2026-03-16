"""Todo CRUD endpoints for Phase 4 US2."""

from __future__ import annotations

from flask import Blueprint, jsonify, request

from ..services.auth_service import verify_auth_token
from ..services.todo_service import create_todo, delete_todo, list_todos, update_todo


todo_bp = Blueprint("todos", __name__, url_prefix="/api/todos")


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


@todo_bp.post("")
def create_todo_endpoint():
    payload = request.get_json(silent=True) or {}
    try:
        user_id = _require_user_id()
        result = create_todo(auth_user_id=user_id, payload=payload)
        return jsonify(result), 201
    except PermissionError as exc:
        if str(exc) == "AUTH_REQUIRED":
            return _error_response("AUTH_REQUIRED", "Authentication token is required.", 401)
        return _error_response("AUTH_SESSION_EXPIRED", "Session is invalid or expired.", 401)
    except ValueError:
        return _error_response("VALIDATION_ERROR", "Invalid todo payload.", 422)


@todo_bp.get("")
def list_todos_endpoint():
    try:
        user_id = _require_user_id()
        result = list_todos(auth_user_id=user_id)
        return jsonify(result), 200
    except PermissionError as exc:
        if str(exc) == "AUTH_REQUIRED":
            return _error_response("AUTH_REQUIRED", "Authentication token is required.", 401)
        return _error_response("AUTH_SESSION_EXPIRED", "Session is invalid or expired.", 401)


@todo_bp.put("/<int:todo_id>")
def update_todo_endpoint(todo_id: int):
    payload = request.get_json(silent=True) or {}
    try:
        user_id = _require_user_id()
        result = update_todo(auth_user_id=user_id, todo_id=todo_id, payload=payload)
        return jsonify(result), 200
    except PermissionError as exc:
        if str(exc) == "AUTH_REQUIRED":
            return _error_response("AUTH_REQUIRED", "Authentication token is required.", 401)
        return _error_response("AUTH_SESSION_EXPIRED", "Session is invalid or expired.", 401)
    except ValueError:
        return _error_response("VALIDATION_ERROR", "Invalid todo payload.", 422)
    except LookupError:
        return _error_response("RESOURCE_NOT_FOUND", "Todo item not found.", 404)


@todo_bp.delete("/<int:todo_id>")
def delete_todo_endpoint(todo_id: int):
    try:
        user_id = _require_user_id()
        result = delete_todo(auth_user_id=user_id, todo_id=todo_id)
        return jsonify(result), 200
    except PermissionError as exc:
        if str(exc) == "AUTH_REQUIRED":
            return _error_response("AUTH_REQUIRED", "Authentication token is required.", 401)
        return _error_response("AUTH_SESSION_EXPIRED", "Session is invalid or expired.", 401)
    except LookupError:
        return _error_response("RESOURCE_NOT_FOUND", "Todo item not found.", 404)

