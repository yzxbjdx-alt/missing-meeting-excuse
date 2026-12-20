"""Missing meeting excuse entry for make.fun.

Not absent, worse: present in the wrong call, presenting Q3
numbers to a stranger's baby shower with full confidence.
"""

from pathlib import Path

ENTRY = (
    "Sorry, I joined the wrong call and presented Q3 numbers "
    "to a stranger's baby shower."
)

OUTPUT_PATH = Path("/output/entry.txt")
MAX_CHARS = 200
ANCHORS = ("wrong call", "Q3 numbers", "baby shower")


def validate(line: str) -> None:
    """Fail loudly if the excuse loses the wrong room or the deck."""
    if "\n" in line.strip():
        raise ValueError("entry must be a single line")
    if len(line) > MAX_CHARS:
        raise ValueError(f"entry is {len(line)} chars, limit is {MAX_CHARS}")
    missing = [a for a in ANCHORS if a not in line]
    if missing:
        raise ValueError(f"entry lost excuse anchors: {missing}")
    if not line.startswith("Sorry,"):
        raise ValueError("excuse must open with the apology")


def main() -> None:
    validate(ENTRY)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
