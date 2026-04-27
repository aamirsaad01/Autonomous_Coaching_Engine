# DAY 3 — Node 2 (Nutrition Solver) + Constraint Validator + FastAPI

**Timeline: Start morning. Should be done by evening (10-12 hours total)**

**Prerequisite: Day 2 must be complete. Node 1 works, graph.py runs without errors.**

---

## CONTEXT: What Day 3 Does

Node 2:
1. Takes `dietary_restrictions` and `caloric_target` from state (written by Node 1)
2. Calls Groq to generate a 3-day meal plan
3. Passes output through a constraint validator (pure Python function)
4. If violations found: append to `constraint_violations`, set status to "error"
5. If clean: update state with `rolling_meal_plan`, append to `plan_history`, status to "node2_complete"

FastAPI:
1. Creates POST /api/v1/coaching/run endpoint
2. Takes JSON input: daily_cardio_metrics, dietary_restrictions
3. Initializes state, calls graph.ainvoke()
4. Returns JSON response

---

## PROMPT 1: Constraint Validator (Pure Function)

**File to create: `validators.py`**

**Paste this EXACTLY:**

```
Create a file called validators.py that:

Define a function validate_meal_plan(
  meal_plan: dict,
  dietary_restrictions: list[str]
) -> tuple[dict, list[str]]:

Inside:
- Initialize violations = []
- Convert meal_plan to string and lowercase: plan_text = str(meal_plan).lower()
- For each restricted_item in dietary_restrictions:
  - Convert to lowercase: restricted_lower = restricted_item.lower()
  - If restricted_lower appears anywhere in plan_text:
    - Append to violations: f"Constraint violation: '{restricted_item}' found in meal plan"
- Return: (meal_plan, violations)

This function is deterministic, stateless, and fully testable. It's the safety net that catches LLM hallucinations.

Add a test at the bottom:
- test_plan = {"day1": "chicken and eggs", "day2": "beef", "day3": "fish"}
- restrictions = ["eggs", "dairy"]
- plan, viols = validate_meal_plan(test_plan, restrictions)
- Assert viols == ["Constraint violation: 'eggs' found in meal plan"]
- Print "Validator test passed"

if __name__ == "__main__": run the test
```

**What you do:**
- Accept the code
- Run: `python validators.py`
- Should see: "Validator test passed"
- If it says the violations list is wrong, ask Cursor to debug it
- Once passing: DONE

This is critical. This function is what makes your system production-ready (relative to a naive LLM).

---

## PROMPT 2: Implement node_nutrition

**File to edit: `graph.py` (add a new function)**

**Paste this into Cursor:**

```
In graph.py, replace the node_nutrition function with this:

Define async function node_nutrition(state: CoachingState) -> dict:

At the top:
- Import: from groq_client import call_groq_sync
- Import: from validators import validate_meal_plan
- Import: json

Inside the function:
- Print: f"[Node 2] Generating meal plan for user {state['user_id']}"
- Extract: caloric_target = state["caloric_target"]
- Extract: restrictions = state["dietary_restrictions"]
- Extract: goal = state["current_goal"]

Create a prompt for Groq:
  f"""The user's goal is: {goal}
  Daily caloric target: {caloric_target} calories
  Dietary restrictions: {', '.join(restrictions)}
  
  Generate a 3-day meal plan. IMPORTANT: Do NOT include any of these items: {', '.join(restrictions)}
  
  Return ONLY this JSON format with no other text:
  {{"day1": "Breakfast: ..., Lunch: ..., Dinner: ...", "day2": "...", "day3": "..."}}"""

Call: response_text = call_groq_sync(prompt)

Try to parse:
- meal_plan = json.loads(response_text)

Validate:
- Import validate_meal_plan from validators
- meal_plan, violations = validate_meal_plan(meal_plan, restrictions)

If violations found:
- Print: f"[Node 2] Constraint violations detected: {violations}"
- Return: {
    "constraint_violations": violations,
    "rolling_meal_plan": {},
    "graph_status": "error",
    "agent_errors": violations
  }

If no violations:
- Print: f"[Node 2] Meal plan validated successfully"
- Append current meal_plan to plan_history: new_history = state["plan_history"] + [meal_plan]
- Return: {
    "rolling_meal_plan": meal_plan,
    "constraint_violations": [],
    "plan_history": new_history,
    "graph_status": "node2_complete",
    "agent_errors": []
  }

Wrap entire body in try/except that catches Exception, prints error, and returns error state with graph_status="error".
```

