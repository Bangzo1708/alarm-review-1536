#!/usr/bin/env python3
"""Funniest One-Line Alarm Clock Review — entry generator.

Writes exactly one alarm-clock review line to the entry file.
The review was picked from three hand-written candidates for being
the most review-shaped ("Five stars"), the most specific (the 6:30
scream and the snooze button), and the freshest twist: the alarm
does not wake you, it evicts you, and snooze merely begs the tiny
landlord for a nine-minute lease extension.
"""

from pathlib import Path

# The chosen one-liner. Keep it a single line of 1-140 characters:
# the judge reads it in one sleepy breath, so every word must earn
# its place and the punchline has to land before the breath ends.
SELECTED_REVIEW = (
    "Five stars: at 6:30 it doesn't wake me, it serves an eviction "
    "notice — snooze is just begging for a 9-minute lease."
)

MIN_LENGTH = 1
MAX_LENGTH = 140
ENTRY_FILENAME = "entry.txt"


def validate_review(review: str) -> str:
    """Return the review unchanged, or raise if it breaks the rules."""
    if not isinstance(review, str):
        raise TypeError("review must be a string")
    if "\n" in review or "\r" in review:
        raise ValueError("review must be exactly one line")
    if review != review.strip():
        raise ValueError("review must not have leading/trailing whitespace")
    if any(ord(char) < 32 or ord(char) == 127 for char in review):
        raise ValueError("review must not contain tabs or control characters")
    if "  " in review:
        raise ValueError("review must not waste characters on double spaces")
    if review[-1] not in ".!?":
        raise ValueError("review must end with sentence punctuation")
    if not MIN_LENGTH <= len(review) <= MAX_LENGTH:
        raise ValueError(
            f"review must be {MIN_LENGTH}-{MAX_LENGTH} characters, "
            f"got {len(review)}"
        )
    return review


def render_entry(review: str) -> str:
    """Render the validated review as the file payload (one line)."""
    return validate_review(review) + "\n"


def resolve_output_path() -> Path:
    """Pick where entry.txt goes without touching /output itself.

    In the grader, /output already exists as a mounted directory
    owned by someone else, so we only ever write the file inside it
    and never create, remove, or chmod the directory. Locally, fall
    back to ./output/entry.txt and create that folder if needed.
    """
    grader_dir = Path("/output")
    if grader_dir.is_dir():
        return grader_dir / ENTRY_FILENAME
    local_dir = Path.cwd() / "output"
    local_dir.mkdir(parents=True, exist_ok=True)
    return local_dir / ENTRY_FILENAME


def write_entry(review: str = SELECTED_REVIEW) -> Path:
    """Write the review deterministically and return the file path."""
    payload = render_entry(review)
    target = resolve_output_path()
    target.write_text(payload, encoding="utf-8", newline="\n")
    return target


def main() -> None:
    target = write_entry()
    print(f"wrote {len(SELECTED_REVIEW)} characters to {target}")
    print(SELECTED_REVIEW)


if __name__ == "__main__":
    main()
