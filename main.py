"""Copy entry.png to the grader output directory (stdlib only).

The image is a finished front page: THE WORLD, Thursday 26 November 2026,
36 stories from 9 regions, drawn in this session and saved as entry.png.
This program only hands the file in; it draws nothing and reads no network.
"""
import os
import shutil
from pathlib import Path

HERE = Path(__file__).resolve().parent
SRC = HERE / "entry.png"
OUT = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "out"))


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(SRC, OUT / "entry.png")


if __name__ == "__main__":
    main()
