"""Entry for make.fun bounty "One Line, One Excuse".

Writes one funny sentence excusing a game studio delaying its
biggest game again to /output/entry.txt. Gate: 1-200 UTF-8 characters.
"""

LINE = "We delayed the game again because playtesters kept finishing it, and frankly nobody at the studio was emotionally prepared for that."

assert 1 <= len(LINE) <= 200, f"entry line must be 1-200 chars, got {len(LINE)}"

with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
