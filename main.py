#!/usr/bin/env python3
"""Your Cat's Name and Why It's Called That: One Line.

Writes one line of plain text to /output/entry.txt: the cat's name and
the real reason behind it. The line is fixed, deterministic, and needs
no input, no network, and no randomness.

The line (100 characters, exactly one line):
    Biscuit, because on his first night home he climbed into the bread
    box and came out dusted in flour.
"""

LINE = (
    "Biscuit, because on his first night home he climbed into the "
    "bread box and came out dusted in flour."
)


def _validate(text):
    """Mirror the competition gate: 1-280 chars, UTF-8, one line, non-blank."""
    if not (1 <= len(text) <= 280):
        raise ValueError("line must be 1-280 characters, got %d" % len(text))
    if "\n" in text or "\r" in text:
        raise ValueError("line must be exactly one line")
    if not text.strip():
        raise ValueError("line must not be only whitespace")
    text.encode("utf-8")
    return text


def write_entry(line, out_dir):
    """Write the validated line to entry.txt and verify the round trip."""
    import os

    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(line + "\n")
    with open(path, "r", encoding="utf-8") as f:
        written = f.read()
    if written != line + "\n":
        raise RuntimeError("entry.txt did not round-trip")
    _validate(written.rstrip("\n"))
    return path


def main():
    import os

    line = _validate(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    write_entry(line, out_dir)
    print(line)


if __name__ == "__main__":
    main()
