from fastapi import APIRouter, Depends
from sqlalchemy import select, func
from sqlalchemy.ext.asyncio import AsyncSession
from app.db.session import get_db
from app.models.snippet import Snippet, Language

router = APIRouter(tags=["languages"])


@router.get("/languages")
async def get_available_languages(db: AsyncSession = Depends(get_db)):
    """
    Get all available programming languages with snippet counts.
    """
    # Get distinct languages with count of snippets
    result = await db.execute(
        select(
            Snippet.language,
            func.count(Snippet.id).label("snippet_count"),
            func.min(Snippet.complexity_level).label("min_complexity"),
            func.max(Snippet.complexity_level).label("max_complexity"),
        ).group_by(Snippet.language)
    )

    languages = []
    for row in result:
        languages.append(
            {
                "language": row.language,
                "display_name": row.language.title(),
                "snippet_count": row.snippet_count,
                "complexity_range": [row.min_complexity, row.max_complexity],
            }
        )

    return {
        "languages": languages,
        "available_durations": [5, 10, 15],  # minutes
    }
