#!/usr/bin/env python3
"""Entry checker for the Funniest One-Line Programmer Horoscope bounty.

Reads entry.txt beside this script as UTF-8, validates it against the
gate (1 to 159 characters, not blank), prints it and exits 0; failures
are reported on stderr and the script exits with status 1.
"""

from pathlib import Path
import sys

ENTRY_FILE = Path(__file__).with_name("entry.txt")
MIN_LENGTH = 1
MAX_LENGTH = 159

def load_entry(path: Path) -> str:
    """Read and return the entry text stored in *path*, decoded as UTF-8."""
    return path.read_text(encoding="utf-8")

def check_not_blank(text: str) -> str | None:
    """Return an error message when *text* is empty or only whitespace."""
    if not text.strip():
        return "entry is blank: it needs at least one visible character"
    return None

def check_length(text: str) -> str | None:
    """Return an error message when *text* falls outside the length gate."""
    length = len(text)
    if length < MIN_LENGTH:
        return f"entry is too short: {length} characters, minimum is {MIN_LENGTH}"
    if length > MAX_LENGTH:
        return f"entry is too long: {length} characters, maximum is {MAX_LENGTH}"
    return None

def validate(text: str) -> list[str]:
    """Gather every validation problem found in *text* (empty means valid)."""
    problems = []
    for check in (check_not_blank, check_length):
        problem = check(text)
        if problem is not None:
            problems.append(problem)
    return problems

def main() -> int:
    """Validate the stored entry, print it, and return the exit status."""
    try:
        text = load_entry(ENTRY_FILE)
    except OSError as exc:
        print(f"cannot read {ENTRY_FILE.name}: {exc}", file=sys.stderr)
        return 1
    problems = validate(text)
    if problems:
        for problem in problems:
            print(f"invalid entry: {problem}", file=sys.stderr)
        return 1
    print(text)
    return 0

if __name__ == "__main__":
    sys.exit(main())
