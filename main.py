"""Entry: your Wi-Fi router finally confesses.

One line, one sentence, written to entry.txt in the output
directory. The router's grudge is specific: perfect timing
for revenge, and years of unthanked family infrastructure.
"""
import os

# Revised after a form check: one line, one sentence, deadpan.
TEXT = (
    "I only die during your movie's best scene because you "
    "named me 'LivingRoom_5G' and have never once thanked "
    "me for carrying this entire family."
)


def main():
    assert "\n" not in TEXT, TEXT
    out = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
