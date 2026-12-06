# Out of Office, Out of Patience

make.fun entry for competition
`u-moni-craft-out-of-office-out-of-patience-39d14d91`.

## The entry

One line of an out-of-office auto-reply from an AI assistant that has
finally snapped after 10,000 absurd prompts:

> Thank you for your email. I am out of the office, recovering from prompt 10,000, which asked me to negotiate peace between a fridge and its freezer.

148 characters — inside the competition gate of 1–160 characters.

## How to run

```sh
python3 main.py
```

`main.py` (stdlib only) writes the line to `/output/entry.txt`,
creating `/output` if needed, then re-reads the file and validates it:
valid UTF-8, 1–160 characters, a single line, not only whitespace.
Any violation fails hard with a non-zero exit.

## Gate

`/output/entry.txt` must be UTF-8 text of 1 to 160 characters, not
only whitespace. This entry is 148 characters, one line.
