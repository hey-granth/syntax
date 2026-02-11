from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from pydantic import BaseModel
from typing import Optional
from datetime import datetime
import secrets

from app.db.session import get_db
from app.models.typing_session import TypingSession
from app.models.snippet import Snippet
from app.models.user import User
from app.api.deps import get_current_user_optional
from app.services.snippet_engine import SnippetEngine

router = APIRouter(tags=["typing-sessions"])


class StartTypingSessionRequest(BaseModel):
    language: str
    duration_minutes: int  # 5, 10, or 15


class StartTypingSessionResponse(BaseModel):
    session_token: str
    session_id: int
    language: str
    duration_seconds: int
    first_snippet: dict


class GetNextSnippetRequest(BaseModel):
    session_token: str
    recent_wpm: float
    recent_accuracy: float


class SessionStatusResponse(BaseModel):
    session_id: int
    language: str
    duration_seconds: int
    started_at: datetime
    is_complete: bool


@router.post("/typing-session/start", response_model=StartTypingSessionResponse)
async def start_typing_session(
    request: StartTypingSessionRequest,
    db: AsyncSession = Depends(get_db),
    current_user: Optional[User] = Depends(get_current_user_optional),
):
    """
    Start a new typing fluency session.
    """
    if request.duration_minutes not in [5, 10, 15]:
        raise HTTPException(
            status_code=400, detail="Duration must be 5, 10, or 15 minutes"
        )

    # Validate language has snippets
    result = await db.execute(
        select(Snippet).where(Snippet.language == request.language).limit(1)
    )
    if not result.scalar_one_or_none():
        raise HTTPException(
            status_code=400, detail=f"Language '{request.language}' not available"
        )

    # Create session
    session_token = secrets.token_urlsafe(32)
    duration_sec = request.duration_minutes * 60

    session = TypingSession(
        session_token=session_token,
        user_id=current_user.id if current_user else None,
        is_anonymous=current_user is None,
        language=request.language,
        target_duration_sec=duration_sec,
        starting_complexity=1,
        ending_complexity=1,
    )

    db.add(session)
    await db.commit()
    await db.refresh(session)

    # Get first snippet
    engine = SnippetEngine(db)
    first_snippet = await engine.get_starting_snippet(request.language)

    return StartTypingSessionResponse(
        session_token=session_token,
        session_id=session.id,
        language=request.language,
        duration_seconds=duration_sec,
        first_snippet={
            "id": first_snippet.id,
            "content": first_snippet.content,
            "complexity": first_snippet.complexity_level,
            "char_count": first_snippet.char_count,
            "line_count": first_snippet.line_count,
        },
    )


@router.post("/typing-session/next-snippet")
async def get_next_snippet(
    request: GetNextSnippetRequest,
    db: AsyncSession = Depends(get_db),
):
    """
    Get the next snippet for a typing session based on performance.
    """
    # Get session
    result = await db.execute(
        select(TypingSession).where(
            TypingSession.session_token == request.session_token
        )
    )
    session = result.scalar_one_or_none()

    if not session:
        raise HTTPException(status_code=404, detail="Session not found")

    if session.completed:
        raise HTTPException(status_code=400, detail="Session already completed")

    # Get completed snippet IDs from this session
    from sqlalchemy import select as sql_select
    from app.models.typing_session import session_snippets

    result = await db.execute(
        sql_select(session_snippets.c.snippet_id).where(
            session_snippets.c.session_id == session.id
        )
    )
    completed_ids = [row[0] for row in result]

    # Get next snippet
    engine = SnippetEngine(db)
    next_snippet = await engine.get_next_snippet(
        language=session.language,
        current_complexity=session.ending_complexity,
        recent_wpm=request.recent_wpm,
        recent_accuracy=request.recent_accuracy,
        completed_snippet_ids=completed_ids,
    )

    # Update session complexity
    session.ending_complexity = next_snippet.complexity_level
    await db.commit()

    return {
        "snippet": {
            "id": next_snippet.id,
            "content": next_snippet.content,
            "complexity": next_snippet.complexity_level,
            "char_count": next_snippet.char_count,
            "line_count": next_snippet.line_count,
        }
    }


@router.get("/typing-session/{session_token}", response_model=SessionStatusResponse)
async def get_session_status(
    session_token: str,
    db: AsyncSession = Depends(get_db),
):
    """
    Get status of a typing session.
    """
    result = await db.execute(
        select(TypingSession).where(TypingSession.session_token == session_token)
    )
    session = result.scalar_one_or_none()

    if not session:
        raise HTTPException(status_code=404, detail="Session not found")

    return SessionStatusResponse(
        session_id=session.id,
        language=session.language,
        duration_seconds=session.target_duration_sec,
        started_at=session.started_at,
        is_complete=session.completed,
    )
