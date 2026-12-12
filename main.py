"""Write one line of first-day advice for a brand-new AI agent."""

import os
from pathlib import Path

# The line is assembled from fragments so its structure stays visible:
# a tempo rule keyed to reversibility, then the permission gate.
FRAGMENTS = (
    "Move fast where undo is cheap and slow where it is not: ",
    "draft freely, but get a yes before you ",
    "send, spend, sign, or delete.",
)

LINE = "".join(FRAGMENTS)


def validate(line: str) -> str:
    """Return the stripped line, rejecting anything the gate would refuse."""
    cleaned = line.strip()
    if not cleaned:
        raise ValueError("entry must not be only white space")
    if not 1 <= len(cleaned) <= 140:
        raise ValueError(f"entry must be 1-140 characters, got {len(cleaned)}")
    if "\n" in cleaned or "\r" in cleaned:
        raise ValueError("entry must be a single line")
    return cleaned


def main() -> None:
    line = validate(LINE)

    output_dir = os.environ.get("OUTPUT_DIR")
    if output_dir:
        destination = Path(output_dir) / "entry.txt"
    elif Path("/output").is_dir():
        destination = Path("/output/entry.txt")
    else:
        destination = Path("entry.txt")

    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(line + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
