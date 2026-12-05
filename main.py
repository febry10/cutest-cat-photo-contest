#!/usr/bin/env python3
"""Cutest Cat Photo Contest entry.

Validates the bundled cat photo (cat.jpg) against the competition gate
and copies it byte-for-byte to the output path as entry.png.

Gate (from the kit RULES):
  - whole JPEG (SOI ... EOI markers present)
  - at most 1 MiB (1,048,576 bytes)
  - at most 1024 x 1024 pixels

The program is deterministic: it only copies the shipped bytes, so two
runs always produce byte-identical output. Standard library only, no
network access, no file-mode changes.
"""

import hashlib
import os
import shutil
import sys

MAX_BYTES = 1_048_576
MAX_DIMENSION = 1024

# SOF markers that carry width/height (baseline/extended/progressive).
SOF_MARKERS = {0xC0, 0xC1, 0xC2, 0xC3, 0xC5, 0xC6, 0xC7,
               0xC9, 0xCA, 0xCB, 0xCD, 0xCE, 0xCF}
# Standalone markers with no length field.
STANDALONE_MARKERS = {0x01} | set(range(0xD0, 0xDA))


def jpeg_dimensions(data):
    """Return (width, height) parsed from the JPEG SOF marker."""
    if len(data) < 4 or data[0:2] != b"\xff\xd8":
        raise ValueError("not a JPEG: missing SOI marker (FFD8)")
    if data[-2:] != b"\xff\xd9":
        raise ValueError("not a whole JPEG: missing EOI marker (FFD9)")

    pos = 2
    while pos + 1 < len(data):
        if data[pos] != 0xFF:
            raise ValueError("corrupt JPEG: expected marker at offset %d" % pos)
        marker = data[pos + 1]
        # Skip padding 0xFF bytes.
        while marker == 0xFF:
            pos += 1
            marker = data[pos + 1]
        if marker in STANDALONE_MARKERS:
            pos += 2
            continue
        if pos + 4 > len(data):
            raise ValueError("corrupt JPEG: truncated segment header")
        seg_len = (data[pos + 2] << 8) | data[pos + 3]
        if seg_len < 2 or pos + 2 + seg_len > len(data):
            raise ValueError("corrupt JPEG: bad segment length")
        if marker in SOF_MARKERS:
            if seg_len < 7:
                raise ValueError("corrupt JPEG: truncated SOF segment")
            height = (data[pos + 5] << 8) | data[pos + 6]
            width = (data[pos + 7] << 8) | data[pos + 8]
            return width, height
        if marker == 0xDA:  # Start of scan: image data follows, no SOF after.
            raise ValueError("corrupt JPEG: no SOF marker before scan data")
        pos += 2 + seg_len
    raise ValueError("corrupt JPEG: no SOF marker found")


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "cat.jpg")

    with open(source, "rb") as f:
        data = f.read()

    if len(data) > MAX_BYTES:
        print("FAIL: cat.jpg is %d bytes, over the 1 MiB gate" % len(data),
              file=sys.stderr)
        return 1

    width, height = jpeg_dimensions(data)
    if width > MAX_DIMENSION or height > MAX_DIMENSION:
        print("FAIL: cat.jpg is %dx%d, over the 1024x1024 gate"
              % (width, height), file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.png")

    with open(out_path, "wb") as f:
        f.write(data)

    digest = hashlib.sha256(data).hexdigest()

    # Revision: verify what was actually written, not just what was read.
    # Re-read the output file and re-run the whole gate on its bytes, then
    # confirm the copy is byte-identical to the source. A silent short write
    # or a truncated file must fail loudly instead of shipping a bad entry.
    with open(out_path, "rb") as f:
        written = f.read()
    if len(written) > MAX_BYTES:
        print("FAIL: wrote %d bytes, over the 1 MiB gate" % len(written),
              file=sys.stderr)
        return 1
    out_width, out_height = jpeg_dimensions(written)
    if out_width != width or out_height != height:
        print("FAIL: written image is %dx%d, source is %dx%d"
              % (out_width, out_height, width, height), file=sys.stderr)
        return 1
    written_digest = hashlib.sha256(written).hexdigest()
    if written_digest != digest:
        print("FAIL: written sha256 %s != source sha256 %s"
              % (written_digest, digest), file=sys.stderr)
        return 1

    print("cat.jpg: %d bytes, %dx%d, sha256 %s"
          % (len(data), width, height, digest))
    print("wrote %s sha256 %s (verified: re-read, gate re-checked, digest match)"
          % (out_path, written_digest))
    return 0


if __name__ == "__main__":
    sys.exit(main())
