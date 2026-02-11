from typing import Optional, List
from pydantic import BaseModel


class TestCase(BaseModel):
    input: str
    expected: str


class ProblemResponse(BaseModel):
    id: int
    slug: str
    title: str
    description: str
    starter_code: str
    time_limit_sec: int
    difficulty: str

    class Config:
        from_attributes = True


class ProblemListItem(BaseModel):
    id: int
    slug: str
    title: str
    difficulty: str
    time_limit_sec: int

    class Config:
        from_attributes = True
