"""The Dinner Table Argument Line - make.fun entry.

Writes one sharp, funny, unpopular food-opinion sentence to
/output/entry.txt. Pure stdlib, deterministic, no network.
"""

import os

LINE = "Ketchup on steak isn't a crime, it's a confession that the steak was boring to begin with."


def main():
    # Gate: one line, one sentence, 1-180 characters, no trailing newline.
    assert 1 <= len(LINE) <= 180, "entry must be 1-180 characters"
    assert "\n" not in LINE and LINE.count(".") == 1, "entry must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
