"""Text entry: kitchen perfumery inspired-by Libre recipe."""

from pathlib import Path

TEXT = "Kitchen Perfumery: an Inspired-by Libre recipe for a 10 ml bottle\nOils, by weight: lavender 1.5 g, mandarin 1 g, blackcurrant 0.5 g, petitgrain 0.5 g, orange blossom 0.4 g, jasmine 0.4 g, musk 0.3 g, vanilla 0.3 g, cedar 0.5 g, ambergris 0.2 g. Add 20 g grain alcohol and 2 g jojoba oil.\nCombining: add the oils to a small glass bottle and swirl 20 seconds. Add the alcohol, cap, and macerate in a cool dark drawer for 4 weeks, shaking daily the first week. Strain through a coffee filter into a spray bottle.\nPatch test: dab one drop on your inner wrist and wait 24 hours; wash off and stop if it itches."


def build_entry() -> str:
    """The text the judge reads from /output/entry.txt."""
    return TEXT


def main() -> None:
    out = Path("/output")
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(build_entry(), encoding="utf-8")


if __name__ == "__main__":
    main()
