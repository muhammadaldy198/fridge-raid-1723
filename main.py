import os

# One pan, clear timings, and no fiddly steps before breakfast.
TEXT = """Pea-Smash Soft-Egg Toasts
Serves 1 | 9 minutes | about 35g protein

Ingredients
100g frozen peas; 2 tbsp water; 100g 0% Greek yogurt; 1 tsp lemon juice; 1/2 tsp Dijon mustard; 1/2 tsp fine salt, divided; 1/4 tsp chilli flakes; 2 slices (80g) wholemeal bread; 2 eggs; 1 tsp butter or oil; 1/4 tsp black pepper.

Method
1. Put the peas and water in a lidded pan over medium heat for 2 minutes, until steaming hot. Tip into a bowl and roughly mash with the yogurt, lemon juice, mustard, 1/4 tsp salt and chilli flakes. Wipe the pan dry.
2. Toast the bread in the pan for 1 minute per side. Put it on a plate and spread thickly with the pea smash.
3. Whisk the eggs with the remaining 1/4 tsp salt. Melt the butter or heat the oil in the pan over low-medium heat, add the eggs and stir slowly for 2-3 minutes until soft, glossy curds form. Spoon over the toasts, finish with black pepper and eat at once.

Protein: eggs 12g + yogurt 10g + bread 8g + peas 5g = about 35g."""


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(TEXT + "\n")


if __name__ == "__main__":
    main()
