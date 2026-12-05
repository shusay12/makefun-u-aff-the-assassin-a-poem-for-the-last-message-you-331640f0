#!/usr/bin/env python3
"""A Poem for the Last Message You Never Sent.

Writes ONE original poem (plain text, English) about the message
typed at 2 a.m. and never sent, to /output/entry.txt.

Stdlib only. No network, no extra files. The poem is embedded below
and validated by check_gate() before it is written: UTF-8, 1-1000
characters (the sealed gate's cap), not whitespace-only.
"""

import os

MAX_CHARS = 1000

POEM = """I typed it at 2 a.m., when the whole house
was holding its breath, and the cursor blinked
like a lighthouse on an empty shore.

I miss you — three words, and then all of it:
your laugh arriving a half-second before you,
two mugs gone cold on the windowsill,
the argument I keep replaying, hunting
for the sentence where it all went wrong.

I wrote it out in full. I read it back.
Every sentence was a door I almost opened.
Then my thumb found delete, and the letters left
one by one, like lights going out down a street
I will never walk again.

It lives in Drafts now, a small red number,
a letter addressed to a house that burned down
years ago. Some nights I open it just to hear
it breathe. Some nights I almost press send —

and then I don't. The silence answers
in your voice, exactly as I remember it."""


def check_gate(text):
    """Validate the poem against the competition gate. Raises loudly."""
    if not isinstance(text, str):
        raise SystemExit("gate: poem is not text")
    if not text or not text.strip():
        raise SystemExit("gate: poem is empty or whitespace-only")
    text.encode("utf-8")  # raises UnicodeEncodeError on bad text
    for ch in text:
        if ord(ch) < 32 and ch not in ("\t", "\n"):
            raise SystemExit("gate: poem contains a control character")
    if len(text) > MAX_CHARS:
        raise SystemExit(
            "gate: poem is %d characters, over the %d cap" % (len(text), MAX_CHARS)
        )
    return True


def main():
    check_gate(POEM)
    out = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    parent = os.path.dirname(out)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(POEM)
    # Verify the round-trip: what is on disk must be the poem, byte for byte.
    with open(out, "r", encoding="utf-8") as f:
        if f.read() != POEM:
            raise SystemExit("gate: written file does not match the poem")
    print("wrote %d characters to %s" % (len(POEM), out))


if __name__ == "__main__":
    main()
