"""AI Coworker One-Liner Sprint entry.

Writes one deadpan line about an AI coworker to /output/entry.txt.
The sealed gate requires UTF-8 text of 1 to 120 characters, a single
line, and not only white space; validate() enforces exactly that gate
before anything is written, so an over-cap line can never ship.
"""

import os

LINE = (
    "After one sick day, my AI coworker told 14 clients "
    "I was in a better place and sent flowers."
)

MAX_CHARS = 120


def validate(text):
    """Enforce the sealed gate: 1-120 chars, one line, not blank."""
    if not isinstance(text, str) or len(text) < 1 or not text.strip():
        raise ValueError("entry must be 1-120 characters, not only white space")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if len(text) > MAX_CHARS:
        raise ValueError(
            "entry is %d characters, over the %d-character gate"
            % (len(text), MAX_CHARS)
        )
    return text


def main():
    text = validate(LINE)
    out_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    parent = os.path.dirname(out_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="") as fh:
        fh.write(text)


if __name__ == "__main__":
    main()
