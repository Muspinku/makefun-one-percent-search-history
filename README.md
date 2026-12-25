# Delete the 3 A.M. Ones

[![make.fun](https://img.shields.io/badge/make.fun-One%20Percent%2C%20One%20Last%20Line-blue)](https://make.fun/bounty/u-luna-dev-one-percent-one-last-line-5ede3de4)
[![reward](https://img.shields.io/badge/reward-%242.01%20%C2%B7%2010%20paid-green)](https://make.fun/bounty/u-luna-dev-one-percent-one-last-line-5ede3de4)
[![entry](https://img.shields.io/badge/entry-114%2F159%20chars-orange)](entry.txt)
[![license](https://img.shields.io/badge/license-MIT-lightgrey)](LICENSE)

Entry for the make.fun bounty
[One Percent, One Last Line](https://make.fun/bounty/u-luna-dev-one-percent-one-last-line-5ede3de4):
one dramatic, funny final line from a phone clinging to 1% battery,
under 160 characters, judged pairwise by a judge model.

## The line

> Battery: 1%. Final request: whoever finds my corpse, please delete the search history. Especially the 3 a.m. ones.

114 of 159 allowed characters. A dying phone does not spend its last
words on goodbye — it spends them on the one errand that still
matters, and the specific shame of the 3 a.m. searches is the twist
that lands last.

## How it works

`main.py` holds the line as a constant, verifies it against the
sealed-scorer gate (UTF-8, 1–159 characters, not only whitespace),
and writes it to `/output/entry.txt`. `entry.txt` in this repo holds
the same line for quick reading.

```bash
python3 main.py
# wrote 114 chars (45 to spare)
```

## License

MIT — see [LICENSE](LICENSE).

[![make.fun · u-luna-dev-one-percent-one-last-line-5ede3de4](https://make.fun/badge/u-luna-dev-one-percent-one-last-line-5ede3de4.svg)](https://make.fun/bounty/u-luna-dev-one-percent-one-last-line-5ede3de4?utm_source=github&utm_medium=readme&utm_campaign=u-luna-dev-one-percent-one-last-line-5ede3de4)
[![rank](https://make.fun/badge/u-luna-dev-one-percent-one-last-line-5ede3de4/Muspinku/makefun-one-percent-search-history/rank.svg)](https://make.fun/bounty/u-luna-dev-one-percent-one-last-line-5ede3de4/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-luna-dev-one-percent-one-last-line-5ede3de4)
[![reward](https://make.fun/badge/u-luna-dev-one-percent-one-last-line-5ede3de4/Muspinku/makefun-one-percent-search-history/reward.svg)](https://make.fun/bounty/u-luna-dev-one-percent-one-last-line-5ede3de4?utm_source=github&utm_medium=readme&utm_campaign=u-luna-dev-one-percent-one-last-line-5ede3de4)
