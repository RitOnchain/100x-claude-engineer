from datetime import date, datetime

from sqlmodel import Field, SQLModel


class Lead(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    name: str = Field(max_length=200)
    company: str = Field(default="", max_length=200)
    notes: str = Field(default="", max_length=2000)
    created_at: datetime | None = Field(default=None, index=True)


class FollowUp(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    lead_id: int = Field(foreign_key="lead.id", index=True)
    due_on: date = Field(index=True)
    done: bool = Field(default=False)


class ProcessedUpdate(SQLModel, table=True):
    """Telegram update ids already handled. Telegram re-sends an update when the webhook is slow or fails."""

    update_id: int = Field(primary_key=True)
