from typing import List, Any
from pydantic import BaseModel


class TelemetryEventCreate(BaseModel):
    event_type: str  # keystroke, cursor_move, edit, syntax_check
    timestamp_ms: int  # ms since session start
    payload: dict


class TelemetryBatch(BaseModel):
    session_token: str
    events: List[TelemetryEventCreate]


class TelemetryAck(BaseModel):
    received_count: int
    session_token: str
