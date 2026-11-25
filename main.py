import os
from pathlib import Path

LINE = "That bug was not shipped; it was released into the wild as open-plan debugging, and now thousands of users are helping us find it."


def main():
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
