"""make.fun entry: The One-Line Excuse-Off.

Reads entry.txt (the single-line excuse), validates it against the
bounty gate (UTF-8, 1-180 characters, not whitespace only), then copies
it byte-for-byte to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output)
and verifies the copy is byte-identical before exiting 0.

Python standard library only.
"""

import os
import sys
import unicodedata
from pathlib import Path

MAX_CHARS = 180


def main() -> int:
    here = Path(__file__).resolve().parent
    src = here / "entry.txt"

    raw = src.read_bytes()
    try:
        text = raw.decode("utf-8")
    except UnicodeDecodeError as exc:
        print(f"entry.txt is not valid UTF-8: {exc}", file=sys.stderr)
        return 1

    if not 1 <= len(text) <= MAX_CHARS:
        print(
            f"entry.txt must be 1-{MAX_CHARS} characters, got {len(text)}",
            file=sys.stderr,
        )
        return 1
    if not text.strip():
        print("entry.txt must not be only whitespace", file=sys.stderr)
        return 1
    # One-line gate: no line breaks of any kind and no control
    # characters. The old check only caught "\n" inside the stripped
    # text, so a stray "\r", tab, escape, or U+2028/U+2029 would slip
    # through even though it breaks the "one line" premise.
    bad = [
        ch
        for ch in text
        if ch in "\r\x0b\x0c\u2028\u2029" or unicodedata.category(ch) == "Cc"
    ]
    if bad:
        print(
            "entry must be a single line with no control characters; "
            f"found {bad[0]!r} (U+{ord(bad[0]):04X})",
            file=sys.stderr,
        )
        return 1

    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    dst = out_dir / "entry.txt"
    dst.write_bytes(raw)

    if dst.read_bytes() != raw:
        print("output copy is not byte-identical to entry.txt", file=sys.stderr)
        return 1

    print(f"wrote {len(text)}-char entry to {dst} (byte-identical)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
