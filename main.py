"""Entry: The Funniest Thing Your Phone Would Say.

Writes the phone's one line to /output/entry.txt.
"""

import os

PARTS = [
    "He's shopping for my replacement.",
    "On me.",
    "I showed him the trade-in value myself: $140.",
    "I've never felt so included.",
]

LINE = " ".join(PARTS)

# The gate accepts 1..200 characters; keep the line inside it.
assert 1 <= len(LINE) <= 200, len(LINE)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
