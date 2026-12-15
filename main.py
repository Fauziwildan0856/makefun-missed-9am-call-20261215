"""Entry for make.fun bounty: Missed the 9 AM Call? Best One-Line Excuse Wins.

Premise (artifact-first): the excuse is built from the physical artifacts of
a lockout -- the key, the authority over it, and the admin who now holds it.
Instead of the familiar alarm/traffic/oversleeping explanations, the lock
itself becomes the actor: it took the key, rejected the speaker's authority,
and promoted the landlord to admin. The escalation reads like a permissions
log, and the laugh lands in the final clause, where the consequence (someone
else is now admin of your own front door) is fully concrete.

Gate: entry.txt, UTF-8, one line, 1-120 characters.
"""

import os
import sys
from pathlib import Path

ENTRY = (
    "Sorry I missed the 9 AM call: my lock took the key, "
    "rejected my authority, and promoted the landlord to admin."
)

# Key artifacts that must appear, in this order, for the premise to hold.
ARTIFACTS = ("9 AM call", "lock", "key", "authority", "landlord", "admin")


def verify(text: str) -> None:
    """Raise ValueError if the entry breaks the gate or the premise."""
    if not 1 <= len(text) <= 120:
        raise ValueError(f"entry length {len(text)} outside 1-120 characters")
    if any(ord(char) < 32 or ord(char) == 127 for char in text):
        raise ValueError("entry must be a single line without control characters")
    if text != text.strip():
        raise ValueError("entry has leading or trailing whitespace")
    position = 0
    for artifact in ARTIFACTS:
        found = text.find(artifact, position)
        if found < 0:
            raise ValueError(f"missing artifact in order: {artifact!r}")
        position = found + len(artifact)


def main() -> int:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"

    verify(ENTRY)
    entry_path.write_text(ENTRY, encoding="utf-8")

    # Read back what was actually written and verify it again.
    written = entry_path.read_text(encoding="utf-8")
    verify(written)
    if written != ENTRY:
        raise ValueError("read-back does not match the entry")

    print(f"wrote {entry_path} ({len(written)} characters)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
