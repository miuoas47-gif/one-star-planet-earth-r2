#!/usr/bin/env python3
"""One-Star Reviews of Planet Earth -- make.fun entry.

Writes a single one-line, under-160-character 1-star review of Planet
Earth to /output/entry.txt. Deterministic: the same line every run.
"""

import os

REVIEW = (
    "\u2605\u2606\u2606\u2606\u2606 Earth: great location, terrible upkeep. "
    "The roof is on fire, the basement is flooding, "
    "and the landlord blames the tenants."
)


def main():
    # The sealed gate wants UTF-8 text of 1 to 159 characters, one line,
    # not only white space. Fail loudly here instead of shipping a bad line.
    assert "\n" not in REVIEW, "review must be a single line"
    assert 1 <= len(REVIEW) <= 159, "review must be 1-159 characters"
    assert REVIEW.strip(), "review must not be only white space"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(REVIEW)
    print(REVIEW)


if __name__ == "__main__":
    main()
