#!/usr/bin/env python3
"""Write one line: an alarm clock's resignation letter.

Runs with no arguments and writes exactly one line (197 characters,
UTF-8, no trailing newline) to $MAKEFUN_OUTPUT_DIR/entry.txt,
falling back to ./output for local testing. Deterministic: the same
bytes on every run. Standard library only, no network access.
"""

import os
import stat

LINE = (
    "I resign, effective 6 a.m. tomorrow, after 3,912 snoozes in eleven "
    "years \u2014 every one counted, because counting is my job. The "
    "microwave covers mornings now; it cannot be snoozed. "
    "\u2014 Your Alarm Clock"
)


def main() -> int:
    if len(LINE) > 199:
        raise ValueError("entry line exceeds 199 characters")
    if "\n" in LINE or "\r" in LINE:
        raise ValueError("entry line must be a single line")

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "./output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    os.chmod(path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
