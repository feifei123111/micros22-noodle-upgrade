#!/usr/bin/env python3
"""One Instant Noodle Pack, One Genius Upgrade.

Contest u-bryanphan-one-instant-noodle-pack-one-genius-upgrade-cc669993.
Writes one sentence of plain text, at most 180 characters: a single move
that upgrades one pack of instant noodles to restaurant level. The
contest notes say no code is needed; this program simply outputs the line.

Candidates (one sentence each):
1. Crack an egg into the broth in the last minute, add a knob of butter and a splash of soy — instant ramen, restaurant soul.
2. Drain half the broth, toss the noodles with sesame oil, chilli crisp and a soft egg — dry-style ramen, zero extra pots.
3. Add a slice of cheese on top and let it melt into the broth — creamy, rich, and it tastes like it cost five times more.
4. Toast the dry noodle block in sesame oil first, then cook — nutty, chewy, and suddenly a street-stall noodle.
5. Stir in a spoonful of peanut butter and chilli oil — ten seconds, and the packet broth turns into a proper dan dan.

PICK: #5 — one move, surprising, specific, and it names the restaurant
dish it imitates (dan dan). ~120 chars, well under 180.

Revision (round 2): "Stir in a spoonful ... into the broth" tightened to
"Stir a spoonful ... into the broth", and "the packet broth turns into"
became "the packet turns into" — the packet IS the dish, shorter and cleaner.
Final: ~118 chars, under 180.
"""

import os

ENTRY = "Stir a spoonful of peanut butter and chilli oil into the broth — ten seconds, and the packet turns into a proper dan dan."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"Wrote {len(ENTRY)} characters to /output/entry.txt")


if __name__ == "__main__":
    main()
