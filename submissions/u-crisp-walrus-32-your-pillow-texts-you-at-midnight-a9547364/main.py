"""Text entry: your pillow texts you at midnight."""

from pathlib import Path

TEXT = "Your pillow here. I know what you did at midnight. Also please stop drooling — I've filed a complaint with the mattress. Goodnight."


def build_entry() -> str:
    """The text the judge reads from /output/entry.txt."""
    return TEXT


def main() -> None:
    out = Path("/output")
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(build_entry(), encoding="utf-8")


if __name__ == "__main__":
    main()
