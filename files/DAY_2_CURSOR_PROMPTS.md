# DAY 2 — Node 1 (Workout Orchestrator) + Groq Integration

**Timeline: Start morning. Should be done by evening (8-10 hours total)**

**Prerequisite: Day 1 must be complete. Your `graph.py` runs without errors.**

---

## CONTEXT: What Day 2 Does

Node 1 receives `daily_cardio_metrics` from the user and:
1. Calls Groq's LLM to suggest a lifting split
2. Applies the volume adjustment formula: `V_adjusted = max(0, V_base * (1 - 0.35 * intensity))`
3. Updates state with `adjusted_lifting_split` and `caloric_target`
4. Sets `graph_status = "node1_complete"`

This is your first real agent node. Groq will be called here. LLM reasoning happens here.

---

## PROMPT 1: Groq Client Module

**File to create: `groq_client.py`**

**Paste this EXACTLY into Cursor:**

```
Create a file called groq_client.py that:

1. Imports: os, json, dotenv (load_dotenv)
2. Call load_dotenv() at module load

Define an async function call_groq_with_tools(
  prompt: str,
  system_prompt: str = None,
  model: str = "llama-3-70b-8192",
  max_tokens: int = 1024
) -> str:

Inside the function:
- Import: from groq import AsyncGroq
- Create client = AsyncGroq(api_key=os.getenv("GROQ_API_KEY"))
- Build messages list with system_prompt (if provided) and user prompt
- Call: response = await client.chat.completions.create(
    model=model,
    messages=messages,
    max_tokens=max_tokens,
    temperature=0.7
  )
- Extract and return: response.choices[0].message.content

Define a synchronous wrapper function call_groq_sync(...) that:
- Uses asyncio.run() to call the async function
- Returns the response

At the bottom, define a test function that:
- Calls call_groq_sync("What is 2+2?")
- Prints the response

if __name__ == "__main__":
  import asyncio
  asyncio.run(test_function())
```

**What you do:**
- Accept the generated code
- Open terminal: `python groq_client.py`
- You should see Groq's response to "What is 2+2?"
- If it works: **DONE with Groq client**
- If error about API key: check your `.env` file has `GROQ_API_KEY=...` (no spaces)

---

## PROMPT 2: Implement node_workout

**File to edit: `graph.py` (replace the node_workout function)**

**Paste this into Cursor:**

```
In graph.py, replace the node_workout function with this implementation:

Define async function node_workout(state: CoachingState) -> dict:

At the top:
- Import load_dotenv, os
- Import call_groq_sync from groq_client
- Call load_dotenv()

Inside the function:
- Print: f"[Node 1] Processing for user {state['user_id']}"
- Extract: metrics = state["daily_cardio_metrics"]
- Extract: intensity = metrics.get("intensity", 0.5)
- Extract: duration = metrics.get("duration_min", 0)
- Calculate: V_base = duration * 10  (baseline volume)
- Calculate: V_adjusted = max(0, V_base * (1 - 0.35 * intensity))

Create a prompt for Groq like:
  f"""Given the user has done {duration} minutes of cardio at {intensity*100}% intensity,
  suggest a 4-day weight training split. The adjusted lifting volume should be around {V_adjusted} reps.
  Return ONLY a JSON object with keys: days (list of day names), focus (list of muscle groups), reps_target (int).
  Do NOT include markdown or explanations."""

Call: response_text = call_groq_sync(prompt)

Parse the response:
- Try: import json; lifting_split = json.loads(response_text)
- Except: lifting_split = {"error": "Could not parse LLM response", "raw": response_text}

Calculate caloric_target:
- Base: 2000 + (intensity * 500) + (duration * 5)
- Round to nearest 100

Return a dict with:
- "adjusted_lifting_split": lifting_split
- "caloric_target": int(caloric_target)
- "graph_status": "node1_complete"
- "agent_errors": []  (empty, no errors this time)

Print before return: f"[Node 1] Adjusted volume: {V_adjusted}, Caloric target: {caloric_target}"
```

