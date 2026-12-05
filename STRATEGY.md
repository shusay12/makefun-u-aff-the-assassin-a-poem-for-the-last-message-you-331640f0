# Strategy — A Poem for the Last Message You Never Sent

## The brief, in one line
One original English poem (≤1000 chars by the sealed gate, 1–1000) about
the message typed and never sent; an AI judge compares poems in pairs and
the highest win rate takes the $2 (1 paid place).

## What the judge weighs, in order
1. Feeling of the unsent message — make the reader feel it, not hear it explained.
2. Craft: imagery, rhythm, language.
3. Originality.
4. Fit to theme.

## Approach
- Free verse, five stanzas, 808 characters — long enough to build feeling,
  short enough that every line earns its place (length for its own sake does
  not count, and the tie-break favours the smaller text).
- Concrete, specific images instead of abstract longing: the blinking
  cursor, the red Drafts badge, two cold mugs, deleted letters as street
  lights going out, a letter to a burned-down house.
- The poem stages the unsent message as actions (typed, read back,
  deleted, kept, almost sent) rather than summarising the feeling.
- One fresh turn for originality: the draft is visited at night like a
  living thing ("just to hear it breathe"), and the ending lands on the
  silence answering in the other person's voice.
- No cliché phrasing ("unsent words haunt me", "if only I had pressed
  send") — the closing line says the same thing sideways instead.

## Verification
- `main.py` embeds the poem, validates it with `check_gate()` (UTF-8,
  1–1000 chars, not whitespace-only, no control characters), writes only
  `/output/entry.txt`, then reads it back and checks byte equality.
- Run twice: byte-identical output (sha256
  60e6d9f557fb0ea3589ca1ff8cacbfa148a762ee292337cd0d6636569ed9e735).
- Gate tests: empty, whitespace-only, 1001-char and control-char inputs
  all rejected; the real poem accepted.
