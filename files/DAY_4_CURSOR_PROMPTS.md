# DAY 4 — Docker + Deployment + Final Polish

**Timeline: Start morning. Should be done by evening (8-10 hours total)**

**Prerequisite: Day 3 must be complete. FastAPI runs locally, all endpoints work.**

---

## CONTEXT: What Day 4 Does

Day 4 has 3 parts:
1. **Docker & .dockerignore** — Package the app in a container
2. **Deployment** — Push to AWS EC2 / Render / Railway (choose ONE)
3. **Polish** — Update README, push to GitHub, add badges

At the end: **a live URL you can show in interviews**

---

## PART 1: DOCKER

### PROMPT 1: Dockerfile

**File to create: `Dockerfile`**

**Paste this EXACTLY:**

```
Create a Dockerfile with multi-stage build:

Stage 1: builder
FROM python:3.11-slim as builder
WORKDIR /build
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

Stage 2: runtime
FROM python:3.11-slim
WORKDIR /app
COPY --from=builder /usr/local/lib/python3.11/site-packages /usr/local/lib/python3.11/site-packages
COPY . .

ENV PYTHONUNBUFFERED=1
EXPOSE 8000

CMD ["python", "main.py"]

Add comments explaining each stage.
```

**What you do:**
- Accept the code
- Verify the Dockerfile looks good (check syntax)
- Terminal: `docker build -t coaching:latest .`
- Should see: "Successfully tagged coaching:latest"
- Test it: `docker run -p 8000:8000 --env GROQ_API_KEY=YOUR_KEY coaching:latest`
- In another terminal: `curl http://localhost:8000/health`
- Should get: `{"status":"ok"}`
- Press Ctrl+C to stop the container
- **DONE with Docker**

---

### PROMPT 2: .dockerignore

**File to create: `.dockerignore`**

**Paste this:**

```
Create a .dockerignore file with:

__pycache__
*.pyc
.git
.gitignore
.env
venv/
.venv/
*.egg-info
.pytest_cache
htmlcov
test_*.py
.DS_Store
.idea
*.log

Comment: "# Reduce image size by excluding unnecessary files"
```

**What you do:**
- Accept the code
- Rebuild Docker: `docker build -t coaching:latest .`
- Should be a bit faster this time (fewer files to copy)

---

## PART 2: DEPLOYMENT (Choose ONE)

You have 3 options. Pick the fastest for you:

- **Option A: AWS EC2** (15 min, but requires AWS account + setup)
- **Option B: Render** (5 min, auto deploys from GitHub, FREE tier available)
- **Option C: Railway** (5 min, auto deploys from GitHub, $5/month minimum)

I'll give you **Option B (Render)** because it's fastest.

---

### OPTION B: Deploy to Render (RECOMMENDED)

#### Step 1: Create Render Account

1. Go to https://render.com
2. Sign up with GitHub (easier)
3. Verify email

#### Step 2: Create Web Service

1. In Render dashboard: Click "New +" → "Web Service"
2. Connect GitHub repo (authorize Render to access your account)
3. Select: coaching-engine (or whatever your repo name is)
4. Settings:
   - Name: `coaching-engine`
   - Environment: `Python 3`
   - Build command: `pip install -r requirements.txt`
   - Start command: `python main.py`
   - Plan: **Free** (this gets you a live URL, limited to 750 hours/month)
5. Add environment variables:
   - Key: `GROQ_API_KEY`
   - Value: (paste your Groq API key from earlier)
6. Click "Create Web Service"

**What you do:**
- Wait 2-3 minutes for the build to complete
- You'll see a URL like: `https://coaching-engine-xxxx.onrender.com`
- **COPY THIS URL**

#### Step 3: Test the Live Endpoint

In terminal (replace with your actual URL):

```bash
curl -X POST https://coaching-engine-xxxx.onrender.com/api/v1/coaching/run \
  -H "Content-Type: application/json" \
  -d '{
    "user_id": "usr_live_test",
    "current_goal": "Achieve lean physique",
    "daily_cardio_metrics": {"duration_min": 45, "intensity": 0.8},
    "dietary_restrictions": ["eggs"]
  }'
```

