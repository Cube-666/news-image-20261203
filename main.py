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
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")
DST = "/output/entry.png"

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


def main() -> int:
    os.makedirs(os.path.dirname(DST), exist_ok=True)
    shutil.copyfile(SRC, DST)
    with open(DST, "rb") as handle:
        digest = hashlib.sha256(handle.read()).hexdigest()
    size = os.path.getsize(DST)
    print("3 December 2026 - the world in one image")
    for kicker, headline, detail, source in STORIES:
        print("- [%s] %s: %s (%s)" % (kicker, headline, detail, source))
    print("Wrote %s (%d bytes, sha256 %s)" % (DST, size, digest))
    return 0


if __name__ == "__main__":
    sys.exit(main())
