#!/usr/bin/env python3
"""Sofa Fluff Denial: write the entry picture to /output/entry.png.

The picture ships in this repository as entry.jpg (1024x1024 JPEG,
well under the 1 MiB gate). The gate accepts a whole PNG or JPEG at
/output/entry.png, so the program copies the shipped bytes verbatim:
no re-encoding, no network, standard library only.
"""

import os
import sys


def main() -> int:
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.jpg")
    dest = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.png"
    with open(source, "rb") as fh:
        data = fh.read()
    if not data.startswith(b"\xff\xd8") or not data.endswith(b"\xff\xd9"):
        raise ValueError("entry.jpg is not a complete JPEG")
    parent = os.path.dirname(os.path.abspath(dest))
    os.makedirs(parent, exist_ok=True)
    with open(dest, "wb") as fh:
        fh.write(data)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
