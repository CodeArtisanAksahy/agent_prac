# Agentic AI Basic (Minimal Agent Loop)

A tiny, dependency-free starter project that demonstrates the core parts of an agentic system:

- **Goal**: a natural language objective.
- **Planner**: decides the next action.
- **Tools**: functions the agent can call.
- **Memory**: stores observations across steps.
- **Loop**: repeats plan → act → observe until done.

This version uses a lightweight rule-based **MockLLM** so it runs anywhere. The LLM interface is intentionally simple so you can swap in a real model later.

## Quick Start

```bash
cd "agentic-ai-basic"
python3 -m agentic_ai_basic.run_demo "Create a 3-step study plan for linear algebra"
```

## What You Get

- A minimal **Agent** class with an action loop
- A **ToolRegistry** with a few example tools
- A pluggable **LLM interface** (mocked by default)
- Clear extension points to add real models or more tools

## Example Commands

```bash
python3 -m agentic_ai_basic.run_demo "Calculate 128 * 72 and store the result"
python3 -m agentic_ai_basic.run_demo "Draft a weekend reading plan and save it"
```

## Project Layout

```
agentic-ai-basic/
  README.md
  agentic_ai_basic/
    __init__.py
    agent.py
    llm.py
    tools.py
    run_demo.py
```

## How It Works (In Short)

1. The **Agent** receives an objective and the current memory.
2. The **LLM** returns the next action (use a tool or respond).
3. The **Agent** executes the tool, records the observation, and loops.
4. The loop ends when the LLM returns a final answer or step limit is hit.

## Extending It

- Add tools in `agentic_ai_basic/tools.py`
- Swap `MockLLM` for a real provider in `agentic_ai_basic/llm.py`
- Adjust the agent loop for planning depth, safeguards, or evaluation

---

If you want, tell me what domain you care about (research, support, coding, ops, etc.) and I can tailor the tools and prompts to fit.
