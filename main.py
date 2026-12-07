"""The End Is Nigh: Funniest Doomsday Prediction — make.fun entry.

Writes a single funny one-line doomsday prediction, naming the day
the world ends and a short reason, to /output/entry.txt.

Python 3.13, standard library only. Deterministic: the same line
is written on every run.
"""

import os
from pathlib import Path

# The entry: one sentence, a named end-of-the-world date, and a
# reason that fits the date — leap day comes to collect the time
# humanity borrowed from it.
ENTRY = (
    "The world ends on February 29, 2028, when leap day finally "
    "collects the extra 24 hours humanity borrowed and takes the "
    "whole planet as interest."
)

MAX_CHARS = 200
TERMINATORS = (".", "!", "?")


def validate(text: str) -> None:
    """Enforce the gate: 1-200 chars, one sentence, no hidden newlines."""
    if not text.strip():
        raise SystemExit("entry must not be empty")
    if len(text) > MAX_CHARS:
        raise SystemExit(
            f"entry is {len(text)} characters, over the {MAX_CHARS} limit"
        )
    if any(ch in text for ch in "\r\n"):
        raise SystemExit("entry must be a single line")
    terminators = sum(text.count(t) for t in TERMINATORS)
    if terminators != 1 or not text.endswith(TERMINATORS):
        raise SystemExit("entry must be exactly one sentence")


def main() -> None:
    text = ENTRY.strip()
    validate(text)

    out_path = Path("/output") / "entry.txt"
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(text + "\n", encoding="utf-8")

    print(f"wrote {len(text)} characters to {out_path}")


if __name__ == "__main__":
    main()
