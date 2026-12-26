"""Entry for the make.fun competition "Your Umbrella Broke in the Rain:
One Sentence, Its Funniest Excuse".

Writes the umbrella's one-sentence excuse to /output/entry.txt
(falling back to output/entry.txt when /output is not writable).
"""

from pathlib import Path

LINE = (
    "After a hundred polite drizzles, I flipped because the gust hit "
    "sideways while you sprinted to a meeting four minutes away, and "
    "frankly my warranty never covered cardio."
)


def validate(line: str) -> None:
    """Ensure the entry is one sentence on a single line of 1-200 characters."""
    if not 1 <= len(line) <= 200:
        raise ValueError(f"entry must be 1-200 characters, got {len(line)}")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not line.endswith((".", "!", "?")):
        raise ValueError("entry must end with ., !, or ?")
    if len(line) > 1 and line[-2] in ".!?":
        raise ValueError("entry must have exactly one terminal punctuation mark")
    if any(break_mark in line for break_mark in (". ", "! ", "? ")):
        raise ValueError("entry must be a single sentence with no internal breaks")


def write_entry(line: str) -> Path:
    """Write the line to /output/entry.txt, or output/entry.txt as fallback."""
    primary = Path("/output/entry.txt")
    try:
        primary.parent.mkdir(parents=True, exist_ok=True)
        primary.write_text(line + "\n", encoding="utf-8")
        return primary
    except OSError:
        fallback = Path("output/entry.txt")
        fallback.parent.mkdir(parents=True, exist_ok=True)
        fallback.write_text(line + "\n", encoding="utf-8")
        return fallback


def main() -> None:
    validate(LINE)
    write_entry(LINE)
    print(LINE)
    print(f"{len(LINE)} characters")


if __name__ == "__main__":
    main()
