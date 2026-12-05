#!/usr/bin/env python3
"""Ship the prepared phone-screenshot entry to /output/entry.png.

Stdlib only. Validates that the shipped entry.png beside this file is a
real PNG, within 1024x1024 and at most 1 MiB, then copies it out.
An optional argv[1] overrides the destination (used for local checks);
with no argument the destination is exactly /output/entry.png.
"""
import os
import shutil
import struct
import sys

MAX_BYTES = 1024 * 1024
MAX_DIM = 1024
PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"


def png_dimensions(path):
    with open(path, "rb") as fh:
        header = fh.read(24)
    if len(header) < 24 or not header.startswith(PNG_SIGNATURE):
        raise ValueError("entry.png is not a PNG file")
    if header[12:16] != b"IHDR":
        raise ValueError("entry.png has no IHDR chunk")
    width, height = struct.unpack(">II", header[16:24])
    return width, height


def main(argv):
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    dst = argv[1] if len(argv) > 1 else "/output/entry.png"

    if not os.path.isfile(src):
        raise SystemExit(f"missing shipped entry: {src}")
    size = os.path.getsize(src)
    if size == 0 or size > MAX_BYTES:
        raise SystemExit(f"entry.png is {size} bytes; limit is {MAX_BYTES}")
    width, height = png_dimensions(src)
    if not (0 < width <= MAX_DIM and 0 < height <= MAX_DIM):
        raise SystemExit(f"entry.png is {width}x{height}; limit is 1024x1024")

    parent = os.path.dirname(os.path.abspath(dst))
    os.makedirs(parent, exist_ok=True)
    shutil.copyfile(src, dst)
    print(f"wrote {dst}: {width}x{height}, {size} bytes")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
