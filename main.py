#!/usr/bin/env python3
"""Write one line about typing dots that vanish, then nothing.

The joke: a long typing burst from Mum, followed by silence, is enough
to make the narrator confess out loud to an empty kitchen about a small,
specific, years-old offence -- chipping her 2019 mug -- before she has
accused him of anything at all. The quiet after the dots becomes
evidence of a guilty conscience and a lived-in family history.
"""

import os

LINE = (
    "Mum typed for 90 seconds, then stopped, and I apologised to my "
    "empty kitchen for chipping her 2019 mug \u2014 she hadn't said a word."
)


def main() -> None:
    assert 1 <= len(LINE) <= 140, len(LINE)
    assert "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(LINE)
    print(f"({len(LINE)} characters)")


if __name__ == "__main__":
    main()
