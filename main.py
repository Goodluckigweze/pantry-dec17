"""Midnight Rescue: Crispy Chickpea and Peanut Noodles recipe card."""
import os

ENTRY = """Midnight Rescue: Crispy Chickpea and Peanut Noodles (serves 1, 12 min)
Ingredients: 90g dry noodles; 120g tinned chickpeas, drained, patted dry; 1 tbsp oil; 2 tbsp peanut butter; 1 tbsp soy sauce; 1 tsp sugar; 1 tsp vinegar or lemon; 1/2 tsp chilli flakes; 80ml hot noodle water; 1 spring onion or 50g frozen peas.
1. Boil noodles in salted water 5-6 min until just tender, adding peas for last 1 min. Save 80ml water, drain well.
2. Meanwhile fry chickpeas in oil on high 4 min, shaking pan, until crisp golden edges form. Salt lightly.
3. Whisk peanut butter, soy, sugar, chilli and hot water into a glossy sauce, 30 seconds.
4. Toss noodles and chickpeas through sauce off heat 1 min until every strand shines. Add vinegar and spring onion last.
Pro tip: hot starchy water melts peanut butter smooth, so sauce clings instead of clumping; vinegar last keeps it bright, never heavy at midnight. Eat from the pan; no extra washing up."""
CAP = 1000

def main():
    assert 600 <= len(ENTRY) <= 950, len(ENTRY)
    assert len(ENTRY.encode("utf-8")) <= CAP
    assert ENTRY.isascii()
    assert ENTRY == ENTRY.strip() and ENTRY.count("\n") >= 5
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)
    print(f"{len(ENTRY)} chars, {len(ENTRY.encode('utf-8'))} bytes")

if __name__ == "__main__":
    main()
