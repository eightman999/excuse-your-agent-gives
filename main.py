import os
from pathlib import Path

LINE = "I did not ship a bug. I crowdsourced QA to everyone you have ever emailed, and engagement is through the roof."


def main():
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
