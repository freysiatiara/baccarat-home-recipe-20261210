import os

ENTRY = """Original inspired-by recipe, not the commercial formula: 50g at 20%.
Weigh 10.00g concentrate: ambroxan 3.00g (ambergris-like mineral amber); amberwood accord 2.00g; Atlas cedarwood oil 1.20g; fir balsam absolute 0.80g; ethyl maltol 10% in DPG 1.20g (sugar-cane sweetness); jasmine absolute 10% in DPG 0.80g; saffron absolute 1% in DPG 0.60g; atranol-free oakmoss 10% in DPG 0.40g. Sum: 3+2+1.2+0.8+1.2+0.8+0.6+0.4=10.00g. Stocks/accords: perfumery suppliers. Saffron/jasmine top, amber heart, balsam/cedar base.
Method: in a glass bottle add 40.00g perfumer's alcohol (96% ethanol) to the concentrate: 10+40=50.00g at 20%. Cap, stand in warm water, shake until ambroxan dissolves. Macerate dark/cool 4 weeks, shaking daily in week 1. If cloudy, chill overnight and paper-filter. Decant to spray bottle, rest 3 days; judge on skin after 30 minutes, not from the bottle.
Use: patch-test first; 1-2 sprays on pulse points; avoid eyes/broken skin and flame. Store dark, cool; use within 12 months."""


def main():
    if not ENTRY.strip() or not 1 <= len(ENTRY) <= 1000:
        raise ValueError("entry length out of range")
    ENTRY.encode("utf-8")  # fail early if the text is not valid UTF-8
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
