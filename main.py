#!/usr/bin/env python3
"""Entrypoint: copy entry.png (shipped beside this file) to the output dir.

Checks the gate limits first: PNG, 1024x1024, at most 1 MiB.
Deterministic: the copy is byte-identical every run.
"""

import hashlib
import os
import shutil
import struct


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    outdir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(outdir, exist_ok=True)
    dst = os.path.join(outdir, "entry.png")

    with open(src, "rb") as f:
        data = f.read()
    if len(data) > 1048576:
        raise SystemExit("entry.png is over 1 MiB")
    if data[:8] != b"\x89PNG\r\n\x1a\n":
        raise SystemExit("entry.png is not a PNG")
    w, h = struct.unpack(">II", data[16:24])
    if (w, h) != (1024, 1024):
        raise SystemExit("entry.png is not 1024x1024")

    shutil.copyfile(src, dst)
    with open(dst, "rb") as f:
        copied = f.read()
    digest = hashlib.sha256(copied).hexdigest()
    if digest != hashlib.sha256(data).hexdigest():
        raise SystemExit("copy mismatch")
    print("entry.png %d bytes %dx%d sha256 %s -> %s"
          % (len(data), w, h, digest, dst))


if __name__ == "__main__":
    main()
