"""One-Line Cheeseburger Recipe.

Writes a single-line, classic fast-food style cheeseburger recipe
(at most 160 characters) to /output/entry.txt.
"""

import os

RECIPE = (
    "Toast soft sesame bun; smash 45g beef patty thin, sear 60s, "
    "salt, flip, melt American cheese; stack 2 pickles, "
    "1tsp diced onion, 1tsp ketchup, 1/2tsp mustard."
)


def main() -> None:
    assert 1 <= len(RECIPE) <= 160, f"recipe is {len(RECIPE)} chars"
    assert "\n" not in RECIPE

    output_dir = "/output"
    try:
        os.makedirs(output_dir, exist_ok=True)
        path = os.path.join(output_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(RECIPE + "\n")
    except OSError:
        # Local run without permission to create /output: fall back
        # to a local output folder next to this script.
        output_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")
        os.makedirs(output_dir, exist_ok=True)
        path = os.path.join(output_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(RECIPE + "\n")

    print(RECIPE)
    print(f"({len(RECIPE)} characters, written to {path})")


if __name__ == "__main__":
    main()
