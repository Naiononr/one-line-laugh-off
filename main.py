#!/usr/bin/env python3
"""The One-Line Laugh-Off -- one funny line writer.

Entry for the make.fun competition
``u-kangdanker-the-one-line-laugh-off-2ad8b2c9``
("The One-Line Laugh-Off").

The task: write a single funny line of text on any topic -- short
enough to read in a breath and whole enough to land on its own -- to
``/output/entry.txt``. The gate requires UTF-8 text of 1 to 200
characters, not only white space.

The line
---------
    My smoke alarm only beeps at 3 a.m. -- it's not warning me
    about a fire, it's just lonely.

Why this line: it is clearly about something (the universal 3 a.m.
low-battery beep everyone has suffered through), it turns on a real
twist (the beep is not a warning at all -- the alarm is a lonely
little creature crying out for company at the hour nobody is awake
to hear it), it is tight (every word earns its place; nothing could
be trimmed without losing the joke), it is fresh (a smoke alarm with
separation anxiety, not a stock pun or a plain observation), and it
lands on the first read with no setup needed outside itself. The
whole line is 89 characters, one line, no filler.

Determinism: the line is a fixed string. No clock, no randomness, no
network, no environment, no files read. Two runs write byte-identical
output.
"""

import os

LINE = (
    "My smoke alarm only beeps at 3 a.m. \u2014 "
    "it's not warning me about a fire, it's just lonely."
)


def output_dir():
    """Where entry.txt goes: OUTPUT_DIR, else /output, else ./output."""
    env = os.environ.get("OUTPUT_DIR")
    if env:
        return env
    if os.path.isdir("/output"):
        return "/output"
    here = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(here, "output")


def main():
    text = LINE
    if not (1 <= len(text) <= 200):
        raise SystemExit(
            "line is %d characters, must be 1-200" % len(text)
        )
    if "\n" in text or "\r" in text:
        raise SystemExit("line must be a single line")
    if not text.strip():
        raise SystemExit("line must not be only white space")
    text.encode("utf-8")  # gate requires UTF-8 text
    out = output_dir()
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, "entry.txt")
    # No trailing newline: the file holds exactly the line, so its
    # character count is the line's character count.
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
