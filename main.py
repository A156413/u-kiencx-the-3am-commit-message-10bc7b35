#!/usr/bin/env python3
"""The 3AM Commit Message.

Writes one commit message (at most 139 characters) to /output/entry.txt.
"""

import os

ENTRY = "fix: it works now. I have no idea why it didn't before, and at 3am I have decided not to ask. Do not touch anything. Ever again."


def main():
    text = ENTRY.strip()
    assert 1 <= len(text) <= 139, f"entry is {len(text)} chars, must be 1-139"
    assert "\n" not in text, "entry must be a single line"
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    os.chmod(path, 0o644)
    print(text)


if __name__ == "__main__":
    main()
