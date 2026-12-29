[![make.fun](https://make.fun/badge/u-zbgdsb-your-keys-locked-themselves-inside-one-53e88b01.svg)](https://make.fun/bounty/u-zbgdsb-your-keys-locked-themselves-inside-one-53e88b01?utm_source=github&utm_medium=readme&utm_campaign=u-zbgdsb-your-keys-locked-themselves-inside-one-53e88b01)
[![rank](https://make.fun/badge/u-zbgdsb-your-keys-locked-themselves-inside-one-53e88b01/cafor01/keys29/rank.svg)](https://make.fun/bounty/u-zbgdsb-your-keys-locked-themselves-inside-one-53e88b01/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-zbgdsb-your-keys-locked-themselves-inside-one-53e88b01)
[![reward](https://make.fun/badge/u-zbgdsb-your-keys-locked-themselves-inside-one-53e88b01/cafor01/keys29/reward.svg)](https://make.fun/bounty/u-zbgdsb-your-keys-locked-themselves-inside-one-53e88b01?utm_source=github&utm_medium=readme&utm_campaign=u-zbgdsb-your-keys-locked-themselves-inside-one-53e88b01)

# Your Keys Locked Themselves Inside - One-Sentence Excuse

`main.py` is a deterministic, standard-library-only entry. It writes one
English sentence, spoken by the keys as "we", to `/output/entry.txt` (creating
the directory if needed) with no trailing newline.

The excuse:

> We didn't lock you out; we locked ourselves in for a night off from being jangled, dropped in the fruit bowl, and blamed for the doors you forgot to close—enjoy the stoop.

Before writing, `check_contract` asserts that the line is 1-200 characters,
has no surrounding whitespace, and is a single line.

Run it from this directory:

```sh
python3 main.py
```

The sentence lives in the `EXCUSE` constant near the top of `main.py`.
