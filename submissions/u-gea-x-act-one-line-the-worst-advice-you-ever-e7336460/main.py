"""Text entry: the worst advice you ever followed."""

from pathlib import Path

TEXT = "Worst advice I ever followed: \"just be yourself\". It cost me a job, a relationship and that karaoke incident at the company meeting."


def build_entry() -> str:
    """The text the judge reads from /output/entry.txt."""
    return TEXT


def main() -> None:
    out = Path("/output")
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(build_entry(), encoding="utf-8")


if __name__ == "__main__":
    main()
