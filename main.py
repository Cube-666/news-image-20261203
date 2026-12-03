#!/usr/bin/env python3
"""news-image-20261203: write the 3 December 2026 world-news image.

The entry is one image that sums up the world's news of Thursday
3 December 2026: six stories, each reported that day, verified against
Reuters, BBC, AP and CoinDesk reporting. The program copies the PNG
the repository holds to /output/entry.png. No network is used, so two
runs write exactly the same bytes.
"""

import hashlib
import os
import shutil
import struct
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")
DST = "/output/entry.png"

# The competition's gate for the image: a whole PNG of at most 1 MiB and
# at most 1024 by 1024 pixels. Check it here so a bad image fails loudly
# instead of going before the judge as an invalid entry.
MAX_BYTES = 1048576
MAX_SIDE = 1024
PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"

STORIES = [
    (
        "UKRAINE",
        "KYIV UNDER FIRE",
        "Russian strikes kill 25 across Ukraine; the German embassy in "
        "Kyiv is damaged and Berlin summons Russia's ambassador.",
        "Reuters / BBC",
    ),
    (
        "STRAIT OF HORMUZ",
        "TANKER HITS SEA MINE",
        "An oil tanker explodes and catches fire after hitting a sea mine "
        "while leaving the Strait of Hormuz.",
        "Reuters",
    ),
    (
        "WASHINGTON",
        "EPSTEIN FILES ACT PASSES",
        "The US Senate passes the Epstein Files Transparency Act II "
        "unanimously, a day after the House backed it 419-4.",
        "AP",
    ),
    (
        "TECH",
        "HUANG FACES THE SENATE",
        "Nvidia chief Jensen Huang testifies publicly to the Senate "
        "Banking Committee on AI chips reaching China.",
        "Reuters",
    ),
    (
        "MARKETS",
        "BITCOIN PLUNGES 14%",
        "Bitcoin falls about 14% to near $52,000, its lowest in over two "
        "years, after the NSA warns on encryption.",
        "CoinDesk",
    ),
    (
        "NEPAL",
        "4,000 FLOOD MISSING DECLARED DEAD",
        "Nepal declares nearly 4,000 people missing since the August "
        "floods legally dead; the toll nears 5,366.",
        "AP",
    ),
]


def validate_png(path: str) -> tuple:
    """Return (width, height, size) or raise if the image breaks the gate."""
    size = os.path.getsize(path)
    if size > MAX_BYTES:
        raise SystemExit("entry.png is %d bytes, over the 1 MiB limit" % size)
    with open(path, "rb") as handle:
        head = handle.read(33)
    if head[:8] != PNG_SIGNATURE:
        raise SystemExit("entry.png is not a PNG file")
    if head[12:16] != b"IHDR":
        raise SystemExit("entry.png has no IHDR chunk")
    width, height = struct.unpack(">II", head[16:24])
    if width > MAX_SIDE or height > MAX_SIDE:
        raise SystemExit(
            "entry.png is %dx%d, over the 1024x1024 limit" % (width, height)
        )
    return width, height, size


def main() -> int:
    width, height, size = validate_png(SRC)
    os.makedirs(os.path.dirname(DST), exist_ok=True)
    shutil.copyfile(SRC, DST)
    with open(DST, "rb") as handle:
        digest = hashlib.sha256(handle.read()).hexdigest()
    with open(SRC, "rb") as handle:
        source_digest = hashlib.sha256(handle.read()).hexdigest()
    if digest != source_digest:
        raise SystemExit("copy mismatch: /output/entry.png differs from entry.png")
    print("3 December 2026 - the world in one image")
    for kicker, headline, detail, source in STORIES:
        print("- [%s] %s: %s (%s)" % (kicker, headline, detail, source))
    print(
        "Wrote %s (%dx%d, %d bytes, sha256 %s)"
        % (DST, width, height, size, digest)
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
