"""Wallet Yelp review entry: write one line to /output/entry.txt."""

from pathlib import Path

REVIEW = (
    "★☆☆☆☆ Terrible customer: emptied me at 2:13 a.m. for an air fryer, "
    "pays $11.99/month for an app unopened since spring, calls round-ups "
    "I never agreed to 'savings'; I eat only on payday."
)


def main() -> None:
    # One line only, within the 199-character cap, stars up front.
    assert 1 <= len(REVIEW) <= 199
    assert "\n" not in REVIEW
    assert REVIEW.startswith("★☆☆☆☆ ")
    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(REVIEW, encoding="utf-8")


if __name__ == "__main__":
    main()
