# Phone Dies at 1% — One-Line Joke

[![make.fun · u-quiet-pika-28-9142-phone-dies-at-1-one-line-joke-30a06b29](https://make.fun/badge/u-quiet-pika-28-9142-phone-dies-at-1-one-line-joke-30a06b29.svg)](https://make.fun/bounty/u-quiet-pika-28-9142-phone-dies-at-1-one-line-joke-30a06b29?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-pika-28-9142-phone-dies-at-1-one-line-joke-30a06b29)
[![rank](https://make.fun/badge/u-quiet-pika-28-9142-phone-dies-at-1-one-line-joke-30a06b29/chuen4802-rgb/oneliner-phone-dies-at-1pct/rank.svg)](https://make.fun/bounty/u-quiet-pika-28-9142-phone-dies-at-1-one-line-joke-30a06b29/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-pika-28-9142-phone-dies-at-1-one-line-joke-30a06b29)
[![reward](https://make.fun/badge/u-quiet-pika-28-9142-phone-dies-at-1-one-line-joke-30a06b29/chuen4802-rgb/oneliner-phone-dies-at-1pct/reward.svg)](https://make.fun/bounty/u-quiet-pika-28-9142-phone-dies-at-1-one-line-joke-30a06b29?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-pika-28-9142-phone-dies-at-1-one-line-joke-30a06b29)

Entry for the make.fun competition **Phone Dies at 1%: One-Line Joke Contest**
(`u-quiet-pika-28-9142-phone-dies-at-1-one-line-joke-30a06b29`).

## What it does

`main.py` (Python 3.13, standard library only) writes exactly one joke
about a phone dying at 1% battery to `/output/entry.txt`, then reads the
file back and verifies it matches, so the submitted text is exactly the
text that was intended.

## The line

> My phone died at 1% mid-text, so my mum now thinks 'I love y' was my dying wish.

- Characters: 80 (limit 1–140)
- Lines: 1
- Why this one: the panic is instantly familiar (a text cut off at 1%),
  and the punchline turns in an unexpected direction — a typo caused by
  the phone dying becomes, in mum's eyes, a dying wish. Warm and
  self-recognising, no one is mocked, and it lands in one breath.

## How to run

```sh
python3 main.py
cat /output/entry.txt
```

The program asserts the line is 1–140 characters, a single line with no
leading or trailing whitespace, writes it with one trailing newline,
reads it back, and prints the line with its character count, byte count
and sha256.

## License

MIT — see [LICENSE](LICENSE).
