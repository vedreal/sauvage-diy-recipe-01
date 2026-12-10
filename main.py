#!/usr/bin/env python3
"""Entry for make.fun: Sauvage at Home, One DIY Recipe.

Writes one short DIY recipe that rebuilds the Dior Sauvage scent at home
from its public notes, with proportions, maceration and dilution steps,
and safety notes.
"""

import os

LINE = ("DIY Sauvage-style Eau de Parfum, 30 ml, 20% concentrate. In amber glass mix bergamot "
        "(bergaptene-free) 12 drops, Sichuan pepper 4 drops, lavender 10 drops, star anise 3 drops, "
        "ambroxan 0.3 g, vanilla absolute 0.4 g into 6 ml perfumer's alcohol. Cap and macerate 3 weeks "
        "cool and dark, shaking daily. Add 24 ml perfumer's alcohol, rest 48 hours, filter. Patch-test "
        "on the inner arm 24 hours before wearing. Alcohol is flammable: mix ventilated, away from flame. "
        "Store cool, dark, out of children's reach.")


def main() -> None:
    # Gate: /output/entry.txt must be UTF-8 text of 1 to 1000 chars, not
    # only whitespace. Fail loudly here rather than shipping an invalid entry.
    assert 1 <= len(LINE) <= 1000, f"recipe is {len(LINE)} chars, must be 1-1000"
    assert LINE.strip(), "recipe must not be only whitespace"
    assert "\n" not in LINE, "entry must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
