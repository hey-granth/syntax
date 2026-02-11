from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from pydantic import BaseModel
from typing import List, Dict, Any
from datetime import datetime

from app.db.session import get_db
from app.models.typing_session import TypingSession
from app.models.telemetry import TelemetryEvent
from app.models.typing_metrics import TypingMetrics
from app.services.typing_metrics import TypingMetricsComputer

router = APIRouter(tags=["typing-submission"])


class TelemetryEventData(BaseModel):
    event_type: str
    timestamp_ms: int
    character_typed: str | None = None
    is_correct: bool | None = None
    is_backspace: bool = False
    pause_duration_ms: int | None = None
    symbol_type: str | None = None
    payload: Dict[str, Any] = {}


class SubmitTypingSessionRequest(BaseModel):
    session_token: str
    telemetry_events: List[TelemetryEventData]
    snippet_completions: List[
        Dict[str, Any]
    ]  # [{"snippet_id": 1, "completed_at_ms": 60000, ...}]


class SubmitTypingSessionResponse(BaseModel):
    session_id: int
    report_available: bool
    metrics_computed: bool


@router.post("/typing-session/submit", response_model=SubmitTypingSessionResponse)
async def submit_typing_session(
    request: SubmitTypingSessionRequest,
    db: AsyncSession = Depends(get_db),
):
    """
    Submit a completed typing session with all telemetry data.
    Computes metrics and generates report.
    """
    # Get session
    result = await db.execute(
        select(TypingSession).where(
            TypingSession.session_token == request.session_token
        )
    )
    session = result.scalar_one_or_none()

    if not session:
        raise HTTPException(status_code=404, detail="Session not found")

    if session.completed:
        raise HTTPException(status_code=400, detail="Session already submitted")

    # Mark session as completed
    session.submitted_at = datetime.utcnow()
    session.completed = True

    # Calculate actual duration
    if request.telemetry_events:
        max_timestamp = max(e.timestamp_ms for e in request.telemetry_events)
        session.actual_duration_sec = int(max_timestamp / 1000)

    # Store telemetry events
    telemetry_records = []
    for event_data in request.telemetry_events:
        event = TelemetryEvent(
            typing_session_id=session.id,
            event_type=event_data.event_type,
            timestamp_ms=event_data.timestamp_ms,
            character_typed=event_data.character_typed,
            is_correct=event_data.is_correct,
            is_backspace=event_data.is_backspace,
            pause_duration_ms=event_data.pause_duration_ms,
            symbol_type=event_data.symbol_type,
            payload=event_data.payload,
        )
        telemetry_records.append(event)

    db.add_all(telemetry_records)

    # Store snippet completions (update association table)
    from app.models.typing_session import session_snippets

    for completion in request.snippet_completions:
        await db.execute(
            session_snippets.insert().values(
                session_id=session.id,
                snippet_id=completion["snippet_id"],
                sequence_order=completion.get("sequence_order", 0),
                completed_at=datetime.fromtimestamp(
                    completion.get("completed_at_ms", 0) / 1000
                )
                if completion.get("completed_at_ms")
                else None,
                char_count_typed=completion.get("char_count_typed", 0),
                error_count=completion.get("error_count", 0),
            )
        )

    await db.commit()

    # Compute metrics
    metrics_computed = False
    try:
        computer = TypingMetricsComputer(
            events=telemetry_records,
            session_duration_sec=session.actual_duration_sec
            or session.target_duration_sec,
        )

        metrics_data = computer.compute_all_metrics()

        # Store metrics
        metrics = TypingMetrics(session_id=session.id, **metrics_data)

        db.add(metrics)
        await db.commit()
        metrics_computed = True

    except Exception as e:
        print(f"Error computing metrics: {e}")
        # Don't fail the submission if metrics computation fails

    return SubmitTypingSessionResponse(
        session_id=session.id,
        report_available=True,
        metrics_computed=metrics_computed,
    )


