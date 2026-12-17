# Iced matcha latte recipe card, ratio-first.
# Every quantity is in grams so a kitchen scale is the only measure needed.
# The card is assembled line by line: ratio, four steps, one temperature tip.

RATIO_LINE = (
    "Ratio (g): 4 ceremonial matcha : 50 hot water : "
    "170 milk : 10 sweetener : 120 ice."
)

STEPS = [
    "1. Sift 4g matcha into a bowl, add 50g water at 78°C, and whisk "
    "fast in a W until smooth, foamy and lump-free.",
    "2. Whisk in 10g honey or sugar until dissolved.",
    "3. Fill a glass with 120g ice; pour in 170g cold milk.",
    "4. Pour the matcha slowly over a spoon's back so it layers "
    "on top; stir once to drink.",
]

TIP_LINE = (
    "Tip: whisking water at 75–80°C, never boiling — "
    "hotter turns matcha bitter."
)


def build_card():
    lines = [RATIO_LINE, *STEPS, TIP_LINE]
    return "\n".join(lines)


def main():
    import os

    card = build_card()
    assert 1 <= len(card) <= 500, len(card)
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(card)
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open(os.path.join("output", "entry.txt"), "w", encoding="utf-8") as fh:
            fh.write(card)
    print(card)
    print("chars:", len(card))


if __name__ == "__main__":
    main()
