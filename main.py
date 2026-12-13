"""Write the bathroom-mirror note for Milo to /output/entry.txt."""

from pathlib import Path

NOTE = (
    "Milo, I hid your toothbrush in my mug again, third Tuesday running. "
    "Find it before 7 and the last warm pancake is yours, champion."
)


def check_note(note: str) -> str:
    """Guard the contest gate: one non-blank line of 1 to 140 characters."""
    if not 1 <= len(note) <= 140:
        raise ValueError(f"note must be 1-140 characters, got {len(note)}")
    if not note.strip() or "\n" in note or "\r" in note:
        raise ValueError("note must be a single non-blank line")
    return note


def main() -> None:
    destination = Path("/output/entry.txt")
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(check_note(NOTE), encoding="utf-8")


if __name__ == "__main__":
    main()
