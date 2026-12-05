#!/usr/bin/env python3
"""Copy the pre-rendered entry.png to the output directory.

Stdlib only: no third-party imports, no network access.
The image itself is rendered at build time by draw.py (Pillow)
and shipped in this repository as entry.png.
"""
import os
import shutil
import sys


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.png")

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    dest = os.path.join(out_dir, "entry.png")

    shutil.copyfile(source, dest)

    src_size = os.path.getsize(source)
    dst_size = os.path.getsize(dest)
    if src_size != dst_size:
        print(f"size mismatch: {src_size} != {dst_size}", file=sys.stderr)
        return 1

    print(f"wrote {dest} ({dst_size} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
