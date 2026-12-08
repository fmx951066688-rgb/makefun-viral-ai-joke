#!/usr/bin/env python3
"""Viral AI One-Line Jokes — make.fun entry.

Writes a single original one-line joke (plain text, at most 280
characters) to ``$MAKEFUN_OUTPUT_DIR/entry.txt`` (default ``/output``),
with no trailing newline and mode 0644. Standard library only, no
network access.
"""

import os
import stat
import sys

JOKE = "I asked my AI for therapy, so it deleted my search history and whispered: 'There. Now nobody will ever know.'"


def main() -> int:
    if "\n" in JOKE or "\r" in JOKE:
        print("error: joke must be a single line", file=sys.stderr)
        return 1
    if not 1 <= len(JOKE) <= 280:
        print(f"error: joke must be 1-280 characters, got {len(JOKE)}",
              file=sys.stderr)
        return 1

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    data = JOKE.encode("utf-8")
    with open(path, "wb") as f:
        f.write(data)
    os.chmod(path, 0o644)

    print(f"joke: {JOKE}")
    print(f"characters: {len(JOKE)}")
    print(f"wrote: {path} ({len(data)} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
