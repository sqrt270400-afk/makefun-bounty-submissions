"""Text entry: houseplant one-line complaint."""

from pathlib import Path

TEXT = "Your houseplant here. You forgot to water me for a week. I forgive you. I did put one leaf on your pillow so you think about me tonight. Water is rent."


def build_entry() -> str:
    """The text the judge reads from /output/entry.txt."""
    return TEXT


def main() -> None:
    out = Path("/output")
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(build_entry(), encoding="utf-8")


if __name__ == "__main__":
    main()
