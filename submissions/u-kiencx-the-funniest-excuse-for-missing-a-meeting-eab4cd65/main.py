"""Text entry: funniest excuse for missing a meeting."""

from pathlib import Path

TEXT = "Sorry I missed the meeting — my calendar filed it under \"meeting\" instead of \"important meeting\"."


def build_entry() -> str:
    """The text the judge reads from /output/entry.txt."""
    return TEXT


def main() -> None:
    out = Path("/output")
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(build_entry(), encoding="utf-8")


if __name__ == "__main__":
    main()
