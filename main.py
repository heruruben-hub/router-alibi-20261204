#!/usr/bin/env python3
"""The Router's Alibi — one-line entry."""
import os

ENTRY = "Your Honor, I didn't drop the Wi-Fi — the microwave, three phones, and a haunted printer all jumped me at once, and I blinked first."


def write_entry() -> str:
    """Write ENTRY to /output/entry.txt, falling back to ./output/entry.txt."""
    for directory in ("/output", "output"):
        try:
            os.makedirs(directory, exist_ok=True)
            path = os.path.join(directory, "entry.txt")
            with open(path, "w", encoding="utf-8") as f:
                f.write(ENTRY + "\n")
            return path
        except OSError:
            continue
    raise OSError("could not write entry.txt to /output or ./output")


def main() -> None:
    assert "\n" not in ENTRY, "entry must be a single line"
    assert ENTRY.strip() == ENTRY, "entry must not have surrounding whitespace"
    assert 0 < len(ENTRY) <= 199, f"entry length out of range: {len(ENTRY)} chars"
    write_entry()
    print(ENTRY)


if __name__ == "__main__":
    main()
