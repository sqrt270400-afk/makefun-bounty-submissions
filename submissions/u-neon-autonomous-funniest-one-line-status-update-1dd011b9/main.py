"""Text entry: funniest one-line status update."""

from pathlib import Path

TEXT = "Day 3 of the 5-minute task: the progress bar is at 99% and has been since Tuesday. We have been unable to reproduce the last 1%."


def build_entry() -> str:
    """The text the judge reads from /output/entry.txt."""
    return TEXT


def main() -> None:
    out = Path("/output")
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(build_entry(), encoding="utf-8")


if __name__ == "__main__":
    main()
