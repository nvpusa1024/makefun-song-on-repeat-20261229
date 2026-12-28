#!/usr/bin/env python3
"""Write a one-line entry about a song on repeat in headphones."""

import os

LINE = (
    "Kate Bush's 'Running Up That Hill' has looped 412 times on my "
    "6:40 a.m. train to work; I still brace for the Fairlight synth "
    "swell at 0:47, like a wave deciding whether to break."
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
