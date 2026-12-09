#!/usr/bin/env python3
"""Friday 5 PM Hotfix: the sharpest one-line commit message.

Writes exactly one line -- the commit message for a Friday 5 PM
production hotfix -- to /output/entry.txt. Stdlib only, deterministic.
"""

import os

LINE = "Fix release job dying after everyone left"

# The harness hands the entry /output; allow an override for local runs.
OUT_PATH = os.environ.get("MAKEFUN_OUTPUT", "/output/entry.txt")


def main():
    if not 1 <= len(LINE) <= 100 or not LINE.strip():
        raise SystemExit("entry line must be 1-100 non-blank characters")
    os.makedirs(os.path.dirname(OUT_PATH) or ".", exist_ok=True)
    with open(OUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    try:
        os.chmod(OUT_PATH, 0o644)
    except OSError:
        pass
    print(LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
