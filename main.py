#!/usr/bin/env python3
"""Write the one-line entry for 'One Line: The Fridge at Midnight'.

Theme research (brief): three candidate angles were considered --
(1) finding only ingredients at midnight, i.e. dinner asking for an
unpaid second shift; (2) carbon-dating leftover lasagna like an
archaeologist deciding whether it is dinner or evidence; and
(3) the one-bite fridge raid recast as a burglary. Angle (3) won:
it is a concrete, recognisable midnight behaviour, and shrinking a
heist down to a single grape stolen from one's own groceries gives
a clean surprise twist without the stock sad-light or diet-vow moves.

Joke mechanism: the setup is pure late-night truth (one cold grape,
eaten standing up), the middle turns the eater into a thief of his
own food, and the payoff inflates that petty act into heist language
while shrinking its scale to 'smallest' -- the laugh is the mismatch
between the criminal drama and the single grape.
"""

import os

LINE = (
    "At midnight I opened the fridge, stole a single cold grape "
    "from my own groceries, and fled like I'd just pulled off "
    "the world's smallest heist."
)


def main() -> None:
    """Write the line to /output/entry.txt (UTF-8, one sentence)."""
    output_dir = "/output"
    try:
        os.makedirs(output_dir, exist_ok=True)
    except OSError:
        # Local run without permission for /output: fall back beside
        # this script so the entry can still be inspected.
        output_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")
        os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
