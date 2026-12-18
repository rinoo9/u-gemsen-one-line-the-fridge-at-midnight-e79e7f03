"""One Line: The Fridge at Midnight.

Writes the single-sentence entry to entry.txt inside the directory
named by MAKEFUN_OUTPUT_DIR, falling back to /output.
"""

import os

ENTRY = (
    "At 12:04 a.m. the fridge watched Dana, lit blue by its open door, "
    "eat the last quarter of her "
    "roommate Priya's $38 birthday cheesecake with her bare hands, then "
    "re-smooth the frosting with a butter knife so Priya would spend "
    "breakfast blaming the bakery for shorting her."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    os.chmod(path, 0o644)
    print(ENTRY)


if __name__ == "__main__":
    main()
