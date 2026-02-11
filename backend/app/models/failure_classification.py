from sqlalchemy import String, ForeignKey, JSON
from sqlalchemy.orm import Mapped, mapped_column, relationship
from app.db.session import Base


class FailureClassification(Base):
    """
    Classification of session failure mode based on multi-signal correlation.
    Categories are mutually exclusive primary classifications.
    """

    __tablename__ = "failure_classifications"

    id: Mapped[int] = mapped_column(primary_key=True)
    session_id: Mapped[int] = mapped_column(ForeignKey("sessions.id"), unique=True)

    # Primary failure category
    # execution_friction: High backspace density, edit churn, invalid syntax time
    # cognitive_deadend: Long pauses + no progress + cursor thrashing
    # mixed: Signals from both categories present
    # none: Completed successfully
    category: Mapped[str] = mapped_column(String(30))

    # Detailed breakdown of contributing signals
    signal_breakdown: Mapped[dict] = mapped_column(JSON)

    # Confidence score 0-1 based on signal strength
    confidence: Mapped[float] = mapped_column(default=0.0)

    session: Mapped["Session"] = relationship(back_populates="failure_classification")


from app.models.session import Session
