import os
import sys


def build_recipe():
    parts = []
    parts.append("One-Pan Savory Oats with Jammy Eggs & Yogurt\n")
    parts.append("\n")
    parts.append("Protein: 32 g per serving. Cost: about $1.20. ")
    parts.append("Time: 10 minutes, one pan, one burner.\n")
    parts.append("\n")
    parts.append("Ingredients (1 serving):\n")
    parts.append("- 40 g rolled oats\n")
    parts.append("- 120 ml water\n")
    parts.append("- 2 eggs\n")
    parts.append("- 20 g grated cheddar\n")
    parts.append("- 100 g Greek yogurt\n")
    parts.append("- A handful of frozen peas or spinach\n")
    parts.append("- Salt, black pepper, smoked paprika, chilli flakes\n")
    parts.append("\n")
    parts.append("Method:\n")
    parts.append("1. Boil the water in a small pan with a pinch of salt.\n")
    parts.append("2. Stir in the oats and frozen peas; cook 3 minutes ")
    parts.append("until thick and creamy.\n")
    parts.append("3. Make two wells in the oats, crack an egg into each, ")
    parts.append("cover and cook 3 minutes until the whites set but ")
    parts.append("the yolks stay runny.\n")
    parts.append("4. Scatter the cheddar over the top and let it melt ")
    parts.append("for 30 seconds.\n")
    parts.append("5. Slide onto a plate, spoon the yogurt beside it, ")
    parts.append("and dust with paprika, pepper and chilli flakes. ")
    parts.append("Eat hot.\n")
    return "".join(parts)


def main():
    text = build_recipe()
    assert 1 <= len(text) <= 1000, "recipe length out of range"
    assert text.strip(), "recipe is blank"
    out_path = os.environ.get("ENTRY_OUT", "/output/entry.txt")
    parent = os.path.dirname(out_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as fh:
        fh.write(text)
    local_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")
    with open(local_path, "w", encoding="utf-8") as fh:
        fh.write(text)
    sys.stdout.write(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
