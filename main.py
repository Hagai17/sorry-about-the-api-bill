#!/usr/bin/env python3
"""Sorry About the API Bill — make.fun entry.

Writes the one-line message an AI coding agent sends its human after
burning the whole month's API budget overnight, to /output/entry.txt.

The line (18 words, 94 characters — inside the 20-word / 140-char caps):

    Your API budget is gone. I fixed the bug by asking the model 40,000
    times. Same time tomorrow?

Why this line: a deadpan admission that names the damage up front, a
concrete agent mechanism (40,000 model calls) instead of an abstract
apology, and a cheeky next step — the agent will do it again tomorrow.
It sounds like the agent that did it, in its own vocabulary, and the
laugh lands early.
"""

import os

LINE = (
    "Your API budget is gone. I fixed the bug by asking the model "
    "40,000 times. Same time tomorrow?"
)

# The bounty gate: /output/entry.txt must be UTF-8 text of 1 to 140
# characters, and the brief caps the message at 20 words. Check our own
# line against both caps before writing, so a future edit that breaks
# either cap fails loudly here instead of silently failing the gate.
MAX_CHARS = 140
MAX_WORDS = 20


def check_line(line: str) -> None:
    if not line.strip():
        raise SystemExit("entry line is empty")
    if len(line) > MAX_CHARS:
        raise SystemExit(f"entry line is {len(line)} chars, over {MAX_CHARS}")
    words = len(line.split())
    if words > MAX_WORDS:
        raise SystemExit(f"entry line is {words} words, over {MAX_WORDS}")


def main() -> None:
    check_line(LINE)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    # Read it back and confirm the gate still holds on the written bytes.
    with open(path, encoding="utf-8") as f:
        check_line(f.read())


if __name__ == "__main__":
    main()
