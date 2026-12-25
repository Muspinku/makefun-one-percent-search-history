"""One Percent, One Last Line — make.fun entry program.

A phone at 1% battery does not waste its final words on a goodbye.
It spends them on the one errand that still matters: making sure
nobody ever sees that search history, especially the 3 a.m. part.

The program writes exactly one line to /output/entry.txt, which is
what the sealed scorer reads and the judge compares pairwise.

Voice anchor, beat by beat: the flat status report ("Battery: 1%."),
the mock-formal "Final request:", the corpse joke that raises the
stakes, then the small, specific shame of "the 3 a.m. ones" as the
closing twist. Nothing else is added; economy is the joke's engine.
"""

import os

ENTRY = (
    "Battery: 1%. Final request: whoever finds my corpse, please "
    "delete the search history. Especially the 3 a.m. ones."
)

OUTPUT_PATH = "/output/entry.txt"

# Sealed-scorer gate from the official kit: UTF-8 text of
# 1 to 159 characters, not only whitespace.
MIN_CHARS = 1
MAX_CHARS = 159


def verify(text: str) -> None:
    """Fail loudly before writing if the line would break the gate."""
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, gate is 1-159")
    if not text.strip():
        raise ValueError("entry is only whitespace")
    text.encode("utf-8")  # raises if not encodable as UTF-8


def main() -> None:
    verify(ENTRY)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    # One-line run report: length and headroom under the 159 gate.
    print(f"wrote {len(ENTRY)} chars ({MAX_CHARS - len(ENTRY)} to spare)")


if __name__ == "__main__":
    main()
