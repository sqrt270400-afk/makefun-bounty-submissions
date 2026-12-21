"""Text entry: cat out of office."""

from pathlib import Path

TEXT = "I'm out of the office. I will be sleeping in a sunbeam until further notice. For urgent matters, leave a snack by the door and do not make eye contact."


def build_entry() -> str:
    """The line the judge reads from /output/entry.txt."""
    return TEXT


def main() -> None:
    out = Path("/output")
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(build_entry(), encoding="utf-8")


if __name__ == "__main__":
    main()
