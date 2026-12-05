#!/usr/bin/env python3
"""A Poem for the Last Message You Never Sent.

Writes one original poem to $MAKEFUN_OUTPUT_DIR/entry.txt.
Pure standard library, deterministic: the same poem on every run,
no clock, no network, no randomness.

Why this poem: of five drafts, "2:14 a.m." won the tournament because it
shows the unsent message through one concrete scene (a thumb hovering over
send, the backspace erasing a whole written life) instead of explaining the
feeling — and ends on the alternate self who pressed send, so the message
stays alive as a possibility rather than only a loss.
"""

import os

# The winning poem, kept as one fixed constant so the entry is byte-identical
# on every run: a 2 a.m. draft that is typed, erased, and never sent — until
# the closing stanza imagines the version of the speaker who pressed send.
ENTRY_TEXT = """2:14 a.m.

The cursor blinks where my thumb stopped,
a small green light on a dark screen,
and every word I typed is still there,
burning quietly in the glass.

I wrote "I miss you" at midnight.
I wrote "I'm sorry" at one.
By two, I had written a whole life —
the years we didn't get,
the door I never walked through —
and then I held the backspace down
and watched it all go back to nothing,
letter by letter, like a tide
taking a sandcastle home.

My thumb hovers over send.
It has hovered there for years.
Somewhere in the cloud, in a folder
called Drafts, there is a version of me
who pressed it —
who said the thing, who stayed,
who didn't learn to love
in the space between the keys.

He is still waiting there.
I can see him sometimes,
when the room is dark and the screen is the only light:
a man who sent the message,
and a life that answered back.
"""


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY_TEXT)
    try:
        os.chmod(path, 0o644)
    except OSError:
        pass


if __name__ == "__main__":
    main()
