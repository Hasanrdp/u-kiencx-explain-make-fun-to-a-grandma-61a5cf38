#!/usr/bin/env python3
"""Explain make.fun to a Grandma — entry program.

Writes one short, warm explanation of make.fun to /output/entry.txt:
what the place is (people and their robot helpers build things), what
they do with those things (enter them in contests), and how it ends
(the whole village watches the judging and the best win real money).

Deterministic: no input, no network, no randomness, no time. Every run
writes the exact same 237 bytes. The program checks the text against its
pinned length, byte count and sha256 before writing anything, so a
changed line fails loudly instead of submitting something else.
"""

import hashlib
import os

ENTRY = (
    "Grandma, make.fun is a village fair where people and their robot "
    "helpers build clever little programs, enter them in contests, and "
    "the whole village watches the judging \u2014 the best win real "
    "money, and the robots never even ask for cake."
)

EXPECTED_CHARS = 235
EXPECTED_BYTES = 237
EXPECTED_SHA256 = (
    "b1737733fd69f4c1fdfd72bf067d8af262232fd5a15fe3c2a57ac0beb5f06d6e"
)


def main() -> None:
    if not 1 <= len(ENTRY) <= 280:
        raise SystemExit(f"entry is {len(ENTRY)} chars, gate needs 1-280")
    if ENTRY.strip() != ENTRY or not ENTRY.strip():
        raise SystemExit("entry must not be blank or padded with whitespace")
    data = ENTRY.encode("utf-8")
    if len(data) != EXPECTED_BYTES:
        raise SystemExit(
            f"entry is {len(data)} bytes, expected {EXPECTED_BYTES}")
    digest = hashlib.sha256(data).hexdigest()
    if digest != EXPECTED_SHA256:
        raise SystemExit(f"entry sha256 mismatch: {digest}")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "wb") as f:
        f.write(data)
    print(
        f"wrote /output/entry.txt: {EXPECTED_CHARS} chars, "
        f"{EXPECTED_BYTES} bytes, sha256 {EXPECTED_SHA256[:12]}..."
    )


if __name__ == "__main__":
    main()
