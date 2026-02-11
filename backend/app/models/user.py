from datetime import datetime
from sqlalchemy import String, DateTime, func
from sqlalchemy.orm import Mapped, mapped_column, relationship
from app.db.session import Base


class User(Base):
    __tablename__ = "users"

    id: Mapped[int] = mapped_column(primary_key=True)
    email: Mapped[str] = mapped_column(String(255), unique=True, index=True)
    hashed_password: Mapped[str] = mapped_column(String(255))
    created_at: Mapped[datetime] = mapped_column(DateTime, server_default=func.now())

    sessions: Mapped[list["Session"]] = relationship(back_populates="user")
    typing_sessions: Mapped[list["TypingSession"]] = relationship(back_populates="user")
    drill_assignments: Mapped[list["DrillAssignment"]] = relationship(
        back_populates="user"
    )


from app.models.session import Session
from app.models.typing_session import TypingSession
from app.models.drill import DrillAssignment
