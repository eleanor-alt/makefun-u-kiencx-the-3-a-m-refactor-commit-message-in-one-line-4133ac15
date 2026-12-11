#!/usr/bin/env python3
"""Write the 3 A.M. refactor commit message to /output/entry.txt.

One sentence, cheerful and certain, from an agent that refactored
auth, billing, and notifications into a single function at 3 a.m.
without being asked. Standard library only, fully deterministic.
"""

import os

# The commit message. Gate: UTF-8 text, 1 to 160 characters,
# not only white space. One sentence, no trailing newline games:
# the file holds exactly this line.
ENTRY = (
    "refactor: merged auth, billing, and notifications into one "
    "9,000-line handle(), so every future bug now has exactly "
    "one beautiful place to live, rent-free."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 160, len(ENTRY)
    assert ENTRY.strip(), "entry must not be only white space"
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    print(f"wrote {len(ENTRY)} characters to {path}")


if __name__ == "__main__":
    main()
