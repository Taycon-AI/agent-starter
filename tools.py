"""Example tools for the agent.

These two are deliberately trivial. The point is the shape: each tool is a
dict with a name, a description the model reads, and a JSON schema for its
input. Replace them with the real things your client needs the agent to do,
a CRM lookup, an inventory query, a ticket update, and so on.
"""

import ast
import datetime
import operator


# The list passed straight to the Anthropic API as `tools`.
TOOLS = [
    {
        "name": "get_time",
        "description": "Return the current local date and time as an ISO string.",
        "input_schema": {"type": "object", "properties": {}},
    },
    {
        "name": "calculate",
        "description": "Evaluate a basic arithmetic expression and return the result.",
        "input_schema": {
            "type": "object",
            "properties": {
                "expression": {
                    "type": "string",
                    "description": "An expression like '40 * 2.5' or '(120 - 60) / 3'.",
                }
            },
            "required": ["expression"],
        },
    },
]


def run_tool(name, args):
    """Dispatch a tool call by name and return a string result."""
    if name == "get_time":
        return datetime.datetime.now().isoformat(timespec="seconds")
    if name == "calculate":
        return str(_safe_eval(args["expression"]))
    return f"Unknown tool: {name}"


# A small, safe arithmetic evaluator. We never call eval() on model output.
_OPS = {
    ast.Add: operator.add,
    ast.Sub: operator.sub,
    ast.Mult: operator.mul,
    ast.Div: operator.truediv,
    ast.Pow: operator.pow,
    ast.USub: operator.neg,
}


def _safe_eval(expr):
    def _node(n):
        if isinstance(n, ast.Constant) and isinstance(n.value, (int, float)):
            return n.value
        if isinstance(n, ast.BinOp) and type(n.op) in _OPS:
            return _OPS[type(n.op)](_node(n.left), _node(n.right))
        if isinstance(n, ast.UnaryOp) and type(n.op) in _OPS:
            return _OPS[type(n.op)](_node(n.operand))
        raise ValueError("Only basic arithmetic is allowed.")

    return _node(ast.parse(expr, mode="eval").body)
