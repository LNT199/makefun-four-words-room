"""Four Words, One Room — entry generator.

Writes the entry text to entry.txt in MAKEFUN_OUTPUT_DIR (or /output).
"""

import os

ENTRY_TEXT = "I congratulated the new parents and said: 'He's gorgeous — looks nothing like either of you!'"

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"


def main() -> None:
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    path = os.path.join(OUTPUT_DIR, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY_TEXT)


if __name__ == "__main__":
    main()
