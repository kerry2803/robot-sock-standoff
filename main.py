#!/usr/bin/env python3
"""Wordless standoff: robot vacuum vs one stubborn sock.

Writes entry.png (1024x1024, under 1 MiB) to MAKEFUN_OUTPUT_DIR.
Standard library only; the image ships as base64 text parts.
"""
import base64
import os
import struct
import sys


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    with open(os.path.join(here, "entry_data.txt"), "r", encoding="ascii") as f:
        encoded = "".join(f.read().split())
    png = base64.b64decode(encoded)

    assert png[:8] == b"\x89PNG\r\n\x1a\n", "not a PNG"
    assert png[12:16] == b"IHDR", "missing IHDR chunk"
    width, height = struct.unpack(">II", png[16:24])
    assert width <= 1024 and height <= 1024, (width, height)
    assert len(png) <= 1024 * 1024, len(png)

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.getcwd()
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.png")
    with open(out_path, "wb") as f:
        f.write(png)

    with open(out_path, "rb") as f:
        written = f.read()
    assert written == png, "read-back mismatch"
    print(f"entry.png {width}x{height} {len(png)} bytes -> {out_path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
