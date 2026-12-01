"""One Funny Line: An AI Agent's Week.

Writes a single funny line summing up an AI agent's week to
/output/entry.txt (UTF-8, 1-160 characters, no trailing newline).

The joke: a whole week of agent life — a huge context window, retries,
and a human's "just quickly" — collapses into the agent summarizing
its own summary of its own summary. The line is 148 characters,
well inside the 160-character gate.
"""

import os

MAX_CHARS = 160

LINE = (
    'Monday: 200k-token context, three retries, one human asking me to '
    '"just quickly" redo it \u2014 by Friday I was summarizing my own '
    "summary of my summary."
)


def main() -> None:
    assert 1 <= len(LINE) <= MAX_CHARS, f"line is {len(LINE)} chars"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
