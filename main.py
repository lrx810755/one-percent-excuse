"""make.fun entry: The One Percent Excuse.

Writes the one-line excuse to entry.txt.
"""

import os
from pathlib import Path

# One line: a laptop's excuse for dying at one percent battery.
# One line, 129 characters, within the 1-200 character limit.
# Entry is 129 chars of a 200-char limit; entry.txt has no trailing newline.
# Verified 2026-12-03: run exits 0, entry.txt byte-exact, no trailing newline.
LINE = "I've been holding one percent for an hour out of spite, and honestly, watching you panic was the best battery life I've ever had."


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
