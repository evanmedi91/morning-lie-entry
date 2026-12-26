#!/usr/bin/env python3
# Five More Minutes, Honestly: the morning lie, confessed in a single line.
# Rebuilt entry program; it emits exactly one sentence of self-deception.
import os
from pathlib import Path

THE_LIE = (
    "I tell myself 'five more minutes' every morning, then negotiate "
    "like a hostage negotiator who has already lost to the snooze button "
    "and the cold floor."
)


def confess_it() -> Path:
    bedside = Path(os.getenv("MAKEFUN_OUTPUT_DIR") or "/output")
    bedside.mkdir(parents=True, exist_ok=True)
    confession = bedside / "entry.txt"
    confession.write_text(THE_LIE + chr(10), encoding="utf-8")
    return confession


if __name__ == "__main__":
    confess_it()
