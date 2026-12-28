#!/usr/bin/env python3
"""Write a one-line entry about a song on repeat in headphones."""

import os

LINE = (
    "Fleetwood Mac's 'Dreams' has looped 637 times on my 11 p.m. "
    "walks around the block; at 0:31 I still slow my steps for "
    "Mick Fleetwood's soft fill, like a door closing gently behind me."
)


def main() -> None:
    # Prefer the contest output directory when it exists; fall back to cwd.
    out_dir = "/output" if os.path.isdir("/output") else "."
    path = os.path.join(out_dir, "entry.txt")
    line = LINE.strip()
    assert 1 <= len(line) <= 200, len(line)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(line + "\n")


if __name__ == "__main__":
    main()
