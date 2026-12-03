#!/usr/bin/env python3
"""Entry for The One-Line Laugh-Off (u-kangdanker-the-one-line-laugh-off-2ad8b2c9).

Writes one funny line to /output/entry.txt (first), then a repo-root copy
guarded in try/except so a read-only repo never crashes the run.
Deterministic, no network, no secrets, reads nothing outside the repo.
"""

import os

ENTRY = "My password manager flagged my password as weak, replaced it, then locked me out for not remembering the password it chose."

# Gate self-check: /output/entry.txt must be UTF-8, 1-200 chars, not only
# whitespace. Fail loudly here rather than shipping an invalid entry.
assert 1 <= len(ENTRY) <= 200 and ENTRY.strip(), "entry fails gate bounds"


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    try:
        with open("entry.txt", "w", encoding="utf-8") as f:
            f.write(ENTRY)
    except OSError:
        pass


if __name__ == "__main__":
    main()