Should return JSON. If it works:

```bash
curl https://coaching-engine-xxxx.onrender.com/graph/visualize
```

Should return Mermaid diagram source.

**SCREENSHOT BOTH CURL RESPONSES**

---

### ALTERNATIVE: Option A (AWS EC2) — If you want more control

#### Step 1: Launch EC2 Instance

1. Go to https://console.aws.amazon.com/ec2
2. Click "Launch instances"
3. Choose: Ubuntu Server 24.04 LTS (free tier eligible)
4. Instance type: `t3.micro` (free tier eligible)
5. Key pair: Create new, download `.pem` file (save it somewhere safe)
6. Security group: Allow inbound on port 80, 443, 8000 (HTTP, HTTPS, custom)
7. Storage: 20 GB (free tier eligible)
8. Click "Launch instance"
9. Wait for instance to start (1-2 min)

#### Step 2: SSH into instance

```bash
chmod 400 your-key.pem
ssh -i your-key.pem ubuntu@YOUR_PUBLIC_IP
```

(Your public IP is shown in EC2 console)

#### Step 3: Install Docker

```bash
sudo apt update
sudo apt install -y docker.io git
sudo usermod -aG docker ubuntu
exit
ssh -i your-key.pem ubuntu@YOUR_PUBLIC_IP
```

#### Step 4: Clone and run

```bash
git clone https://github.com/YOUR_USERNAME/coaching-engine.git
cd coaching-engine
docker build -t coaching .
docker run -d -p 8000:8000 --env GROQ_API_KEY=YOUR_KEY coaching:latest
```

#### Step 5: Get the URL

```bash
curl http://localhost:8000/health
```

Should return `{"status":"ok"}`. Then, use the public IP:

```bash
curl http://YOUR_PUBLIC_IP:8000/health
```

**Keep the public IP. That's your live URL.**

---

## PART 3: FINAL POLISH

### PROMPT 3: Update README with live deployment

**File to edit: `README.md`**

**Paste this into Cursor:**

```
Update the README.md with:

Replace the "## Status" section with:

## Status

✅ **LIVE**: https://coaching-engine-xxxx.onrender.com

**API Endpoints:**
- `POST /api/v1/coaching/run` — Run the coaching pipeline
- `GET /graph/visualize` — View the architecture diagram (Mermaid)
- `GET /health` — Health check

**Recent commits:**
- Day 1: LangGraph skeleton + state
- Day 2: Node 1 (Workout Orchestrator) + Groq
- Day 3: Node 2 (Nutrition Solver) + constraint validator + FastAPI
- Day 4: Docker + live deployment

## Example Request

```bash
curl -X POST https://coaching-engine-xxxx.onrender.com/api/v1/coaching/run \
  -H "Content-Type: application/json" \
  -d '{
    "user_id": "example_user",
    "current_goal": "Achieve lean physique",
    "daily_cardio_metrics": {"duration_min": 45, "intensity": 0.8},
    "dietary_restrictions": ["eggs", "dairy"]
  }'
