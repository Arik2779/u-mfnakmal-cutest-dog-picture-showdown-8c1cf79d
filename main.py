"""Cutest Dog Picture Showdown — entry program.

Deterministically copies the bundled dog portrait to /output/entry.png.
Stdlib only, no network, no randomness, no timestamps in the output.
"""

import os
import shutil
import struct

SRC = os.path.join(os.path.dirname(os.path.abspath(__file__)), "assets", "dog.png")
DST = "/output/entry.png"

PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"
EXPECTED_WIDTH = 1024
EXPECTED_HEIGHT = 1024
MAX_SIZE = 1_048_576


def validate_png(path):
    """Verify the source is a real 1024x1024 PNG within the size limit."""
    size = os.path.getsize(path)
    if size > MAX_SIZE:
        raise ValueError(
            f"dog.png is {size} bytes, exceeding the {MAX_SIZE}-byte limit"
        )
    with open(path, "rb") as f:
        header = f.read(33)
    if len(header) < 33 or header[:8] != PNG_SIGNATURE:
        raise ValueError("dog.png is not a PNG file (bad 8-byte signature)")
    length, chunk_type = struct.unpack(">I4s", header[8:16])
    if chunk_type != b"IHDR" or length != 13:
        raise ValueError("dog.png is missing a valid IHDR chunk")
    width, height = struct.unpack(">II", header[16:24])
    if (width, height) != (EXPECTED_WIDTH, EXPECTED_HEIGHT):
        raise ValueError(
            f"dog.png is {width}x{height}, expected "
            f"{EXPECTED_WIDTH}x{EXPECTED_HEIGHT}"
        )


def main():
    validate_png(SRC)
    os.makedirs(os.path.dirname(DST), exist_ok=True)
    shutil.copyfile(SRC, DST)


if __name__ == "__main__":
    main()
