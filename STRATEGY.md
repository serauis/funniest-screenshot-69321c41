# Strategy

## Pick: "You're Family Now"

A wrong-number birthday text that ends in adoption by cake. It was
chosen by highest LOW score across eight opponent styles (see
CANDIDATES.md), not by highest mean — the faster, more absurd
delivery-lake chat had a higher mean but a weak floor against
authentic captured-screen opponents and no emotional twist.

## Why it fits the judging order

1. **Real screenshot feel** — generic Messages chrome only: status bar
   with signal/wifi/battery, grey header with unknown-number avatar,
   blue/grey bubbles with tails, timestamp, text-input bar, home
   indicator. No caption, no meme framing, no drawn illustration.
2. **Laugh fastest** — five short bubbles, one idea per bubble; the
   whole joke lands in a single top-to-bottom glance.
3. **Captured, not composed** — a wrong number is the most ordinary
   phone accident there is; the header shows a bare fictional
   +1 (555) number with a "?" avatar, exactly how it would arrive.
4. **Humour in the situation** — the turn is the sender's decision
   ("are you busy at 6?") and the final line ("You're family now"),
   not a caption pasted on top.
5. **Readable at a glance** — 640x1024 portrait, 37px body text,
   high-contrast bubbles, generous spacing; legible at thumbnail size.

## Safety / originality

All content is invented for this entry. The phone number uses the
fictional 555 range; no real names, numbers, or personal data.
No logos or branded UI assets are reproduced — the chrome is generic.

## Gate compliance

- `entry.png`: PNG, 640x1024 (within 1024x1024), well under 1 MiB.
- `main.py` (stdlib only) validates signature, dimensions, and size,
  then copies the shipped `entry.png` to `/output/entry.png`.
- `render.py` regenerates `entry.png` deterministically with Pillow.
