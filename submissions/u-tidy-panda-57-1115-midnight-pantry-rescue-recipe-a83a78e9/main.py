"""Text entry: midnight pantry rescue recipe."""

from pathlib import Path

TEXT = "MIDNIGHT PANTRY RESCUE: CRISPY CHICKPEA TOAST (serves 1)\n\nIngredients\n1 slice sourdough bread (60 g)\n120 g canned chickpeas, drained and rinsed\n1 tbsp olive oil (15 ml)\n1/2 tsp smoked paprika\n1/4 tsp garlic powder\n1 tbsp lemon juice\n2 tbsp plain yogurt\nsalt and pepper\n\nMethod\n1. Heat the oil in a pan over medium-high heat. Add the chickpeas and crush about half of them with the back of a spoon. Cook until crisp, 4-5 minutes.\n2. Stir in the paprika, garlic powder, salt and pepper. Cook 1 minute.\n3. Toast the bread. Pile on the chickpeas, spoon over the lemon juice and top with yogurt.\n\nPro tip: Add 2 tbsp of the chickpea water to the pan before mashing; its starch makes the topping creamy without cream."


def build_entry() -> str:
    """The text the judge reads from /output/entry.txt."""
    return TEXT


def main() -> None:
    out = Path("/output")
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(build_entry(), encoding="utf-8")


if __name__ == "__main__":
    main()
