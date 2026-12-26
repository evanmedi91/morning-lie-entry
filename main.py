"""Five More Minutes, Honestly - one sentence for make.fun."""

import os
from pathlib import Path

LINE = (
    "I tell myself 'five more minutes' every morning, then negotiate "
    "like a hostage negotiator who has already lost to the snooze button "
    "and the cold floor."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
