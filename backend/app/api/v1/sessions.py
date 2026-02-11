import secrets
from typing import Annotated, Optional
from fastapi import APIRouter, Depends, HTTPException, status, Cookie, Response
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.orm import selectinload
from app.db.session import get_db
from app.models.session import Session
from app.models.problem import Problem
from app.models.user import User
from app.schemas.session import SessionCreate, SessionResponse, SessionDetail
from app.api.deps import get_current_user_optional

router = APIRouter(prefix="/sessions", tags=["sessions"])

ANONYMOUS_COOKIE_NAME = "syntax_baseline_used"


@router.post("", response_model=SessionResponse)
async def create_session(
    data: SessionCreate,
    response: Response,
    db: Annotated[AsyncSession, Depends(get_db)],
    user: Annotated[Optional[User], Depends(get_current_user_optional)],
    baseline_used: Annotated[Optional[str], Cookie(alias=ANONYMOUS_COOKIE_NAME)] = None,
):
    """
    Start a new assessment session.
    Anonymous users get one baseline attempt (tracked via cookie).
    """
    # Verify problem exists
    result = await db.execute(select(Problem).where(Problem.id == data.problem_id))
    problem = result.scalar_one_or_none()

    if not problem:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="Problem not found"
        )

    is_anonymous = user is None

    # Enforce single anonymous baseline
    if is_anonymous and baseline_used == "1":
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Anonymous baseline already used. Please register to continue.",
        )

    # Create session
    session_token = secrets.token_urlsafe(32)
    session = Session(
        session_token=session_token,
        user_id=user.id if user else None,
        problem_id=problem.id,
        is_anonymous=is_anonymous,
    )
    db.add(session)
    await db.flush()

    # Set cookie for anonymous users
    if is_anonymous:
        response.set_cookie(
            key=ANONYMOUS_COOKIE_NAME,
            value="1",
            max_age=60 * 60 * 24 * 365,  # 1 year
            httponly=True,
            samesite="lax",
        )

    return SessionResponse(
        session_token=session_token,
        problem_id=problem.id,
        started_at=session.started_at,
        time_limit_sec=problem.time_limit_sec,
        is_anonymous=is_anonymous,
    )


@router.get("/{session_token}", response_model=SessionDetail)
async def get_session(
    session_token: str,
    db: Annotated[AsyncSession, Depends(get_db)],
    user: Annotated[User, Depends(get_current_user_optional)],
):
    """Get session details. Only accessible by session owner."""
    result = await db.execute(
        select(Session).where(Session.session_token == session_token)
    )
    session = result.scalar_one_or_none()

    if not session:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="Session not found"
        )

    # Anonymous sessions are accessible without auth (for results)
    # Authenticated sessions require matching user
    if session.user_id and (not user or user.id != session.user_id):
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN, detail="Access denied"
        )

    return session
