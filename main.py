#!/usr/bin/env python3
"""Entry for make.fun bounty 'The Office One-Liner Open'.

Writes a single office one-liner to /output/entry.txt.
Deterministic: always writes the exact same line.
No external dependencies, no network access.
"""

ENTRY = "Sarah labels her lunch in the fridge with her full name, job title, and a threat, and honestly, it's the only document in this office anyone actually reads."


def main() -> None:
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
