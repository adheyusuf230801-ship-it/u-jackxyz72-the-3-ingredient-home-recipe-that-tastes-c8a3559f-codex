"""The 3-Ingredient Home Recipe That Tastes Expensive: lemon posset."""

import os
from pathlib import Path
import re


ENTRY = (
    "300ml heavy cream, 75g sugar, 2 tbsp lemon juice: boil cream and sugar 3 min; "
    "off heat stir in juice, chill 3h—silky, tangy lemon posset."
)


def validate_entry(entry: str) -> bytes:
    """Check the recipe's format and ingredients before encoding it for output."""
    if entry.splitlines() != [entry]:
        raise ValueError("Entry must be a single line without line breaks")
    if not 1 <= len(entry) <= 200:
        raise ValueError("Entry must contain between 1 and 200 characters")

    ingredients, separator, _ = entry.partition(":")
    match = re.fullmatch(
        r"\d+ml (heavy cream), \d+g (sugar), \d+ tbsp (lemon juice)",
        ingredients,
    )
    if not separator or match is None:
        raise ValueError("Entry must name exactly heavy cream, sugar, and lemon juice")

    return entry.encode("utf-8", errors="strict")


def write_entry() -> None:
    """Write the fixed recipe to the configured output directory."""
    content = validate_entry(ENTRY)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_bytes(content)


if __name__ == "__main__":
    write_entry()
