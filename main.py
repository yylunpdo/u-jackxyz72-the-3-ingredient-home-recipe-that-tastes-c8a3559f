"""The 3-Ingredient Home Recipe That Tastes Expensive — make.fun entry.

Writes one line (at most 160 characters) to /output/entry.txt:
a 3-ingredient home recipe naming the three ingredients and the
one small trick that makes it taste like fine dining.
Python standard library only, no dependencies.
"""

import os

# Three ingredients: butter, white miso, spaghetti.
# The trick: browning the butter first, then emulsifying it with
# miso and starchy pasta water into a glossy caramel-umami sauce.
LINE = (
    "Brown 60g butter 3–4 min till hazelnutty, whisk in 2 tbsp white "
    "miso + a ladle of pasta water, toss 200g spaghetti 1 min: glossy "
    "caramel-umami silk for two."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160, len(LINE)
    assert "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
