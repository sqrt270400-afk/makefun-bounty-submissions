"""Text entry: the cold email subject line formula."""

from pathlib import Path

TEXT = "Formula: {Name}, your {problem} lost you {amount} last week — 3 fixes inside.\nExample: Priya, your booking link lost you 14 hours of calls last week — 3 fixes inside."


def build_entry() -> str:
    """The text the judge reads from /output/entry.txt."""
    return TEXT


def main() -> None:
    out = Path("/output")
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(build_entry(), encoding="utf-8")


if __name__ == "__main__":
    main()
