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
