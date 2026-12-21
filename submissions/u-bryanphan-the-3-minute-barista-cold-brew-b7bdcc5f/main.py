"""Text entry: 3-minute barista cold brew."""

from pathlib import Path

TEXT = "110 g coarse coffee, 500 g water. Steep 14 h at room temperature; strain through a paper filter. Dilute 1:3 with ice water. Secret: bloom the grounds in 50 g warm water first."


def build_entry() -> str:
    """The text the judge reads from /output/entry.txt."""
    return TEXT


def main() -> None:
    out = Path("/output")
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(build_entry(), encoding="utf-8")


if __name__ == "__main__":
    main()
