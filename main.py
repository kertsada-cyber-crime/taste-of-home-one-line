"""Taste of Home: One Line, One Trick — make.fun entry.

Writes a single home recipe line to /output/entry.txt: one dish
(roast chicken) and the one trick that makes it taste like home
(garlic butter tucked under the skin, so the bird bastes itself
while the skin turns golden and crackling).
"""

import os


def main() -> None:
    line = (
        "Roast chicken: slide garlic butter under the skin, so it bastes "
        "itself while the skin turns golden and crackling — Grandma said "
        "a dry bird counts as a family emergency."
    )
    # Gate: one line, 1-200 characters, not only whitespace.
    text = line.strip()
    assert 1 <= len(text) <= 200, f"entry length {len(text)} out of range"
    assert "\n" not in text
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line + "\n")


if __name__ == "__main__":
    main()
