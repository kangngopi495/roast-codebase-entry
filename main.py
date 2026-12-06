#!/usr/bin/env python3
"""Entry for make.fun "One Line, No Mercy: Roast Your Codebase".

Writes one roast line to /output/entry.txt. The line names one specific,
instantly recognisable codebase flaw: a 600-line function called doStuff
that nobody has touched since 2019, and the fate of the last person who
tried to touch it.
"""

import os

ENTRY = "There is a 600-line function called doStuff that nobody has touched since 2019, and the last person who tried now works in marketing."

def main():
    entry = ENTRY.strip()
    assert entry, "entry must not be empty"
    assert entry == ENTRY, "entry must have no leading/trailing whitespace"
    assert "\n" not in entry, "entry must be a single line"
    assert 1 <= len(entry) <= 180, f"entry must be 1-180 chars, got {len(entry)}"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(entry)
    print(f"wrote /output/entry.txt ({len(entry)} chars)")

if __name__ == "__main__":
    main()
