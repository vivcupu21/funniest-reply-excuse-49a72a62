"""Write the stored one-line excuse to the grader output directory."""

import os
import shutil
from pathlib import Path


def main():
    here = Path(__file__).resolve().parent
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    text = (here / "excuse.txt").read_text(encoding="utf-8").strip()
    if not 1 <= len(text) <= 200:
        raise ValueError("excuse must be 1 to 200 characters")
    out_dir.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(here / "excuse.txt", out_dir / "entry.txt")


if __name__ == "__main__":
    main()
