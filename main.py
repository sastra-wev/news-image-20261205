#!/usr/bin/env python3
"""Copy the pre-rendered entry.png to the output directory.

Stdlib only: no third-party imports, no network access.
The image itself is rendered at build time by draw.py (Pillow)
and shipped in this repository as entry.png.

Before copying, the file is checked against the competition gate:
it must start with the PNG signature and stay under the 1 MiB cap,
so a bad build fails loudly here instead of at grading time.
"""
import os
import shutil
import sys

PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"
MAX_BYTES = 1_048_576


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.png")

    with open(source, "rb") as fh:
        header = fh.read(len(PNG_SIGNATURE))
    if header != PNG_SIGNATURE:
        print("entry.png is not a PNG file", file=sys.stderr)
        return 1

    src_size = os.path.getsize(source)
    if src_size > MAX_BYTES:
        print(f"entry.png too large: {src_size} > {MAX_BYTES}",
              file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    dest = os.path.join(out_dir, "entry.png")

    shutil.copyfile(source, dest)

    dst_size = os.path.getsize(dest)
    if src_size != dst_size:
        print(f"size mismatch: {src_size} != {dst_size}", file=sys.stderr)
        return 1

    print(f"wrote {dest} ({dst_size} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
