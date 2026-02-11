from datetime import datetime
from typing import Optional
from sqlalchemy import (
    String,
    DateTime,
    Integer,
    Boolean,
    ForeignKey,
    JSON,
    func,
    Table,
    Column,
)
from sqlalchemy.orm import Mapped, mapped_column, relationship
from app.db.session import Base


# Association table for many-to-many relationship between sessions and snippets
session_snippets = Table(
    "session_snippets",
    Base.metadata,
    Column("session_id", ForeignKey("typing_sessions.id"), primary_key=True),
    Column("snippet_id", ForeignKey("snippets.id"), primary_key=True),
    Column("sequence_order", Integer),  # Order snippet was presented
    Column("completed_at", DateTime, nullable=True),
    Column("char_count_typed", Integer, default=0),
    Column("error_count", Integer, default=0),
)


class TypingSession(Base):
    __tablename__ = "typing_sessions"

    id: Mapped[int] = mapped_column(primary_key=True)
    session_token: Mapped[str] = mapped_column(String(64), unique=True, index=True)
    user_id: Mapped[Optional[int]] = mapped_column(
        ForeignKey("users.id"), nullable=True
    )
    is_anonymous: Mapped[bool] = mapped_column(Boolean, default=True)

    # Session configuration
    language: Mapped[str] = mapped_column(String(20), index=True)
    target_duration_sec: Mapped[int] = mapped_column(
        Integer
    )  # 300, 600, 900 (5, 10, 15 min)

    # Session lifecycle
    started_at: Mapped[datetime] = mapped_column(DateTime, server_default=func.now())
    submitted_at: Mapped[Optional[datetime]] = mapped_column(DateTime, nullable=True)
    actual_duration_sec: Mapped[Optional[int]] = mapped_column(Integer, nullable=True)
    completed: Mapped[bool] = mapped_column(Boolean, default=False)

    # Difficulty progression tracking
    starting_complexity: Mapped[int] = mapped_column(Integer, default=1)
    ending_complexity: Mapped[int] = mapped_column(Integer, default=1)

    user: Mapped[Optional["User"]] = relationship(back_populates="typing_sessions")
    snippets: Mapped[list["Snippet"]] = relationship(
        back_populates="typing_sessions", secondary="session_snippets"
    )
    telemetry_events: Mapped[list["TelemetryEvent"]] = relationship(
        back_populates="typing_session", cascade="all, delete-orphan"
    )
    typing_metrics: Mapped[Optional["TypingMetrics"]] = relationship(
        back_populates="typing_session", uselist=False
    )


from app.models.user import User
from app.models.snippet import Snippet
from app.models.telemetry import TelemetryEvent
from app.models.typing_metrics import TypingMetrics
