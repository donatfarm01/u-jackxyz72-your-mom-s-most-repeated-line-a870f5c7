"""Your Mom's Most Repeated Line.

Writes the single line to /output/entry.txt. No network, no secrets,
no arguments: the line is the whole entry.
"""

import os

ENTRY = "Kalau nasinya tidak habis, nanti nasinya nangis."

OUTPUT_PATH = "/output/entry.txt"


def write_entry() -> str:
    """Write the line to /output/entry.txt and return the path."""
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    # Only the file we wrote gets its mode set; /output itself is never touched.
    os.chmod(OUTPUT_PATH, 0o644)
    return OUTPUT_PATH


if __name__ == "__main__":
    write_entry()
