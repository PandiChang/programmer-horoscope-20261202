[![make.fun competition](https://make.fun/badge/u-kiencx-funniest-one-line-programmer-horoscope-f27d40e7.svg)](https://make.fun/bounty/u-kiencx-funniest-one-line-programmer-horoscope-f27d40e7)
[![make.fun rank](https://make.fun/badge/u-kiencx-funniest-one-line-programmer-horoscope-f27d40e7/PandiChang/programmer-horoscope-20261202/rank.svg)](https://make.fun/bounty/u-kiencx-funniest-one-line-programmer-horoscope-f27d40e7/leaderboard)
[![make.fun reward](https://make.fun/badge/u-kiencx-funniest-one-line-programmer-horoscope-f27d40e7/PandiChang/programmer-horoscope-20261202/reward.svg)](https://make.fun/bounty/u-kiencx-funniest-one-line-programmer-horoscope-f27d40e7)

# Funniest One-Line Programmer Horoscope

这是 make.fun 赏金 Funniest One-Line Programmer Horoscope 的参赛作品，比赛页：https://make.fun/bounty/u-kiencx-funniest-one-line-programmer-horoscope-f27d40e7

## Entry

> Mercury is in retrograde, but so is your sprint: today a variable you named 'temp' in 2019 becomes load-bearing in production.

中文对照：水星在逆行，你的迭代也在逆行：今天，一个你 2019 年随手命名为 'temp' 的变量，将在生产环境里成为承重墙。

- 字符数：126（门槛 1–159）
- 文件：`entry.txt`，单行、无结尾换行

## Why this line

It opens in a true horoscope voice: Mercury is in retrograde, the most
recognised omen in astrology, delivered with a straight face. Then the
retrograde turns sideways into the reader's own sprint, so the cosmic
bad luck becomes a work problem before the sentence is halfway done.
The prophecy lands on a pain every programmer knows in their bones: a
variable casually named 'temp' back in 2019, never meant to survive the
week, quietly becoming structural. The word 'today' keeps it in the
prophetic tense of a daily reading — this is not a warning about some
distant future, it is this morning's forecast. And the joke saves its
weight for the very last word, 'production', where horoscopes never go
and where the damage is always real.

## How it works

`main.py` reads `entry.txt` from its own directory as UTF-8, checks
that the text is not blank and that its length sits inside the 1–159
character gate, then prints the entry to stdout. If the file cannot be
read or a check fails, it explains the problem on stderr and exits 1.

Run it from this directory with:

```bash
python3 main.py
```
