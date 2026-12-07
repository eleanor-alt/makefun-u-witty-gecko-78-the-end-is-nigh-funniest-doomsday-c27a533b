"""One-line doomsday prediction for the make.fun bounty
"The End Is Nigh: Funniest Doomsday Prediction".

The entry is a single sentence (1-200 characters, one line) that predicts
how the world ends: leap day collects the extra 24 hours humanity borrowed
and takes the whole planet as interest.

Running this script validates the entry against the competition gate and
writes it to /output/entry.txt.
"""

from pathlib import Path

ENTRY = (
    "The world ends on February 29, 2028, when leap day finally collects "
    "the extra 24 hours humanity borrowed and takes the whole planet as "
    "interest."
)

MAX_CHARS = 200

_SENTENCE_TERMINATORS = ".!?"


def validate(text: str) -> None:
    """Raise ValueError unless *text* satisfies the competition gate."""
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(
            f"entry must be 1-{MAX_CHARS} characters, got {len(text)}"
        )
    if text != text.strip():
        raise ValueError("entry must not have leading or trailing whitespace")
    if "\r" in text or "\n" in text:
        raise ValueError("entry must be a single line")
    if "  " in text:
        raise ValueError("entry must not contain double spaces")
    terminators = [c for c in text if c in _SENTENCE_TERMINATORS]
    if len(terminators) != 1 or not text.endswith(terminators[0]):
        raise ValueError("entry must end with exactly one sentence terminator")


def main() -> None:
    validate(ENTRY)
    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")
    print(f"entry written: {len(ENTRY)} characters")


if __name__ == "__main__":
    main()
