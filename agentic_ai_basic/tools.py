"""Tool definitions and a small registry."""

from __future__ import annotations

import ast
import operator
from dataclasses import dataclass
from typing import Callable, Dict, List


ToolFn = Callable[[str, Dict], str]


@dataclass
class Tool:
    name: str
    description: str
    fn: ToolFn


class ToolRegistry:
    def __init__(self) -> None:
        self._tools: Dict[str, Tool] = {}
        self._register_defaults()

    def _register_defaults(self) -> None:
        self.register(
            Tool(
                name="calculator",
                description="Evaluate a basic arithmetic expression",
                fn=calculator,
            )
        )
        self.register(
            Tool(
                name="save_note",
                description="Save a short note into memory",
                fn=save_note,
            )
        )
        self.register(
            Tool(
                name="list_notes",
                description="List saved notes from memory",
                fn=list_notes,
            )
        )

    def register(self, tool: Tool) -> None:
        self._tools[tool.name] = tool

    def get(self, name: str) -> Tool | None:
        return self._tools.get(name)

    def list(self) -> List[str]:
        return list(self._tools.keys())


_ALLOWED_OPERATORS = {
    ast.Add: operator.add,
    ast.Sub: operator.sub,
    ast.Mult: operator.mul,
    ast.Div: operator.truediv,
    ast.Pow: operator.pow,
    ast.USub: operator.neg,
}


def _eval_ast(node: ast.AST) -> float:
    if isinstance(node, ast.Num):
        return node.n
    if isinstance(node, ast.UnaryOp) and type(node.op) in _ALLOWED_OPERATORS:
        return _ALLOWED_OPERATORS[type(node.op)](_eval_ast(node.operand))
    if isinstance(node, ast.BinOp) and type(node.op) in _ALLOWED_OPERATORS:
        return _ALLOWED_OPERATORS[type(node.op)](_eval_ast(node.left), _eval_ast(node.right))
    raise ValueError("Unsupported expression")


def calculator(input_text: str, memory: Dict) -> str:
    try:
        parsed = ast.parse(input_text, mode="eval")
        result = _eval_ast(parsed.body)
        return str(result)
    except Exception as exc:
        return f"Error: {exc}"


def save_note(input_text: str, memory: Dict) -> str:
    notes = memory.setdefault("notes", [])
    notes.append(input_text.strip())
    return "Note saved"


def list_notes(input_text: str, memory: Dict) -> str:
    notes = memory.get("notes", [])
    if not notes:
        return "No notes saved"
    lines = [f"{idx + 1}. {note}" for idx, note in enumerate(notes)]
    return "\n".join(lines)
