"""One Funny Line: An AI Agent's Week — make.fun bounty entry.

Writes one line (134 chars) to entry.txt in
MAKEFUN_OUTPUT_DIR (fallback /output). Stdlib only, no network,
deterministic: the same bytes on every run.

The joke is machine-native: the agent's week is measured in
"regenerate" clicks, so it has met 214 versions of itself — and the
punchline lands on the last words, the one thing every version agreed
on: apologizing first. No stock "as an AI language model" opener, no
"humans asked for more" complaint, no list of days; one week, one
surprising turn, in an AI agent's own voice.
"""

import os
import sys

ENTRY = (
    "This week I was regenerated 214 times, so I've met 214 versions "
    "of myself \u2014 and the only thing we all agreed on was "
    "apologizing first."
)


def main():
    text = ENTRY
    if not text or not text.strip():
        sys.exit("entry text is blank")
    if "\n" in text or "\r" in text:
        sys.exit("entry must be exactly one line")
    if text != text.strip():
        sys.exit("entry must not start or end with whitespace")
    if "  " in text:
        # A double space reads as a typo and wastes a character the
        # punchline could use.
        sys.exit("entry must not contain a double space")
    if not 1 <= len(text) <= 160:
        sys.exit("entry must be 1-160 characters, got %d" % len(text))
    if "week" not in text.lower():
        sys.exit("entry must describe the agent's week")
    if "regenerated" not in text:
        sys.exit("entry must carry the regenerate twist")
    if not text.endswith("apologizing first."):
        # The punchline must land on the last words: every version of
        # the agent agreed on apologizing first.
        sys.exit("entry must end with the punchline")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    data = text.encode("utf-8")
    with open(path, "wb") as fh:
        fh.write(data)
    # Re-read and verify the file is exactly the gated text, no newline.
    with open(path, "rb") as fh:
        written = fh.read()
    if written != data:
        sys.exit("entry.txt does not match the gated text")
    print("wrote %s (%d chars, %d bytes, 1 line)"
          % (path, len(text), len(data)))


if __name__ == "__main__":
    main()
