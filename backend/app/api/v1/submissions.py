from datetime import datetime, timezone
from typing import Annotated, Optional
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.orm import selectinload
from app.db.session import get_db
from app.models.session import Session
from app.models.telemetry import TelemetryEvent
from app.models.execution_metrics import ExecutionMetrics
from app.models.failure_classification import FailureClassification
from app.models.user import User
from app.schemas.submission import (
    SubmissionRequest,
    SubmissionResponse,
    TestResultResponse,
)
from app.services.evaluator import Evaluator
from app.services.metrics import MetricsComputer
from app.services.classifier import FailureClassifier
from app.services.drill_engine import DrillEngine
from app.api.deps import get_current_user_optional

router = APIRouter(prefix="/submit", tags=["submissions"])

evaluator = Evaluator()
metrics_computer = MetricsComputer()
classifier = FailureClassifier()
drill_engine = DrillEngine()


@router.post("", response_model=SubmissionResponse)
async def submit(
    data: SubmissionRequest,
    db: Annotated[AsyncSession, Depends(get_db)],
    user: Annotated[Optional[User], Depends(get_current_user_optional)],
):
    """
    Submit code and final telemetry batch.
    Triggers evaluation pipeline: evaluate -> compute metrics -> classify -> assign drills.
    """
    # Get session with problem
    result = await db.execute(
        select(Session)
        .options(selectinload(Session.problem))
        .where(Session.session_token == data.session_token)
    )
    session = result.scalar_one_or_none()

    if not session:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="Session not found"
        )

    if session.submitted_at:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST, detail="Session already submitted"
        )

    # Store final telemetry batch
    for event in data.events:
        db.add(
            TelemetryEvent(
                session_id=session.id,
                event_type=event.get("event_type", "unknown"),
                timestamp_ms=event.get("timestamp_ms", 0),
                payload=event.get("payload", {}),
            )
        )

    # Update session
    session.final_code = data.code
    session.submitted_at = datetime.now(timezone.utc)

    # Evaluate code
    test_cases = session.problem.test_cases or []
    all_passed, test_results = evaluator.evaluate(data.code, test_cases)
    test_pass_ratio = evaluator.calculate_pass_ratio(test_results)

    session.completed = all_passed

    # Get all telemetry for this session
    tel_result = await db.execute(
        select(TelemetryEvent).where(TelemetryEvent.session_id == session.id)
    )
    all_events = [
        {
            "event_type": e.event_type,
            "timestamp_ms": e.timestamp_ms,
            "payload": e.payload,
        }
        for e in tel_result.scalars().all()
    ]

    # Compute metrics
    computed = metrics_computer.compute(all_events, all_passed, test_pass_ratio)

    metrics = ExecutionMetrics(
        session_id=session.id,
        completed=computed.completed,
        time_to_first_valid_ms=computed.time_to_first_valid_ms,
        edit_churn_ratio=computed.edit_churn_ratio,
        backspace_density=computed.backspace_density,
        cursor_travel_distance=computed.cursor_travel_distance,
        keystroke_latency_variance=computed.keystroke_latency_variance,
        invalid_syntax_time_ms=computed.invalid_syntax_time_ms,
        total_time_ms=computed.total_time_ms,
        test_pass_ratio=computed.test_pass_ratio,
    )
    db.add(metrics)

    # Classify failure
    classification = classifier.classify(computed)

    failure_class = FailureClassification(
        session_id=session.id,
        category=classification.category,
        signal_breakdown=classification.signal_breakdown,
        confidence=classification.confidence,
    )
    db.add(failure_class)

    # Assign drill if authenticated and failure detected
    drill_assigned = False
    if user and classification.category != "none":
        drill = await drill_engine.assign_drill(db, user.id, session.id, classification)
        drill_assigned = drill is not None

    await db.flush()

    return SubmissionResponse(
        completed=all_passed,
        test_results=[
            TestResultResponse(
                passed=r.passed,
                input_data=r.input_data,
                expected=r.expected,
                actual=r.actual,
                error=r.error,
            )
            for r in test_results
        ],
        metrics_available=True,
    )
