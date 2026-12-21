"""Text entry: explain your job to grandma in one line."""

from pathlib import Path

TEXT = "Grandma, I'm a data analyst: I stare at piles of numbers all day until one of them tells the boss why the company is losing money."


def build_entry() -> str:
    """The text the judge reads from /output/entry.txt."""
    return TEXT


def main() -> None:
    out = Path("/output")
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(build_entry(), encoding="utf-8")


if __name__ == "__main__":
    main()
