from __future__ import annotations

import base64
import hashlib
import hmac
import json
import secrets
from dataclasses import dataclass
from datetime import UTC, datetime, timedelta
from uuid import UUID


class AuthError(ValueError):
    """Raised when authentication or authorization input is invalid."""


SUPPORTED_ROLES = {"member", "admin", "operator", "content_reviewer"}
DEFAULT_TOKEN_TTL_SECONDS = 60 * 60
PBKDF2_SCHEME = "pbkdf2_sha256"
PBKDF2_ITERATIONS = 210_000


@dataclass(frozen=True)
class AccessTokenClaims:
    user_id: UUID
    role: str
    expires_at: datetime


def normalize_email(email: str) -> str:
    normalized = email.strip().lower()
    if not normalized or "@" not in normalized or normalized.startswith("@"):
        raise AuthError("email must be a valid email address.")
    return normalized


def normalize_display_name(display_name: str | None) -> str | None:
    if display_name is None:
        return None

    normalized = display_name.strip()
    return normalized or None


def validate_role(role: str) -> str:
    normalized = role.strip().lower()
    if normalized not in SUPPORTED_ROLES:
        raise AuthError(f"Unsupported role: {role}.")
    return normalized


def hash_password(password: str) -> str:
    _validate_password(password)
    salt = secrets.token_bytes(16)
    digest = hashlib.pbkdf2_hmac(
        "sha256",
        password.encode("utf-8"),
        salt,
        PBKDF2_ITERATIONS,
    )
    return "$".join(
        [
            PBKDF2_SCHEME,
            str(PBKDF2_ITERATIONS),
            _base64url_encode(salt),
            _base64url_encode(digest),
        ]
    )


def verify_password(password: str, stored_hash: str) -> bool:
    try:
        algorithm, iterations_text, salt_text, expected_text = stored_hash.split("$")
        if algorithm != PBKDF2_SCHEME:
            return False
        iterations = int(iterations_text)
        salt = _base64url_decode(salt_text)
        expected = _base64url_decode(expected_text)
    except (ValueError, TypeError):
        return False

    actual = hashlib.pbkdf2_hmac(
        "sha256",
        password.encode("utf-8"),
        salt,
        iterations,
    )
    return secrets.compare_digest(actual, expected)


def create_access_token(
    *,
    user_id: UUID,
    role: str,
    secret: str,
    ttl_seconds: int = DEFAULT_TOKEN_TTL_SECONDS,
    issued_at: datetime | None = None,
) -> str:
    if not secret.strip():
        raise AuthError("auth token secret cannot be empty.")
    issued = issued_at or datetime.now(UTC)
    expires_at = issued + timedelta(seconds=ttl_seconds)
    payload = {
        "sub": str(user_id),
        "role": validate_role(role),
        "iat": int(issued.timestamp()),
        "exp": int(expires_at.timestamp()),
        "nonce": secrets.token_urlsafe(12),
    }
    encoded_payload = _base64url_encode(
        json.dumps(payload, separators=(",", ":"), sort_keys=True).encode("utf-8")
    )
    signature = _sign(encoded_payload, secret)
    return f"{encoded_payload}.{signature}"


def verify_access_token(
    token: str,
    *,
    secret: str,
    now: datetime | None = None,
) -> AccessTokenClaims:
    try:
        encoded_payload, signature = token.split(".", 1)
    except ValueError as exc:
        raise AuthError("Invalid or expired bearer token.") from exc

    expected_signature = _sign(encoded_payload, secret)
    if not hmac.compare_digest(signature, expected_signature):
        raise AuthError("Invalid or expired bearer token.")

    try:
        payload = json.loads(_base64url_decode(encoded_payload))
        user_id = UUID(str(payload["sub"]))
        role = validate_role(str(payload["role"]))
        expires_at = datetime.fromtimestamp(int(payload["exp"]), UTC)
    except (KeyError, TypeError, ValueError) as exc:
        raise AuthError("Invalid or expired bearer token.") from exc

    current_time = now or datetime.now(UTC)
    if expires_at <= current_time:
        raise AuthError("Invalid or expired bearer token.")

    return AccessTokenClaims(user_id=user_id, role=role, expires_at=expires_at)


def _validate_password(password: str) -> None:
    if len(password) < 8:
        raise AuthError("password must be at least 8 characters.")
    if password.strip() != password:
        raise AuthError("password must not start or end with whitespace.")


def _sign(encoded_payload: str, secret: str) -> str:
    digest = hmac.new(
        secret.encode("utf-8"),
        encoded_payload.encode("utf-8"),
        hashlib.sha256,
    ).digest()
    return _base64url_encode(digest)


def _base64url_encode(value: bytes) -> str:
    return base64.urlsafe_b64encode(value).decode("ascii").rstrip("=")


def _base64url_decode(value: str) -> bytes:
    padding = "=" * (-len(value) % 4)
    return base64.urlsafe_b64decode(value + padding)
