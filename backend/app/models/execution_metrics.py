from sqlalchemy import Boolean, Integer, BigInteger, Float, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship
from app.db.session import Base


class ExecutionMetrics(Base):
    """
    Derived metrics computed from raw telemetry.
    Each metric has documented rationale for its inclusion.
    """

    __tablename__ = "execution_metrics"

    id: Mapped[int] = mapped_column(primary_key=True)
    session_id: Mapped[int] = mapped_column(ForeignKey("sessions.id"), unique=True)

    # Binary completion status - primary outcome measure
    completed: Mapped[bool] = mapped_column(Boolean, default=False)

    # Time to first syntactically valid code block (ms)
    # Rationale: Measures initial orientation and problem comprehension speed
    time_to_first_valid_ms: Mapped[int] = mapped_column(BigInteger, default=0)

    # Total lines deleted and rewritten / total lines written
    # Rationale: High churn indicates planning failures or misunderstanding
    edit_churn_ratio: Mapped[float] = mapped_column(Float, default=0.0)

    # Backspace count / total keystroke count
    # Rationale: Indicates typing uncertainty or correction patterns
    backspace_density: Mapped[float] = mapped_column(Float, default=0.0)

    # Total cursor movement distance in character positions
    # Rationale: Excessive navigation suggests disorganized thought process
    cursor_travel_distance: Mapped[int] = mapped_column(Integer, default=0)

    # Variance in inter-keystroke interval (ms^2)
    # Rationale: High variance suggests cognitive interruptions
    keystroke_latency_variance: Mapped[float] = mapped_column(Float, default=0.0)

    # Total time code was in syntactically invalid state (ms)
    # Rationale: Prolonged invalid states indicate syntax fluency issues
    invalid_syntax_time_ms: Mapped[int] = mapped_column(BigInteger, default=0)

    # Total session duration (ms)
    total_time_ms: Mapped[int] = mapped_column(BigInteger, default=0)

    # Tests passed / total tests
    test_pass_ratio: Mapped[float] = mapped_column(Float, default=0.0)

    session: Mapped["Session"] = relationship(back_populates="execution_metrics")


from app.models.session import Session
