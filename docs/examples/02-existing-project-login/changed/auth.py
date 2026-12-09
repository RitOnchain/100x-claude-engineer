"""Accounts, sessions and login rate limiting."""
import hashlib
import secrets
import threading
import time
from datetime import datetime, timedelta, timezone
from typing import Annotated

from argon2 import PasswordHasher
from argon2.exceptions import InvalidHashError, VerifyMismatchError
from fastapi import Depends, Request
from sqlmodel import Session, select

from app.db import get_session
from app.models import User, UserSession

COOKIE_NAME = "session"
SESSION_DAYS = 14
MAX_FAILURES = 5
FAILURE_WINDOW_SECONDS = 15 * 60

_hasher = PasswordHasher()
# Verifying against a real hash for unknown emails keeps the response time the same as a wrong password.
_DUMMY_HASH = _hasher.hash("timing-equaliser-not-a-real-password")


class AuthError(Exception):
    def __init__(self, status: int, code: str, message: str):
        self.status, self.code, self.message = status, code, message


def hash_password(password: str) -> str:
    return _hasher.hash(password)


def password_matches(stored_hash: str | None, password: str) -> bool:
    try:
        return _hasher.verify(stored_hash or _DUMMY_HASH, password) and stored_hash is not None
    except (VerifyMismatchError, InvalidHashError):
        return False


def _token_digest(token: str) -> str:
    return hashlib.sha256(token.encode()).hexdigest()


def create_session(session: Session, user: User) -> str:
    token = secrets.token_urlsafe(32)
    expires = datetime.now(timezone.utc) + timedelta(days=SESSION_DAYS)
    session.add(UserSession(token_hash=_token_digest(token), user_id=user.id, expires_at=expires))
    session.commit()
    return token


def end_session(session: Session, token: str | None) -> None:
    if not token:
        return
    row = session.exec(select(UserSession).where(UserSession.token_hash == _token_digest(token))).first()
    if row:
        session.delete(row)
        session.commit()


def user_for_token(session: Session, token: str | None) -> User | None:
    if not token:
        return None
    row = session.exec(select(UserSession).where(UserSession.token_hash == _token_digest(token))).first()
    if not row:
        return None
    expires = row.expires_at if row.expires_at.tzinfo else row.expires_at.replace(tzinfo=timezone.utc)
    if expires <= datetime.now(timezone.utc):
        session.delete(row)
        session.commit()
        return None
    return session.get(User, row.user_id)


class FailureLimiter:
    """Counts failed logins per key in a sliding window. In-process only: one app worker."""

    def __init__(self, limit: int, window: float):
        self.limit, self.window = limit, window
        self._hits: dict[str, list[float]] = {}
        self._lock = threading.Lock()

    def _recent(self, key: str, now: float) -> list[float]:
        hits = [t for t in self._hits.get(key, []) if now - t < self.window]
        self._hits[key] = hits
        return hits

    def blocked(self, key: str) -> bool:
        with self._lock:
            return len(self._recent(key, time.monotonic())) >= self.limit

    def record_failure(self, key: str) -> None:
        with self._lock:
            now = time.monotonic()
            self._recent(key, now).append(now)

    def reset(self) -> None:
        with self._lock:
            self._hits.clear()


limiter = FailureLimiter(MAX_FAILURES, FAILURE_WINDOW_SECONDS)


def limiter_key(request: Request, email: str) -> str:
    ip = request.client.host if request.client else "unknown"
    return f"{ip}|{email.lower()}"


def optional_user(request: Request, session: Annotated[Session, Depends(get_session)]) -> User | None:
    return user_for_token(session, request.cookies.get(COOKIE_NAME))


def current_user(user: Annotated[User | None, Depends(optional_user)]) -> User:
    if user is None:
        raise AuthError(401, "not_authenticated", "Sign in to continue.")
    return user
