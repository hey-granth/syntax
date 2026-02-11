from datetime import datetime
from typing import Optional
from sqlalchemy import String, Text, DateTime, Integer, Boolean, ForeignKey, JSON, func
from sqlalchemy.orm import Mapped, mapped_column, relationship
from app.db.session import Base


class Session(Base):
    __tablename__ = "sessions"

    id: Mapped[int] = mapped_column(primary_key=True)
    session_token: Mapped[str] = mapped_column(String(64), unique=True, index=True)
    user_id: Mapped[Optional[int]] = mapped_column(
        ForeignKey("users.id"), nullable=True
    )
    problem_id: Mapped[int] = mapped_column(ForeignKey("problems.id"))
    is_anonymous: Mapped[bool] = mapped_column(Boolean, default=True)
    started_at: Mapped[datetime] = mapped_column(DateTime, server_default=func.now())
    submitted_at: Mapped[Optional[datetime]] = mapped_column(DateTime, nullable=True)
    final_code: Mapped[Optional[str]] = mapped_column(Text, nullable=True)
    completed: Mapped[bool] = mapped_column(Boolean, default=False)

    user: Mapped[Optional["User"]] = relationship(back_populates="sessions")
    problem: Mapped["Problem"] = relationship(back_populates="sessions")
    telemetry_events: Mapped[list["TelemetryEvent"]] = relationship(
        back_populates="session", cascade="all, delete-orphan"
    )
    execution_metrics: Mapped[Optional["ExecutionMetrics"]] = relationship(
        back_populates="session", uselist=False
    )
    failure_classification: Mapped[Optional["FailureClassification"]] = relationship(
        back_populates="session", uselist=False
    )


from app.models.user import User
from app.models.problem import Problem
from app.models.telemetry import TelemetryEvent
from app.models.execution_metrics import ExecutionMetrics
from app.models.failure_classification import FailureClassification
