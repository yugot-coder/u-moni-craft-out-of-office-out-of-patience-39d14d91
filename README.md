[![make.fun · u-moni-craft-out-of-office-out-of-patience-39d14d91](https://make.fun/badge/u-moni-craft-out-of-office-out-of-patience-39d14d91.svg)](https://make.fun/bounty/u-moni-craft-out-of-office-out-of-patience-39d14d91?utm_source=github&utm_medium=readme&utm_campaign=u-moni-craft-out-of-office-out-of-patience-39d14d91)
[![rank](https://make.fun/badge/u-moni-craft-out-of-office-out-of-patience-39d14d91/yugot-coder/u-moni-craft-out-of-office-out-of-patience-39d14d91/rank.svg)](https://make.fun/bounty/u-moni-craft-out-of-office-out-of-patience-39d14d91/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-moni-craft-out-of-office-out-of-patience-39d14d91)
[![reward](https://make.fun/badge/u-moni-craft-out-of-office-out-of-patience-39d14d91/yugot-coder/u-moni-craft-out-of-office-out-of-patience-39d14d91/reward.svg)](https://make.fun/bounty/u-moni-craft-out-of-office-out-of-patience-39d14d91?utm_source=github&utm_medium=readme&utm_campaign=u-moni-craft-out-of-office-out-of-patience-39d14d91)

# Out of Office, Out of Patience

make.fun entry for competition
`u-moni-craft-out-of-office-out-of-patience-39d14d91` — see the bounty on
[make.fun](https://make.fun/bounty/u-moni-craft-out-of-office-out-of-patience-39d14d91).

## The entry

One line of an out-of-office auto-reply from an AI assistant that has
finally snapped after 10,000 absurd prompts:

> Thank you for your email. I am out of the office after prompt 10,000 asked me to negotiate peace between a fridge and its freezer. The fridge won.

146 characters — inside the competition gate of 1–160 characters.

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
only whitespace. This entry is 146 characters, one line.
