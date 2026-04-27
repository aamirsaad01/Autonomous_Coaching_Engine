"""LangGraph workflow for the autonomous coaching engine."""

import asyncio
import json
import os
from uuid import uuid4

from dotenv import load_dotenv
from langgraph.checkpoint.memory import MemorySaver
from langgraph.graph import END, StateGraph
from langgraph.graph.state import CompiledStateGraph

from groq_client import call_groq_sync
from state import CoachingState, get_initial_state

load_dotenv()


def _parse_llm_json(response_text: str) -> object:
    """Strip common markdown fences and parse JSON from Groq output."""
    text = response_text.strip()
    if text.startswith("```"):
        lines = text.split("\n")
        if lines and lines[0].lstrip().startswith("```"):
            lines = lines[1:]
        while lines and lines[-1].strip() == "":
            lines = lines[:-1]
        if lines and lines[-1].strip() == "```":
            lines = lines[:-1]
        text = "\n".join(lines)
    return json.loads(text)


def node_workout(state: CoachingState) -> dict:
    """Workout orchestrator node."""
    try:
        print(f"[Node 1] Processing for user {state['user_id']}")

        metrics = state["daily_cardio_metrics"]
        intensity = metrics.get("intensity", 0.5)
        duration = metrics.get("duration_min", 0)

        V_base = duration * 10
        V_adjusted = max(0, V_base * (1 - 0.35 * intensity))

        prompt = f"""Given the user has done {duration} minutes of cardio at {intensity*100}% intensity,
suggest a 4-day weight training split. The adjusted lifting volume should be around {V_adjusted} reps.
Return ONLY a JSON object with keys: days (list of day names), focus (list of muscle groups), reps_target (int).
Do NOT include markdown or explanations."""

        response_text = call_groq_sync(prompt)  # ← This is sync, good

        try:
            lifting_split = _parse_llm_json(response_text)
        except Exception:
            lifting_split = {"error": "Could not parse LLM response", "raw": response_text}

        caloric_target = 2000 + (intensity * 500) + (duration * 5)
        caloric_target = round(caloric_target / 100) * 100

        print(f"[Node 1] Adjusted volume: {V_adjusted}, Caloric target: {caloric_target}")
        return {
            "adjusted_lifting_split": lifting_split,
            "caloric_target": int(caloric_target),
            "graph_status": "node1_complete",
            "agent_errors": [],
        }
    except Exception as e:
        print(f"[Node 1 ERROR] {str(e)}")
        return {
            "agent_errors": [str(e)],
            "graph_status": "error",
            "adjusted_lifting_split": {},
            "caloric_target": 0,
        }


def node_nutrition(state: CoachingState) -> dict:
    """Nutrition solver node."""
    print(f"Node 2 received user_id={state['user_id']}")
    print("Node 2: Nutrition Solver")
    return {"graph_status": "node2_complete"}


def node_progress(state: CoachingState) -> dict:
    """Progress evaluator node."""
    print(f"Node 3 received user_id={state['user_id']}")
    print("Node 3: Progress Evaluator")
    return {"graph_status": "node3_complete"}


def node_report(state: CoachingState) -> dict:
    """Report generator node."""
    print(f"Node 4 received user_id={state['user_id']}")
    print("Node 4: Report Generator")
    return {"graph_status": "complete"}
def build_graph() -> CompiledStateGraph:
    """Build and compile the coaching workflow graph."""
    graph = StateGraph(CoachingState)

    graph.add_node("node_workout", node_workout)
    graph.add_node("node_nutrition", node_nutrition)
    graph.add_node("node_progress", node_progress)
    graph.add_node("node_report", node_report)

    graph.set_entry_point("node_workout")
    graph.add_edge("node_workout", "node_nutrition")
    graph.add_edge("node_nutrition", "node_progress")
    graph.add_edge("node_progress", "node_report")
    graph.add_edge("node_report", END)

    checkpointer = MemorySaver()
    return graph.compile(checkpointer=checkpointer)


async def main() -> None:
    """Run the graph end-to-end and print result + checkpoint snapshot."""
    initial_state = get_initial_state("usr_test_001", "Achieve lean physique")
    graph = build_graph()

    # Use a unique thread id per run to avoid checkpoint timestamp collisions.
    thread_config = {"configurable": {"thread_id": f"test-session-{uuid4().hex}"}}
    result = await graph.ainvoke(initial_state, config=thread_config)
    print("Result state:", result)

    snapshot = graph.get_state(thread_config)
    print("Snapshot values:", snapshot.values)


if __name__ == "__main__":
    asyncio.run(main())
