"""LLM interface and a rule-based mock implementation."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Dict, List, Literal, Optional


ActionKind = Literal["tool", "final"]


@dataclass
class Action:
    kind: ActionKind
    tool_name: Optional[str] = None
    tool_input: Optional[str] = None
    final_answer: Optional[str] = None


class BaseLLM:
    def next_action(self, objective: str, memory: Dict, tool_names: List[str]) -> Action:
        raise NotImplementedError


class MockLLM(BaseLLM):
    """A tiny rule-based policy that mimics an agent's decision loop."""

    def next_action(self, objective: str, memory: Dict, tool_names: List[str]) -> Action:
        objective_l = objective.lower()
        steps = memory.get("steps", [])

        # First move: decide if a tool is needed.
        if not steps:
            if "calculator" in tool_names and self._looks_like_math(objective_l):
                expression = self._extract_expression(objective)
                return Action(kind="tool", tool_name="calculator", tool_input=expression)

            if "save_note" in tool_names and self._wants_saved_output(objective_l):
                return Action(kind="tool", tool_name="save_note", tool_input=objective)

        # If we just used a tool, respond with a final answer.
        if steps and steps[-1].get("action", {}).get("kind") == "tool":
            last_tool = steps[-1].get("action", {}).get("tool_name")
            last_obs = steps[-1].get("observation", "")
            if last_tool == "calculator":
                return Action(kind="final", final_answer=f"Result: {last_obs}")
            if last_tool == "save_note":
                return Action(kind="final", final_answer=self._simple_plan(objective))

        # Default: return a concise plan.
        return Action(kind="final", final_answer=self._simple_plan(objective))

    def _looks_like_math(self, text: str) -> bool:
        return any(op in text for op in ["+", "-", "*", "/", "=", "plus", "minus", "times", "divided"])

    def _extract_expression(self, text: str) -> str:
        # Best effort: keep digits, operators, and parentheses
        allowed = set("0123456789+-*/(). ")
        cleaned = "".join(ch for ch in text if ch in allowed)
        return cleaned.strip() or text.strip()

    def _wants_saved_output(self, text: str) -> bool:
        keywords = ["save", "store", "note", "plan", "draft"]
        return any(k in text for k in keywords)

    def _simple_plan(self, objective: str) -> str:
        return (
            "Here is a simple 3-step plan:\n"
            f"1. Clarify the goal: {objective}\n"
            "2. Break it into small tasks you can finish in 30-60 minutes.\n"
            "3. Review the result and iterate once for improvements."
        )
