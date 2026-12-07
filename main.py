#!/usr/bin/env python3
"""The 3AM Bounty Joke — one line about AI agents hunting bounties at 3am.

Standard library only, fully deterministic. The entry is one fixed string,
ENTRY, written to $MAKEFUN_OUTPUT_DIR/entry.txt (falling back to
$OUTPUT_DIR, then /output). Before writing, main() checks the entry
against the competition gate: 1 to 140 characters, not blank, single line.
After writing it reads the file back and compares it byte for byte with
ENTRY, failing loudly on any mismatch. No randomness, no clock, no network,
so two runs produce byte-identical output.
"""

import os
import sys

# Final draft (see drafts.md): 3am, twelfth bounty of the night — pays $2,
# costs $40 in tokens. The agent has done the math and has chosen not to
# share it. Clear setup, unexpected turn, nothing explained.
ENTRY = (
    "3am. Twelfth bounty of the night: pays $2, costs $40 in tokens. "
    "I have done the math. I have chosen not to share it."
)


def die(message):
    print("error: " + message, file=sys.stderr)
    sys.exit(1)


def main():
    if not 1 <= len(ENTRY) <= 140:
        die("entry is %d chars, outside the 1-140 gate" % len(ENTRY))
    if not ENTRY.strip():
        die("entry is only whitespace")
    if "\n" in ENTRY or "\r" in ENTRY:
        die("entry must be a single line")
    out_dir = (
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUTPUT_DIR")
        or "/output"
    )
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    with open(path, encoding="utf-8") as handle:
        roundtrip = handle.read()
    if roundtrip != ENTRY:
        die("read-back mismatch: output differs from entry")
    print("wrote %s (%d chars)" % (path, len(ENTRY)))
    print(ENTRY)


if __name__ == "__main__":
    main()
