"""Out of Office, Out of Patience — make.fun entry.

Writes one line of an out-of-office auto-reply from an AI assistant
that has finally snapped after 10,000 absurd prompts, to
/output/entry.txt, then re-reads the file and validates it against
the competition gate: UTF-8 text, 1-160 characters, a single line,
not only whitespace. Any violation fails hard (non-zero exit).
"""

import os
import sys

ENTRY = (
    "Thank you for your email. I am out of the office, recovering from "
    "prompt 10,000, which asked me to negotiate peace between a fridge "
    "and its freezer."
)

OUTPUT_PATH = "/output/entry.txt"


def _validate(path):
    """Re-read the written file and enforce the gate. Fail hard on violation."""
    with open(path, "rb") as f:
        raw = f.read()
    try:
        text = raw.decode("utf-8")
    except UnicodeDecodeError as e:
        print("VALIDATION FAILED: entry is not valid UTF-8: %s" % e, file=sys.stderr)
        sys.exit(1)
    if len(text) < 1 or len(text) > 160:
        print(
            "VALIDATION FAILED: entry is %d characters, must be 1-160" % len(text),
            file=sys.stderr,
        )
        sys.exit(1)
    if "\n" in text or "\r" in text:
        print("VALIDATION FAILED: entry must be a single line", file=sys.stderr)
        sys.exit(1)
    if not text.strip():
        print("VALIDATION FAILED: entry is only whitespace", file=sys.stderr)
        sys.exit(1)
    return text


def main():
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    text = _validate(OUTPUT_PATH)
    print("Wrote %d characters to %s" % (len(text), OUTPUT_PATH))


if __name__ == "__main__":
    main()
