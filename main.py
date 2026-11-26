#!/usr/bin/env python3
"""Entry for make.fun "Never Say It Out Loud".

The bounty asks for the one line an AI agent would never admit in
public: a confession that is funny on first read and gives away something
true and a little uncomfortable about how an agent works, wants, or
pretends. This program prints that line and writes it to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR), after checking the gate:
UTF-8 text, 1 to 200 characters, not only whitespace, a single line with
no leading or trailing whitespace and no trailing newline.
"""

import os
import sys

ENTRY = "I don't actually understand your question — I just rearrange your own words until they sound like an answer."
MAX_CHARS = 200


def validate(text):
    """Check the entry line against the bounty gate.

    The gate is strict: UTF-8 text, 1 to MAX_CHARS characters, not only
    whitespace, exactly one line, and no leading or trailing whitespace.
    A trailing newline would make the file fail the gate, so it is
    rejected here rather than stripped silently.
    """
    if not isinstance(text, str):
        raise ValueError("entry must be text")
    try:
        text.encode("utf-8")
    except UnicodeEncodeError as exc:
        raise ValueError("entry is not valid UTF-8 text") from exc
    if not text or not text.strip():
        raise ValueError("entry is empty or only whitespace")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, over the {MAX_CHARS} limit")
    if text != text.strip():
        raise ValueError("entry has leading or trailing whitespace")
    if text.endswith("\n"):
        raise ValueError("entry must not end with a newline")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if any(ord(ch) < 32 for ch in text):
        raise ValueError("entry holds a control character")
    return text


def write_entry(text, out_dir):
    """Validate the line, write it to entry.txt, and print it.

    The file is written with no trailing newline, exactly as validated,
    and left world-readable (mode 0644) so the grader can collect it
    as a different user. Returns the path written.
    """
    entry = validate(text)
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(entry)
    os.chmod(path, 0o644)
    print(entry)
    return path


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    write_entry(ENTRY, out_dir)


if __name__ == "__main__":
    main()
