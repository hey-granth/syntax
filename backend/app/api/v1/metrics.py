from typing import Annotated
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.orm import selectinload
from app.db.session import get_db
from app.models.session import Session
from app.models.execution_metrics import ExecutionMetrics
from app.models.failure_classification import FailureClassification
from app.models.user import User
from app.schemas.metrics import (
    ExecutionMetricsResponse,
    FailureClassificationResponse,
    DiagnosticSummary,
)
from app.api.deps import get_current_user_optional

router = APIRouter(prefix="/metrics", tags=["metrics"])


@router.get("/{session_token}", response_model=DiagnosticSummary)
async def get_metrics(
    session_token: str,
    db: Annotated[AsyncSession, Depends(get_db)],
    user: Annotated[User, Depends(get_current_user_optional)],
):
    """Get computed metrics and classification for a session."""
    result = await db.execute(
        select(Session)
        .options(
            selectinload(Session.execution_metrics),
            selectinload(Session.failure_classification),
        )
        .where(Session.session_token == session_token)
    )
    session = result.scalar_one_or_none()

    if not session:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="Session not found"
        )

    if not session.submitted_at:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST, detail="Session not yet submitted"
        )

    # Allow access to own sessions or anonymous sessions
    if session.user_id and (not user or user.id != session.user_id):
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN, detail="Access denied"
        )

    if not session.execution_metrics:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="Metrics not computed"
        )

    # Check if drill was assigned
    drill_assigned = False
    if user and session.failure_classification:
        from app.models.drill import DrillAssignment

        drill_result = await db.execute(
            select(DrillAssignment).where(
                DrillAssignment.source_session_id == session.id,
                DrillAssignment.user_id == user.id,
            )
        )
        drill_assigned = drill_result.scalar_one_or_none() is not None

    return DiagnosticSummary(
        metrics=ExecutionMetricsResponse.model_validate(session.execution_metrics),
        classification=FailureClassificationResponse.model_validate(
            session.failure_classification
        ),
        drill_assigned=drill_assigned,
    )
