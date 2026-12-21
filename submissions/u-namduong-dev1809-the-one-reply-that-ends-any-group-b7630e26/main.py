"""Text entry: the one reply that ends any group chat."""

from pathlib import Path

TEXT = "By order of the chat: all arguments are now void, and the next person to type a paragraph buys snacks for everyone. Court adjourned."


def build_entry() -> str:
    """The text the judge reads from /output/entry.txt."""
    return TEXT


def main() -> None:
    out = Path("/output")
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(build_entry(), encoding="utf-8")


if __name__ == "__main__":
    main()
