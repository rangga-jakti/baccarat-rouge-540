"""Write the Baccarat Rouge 540 home recipe to /output/entry.txt.

Deterministic, standard library only: no network, no files read, no clock.
Writes exactly one recipe of 899 characters to <output>/entry.txt with no
trailing newline.
"""

import os
from pathlib import Path

TEXT = """BACCARAT ROUGE 540, AT HOME (inspired-by, not the commercial formula)
Blend (36 drops, about 1.8 ml): saffron absolute 10% 4 drops, jasmine absolute 6, ambroxan 10% 3, amberwood 8, ambergris tincture 4, fir balsam absolute 3, cedarwood 5, ethyl maltol 10% (sugar-cane sweetness) 2, oakmoss absolute 1 (IFRA-limited, never more).
1. Dissolve ambroxan crystals at 10% in perfumer's alcohol first; buy the rest as absolutes and aroma chemicals from a perfumery supplier.
2. Add drops to a 10 ml amber bottle in the order listed, top notes first, base last.
3. Top up with 8 ml perfumer's alcohol (190 proof) for about 18% strength.
4. Macerate 4 weeks, cool and dark, shake gently once a week.
5. Test on a paper strip at 1 week, 2 weeks, 4 weeks; it settles when the saffron bite softens into the amberwood.
Wear: 2 sprays on warm skin, wrists and neck. Store cool, dark, capped; use within 12 months."""

# The sealed gate accepts 1 to 1000 characters. Fail loudly here rather
# than shipping a recipe the gate would refuse. The recipe is 899
# characters: 36 drops of blend, 8 ml of alcohol, 4 weeks maceration, and
# the oakmoss kept to a single drop under its IFRA limit.
if not 1 <= len(TEXT) <= 1000:
    raise ValueError(f"recipe is {len(TEXT)} characters, must be 1-1000")


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
