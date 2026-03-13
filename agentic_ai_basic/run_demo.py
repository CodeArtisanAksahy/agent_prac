"""CLI entry point for the minimal agent demo."""

from __future__ import annotations

import sys

from .agent import Agent
from .llm import MockLLM
from .tools import ToolRegistry


def main() -> int:
    objective = " ".join(sys.argv[1:]).strip()
    if not objective:
        objective = "Draft a simple 3-step learning plan for Python basics"

    agent = Agent(llm=MockLLM(), tools=ToolRegistry(), max_steps=5)
    result = agent.run(objective)

    print("Objective:")
    print(objective)
    print("\nFinal Answer:")
    print(result["final"])

    # Optional: show trace
    steps = result["memory"].get("steps", [])
    if steps:
        print("\nTrace:")
        for idx, step in enumerate(steps, start=1):
            action = step.get("action", {})
            observation = step.get("observation", "")
            print(f"{idx}. tool={action.get('tool_name')} input={action.get('tool_input')} -> {observation}")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
