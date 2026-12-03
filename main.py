"""A single-sentence unpopular truth about work.

Writes the line to /output/entry.txt, byte-identical on every run.
Validation mirrors the gate: UTF-8, 1-200 characters, one sentence.
"""

import os
from pathlib import Path

TRUTH = (
    "Most meetings exist not to make a decision, but to make sure "
    "nobody owns it alone."
)


def validate(text: str) -> str:
    if not 1 <= len(text) <= 200:
        raise ValueError("entry must be 1-200 characters")
    if text.count(".") + text.count("!") + text.count("?") != 1:
        raise ValueError("entry must be one sentence")
    if not text.endswith("."):
        raise ValueError("entry must end with its only full stop")
    return text


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    Path("/output/entry.txt").write_text(
        validate(TRUTH) + "\n", encoding="utf-8", newline="\n"
    )


if __name__ == "__main__":
    main()
