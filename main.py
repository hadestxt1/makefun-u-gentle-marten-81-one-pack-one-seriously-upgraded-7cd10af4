"""Write the upgraded instant-noodle recipe to /output/entry.txt.

The competition gate accepts 1 to 1000 characters of UTF-8 text, so the
recipe is assembled from short labelled sections and checked against the
cap before anything is written.
"""

import os
import sys

CHAR_CAP = 1000

TITLE = "Miso-Tomato Jammy Bowl"

INGREDIENTS = (
    "1 pack (85g) instant noodles. Broth boost: 2 tsp oil, 1 tbsp "
    "tomato paste, 1 tsp white miso, 1/2 tsp sugar, 400ml water, 1/2 "
    "seasoning, 1 tsp lime juice. Protein: 70g shredded cooked "
    "chicken. Veg: 60g frozen peas, 30g spinach. Egg: 1. Toppings: "
    "1 sliced spring onion, 1 tsp chilli crisp, 1 tsp sesame."
)

STEPS = (
    "1) Egg in boiling water, simmer 6 min 30 sec; cool 2 min, peel. "
    "2) Medium heat: fry tomato paste in oil 90 sec till brick-red; "
    "stir in miso+sugar 20 sec. Add water+seasoning, boil. 3) Boil "
    "noodles 2 min (1 min under pack time); peas at 1:30, chicken at "
    "1:50. 4) Off heat: spinach 20 sec till wilted, lime in. "
    "Serve in warmed bowl with halved egg, onion, chilli crisp, sesame."
)

VARIATIONS = (
    "Variations: A) Peanut-lime: 1 tbsp peanut butter for miso, 2x "
    "lime. B) Mushroom: 80g mushrooms fried 3 min first, for chicken."
)

TIPS = (
    "Tips: 1) Undercook 60 sec; noodles finish in broth, never soggy. "
    "2) Lime last: acid stays bright vs rich miso. 3) Warm bowl 30 sec "
    "under hot tap; broth stays steaming."
)


def render_recipe():
    sections = [TITLE, INGREDIENTS, STEPS, VARIATIONS, TIPS]
    return "\n".join(sections) + "\n"


def main():
    text = render_recipe()
    if not 1 <= len(text) <= CHAR_CAP:
        sys.stderr.write("recipe length %d outside gate cap\n" % len(text))
        return 1
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
