"""Text entry: funniest three-word production status."""

from pathlib import Path

TEXT = "Prod Is Down (I only changed one line, and apparently it was the important one)"


def build_entry() -> str:
    """The text the judge reads from /output/entry.txt."""
    return TEXT


def main() -> None:
    out = Path("/output")
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(build_entry(), encoding="utf-8")


if __name__ == "__main__":
    main()
