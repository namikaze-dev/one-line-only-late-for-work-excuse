#!/usr/bin/env python3
"""make.fun entry: One Line Only: The Late-for-Work Excuse Contest.

Writes one line to /output/entry.txt: the funniest excuse for being
late to work.
"""

TEXT = "I was on time, but my front door decided to identify as a revolving door and sent me back inside twice."


def main() -> None:
    import os

    assert 1 <= len(TEXT) <= 120, "entry must be 1-120 characters"
    assert TEXT.strip(), "entry must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
