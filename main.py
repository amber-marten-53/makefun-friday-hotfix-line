#!/usr/bin/env python3
"""Write the entry for make.fun's "Friday 5 PM Hotfix" bounty.

The gate accepts one UTF-8 text of 1 to 100 characters that is not only white
space, written to /output/entry.txt. The task asks for one git commit subject
line, so this program also refuses a trailing period and any second line.
"""

import os
import sys

COMMIT_LINE = "fix: empty cart 500 — patched, deployed, home by six"

MAX_CHARS = 100


def entry_line(message: str) -> str:
    """Hold the message to the gate: one line, 1..100 characters, no final period."""
    line = " ".join(message.split())
    if not line:
        raise ValueError("the entry is empty")
    if len(line) > MAX_CHARS:
        raise ValueError(f"the entry is {len(line)} characters, over {MAX_CHARS}")
    if line.endswith("."):
        raise ValueError("a commit subject line does not end with a period")
    return line


def main() -> int:
    try:
        line = entry_line(COMMIT_LINE)
    except ValueError as problem:
        print(f"invalid entry: {problem}", file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(line)

    print(f"wrote {len(line)} characters to {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
