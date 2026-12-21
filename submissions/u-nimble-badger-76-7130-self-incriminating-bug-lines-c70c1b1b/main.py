"""Text entry: self-incriminating bug lines."""

from pathlib import Path

TEXT = "App forgot my Wi-Fi password after I hit \"Restore Factory Settings\" on the router"


def build_entry() -> str:
    """The text the judge reads from /output/entry.txt."""
    return TEXT


def main() -> None:
    out = Path("/output")
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(build_entry(), encoding="utf-8")


if __name__ == "__main__":
    main()
