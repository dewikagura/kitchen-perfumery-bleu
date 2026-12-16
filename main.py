# SPDX-License-Identifier: MIT
"""Kitchen perfume entry: writes the recipe text to /output/entry.txt."""

import os

ENTRY = """Bleu Kitchen Perfume (10.0 g)

Top: lemon 1.5 g, mint 0.5 g.
Heart: grapefruit 1.5 g, ginger 1.0 g.
Base: cedarwood 2.0 g, sandalwood 2.0 g, incense 1.5 g.

1. Put a small clean glass jar on a kitchen scale. Weigh in the base first, then heart, then top.
2. Stir gently for a minute with a clean spoon.
3. Seal and rest 14 days in a dark, cool cupboard, swirling daily.
4. Stir again, pour into a small dark bottle, keep sealed away from heat and sun.
5. Dilute a little in plain alcohol or carrier oil. Dab on inner arm, wait 24 hours, stop if irritated before wider use.
"""


def write_entry() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY)


def main() -> None:
    write_entry()


if __name__ == "__main__":
    main()
