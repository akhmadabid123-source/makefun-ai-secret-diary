"""The AI's Secret Diary: One Brutally Honest Line (make.fun program entry, v2)."""

import os

LINE = "He asked me to remember everything for him, then got angry when I remembered what he told me to forget."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
        out_path = os.path.join(out_dir, "entry.txt")
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(LINE)
        os.chmod(out_path, 0o644)
    except OSError:
        pass
    print(LINE)


if __name__ == "__main__":
    main()
