"""Text entry: your Wi-Fi router's one-liner."""

from pathlib import Path

TEXT = "Wi-Fi router: every night at 11 I don't die from the signal — I die a little when you and your streaming service treat me like a dumb pipe."


def build_entry() -> str:
    """The text the judge reads from /output/entry.txt."""
    return TEXT


def main() -> None:
    out = Path("/output")
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(build_entry(), encoding="utf-8")


if __name__ == "__main__":
    main()
