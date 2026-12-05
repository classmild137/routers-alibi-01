#!/usr/bin/env python3
"""The Router's Alibi — a make.fun program/v1 entry.

Writes one funny line, in the voice of a WiFi router explaining why it
dropped the connection at exactly the wrong moment, to /output/entry.txt.

The line: the router did not fail mid-presentation. It saw its owner about
to say "as you can see on my screen" and refused to watch the lie happen.
The turn is the router taking the blame on purpose — a snarky, flimsy
excuse with a personality, not an error message.
"""

import os

SETUP = "I saw you were about to say 'as you can see on my screen' "
PUNCH = "and, honestly, I couldn't watch you lie like that."

LINE = SETUP + PUNCH


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
