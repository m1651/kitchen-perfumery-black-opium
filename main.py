import os

RECIPE = """Inspired-By Black Opium - 30g batch (~15% oils)

Need: 0.01g scale, glass bottle, pipettes, gloves, 25.5g perfumer's alcohol (ethanol).

Oils, 4.5g total (vanilla-coffee led):
Top: pear 0.45g, pink pepper 0.20g
Heart: black coffee 0.90g, jasmine absolute* 0.55g, orange blossom absolute* 0.45g
Base: vanilla 1.15g, patchouli 0.45g, cedarwood 0.35g

Steps:
1. Pour alcohol into bottle; add base, then heart, then top oils, weighing each.
2. Cap, shake gently 30 seconds; label with date/ingredients.
3. Macerate 3-4 weeks in a cool, dark cupboard, shaking every few days. Cure (rest) 48h after final shake, then decant to a spray bottle. If sharp, rest another week.

Safety: *Jasmine/orange blossom absolutes are potent allergens: stay at/below supplier/IFRA limits, never apply undiluted. Patch-test inside elbow for 24h; stop if red/itchy. Avoid eyes, face, broken skin. Flammable - keep from heat/flames, children, pets. Personal use only.
"""


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(RECIPE)


if __name__ == "__main__":
    main()
