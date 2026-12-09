#!/usr/bin/env python3
"""Write one git commit subject line to the gate's entry file.

make.fun's Friday 5 PM Hotfix bounty takes a single UTF-8 text of 1 to 100
characters that is not only white space. Because the text is a commit subject,
this program also refuses anything that ends in a period.
"""

import os
import sys

LINE = "fix: empty cart 500 — patched, deployed, home by six"
LIMIT = 100
DEFAULT_DIR = "/output"


class GateError(Exception):
    """Raised when a candidate line would not pass the gate."""


def checked(text: str) -> str:
    cleaned = " ".join(text.split())
    if not cleaned:
        raise GateError("nothing but white space")
    if len(cleaned) > LIMIT:
        raise GateError("%d characters, the gate allows %d" % (len(cleaned), LIMIT))
    if text.count("\n"):
        raise GateError("a commit subject is one line, not %d" % text.count("\n"))
    if cleaned.endswith("."):
        raise GateError("a subject line does not end with a period")
    return cleaned


def write_entry(line: str, directory: str) -> str:
    os.makedirs(directory, exist_ok=True)
    target = os.path.join(directory, "entry.txt")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(line)
    return target


def main() -> int:
    directory = os.environ.get("MAKEFUN_OUTPUT_DIR", DEFAULT_DIR)
    try:
        line = checked(LINE)
    except GateError as problem:
        print("refused: %s" % problem, file=sys.stderr)
        return 1

    target = write_entry(line, directory)
    print("wrote %d characters to %s" % (len(line), target))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
