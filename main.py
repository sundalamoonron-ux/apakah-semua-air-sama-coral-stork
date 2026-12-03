#!/usr/bin/env python3
"""Apakah Semua Air Sama? — one-liner entry for make.fun.

Writes exactly one line to /output/entry.txt (or
$MAKEFUN_OUTPUT_DIR/entry.txt when set), answering in Indonesian whether
all water is the same, and why.

The line
--------
"Tidak. Air keran gratis tapi dicurigai, air botol mahal tapi dipercaya
— yang beda bukan airnya, melainkan harga dan gengsinya."

Why this line: the brief asks for one funny, sharp line answering
whether all water is the same and why. Most answers will reach for the
obvious chemistry (salty sea vs fresh water). This one takes the sharper,
fresher angle instead: the water itself is identical, what differs is
human trust and price. The paradox does the joke — free tap water is
suspected, expensive bottled water is trusted — and the punchline names
the real difference outright (price and prestige), so the reason is
stated, not implied. It is easy to understand on first read, it is a
single sentence in plain Indonesian, and it lands as social commentary
rather than a textbook fact.

The gate (RULES.txt): /output/entry.txt must be UTF-8 text of 1 to 140
characters, not only white space. This line is 127 characters (129 bytes
on disk: the em dash is one character, three bytes), one line, no
leading or trailing whitespace.

No trailing newline: the entry is the line and nothing else, so the file
is written with newline="" and no appended "\\n".

Self-checks in this program: before writing, the line is checked for
length 1-140, non-whitespace, no leading/trailing whitespace, and a
single line. After writing, the raw bytes are read back, decoded as
UTF-8, and compared byte for byte with the line constant. Any mismatch
exits non-zero instead of leaving a bad entry.
"""

import os
import sys

# The line, byte for byte.
LINE = (
    "Tidak. Air keran gratis tapi dicurigai, air botol mahal tapi "
    "dipercaya \u2014 yang beda bukan airnya, melainkan harga dan gengsinya."
)


def fail(message: str) -> int:
    print(f"gate failed: {message}", file=sys.stderr)
    return 1


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = os.path.join(out_dir, "entry.txt")

    # Pre-write gate checks (RULES.txt: 1-140 chars, UTF-8, not blank).
    if not 1 <= len(LINE) <= 140:
        return fail(f"line is {len(LINE)} chars, outside 1-140")
    if not LINE.strip():
        return fail("line is whitespace-only")
    if LINE != LINE.strip():
        return fail("line has leading or trailing whitespace")
    if "\n" in LINE or "\r" in LINE:
        return fail("line must be a single line")

    os.makedirs(out_dir, exist_ok=True)
    # newline="" and no appended "\n": bytes on disk == line exactly.
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)

    # Post-write verification: raw bytes round-trip.
    with open(path, "rb") as f:
        data = f.read()
    try:
        text = data.decode("utf-8")
    except UnicodeDecodeError:
        return fail("entry.txt is not valid UTF-8")
    if text != LINE:
        return fail("written text differs from the line")
    if not 1 <= len(text) <= 140:
        return fail(f"written entry is {len(text)} chars, outside 1-140")
    if "\n" in text:
        return fail("written entry is not a single line")

    print(f"wrote {len(text)} chars to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
