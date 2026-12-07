#!/usr/bin/env python3
"""One Perfect Dish: Rendang Sapi — a concrete Indonesian recipe.

Writes the chosen recipe to /output/entry.txt (UTF-8, 1-1000 chars).
Gate: /output/entry.txt must be UTF-8 text of 1 to 1000 characters, not only white space.
"""
import os

RECIPE = """RENDANG SAPI — West Sumatra's slow-braised beef in spiced coconut milk.

Serves 4. Beef 500g, cubed; coconut milk 400ml; lemongrass 2 stalks, bruised; galangal 3cm; 1 turmeric leaf; 3 kaffir lime leaves; tamarind 1 tsp; palm sugar 1 tsp; salt.

Spice paste: 8 shallots, 5 garlic cloves, 4 red chillies, 3cm ginger, 3cm galangal, 1 tsp turmeric, 1 tsp coriander, 1/2 tsp cumin — blend smooth.

Fry the paste in 2 tbsp oil for 3 minutes until fragrant. Add the beef and coat it well. Pour in the coconut milk, lemongrass, galangal and leaves. Simmer on low for 2 hours, stirring now and then, until the milk splits and the oil glistens. Stir in the tamarind, palm sugar and salt. Cook 30 minutes more until the beef is dark, tender and almost dry.

Serve with steamed rice. The beef turns mahogany, meltingly soft, soaked in caramelised coconut and chilli heat — rich, smoky, quietly fiery."""

OUT = "/output/entry.txt"


def main():
    os.makedirs("/output", exist_ok=True)
    text = RECIPE.strip() + "\n"
    assert 1 <= len(text) <= 1000, f"entry is {len(text)} chars, must be 1-1000"
    with open(OUT, "w", encoding="utf-8") as f:
        # Write the recipe verbatim as the entry.
        f.write(text)
    print(f"wrote {OUT}: {len(text)} chars")


if __name__ == "__main__":
    main()
