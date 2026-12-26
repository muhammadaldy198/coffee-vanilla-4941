import os

TEXT = """Black Opium-inspired eau de parfum, 30.0g, oils 4.5g (15%), alcohol 25.5g. Bitter coffee and vanilla carry it.
Tools: 0.01g scale, amber bottle, pipettes, labels. Cosmetic only.
Coffee CO2 extract 1.3g, vanilla absolute 0.9g, vanillin 0.4g, jasmine sambac absolute 0.4g, orange blossom absolute 0.4g, ethyl decadienoate (pear ester) 0.2g, pink pepper CO2 extract 0.1g, dark patchouli oil 0.5g, Atlas cedarwood oil 0.3g.
1. Dissolve vanillin in 8.0g alcohol, warm bath, swirl clear.
2. Add vanilla, coffee, patchouli, cedarwood; swirl.
3. Add jasmine, orange blossom; swirl.
4. Add pear ester, pink pepper last; swirl.
5. Top alcohol to 30.0g. Cap, label date, 15%.
Macerate sealed, cool, dark, 28 days; shake daily week 1, then shut. Chill overnight, paper-filter, bottle. Store cool.
WARNING: patch-test inner elbow, wait 24-48h before wider use. Wash off, stop if redness, burning, itching. Keep off broken skin, from eyes/flame. Check IFRA Cat.4 limits; if lower, cut that material for alcohol.
"""

assert 960 <= len(TEXT) <= 1000, len(TEXT)
assert abs(1.3 + 0.9 + 0.4 + 0.4 + 0.4 + 0.2 + 0.1 + 0.5 + 0.3 - 4.5) < 1e-9
assert abs(4.5 + 25.5 - 30.0) < 1e-9
assert (1.3 + 1.3) / 4.5 >= 0.50
for note in ("coffee", "vanilla", "jasmine", "orange blossom", "pear",
             "pink pepper", "patchouli", "cedar"):
    assert note in TEXT.lower(), note
for banned in ("checkpoint", "qc", "wear"):
    assert banned not in TEXT.lower(), banned

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT)
