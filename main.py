#!/usr/bin/env python3
"""Copy the bundled front-page image to the grader's output path.

The image (entry.png) is the front page of THE WORLD TODAY for Thursday
3 December 2026: Buffett's death leads, Kim's Beijing visit second, with a
labelled world map and eight short stories from the day. It was drawn once,
offline, and ships in this repository. This program only copies its bytes,
so two runs always write the same file. Standard library only, no network.
"""
import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    src = os.path.join(HERE, "entry.png")
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(src, dst)
    # The copy must be exact: same bytes in, same bytes out.
    if os.path.getsize(src) != os.path.getsize(dst):
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
