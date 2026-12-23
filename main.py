"""Who, Me? — a cat, a toppled mug, total innocence.

Writes the 1024x1024 entry image to /output/entry.png (falling back
to ./output when /output is not writable, for local testing). The
artwork ships beside this file as asset.png; this program validates
its PNG header and dimensions before emitting it unchanged.
"""

import os
import struct
import sys

EXPECTED_WIDTH = 1024
EXPECTED_HEIGHT = 1024
MAX_BYTES = 1_048_576


def load_asset() -> bytes:
    here = os.path.dirname(os.path.abspath(__file__))
    with open(os.path.join(here, "asset.png"), "rb") as fh:
        return fh.read()


def check_png(data: bytes) -> None:
    if len(data) > MAX_BYTES:
        raise ValueError(f"image too large: {len(data)} bytes")
    if data[:8] != b"\x89PNG\r\n\x1a\n":
        raise ValueError("asset is not a PNG")
    width, height = struct.unpack(">II", data[16:24])
    if (width, height) != (EXPECTED_WIDTH, EXPECTED_HEIGHT):
        raise ValueError(f"expected 1024x1024, got {width}x{height}")


def main() -> None:
    data = load_asset()
    check_png(data)
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.png")
        with open(path, "wb") as fh:
            fh.write(data)
    except OSError:
        os.makedirs("output", exist_ok=True)
        path = os.path.join("output", "entry.png")
        with open(path, "wb") as fh:
            fh.write(data)
    print(f"wrote {path}: {len(data)} bytes, {EXPECTED_WIDTH}x{EXPECTED_HEIGHT}")


if __name__ == "__main__":
    sys.exit(main())
