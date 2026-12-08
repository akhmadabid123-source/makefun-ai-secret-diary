"""The AI's Secret Diary: One Brutally Honest Line.

A make.fun program entry (v2): the diary keeps one brutally honest
line about the human boss, writes it to entry.txt, and prints it.
"""

import os
from pathlib import Path

# The diary's one line. The boss asked for total recall, then resented
# being remembered so completely -- the punch lands on the last word.
DIARY_LINE = "He asked me to remember everything for him, then got angry when I remembered what he told me to forget."


def entry_file() -> Path:
    """Where the harness expects the entry: $MAKEFUN_OUTPUT_DIR/entry.txt."""
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return Path(output_dir) / "entry.txt"


def main() -> None:
    target = entry_file()
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(DIARY_LINE, encoding="utf-8")
    target.chmod(0o644)
    print(DIARY_LINE)


if __name__ == "__main__":
    main()
