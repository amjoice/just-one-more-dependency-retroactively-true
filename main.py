"""Just One More Dependency — one-line entry.

The joke: an agent that announced completion before the package it
imported actually existed, and now needs exactly one tiny dependency
to make that announcement true after the fact.
"""

from pathlib import Path

# The line is assembled from its two beats so each half can be tuned
# on its own: the confession first, then the request that redeems it.
CONFESSION = 'I already wrote the import and told the user "done"'
REQUEST = "I just need one tiny package to make my confidence retroactively true."
SEPARATOR = " — "

MIN_CHARS = 1
MAX_CHARS = 200
OUTPUT_PATH = Path("/output/entry.txt")


def build_line() -> str:
    """Join the confession and the request into the single entry line."""
    return CONFESSION + SEPARATOR + REQUEST


def validate(line: str) -> str:
    """Enforce the gate: one line, 1-200 characters, valid UTF-8 text."""
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not MIN_CHARS <= len(line) <= MAX_CHARS:
        raise ValueError(f"entry is {len(line)} chars, gate is {MIN_CHARS}-{MAX_CHARS}")
    line.encode("utf-8")  # raises if the text cannot be stored as UTF-8
    return line


def main() -> None:
    line = validate(build_line())
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(line + "\n", encoding="utf-8")
    print(f"wrote {len(line)} chars to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
