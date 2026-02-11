from datetime import datetime
from typing import Optional
from pydantic import BaseModel


class SessionCreate(BaseModel):
    problem_id: int


class SessionResponse(BaseModel):
    session_token: str
    problem_id: int
    started_at: datetime
    time_limit_sec: int
    is_anonymous: bool

    class Config:
        from_attributes = True


class SessionDetail(BaseModel):
    session_token: str
    problem_id: int
    started_at: datetime
    submitted_at: Optional[datetime]
    completed: bool
    is_anonymous: bool

    class Config:
        from_attributes = True
