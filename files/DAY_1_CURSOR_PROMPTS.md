# DAY 1 — Core LangGraph + State Setup

**Timeline: Start morning. Should be done by evening (4-6 hours total)**

---

## PROMPT 1: Project Structure & Dependencies

**File to create: `requirements.txt`**

**In Cursor, use Cmd+K (Mac) or Ctrl+K (Windows) and paste this:**

```
Create a requirements.txt file with these packages for a LangGraph agentic AI project:

langgraph==0.0.47
langchain==0.1.20
langchain-groq==0.1.5
langchain-core==0.1.40
fastapi==0.104.1
uvicorn==0.24.0
pydantic==2.5.2
python-dotenv==1.0.0
httpx==0.25.2

Include comment: "# LangGraph + FastAPI + Groq coaching engine"
```

**What you do:**
- Cursor will generate the file
- Accept it
- In terminal: `pip install -r requirements.txt`

---

## PROMPT 2: State TypedDict Definition

**File to create: `state.py`**

**Copy-paste this EXACTLY into Cursor:**

```
Create a Python file called state.py with a TypedDict called CoachingState.

Include these 12 fields with types:

1. user_id: str
2. session_id: str
3. created_at: str (ISO-8601 format, e.g. "2026-04-27T14:30:00Z")
4. current_goal: str
5. daily_cardio_metrics: dict (with keys: duration_min, intensity)
6. adjusted_lifting_split: dict
7. dietary_restrictions: list[str]
8. caloric_target: int
9. rolling_meal_plan: dict
10. graph_status: Literal with values: "initialised", "node1_complete", "node2_complete", "node3_complete", "error", "complete"
11. agent_errors: list[str]
12. constraint_violations: list[str]
13. plan_history: list[dict]

Add docstrings explaining each field. At the bottom, add a function get_initial_state(user_id: str, goal: str) -> CoachingState that returns a CoachingState with default values.
```

**What you do:**
- Accept the generated code
- Check: does `state.py` import TypedDict from typing? (Yes)
- Does it have all 12 fields? (Yes)
- Does `get_initial_state` exist? (Yes)
- If all yes: DONE

---

## PROMPT 3: LangGraph Skeleton with 4 Nodes

**File to create: `graph.py`**

**This is the big one. Paste this EXACTLY:**

```
Create a Python file called graph.py that:

1. Imports: StateGraph, END from langgraph.graph
2. Imports: CoachingState from state.py
3. Imports: MemorySaver from langgraph.checkpoint.memory
4. Imports: asyncio

Define 4 async node functions:
- node_workout(state: CoachingState) -> dict: prints "Node 1: Workout Orchestrator", returns {"graph_status": "node1_complete"}
- node_nutrition(state: CoachingState) -> dict: prints "Node 2: Nutrition Solver", returns {"graph_status": "node2_complete"}
- node_progress(state: CoachingState) -> dict: prints "Node 3: Progress Evaluator", returns {"graph_status": "node3_complete"}
- node_report(state: CoachingState) -> dict: prints "Node 4: Report Generator", returns {"graph_status": "complete"}

Each node should take the full state, print something like "Node X received user_id={state['user_id']}", and return only the keys it modifies.

Create a function build_graph() -> CompiledStateGraph that:
- Creates a StateGraph(CoachingState)
- Adds all 4 nodes with names "node_workout", "node_nutrition", "node_progress", "node_report"
- Adds edges: node_workout → node_nutrition → node_progress → node_report → END
- Creates a checkpointer = MemorySaver()
- Compiles with: graph.compile(checkpointer=checkpointer)
- Returns the compiled graph

Create an async main() function that:
- Imports get_initial_state from state.py
- Creates initial_state = get_initial_state("usr_test_001", "Achieve lean physique")
- Creates graph = build_graph()
- Runs: result = await graph.ainvoke(initial_state, config={"configurable": {"thread_id": "test-session-001"}})
- Prints the result state
- Gets checkpoint: snapshot = graph.get_state({"configurable": {"thread_id": "test-session-001"}})
- Prints snapshot values

At the bottom: if __name__ == "__main__": asyncio.run(main())
```

