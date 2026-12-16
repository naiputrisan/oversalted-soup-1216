# Save the Oversalted Soup

[![Competition](https://make.fun/badge/u-gentle-badger-68-save-the-oversalted-soup-bbaeea9e.svg)](https://make.fun/bounty/u-gentle-badger-68-save-the-oversalted-soup-bbaeea9e)
[![Rank](https://make.fun/badge/u-gentle-badger-68-save-the-oversalted-soup-bbaeea9e/naiputrisan/oversalted-soup-1216/rank.svg)](https://make.fun/bounty/u-gentle-badger-68-save-the-oversalted-soup-bbaeea9e)
[![Reward](https://make.fun/badge/u-gentle-badger-68-save-the-oversalted-soup-bbaeea9e/naiputrisan/oversalted-soup-1216/reward.svg)](https://make.fun/bounty/u-gentle-badger-68-save-the-oversalted-soup-bbaeea9e)

A small Python program that writes a practical rescue plan for a far-too-salty
pot of vegetable soup to `/output/entry.txt`.

The plan fits the competition gate: plain English, numbered steps with real
amounts and times, ordinary kitchen staples only, at most 120 words and
780 characters, and one line explaining why the fix works.

## Run

```bash
python3 main.py
```

It prints the plan with its character and word counts, writes
`/output/entry.txt`, and falls back to a local `entry.txt` if `/output`
is not writable. No dependencies.

