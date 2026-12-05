#!/usr/bin/env python3
"""news-image-20261204 entry: write the day's news image to the output dir.

The repository ships entry.png, a broadsheet front page summing up the
world news of Friday 4 December 2026. This program copies it, byte for
byte, to <output>/entry.png, where <output> is $MAKEFUN_OUTPUT_DIR
outside the grader's container and /output inside it. Before copying it
re-checks the gate's limits (a whole PNG or JPEG, at most 1 MiB and at
most 1024x1024 pixels) and names any limit the picture is past on stderr,
so a local run shows a problem before the entry is submitted.
"""

import hashlib
import os
import shutil
import struct
import sys

MAX_BYTES = 1_048_576
MAX_SIDE = 1024


def picture_size(data):
    """(width, height) of a PNG or JPEG read from its first bytes, else None."""
    if data[:8] == b"\x89PNG\r\n\x1a\n" and data[12:16] == b"IHDR":
        return struct.unpack(">II", data[16:24])
    if data[:3] != b"\xff\xd8\xff":
        return None
    at = 2
    while at + 9 <= len(data) and data[at] == 0xFF:
        marker = data[at + 1]
        if marker == 0xFF:
            at += 1
        elif marker == 0x01 or 0xD0 <= marker <= 0xD8:
            at += 2
        elif 0xC0 <= marker <= 0xCF and marker not in (0xC4, 0xC8, 0xCC):
            height, width = struct.unpack(">HH", data[at + 5:at + 9])
            return width, height
        elif marker in (0xD9, 0xDA):
            return None
        else:
            at += 2 + struct.unpack(">H", data[at + 2:at + 4])[0]
    return None


def refusals(path):
    """One line per gate limit the picture at path is past; [] when it is within them."""
    with open(path, "rb") as fh:
        head = fh.read(4 * 1024 * 1024)
    size = os.path.getsize(path)
    found = []
    if size > MAX_BYTES:
        found.append(f"picture cap: entry.png is {size:,} bytes (max {MAX_BYTES:,})")
    dims = picture_size(head)
    if dims is None:
        found.append("picture: entry.png is neither a PNG nor a JPEG whose size can be read")
    elif dims[0] > MAX_SIDE or dims[1] > MAX_SIDE:
        found.append(f"picture cap: entry.png is {dims[0]}x{dims[1]} pixels (max {MAX_SIDE}x{MAX_SIDE})")
    return found


def digest(path):
    """The sha256 of a file, read in chunks."""
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 16), b""):
            h.update(chunk)
    return h.hexdigest()


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    for line in refusals(src):
        print(line, file=sys.stderr)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(src, dst)
    if digest(dst) != digest(src):
        print("main.py: the copied entry.png does not match the shipped one", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
