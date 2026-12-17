#!/usr/bin/env python3
"""Write the Wi-Fi router's confession for the make.fun one-line bounty.

Candidate directions considered:
- Blaming the household's 47 tabs, three TVs, and one very needy fridge.
- Objecting to being named like a surveillance van, then behaving accordingly.
- Holding a grudge over a romantic scene replayed far past the point of hope.

The last idea won: it is a confession, it belongs specifically to a router
that has endured many movie nights, and the final clause lands quickly.
"""

import os
from pathlib import Path


# Refinement: naming the nightly timing up front makes the confession match
# the premise immediately, before the movie-night grudge delivers the punchline.
CONFESSION = (
    "Every night at 9:47, I freeze on purpose: you've rewound that kiss "
    "fourteen times, and even I know she's not coming back."
)


def output_directory() -> Path:
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    return Path(configured) if configured else Path("/output")


def main() -> None:
    destination = output_directory()
    destination.mkdir(parents=True, exist_ok=True)
    (destination / "entry.txt").write_text(CONFESSION + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
