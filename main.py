#!/usr/bin/env python3
"""Emit the 29 November 2026 world-news summary image.

The finished picture is stored in this repository as ``entry.png.b64``
(a base64 encoding of the PNG). Running this program decodes that
payload and writes it to ``entry.png`` inside the output directory:
``$MAKEFUN_OUTPUT_DIR`` when it is set, otherwise ``/output``.

Standard library only. No network access. Every run writes the exact
same bytes, because the payload is fixed and nothing about the run
(time, environment, randomness) enters the output.
"""

import base64
import os
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
PAYLOAD = HERE / "entry.png.b64"
PNG_HEADER = b"\x89PNG\r\n\x1a\n"


def decode_payload():
    encoded = PAYLOAD.read_text(encoding="ascii").strip()
    raw = base64.b64decode(encoded, validate=True)
    if not raw.startswith(PNG_HEADER):
        raise ValueError("payload does not decode to a PNG image")
    return raw


def run():
    try:
        raw = decode_payload()
    except Exception as err:
        print(f"error: bad payload in entry.png.b64: {err}", file=sys.stderr)
        return 1
    dest_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    dest_dir.mkdir(parents=True, exist_ok=True)
    dest = dest_dir / "entry.png"
    # Write to a per-process temp file, then atomically replace the destination.
    tmp = dest.with_suffix(f".png.tmp.{os.getpid()}")
    tmp.write_bytes(raw)
    os.replace(tmp, dest)
    print(f"wrote {dest} ({len(raw)} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(run())
