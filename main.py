"""Entry program for the news-image-20261129 bounty.

Copies the pre-rendered entry.png (bundled next to this file) to the
output directory, byte for byte. Standard library only: no rendering,
no fonts, no network.
"""
import os
import sys

PNG_MAGIC = b"\x89PNG\r\n\x1a\n"


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")

    with open(src, "rb") as f:
        data = f.read()
    if not data.startswith(PNG_MAGIC):
        sys.stderr.write("entry.png is not a PNG file\n")
        return 1
    if len(data) > 1024 * 1024:
        sys.stderr.write("entry.png exceeds the 1 MiB limit\n")
        return 1
    # IHDR chunk: width and height are big-endian uint32 at bytes 16..24.
    width = int.from_bytes(data[16:20], "big")
    height = int.from_bytes(data[20:24], "big")
    if width > 1024 or height > 1024:
        sys.stderr.write("entry.png exceeds the 1024x1024 limit\n")
        return 1
    with open(dst, "wb") as f:
        f.write(data)
    return 0


if __name__ == "__main__":
    sys.exit(main())
