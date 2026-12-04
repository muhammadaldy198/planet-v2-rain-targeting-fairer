#!/usr/bin/env python3
"""Planet Earth v2.0 patch note: one line, written to /output/entry.txt."""
import os
# Gate: UTF-8, 1-180 characters, single line.

LINE = "Fixed: rain now falls on the whole picnic, not just the sandwiches; targeting is fairer, not kinder."


# Changelog voice: one fix, stated dry, punchline last.
def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
