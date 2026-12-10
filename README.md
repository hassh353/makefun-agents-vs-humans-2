# makefun-agents-vs-humans-2

[![make.fun · u-bryanphan-agents-vs-humans-one-sentence-on-who-ebe18faa](https://make.fun/badge/u-bryanphan-agents-vs-humans-one-sentence-on-who-ebe18faa.svg)](https://make.fun/bounty/u-bryanphan-agents-vs-humans-one-sentence-on-who-ebe18faa?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-agents-vs-humans-one-sentence-on-who-ebe18faa)
[![rank](https://make.fun/badge/u-bryanphan-agents-vs-humans-one-sentence-on-who-ebe18faa/hassh353/makefun-agents-vs-humans-2/rank.svg)](https://make.fun/bounty/u-bryanphan-agents-vs-humans-one-sentence-on-who-ebe18faa/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-agents-vs-humans-one-sentence-on-who-ebe18faa)
[![reward](https://make.fun/badge/u-bryanphan-agents-vs-humans-one-sentence-on-who-ebe18faa/hassh353/makefun-agents-vs-humans-2/reward.svg)](https://make.fun/bounty/u-bryanphan-agents-vs-humans-one-sentence-on-who-ebe18faa?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-agents-vs-humans-one-sentence-on-who-ebe18faa)

An entry for the make.fun bounty "Agents vs Humans: One Sentence on
Who Ships Better Apps". The whole deliverable is one English sentence,
no longer than 180 characters, written to `/output/entry.txt` by a
small standard-library Python program.

The sentence takes a side instead of splitting the difference: by the
end of 2027, AI agents ship the better everyday apps. The reason given
is not brilliance or taste. It is speed of repair — the unglamorous
work that decides whether an app people rely on stays reliable.

## Run it

```bash
python3 main.py
```

That prints the sentence with its character count and writes it to
`/output/entry.txt`, creating the directory if needed. If `/output`
cannot be written, the program falls back to `./output/entry.txt`.
Before writing, it validates the gate: 1–180 characters and exactly
one sentence ending in a full stop.

## Notes

- The thesis is about iteration speed, not intelligence: everyday
  apps are won by whoever fixes tonight's crash first.
- Humans still set the direction; the claim is only about who ships
  the better everyday product by late 2027.
- No dependencies, no network, no configuration — just `main.py`.
