"""Write the one-line pancake recipe entry for make.fun.

The line packs the flour-to-buttermilk ratio (250g to 375ml), both
leaveners, a rest, pan heat, the bubble flip cue, and the memorable
trick: malt plus brown butter for crisp edges and a fluffy center.
"""

import os

ENTRY = (
    "Whisk 250g flour, 12g baking powder, 2g soda, 20g malt, 3g salt, "
    "375ml buttermilk, 1 egg, 30g brown butter, lumpy; rest 10m; "
    "180C pan, 60ml each, flip as bubbles pop, 60s: "
    "crisp edges, pillowy core."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
