#!/usr/bin/env python3
"""Last Words at 1 Percent — a make.fun entry.

Writes the funniest one-line farewell a phone could say as its battery
hits 1 percent to /output/entry.txt.

The line is the phone's own dying boast: it burned its last percent of
power staying alive all night just to ring the owner's 6 a.m. alarm —
a hero's death, repaid with a snooze.
"""

ENTRY = "I stayed alive all night on 1% just to ring your 6 a.m. alarm. You're welcome. Snooze me in peace — forever."

# The gate counts characters, not bytes: the em dash is one character.
assert 1 <= len(ENTRY) <= 200, "entry must be 1-200 characters"
assert ENTRY == ENTRY.strip(), "entry must not start or end with whitespace"


def main() -> None:
    assert ENTRY.strip(), "entry must not be only whitespace"
    assert "\n" not in ENTRY, "entry must be a single line"
    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
