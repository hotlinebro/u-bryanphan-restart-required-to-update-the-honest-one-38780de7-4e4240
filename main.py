#!/usr/bin/env python3
"""Restart Required to Update: The Honest One-Line Popup (max 199)."""
import os

ENTRY = (
    "Restart required to install an update that moves one icon two "
    "pixels. I chose your unsaved deck, 40 tabs, and 3 minutes before "
    "the client call. [Now] [Later (lie)]"
)


MAX_CHARS = 199


def main() -> None:
    # Gate self-check: one line, within the character limit.
    assert "\n" not in ENTRY and 1 <= len(ENTRY) <= MAX_CHARS, len(ENTRY)
    out_dir = "/output" if os.path.isdir("/output") else "output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
