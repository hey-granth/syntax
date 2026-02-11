from typing import List, Optional
from pydantic import BaseModel


class SubmissionRequest(BaseModel):
    session_token: str
    code: str
    events: List[dict]  # Final telemetry batch


class TestResultResponse(BaseModel):
    passed: bool
    input_data: str
    expected: str
    actual: str
    error: Optional[str] = None


class SubmissionResponse(BaseModel):
    completed: bool
    test_results: List[TestResultResponse]
    metrics_available: bool
