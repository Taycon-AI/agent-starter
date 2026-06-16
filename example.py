"""Run me with: python example.py"""

from agent import run

if __name__ == "__main__":
    question = (
        "A senior consultant spends 2.5 days on each proposal and does 18 a month. "
        "How many days a month is that? Also, what time is it right now?"
    )
    print(run(question))
