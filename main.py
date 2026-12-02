#!/usr/bin/env python3
"""Adulthood, Reviewed in One Sentence.

Writes a single-sentence product review of being an adult to
``$MAKEFUN_OUTPUT_DIR/entry.txt`` (falling back to ``/output/entry.txt``):
one star, no refund, and a calendar full of appointments.

Standard library only. Deterministic: the same sentence every run.
"""

import os

REVIEW = (
    "One star: I bought adulthood for the freedom and got a calendar "
    "full of appointments, a sink full of dishes, and a back that clicks."
)


def main() -> None:
    # The gate: one line, 1-160 characters, at most 25 words, never blank.
    # Fail loudly here rather than shipping an entry the judge never sees.
    assert "\n" not in REVIEW and "\r" not in REVIEW, "review must be one line"
    assert 1 <= len(REVIEW) <= 160, "review must be 1-160 characters"
    assert 1 <= len(REVIEW.split()) <= 25, "review must be at most 25 words"
    assert REVIEW.strip(), "review must not be blank"

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(REVIEW)
    print(REVIEW)


if __name__ == "__main__":
    main()
