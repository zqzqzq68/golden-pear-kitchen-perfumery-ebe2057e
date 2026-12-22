"""Kitchen perfumery entry: writes one short inspired-by recipe."""

import os

RECIPE = """Golden Pear, Kitchen-Bottled - an original inspired-by J'adore blend for one 10 ml bottle.
Base: musk 2 drops, vanilla 3, cedar 2, blackberry 2.
Heart: jasmine 4 drops, lily-of-the-valley 3, tuberose 2, freesia 3, rose 3, orchid 2, plum 2, violet 2.
Top: pear 4 drops, melon 2, magnolia 3, peach 3, mandarin 3, bergamot 3.
Use fragrance oils or accords, not kitchen fruit. Add the base drops to 8 ml perfumer's alcohol and swirl, then add the heart and swirl again, then the top last. Cap and shake gently for 10 seconds.
Macerate 7 days in a dark, cool cupboard, shaking daily; if still sharp, rest 7 more days.
Patch-test one drop inside the elbow, wait 24 hours, and do not use if it itches or reddens; keep from eyes and broken skin.
Bright pear-citrus over a soft jasmine-rose heart, settling to warm vanilla-musk with a berry-cedar shadow.
"""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(RECIPE)


if __name__ == "__main__":
    main()
