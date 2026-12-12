"""Rouge 540 bench formula, recipe entry of 687 characters.

Writes the recipe to entry.txt inside MAKEFUN_OUTPUT_DIR
(or /output when the variable is unset), with no trailing newline.
"""

import os
from pathlib import Path

TEXT = """ROUGE 540 BENCH FORMULA (10.0g concentrate, by weight)
Cold mineral spine: Hedione 3.40g, Ambroxan crystals 2.40g, Veramoss crystals 1.10g, Safranal 1% in DPG 0.25g.
Warm sugar base: ethyl maltol 10% in DPG 1.60g, Virginia cedarwood 0.60g, jasmine grandiflorum 10% in DPG 0.35g, fir balsam 50% in DPG 0.30g.
Warm the Hedione and DPG stocks to 45C; stir in Ambroxan and Veramoss until optically clear so nothing recrystallizes, then fold in cedarwood off the heat. Safranal goes in last, from a 1% stock, never neat.
Cut the 10g into 40g 190-proof perfumer's alcohol for a 20% extrait. Rest dark 3 weeks: sterile iodine-moss lift settles into burnt spun sugar.
Wear 2 sprays on warm skin."""

if not 1 <= len(TEXT) <= 1000:
    raise ValueError(f"recipe is {len(TEXT)} characters, must be 1-1000")


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
