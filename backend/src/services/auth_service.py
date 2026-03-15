"""Authentication service for register/login/logout/token validation (Phase 3 US1)."""

from __future__ import annotations

import base64
import hashlib
import hmac
import json
import os
import secrets
from datetime import datetime, timedelta, timezone
from typing import Any, Dict, Optional, Tuple

from ..models.user_model import (
    create_user,
    find_user_by_email,
    find_user_by_username,
    init_user_table,
)


def _utc_now() -> datetime:
    return datetime.now(timezone.utc)


def _iso_now() -> str:
    return _utc_now().isoformat()


def _b64url_encode(raw: bytes) -> str:
    return base64.urlsafe_b64encode(raw).decode("utf-8").rstrip("=")


def _b64url_decode(raw: str) -> bytes:
    padding = "=" * (-len(raw) % 4)
    return base64.urlsafe_b64decode((raw + padding).encode("utf-8"))


def _token_secret() -> str:
    return os.getenv("SECRET_KEY", "replace-with-local-dev-secret")


def _token_ttl_seconds() -> int:
    return int(os.getenv("AUTH_TOKEN_TTL_SECONDS", "3600"))


def _hash_password(password: str, *, salt: Optional[str] = None) -> str:
    salt_value = salt or secrets.token_hex(16)
    digest = hashlib.pbkdf2_hmac("sha256", password.encode("utf-8"), salt_value.encode("utf-8"), 120000)
    return f"pbkdf2_sha256${salt_value}${digest.hex()}"


def _verify_password(raw_password: str, stored_hash: str) -> bool:
    try:
        algo, salt, _digest = stored_hash.split("$", 2)
    except ValueError:
        return False

    if algo != "pbkdf2_sha256":
        return False

    computed = _hash_password(raw_password, salt=salt)
    return hmac.compare_digest(computed, stored_hash)


def _sign_payload(payload: Dict[str, Any]) -> str:
    body = _b64url_encode(json.dumps(payload, separators=(",", ":")).encode("utf-8"))
    signature = hmac.new(_token_secret().encode("utf-8"), body.encode("utf-8"), hashlib.sha256).digest()
    return f"{body}.{_b64url_encode(signature)}"


def _verify_signed_token(token: str) -> Optional[Dict[str, Any]]:
    try:
        body, provided_sig = token.split(".", 1)
    except ValueError:
        return None

    expected_sig = _b64url_encode(
        hmac.new(_token_secret().encode("utf-8"), body.encode("utf-8"), hashlib.sha256).digest()
    )
    if not hmac.compare_digest(provided_sig, expected_sig):
        return None

    try:
        payload = json.loads(_b64url_decode(body).decode("utf-8"))
    except (ValueError, json.JSONDecodeError):
        return None

    return payload


def _build_auth_token(user_id: int) -> Tuple[str, int]:
    issued_at = int(_utc_now().timestamp())
    expires_in = _token_ttl_seconds()
    payload = {
        "sub": str(user_id),
        "iat": issued_at,
        "exp": issued_at + expires_in,
    }
    return _sign_payload(payload), expires_in


def register_user(*, username: str, email: str, password: str) -> Dict[str, Any]:
    username = (username or "").strip()
    email = (email or "").strip().lower()
    password = password or ""

    if not username or not email or len(password) < 6:
        raise ValueError("VALIDATION_ERROR")

    init_user_table()

    if find_user_by_username(username) or find_user_by_email(email):
        raise RuntimeError("RESOURCE_CONFLICT")

    user = create_user(
        username=username,
        email=email,
        password_hash=_hash_password(password),
        timestamp=_iso_now(),
    )
    token, expires_in = _build_auth_token(int(user["id"]))

    return {
        "user": user,
        "token": token,
        "expiresIn": expires_in,
    }


def login_user(*, email: str, password: str) -> Dict[str, Any]:
    email = (email or "").strip().lower()
    password = password or ""

    if not email or not password:
        raise ValueError("VALIDATION_ERROR")

    init_user_table()
    user = find_user_by_email(email)
    if not user or not _verify_password(password, user["password_hash"]):
        raise PermissionError("AUTH_INVALID_CREDENTIALS")

    token, expires_in = _build_auth_token(int(user["id"]))
    return {
        "user": {
            "id": user["id"],
            "username": user["username"],
            "email": user["email"],
        },
        "token": token,
        "expiresIn": expires_in,
    }


def logout_user() -> Dict[str, Any]:
    return {"success": True}


def verify_auth_token(token: str) -> int:
    payload = _verify_signed_token(token)
    if not payload:
        raise PermissionError("AUTH_SESSION_EXPIRED")

    exp = int(payload.get("exp", 0))
    sub = payload.get("sub")
    if not sub or _utc_now().timestamp() > exp:
        raise PermissionError("AUTH_SESSION_EXPIRED")

    return int(sub)

