"""Core agent loop."""

from __future__ import annotations

from typing import Dict

from .llm import Action, BaseLLM
from .tools import ToolRegistry


class Agent:
    def __init__(self, llm: BaseLLM, tools: ToolRegistry, max_steps: int = 5) -> None:
        self.llm = llm
        self.tools = tools
        self.max_steps = max_steps

    def run(self, objective: str) -> Dict:
        memory: Dict = {"objective": objective, "steps": [], "notes": []}

        for _ in range(self.max_steps):
            action = self.llm.next_action(objective, memory, self.tools.list())
            if action.kind == "final":
                return {
                    "final": action.final_answer or "Done.",
                    "memory": memory,
                }

            if action.kind == "tool":
                observation = self._run_tool(action, memory)
                memory["steps"].append(
                    {
                        "action": {
                            "kind": action.kind,
                            "tool_name": action.tool_name,
                            "tool_input": action.tool_input,
                        },
                        "observation": observation,
                    }
                )
                continue

        return {
            "final": "Stopped after max steps without a final answer.",
            "memory": memory,
        }

    def _run_tool(self, action: Action, memory: Dict) -> str:
        if not action.tool_name:
            return "Error: missing tool name"
        tool = self.tools.get(action.tool_name)
        if not tool:
            return f"Error: unknown tool '{action.tool_name}'"
        return tool.fn(action.tool_input or "", memory)
