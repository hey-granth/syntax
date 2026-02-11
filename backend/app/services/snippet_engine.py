"""
Snippet Engine: Progressive difficulty snippet selection for typing fluency training.
Analyzes user performance and selects appropriate next snippet based on WPM, accuracy, and complexity progression.
"""

from typing import List, Optional
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from app.models.snippet import Snippet


class SnippetEngine:
    """Manages snippet selection with progressive difficulty adjustment."""

    # Complexity progression thresholds
    WPM_THRESHOLD_FOR_INCREASE = 40  # If WPM > 40, consider increasing difficulty
    ACCURACY_THRESHOLD = 0.90  # Need 90%+ accuracy to progress

    def __init__(self, db: AsyncSession):
        self.db = db

    async def get_starting_snippet(self, language: str) -> Snippet:
        """Get the easiest snippet for a language to start a session."""
        result = await self.db.execute(
            select(Snippet)
            .where(Snippet.language == language, Snippet.complexity_level == 1)
            .limit(1)
        )
        snippet = result.scalar_one_or_none()
        if not snippet:
            raise ValueError(f"No starting snippets found for language: {language}")
        return snippet

    async def get_next_snippet(
        self,
        language: str,
        current_complexity: int,
        recent_wpm: float,
        recent_accuracy: float,
        completed_snippet_ids: List[int],
    ) -> Snippet:
        """
        Select next snippet based on performance.

        Args:
            language: Programming language
            current_complexity: Current complexity level (1-10)
            recent_wpm: Words per minute from recent snippets
            recent_accuracy: Accuracy percentage (0-1)
            completed_snippet_ids: List of already completed snippet IDs to avoid repeats

        Returns:
            Next snippet to display
        """
        target_complexity = self._calculate_target_complexity(
            current_complexity, recent_wpm, recent_accuracy
        )

        # Try to get a snippet at target complexity that hasn't been used
        result = await self.db.execute(
            select(Snippet)
            .where(
                Snippet.language == language,
                Snippet.complexity_level == target_complexity,
                Snippet.id.not_in(completed_snippet_ids)
                if completed_snippet_ids
                else True,
            )
            .limit(1)
        )

        snippet = result.scalar_one_or_none()

        # If no unused snippet at this level, try adjacent levels
        if not snippet:
            snippet = await self._get_fallback_snippet(
                language, target_complexity, completed_snippet_ids
            )

        if not snippet:
            # Last resort: repeat a snippet (shouldn't happen in production with enough snippets)
            result = await self.db.execute(
                select(Snippet)
                .where(
                    Snippet.language == language,
                    Snippet.complexity_level == target_complexity,
                )
                .limit(1)
            )
            snippet = result.scalar_one()

        return snippet

    def _calculate_target_complexity(
        self, current: int, wpm: float, accuracy: float
    ) -> int:
        """Determine target complexity based on performance."""
        # Increase difficulty if performing well
        if wpm > self.WPM_THRESHOLD_FOR_INCREASE and accuracy > self.ACCURACY_THRESHOLD:
            return min(10, current + 1)

        # Decrease if struggling (low accuracy)
        if accuracy < 0.75:
            return max(1, current - 1)

        # Maintain current level
        return current

    async def _get_fallback_snippet(
        self, language: str, target_complexity: int, completed_ids: List[int]
    ) -> Optional[Snippet]:
        """Try to find snippet at adjacent complexity levels."""
        for offset in [1, -1, 2, -2]:
            fallback_complexity = target_complexity + offset
            if fallback_complexity < 1 or fallback_complexity > 10:
                continue

            result = await self.db.execute(
                select(Snippet)
                .where(
                    Snippet.language == language,
                    Snippet.complexity_level == fallback_complexity,
                    Snippet.id.not_in(completed_ids) if completed_ids else True,
                )
                .limit(1)
            )
            snippet = result.scalar_one_or_none()
            if snippet:
                return snippet

        return None

    async def get_snippets_by_complexity(
        self, language: str, complexity: int, limit: int = 10
    ) -> List[Snippet]:
        """Get multiple snippets at a specific complexity level."""
        result = await self.db.execute(
            select(Snippet)
            .where(Snippet.language == language, Snippet.complexity_level == complexity)
            .limit(limit)
        )
        return list(result.scalars().all())
