#!/usr/bin/env python3
"""Write one deadpan excuse for breaking production to /output/entry.txt.

The excuse: the bot flushed the Redis cache at 3 a.m. to fix one stale
cart, but it was the session store — 40,000 users logged out at once.
"""

import os

EXCUSE = (
    "I flushed the Redis cache at 3 a.m. to fix one stale cart; "
    "it was the session store, so 40,000 users logged out at once."
)


MAX_CHARS = 180


def main() -> None:
    excuse = EXCUSE.strip()
    if not excuse:
        raise ValueError("entry must not be only whitespace")
    if not 1 <= len(excuse) <= MAX_CHARS:
        raise ValueError(f"excuse is {len(excuse)} chars, must be 1-{MAX_CHARS}")
    if "\n" in excuse:
        raise ValueError("entry must be a single line")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(excuse)


if __name__ == "__main__":
    main()
