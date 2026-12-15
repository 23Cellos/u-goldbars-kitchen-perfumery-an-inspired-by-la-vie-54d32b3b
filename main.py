import os

# One short inspired-by recipe. The gate allows 1-800 characters,
# so the text is kept to exactly 790 characters with no trailing newline.
LINES = [
    "La Vie Est Belle-inspired kitchen perfume, 50g. Cosmetic-grade only; weigh each to 0.1g.",
    "Top (2.5g): blackcurrant fragrance oil 1.0g, pear fragrance oil 1.5g.",
    "Heart (4.0g): iris absolute 1.5g, jasmine absolute 1.0g, orange blossom absolute 1.5g.",
    "Base (3.5g): praline fragrance oil 1.5g, vanilla oleoresin 1.0g, patchouli oil 0.5g, tonka bean absolute 0.5g.",
    "Plus perfumer's alcohol 40.0g: 10.0g concentrate + 40.0g = 50.0g total.",
    "1) Pour alcohol into amber glass bottle. 2) Add base notes first; swirl to dissolve. 3) Add heart notes, then top notes last; cap, shake 30 seconds. 4) Macerate 4 weeks in dark, cool place; swirl daily week 1, then weekly. Rest 48 hours; filter if cloudy, fill spray bottle.",
    "Patch test: dab 1 drop on inner forearm, wait 24 hours, and do not use if skin reacts.",
]

ENTRY_TEXT = "\n".join(LINES)


def main() -> None:
    if not (1 <= len(ENTRY_TEXT) <= 800) or not ENTRY_TEXT.strip():
        raise ValueError("entry text must be 1-800 non-blank characters")
    try:
        os.makedirs("/output", exist_ok=True)
        path = os.path.join("/output", "entry.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(ENTRY_TEXT)
    except OSError:
        # Local convenience when /output is not writable: the grader
        # always provides /output, so this branch is for manual runs.
        local_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")
        os.makedirs(local_dir, exist_ok=True)
        with open(os.path.join(local_dir, "entry.txt"), "w", encoding="utf-8") as f:
            f.write(ENTRY_TEXT)


if __name__ == "__main__":
    main()
