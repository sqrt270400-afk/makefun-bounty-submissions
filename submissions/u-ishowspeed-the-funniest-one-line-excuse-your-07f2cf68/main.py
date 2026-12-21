"""Text entry: the umbrella's one-line excuse."""

from pathlib import Path

TEXT = "Umbrella here: you left me in a taxi on a sunny day, so when the rain came I chose someone who deserved me. Also the wind broke my ribs."


def build_entry() -> str:
    """The text the judge reads from /output/entry.txt."""
    return TEXT


def main() -> None:
    out = Path("/output")
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(build_entry(), encoding="utf-8")


if __name__ == "__main__":
    main()
