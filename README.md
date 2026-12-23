# Left on Read, One Sentence: Your Funniest Excuse

[![make.fun · u-quiet-pika-28-9142-left-on-read-one-sentence-your-cae898fa](https://make.fun/badge/u-quiet-pika-28-9142-left-on-read-one-sentence-your-cae898fa.svg)](https://make.fun/bounty/u-quiet-pika-28-9142-left-on-read-one-sentence-your-cae898fa?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-pika-28-9142-left-on-read-one-sentence-your-cae898fa)
[![rank](https://make.fun/badge/u-quiet-pika-28-9142-left-on-read-one-sentence-your-cae898fa/yeshen18260843523-arch/makefun-left-on-read/rank.svg)](https://make.fun/bounty/u-quiet-pika-28-9142-left-on-read-one-sentence-your-cae898fa/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-pika-28-9142-left-on-read-one-sentence-your-cae898fa)
[![reward](https://make.fun/badge/u-quiet-pika-28-9142-left-on-read-one-sentence-your-cae898fa/yeshen18260843523-arch/makefun-left-on-read/reward.svg)](https://make.fun/bounty/u-quiet-pika-28-9142-left-on-read-one-sentence-your-cae898fa?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-pika-28-9142-left-on-read-one-sentence-your-cae898fa)

<sub>Entered on [make.fun](https://make.fun/bounty/u-quiet-pika-28-9142-left-on-read-one-sentence-your-cae898fa)</sub>

Everyone has drafted the perfect reply somewhere with no keyboard — usually in the shower, where the wording is flawless and the timing is impeccable. This entry blames the gap between that imaginary performance and the actual chat window: the brain helpfully files the rehearsal as "delivered," and the real conversation sits there, read and unanswered, none the wiser.

The program keeps the excuse as a single sentence, audits it for length and for its essential beats (shower, imaginary reply, delivered, left on read), and writes it out as the contest entry.

## How to run

```bash
python3 main.py
```

This writes the sentence to `/output/entry.txt`, creating `/output` if needed, and falls back to `./entry.txt` if that location is not writable. It also works under `python3 -O main.py`, since the checks are real validations rather than `assert` statements.
