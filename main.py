"""Rouge 540 dissolve-first bench formula, recipe entry near the cap.

Writes the recipe to entry.txt inside MAKEFUN_OUTPUT_DIR
(or /output when the variable is unset), with no trailing newline.
The concentrate sums to exactly 10.0g and 100%: Hedione 40.5,
Ambroxan 26, ethyl maltol stock 17, cedarwood 6, jasmine stock 3.5,
Veramoss 3, fir balsam stock 3, safranal stock 1.
"""

import os
from pathlib import Path

TEXT = """ROUGE 540 DISSOLVE-FIRST: COLD MINERAL, BURNT SUGAR (10.0g = 100%)
Cold spine (0.01g scale): Hedione 4.05g/40.5%, Ambroxan 2.60g/26%, Veramoss 0.30g/3%, safranal 1% in DPG 0.10g/1%.
Warm base: ethyl maltol 10% in DPG 1.70g/17%, Virginia cedarwood 0.60g/6%, jasmine grandiflorum 10% in DPG 0.35g/3.5%, fir balsam 50% in DPG 0.30g/3%.
Perfumery-supplier stock; check SDS/IFRA limits, patch-test first.
Water bath max 45C, no flame: warm Hedione and DPG stocks, stir Ambroxan and Veramoss in until optically clear; leftover crystals recrystallize gritty. Cool under 30C, fold in cedar, fir, jasmine; safranal last, never neat.
Add 40.0g 190-proof perfumer's alcohol: 50.0g, 20% extrait. Amber bottle, dark 3 weeks, shake weekly. Settled when clear, bite softened, iodine-moss lift folded into burnt spun sugar.
Wear 2 sprays, pulse points, no rubbing. Store capped, cool, dark; use in 12 months."""

if not 1 <= len(TEXT) <= 1000:
    raise ValueError(f"recipe is {len(TEXT)} characters, must be 1-1000")


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
