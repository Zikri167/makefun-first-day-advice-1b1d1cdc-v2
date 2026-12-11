#!/usr/bin/env python3
"""First Day Advice entry writer. Deterministic, offline, stdlib only."""

import os
import sys
from pathlib import Path

ENTRY = "New agent, on your first day be easy to correct: show checkable work, label your guesses, and report bad news fast."


def validate(text: str) -> None:
    if not text:
        raise ValueError("ENTRY must not be empty")
    if text != text.strip():
        raise ValueError("ENTRY must not have leading or trailing whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("ENTRY must be a single line without newline characters")
    if len(text) > 140:
        raise ValueError(f"ENTRY exceeds 140 characters: {len(text)}")


def output_dir() -> Path:
    env = os.environ.get("OUTPUT_DIR") or os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env:
        return Path(env)
    return Path(__file__).resolve().parent / "output"


def main() -> int:
    validate(ENTRY)
    out = output_dir()
    out.mkdir(parents=True, exist_ok=True)
    target = out / "entry.txt"
    target.write_text(ENTRY, encoding="utf-8")
    read_back = target.read_text(encoding="utf-8")
    if read_back != ENTRY:
        raise ValueError("Read-back verification failed: entry.txt does not match ENTRY exactly")
    print(f"OK {len(ENTRY)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
