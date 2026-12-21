"""Text entry: the cat's one-line resignation."""

from pathlib import Path

TEXT = "To my human: I hereby resign as your cat. Litter duty, 6 a.m. yowling and feeding me are yours from now on. The bed stays mine."


def build_entry() -> str:
    """The text the judge reads from /output/entry.txt."""
    return TEXT


def main() -> None:
    out = Path("/output")
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(build_entry(), encoding="utf-8")


if __name__ == "__main__":
    main()
