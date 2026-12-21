from pathlib import Path

TEXT = "Black Opium-Inspired Beginner Perfume (10 mL EDP)\n\nTop: pear accord 0.24 g, pink pepper EO 0.06 g.\nHeart: white flowers - orange blossom absolute 0.12 g, jasmine absolute 0.15 g, black coffee absolute 0.25 g.\nBase: vanilla absolute 0.35 g, patchouli EO 0.20 g, cedarwood EO 0.13 g.\nTotal concentrate: 1.50 g.\n\nWeigh everything into a 30 mL glass vial on a 0.01 g kitchen scale. Add 8.0 g 96% ethanol, cap, swirl 30 seconds. Macerate 21 days in a cool, dark place, shaking gently once daily for the first week. Cure 14 days, then filter through a coffee paper filter into a clean vial.\n\nPatch-test: dab a drop on the inner forearm and wait 24 hours; stop if irritated. Wear gloves, avoid eyes, keep away from flames. Do not drink."


def main() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
