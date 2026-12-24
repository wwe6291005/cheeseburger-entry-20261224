"""Write a one-line McDonald's-style cheeseburger recipe."""

import os

RECIPE = (
    "Steam-toast a bun; smash 45g salted beef, sear 60s till "
    "crisp-edged, flip, melt American cheese; add ketchup, mustard, "
    "onion, 2 pickles; wrap 30s to steam."
)


def output_path():
    if os.path.isdir("/output") or os.access("/", os.W_OK):
        return "/output/entry.txt"
    return os.path.join(os.getcwd(), "output", "entry.txt")


def main():
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(RECIPE + "\n")
    print(RECIPE)
    print(len(RECIPE))


if __name__ == "__main__":
    main()
