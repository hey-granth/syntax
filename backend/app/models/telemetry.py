from typing import Optional
from sqlalchemy import String, Integer, BigInteger, ForeignKey, JSON, Boolean
from sqlalchemy.orm import Mapped, mapped_column, relationship
from app.db.session import Base


class TelemetryEvent(Base):
    __tablename__ = "telemetry_events"

    id: Mapped[int] = mapped_column(primary_key=True)

    # Support both old session and new typing_session
    session_id: Mapped[Optional[int]] = mapped_column(
        ForeignKey("sessions.id"), index=True, nullable=True
    )
    typing_session_id: Mapped[Optional[int]] = mapped_column(
        ForeignKey("typing_sessions.id"), index=True, nullable=True
    )

    event_type: Mapped[str] = mapped_column(
        String(50)
    )  # keystroke, backspace, pause, snippet_complete
    timestamp_ms: Mapped[int] = mapped_column(BigInteger)  # ms since session start

    # Typing-specific fields
    character_typed: Mapped[Optional[str]] = mapped_column(String(1), nullable=True)
    is_correct: Mapped[Optional[bool]] = mapped_column(Boolean, nullable=True)
    is_backspace: Mapped[Optional[bool]] = mapped_column(Boolean, default=False)
    pause_duration_ms: Mapped[Optional[int]] = mapped_column(Integer, nullable=True)
    symbol_type: Mapped[Optional[str]] = mapped_column(
        String(30), nullable=True
    )  # bracket, operator, keyword, etc.

    payload: Mapped[dict] = mapped_column(JSON)  # Additional context

    session: Mapped[Optional["Session"]] = relationship(
        back_populates="telemetry_events"
    )
    typing_session: Mapped[Optional["TypingSession"]] = relationship(
        back_populates="telemetry_events"
    )


from app.models.session import Session
from app.models.typing_session import TypingSession