**What you do:**
- Accept the code
- In terminal: `python graph.py`
- Watch the output:
  - Should see: "[Node 1] Processing for user..."
  - Should see: "[Node 1] Adjusted volume: ..." (a number)
  - Should see: "[Node 1] Adjusted volume: ..., Caloric target: ..." (another number)
  - Then Node 2, 3, 4 run (they'll still be placeholders)
  - Final state should show `adjusted_lifting_split` populated with Groq's JSON

If you see Groq's response (a dict with days, focus, reps_target): **SUCCESS**

**If error:**
- "JSON decode error": Groq didn't return valid JSON. That's OK for now — the error dict is fine.
- "API error": Check GROQ_API_KEY in .env
- "Connection error": Check internet; Groq API might be down (rare)

---

## PROMPT 3: Add error handling to node_workout

**Paste this into Cursor:**

```
Modify node_workout to add error handling:

Wrap the entire function body in:
  try:
    [all the existing code]
  except Exception as e:
    print(f"[Node 1 ERROR] {str(e)}")
    return {
      "agent_errors": [str(e)],
      "graph_status": "error",
      "adjusted_lifting_split": {},
      "caloric_target": 0
    }

This way, if Groq fails or JSON parsing breaks, the node doesn't crash — it sets graph_status to "error" and appends the error message.
```

**What you do:**
- Accept the code
- You now have defensive programming in place

---

## PROMPT 4: Test node_workout with mock data

**File to create: `test_day2.py`**

**Paste this:**

```
Create a file test_day2.py that:

1. Imports: asyncio, build_graph, get_initial_state from the modules
2. Define async test_node_workout():
   - Create: state = get_initial_state("usr_day2_test", "Lean physique")
   - Set: state["daily_cardio_metrics"] = {"duration_min": 45, "intensity": 0.8}
   - Import and create: graph = build_graph()
   - Run: result = await graph.ainvoke(state, config={"configurable": {"thread_id": "test-day2"}})
   - Print: result["adjusted_lifting_split"]
   - Print: result["caloric_target"]
   - Assert: result["graph_status"] == "node1_complete"
3. if __name__ == "__main__": asyncio.run(test_node_workout())
```

**What you do:**
- Accept the code
- Run: `python test_day2.py`
- Should see:
  - Groq's lifting_split (JSON object)
  - A caloric_target number (should be > 2000)
  - No errors
- If all good: **SCREENSHOT THE OUTPUT**

---

## PROMPT 5: Test with 3 different cardio intensities

**Paste this into Cursor:**

```
Create a function in test_day2.py called test_three_intensities():

Run the graph 3 times with different cardio_metrics:
1. Intensity 0.3 (light): duration 20 min
2. Intensity 0.7 (moderate): duration 45 min
3. Intensity 0.95 (high): duration 60 min

For each, print:
  - Intensity
  - Duration
  - Resulting V_adjusted (should decrease as intensity goes up)
  - Resulting caloric_target (should increase as both duration and intensity go up)

This proves the formula is working correctly.

Call this function in main instead of test_node_workout.
```

**What you do:**
- Accept the code
- Run: `python test_day2.py`
- Verify that V_adjusted DECREASES as intensity increases (the math is inverted: high intensity = lower lifting volume to avoid overtraining)
- Verify that caloric_target INCREASES with duration
- **SCREENSHOT all 3 results**

---

## PROMPT 6: Commit Day 2

**No code prompt. Just terminal:**

```bash
git add graph.py groq_client.py test_day2.py
git commit -m "Day 2: Node 1 (Workout Orchestrator) + Groq integration + formula"
git push
```

---

## DAY 2 CHECKLIST

Before moving to Day 3:

- [ ] `groq_client.py` exists and `python groq_client.py` returns Groq's response
- [ ] `node_workout` calls Groq and updates state with `adjusted_lifting_split`
- [ ] `node_workout` calculates `caloric_target` correctly
- [ ] `node_workout` sets `graph_status = "node1_complete"`
- [ ] `node_workout` has try/except that sets `graph_status = "error"` on failure
- [ ] `test_day2.py` runs and produces 3 different caloric targets for 3 different intensities
- [ ] V_adjusted decreases as intensity increases
- [ ] Git commit pushed

**What you have now:**
- A working agentic node that:
  - Takes user input (cardio metrics)
  - Calls an LLM (Groq)
  - Applies domain logic (the formula)
  - Updates global state

This is the core pattern you'll repeat for Node 2 tomorrow.

---

## If Something Breaks

**Groq API returns "rate limit exceeded"**
→ Wait 1 minute. Groq free tier has limits. Move on to the next test.

**JSON parsing fails repeatedly**
→ Modify the prompt to Groq to be more explicit:
```
...Return ONLY this exact JSON format with no other text:
{"days": ["Monday", "Tuesday", ...], "focus": ["Chest", ...], "reps_target": 200}
```

**node_workout runs but adjusted_lifting_split is empty**
→ Check: is `call_groq_sync` being called? Add a print statement right before: `print(f"[Debug] Calling Groq with prompt...")`

**Caloric target is 0 or negative**
→ Check the formula: `2000 + (intensity * 500) + (duration * 5)`. If all inputs are 0, result is 2000. If negative, there's a bug in the calculation. Ask Cursor to fix it.

---

## IMPORTANT: Save Your Work

Before you sleep:
- Commit and push to GitHub
- Take a screenshot of `test_day2.py` output
- Note: you now have a working LLM integration. This is the hard part. Node 2 will be similar but with constraint validation added.

**You're 50% done.**

Tomorrow: Node 2 (nutrition) + constraint validator + FastAPI.
