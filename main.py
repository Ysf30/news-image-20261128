#!/usr/bin/env python3
"""news-image-20261128 entrypoint.

Copies the pre-rendered front page (entry.png, drawn by
build_image.py from the day's researched news) to the grader's
output directory. Standard library only, no network, deterministic:
the same bytes every run.

Run:  MAKEFUN_OUTPUT_DIR=out python3 main.py
"""
import hashlib
import os
import shutil
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
SRC = HERE / "entry.png"
MAX_BYTES = 1_048_576
MAX_SIDE = 1024


def check_png(data):
    """Validate the PNG header, size limits and trailing IEND chunk."""
    if data[:8] != b"\x89PNG\r\n\x1a\n":
        return None
    if not data.endswith(b"IEND\xaeB`\x82"):
        return None
    w = int.from_bytes(data[16:20], "big")
    h = int.from_bytes(data[20:24], "big")
    if w > MAX_SIDE or h > MAX_SIDE:
        return None
    if len(data) > MAX_BYTES:
        return None
    return w, h


def main() -> int:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "out"))
    out_dir.mkdir(parents=True, exist_ok=True)
    data = SRC.read_bytes()
    dims = check_png(data)
    if dims is None:
        print("entry.png failed validation (magic, size or dimensions)",
              file=sys.stderr)
        return 1
    dest = out_dir / "entry.png"
    shutil.copyfile(SRC, dest)
    back = dest.read_bytes()
    if hashlib.sha256(back).hexdigest() != hashlib.sha256(data).hexdigest():
        print("read-back mismatch", file=sys.stderr)
        return 1
    print(f"wrote {dest} ({len(back)} bytes, {dims[0]}x{dims[1]}, "
          f"sha256 {hashlib.sha256(back).hexdigest()[:16]}...)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
