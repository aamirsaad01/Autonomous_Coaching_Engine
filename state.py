"""State schema for the autonomous coaching engine."""

from __future__ import annotations

from datetime import datetime, timezone
from typing import Any, Literal, TypedDict


class DailyCardioMetrics(TypedDict):
    """Cardio data for the current day."""

    duration_min: int
    intensity: str


GraphStatus = Literal[
    "initialised",
    "node1_complete",
    "node2_complete",
    "node3_complete",
    "error",
    "complete",
]


class CoachingState(TypedDict):
    """Runtime state for a user's coaching session.

    Fields:
        user_id: Unique identifier for the user.
        session_id: Unique identifier for the active coaching session.
        created_at: ISO-8601 UTC timestamp for when the session state was created.
        current_goal: User's current fitness/coaching goal.
        daily_cardio_metrics: Dictionary with keys `duration_min` and `intensity`.
        adjusted_lifting_split: Updated lifting split plan after adjustments.
        dietary_restrictions: List of user dietary restrictions/allergies/preferences.
        caloric_target: Daily calorie target for the current plan.
        rolling_meal_plan: Current rolling meal plan representation.
        graph_status: Current workflow status in the LangGraph pipeline.
        agent_errors: Collected non-fatal errors produced by agents/nodes.
        constraint_violations: List of violated coaching constraints/rules.
        plan_history: Chronological history of prior plan snapshots/updates.
    """

    user_id: str
    session_id: str
    created_at: str
    current_goal: str
    daily_cardio_metrics: DailyCardioMetrics
    adjusted_lifting_split: dict[str, Any]
    dietary_restrictions: list[str]
    caloric_target: int
    rolling_meal_plan: dict[str, Any]
    graph_status: GraphStatus
    agent_errors: list[str]
    constraint_violations: list[str]
    plan_history: list[dict[str, Any]]


def get_initial_state(user_id: str, goal: str) -> CoachingState:
    """Build a default, valid `CoachingState` for a new user session."""
    return CoachingState(
        user_id=user_id,
        session_id=f"session_{user_id}",
        created_at=datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        current_goal=goal,
        daily_cardio_metrics={"duration_min": 0, "intensity": "moderate"},
        adjusted_lifting_split={},
        dietary_restrictions=[],
        caloric_target=0,
        rolling_meal_plan={},
        graph_status="initialised",
        agent_errors=[],
        constraint_violations=[],
        plan_history=[],
    )
