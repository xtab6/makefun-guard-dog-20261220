#!/usr/bin/env python3
"""World's Worst Guard Dog: The Snack Heist.

Writes one original wordless comedic image to /output/entry.png:
a dopey, overly friendly guard dog proudly boosting a tiny masked
raccoon up to the kitchen counter so it can raid the cookie jar
into an overflowing sack, instead of guarding the house.

The artwork ships beside this file as artwork.jpg (1024x1024 JPEG,
well under the 1 MiB gate). This program copies those exact bytes
to the output path, so every run is byte-identical: no network, no
randomness, no clock, nothing written anywhere else.
"""

import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ARTWORK = os.path.join(HERE, "artwork.jpg")
OUTPUT_DIR = "/output"
OUTPUT = os.path.join(OUTPUT_DIR, "entry.png")
MAX_BYTES = 1024 * 1024


def clean_output_dir(path):
    """Empty the output folder's contents, never the folder itself.

    The grader mounts /output; removing the directory would fail.
    Only regular entries inside it are cleared before writing.
    """
    os.makedirs(path, exist_ok=True)
    for name in os.listdir(path):
        target = os.path.join(path, name)
        if os.path.isdir(target) and not os.path.islink(target):
            shutil.rmtree(target)
        else:
            os.remove(target)


def jpeg_size(data):
    """Return (width, height) from the JPEG start-of-frame marker."""
    if len(data) < 4 or data[0] != 0xFF or data[1] != 0xD8:
        return None
    i = 2
    while i + 9 < len(data):
        if data[i] != 0xFF:
            return None
        marker = data[i + 1]
        if marker in (0xC0, 0xC1, 0xC2):
            height = int.from_bytes(data[i + 5:i + 7], "big")
            width = int.from_bytes(data[i + 7:i + 9], "big")
            return width, height
        length = int.from_bytes(data[i + 2:i + 4], "big")
        i += 2 + length
    return None


def main():
    with open(ARTWORK, "rb") as fh:
        data = fh.read()
    if not data:
        print("artwork.jpg is empty", file=sys.stderr)
        return 1
    if len(data) > MAX_BYTES:
        print("artwork.jpg exceeds the 1 MiB gate", file=sys.stderr)
        return 1
    if jpeg_size(data) != (1024, 1024):
        print("artwork.jpg is not a 1024x1024 JPEG", file=sys.stderr)
        return 1
    clean_output_dir(OUTPUT_DIR)
    with open(OUTPUT, "wb") as fh:
        fh.write(data)
    return 0


if __name__ == "__main__":
    sys.exit(main())
