#!/usr/bin/env python3
"""One Line: The Funniest Excuse for Calling in Sick.

Writes a single sick-day excuse (1-160 characters, one line) to
/output/entry.txt for the make.fun judge.
"""

import os

# The excuse: a toddler's three-step germ ambush, escalating from a
# cough to a shared coffee to a whispered prophecy that comes true.
LINE = (
    "Sorry, I can't come in — my toddler coughed in my face, "
    "licked my coffee, whispered \"now we're the same,\" and he was right."
)


def main() -> None:
    """Write the one-line excuse to /output/entry.txt and print it."""
    # Gate guard: exactly one line, 1-160 characters, not only whitespace.
    assert "\n" not in LINE and "\r" not in LINE
    assert 1 <= len(LINE) <= 160, f"line is {len(LINE)} chars, limit is 160"
    assert LINE.strip(), "line must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
