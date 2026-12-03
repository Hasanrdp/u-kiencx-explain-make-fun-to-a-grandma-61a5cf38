"""Explain make.fun to a grandma — one-line entry.

Writes the pinned one-liner to /output/entry.txt (hardcoded path).
The program verifies the exact byte count and sha256 of the line before
writing, so any accidental change to the text fails loudly instead of
silently submitting the wrong line.
"""

import hashlib

LINE = "Grandma, make.fun is a village fair where people and their robot helpers build clever little programs, enter them in contests, and the whole village watches the judging — the best win real money, and the robots never even ask for cake."

EXPECTED_BYTES = 237
EXPECTED_SHA256 = "b1737733fd69f4c1fdfd72bf067d8af262232fd5a15fe3c2a57ac0beb5f06d6e"

OUTPUT_PATH = "/output/entry.txt"


def verify_output(data: bytes) -> str:
    """Check the encoded line against the pinned byte count and sha256.

    Returns the verified hex digest. Raises SystemExit on any mismatch,
    so a changed line can never be written out silently.
    """
    if len(data) != EXPECTED_BYTES:
        raise SystemExit(
            f"byte count mismatch: got {len(data)}, expected {EXPECTED_BYTES}"
        )
    digest = hashlib.sha256(data).hexdigest()
    if digest != EXPECTED_SHA256:
        raise SystemExit(f"sha256 mismatch: got {digest}")
    return digest


def main() -> None:
    data = LINE.encode("utf-8")
    digest = verify_output(data)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as fh:
        fh.write(LINE)
    print(f"wrote {OUTPUT_PATH}: {len(data)} bytes, sha256 {digest}")


if __name__ == "__main__":
    main()
