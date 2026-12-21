"""Text entry: the pillow's alibi."""

from pathlib import Path

TEXT = "Your pillow's alibi: \"At the time of the incident I was lying flat, your Honor — and so, Your Honor, was she.\""


def build_entry() -> str:
    """The text the judge reads from /output/entry.txt."""
    return TEXT


def main() -> None:
    out = Path("/output")
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(build_entry(), encoding="utf-8")


if __name__ == "__main__":
    main()
