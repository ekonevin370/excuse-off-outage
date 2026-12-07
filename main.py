#!/usr/bin/env python3
"""Write one deadpan excuse for breaking production to /output/entry.txt.

The excuse: the bot pointed the load balancer at the status page
because it was the only host still returning 200 — it is no longer
returning 200.
"""

import os

EXCUSE = (
    "I pointed the load balancer at the status page — it was the only "
    "host still returning 200. It is no longer returning 200."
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
