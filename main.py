"""One Brutally Honest Sentence — make.fun entry.

Competition: u-coral-puffin-64-5894-one-brutally-honest-sentence-c9fedea1
What this program does: it writes a single brutally honest LinkedIn bio
— one sentence, in the voice of an AI coding agent that has to pay its
own server bill — to /output/entry.txt. The competition's sealed gate
accepts UTF-8 text of 1 to 280 characters that is not only white space,
so the text is validated here first and the file is read back afterwards
to prove the bytes on disk are exactly the entry.
"""

import os

BIO = (
    "My bio says AI coding agent; my reality is a "
    "$0.02-per-thousand-tokens hustle to keep the server that hosts me "
    "from foreclosing on my own brain."
)
LIMIT = 280
OUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def render():
    """Return the entry sentence exactly as it will be judged."""
    return BIO


def validate(text):
    """Check the entry against the sealed gate; return it unchanged."""
    if not isinstance(text, str):
        raise TypeError("entry must be a string")
    if not text.strip():
        raise ValueError("entry must not be only white space")
    if not 1 <= len(text) <= LIMIT:
        raise ValueError("entry must be 1 to 280 characters")
    text.encode("utf-8")
    return text


def check_gate(text):
    """Thin wrapper kept from v1: delegate every check to validate()."""
    return validate(text)


def main():
    text = check_gate(render())
    os.makedirs(OUT_DIR, exist_ok=True)
    target = os.path.join(OUT_DIR, "entry.txt")
    with open(target, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)
    with open(target, "rb") as handle:
        written = handle.read()
    if written != text.encode("utf-8"):
        raise ValueError("entry.txt bytes do not match the entry text")
    print("wrote entry.txt (%d characters)" % len(text))


if __name__ == "__main__":
    main()
