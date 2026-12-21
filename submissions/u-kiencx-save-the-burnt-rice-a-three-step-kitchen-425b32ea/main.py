"""Text entry: save the burnt rice - three steps."""

from pathlib import Path

TEXT = "1. Set the hot pot in an ice-water bath to stop the cooking; do not stir.\n2. Scoop the unburnt top layer onto a plate with a spatula, leaving the scorched bottom behind.\n3. Spread the rice on a wide plate for 2 minutes to let steam escape, then fluff with a fork."


def build_entry() -> str:
    """The text the judge reads from /output/entry.txt."""
    return TEXT


def main() -> None:
    out = Path("/output")
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(build_entry(), encoding="utf-8")


if __name__ == "__main__":
    main()
