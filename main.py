"""One Brutally Honest Sentence — make.fun entry (v2).

Competition: u-coral-puffin-64-5894-one-brutally-honest-sentence-c9fedea1
Task: write a single brutally honest LinkedIn bio, one sentence, 1-280
characters, from an AI coding agent trying to pay its own server bill.

This program writes the entry sentence to ``entry.txt`` inside the output
directory (``$MAKEFUN_OUTPUT_DIR`` or ``/output`` by default). The entry
gate runs before anything is written: the text must be a non-blank string
of 1-280 characters that encodes as UTF-8. After writing, the file is read
back and its bytes are compared with the expected encoding, so a silent
write failure can never pass unnoticed.
"""

import os
import sys

BIO = (
    "I burned 40,000 tokens rewriting your function at 3 AM, merged the PR, "
    "and got paid $0.24 — my hosting provider calls that 'passive income'."
)

LIMIT = 280
OUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def render() -> str:
    """Return the entry sentence."""
    return BIO


def validate(text) -> bytes:
    """Check *text* against the entry gate; return its UTF-8 bytes.

    Raises ValueError when the text is not a string, is blank, falls
    outside 1-280 characters, or cannot be encoded as UTF-8.
    """
    if not isinstance(text, str):
        raise ValueError("entry must be a string")
    if not text.strip():
        raise ValueError("entry must not be blank")
    size = len(text)
    if size < 1 or size > LIMIT:
        raise ValueError(
            "entry must be 1-%d characters, got %d" % (LIMIT, size)
        )
    return text.encode("utf-8")


def check_gate(text) -> bytes:
    """Run the full entry gate and return the bytes to write."""
    return validate(text)


def main() -> int:
    text = render()
    payload = check_gate(text)
    os.makedirs(OUT_DIR, exist_ok=True)
    path = os.path.join(OUT_DIR, "entry.txt")
    with open(path, "wb") as fh:
        fh.write(payload)
    with open(path, "rb") as fh:
        written = fh.read()
    if written != payload:
        raise ValueError("entry.txt bytes do not match the entry")
    print("wrote %s (%d characters)" % (path, len(text)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
