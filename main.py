#!/usr/bin/env python3
"""Stick a one-line note on the bathroom mirror.

The note is checked the way a half-awake person would read it:
one line, short enough for a sticky, warm before it is clever.
"""
import pathlib
import sys

# Revised draft: greeting, two sleepy details, then the warm landing.
# Kept as parts so each beat of the joke stays easy to tune.
GREETING = "Morning, gorgeous"
DETAILS = "hair's doing parkour, toothpaste's on your chin, coffee's poured"
LANDING = "adulthood looks great on you"
NOTE = f"{GREETING}: {DETAILS} — {LANDING}."

GATE_LIMIT = 140


def check(note: str) -> str:
    """Mirror-note sanity: single line, non-blank, within the gate."""
    if not note.strip():
        raise ValueError("note is blank")
    if "\n" in note or "\r" in note:
        raise ValueError("note must be one line")
    if len(note) > GATE_LIMIT:
        raise ValueError(f"note is {len(note)} chars, gate is {GATE_LIMIT}")
    return note


def main(argv: list[str]) -> int:
    destination = pathlib.Path(argv[1]) if len(argv) > 1 else pathlib.Path("/output/entry.txt")
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(check(NOTE), encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
