"""Write one smile-worthy sentence to /output/entry.txt."""

from pathlib import Path

SENTENCE = (
    "Somewhere out there, you're 'the nice stranger from earlier,' "
    "and the story gets a little better every time they tell it."
)


def build_entry() -> str:
    """Return the single line the gate will judge, undecorated."""
    text = SENTENCE.strip()
    if not 1 <= len(text) <= 280:
        raise ValueError(f"entry must be 1-280 characters, got {len(text)}")
    return text


def main() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(build_entry(), encoding="utf-8")


if __name__ == "__main__":
    main()
