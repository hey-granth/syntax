from datetime import datetime
from sqlalchemy import Integer, Float, ForeignKey, JSON, DateTime, func
from sqlalchemy.orm import Mapped, mapped_column, relationship
from app.db.session import Base


class TypingMetrics(Base):
    __tablename__ = "typing_metrics"

    id: Mapped[int] = mapped_column(primary_key=True)
    session_id: Mapped[int] = mapped_column(
        ForeignKey("typing_sessions.id"), unique=True
    )

    # Core speed metrics
    characters_per_minute: Mapped[float] = mapped_column(Float)
    words_per_minute: Mapped[float] = mapped_column(Float)  # CPM / 5

    # Accuracy metrics
    total_characters_typed: Mapped[int] = mapped_column(Integer)
    correct_characters: Mapped[int] = mapped_column(Integer)
    error_characters: Mapped[int] = mapped_column(Integer)
    backspace_count: Mapped[int] = mapped_column(Integer)
    raw_accuracy_percent: Mapped[float] = mapped_column(
        Float
    )  # (correct / total) * 100
    adjusted_accuracy_percent: Mapped[float] = mapped_column(
        Float
    )  # accounts for corrections

    # Error analysis
    error_rate_by_symbol: Mapped[dict] = mapped_column(
        JSON
    )  # {"brackets": 0.12, "operators": 0.08, ...}
    backspace_density: Mapped[float] = mapped_column(Float)  # backspaces per character

    # Timing analysis
    total_pause_count: Mapped[int] = mapped_column(Integer)
    average_pause_duration_ms: Mapped[float] = mapped_column(Float)
    max_pause_duration_ms: Mapped[float] = mapped_column(Float)

    # Advanced metrics
    symbol_hesitation_index: Mapped[dict] = mapped_column(
        JSON
    )  # {"(": 250ms, "[": 180ms, ...}
    recovery_efficiency: Mapped[float] = mapped_column(
        Float
    )  # time to fix errors vs ideal

    # Symbol mastery breakdown
    symbol_accuracy_map: Mapped[dict] = mapped_column(
        JSON
    )  # detailed per-symbol accuracy

    # Progression
    wpm_over_time: Mapped[dict] = mapped_column(JSON)  # [{timestamp: 60, wpm: 45}, ...]
    accuracy_over_time: Mapped[dict] = mapped_column(
        JSON
    )  # [{timestamp: 60, accuracy: 92}, ...]

    computed_at: Mapped[datetime] = mapped_column(DateTime, server_default=func.now())

    typing_session: Mapped["TypingSession"] = relationship(
        back_populates="typing_metrics"
    )


from app.models.typing_session import TypingSession
