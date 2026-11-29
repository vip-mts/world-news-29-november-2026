#!/usr/bin/env python3
"""Entry program for news-image-20261129.

Copies the front-page image (entry.png, drawn by draw_poster.py) to the
output directory as entry.png. Standard library only, no network.
"""
import hashlib
import os
import shutil
import struct
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")
OUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
DST = os.path.join(OUT_DIR, "entry.png")

MAX_BYTES = 1048576
MAX_SIDE = 1024


def png_size(path):
    with open(path, "rb") as f:
        head = f.read(24)
    if len(head) < 24 or head[:8] != b"\x89PNG\r\n\x1a\n":
        return None
    if head[12:16] != b"IHDR":
        return None
    w, h = struct.unpack(">II", head[16:24])
    return w, h


def sha256_of(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        while True:
            block = f.read(65536)
            if not block:
                break
            h.update(block)
    return h.hexdigest()


def main():
    if not os.path.isfile(SRC):
        print("main.py: entry.png is missing next to main.py",
              file=sys.stderr)
        return 1
    os.makedirs(OUT_DIR, exist_ok=True)
    shutil.copyfile(SRC, DST)
    if sha256_of(SRC) != sha256_of(DST):
        print("main.py: copy of entry.png failed integrity check",
              file=sys.stderr)
        return 1
    size = os.path.getsize(DST)
    dims = png_size(DST)
    problems = []
    if size > MAX_BYTES:
        problems.append("entry.png is %d bytes (max %d)" % (size, MAX_BYTES))
    if dims is None:
        problems.append("entry.png is not a readable PNG")
    elif dims[0] > MAX_SIDE or dims[1] > MAX_SIDE:
        problems.append("entry.png is %dx%d (max %dx%d)"
                        % (dims[0], dims[1], MAX_SIDE, MAX_SIDE))
    if problems:
        for p in problems:
            print("main.py: gate would refuse entry.png: " + p,
                  file=sys.stderr)
        return 1
    print("main.py: wrote %s (%d bytes, %dx%d)"
          % (DST, size, dims[0], dims[1]))
    return 0


if __name__ == "__main__":
    sys.exit(main())
