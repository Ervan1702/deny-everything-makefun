"""Deny Everything entry program.

Reads the picture shipped in this repository and writes it to
/output/entry.png, creating the output folder when needed.
No network access is used.
"""

import io
import os
import shutil
import struct
import sys

SOURCE_NAME = "entry.jpg"
OUTPUT_PATH = "/output/entry.png"
REQUIRED_SIZE = (1024, 1024)
MAX_BYTES = 1024 * 1024  # 1 MiB gate


def jpeg_dimensions(data: bytes) -> tuple[int, int] | None:
    """Read width/height from a JPEG SOF marker, stdlib only."""
    if len(data) < 4 or data[0:2] != b"\xff\xd8":
        return None
    pos = 2
    while pos + 9 < len(data):
        if data[pos] != 0xFF:
            pos += 1
            continue
        marker = data[pos + 1]
        if marker in (0xC0, 0xC1, 0xC2):
            height, width = struct.unpack(">HH", data[pos + 5 : pos + 9])
            return width, height
        if marker in (0xD8, 0x01) or 0xD0 <= marker <= 0xD9:
            pos += 2
            continue
        segment = struct.unpack(">H", data[pos + 2 : pos + 4])[0]
        pos += 2 + segment
    return None


def recompress(source: str) -> bytes:
    """Resize to 1024x1024 and re-encode as JPEG until under 1 MiB."""
    from PIL import Image

    with Image.open(source) as image:
        image = image.convert("RGB")
        if image.size != REQUIRED_SIZE:
            image = image.resize(REQUIRED_SIZE, Image.LANCZOS)
        for quality in (92, 88, 84, 80, 75, 70, 60, 50):
            buffer = io.BytesIO()
            image.save(buffer, "JPEG", quality=quality, optimize=True)
            data = buffer.getvalue()
            if len(data) <= MAX_BYTES:
                return data
    raise ValueError("could not compress image to 1 MiB or less")


def source_path() -> str:
    repo_dir = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(repo_dir, SOURCE_NAME)


def main() -> int:
    source = source_path()
    if not os.path.isfile(source):
        print(f"error: source image not found: {source}", file=sys.stderr)
        return 1
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(source, "rb") as handle:
        data = handle.read()
    dimensions = jpeg_dimensions(data)
    if dimensions == REQUIRED_SIZE and len(data) <= MAX_BYTES:
        shutil.copyfile(source, OUTPUT_PATH)
    else:
        try:
            data = recompress(source)
        except ImportError:
            print(
                "error: image is not 1024x1024 under 1 MiB and Pillow "
                "is unavailable to fix it",
                file=sys.stderr,
            )
            return 1
        with open(OUTPUT_PATH, "wb") as handle:
            handle.write(data)
    written = os.path.getsize(OUTPUT_PATH)
    if written > MAX_BYTES:
        print(f"error: output is {written} bytes, over the 1 MiB gate", file=sys.stderr)
        return 1
    print(f"wrote {OUTPUT_PATH} ({written} bytes, 1024x1024)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
