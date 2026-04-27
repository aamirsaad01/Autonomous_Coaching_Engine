import asyncio
from uuid import uuid4

from graph import build_graph
from state import get_initial_state


def volume_and_calories(duration_min: int, intensity: float) -> tuple[float, int]:
    """Match graph.py node_workout formulas (for display / checks)."""
    v_base = duration_min * 10
    v_adjusted = max(0.0, v_base * (1 - 0.35 * intensity))
    caloric = 2000 + (intensity * 500) + (duration_min * 5)
    caloric = int(round(caloric / 100) * 100)
    return v_adjusted, caloric


async def test_node_workout() -> None:
    state = get_initial_state("usr_day2_test", "Lean physique")
    state["daily_cardio_metrics"] = {"duration_min": 45, "intensity": 0.8}

    graph = build_graph()
    result = await graph.ainvoke(
        state,
        config={"configurable": {"thread_id": "test-day2"}},
    )
    print(result["adjusted_lifting_split"])
    print(result["caloric_target"])
    assert result["graph_status"] == "complete"


async def test_three_intensities() -> None:
    """Run the graph three times with different cardio loads; print metrics."""
    runs = [
        (0.3, 20, "light"),
        (0.7, 45, "moderate"),
        (0.95, 60, "high"),
    ]
    graph = build_graph()

    for intensity, duration_min, label in runs:
        print()
        print(f"--- Run: {label} (intensity={intensity}, duration={duration_min} min) ---")

        state = get_initial_state("usr_day2_test", "Lean physique")
        state["daily_cardio_metrics"] = {
            "duration_min": duration_min,
            "intensity": intensity,
        }
        v_adjusted, _expected_cal = volume_and_calories(duration_min, intensity)

        thread_id = f"test-day2-intensity-{label}-{uuid4().hex[:8]}"
        result = await graph.ainvoke(
            state,
            config={"configurable": {"thread_id": thread_id}},
        )

        caloric_target = result["caloric_target"]

        print(f"  Intensity:      {intensity}")
        print(f"  Duration:       {duration_min} min")
        print(f"  V_adjusted:     {v_adjusted}")
        print(f"  caloric_target: {caloric_target}")
        assert result["graph_status"] == "complete"
        assert caloric_target == _expected_cal


if __name__ == "__main__":
    asyncio.run(test_three_intensities())
