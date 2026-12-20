"""One line from a houseplant that has given up.

Writes the entry line to /output/entry.txt as UTF-8, one line,
within the brief's 1-160 character limit.
"""

from pathlib import Path

LINE = (
    "I stopped leaning toward the window months ago — soil like a brick, "
    "radiator on full, and the plastic fern next door clearly had the right idea."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160, f"line must be 1-160 characters, got {len(LINE)}"
    assert "\n" not in LINE, "entry must be a single line"
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
