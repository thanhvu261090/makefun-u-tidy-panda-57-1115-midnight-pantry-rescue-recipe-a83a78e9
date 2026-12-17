import os

ENTRY = """MISO-BUTTER SAVOURY OATS + CRISPY CHILLI EGG
Serves 1 · 10 min · one small pan
Ingredients: 50g rolled oats, 350ml water, 1 tbsp white miso, 10g butter, 80g frozen peas, 1 egg, 1 tsp soy sauce, 1 tsp chilli crisp (or 1/2 tsp flakes + 1 tsp oil), 1 tsp sesame seeds, black pepper, lemon wedge (optional).
Method:
1. Simmer oats + water 4 min, stirring, until porridge-thick; stir in peas for the final 1 min.
2. Off the heat, whisk miso with 2 tbsp hot oat water, then fold in with butter + soy. Taste: salty-savoury, never bland.
3. Fry the egg in the chilli crisp on high for 90 sec until edges are lacy and yolk still runny; spoon the chilli oil over.
4. Bowl the oats, crown with egg, sesame, pepper and lemon. Eat at once, breaking the yolk through.
Tip: Never boil miso — it kills the aroma. Off-heat with butter, it gives instant dashi-like depth from two pantry staples.
"""


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    print(ENTRY, end="")


if __name__ == "__main__":
    main()
