"""Text entry: luxury vanilla coffee room scent recipe."""

from pathlib import Path

TEXT = "Luxury Vanilla Coffee Room Scent\n15 g ground coffee, 5 g sugar, 2 cinnamon sticks, 1 tsp vanilla extract, 500 ml water.\nCombine everything in a small pot and bring to a gentle simmer. Turn to low for 20 minutes, topping up water to keep it above the pan bottom. Let cool and pour into a ceramic jar.\nScent: warm vanilla, toasted coffee and a hint of cinnamon — a cafe at closing time.\nFor room fragrance only; do not apply to skin."


def build_entry() -> str:
    """The text the judge reads from /output/entry.txt."""
    return TEXT


def main() -> None:
    out = Path("/output")
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(build_entry(), encoding="utf-8")


if __name__ == "__main__":
    main()
