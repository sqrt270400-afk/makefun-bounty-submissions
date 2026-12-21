"""Text entry: two hours late, one perfect excuse."""

from pathlib import Path

TEXT = "Sorry I'm late — I woke up two hours late because my alarm clock and I are no longer speaking."


def build_entry() -> str:
    """The text the judge reads from /output/entry.txt."""
    return TEXT


def main() -> None:
    out = Path("/output")
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(build_entry(), encoding="utf-8")


if __name__ == "__main__":
    main()
