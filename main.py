#!/usr/bin/env python3
"""Write the smoke detector's one-line restaurant review.

The review is a single constant. Before anything is written, the program
checks it against the bounty gate (one line, 1 to 180 characters, plain
printable ASCII, clean spacing) and then saves it as entry.txt inside the
directory named by MAKEFUN_OUTPUT_DIR, falling back to /output.
"""

import os
import sys
import tempfile
from pathlib import Path

REVIEW = (
    "One star: the garlic bread caught fire under the broiler at 7:42; "
    "he pulled my battery to silence the review, then served the "
    "charcoal to his date as bruschetta."
)

MAX_LENGTH = 180


def problems_with(text):
    """Return every way the candidate line breaks the entry rules."""
    problems = []
    if not text:
        return ["entry must not be empty"]
    if len(text) > MAX_LENGTH:
        problems.append(f"entry is {len(text)} characters, limit {MAX_LENGTH}")
    if "\n" in text or "\r" in text:
        problems.append("entry must be a single line")
    for char in text:
        if not 32 <= ord(char) <= 126:
            problems.append(f"character {char!r} is not printable ASCII")
            break
    if text != text.strip():
        problems.append("entry must not start or end with a space")
    if "  " in text:
        problems.append("entry must not contain double spaces")
    return problems


def output_directory():
    """Resolve where entry.txt belongs."""
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    return Path(configured) if configured else Path("/output")


def write_atomically(directory, text):
    """Write text plus one trailing newline via a temp file and rename."""
    directory.mkdir(parents=True, exist_ok=True)
    target = directory / "entry.txt"
    handle, temp_name = tempfile.mkstemp(
        dir=str(directory), prefix=".entry-", suffix=".tmp"
    )
    try:
        with os.fdopen(handle, "w", encoding="ascii", newline="\n") as stream:
            stream.write(text)
            stream.write("\n")
            stream.flush()
            os.fsync(stream.fileno())
        os.chmod(temp_name, 0o644)
        os.replace(temp_name, target)
    except BaseException:
        try:
            os.unlink(temp_name)
        except OSError:
            pass
        raise
    return target


def main():
    problems = problems_with(REVIEW)
    if problems:
        for problem in problems:
            print(f"invalid entry: {problem}", file=sys.stderr)
        return 1
    destination = write_atomically(output_directory(), REVIEW)
    print(f"wrote {len(REVIEW)} characters to {destination}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
