"""Entry for make.fun news-image-20261203.

Copies the bundled front-page image (entry.png), which sums up the
world news of Thursday 3 December 2026, to the output path the
competition names: <output dir>/entry.png.

Standard library only. Deterministic: the same bytes every run.
"""

import os
import shutil
import struct
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "entry.png")

MAX_BYTES = 1_048_576
MAX_DIMENSION = 1024


def check_png(path: str) -> None:
    """Fail loudly if the bundled image breaks the gate limits.

    Verifies the PNG signature, reads the width and height from the
    IHDR chunk, and checks the file size. Pure standard library.
    """
    with open(path, "rb") as f:
        head = f.read(33)
    if head[:8] != b"\x89PNG\r\n\x1a\n":
        raise ValueError("bundled image is not a PNG")
    width, height = struct.unpack(">II", head[16:24])
    if width > MAX_DIMENSION or height > MAX_DIMENSION:
        raise ValueError(f"image is {width}x{height}, over the 1024 limit")
    size = os.path.getsize(path)
    if size > MAX_BYTES:
        raise ValueError(f"image is {size} bytes, over the 1 MiB limit")


def main() -> int:
    check_png(SOURCE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    dest = os.path.join(out_dir, "entry.png")
    shutil.copyfile(SOURCE, dest)
    check_png(dest)
    return 0


if __name__ == "__main__":
    sys.exit(main())
