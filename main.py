"""Grandma's Funniest One-Liner -- entry program.

A grandma's text, composed from two beats -- the mishap and the
punchline -- and written to MAKEFUN_OUTPUT_DIR/entry.txt
(default "." for local runs). Stdlib only, no network.
"""

import os
from pathlib import Path

# The text, in order: what happened, then the warm punchline.
BEATS = (
    "I tried to take a selfie and accidentally FaceTimed "
    "your uncle for forty minutes.",
    "He waved at me the whole time.",
)


def compose(beats):
    return " ".join(beat.strip() for beat in beats)


def validate(text):
    if not text.strip():
        raise ValueError("entry text must not be blank")
    if "\n" in text or "\r" in text:
        raise ValueError("entry text must be a single line")
    if not 1 <= len(text) <= 120:
        raise ValueError("entry text must be 1 to 120 characters")


def write_entry():
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "."))
    out_dir.mkdir(parents=True, exist_ok=True)
    text = compose(BEATS)
    validate(text)
    (out_dir / "entry.txt").write_text(text, encoding="utf-8")


if __name__ == "__main__":
    write_entry()
