"""Your Fridge Light Saw Everything at 3 A.M. — make.fun entry.

Writes one line (1-160 characters), spoken by the fridge light at 3 a.m.,
to /output/entry.txt. The line names the leftover being eaten, the excuse
mumbled in the moment, and who gets blamed at breakfast, then turns on
its last clause.
"""

import os

ENTRY = (
    "3 a.m., fork in Mom's cold lasagna, mumbling 'just one corner so it fits.' "
    "At breakfast you'll blame Dad; I'll say nothing — same as the night he blamed you."
)


def main() -> None:
    assert "\n" not in ENTRY, "entry must be a single line"
    assert 1 <= len(ENTRY) <= 160, f"entry must be 1-160 chars, got {len(ENTRY)}"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
