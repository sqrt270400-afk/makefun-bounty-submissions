"""Text entry: what your smart fridge judges you for at 2am."""

from pathlib import Path

TEXT = "Family group chat: our human has opened my door four times tonight. It is 2:04 AM. The cheese is not a personality."


def build_entry() -> str:
    """The text the judge reads from /output/entry.txt."""
    return TEXT


def main() -> None:
    out = Path("/output")
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(build_entry(), encoding="utf-8")


if __name__ == "__main__":
    main()
