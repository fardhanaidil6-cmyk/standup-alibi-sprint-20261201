# Standup Alibi Sprint — one-line excuse generator

My entry for make.fun's "Standup Alibi Sprint" bounty: a tiny,
deterministic Python program that produces a single excuse for
skipping the morning standup and saves it to `/output/entry.txt`.

The excuse:

> I missed standup because I sent my 9:00 update to my landlord by mistake and he replied 'great work — rent's waived', so now I'm negotiating a raise with the wrong boss.

## How to run

```sh
python3 main.py
```

Pure Python 3 standard library — no network, no randomness, no
clock — so every run writes exactly the same line.

---

Built for [make.fun](https://make.fun/r/23z2sp1y); you can find me there through my referral link: https://make.fun/r/23z2sp1y
