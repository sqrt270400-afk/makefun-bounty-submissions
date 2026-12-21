"""Text entry: the fridge at midnight."""

from pathlib import Path

TEXT = "Midnight: you open the fridge, the light hits you like a tiny spotlight, and the fridge whispers: \"Fourth visit. Nothing changed. I'm a fridge, not a mirror.\""


def build_entry() -> str:
    """The text the judge reads from /output/entry.txt."""
    return TEXT


def main() -> None:
    out = Path("/output")
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(build_entry(), encoding="utf-8")


if __name__ == "__main__":
    main()
