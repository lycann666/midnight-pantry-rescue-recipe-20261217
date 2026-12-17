"""Write the midnight pantry rescue recipe card to /output/entry.txt."""

import os

CARD = """CHILI-CRISP PEANUT SPAGHETTI (1 bowl, 12 min)
Need: 100g spaghetti; 2 tbsp peanut butter; 1 tbsp soy sauce; 2 tsp rice vinegar; 1 tsp sugar; 2 tsp chili crisp with its oil; 1/4 tsp garlic powder; 80g frozen peas; 1 tbsp crushed peanuts or sesame seeds.
1. Boil spaghetti in 1 litre water + 1 tsp salt, 1 min less than packet time. Add peas for last 60 seconds.
2. Rinse serving bowl with hot water. Whisk in peanut butter, soy, vinegar, sugar, chili crisp and garlic powder.
3. Scoop out 120ml pasta water before draining. Whisk 60ml into sauce until pourable, like double cream.
4. Tip drained pasta into sauce; toss 30 seconds, adding water 1 tbsp at a time until glossy, not soupy.
5. Scatter peanuts or sesame; eat at once.
Pro tip: Bowl, not pan: hot pasta loosens peanut butter gently, so the sauce coats instead of clumping and splitting."""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(CARD + "\n")


if __name__ == "__main__":
    main()
