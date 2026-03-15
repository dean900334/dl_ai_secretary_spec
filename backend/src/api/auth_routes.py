"""Authentication endpoints for Phase 3 US1."""

from __future__ import annotations

from flask import Blueprint, jsonify, request

from ..services.auth_service import (
    login_user,
    logout_user,
    register_user,
    verify_auth_token,
)


auth_bp = Blueprint("auth", __name__, url_prefix="/api/auth")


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


@auth_bp.post("/register")
def register_endpoint():
    payload = request.get_json(silent=True) or {}
    try:
        result = register_user(
            username=payload.get("username"),
            email=payload.get("email"),
            password=payload.get("password"),
        )
        return jsonify(result), 201
    except ValueError:
        return _error_response(
            "VALIDATION_ERROR",
            "Username, email, and password(>=6) are required.",
            422,
        )
    except RuntimeError:
        return _error_response("RESOURCE_CONFLICT", "Username or email already exists.", 409)


@auth_bp.post("/login")
def login_endpoint():
    payload = request.get_json(silent=True) or {}
    try:
        result = login_user(
            email=payload.get("email"),
            password=payload.get("password"),
        )
        return jsonify(result), 200
    except ValueError:
        return _error_response("VALIDATION_ERROR", "Email and password are required.", 422)
    except PermissionError:
        return _error_response("AUTH_INVALID_CREDENTIALS", "Invalid email or password.", 401)


@auth_bp.post("/logout")
def logout_endpoint():
    return jsonify(logout_user()), 200


@auth_bp.get('/session')
def session_endpoint():
    auth_header = request.headers.get('Authorization', '')
    if not auth_header.startswith('Bearer '):
        return _error_response('AUTH_REQUIRED', 'Authentication token is required.', 401)

    token = auth_header.replace('Bearer ', '', 1).strip()
    try:
        user_id = verify_auth_token(token)
        return jsonify({'authenticated': True, 'userId': user_id}), 200
    except PermissionError:
        return _error_response('AUTH_SESSION_EXPIRED', 'Session is invalid or expired.', 401)

