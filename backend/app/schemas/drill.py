from datetime import datetime
from typing import List
from pydantic import BaseModel
from app.schemas.problem import ProblemListItem


class DrillAssignmentResponse(BaseModel):
    id: int
    problem: ProblemListItem
    target_category: str
    assigned_at: datetime
    completed: bool

    class Config:
        from_attributes = True


class DrillResultCreate(BaseModel):
    session_token: str  # Session where drill was completed


class DrillResultResponse(BaseModel):
    success: bool
    metric_improvement: float
    completed_at: datetime

    class Config:
        from_attributes = True
