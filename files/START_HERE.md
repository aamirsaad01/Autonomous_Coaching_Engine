# 🚀 4-DAY AI ENGINEER PORTFOLIO PROJECT

## START HERE

You have 96 hours. Cursor Pro. One goal: **build, deploy, win interviews.**

---

## What You're Building

An **Autonomous Coaching Engine** — a multi-agent LangGraph system that:
- Takes user daily cardio metrics + dietary restrictions
- Calls Groq LLM to generate personalized workout and nutrition plans
- Validates LLM outputs via deterministic constraint checker
- Exposes REST API via FastAPI
- Deploys live to the internet
- Shows live architecture diagram via `/graph/visualize` endpoint

**Interview outcome:** "I built an agentic AI orchestrator that's live on the internet. Here's the URL. Here's the live graph diagram. Here's the GitHub repo."

---

## The 4-Day Sprint

| Day | Focus | Hours | Deliverable |
|-----|-------|-------|-------------|
| **Day 1** | LangGraph skeleton + 12-field state | 4-6h | `python graph.py` runs 4 nodes without error |
| **Day 2** | Node 1 (Workout) + Groq integration | 8-10h | Groq API called, state updated, formula applied |
| **Day 3** | Node 2 (Nutrition) + validator + FastAPI | 10-12h | `curl localhost:8000/api/v1/coaching/run` returns JSON |
| **Day 4** | Docker + live deployment + README polish | 8-10h | **Live URL accessible from internet** |

**Total: 30-38 hours of actual work (96 hours real time = 4 days with sleep)**

---

## Prerequisites

