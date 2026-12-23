"""Write one text message from an empty desk mug at 3 PM.

The competition gate requires /output/entry.txt to be UTF-8 text of
1 to 160 characters. This program writes a single line, first person,
from the mug to its drinker, begging for an afternoon coffee refill.

Why the line works: it opens like a late-night "u up?" text, which is
funny at 3 PM from crockery; "empty since your 9am optimism wore off"
ties the mug's emptiness to the drinker's fading morning energy; and
the closing 3:30 meeting gives the refill a shared, urgent deadline.
"""

import os

LINE = (
    "u up? — your mug. it's 3pm, i've been empty since your 9am "
    "optimism wore off, and i'm begging for a coffee refill before "
    "we both sit through that 3:30."
)


def main() -> None:
    # Self-check against the gate before writing: one line, 1-160 chars.
    assert "\n" not in LINE and LINE.strip(), "entry must be one non-blank line"
    assert 1 <= len(LINE) <= 160, f"entry is {len(LINE)} chars, cap is 160"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
