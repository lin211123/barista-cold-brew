"""The 3-Minute Barista Cold Brew Concentrate Formula.

Writes one cold brew concentrate recipe, at most 180 characters,
to /output/entry.txt. A roaster judge wants ratio precision first:
100 g coffee to 500 g water is a clean 1:5 concentrate, coarse
grind and a 16-hour fridge steep keep extraction sweet instead of
bitter, paper filtering removes the fines that muddy the cup, and
serving 1:1 over ice lands at drinking strength. The pro secret is
a pinch of salt, which suppresses perceived bitterness without
making the coffee taste salty. Three minutes is the hands-on time;
the fridge does the rest.
"""

import os

ENTRY = (
    "3-min prep: 100g coarse-ground coffee + 500g cold water, stir in "
    "a jar, steep 16h in fridge, paper-strain. Serve 1:1 over ice. "
    "Secret: a pinch of salt kills bitterness."
)


def main():
    assert 1 <= len(ENTRY) <= 180
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