@router.get("/typing-session/{session_token}/report")
async def get_session_report(
    session_token: str,
    db: AsyncSession = Depends(get_db),
):
    """
    Get comprehensive analytical report for a completed typing session.
    """
    # Get session with metrics
    result = await db.execute(
        select(TypingSession).where(TypingSession.session_token == session_token)
    )
    session = result.scalar_one_or_none()

    if not session:
        raise HTTPException(status_code=404, detail="Session not found")

    if not session.completed:
        raise HTTPException(status_code=400, detail="Session not completed yet")

    # Get metrics
    result = await db.execute(
        select(TypingMetrics).where(TypingMetrics.session_id == session.id)
    )
    metrics = result.scalar_one_or_none()

    if not metrics:
        raise HTTPException(status_code=404, detail="Metrics not computed yet")

    # Build comprehensive report
    report = {
        "session": {
            "id": session.id,
            "language": session.language,
            "target_duration_sec": session.target_duration_sec,
            "actual_duration_sec": session.actual_duration_sec,
            "started_at": session.started_at.isoformat(),
            "submitted_at": session.submitted_at.isoformat()
            if session.submitted_at
            else None,
            "complexity_progression": {
                "starting": session.starting_complexity,
                "ending": session.ending_complexity,
            },
        },
        "metrics": {
            "speed": {
                "characters_per_minute": metrics.characters_per_minute,
                "words_per_minute": metrics.words_per_minute,
                "wpm_over_time": metrics.wpm_over_time,
            },
            "accuracy": {
                "raw_percent": metrics.raw_accuracy_percent,
                "adjusted_percent": metrics.adjusted_accuracy_percent,
                "accuracy_over_time": metrics.accuracy_over_time,
                "total_characters": metrics.total_characters_typed,
                "correct_characters": metrics.correct_characters,
                "error_characters": metrics.error_characters,
            },
            "errors": {
                "backspace_count": metrics.backspace_count,
                "backspace_density": metrics.backspace_density,
                "error_rate_by_symbol": metrics.error_rate_by_symbol,
                "recovery_efficiency": metrics.recovery_efficiency,
            },
            "timing": {
                "total_pauses": metrics.total_pause_count,
                "average_pause_ms": metrics.average_pause_duration_ms,
                "max_pause_ms": metrics.max_pause_duration_ms,
                "symbol_hesitation": metrics.symbol_hesitation_index,
            },
            "symbol_mastery": {
                "accuracy_by_category": metrics.symbol_accuracy_map,
            },
        },
        "insights": _generate_insights(metrics),
    }

    return report


def _generate_insights(metrics: TypingMetrics) -> Dict[str, Any]:
    """Generate actionable insights from metrics."""
    insights = {
        "strengths": [],
        "weaknesses": [],
        "recommendations": [],
    }

    # Speed insights
    if metrics.words_per_minute >= 50:
        insights["strengths"].append("Excellent typing speed")
    elif metrics.words_per_minute >= 35:
        insights["strengths"].append("Good typing speed")
    else:
        insights["weaknesses"].append("Typing speed needs improvement")
        insights["recommendations"].append(
            "Practice basic typing drills to increase speed"
        )

    # Accuracy insights
    if metrics.adjusted_accuracy_percent >= 95:
        insights["strengths"].append("Very high accuracy")
    elif metrics.adjusted_accuracy_percent >= 90:
        insights["strengths"].append("Good accuracy")
    else:
        insights["weaknesses"].append("Accuracy could be improved")
        insights["recommendations"].append("Focus on accuracy over speed initially")

    # Symbol-specific weaknesses
    if metrics.error_rate_by_symbol:
        high_error_symbols = [
            symbol
            for symbol, rate in metrics.error_rate_by_symbol.items()
            if rate > 0.15  # 15% error rate
        ]
        if high_error_symbols:
            insights["weaknesses"].append(
                f"High error rate on: {', '.join(high_error_symbols)}"
            )
            insights["recommendations"].append(
                f"Practice typing {', '.join(high_error_symbols)} symbols specifically"
            )

    # Pause analysis
    if metrics.average_pause_duration_ms > 500:
        insights["weaknesses"].append("Long pauses between keystrokes")
        insights["recommendations"].append(
            "Work on reducing hesitation and building muscle memory"
        )

    # Recovery efficiency
    if metrics.recovery_efficiency > 1.5:
        insights["weaknesses"].append(
            "Inefficient error recovery (multiple backspaces per error)"
        )
        insights["recommendations"].append("Be more deliberate with corrections")

    return insights
