"""Deterministic make.fun bounty entry for Bitcoin Closing Price on 7 December."""

import os

ENTRY = (
    "$45,271 \u2014 Bitcoin's relief bounce stalls at the 23.6% Fibonacci "
    "retracement of the $59,640-to-$40,833 crash, where trapped longs from "
    "the Dec 3 breakdown sell into strength."
)


def main() -> None:
    """Write the hardcoded entry to /output/entry.txt (or ./output/entry.txt) and print it."""
    for output_dir in ("/output", os.path.join(".", "output")):
        try:
            os.makedirs(output_dir, exist_ok=True)
            with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
                f.write(ENTRY)
            break
        except OSError:
            continue

    print(ENTRY)


if __name__ == "__main__":
    main()
