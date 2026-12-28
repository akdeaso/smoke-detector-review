"""make.fun bounty entry: "Smoke Detector Restaurant Review".

Bounty slug: u-bryanphan-smoke-detector-restaurant-review-39152b5f
Entry title: One Star: Charcoal Bruschetta at 7:42

A kitchen smoke detector files a one-line review of a burnt dinner. This
program validates that review and writes it to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt). It uses only the
standard library, needs no network and is fully deterministic.
"""

import os
import sys

MAX_CHARS = 180
DEFAULT_OUTPUT_DIR = "/output"
ENTRY_FILENAME = "entry.txt"

REVIEW = (
    "One star: the garlic bread caught fire under the broiler at 7:42; "
    "he pulled my battery to silence the review, then served the charcoal "
    "to his date as bruschetta."
)


class EntryError(Exception):
    """Raised when the entry text breaks a competition rule."""


def validate(text):
    """Check the competition rules: non-empty, single line, <= 180 chars."""
    if not text or not text.strip():
        raise EntryError("entry text is empty or only white space")
    if "\n" in text or "\r" in text:
        raise EntryError("entry text must be a single line")
    if len(text) > MAX_CHARS:
        raise EntryError(
            f"entry text is {len(text)} characters, limit is {MAX_CHARS}"
        )
    return text


def output_path():
    """Resolve the entry file path from MAKEFUN_OUTPUT_DIR."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or DEFAULT_OUTPUT_DIR
    return os.path.join(out_dir, ENTRY_FILENAME)


def write_entry(text, path):
    """Atomically write the entry as UTF-8 and verify the bytes on disk.

    The text goes to a staging file in the same directory, is fsynced, and
    is moved into place with os.replace, so a crash can never leave a
    truncated entry.txt. The result is read back and compared byte for byte.
    """
    payload = text.encode("utf-8")
    out_dir = os.path.dirname(path) or "."
    os.makedirs(out_dir, exist_ok=True)
    staging = path + ".staging"
    try:
        with open(staging, "wb") as handle:
            handle.write(payload)
            handle.flush()
            os.fsync(handle.fileno())
        os.replace(staging, path)
    finally:
        if os.path.exists(staging):
            os.remove(staging)
    with open(path, "rb") as handle:
        written = handle.read()
    if written != payload:
        raise EntryError(
            f"verification failed: wrote {len(written)} bytes, "
            f"expected {len(payload)}"
        )
    return path


def main():
    try:
        text = validate(REVIEW)
        path = write_entry(text, output_path())
    except (EntryError, OSError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1
    print(f"wrote {len(text)} characters to {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
