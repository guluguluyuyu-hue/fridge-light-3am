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


def validate(entry: str) -> None:
    """Fail loudly if the entry ever drifts from the brief's requirements.

    Beyond the hard format limits (one line, 1-160 characters), the line
    must keep naming all three required elements: the leftover being
    eaten, the excuse mumbled in the moment, and who gets blamed at
    breakfast. Checking for those anchors here means a future edit that
    accidentally drops one breaks the run instead of silently shipping
    an entry that no longer answers the prompt.
    """
    assert "\n" not in entry and "\r" not in entry, "entry must be a single line"
    assert entry == entry.strip(), "entry must not have surrounding whitespace"
    assert 1 <= len(entry) <= 160, f"entry must be 1-160 chars, got {len(entry)}"
    lowered = entry.lower()
    assert "lasagna" in lowered, "entry must name the leftover being eaten"
    assert "just one corner" in lowered, "entry must keep the mumbled excuse"
    assert "blame dad" in lowered, "entry must name who gets blamed at breakfast"
    assert "3 a.m." in lowered, "entry must stay anchored at 3 a.m."


def main() -> None:
    """Validate the entry, then write it to /output/entry.txt."""
    validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
