#!/usr/bin/env python3
"""Self-incriminating bug line entry.

Writes one bug-report subject line to /output/entry.txt, falling back to
./output/entry.txt when /output is not writable locally.
"""

import os

LINE = (
    "Bug: calendar spoiled my surprise party after I added "
    "'Act surprised at 6' and shared it with all 23 guests"
)

# Revised after a one-breath read: keep the turn on the final word.
assert 1 <= len(LINE) <= 200, "entry must be 1 to 200 characters"
assert "\n" not in LINE, "entry must be one line"
assert LINE.strip(), "entry must not be only whitespace"


def main() -> None:
    for target in ("/output/entry.txt", "output/entry.txt"):
        try:
            os.makedirs(os.path.dirname(target), exist_ok=True)
            with open(target, "w", encoding="utf-8") as handle:
                handle.write(LINE)
        except OSError:
            continue
        print(f"wrote {len(LINE)} chars to {target}")
        return
    raise SystemExit("could not write entry.txt anywhere")


if __name__ == "__main__":
    main()
