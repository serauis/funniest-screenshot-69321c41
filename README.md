# You're Family Now

[![make.fun](https://make.fun/badge/u-mfnakmal-funniest-screenshot-on-your-phone-69321c41.svg)](https://make.fun/c/u-mfnakmal-funniest-screenshot-on-your-phone-69321c41)
![rank](https://make.fun/badge/u-mfnakmal-funniest-screenshot-on-your-phone-69321c41/serauis/funniest-screenshot-69321c41/rank.svg)
![reward](https://make.fun/badge/u-mfnakmal-funniest-screenshot-on-your-phone-69321c41/serauis/funniest-screenshot-69321c41/reward.svg)

Entry for make.fun `u-mfnakmal-funniest-screenshot-on-your-phone-69321c41`:
one picture that reads as a genuine, unstaged phone screenshot at its
funniest moment.

A wrong-number birthday text — "Happy birthday, sweetheart! Cake at 6."
— refuses to stay a wrong number: "Oh. Well, are you busy at 6?" …
"Chocolate. You're family now."

## Files

- `entry.png` — the shipped image (640x1024 PNG, under 1 MiB).
- `main.py` — stdlib-only entrypoint; validates `entry.png`
  (PNG signature, ≤1024x1024, ≤1 MiB) and copies it to
  `/output/entry.png`.
- `render.py` — Pillow script that regenerates `entry.png`.
- `CANDIDATES.md` — the 16-candidate ladder and pairwise judging.
- `STRATEGY.md` — why this candidate won (highest LOW, emotional twist).

## Run

```sh
python3 main.py            # writes /output/entry.png
python3 main.py out.png    # local check to a custom path
```

All names and numbers are fictional (555 range); no real personal data.
