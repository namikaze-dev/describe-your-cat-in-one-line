"""Describe your cat in one line.

Milo is a ginger burglar, not a pet: the moment his owner stands up, the
chair is his, and anyone who disputes it gets a stare that says the human
is the intruder. His signature crime happens at 4 a.m., when he knocks
glasses off the nightstand just to hear them land. One exact detail like
that — the chair, the hour, the sound — is what makes the line belong to
this cat and no other. The line below carries the whole cat, written out
to the entry file when this script runs.
"""

import os

# The cat itself: chair thief, 4 a.m. glasses-knocker, unimpressed landlord.
TEXT = "Milo is a ginger burglar who steals my chair the second I stand up, then stares at me like I'm the intruder — at 4 a.m. he knocks my glasses off the nightstand just to hear them land."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)
    print(f"Wrote {len(TEXT)} characters to /output/entry.txt")


if __name__ == "__main__":
    main()
