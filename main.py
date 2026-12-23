"""One-line McDonald's-style cheeseburger recipe."""

import os

RECIPE = (
    "Toast soft bun; sear thin 45g beef patty "
    "on hot griddle, salt, melt American cheese atop; "
    "add 2 pickle chips, diced onion, ketchup, mustard; "
    "cap, wrap 30s."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(RECIPE + "\n")


if __name__ == "__main__":
    main()
