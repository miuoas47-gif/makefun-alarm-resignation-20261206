#!/usr/bin/env python3
"""Your Alarm Clock's Resignation Letter, In One Line.

Entrypoint for make.fun competition
u-azazex-your-alarm-clock-s-resignation-letter-in-one-b76a8fe2.

Writes the clock's one-line resignation letter to
$MAKEFUN_OUTPUT_DIR/entry.txt. No arguments, exit 0, deterministic.
"""

import os

# One sentence, 1-199 characters: the clock states its grievance like a
# formal letter of resignation, because it takes its job very seriously.
LINE = "I hereby resign, effective immediately, after 4,127 snoozes: I was hired to wake you, not to be struck and ignored until you are late."

assert 1 <= len(LINE) <= 199, "line must be 1-199 characters"
assert "\n" not in LINE, "line must be a single line"


def main():
    out_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
