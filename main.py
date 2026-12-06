"""Entry for make.fun bounty "One Line, One Excuse".

Writes one funny sentence excusing a game studio delaying its
biggest game again to /output/entry.txt. Gate: 1-200 UTF-8 characters.
"""

import os

# The excuse is built from named parts so each beat can be tuned alone:
# the delay, the unlikely cause, and the studio's feelings about it.
DELAY = "We delayed the game again"
CAUSE = "because playtesters kept finishing it,"
FEELING = "and frankly nobody at the studio was emotionally prepared for that."

MAX_CHARS = 200


def build_line() -> str:
    """Assemble the single-sentence excuse."""
    return " ".join([DELAY, CAUSE, FEELING])


def main() -> None:
    line = build_line()
    assert 1 <= len(line) <= MAX_CHARS, f"line is {len(line)} chars, gate is 1-{MAX_CHARS}"
    assert line.count(".") >= 1, "line must read as a finished sentence"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
