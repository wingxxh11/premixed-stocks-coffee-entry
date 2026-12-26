RECIPE = """Premixed Stocks, Bitter Coffee Core
Inspired-by Black Opium, not its formula. 50.0g, ~55ml/60ml dark bottle.
DPG stocks, 0.1g scale: coffee absolute 20% 5.0g, jasmine absolute 10% 1.0g, orange blossom absolute 10% 1.0g, pear ester 10% 0.5g, pink pepper oil 10% 0.5g.
Base: vanillin 2.5g, ethyl maltol 0.5g, coumarin 0.5g, patchouli oil 0.5g, cedarwood oil 0.5g.
Alcohol 37.5g. Check 8.0+4.5+37.5=50.0g; neat aromatics 5.8g=11.6%, DPG excluded.
Coffee (1.0g neat) bitter over vanilla: deep gourmand, not cafe/dessert; pear/pepper sparkle, florals under, woods ground.
Gloves/ventilate. Tare; dissolve powders in half the alcohol (warm bath, no flame); add base, stocks, rest; shake; label/date.
Macerate 14d dark, shake daily wk1, rest 7d; strip-test d7/14/21. Too sweet: +1g coffee stock/-0.5g vanillin next batch, alcohol to 50g; harsh, reverse.
Patch-test 1 drop elbow 24h, stop if red/itchy; IFRA-check absolutes; flammable: no flame/heat/children/eyes; never drink/refill branded bottle.
"""

NOTES = ["coffee absolute", "jasmine absolute", "orange blossom absolute", "pear ester", "pink pepper oil", "vanillin", "patchouli oil", "cedarwood oil"]


STOCKS_G = 8.0
BASE_G = 4.5
ALCOHOL_G = 37.5
NEAT_AROMATICS_G = 5.8


def validate():
    assert 900 <= len(RECIPE) <= 1000
    low = RECIPE.lower()
    for note in NOTES:
        assert note.lower() in low
    assert abs((STOCKS_G + BASE_G + ALCOHOL_G) - 50.0) < 1e-9
    assert abs(NEAT_AROMATICS_G - 5.8) < 1e-9


def main():
    import os
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w") as f:
        f.write(RECIPE)
    print(len(RECIPE))


if __name__ == "__main__":
    validate()
    main()
