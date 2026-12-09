#!/usr/bin/env python3
"""A Dog's One-Line Yelp Review.

A program that writes one short, funny Yelp review, written by a dog,
about an everyday object: the fire hydrant on Maple Street, reviewed
as if it were a restaurant.
"""

import os

# Parent pass: entrypoint re-verified locally; review text kept byte-exact.
REVIEW = (
    "Fire Hydrant, Maple St. \u2605\u2605\u2605\u2605\u2605 "
    "Five stars: no menu, no waiter, no bill, and the specials "
    "change daily. I have stopped by every day for three years "
    "and never once been served."
)


def main() -> None:
    text = REVIEW
    # Gate: UTF-8, 1-200 characters, not only whitespace, one line.
    encoded = text.encode("utf-8")
    decoded = encoded.decode("utf-8")
    assert decoded == text
    assert 1 <= len(text) <= 200
    assert text.strip() != ""
    assert "\n" not in text
    assert not text.endswith("\n")

    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
