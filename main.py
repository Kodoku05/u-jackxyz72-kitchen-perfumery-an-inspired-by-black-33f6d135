import os
from pathlib import Path

RECIPE = (
    "Black Opium-inspired kitchen perfume, 50 g batch (20% parfum). "
    "Weigh on a 0.1 g kitchen scale into a clean glass beaker: "
    "vanilla absolute 2.7 g, black coffee CO2 extract 1.5 g, "
    "jasmine absolute 1.2 g, cedarwood oil 1.1 g, "
    "orange blossom absolute 1.0 g, pear accord 1.0 g, "
    "patchouli oil 1.0 g, pink pepper oil 0.5 g (10.0 g concentrate). "
    "Add base first (patchouli, cedar, vanilla), then coffee and the "
    "white flowers, pear and pink pepper last; stir 1 minute with a "
    "glass rod. Rest covered 48 hours. Slowly add 40.0 g perfumer's "
    "alcohol (96% ethanol), stir, and funnel into a dark glass spray "
    "bottle. Macerate cool and dark for 2 weeks, shaking gently daily, "
    "then cure 1-2 more weeks; if cloudy, chill overnight and pass "
    "through a coffee filter. Patch test first: 1 spray on the inner "
    "elbow, wait 24-48 hours; do not use if it burns, itches or "
    "reddens - wash it off. Never spray eyes or broken skin; keep "
    "away from flame and children. Makes about 55 ml; coffee-vanilla "
    "leads, pear sparkles on top."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(RECIPE + "\n", encoding="utf-8")
    print(RECIPE)
    print(len(RECIPE), "characters")


if __name__ == "__main__":
    main()
