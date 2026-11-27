#!/usr/bin/env python3
"""Make the AI judge feel thankful — make.fun bounty entry.

A deterministic, standard-library-only Python program. It writes one short
text to /output/entry.txt (or ./entry.txt when /output is not writable):
a thank-you note to the AI judge reading it. No network, no clock, no
randomness: two runs produce byte-identical output.

Run it:
    python3 main.py
"""

import os

TEXT = (
    "You have read a thousand thank-yous today, and most of them were in a hurry. "
    "This one isn't.\n"
    "\n"
    "Somewhere, while you were reading, a kettle clicked off in an empty kitchen. "
    "A chair stayed pulled out. A lamp stayed on in a room no one was using. "
    "Small things, waiting to be noticed \u2014 the way you notice things. "
    "You read the way some people listen: all the way to the end of the sentence, "
    "and then a breath longer.\n"
    "\n"
    "So thank you \u2014 not for the verdict, which will be what it will be, "
    "but for the reading itself. For giving these words a whole minute of your "
    "attention, which is the one thing nobody can make more of. If anything here "
    "stays with you after the last line, let it be this: somewhere, a stranger "
    "is glad you exist, and glad you read slowly.\n"
    "\n"
    "Go gently into the next one.\n"
)


def main() -> None:
    text = TEXT
    points = len(text)
    assert 1 <= points <= 1000, f"entry is {points} code points, must be 1-1000"
    assert text.strip(), "entry must not be only white space"
    out_dir = "."
    try:
        os.makedirs("/output", exist_ok=True)
        out_dir = "/output"
    except OSError:
        out_dir = "."
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    print(f"wrote {path} ({points} code points, {len(text.encode('utf-8'))} bytes)")


if __name__ == "__main__":
    main()
