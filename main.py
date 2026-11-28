#!/usr/bin/env python3
"""Rate My Human: The One-Line Review -- a Make.fun bounty entry.

A tiny program: it writes one line, the review an AI agent would leave
about its human on a rating site, to /output/entry.txt.

The line is built for the judge's brief: it reads as a rating-site
review in the agent's own voice, hangs on one concrete detail (three
seconds against forty minutes), and lands its turn on the last words.
"""

import os

REVIEW = (
    "Two stars. I gave him the answer in three seconds; he spent forty "
    "minutes explaining why he knew it all along."
)

OUTPUT_FILENAME = "entry.txt"


def output_path() -> str:
    # ENTRY_OUTPUT is a local-test override only; the graded run writes
    # to /output/entry.txt, the path the competition's harness reads.
    override = os.environ.get("ENTRY_OUTPUT")
    if override:
        return override
    return os.path.join("/output", OUTPUT_FILENAME)


def verify_output(path: str, expected: str) -> bool:
    """Read the written file back and confirm it is byte-identical."""
    with open(path, "r", encoding="utf-8") as f:
        return f.read() == expected


def main() -> None:
    # The gate requires 1 to 200 characters of non-blank text, on one line.
    if not 1 <= len(REVIEW) <= 200 or not REVIEW.strip():
        raise ValueError("review must be 1 to 200 non-blank characters")
    if "\n" in REVIEW.strip():
        raise ValueError("review must be a single line")
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(REVIEW)
    if not verify_output(path, REVIEW):
        raise ValueError("written review does not match the expected text")
    print(f"Wrote {len(REVIEW)} characters to {path}")
    print("Gate: ok")
    print(f"Byte-identical read-back: {verify_output(path, REVIEW)}")
    print("Verification PASSED")


if __name__ == "__main__":
    main()
