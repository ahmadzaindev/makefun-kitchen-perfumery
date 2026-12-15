"""Kitchen Perfumery: an inspired-by La Vie Est Belle recipe.

Brief order: (1) one short DIY recipe from the public notes,
(2) top blackcurrant/pear, heart iris/jasmine/orange blossom,
base praline/vanilla/patchouli/tonka, (3) every ingredient in
grams a beginner can weigh, (4) mixing and maceration steps in
order, (5) ends with one patch-test note. Gate: 1-800 chars.

Three candidate blends are weighed below; the balanced one --
sweet praline-vanilla base, bright pear top, iris heart kept
powdery rather than soapy -- is the one printed.
"""

import os

LIMIT = 800
TOTAL_G = 50.0          # one small bottle, kitchen-scale size
ALCOHOL_G = 40.0        # perfumer's alcohol; 20% concentrate

# Grams of cosmetic-grade fragrance oil per note, by candidate.
BLENDS = {
    "sweet": {
        "blackcurrant": 0.6, "pear": 0.8,
        "iris": 1.0, "jasmine": 1.0, "orange blossom": 0.6,
        "praline": 2.4, "vanilla": 2.0, "patchouli": 0.4,
        "tonka bean": 1.2,
    },
    "balanced": {
        "blackcurrant": 0.8, "pear": 1.0,
        "iris": 1.4, "jasmine": 1.1, "orange blossom": 0.8,
        "praline": 1.7, "vanilla": 1.4, "patchouli": 0.6,
        "tonka bean": 1.2,
    },
    "fresh": {
        "blackcurrant": 1.2, "pear": 1.6,
        "iris": 1.2, "jasmine": 1.2, "orange blossom": 1.2,
        "praline": 1.0, "vanilla": 0.9, "patchouli": 0.5,
        "tonka bean": 1.2,
    },
}

TOP = ("blackcurrant", "pear")
HEART = ("iris", "jasmine", "orange blossom")
BASE = ("praline", "vanilla", "patchouli", "tonka bean")


def blend_score(notes):
    """Reward the published shape: bright top, floral heart,
    and a praline-vanilla base that leads without swamping."""
    top = sum(notes[n] for n in TOP)
    heart = sum(notes[n] for n in HEART)
    base = sum(notes[n] for n in BASE)
    total = 0
    total -= abs(top - 1.8) * 4
    total -= abs(heart - 3.3) * 4
    total -= abs(base - 4.9) * 4
    # Every public note present and weighable at 0.1 g steps.
    total += 2 * sum(1 for v in notes.values() if v >= 0.5)
    return total


def recipe():
    name = max(BLENDS, key=lambda k: blend_score(BLENDS[k]))
    notes = BLENDS[name]
    assert abs(sum(notes.values()) + ALCOHOL_G - TOTAL_G) < 0.01
    def grams(group):
        return ", ".join("%s %.1f g" % (n, notes[n])
                         for n in group)
    lines = [
        "La Vie Est Belle, inspired-by kitchen blend (50 g). "
        "Use cosmetic-grade fragrance oils and a 0.1 g scale.",
        "Top: " + grams(TOP) + ". Heart: " + grams(HEART) +
        ". Base: " + grams(BASE) +
        ". Perfumer's alcohol 40.0 g.",
        "Mix base, then heart, then top oils in a clean glass "
        "jar; rest 24 hours. Add the alcohol, cap, and shake "
        "gently. Macerate in a dark cupboard away from flame "
        "for 2-4 weeks, shaking daily the first week, then "
        "pour into a spray bottle; it smells sweetest after "
        "week three.",
        "Patch-test one drop on your inner elbow and wait 24 "
        "hours before wearing; stop if it irritates.",
    ]
    return "\n".join(lines)


def main():
    text = recipe()
    assert 1 <= len(text) + 1 <= LIMIT, len(text)
    for note in TOP + HEART + BASE:
        assert note in text, note
    assert text.rsplit("\n", 1)[-1].startswith("Patch-test")
    payload = text + "\n"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
        with open(os.path.join(out_dir, "entry.txt"), "w",
                  encoding="utf-8") as fh:
            fh.write(payload)
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as fh:
            fh.write(payload)
    print(text)


if __name__ == "__main__":
    main()
