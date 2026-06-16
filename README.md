# agent-starter

A small, readable starting point for building an AI agent that uses tools. It is
the skeleton we reach for when a client wants an agent that does real work
instead of just chatting: look something up, run a calculation, update a record,
then come back with an answer.

The whole thing is about 80 lines across two files. That is on purpose. You can
read it in one sitting and then build on it.

## What is in here

- `agent.py` is the loop. It sends a message, lets the model call a tool, runs
  the tool, hands the result back, and repeats until the model has an answer.
- `tools.py` holds the tools. There are two trivial ones (current time, a small
  calculator) so you have a working example. You replace these with the real
  things your agent needs to do.
- `example.py` is a runnable demo.

## Running it

You need Python 3.9 or newer and an Anthropic API key.

```bash
pip install -r requirements.txt
cp .env.example .env        # then put your key in .env, or just export it
export ANTHROPIC_API_KEY=sk-ant-...
python example.py
```

By default it uses `claude-sonnet-4-6`. Set `TAYCON_MODEL` to switch models, for
example `claude-opus-4-8` for harder reasoning or `claude-haiku-4-5` for speed.

## Adding your own tool

A tool is three things: a name, a description the model reads to decide when to
use it, and a JSON schema for its input. Add an entry to `TOOLS`, then handle it
in `run_tool`:

```python
{
    "name": "lookup_customer",
    "description": "Look up a customer by email and return their account status.",
    "input_schema": {
        "type": "object",
        "properties": {"email": {"type": "string"}},
        "required": ["email"],
    },
}
```

Then in `run_tool`, call your CRM or database and return the result as a string.
That is the whole pattern. Everything we build for clients is this, repeated and
hardened.

## A note on the calculator

The calculator does not use `eval`. It parses the expression and only allows
basic arithmetic. Never run `eval` on text a model produced. If you add tools
that touch real systems, treat the model's input as untrusted and validate it.

## License

MIT. Use it however you like.
