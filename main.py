"""Kitchen perfume recipe inspired by Black Opium's public notes.

The blend is built like the original reads: coffee and vanilla as
the warm core, jasmine and orange blossom as the white-flower
heart, pear and pink pepper for the bright opening, patchouli and
cedar underneath. Grams are sized for a 0.1 g kitchen scale and a
30 g finished batch, so a first-timer can weigh every line.
"""

import os

LIMIT = 1000

TITLE = "Black Opium-inspired kitchen perfume, 30 g batch (personal use, not a replica)"

# (grams, material, note it carries) -- concentrate first.
INGREDIENTS = [
    (1.2, "vanillin crystals", "vanilla"),
    (0.9, "coffee CO2 extract", "black coffee"),
    (0.8, "jasmine absolute", None),
    (0.7, "orange blossom absolute", None),
    (0.6, "patchouli oil", None),
    (0.5, "cedarwood oil", None),
    (0.3, "pink pepper oil", None),
    (0.2, "ethyl decadienoate", "pear"),
]
ALCOHOL_G = 24.8
TOTAL_G = 30.0


def ingredient_line():
    parts = []
    for grams, material, note in INGREDIENTS:
        label = f"{material} {grams:.1f} g"
        if note:
            label += f" ({note})"
        parts.append(label)
    return ", ".join(parts) + "."


def build_recipe():
    concentrate = round(sum(g for g, _, _ in INGREDIENTS), 1)
    assert abs(concentrate + ALCOHOL_G - TOTAL_G) < 1e-9
    strength = round(100 * concentrate / TOTAL_G)
    assert strength == 17, f"unexpected strength {strength}%"
    lines = [
        TITLE,
        "Weigh on a 0.1 g scale into a clean glass bottle:",
        ingredient_line(),
        f"Add perfumer's alcohol (96% ethanol) {ALCOHOL_G:.1f} g; "
        f"total {TOTAL_G:.1f} g, about 17% fragrance.",
        "Steps: 1) Add alcohol to the vanillin first and swirl until "
        "dissolved. 2) Add the oils and absolutes, cap, shake 1 minute. "
        "3) Macerate 14 days in a dark cupboard, shaking once a day; "
        "coffee and vanilla round out while the white flowers settle. "
        "4) Rest 3 more days, then pour through a coffee filter into a "
        "spray bottle if cloudy.",
        "Safety: patch-test one spray inside the elbow and wait 24 hours; "
        "stop if itching or redness. Keep off eyes, lips and broken skin, "
        "away from flames and children (flammable). Do not drink. "
        "Label with the date.",
    ]
    text = "\n".join(lines)
    for note in ("coffee", "vanilla", "jasmine", "orange blossom",
                 "pear", "pink pepper", "patchouli", "cedar"):
        assert note in text.lower(), f"missing note {note}"
    assert 0 < len(text) <= LIMIT, f"{len(text)} chars over {LIMIT}"
    return text


def destination():
    for key in ("MAKEFUN_OUTPUT_DIR", "OUTPUT_DIR"):
        folder = os.environ.get(key)
        if folder:
            return os.path.join(folder, "entry.txt")
    return "/output/entry.txt"


def run():
    target = destination()
    os.makedirs(os.path.dirname(target), exist_ok=True)
    with open(target, "wb") as handle:
        handle.write(build_recipe().encode("utf-8") + b"\n")


if __name__ == "__main__":
    run()
