from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy import select, desc
from sqlalchemy.ext.asyncio import AsyncSession
from typing import List

from app.db.session import get_db
from app.models.user import User
from app.models.typing_session import TypingSession
from app.models.typing_metrics import TypingMetrics
from app.api.deps import get_current_user

router = APIRouter(tags=["user-history"])


@router.get("/user/typing-history")
async def get_user_typing_history(
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user),
    limit: int = 20,
):
    """
    Get authenticated user's typing session history with metrics.
    """
    # Get user's sessions with metrics
    result = await db.execute(
        select(TypingSession, TypingMetrics)
        .join(TypingMetrics, TypingSession.id == TypingMetrics.session_id, isouter=True)
        .where(
            TypingSession.user_id == current_user.id, TypingSession.completed == True
        )
        .order_by(desc(TypingSession.started_at))
        .limit(limit)
    )

    sessions = []
    for session, metrics in result:
        session_data = {
            "session_id": session.id,
            "session_token": session.session_token,
            "language": session.language,
            "duration_sec": session.target_duration_sec,
            "started_at": session.started_at.isoformat(),
            "complexity_range": [
                session.starting_complexity,
                session.ending_complexity,
            ],
        }

        if metrics:
            session_data["metrics"] = {
                "wpm": metrics.words_per_minute,
                "accuracy": metrics.adjusted_accuracy_percent,
                "backspace_density": metrics.backspace_density,
            }

        sessions.append(session_data)

    return {
        "sessions": sessions,
        "total": len(sessions),
    }


@router.get("/user/typing-stats")
async def get_user_typing_stats(
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    """
    Get aggregated typing statistics for authenticated user.
    """
    # Get all user's completed sessions with metrics
    result = await db.execute(
        select(TypingSession, TypingMetrics)
        .join(TypingMetrics, TypingSession.id == TypingMetrics.session_id)
        .where(
            TypingSession.user_id == current_user.id, TypingSession.completed == True
        )
    )

    sessions_data = list(result)

    if not sessions_data:
        return {
            "total_sessions": 0,
            "languages_practiced": [],
            "overall_stats": None,
        }

    # Aggregate stats
    total_sessions = len(sessions_data)
    languages = set()
    total_wpm = 0
    total_accuracy = 0
    language_stats = {}

    for session, metrics in sessions_data:
        languages.add(session.language)
        total_wpm += metrics.words_per_minute
        total_accuracy += metrics.adjusted_accuracy_percent

        if session.language not in language_stats:
            language_stats[session.language] = {
                "sessions": 0,
                "avg_wpm": 0,
                "avg_accuracy": 0,
                "best_wpm": 0,
            }

        lang_stat = language_stats[session.language]
        lang_stat["sessions"] += 1
        lang_stat["avg_wpm"] += metrics.words_per_minute
        lang_stat["avg_accuracy"] += metrics.adjusted_accuracy_percent
        lang_stat["best_wpm"] = max(lang_stat["best_wpm"], metrics.words_per_minute)

    # Calculate averages
    for lang, stats in language_stats.items():
        stats["avg_wpm"] = round(stats["avg_wpm"] / stats["sessions"], 2)
        stats["avg_accuracy"] = round(stats["avg_accuracy"] / stats["sessions"], 2)

    return {
        "total_sessions": total_sessions,
        "languages_practiced": list(languages),
        "overall_stats": {
            "average_wpm": round(total_wpm / total_sessions, 2),
            "average_accuracy": round(total_accuracy / total_sessions, 2),
        },
        "by_language": language_stats,
    }
