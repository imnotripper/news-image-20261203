#!/usr/bin/env python3
"""news-image-20261203 entry program (Python 3.13, standard library only).

Copies the front-page image entry.png beside this file to /output/entry.png
(or $MAKEFUN_OUTPUT_DIR when set, for local runs), then checks the gate's
limits itself: at most 1 MiB, at most 1024x1024 pixels, a whole PNG.
The image was drawn by render.py in this repository (Pillow, local build)
from 40 dated 3-December stories; this program only copies it, so two
runs write byte-identical files. No network, no randomness, no timestamps.
"""

import os
import shutil
import struct
import sys

MAX_BYTES = 1048576
MAX_DIM = 1024


def check_png(path):
    with open(path, "rb") as f:
        head = f.read(33)
    if len(head) < 29 or head[:8] != b"\x89PNG\r\n\x1a\n":
        raise ValueError("entry.png is not a PNG")
    if head[12:16] != b"IHDR":
        raise ValueError("entry.png has no IHDR chunk")
    width, height = struct.unpack(">II", head[16:24])
    size = os.path.getsize(path)
    if size > MAX_BYTES:
        raise ValueError(f"entry.png is {size} bytes (max {MAX_BYTES})")
    if width > MAX_DIM or height > MAX_DIM:
        raise ValueError(f"entry.png is {width}x{height} (max {MAX_DIM}x{MAX_DIM})")
    return size, width, height


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    size, width, height = check_png(src)
    shutil.copyfile(src, dst)
    with open(src, "rb") as a, open(dst, "rb") as b:
        if a.read() != b.read():
            raise ValueError("copy mismatch")
    print(f"wrote {dst} ({size} bytes, {width}x{height})")


if __name__ == "__main__":
    main()
