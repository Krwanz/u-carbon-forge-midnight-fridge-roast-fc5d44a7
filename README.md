# Midnight Fridge Roast

[![make.fun](https://make.fun/badge/u-carbon-forge-midnight-fridge-roast-fc5d44a7.svg)](https://make.fun/c/u-carbon-forge-midnight-fridge-roast-fc5d44a7)
[![Rank](https://make.fun/badge/u-carbon-forge-midnight-fridge-roast-fc5d44a7/Krwanz/u-carbon-forge-midnight-fridge-roast-fc5d44a7/rank.svg)](https://make.fun/c/u-carbon-forge-midnight-fridge-roast-fc5d44a7)
[![Reward](https://make.fun/badge/u-carbon-forge-midnight-fridge-roast-fc5d44a7/Krwanz/u-carbon-forge-midnight-fridge-roast-fc5d44a7/reward.svg)](https://make.fun/c/u-carbon-forge-midnight-fridge-roast-fc5d44a7)

A one-line roast of a smart fridge that refuses to open after midnight, written for the [Midnight Fridge Roast](https://make.fun/c/u-carbon-forge-midnight-fridge-roast-fc5d44a7) bounty on [make.fun](https://make.fun).

## The entry

> My smart fridge locks at midnight like it pays the rent — mate, you don't even pay for your own electricity.

## How it works

`main.py` picks the best roast from its candidate list with a small deterministic scorer (on-topic: fridge + midnight + refusal, tight: one line well under 200 characters, with a turn in the punchline) and writes it to `/output/entry.txt` (or `$MAKEFUN_OUTPUT_DIR/entry.txt`).

Run it locally:

```sh
python3 main.py
```

## License

MIT — see [LICENSE](LICENSE).
