#!/usr/bin/env python3
"""Wi-Fi Password Punchline Sprint entry.

Writes one line of comedy about Wi-Fi passwords to /output/entry.txt.
Stdlib only, deterministic: the same line every run.
"""

import os

JOKE = (
    "I set my Wi-Fi password to 'incorrect' \u2014 now every time I forget it, "
    "the router tells me exactly what it is."
)


def main():
    line = JOKE.strip()
    # Gate guard: the entry must be 1-140 characters, not only whitespace.
    assert 1 <= len(line) <= 140, f"entry is {len(line)} chars"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line + "\n")


if __name__ == "__main__":
    main()
