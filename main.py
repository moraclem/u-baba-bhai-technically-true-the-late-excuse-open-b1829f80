"""Write one technically true excuse for being late to /output/entry.txt."""

from pathlib import Path

EXCUSE = (
    "I missed the turn, turned around, "
    "and missed it from the other direction."
)
OUTPUT_PATH = Path("/output/entry.txt")


def check_gate(text):
    """Raise ValueError unless text passes the single-line gate."""
    if not 1 <= len(text) <= 180:
        raise ValueError("excuse must be 1-180 characters")
    if "\n" in text or "\r" in text:
        raise ValueError("excuse must be a single line")
    if text != text.strip():
        raise ValueError("excuse must not have leading/trailing whitespace")
    if not text.strip():
        raise ValueError("excuse must not be only whitespace")


def main():
    check_gate(EXCUSE)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(EXCUSE + "\n", encoding="utf-8", newline="\n")


if __name__ == "__main__":
    main()
