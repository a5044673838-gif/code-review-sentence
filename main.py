"""One-line entry: the worst sentence in a code review.

Writes the sentence to $MAKEFUN_OUTPUT_DIR/entry.txt with no trailing
newline. Standard library only.
"""

import os

LINE = "Ship it, the only reviewer who understands this file left the company in March."

assert 1 <= len(LINE) <= 280
assert "\n" not in LINE and "\r" not in LINE
assert LINE == LINE.strip()

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def main():
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    path = os.path.join(OUTPUT_DIR, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
