#!/usr/bin/env python3
"""Entry for the make.fun bounty "The Cat Clearly Did Not Knock Over That Mug".

The picture ships with the repository as entry.jpg; this program only puts an
exact copy of it at /output/entry.png, which is where the grader looks.
"""
import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.jpg")
OUT_DIR = "/output"
DEST = os.path.join(OUT_DIR, "entry.png")


def main():
    os.makedirs(OUT_DIR, exist_ok=True)
    shutil.copyfile(SRC, DEST)
    size = os.path.getsize(DEST)
    print(f"wrote {DEST} ({size} bytes)")


if __name__ == "__main__":
    main()
