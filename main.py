#!/usr/bin/env python3
"""Midnight Pantry Rescue Recipe Cards — remake entry.

Prints one original rescue recipe card: spaghetti della mezzanotte,
the Italian midnight pasta built from a tin of anchovies, garlic,
chilli and stale bread. No dependencies; just run it.

Usage:
    python3 main.py
"""

CARD = """\
MIDNIGHT RESCUE: ANCHOVY SPAGHETTI
Pasta della mezzanotte - 12 min - for 1
PANTRY RAID (exact ratios)
100 g spaghetti : 1 L water + 10 g salt
4 anchovy fillets : 3 tbsp olive oil
2 garlic cloves, sliced thin
1/2 tsp chilli flakes : 1 tsp lemon juice
25 g stale bread : 1 tsp oil, for crumbs
2 tbsp pasta water : the sauce itself
METHOD
1. Boil pasta 1 min shy of packet time.
2. Fry crumbs in 1 tsp oil, 2 min, till
   gold. Tip out; wipe the pan.
3. Low heat: anchovies + oil, 90 sec,
   mashing till they melt into the oil.
4. Garlic + chilli, 45 sec only - pale,
   never brown, or it turns bitter.
5. Pasta in with 2 tbsp of its water;
   toss hard 60 sec off the heat.
6. Lemon + half the crumbs, toss once;
   plate, shower the rest on top.
PRO TIP
Melted low and slow, anchovy stops
tasting of fish and becomes pure savoury
depth; starchy pasta water emulsifies
the oil into a glossy sauce that clings.
No cream, no cheese, no shop at 2 a.m."""


def main():
    print(CARD)


if __name__ == "__main__":
    main()
