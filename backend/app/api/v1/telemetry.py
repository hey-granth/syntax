from typing import Annotated
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from app.db.session import get_db
from app.models.session import Session
from app.models.telemetry import TelemetryEvent
from app.schemas.telemetry import TelemetryBatch, TelemetryAck

router = APIRouter(prefix="/telemetry", tags=["telemetry"])


@router.post("", response_model=TelemetryAck)
async def ingest_telemetry(
    data: TelemetryBatch, db: Annotated[AsyncSession, Depends(get_db)]
):
    """
    Batch ingest telemetry events.
    Raw telemetry is always stored - aggregates are derived, never primary.
    """
    # Verify session exists and is not submitted
    result = await db.execute(
        select(Session).where(Session.session_token == data.session_token)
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

    # Store events
    events = [
        TelemetryEvent(
            session_id=session.id,
            event_type=event.event_type,
            timestamp_ms=event.timestamp_ms,
            payload=event.payload,
        )
        for event in data.events
    ]

    db.add_all(events)

    return TelemetryAck(received_count=len(events), session_token=data.session_token)
