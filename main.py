"""Rawon — East Java's black beef soup. Writes one recipe to /output/entry.txt."""

import os

RECIPE = (
    "Rawon — East Java's black beef soup. Keluak turns the broth inky "
    "black, earthy and faintly nutty; lemongrass and lime leaf lift every "
    "spoonful. Tender beef, crunchy sprouts, salted egg, sambal.\n\n"
    "Serves 4. 500 g beef shin, cubed. Bumbu halus: 5 shallots, 3 garlic "
    "cloves, 3 keluak nuts (cracked), 2 cm galangal, 2 cm turmeric, "
    "3 candlenuts, 1 tsp coriander, 1/2 tsp cumin. 2 lemongrass stalks, "
    "3 lime leaves, 2 bay leaves, 1.5 L water, 1 tbsp tamarind, 1 tbsp "
    "palm sugar, salt.\n\n"
    "Blend the bumbu with 2 tbsp water until smooth. Fry in 2 tbsp oil "
    "on medium heat 5 minutes, until dark, fragrant, the oil separating. "
    "Add lemongrass, lime and bay leaves; fry 1 minute. Add beef; brown "
    "the edges, about 5 minutes. Add water, boil, skim, then simmer low, "
    "covered, 90 minutes, until the beef yields and the broth is black "
    "and glossy. Stir in tamarind, palm sugar, 1 tsp salt; simmer "
    "5 minutes. Taste: earthy, sour-edged, quietly hot.\n\n"
    "Serve over rice with bean sprouts, spring onion, sambal, salted egg."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(RECIPE)


if __name__ == "__main__":
    main()
