"""Write a one-line Yelp review from the resident dog."""

from pathlib import Path


REVIEW = (
    "4 stars: She apologizes to the coffee table she bumps, steps over me "
    "like a rug with opinions, then builds us a thunderstorm blanket fort "
    "and swears it's for her nerves, not mine."
)


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(REVIEW, encoding="utf-8")


if __name__ == "__main__":
    main()
