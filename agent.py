"""A minimal but correct tool-use agent loop.

The model gets a question, decides whether it needs a tool, we run the tool,
hand the result back, and repeat until it has an answer or we hit max_steps.
Nothing fancy. It is meant to be read in one sitting and built on.
"""

import os

import anthropic

from tools import TOOLS, run_tool

MODEL = os.environ.get("TAYCON_MODEL", "claude-sonnet-4-6")

DEFAULT_SYSTEM = (
    "You are an operations assistant. Use the tools when they help. "
    "Be direct and show your working when you do a calculation."
)


def run(user_message, system=DEFAULT_SYSTEM, max_steps=8):
    client = anthropic.Anthropic()  # reads ANTHROPIC_API_KEY from the environment
    messages = [{"role": "user", "content": user_message}]

    for _ in range(max_steps):
        response = client.messages.create(
            model=MODEL,
            max_tokens=1024,
            system=system,
            tools=TOOLS,
            messages=messages,
        )
        messages.append({"role": "assistant", "content": response.content})

        if response.stop_reason != "tool_use":
            return _text(response)

        results = []
        for block in response.content:
            if block.type == "tool_use":
                output = run_tool(block.name, block.input)
                results.append(
                    {
                        "type": "tool_result",
                        "tool_use_id": block.id,
                        "content": str(output),
                    }
                )
        messages.append({"role": "user", "content": results})

    return "Stopped before finishing: hit the step limit."


def _text(response):
    return "".join(b.text for b in response.content if b.type == "text").strip()
