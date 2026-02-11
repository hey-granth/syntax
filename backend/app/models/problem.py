from datetime import datetime
from typing import Optional
from sqlalchemy import String, Text, DateTime, Integer, JSON, func
from sqlalchemy.orm import Mapped, mapped_column, relationship
from app.db.session import Base


class Problem(Base):
    __tablename__ = "problems"

    id: Mapped[int] = mapped_column(primary_key=True)
    slug: Mapped[str] = mapped_column(String(100), unique=True, index=True)
    title: Mapped[str] = mapped_column(String(255))
    description: Mapped[str] = mapped_column(Text)
    starter_code: Mapped[str] = mapped_column(Text, default="")
    test_cases: Mapped[dict] = mapped_column(JSON)  # List of {input, expected}
    time_limit_sec: Mapped[int] = mapped_column(Integer, default=900)  # 15 min default
    difficulty: Mapped[str] = mapped_column(String(20), default="medium")
    is_drill: Mapped[bool] = mapped_column(default=False)
    drill_category: Mapped[Optional[str]] = mapped_column(String(50), nullable=True)
    created_at: Mapped[datetime] = mapped_column(DateTime, server_default=func.now())

    sessions: Mapped[list["Session"]] = relationship(back_populates="problem")


from app.models.session import Session