**What you do:**
- Accept the code
- Run: `python graph.py`
- You should see:
  - "[Node 1]..." (Node 1 runs)
  - "[Node 2]..." (Node 2 runs, calls Groq)
  - "[Node 3]..." (Node 3 placeholder)
  - "[Node 4]..." (Node 4 placeholder)
- If Node 2 says "validated successfully": **GOOD**
- If Node 2 says "violations detected": **ALSO GOOD** (means validator is working)

If errors: ask Cursor to debug.

---

## PROMPT 3: Test node_nutrition with constraint violations

**File to create: `test_day3_validator.py`**

**Paste this:**

```
Create test_day3_validator.py:

Define async test_nutrition_with_violations():
- state = get_initial_state("usr_day3_test", "Lean physique")
- state["daily_cardio_metrics"] = {"duration_min": 45, "intensity": 0.8}
- state["dietary_restrictions"] = ["eggs", "dairy"]  # These will likely appear in Groq's meal plan
- graph = build_graph()
- result = await graph.ainvoke(state, config={"configurable": {"thread_id": "test-day3-v1"}})
- If result["graph_status"] == "error":
    - Print: "✓ Constraint validator caught a violation (as expected)"
    - Print: result["constraint_violations"]
  else:
    - Print: "✓ No violations (meal plan respects restrictions)"
    - Print: result["rolling_meal_plan"]

if __name__ == "__main__": asyncio.run(test_nutrition_with_violations())
```

**What you do:**
- Accept the code
- Run: `python test_day3_validator.py`
- **Expected:** Either violations caught OR plan without violations. Both are correct.
- **Screenshot the output**

---

## PROMPT 4: Conditional Edges (Route on graph_status)

**File to edit: `graph.py` (modify build_graph function)**

**Paste this into Cursor:**

```
In the build_graph() function, after adding edges, add conditional routing:

Define a routing function:
def route_after_node1(state: CoachingState) -> str:
  if state["graph_status"] == "error":
    return "node_nutrition"  # For now, ignore error and continue. Day 4 will have error handler.
  return "node_nutrition"

def route_after_node2(state: CoachingState) -> str:
  if state["graph_status"] == "error":
    return "node_progress"  # For now, skip directly to progress on error
  return "node_progress"

In build_graph(), replace:
  workflow.add_edge("node_workout", "node_nutrition")
  workflow.add_edge("node_nutrition", "node_progress")

With:
  workflow.add_conditional_edges(
    "node_workout",
    route_after_node1,
    {"node_nutrition": "node_nutrition"}
  )
  workflow.add_conditional_edges(
    "node_nutrition",
    route_after_node2,
    {"node_progress": "node_progress"}
  )

This is how LangGraph does conditional routing. The routing function inspects state and decides which node to go to next. For now, both always return the next node. Day 4 will add an error handler node and route there on status=="error".
```

**What you do:**
- Accept the code
- Run: `python graph.py`
- Should still work the same way (always goes node1 → node2 → node3 → node4)
- This is the groundwork for Day 4's error handling

---

## PROMPT 5: FastAPI Wrapper

**File to create: `main.py`**

**Paste this EXACTLY:**

```
Create a file called main.py that:

1. Imports:
   from fastapi import FastAPI, HTTPException
   from pydantic import BaseModel, Field
   import asyncio
   from state import CoachingState, get_initial_state
   from graph import build_graph
   import json

2. Define a Pydantic model for the request:
   class CoachingRequest(BaseModel):
     user_id: str = Field(..., example="usr_abc123")
     current_goal: str = Field(..., example="Achieve lean physique by Q3")
     daily_cardio_metrics: dict = Field(..., example={"duration_min": 45, "intensity": 0.8})
     dietary_restrictions: list[str] = Field(..., example=["eggs", "dairy"])

3. Define a response model:
   class CoachingResponse(BaseModel):
     status: str
     user_id: str
     graph_status: str
     adjusted_lifting_split: dict
     rolling_meal_plan: dict
     constraint_violations: list[str]
     agent_errors: list[str]

4. Create FastAPI app:
   app = FastAPI(title="Autonomous Coaching Engine", version="0.1.0")

5. Add endpoint:
   @app.post("/api/v1/coaching/run", response_model=CoachingResponse)
   async def run_coaching(request: CoachingRequest) -> CoachingResponse:
     try:
       # Initialize state
       state = get_initial_state(request.user_id, request.current_goal)
       state["daily_cardio_metrics"] = request.daily_cardio_metrics
       state["dietary_restrictions"] = request.dietary_restrictions
       
       # Build and run graph
       graph = build_graph()
       config = {"configurable": {"thread_id": request.user_id}}
       result = await graph.ainvoke(state, config=config)
       
       # Return response
       return CoachingResponse(
         status="success",
         user_id=request.user_id,
         graph_status=result["graph_status"],
         adjusted_lifting_split=result.get("adjusted_lifting_split", {}),
         rolling_meal_plan=result.get("rolling_meal_plan", {}),
         constraint_violations=result.get("constraint_violations", []),
         agent_errors=result.get("agent_errors", [])
       )
     except Exception as e:
       raise HTTPException(status_code=500, detail=str(e))

6. Add a health check:
   @app.get("/health")
   async def health():
     return {"status": "ok"}

7. At bottom:
   if __name__ == "__main__":
     import uvicorn
     uvicorn.run(app, host="0.0.0.0", port=8000)
```

