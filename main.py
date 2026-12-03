"""Atlas of the day, delivered to the scorer.

The picture was drawn offline and stored next to this file. This program
only moves that stored picture into /output/entry.png, creating the folder
when it is missing. It needs no network and behaves the same every run.
"""

import shutil
from pathlib import Path

HERE = Path(__file__).resolve().parent
TARGET = Path("/output/entry.png")


def main():
    TARGET.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(HERE / "entry.png", TARGET)


if __name__ == "__main__":
    main()