1. **Cursor Pro subscription** (you have this)
2. **Groq API key** (free, takes 2 min to get at https://console.groq.com)
3. **GitHub account** (free)
4. **Deployment account** (choose ONE):
   - Render.com (FREE, recommended)
   - AWS (free tier, needs credit card)
   - Railway (paid, $5/month)
5. **Terminal / command line** (Mac/Linux/WSL)

---

## Files You'll Need

Download these from `/mnt/user-data/outputs`:

1. **coaching_engine_brief_v2.tex** — The corrected architecture brief (read once, reference for understanding)
2. **DAY_1_CURSOR_PROMPTS.md** — Copy-paste prompts for Day 1 (5 prompts)
3. **DAY_2_CURSOR_PROMPTS.md** — Copy-paste prompts for Day 2 (6 prompts)
4. **DAY_3_CURSOR_PROMPTS.md** — Copy-paste prompts for Day 3 (7 prompts)
5. **DAY_4_CURSOR_PROMPTS.md** — Copy-paste prompts for Day 4 (5 prompts + deployment steps)

**Read this file first to understand the big picture, then follow each day's prompts in order.**

---

## How to Use the Prompts

Each prompt is a **copy-paste into Cursor Pro**.

1. Open Cursor Pro
2. Create a new project folder: `mkdir coaching-engine && cd coaching-engine`
3. For each prompt:
   - Open the `.md` file (e.g., DAY_1_CURSOR_PROMPTS.md)
   - Copy the prompt text
   - In Cursor: press `Cmd+K` (Mac) or `Ctrl+K` (Windows)
   - Paste the prompt
   - Press Enter
   - Cursor generates code
   - Accept the generated code (don't overthink refinements)
   - Move to next prompt

**Do NOT ask for revisions unless something is clearly broken.** Cursor's first output is usually 80% correct, and refinements burn time.

---

## Daily Structure

### Morning (Start of Each Day)

1. Read the day's `.md` file (5-10 min)
2. Understand what you're building (5 min)
3. Get your Cursor prompts ready (copy into a text editor for easy access)
4. **Start coding:** first prompt → apply → test → next prompt

### Throughout the Day

- **After each prompt:** Run the code. Does it work?
  - YES → Take a screenshot → Move to next prompt
  - NO → Show Cursor the error → Ask it to fix
- **Every 2 hours:** Commit to git with a message like "Progress: Node 1 framework done"
- **Every 4 hours:** Take a 15-minute break

### Evening (End of Each Day)

- All code is written
- All local tests pass
- One final `git commit` with the day number
- `git push` to GitHub
- **Screenshot the proof** (running code, API response, deployed URL)

---

## Critical Rules

### Rule 1: Build Real, or It Doesn't Count

Don't mock what you can avoid. The code must:
- Actually call Groq (not a fake LLM)
- Actually run the graph end-to-end (not a demo)
- Actually deploy to the internet (not just localhost)
- Actually work when you curl it (not just in theory)

### Rule 2: Don't Overthink

- First generated code is usually good enough
- "Perfect" is the enemy of "done"
- You have 96 hours; don't spend 10 hours optimizing Node 1
- Move forward, not backward

### Rule 3: Commit Every 2 Hours

Git history shows your progress. Interviewers read git logs.

```bash
git add .
git commit -m "Day 2 morning: Groq client working"
git push
```

### Rule 4: Screenshot Everything That Works

- Terminal output showing nodes executing
- Curl response from the API
- The live endpoint URL loading
- The /graph/visualize Mermaid diagram

You'll need these for your portfolio / LinkedIn post.

---

## Success Metrics

**Day 1: DONE** when:
- `python graph.py` prints all 4 nodes executing
- Checkpoint is created and printed
- Code is committed to GitHub

**Day 2: DONE** when:
- `python test_day2.py` shows 3 different caloric targets
- V_adjusted formula is applied correctly
- Groq is being called and returning responses

**Day 3: DONE** when:
- `curl localhost:8000/api/v1/coaching/run` returns JSON
- Response includes all required fields
- `/graph/visualize` endpoint returns Mermaid code

**Day 4: DONE** when:
- **Live endpoint is accessible from the internet**
- `curl https://your-live-url/api/v1/coaching/run` works
- GitHub README has the live URL
- All code is pushed and README is polished

---

## The Interview Story

After deployment, practice this:

> "I built an autonomous coaching engine using LangGraph in 4 days. It's a 4-node agentic system that orchestrates personalized workout and nutrition planning.
>
> **The architecture:** Node 1 (Workout Orchestrator) takes your cardio metrics, calls Groq to suggest a lifting split, applies a volume adjustment formula. Node 2 (Nutrition Solver) generates meal plans, but here's the key: a separate **deterministic constraint validator** audits the LLM output before it's written to state. This catches dietary restriction violations that an LLM prompt alone would miss.
>
> **The tech stack:** LangGraph for orchestration, Groq for LLM inference, FastAPI for the API gateway, Docker for containerization, Render for deployment.
>
> **Live right now:** [show URL]. Here's the API endpoint [show curl response]. Here's the live architecture diagram [show /graph/visualize]. Code is on GitHub.
>
> **What I learned:** LLMs are good at reasoning, bad at guarantees. Separate validation from reasoning. That's the difference between a chatbot and a production system."

---

## Troubleshooting

### General Issues

**"I'm stuck on a prompt"**
→ Don't be. Show the error to Cursor, ask it to fix. Move on. You don't have time for perfection.

**"The code doesn't look right"**
→ If it runs without errors, it's right enough. Move forward.

**"I'm behind schedule"**
→ Cut scope. Skip the "nice to have" comments. Focus on: (1) code works, (2) deployed live, (3) GitHub README good.

### Technical Issues

**"Groq API returns 500 error"**
→ Wait a minute. Try again. Groq free tier sometimes throttles.

**"FastAPI won't start"**
→ Check: are all imports correct? Is groq_client.py in the same folder? Ask Cursor to debug.

**"Docker build fails"**
→ Check the Render logs or the docker build output. Paste the error to Cursor.

**"Deployed endpoint is slow"**
→ Normal. Groq calls take 2-3 seconds. That's fine.

---

## What NOT to Do

❌ Don't write unit tests (they don't ship; focus on working code)
❌ Don't build a Next.js frontend (backend is enough; API is the portfolio)
❌ Don't integrate real USDA API (mock data is fine; the point is orchestration, not data)
❌ Don't spend hours on error messages (basic try/except is sufficient)
❌ Don't refactor after Day 1 (move forward; refactoring steals time)

---

## Your Commitment

Before you start: **are you actually going to finish this?**

This is not a "maybe I'll try" project. This is a "I'm committing 96 hours and shipping a live system" project.

If yes:
1. Block off 4 days on your calendar
2. Tell a friend what you're doing (accountability)
3. Download the 4 prompt files
4. Start with Day 1, Prompt 1
5. **Don't stop until you have a live URL**

---

## Your Superpower After This

When you walk into an interview 4 days from now, you will have:

✅ A live, working agentic AI system (deployed to the internet)
✅ A GitHub repo with clear code and architecture (proof)
✅ A live API endpoint (show, don't tell)
✅ A live architecture diagram (demonstrate understanding)
✅ A narrative (explain why you built it this way)
✅ 4 days of disciplined shipping (show you can execute)

That trinity beats 99% of junior portfolios. That's how you get the job.

---

## Let's Go

**Start with:** DAY_1_CURSOR_PROMPTS.md

Read the first section. Copy the first prompt. Paste it into Cursor. Go.

You've got this.

---

*— Your System Architect*

**Last updated:** April 27, 2026
**Est. total time:** 96 hours (30-38 hours actual work)
**Status:** READY TO SHIP
