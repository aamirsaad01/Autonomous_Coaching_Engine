"""LangGraph workflow for the autonomous coaching engine."""

import asyncio
from uuid import uuid4

from langgraph.checkpoint.memory import MemorySaver
from langgraph.graph import END, StateGraph
from langgraph.graph.state import CompiledStateGraph

from state import CoachingState, get_initial_state


async def node_workout(state: CoachingState) -> dict:
    """Workout orchestrator node."""
    print(f"Node 1 received user_id={state['user_id']}")
    print("Node 1: Workout Orchestrator")
    # Work around coarse clock resolution in older langgraph checkpoint timestamps.
    await asyncio.sleep(0.01)
    return {"graph_status": "node1_complete"}


async def node_nutrition(state: CoachingState) -> dict:
    """Nutrition solver node."""
    print(f"Node 2 received user_id={state['user_id']}")
    print("Node 2: Nutrition Solver")
    await asyncio.sleep(0.01)
    return {"graph_status": "node2_complete"}


async def node_progress(state: CoachingState) -> dict:
    """Progress evaluator node."""
    print(f"Node 3 received user_id={state['user_id']}")
    print("Node 3: Progress Evaluator")
    await asyncio.sleep(0.01)
    return {"graph_status": "node3_complete"}


async def node_report(state: CoachingState) -> dict:
    """Report generator node."""
    print(f"Node 4 received user_id={state['user_id']}")
    print("Node 4: Report Generator")
    await asyncio.sleep(0.01)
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