**What you do:**
- Accept the generated code
- **READ IT.** Does it look reasonable? (Yes/no)
- **Run it:** `python graph.py`
- **Check output:**
  - Should see "Node 1: Workout Orchestrator" printed
  - Then Node 2, 3, 4
  - Then final state dict printed
  - Then checkpoint snapshot printed
- If all 4 node prints appear in order: **SCREENSHOT THIS.** You'll show this in your portfolio.
- If error: look at the error, ask Cursor to fix it (paste error message to Cursor)

---

## PROMPT 4: Create .env File

**File to create: `.env`**

**Paste this:**

```
Create a .env file with these variables (fill in YOUR OWN VALUES):

GROQ_API_KEY=your_groq_api_key_here
ENVIRONMENT=development
LOG_LEVEL=INFO

Add a comment explaining that GROQ_API_KEY should never be committed to git.
```

**What you do:**
- Go to https://console.groq.com/keys
- Copy your API key
- Paste it into `.env` in place of `your_groq_api_key_here`
- **Do NOT commit this file to git** (add `.env` to `.gitignore`)

---

## PROMPT 5: .gitignore File

**File to create: `.gitignore`**

**Paste this:**

```
Create a .gitignore file for a Python project with:

*.pyc
__pycache__/
.env
.venv/
venv/
*.egg-info/
.DS_Store
.idea/
*.log
.pytest_cache/
htmlcov/

Add comment: "# Ignore secrets and cache"
```

**What you do:**
- Accept it
- Done

---

## PROMPT 6: README Skeleton

**File to create: `README.md`**

**Paste this:**

```
Create a README.md with:

# Autonomous Coaching Engine

Multi-agent LangGraph orchestrator with Groq LLM integration.

## Architecture

4-node StateGraph:
1. **Workout Orchestrator** — Analyzes cardio load, suggests lifting split
2. **Nutrition Solver** — Generates constraint-aware meal plans
3. **Progress Evaluator** — Tracks goal progress longitudinally
4. **Report Generator** — Serializes final state for client

## Quick Start

```bash
pip install -r requirements.txt
export GROQ_API_KEY=your_key
python graph.py
```

## Status

- [x] Day 1: Core graph + state
- [ ] Day 2: Node 1 + Groq integration
- [ ] Day 3: Node 2 + validator + FastAPI
- [ ] Day 4: Docker + deploy

**Live Endpoint:** (Coming Day 4)

Add a section:
## What I Built This To Learn

- LangGraph conditional routing and checkpointing
- LLM tool-calling patterns
- Agentic AI orchestration
- Deployment to production
```

**What you do:**
- Accept it
- You'll update this as you progress

---

## END OF DAY 1 CHECKLIST

Before bed, verify:

- [ ] `requirements.txt` exists and dependencies install
- [ ] `state.py` has CoachingState with 12 fields
- [ ] `graph.py` runs without error
- [ ] Terminal shows all 4 nodes executing in order
- [ ] Checkpoint snapshot is printed
- [ ] `.env` has your GROQ_API_KEY
- [ ] `.gitignore` exists
- [ ] `README.md` exists
- [ ] Git repo initialized: `git init` + first commit with message "Day 1: LangGraph skeleton"

**Screenshot the terminal output showing all 4 nodes running.** This is your first proof-of-life.

---

## If Something Breaks

**Error: "module not found langgraph"**
→ Run: `pip install langgraph==0.0.47`

**Error: "CoachingState not defined"**
→ Check: does `state.py` have the imports at the top? Should have `from typing import TypedDict, Literal, Optional`

**Error: "MemorySaver not found"**
→ Check imports in `graph.py`: should be `from langgraph.checkpoint.memory import MemorySaver`

**The graph runs but prints nothing**
→ Check: do the node functions have `print()` statements? If not, ask Cursor to add them.

**For anything else: paste the error into Cursor, ask it to fix the code.**

---

## DONE = Push to GitHub

```bash
git add .
git commit -m "Day 1: LangGraph skeleton + state TypedDict + 4 nodes"
git branch -M main
git remote add origin https://github.com/YOUR_USERNAME/coaching-engine.git
git push -u origin main
```

Go to sleep. You've earned it. Tomorrow: Groq integration.
