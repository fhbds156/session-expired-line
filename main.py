#!/usr/bin/env python3
"""One-line expired-session notice, rewritten to hurt funny.

Writes exactly one line to /output/entry.txt: the
'your session has expired, please log in again' notice,
made as funny and as painful as possible. The line is at
most 199 characters, with no trailing newline.
"""

import os

LINE = "Your session expired. Your unsaved work went with it. Log in again \u2014 the 'remember me' box was lying."

OUTPUT_PATH = "/output/entry.txt"


def main():
    # Gate, checked before anything is written: one line, 1-199 chars,
    # no embedded newline, not whitespace-only.
    if "\n" in LINE or "\r" in LINE:
        raise ValueError("entry must be exactly one line")
    if not 1 <= len(LINE) <= 199:
        raise ValueError("entry must be 1-199 characters, got %d" % len(LINE))
    if not LINE.strip():
        raise ValueError("entry must not be only whitespace")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(LINE)
    # The grader reads /output as another user: leave it world-readable.
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
