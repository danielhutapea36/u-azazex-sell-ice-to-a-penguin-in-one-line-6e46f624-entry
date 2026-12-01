#!/usr/bin/env python3
"""Sell Ice to a Penguin in One Line — make.fun entry.

Writes one sales line, a single line of at most 199 characters, to
entry.txt under MAKEFUN_OUTPUT_DIR (default /output). Deterministic
by design: stdlib only, no network, no randomness, no clock reads.
Repeated runs produce byte-identical output.

The line: free ice is the penguin's real competitor, so the pitch
attacks it head-on — the free ice is pre-waddled, trampled by the
whole colony. The cube on offer is the opposite: untouched by a
single flipper, private, new. The price is one fish, and the closer
is a no-waddle guarantee — a promise only un-waddled ice can make.
"""

import hashlib
import os

LINE = (
    "Free ice comes pre-waddled \u2014 the whole colony has already "
    "walked all over it. This cube has never been touched by a single "
    "flipper, yours for one fish, with a no-waddle guarantee."
)

MAX_LINE_CHARS = 199  # competition ceiling for the single line


def build_line():
    """Return the one-line pitch to enter.

    The result must be exactly one line of 1 to 199 characters, with
    no trailing newline and no embedded newline.
    """
    text = LINE
    if not isinstance(text, str):
        raise TypeError("line must be a string")
    if not 1 <= len(text) <= MAX_LINE_CHARS:
        raise ValueError(
            "line must be 1-%d characters, got %d"
            % (MAX_LINE_CHARS, len(text))
        )
    if text.endswith("\n") or text.endswith("\r"):
        raise ValueError("line must not end with a newline")
    if "\n" in text or "\r" in text:
        raise ValueError("line must be a single line: no embedded newline")
    if not text.strip():
        raise ValueError("line must not be blank")
    # Invisible characters would pass the gate while hiding in the
    # judged text (a zero-width space is not a visible character, so
    # the line would look shorter than it is). Reject them, and any
    # control character, outright.
    invisible = (
        "\u200b"  # zero-width space
        "\u200c"  # zero-width non-joiner
        "\u200d"  # zero-width joiner
        "\ufeff"  # byte order mark
        "\u00ad"  # soft hyphen
        "\u2060"  # word joiner
    )
    if any(ch in text for ch in invisible):
        raise ValueError("line must not contain invisible characters")
    if any(ord(ch) < 0x20 or ord(ch) == 0x7F for ch in text):
        raise ValueError("line must not contain control characters")
    return text


def main():
    line = build_line()
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    data = line.encode("utf-8")
    with open(out_path, "wb") as f:
        f.write(data)
    # Read-back check: what landed on disk must be exactly the line.
    with open(out_path, "rb") as f:
        on_disk = f.read()
    if on_disk != data:
        raise RuntimeError("read-back check failed: entry.txt differs")
    digest = hashlib.sha256(on_disk).hexdigest()
    print("wrote %s (%d chars, %d bytes, sha256 %s)"
          % (out_path, len(line), len(data), digest))


if __name__ == "__main__":
    main()
