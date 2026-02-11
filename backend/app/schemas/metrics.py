from pydantic import BaseModel


class ExecutionMetricsResponse(BaseModel):
    completed: bool
    time_to_first_valid_ms: int
    edit_churn_ratio: float
    backspace_density: float
    cursor_travel_distance: int
    keystroke_latency_variance: float
    invalid_syntax_time_ms: int
    total_time_ms: int
    test_pass_ratio: float

    class Config:
        from_attributes = True


class FailureClassificationResponse(BaseModel):
    category: str
    signal_breakdown: dict
    confidence: float

    class Config:
        from_attributes = True


class DiagnosticSummary(BaseModel):
    metrics: ExecutionMetricsResponse
    classification: FailureClassificationResponse
    drill_assigned: bool
