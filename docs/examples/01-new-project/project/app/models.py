from datetime import datetime, timezone
from urllib.parse import urlsplit

from pydantic import BaseModel, ConfigDict, field_validator
from sqlmodel import Field, SQLModel

MAX_URL_LENGTH = 2048
ALLOWED_SCHEMES = {"http", "https"}


def _now() -> datetime:
    return datetime.now(timezone.utc)


class Link(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    code: str = Field(index=True, unique=True, max_length=16)
    url: str = Field(index=True, unique=True, max_length=MAX_URL_LENGTH)
    clicks: int = Field(default=0)
    created_at: datetime = Field(default_factory=_now)


class LinkCreate(BaseModel):
    model_config = ConfigDict(extra="forbid")
    url: str

    @field_validator("url")
    @classmethod
    def must_be_web_url(cls, value: str) -> str:
        value = value.strip()
        if len(value) > MAX_URL_LENGTH:
            raise ValueError(f"URL is longer than {MAX_URL_LENGTH} characters")
        parts = urlsplit(value)
        if parts.scheme.lower() not in ALLOWED_SCHEMES or not parts.netloc:
            raise ValueError("only http and https URLs with a host are allowed")
        return value


class LinkOut(BaseModel):
    code: str
    url: str
    clicks: int
    created_at: datetime

    @field_validator("created_at")
    @classmethod
    def as_utc(cls, value: datetime) -> datetime:
        # SQLite drops the offset on the way back; every stored time is UTC.
        return value if value.tzinfo else value.replace(tzinfo=timezone.utc)
