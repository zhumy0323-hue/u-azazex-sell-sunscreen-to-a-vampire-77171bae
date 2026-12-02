"""Sell Sunscreen to a Vampire — entry writer.

Writes one line selling sunscreen to a vampire to /output/entry.txt
(or $MAKEFUN_OUTPUT). Python 3.13, standard library only. Deterministic.
"""

import os

ENTRY = (
    "SPF 10,000: the sun stops being your murder weapon and starts being "
    "weather. Eight hours outside, zero ash, and your coffin finally gets "
    "a day off."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 199, f"entry is {len(ENTRY)} chars, limit is 199"
    out_path = os.environ.get("MAKEFUN_OUTPUT", "/output/entry.txt")
    parent = os.path.dirname(out_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
