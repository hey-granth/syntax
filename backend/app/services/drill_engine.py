from typing import List, Optional
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from app.models.problem import Problem
from app.models.drill import DrillAssignment
from app.services.classifier import Classification


class DrillEngine:
    """
    Assigns drills based on failure classification.

    Drill Assignment Rules:
    - execution_friction -> syntax/typing focused drills
    - cognitive_deadend -> structured decomposition drills
    - mixed -> combination approach

    Drills are:
    - Mutation-based (variations of known problems)
    - Time-boxed (short, focused exercises)
    - Non-novel (no new algorithms required)
    """

    CATEGORY_TO_DRILL_TYPE = {
        "execution_friction": "syntax_fluency",
        "cognitive_deadend": "decomposition",
        "mixed": "mixed",
    }

    async def assign_drill(
        self,
        db: AsyncSession,
        user_id: int,
        session_id: int,
        classification: Classification,
    ) -> Optional[DrillAssignment]:
        """Assign appropriate drill based on classification."""

        if classification.category == "none":
            return None

        drill_category = self.CATEGORY_TO_DRILL_TYPE.get(
            classification.category, "syntax_fluency"
        )

        # Find an appropriate drill problem
        drill_problem = await self._find_drill_problem(db, drill_category, user_id)

        if not drill_problem:
            return None

        # Create assignment
        assignment = DrillAssignment(
            user_id=user_id,
            problem_id=drill_problem.id,
            source_session_id=session_id,
            target_category=classification.category,
        )

        db.add(assignment)
        await db.flush()

        return assignment

    async def _find_drill_problem(
        self, db: AsyncSession, drill_category: str, user_id: int
    ) -> Optional[Problem]:
        """Find a drill problem not yet completed by user."""

        # Get already assigned drill problem IDs for this user
        assigned_query = select(DrillAssignment.problem_id).where(
            DrillAssignment.user_id == user_id
        )
        assigned_result = await db.execute(assigned_query)
        assigned_ids = {row[0] for row in assigned_result.fetchall()}

        # Find available drill
        query = (
            select(Problem)
            .where(
                Problem.is_drill == True,
                Problem.drill_category == drill_category,
                Problem.id.notin_(assigned_ids) if assigned_ids else True,
            )
            .limit(1)
        )

        result = await db.execute(query)
        return result.scalar_one_or_none()

    async def get_user_drills(
        self, db: AsyncSession, user_id: int
    ) -> List[DrillAssignment]:
        """Get all drill assignments for a user."""
        query = (
            select(DrillAssignment)
            .where(DrillAssignment.user_id == user_id)
            .order_by(DrillAssignment.assigned_at.desc())
        )

        result = await db.execute(query)
        return list(result.scalars().all())
