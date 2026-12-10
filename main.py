"""Your Mom's Most Repeated Line entry: her voice, word for word.

Writes the line to ``/output/entry.txt`` (or ``$OUTPUT_DIR``) after
validating it against the bounty gate.
"""

import os
from pathlib import Path

# Specific enough that the family hears her saying it again.
LINE = (
    "'Text me when you get there' \u2014 sent before I leave, again at "
    "the gate, and once more while I'm unlocking the door she can "
    "already hear."
)
LIMIT = 200  # gate: 1-200 UTF-8 characters, one line
__all__ = ["LINE", "LIMIT", "entry_text", "save"]


def entry_text() -> str:
    """Return the line after checking it fits the gate exactly."""
    text = LINE.strip()
    if not text:
        raise ValueError("entry must not be blank")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must stay on one line")
    if len(text) > LIMIT:
        raise ValueError(f"entry is {len(text)} chars, limit is {LIMIT}")
    return text


def save(text: str) -> Path:
    """Write the entry where the grader looks for it."""
    folder = Path(os.environ.get("OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    target = folder / "entry.txt"
    target.write_text(text, encoding="utf-8")
    return target


if __name__ == "__main__":
    save(entry_text())