```

## Example Response

```json
{
  "status": "success",
  "user_id": "example_user",
  "graph_status": "node2_complete",
  "adjusted_lifting_split": { ... },
  "rolling_meal_plan": { ... },
  "constraint_violations": [],
  "agent_errors": []
}
```

## Architecture

The system is a 4-node LangGraph:

1. **Workout Orchestrator** — Analyzes cardio load, suggests lifting split using Groq
2. **Nutrition Solver** — Generates constraint-aware meal plans; violations caught by deterministic validator
3. **Progress Evaluator** — Tracks goal progress (placeholder in this version)
4. **Report Generator** — Serializes final state for client (placeholder in this version)

### Key Design Decisions

- **LangGraph over LangChain**: Conditional routing via state inspection, not sequential chains
- **Constraint validator as pure function**: Deterministic audit of LLM output, independent of prompt
- **MemorySaver checkpointer**: Enables session persistence; production would use Postgres
- **FastAPI for API gateway**: Type validation via Pydantic, async support for Groq calls

See `/graph/visualize` endpoint for live architecture diagram.

## Tech Stack

- **Orchestration**: LangGraph (agentic AI framework)
- **LLM**: Groq API (ultra-low latency inference)
- **Backend**: FastAPI + Uvicorn
- **Containerization**: Docker + multi-stage build
- **Deployment**: Render.com (free tier)
- **State management**: TypedDict + LangGraph checkpointer

## What I Learned

1. **LLM output is unreliable**: Groq can hallucinate dietary restrictions. A separate validator layer is essential.
2. **State design matters**: 12-field TypedDict forces you to think about what flows between agents. No hidden state.
3. **Conditional routing is powerful**: LangGraph's `add_conditional_edges` lets agents make decisions based on state, not just sequence.
4. **Deployment is non-negotiable**: A live URL is worth 1000 words of explanation.

## Future Work

- [ ] Real USDA API integration (currently mocked)
- [ ] Human-in-the-loop approval before finalizing plans
- [ ] Multi-user sessions with persistent history
- [ ] Structured logging for observability
- [ ] Next.js frontend for UI

## Running Locally

```bash
git clone https://github.com/YOUR_USERNAME/coaching-engine.git
cd coaching-engine
pip install -r requirements.txt
export GROQ_API_KEY=your_key_here
python main.py
# Navigate to http://localhost:8000/docs for Swagger UI
```
```

**What you do:**
- Accept the code
- Update the URL to your actual live endpoint
- Commit: `git add README.md && git commit -m "Day 4: Final polish + live deployment"`
- Push: `git push`

---

### PROMPT 4: Add GitHub badges to README

**Paste this into Cursor:**

```
At the very top of README.md, before the title, add:

[![Python 3.11](https://img.shields.io/badge/Python-3.11-blue)](https://www.python.org/)
[![LangGraph](https://img.shields.io/badge/LangGraph-0.0.47-teal)](https://python.langchain.com/docs/langgraph)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.104-green)](https://fastapi.tiangolo.com/)
[![Groq](https://img.shields.io/badge/Groq-llama--3--70b-orange)](https://groq.com/)
[![Deployed](https://img.shields.io/badge/Status-Live-success)](https://your-live-url-here)

These are just badge images that show your stack. They make the repo look professional.
```

**What you do:**
- Accept the code
- Update the last badge URL to your actual deployed URL
- Commit and push

---

## PROMPT 5: Add a "How to Reproduce" section

**Paste this:**

```
Add a new section to README.md called "## How to Reproduce This Project"

Include:

This project was built in 4 days using LangGraph + Cursor Pro. Reproducibility outline:

**Day 1: LangGraph Skeleton**
- Define TypedDict state with 12 fields (identity, routing, memory)
- Create 4 nodes: workout, nutrition, progress, report
- Wire with StateGraph, add MemorySaver checkpointer
- Test: `python graph.py` (should see all 4 nodes execute)

**Day 2: Node 1 + Groq Integration**
- Implement node_workout to call Groq, apply volume adjustment formula
- Create groq_client.py async wrapper
- Test: `python test_day2.py` (should show 3 different caloric targets)

**Day 3: Node 2 + Validator + FastAPI**
- Implement node_nutrition to call Groq for meal plan
- Create deterministic constraint validator (pure Python)
- Wrap in FastAPI endpoint: POST /api/v1/coaching/run
- Test: `curl localhost:8000/api/v1/coaching/run` (should return JSON)

**Day 4: Docker + Deploy**
- Write Dockerfile with multi-stage build
- Deploy to Render.com (auto-deploys from GitHub)
- Test: `curl https://your-live-url/api/v1/coaching/run`
- Update README with live endpoint

