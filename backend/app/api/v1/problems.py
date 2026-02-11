from typing import Annotated, List
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from app.db.session import get_db
from app.models.problem import Problem
from app.schemas.problem import ProblemResponse, ProblemListItem

router = APIRouter(prefix="/problems", tags=["problems"])


@router.get("", response_model=List[ProblemListItem])
async def list_problems(
    db: Annotated[AsyncSession, Depends(get_db)], include_drills: bool = False
):
    """List available problems."""
    query = select(Problem)
    if not include_drills:
        query = query.where(Problem.is_drill == False)
    query = query.order_by(Problem.id)

    result = await db.execute(query)
    return list(result.scalars().all())


@router.get("/{problem_id}", response_model=ProblemResponse)
async def get_problem(problem_id: int, db: Annotated[AsyncSession, Depends(get_db)]):
    """Get problem details (without test cases for fairness)."""
    result = await db.execute(select(Problem).where(Problem.id == problem_id))
    problem = result.scalar_one_or_none()

    if not problem:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="Problem not found"
        )

    return problem
