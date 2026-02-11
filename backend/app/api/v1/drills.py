from typing import Annotated, List
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.orm import selectinload
from app.db.session import get_db
from app.models.user import User
from app.models.drill import DrillAssignment, DrillResult
from app.models.session import Session
from app.schemas.drill import (
    DrillAssignmentResponse,
    DrillResultCreate,
    DrillResultResponse,
)
from app.schemas.problem import ProblemListItem
from app.api.deps import get_current_user
from app.services.drill_engine import DrillEngine

router = APIRouter(prefix="/drills", tags=["drills"])

drill_engine = DrillEngine()


@router.get("", response_model=List[DrillAssignmentResponse])
async def get_drills(
    db: Annotated[AsyncSession, Depends(get_db)],
    user: Annotated[User, Depends(get_current_user)],
):
    """Get all drill assignments for current user."""
    result = await db.execute(
        select(DrillAssignment)
        .options(selectinload(DrillAssignment.problem))
        .where(DrillAssignment.user_id == user.id)
        .order_by(DrillAssignment.assigned_at.desc())
    )

    assignments = result.scalars().all()

    return [
        DrillAssignmentResponse(
            id=a.id,
            problem=ProblemListItem.model_validate(a.problem),
            target_category=a.target_category,
            assigned_at=a.assigned_at,
            completed=a.completed,
        )
        for a in assignments
    ]


@router.post("/{drill_id}/result", response_model=DrillResultResponse)
async def submit_drill_result(
    drill_id: int,
    data: DrillResultCreate,
    db: Annotated[AsyncSession, Depends(get_db)],
    user: Annotated[User, Depends(get_current_user)],
):
    """Submit result for a completed drill."""
    # Get drill assignment
    result = await db.execute(
        select(DrillAssignment).where(
            DrillAssignment.id == drill_id, DrillAssignment.user_id == user.id
        )
    )
    assignment = result.scalar_one_or_none()

    if not assignment:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="Drill assignment not found"
        )

    # Get the session for this drill
    session_result = await db.execute(
        select(Session)
        .options(selectinload(Session.execution_metrics))
        .where(Session.session_token == data.session_token)
    )
    session = session_result.scalar_one_or_none()

    if not session:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="Session not found"
        )

    if not session.submitted_at:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST, detail="Session not yet submitted"
        )

    # Calculate improvement (compare to baseline)
    # For now, just use completion as success
    success = session.completed
    metric_improvement = 0.0  # Would compare to source session metrics

    drill_result = DrillResult(
        assignment_id=assignment.id,
        session_id=session.id,
        success=success,
        metric_improvement=metric_improvement,
    )
    db.add(drill_result)

    # Mark assignment as completed if successful
    if success:
        assignment.completed = True

    await db.flush()
    await db.refresh(drill_result)

    return DrillResultResponse(
        success=drill_result.success,
        metric_improvement=drill_result.metric_improvement,
        completed_at=drill_result.completed_at,
    )
