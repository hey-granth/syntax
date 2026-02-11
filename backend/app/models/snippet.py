from datetime import datetime
from sqlalchemy import String, Text, DateTime, Integer, JSON, Enum, func
from sqlalchemy.orm import Mapped, mapped_column, relationship
from app.db.session import Base
import enum


class Language(str, enum.Enum):
    PYTHON = "python"
    JAVASCRIPT = "javascript"
    TYPESCRIPT = "typescript"
    GO = "go"
    RUST = "rust"
    JAVA = "java"
    CPP = "cpp"


class Snippet(Base):
    __tablename__ = "snippets"

    id: Mapped[int] = mapped_column(primary_key=True)
    language: Mapped[str] = mapped_column(String(20), index=True)
    complexity_level: Mapped[int] = mapped_column(Integer, index=True)  # 1-10 scale
    content: Mapped[str] = mapped_column(Text)

    # Metadata for snippet characteristics
    symbol_density: Mapped[float] = mapped_column()  # symbols per character
    nesting_depth: Mapped[int] = mapped_column()  # max indentation level
    line_count: Mapped[int] = mapped_column()
    char_count: Mapped[int] = mapped_column()

    # Categorization tags stored as JSON array
    tags: Mapped[dict] = mapped_column(
        JSON
    )  # {"constructs": ["loop", "function"], "symbols": ["brackets", "operators"]}

    created_at: Mapped[datetime] = mapped_column(DateTime, server_default=func.now())

    typing_sessions: Mapped[list["TypingSession"]] = relationship(
        back_populates="snippets", secondary="session_snippets"
    )


from app.models.typing_session import TypingSession
