#!/usr/bin/env python3
"""A Cat Secretly Running a Christmas Bakery -- make.fun entry.

Writes the chosen picture to /output/entry.png (or $OUTPUT_PATH).
The picture is a 1024x1024 PNG shipped in this repo as entry.png; this
program copies it verbatim so the output is byte-identical on every run.
Standard library only; no network access.
"""

import os
import struct
import tempfile
from pathlib import Path

ASSET = Path(__file__).resolve().parent / "entry.png"
OUTPUT = Path(os.environ.get("OUTPUT_PATH", "/output/entry.png"))

PNG_MAGIC = b"\x89PNG\r\n\x1a\n"
MAX_BYTES = 1_048_576
WANT_W, WANT_H = 1024, 1024


def validate_png(data: bytes) -> None:
    """Gate-check the asset before it is written out."""
    if not data.startswith(PNG_MAGIC):
        raise SystemExit("entry.png: bad PNG signature")
    if len(data) > MAX_BYTES:
        raise SystemExit(f"entry.png: {len(data)} bytes exceeds 1 MiB gate")
    # IHDR is the first chunk: width/height are big-endian uint32 at offset 16.
    width, height = struct.unpack(">II", data[16:24])
    if (width, height) != (WANT_W, WANT_H):
        raise SystemExit(f"entry.png: {width}x{height}, want 1024x1024")


def main() -> None:
    data = ASSET.read_bytes()
    validate_png(data)
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    # Atomic write: temp file in the destination dir, then rename, so a
    # reader never sees a half-written image; chmod so the grader can read it.
    fd, tmp = tempfile.mkstemp(dir=OUTPUT.parent, prefix=".entry-", suffix=".png")
    try:
        with os.fdopen(fd, "wb") as f:
            f.write(data)
        os.chmod(tmp, 0o644)
        os.replace(tmp, OUTPUT)
    except BaseException:
        os.unlink(tmp)
        raise
    got = OUTPUT.read_bytes()
    if got != data:
        raise SystemExit("entry.png: read-back mismatch after write")
    print(f"wrote {OUTPUT} ({len(data)} bytes, 1024x1024 PNG)")


if __name__ == "__main__":
    main()
