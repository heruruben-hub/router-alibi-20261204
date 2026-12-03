#!/usr/bin/env python3
"""The Router's Alibi — one-line entry."""
import os

ENTRY = "Your Honor, I didn't drop the Wi-Fi — the microwave, three phones, and a haunted printer all jumped me at once, and I blinked first."


def main() -> None:
    assert "\n" not in ENTRY, "entry must be a single line"
    assert len(ENTRY) <= 199, f"entry too long: {len(ENTRY)} chars"
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as f:
            f.write(ENTRY + "\n")
    except OSError:
        os.makedirs("output", exist_ok=True)
        path = os.path.join("output", "entry.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
