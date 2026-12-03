"""Reproduce the Fridge Raid Breakfast entry.

The entry is the $5 student breakfast recipe built from the listed fridge
ingredients only. This program is the reproducible artifact: it reads the
entry text and emits it unchanged (normalized to a single trailing newline)
into the output directory.
"""

import os


def load_entry() -> str:
    """Read the recipe text from entry.txt next to this script."""
    here = os.path.dirname(os.path.abspath(__file__))
    with open(os.path.join(here, "entry.txt"), encoding="utf-8") as f:
        return f.read()


def normalize(text: str) -> str:
    """Normalize the entry: strip surrounding blank lines, one trailing newline."""
    return text.strip() + "\n"


def emit_entry(text: str, out_dir: str) -> str:
    """Write the normalized entry to out_dir/entry.txt; return the path."""
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(normalize(text))
    return path


def main() -> None:
    text = load_entry()
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    emit_entry(text, out)


if __name__ == "__main__":
    main()
