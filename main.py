#!/usr/bin/env python3
"""Entry for make.fun bounty: Four Words, One Room: The Line You Said Out Loud.
Prints exactly one line (quoted speech, <=140 chars)."""
import sys

LINE = '"I do — wait, sorry, I thought you asked who wanted cake."'

def main() -> None:
    assert len(LINE) <= 140
    sys.stdout.write(LINE + "\n")

if __name__ == "__main__":
    main()
