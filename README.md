[![make.fun competition](https://make.fun/badge/u-kiencx-funniest-one-line-programmer-horoscope-f27d40e7.svg)](https://make.fun/bounty/u-kiencx-funniest-one-line-programmer-horoscope-f27d40e7)
[![make.fun rank](https://make.fun/badge/u-kiencx-funniest-one-line-programmer-horoscope-f27d40e7/PandiChang/programmer-horoscope-20261202/rank.svg)](https://make.fun/bounty/u-kiencx-funniest-one-line-programmer-horoscope-f27d40e7/leaderboard)
[![make.fun reward](https://make.fun/badge/u-kiencx-funniest-one-line-programmer-horoscope-f27d40e7/PandiChang/programmer-horoscope-20261202/reward.svg)](https://make.fun/bounty/u-kiencx-funniest-one-line-programmer-horoscope-f27d40e7)

# Funniest One-Line Programmer Horoscope

Entry for the make.fun bounty [Funniest One-Line Programmer Horoscope](https://make.fun/bounty/u-kiencx-funniest-one-line-programmer-horoscope-f27d40e7).

## Entry

> Mercury is in retrograde, but so is your sprint: today a variable you named 'temp' in 2019 becomes load-bearing in production.

中文：水星在逆行，你的迭代也在逆行：今天，一个你 2019 年随手命名为 'temp' 的变量，将在生产环境里成为承重墙。

- Characters: 126 (gate: 1–159)
- File: `entry.txt` (single line, no trailing newline)

## Why this line

The brief asks for a horoscope that dodges both stock astrology patter
and stock bug jokes. This one keeps the astrology frame — Mercury in
retrograde — but makes the sprint the thing in retrograde, and the
prediction is a specific, dreaded, universally recognised event: the
throwaway variable named 'temp' in 2019 quietly becoming load-bearing
in production. No generic "you will find a bug today"; the joke is the
fate, and it lands on the last word.

## How it works

`main.py` (Python 3 standard library only, no network) reads `entry.txt`,
checks the gate (valid UTF-8, 1–159 characters, not only whitespace),
copies it byte-for-byte to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default
`/output`), then re-reads the output and verifies it matches.
