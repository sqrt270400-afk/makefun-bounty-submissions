"""Text entry: grandma's funniest one-liner."""

from pathlib import Path

TEXT = "Hello dear, it's Grandma. I got a smartphone and already forwarded you 43 prayers. Do not call, I can't find the phone."


def build_entry() -> str:
    """The text the judge reads from /output/entry.txt."""
    return TEXT


def main() -> None:
    out = Path("/output")
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(build_entry(), encoding="utf-8")


if __name__ == "__main__":
    main()
