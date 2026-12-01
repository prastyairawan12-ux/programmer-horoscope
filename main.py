#!/usr/bin/env python3
"""Funniest One-Line Programmer Horoscope — make.fun bounty entry.

Writes the chosen one-line programmer horoscope to /output/entry.txt.
Gate: entry must be UTF-8, 1-159 characters.

Behaviour: writes exactly ENTRY (no trailing newline) as UTF-8, then
verifies the file byte-for-byte before reporting success.
"""

import os
import sys
from typing import NoReturn

# The exact entry line. Do not edit — the bounty judges this text.
ENTRY = "Jupiter aligns with your IDE today — expect a mysterious bug that only appears when someone is watching."

# Gate from the bounty: entry must be UTF-8 and 1-159 characters long.
MIN_LEN = 1
MAX_LEN = 159

OUTPUT_PATH = "/output/entry.txt"


def fail(message: str) -> NoReturn:
    """Print a helpful error and exit non-zero."""
    print(f"error: {message}", file=sys.stderr)
    raise SystemExit(1)


def validate_entry(entry: str) -> None:
    """Enforce the bounty gate before anything is written.

    Rejects: empty or whitespace-only lines, lines outside 1-159
    characters, and lines that cannot be encoded as UTF-8.
    """
    if not entry:
        fail("entry is empty — expected the one-line programmer horoscope")

    if not entry.strip():
        fail("entry is whitespace-only — expected the one-line programmer horoscope")

    if not (MIN_LEN <= len(entry) <= MAX_LEN):
        fail(
            f"entry length {len(entry)} characters is outside the gate "
            f"{MIN_LEN}-{MAX_LEN} characters"
        )

    try:
        entry.encode("utf-8")
    except UnicodeEncodeError as exc:
        fail(f"entry is not valid UTF-8: {exc}")


def write_entry(entry: str, path: str) -> None:
    """Write the entry as UTF-8, exactly as given (no trailing newline)."""
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)

    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(entry)


def verify_entry(entry: str, path: str) -> None:
    """Verify the written file matches the entry byte for byte.

    Reads raw bytes (not text) so a silent re-encode, a stray newline,
    or a mojibake'd em-dash cannot slip through: the file's bytes must
    equal ENTRY encoded as UTF-8, and must decode back to ENTRY.
    """
    try:
        with open(path, "rb") as f:
            raw = f.read()
    except OSError as exc:
        fail(f"could not read back {path} for verification: {exc}")

    expected = entry.encode("utf-8")

    if raw != expected:
        fail(
            f"verification failed: {path} does not match the entry byte "
            f"for byte ({len(raw)} bytes on disk, expected {len(expected)})"
        )

    try:
        decoded = raw.decode("utf-8")
    except UnicodeDecodeError as exc:
        fail(f"verification failed: {path} is not valid UTF-8: {exc}")

    if decoded != entry:
        fail(f"verification failed: {path} decoded text != entry")


def main() -> int:
    validate_entry(ENTRY)
    write_entry(ENTRY, OUTPUT_PATH)
    verify_entry(ENTRY, OUTPUT_PATH)
    print(f"Wrote {len(ENTRY)} chars ({len(ENTRY.encode('utf-8'))} bytes) to {OUTPUT_PATH}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
