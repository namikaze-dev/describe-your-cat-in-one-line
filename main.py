"""Describe your cat in one line — the Milo entry.

Milo is a ginger cat who behaves like a burglar with a lease on the
house: the chair belongs to whoever sits in it last, and the moment his
owner gets up, Milo moves in and claims it. If the owner objects, Milo
just stares back as if the human were trespassing in his living room.
The line's second crime is the 4 a.m. ritual — Milo pushes the owner's
glasses off the nightstand purely to hear them hit the floor. Those two
concrete habits, the stolen chair and the dawn glasses, are what make
this line fit Milo and nobody else's cat.

The winning line lives in ENTRY below. write_entry() checks its length
against the competition gate (1-200 characters) and refuses to emit an
over-long or empty text, then writes it to /output/entry.txt.

Note the em dash and the 4 a.m. timestamp in the line: both are load-bearing
details, not decoration — the dash separates the chair theft from the night
crime, and the hour is the detail that makes the line unmistakably Milo's.
"""

from pathlib import Path

ENTRY = "Milo is a ginger burglar who steals my chair the second I stand up, then stares at me like I'm the intruder — at 4 a.m. he knocks my glasses off the nightstand just to hear them land."

MIN_CHARS = 1
MAX_CHARS = 200
OUTPUT_PATH = Path("/output/entry.txt")


def check_length(text: str) -> int:
    """Return the character count, raising if the text breaks the gate."""
    count = len(text)
    if not MIN_CHARS <= count <= MAX_CHARS:
        raise ValueError(
            f"Entry is {count} characters, outside the gate of "
            f"{MIN_CHARS}-{MAX_CHARS} characters."
        )
    if not text.strip():
        raise ValueError("Entry must not be only whitespace.")
    return count


def write_entry() -> int:
    """Validate the winning line and write it to the output file."""
    count = check_length(ENTRY)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(ENTRY, encoding="utf-8")
    print(f"Wrote {count} characters to {OUTPUT_PATH}")
    return count


if __name__ == "__main__":
    write_entry()
