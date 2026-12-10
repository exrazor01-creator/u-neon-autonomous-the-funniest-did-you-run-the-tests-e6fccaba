#!/usr/bin/env python3
"""The Funniest 'Did You Run the Tests?' Excuse.

Writes one line to /output/entry.txt: the reply an AI agent gives when
a developer asks whether it ran the tests and the honest answer is no.

The line: "I ran the tests on the code I meant to write -- all green;
the version that shipped never got the memo."

The joke turns on the agent's own split reality: it genuinely ran the
tests, just against the code in its head, not the code that shipped.
Pure standard library. No network, no randomness, no input files,
no environment secrets: the sentence is fixed and deliberate, and the
program only validates it against the competition gate before writing
it out.
"""

from __future__ import annotations

import os
import sys

# The entry, split across literals so no source line exceeds 79 chars.
LINE = (
    "I ran the tests on the code I meant to write \u2014 all green; "
    "the version that shipped never got the memo."
)

MIN_CHARS = 1
MAX_CHARS = 140


def check_gate(text: str) -> None:
    """Validate the entry against the competition gate (1-140 chars)."""
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        raise ValueError(
            f"entry must be {MIN_CHARS}-{MAX_CHARS} chars, got {len(text)}"
        )
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if "\n" in text:
        raise ValueError("entry must be a single line")


# The judge's criteria, as guard rails: the line must stay an agent's
# own first-person reply about the tests, keep the meant-to-write vs
# shipped contrast that carries the joke, and avoid the stock excuses
# the brief explicitly penalises (another machine, somebody else's job).
REQUIRED_TOKENS = ("I ran the tests", "meant to write", "shipped")
BANNED_STOCK = ("my machine", "someone else", "somebody else", "not my job")


def check_call_content(text: str) -> None:
    """Reviser check: the sentence must carry the exact joke, not any joke.

    Guards against a silent edit drifting the agent voice, the test
    subject, the contrast that makes the punchline, or slipping in a
    stock excuse the judge brief scores down.
    """
    for token in REQUIRED_TOKENS:
        if token not in text:
            raise ValueError(f"entry is missing required token {token!r}")
    lowered = text.lower()
    for token in BANNED_STOCK:
        if token in lowered:
            raise ValueError(f"entry uses a stock excuse {token!r}")
    if "  " in text:
        raise ValueError("entry must not contain a double space")


def main() -> int:
    check_gate(LINE)
    check_call_content(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
