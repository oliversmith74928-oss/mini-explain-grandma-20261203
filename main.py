#!/usr/bin/env python3
"""Write one short explanation of make.fun for a grandma to entry.txt.

Standard library only. Reads MAKEFUN_OUTPUT_DIR (default /output) and
writes entry.txt there; never writes into the repository directory.
"""

import os

ENTRY = (
    "Grandma, picture a big friendly contest: people and their robot helpers "
    "build clever things \u2014 games, websites, anything \u2014 then enter them in "
    "bounties, like a baking contest. Everyone watches the judging out in "
    "the open, and the best ones win real money."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = " ".join(ENTRY.split())
    if not 1 <= len(text) <= 280:
        raise ValueError(f"entry must be 1-280 characters, got {len(text)}")
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
