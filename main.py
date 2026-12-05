#!/usr/bin/env python3
"""Gold or Bitcoin: One Line, One Year Out — make.fun entry.

Writes the one-line pick (gold) plus its reasoning to
$MAKEFUN_OUTPUT_DIR/entry.txt. Standard library only.
Gate: UTF-8 text, 1-140 characters.

The case: Bitcoin fell ~25% in a week and ~49% year-to-date in 2026
(Dec 5 crash to ~$42,000 after $3.8B liquidations). A store of value
that craters on a single headline cannot be trusted to hold value
for a year; gold's job is precisely to not do that.
"""
import os

ENTRY = (
    # Pick gold, reason tied to realised volatility (25% in a week,
    # 49% in 2026) — the risk to the pick is faced head-on: gold's
    # upside is boring, but boring is the point of a store of value.
    "Gold: Bitcoin fell 25% in a week and 49% in 2026 \u2014 a store "
    "of value that craters on one headline can't hold value for a year."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"wrote {len(ENTRY)} chars to {path}")


if __name__ == "__main__":
    main()