**Total time: 96 hours (40-50 with Cursor Pro)**
```

**What you do:**
- Accept the code
- Commit and push

---

## FINAL CHECKLIST

Before declaring victory:

- [ ] Live endpoint is accessible from internet
- [ ] POST /api/v1/coaching/run returns JSON response
- [ ] GET /graph/visualize returns Mermaid diagram
- [ ] GET /health returns `{"status":"ok"}`
- [ ] Curl requests work from your terminal (screenshot them)
- [ ] Docker image builds without errors
- [ ] README.md has live URL at the top
- [ ] README.md has example request/response
- [ ] README.md has architecture explanation
- [ ] README.md has "What I Learned" section
- [ ] GitHub badges added
- [ ] All code pushed to GitHub
- [ ] Git history shows 4 commits (one per day)

**What you have now:**
- A deployed, live agentic AI system
- A GitHub repo with clear documentation
- A live URL you can show in interviews
- A 4-day sprint log showing how you built it

---

## INTERVIEW STORY (Final version)

You go into the interview and say:

> "I built an autonomous coaching engine in 4 days using LangGraph. It's a multi-agent orchestrator with 4 conditional nodes. The system takes user input — daily cardio metrics and dietary restrictions — and generates a personalized coaching plan across workout and nutrition.
>
> The architecture is: **Workout Orchestrator** calls Groq to suggest a lifting split based on cardio load, applies a volume adjustment formula to prevent overtraining. **Nutrition Solver** generates a meal plan via Groq, but here's the key: a separate **constraint validator** — pure Python, deterministic — audits the LLM's output before it's written to state. This catches violations the LLM would miss.
>
> All nodes communicate through a typed global state. I used LangGraph's checkpointer for persistence, FastAPI for the gateway, and deployed it live on Render. The `/graph/visualize` endpoint renders a live Mermaid diagram of the orchestration.
>
> What I learned: **LLMs are unreliable for guarantees. Separate validation from reasoning.** That's how you go from a chatbot to a production system.
>
> Here's the live endpoint. Here's the GitHub repo. Here's the architecture diagram. All questions?"

That story lands jobs.

---

## If Deployment Fails

**Render says "Build failed"**
→ Check logs in Render dashboard. Usually: missing dependency, wrong port, or secrets not set.
→ Fix: add GROQ_API_KEY environment variable in Render dashboard.

**Docker build fails**
→ Check: does `python main.py` work locally? Does Dockerfile syntax look right?
→ Ask Cursor to debug the Dockerfile.

**Endpoint returns 500 error**
→ Check: are all imports in main.py correct? Does groq_client.py exist?
→ Check: is GROQ_API_KEY set in the environment?

**Endpoint is slow (takes >5 seconds)**
→ Normal. Groq API calls take 2-3 seconds. Nothing to fix.

---

## FINAL COMMIT

```bash
git add .
git commit -m "Day 4: Docker + live deployment + final polish"
git push
```

Check your GitHub repo. The README should be beautiful. The live URL should be visible. The code should be clean.

You're done.

---

## What To Do Next (For Interview Prep)

1. **Record a 2-minute demo video:**
   - Show the live endpoint responding
   - Show /graph/visualize rendering
   - Show the code structure in VS Code
   - Upload to YouTube (unlisted)
   - Link in GitHub README and LinkedIn

2. **Write a technical blog post (optional but powerful):**
   - "Building an Agentic AI System: What I Learned in 4 Days"
   - Explain constraint validation as the key insight
   - Show architecture diagrams
   - Publish on Medium or Dev.to
   - Link from your repo

3. **Practice the interview story:**
   - Tell it to a friend, record yourself, listen back
   - Internalize the key insights (validation, state design, routing)
   - Be ready to dive deeper on any component

4. **Prepare 3 "gotcha" questions for yourself:**
   - "What happens if Groq goes down?"
   - "How would you add human-in-the-loop approval?"
   - "How would you handle 1000 concurrent users?"
   - Have answers ready (not perfect, but thoughtful)

---

## You Made It.

96 hours. Cursor Pro. No excuses. A live, deployed agentic AI system.

The thing that matters now is: **can you tell the story of why you built it this way?**

That's what separates a portfolio project from a *job-winning* portfolio project.

Good luck in your interviews. You've got this.

---

*— Your System Architect*