**What you do:**
- Accept the code
- Run: `python main.py`
- Should see: "Uvicorn running on http://0.0.0.0:8000"
- In ANOTHER terminal window, test the endpoint:

```bash
curl -X POST http://localhost:8000/api/v1/coaching/run \
  -H "Content-Type: application/json" \
  -d '{
    "user_id": "usr_curl_test",
    "current_goal": "Achieve lean physique",
    "daily_cardio_metrics": {"duration_min": 45, "intensity": 0.8},
    "dietary_restrictions": ["eggs", "dairy"]
  }'
```

- Should get back a JSON response with all the fields
- **SCREENSHOT THIS CURL REQUEST AND RESPONSE**

This is your API endpoint. This is what Day 4 will deploy to the internet.

---

## PROMPT 6: Add /graph/visualize endpoint

**Paste this into Cursor:**

```
In main.py, add this import at the top:
from fastapi.responses import PlainTextResponse

Add this endpoint:
@app.get("/graph/visualize", response_class=PlainTextResponse)
async def visualize_graph():
  """Returns a live Mermaid diagram of the graph structure."""
  graph = build_graph()
  return graph.get_graph().draw_mermaid()

Test it: navigate to http://localhost:8000/graph/visualize in a browser.
You should see a Mermaid diagram source code (starts with "graph TD" or similar).

This is portfolio gold. When you deploy, this endpoint will show your live architecture.
```

**What you do:**
- Accept the code
- In browser: http://localhost:8000/graph/visualize
- Should see Mermaid code
- **Copy this code and paste it into https://mermaid.live to visualize it**
- **SCREENSHOT the live diagram**
- This proves your graph is real

---

## PROMPT 7: Commit Day 3

**Terminal:**

```bash
git add validators.py main.py test_day3_validator.py
git commit -m "Day 3: Node 2 (Nutrition) + constraint validator + FastAPI endpoint"
git push
```

---

## DAY 3 CHECKLIST

Before moving to Day 4:

- [ ] `validators.py` exists and runs without errors
- [ ] Validator test passes
- [ ] `node_nutrition` calls Groq and generates meal plan
- [ ] Constraint validator catches violations when restrictions are in meal plan
- [ ] `main.py` starts without errors on port 8000
- [ ] Curl request to POST /api/v1/coaching/run returns JSON response
- [ ] Response includes all fields: status, user_id, graph_status, adjusted_lifting_split, rolling_meal_plan, constraint_violations, agent_errors
- [ ] /graph/visualize endpoint returns Mermaid code
- [ ] Mermaid diagram renders at https://mermaid.live
- [ ] Git commit pushed

**What you have now:**
- A complete agentic pipeline:
  - Node 1: Takes user input, calls LLM, applies formula, updates state
  - Node 2: Takes state, calls LLM, validates output with deterministic function, updates state
  - Conditional routing: Routes based on graph_status
  - FastAPI: Exposes the graph as an HTTP API
  - Observability: /graph/visualize shows the architecture

This is 75% of a production system. Tomorrow is just deployment.

---

## If Something Breaks

**Validator doesn't catch violations**
→ Check: is the restriction word appearing in the string representation? Try adding `print(f"[Debug] plan_text: {plan_text[:200]}")` to see what we're matching against.

**FastAPI won't start**
→ Check: do you have `from main import app`? Does `build_graph()` work standalone?

**Curl returns 500 error**
→ Check: does `graph.py` have all its imports? Is `groq_client.py` in the same directory?

**Mermaid diagram is empty**
→ Check: does `graph.get_graph()` work? Try calling it directly in a Python REPL: `from graph import build_graph; g = build_graph(); print(g.get_graph().draw_mermaid())`

---

## Important Notes for Day 4

Tomorrow you will:
1. Write a Dockerfile (5 lines)
2. Deploy to AWS EC2 or Render (30 minutes)
3. Update README with live URL (10 minutes)

The code is done. Tomorrow is just packaging and shipping.

**Sleep well. You're almost there.**
