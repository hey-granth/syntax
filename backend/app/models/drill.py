from datetime import datetime
from typing import Optional
from sqlalchemy import String, DateTime, Integer, Boolean, ForeignKey, func
from sqlalchemy.orm import Mapped, mapped_column, relationship
from app.db.session import Base


class DrillAssignment(Base):
    """
    Drill assigned to user based on failure classification.
    Drills target execution patterns, not algorithmic novelty.
    """

    __tablename__ = "drill_assignments"

    id: Mapped[int] = mapped_column(primary_key=True)
    user_id: Mapped[int] = mapped_column(ForeignKey("users.id"), index=True)
    problem_id: Mapped[int] = mapped_column(ForeignKey("problems.id"))
    source_session_id: Mapped[int] = mapped_column(ForeignKey("sessions.id"))

    # Category this drill targets (maps to failure classification)
    target_category: Mapped[str] = mapped_column(String(30))

    assigned_at: Mapped[datetime] = mapped_column(DateTime, server_default=func.now())
    completed: Mapped[bool] = mapped_column(Boolean, default=False)

    user: Mapped["User"] = relationship(back_populates="drill_assignments")
    problem: Mapped["Problem"] = relationship()
    results: Mapped[list["DrillResult"]] = relationship(back_populates="assignment")


class DrillResult(Base):
    """Result of a completed drill attempt."""

    __tablename__ = "drill_results"

    id: Mapped[int] = mapped_column(primary_key=True)
    assignment_id: Mapped[int] = mapped_column(
        ForeignKey("drill_assignments.id"), index=True
    )
    session_id: Mapped[int] = mapped_column(ForeignKey("sessions.id"))

    completed_at: Mapped[datetime] = mapped_column(DateTime, server_default=func.now())
    success: Mapped[bool] = mapped_column(Boolean, default=False)

    # Improvement in target metric compared to baseline
    metric_improvement: Mapped[float] = mapped_column(default=0.0)

    assignment: Mapped[DrillAssignment] = relationship(back_populates="results")


from app.models.user import User
from app.models.problem import Problem
from app.models.session import Session
