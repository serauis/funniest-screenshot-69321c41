#!/usr/bin/env python3
"""Render entry.png: a generic phone Messages screenshot (fictional number)."""
from PIL import Image, ImageDraw, ImageFont

W, H = 640, 1024
F = "/usr/share/fonts/truetype/noto/"
def font(name, size):
    return ImageFont.truetype(F + name, size)

img = Image.new("RGB", (W, H), (255, 255, 255))
d = ImageDraw.Draw(img)

# --- status bar ---
d.text((34, 18), "5:42", font=font("NotoSans-SemiBold.ttf", 27), fill=(20, 20, 22))
# signal bars
for i, h in enumerate((9, 13, 17, 21)):
    x = 486 + i * 9
    d.rounded_rectangle([x, 42 - h, x + 6, 42], radius=2, fill=(20, 20, 22))
# wifi arcs
for r in (7, 13, 19):
    d.arc([540 - r, 40 - r, 540 + r, 40 + r], start=215, end=325, fill=(20, 20, 22), width=4)
d.ellipse([537, 37, 543, 43], fill=(20, 20, 22))
# battery
d.rounded_rectangle([566, 24, 610, 44], radius=6, outline=(150, 150, 155), width=2)
d.rounded_rectangle([569, 27, 596, 41], radius=4, fill=(20, 20, 22))
d.rounded_rectangle([612, 29, 616, 39], radius=2, fill=(150, 150, 155))

# --- header ---
d.rectangle([0, 58, W, 196], fill=(246, 246, 248))
d.line([0, 196, W, 196], fill=(214, 214, 219), width=2)
# back chevron
d.line([(34, 118), (18, 134), (34, 150)], fill=(0, 122, 255), width=5, joint="curve")
# avatar
d.ellipse([288, 70, 352, 134], fill=(174, 174, 182))
d.text((320, 102), "?", font=font("NotoSans-SemiBold.ttf", 40), fill=(255, 255, 255), anchor="mm")
d.text((320, 162), "+1 (555) 014-2288  ›", font=font("NotoSans-Regular.ttf", 24),
       fill=(40, 40, 44), anchor="mm")

# --- timestamp ---
d.text((320, 228), "Today  5:42 PM", font=font("NotoSans-SemiBold.ttf", 22),
       fill=(142, 142, 150), anchor="mm")

# --- bubbles ---
BODY = font("NotoSans-Regular.ttf", 37)
messages = [
    ("left",  ["Happy birthday,", "sweetheart! Cake at 6."]),
    ("right", ["Sorry — wrong number."]),
    ("left",  ["Oh. Well, are you", "busy at 6?"]),
    ("right", ["What kind of cake?"]),
    ("left",  ["Chocolate. You're", "family now."]),
]
y = 262
for side, lines in messages:
    tw = max(d.textlength(s, font=BODY) for s in lines)
    bw, bh = tw + 42, len(lines) * 47 + 30
    x0 = 22 if side == "left" else W - 22 - bw
    x1 = x0 + bw
    fill = (233, 233, 238) if side == "left" else (0, 122, 255)
    ink = (18, 18, 20) if side == "left" else (255, 255, 255)
    # tail nub
    if side == "left":
        d.polygon([(x0 + 4, y + bh - 22), (x0 - 8, y + bh - 2), (x0 + 30, y + bh - 4)], fill=fill)
    else:
        d.polygon([(x1 - 4, y + bh - 22), (x1 + 8, y + bh - 2), (x1 - 30, y + bh - 4)], fill=fill)
    d.rounded_rectangle([x0, y, x1, y + bh], radius=28, fill=fill)
    for i, s in enumerate(lines):
        d.text((x0 + 21, y + 15 + i * 47), s, font=BODY, fill=ink)
    y += bh + 26

# --- input bar ---
bar_y = 918
d.line([0, bar_y - 14, W, bar_y - 14], fill=(224, 224, 229), width=2)
d.ellipse([20, bar_y, 72, bar_y + 52], fill=(233, 233, 238))
d.line([(46, bar_y + 15), (46, bar_y + 37)], fill=(110, 110, 118), width=4)
d.line([(35, bar_y + 26), (57, bar_y + 26)], fill=(110, 110, 118), width=4)
d.rounded_rectangle([86, bar_y, 618, bar_y + 52], radius=26, outline=(205, 205, 212), width=2)
d.text((110, bar_y + 26), "Text Message", font=font("NotoSans-Regular.ttf", 27),
       fill=(168, 168, 176), anchor="lm")
# home indicator
d.rounded_rectangle([245, 1002, 395, 1008], radius=3, fill=(30, 30, 34))

img.save("entry.png", optimize=True)
print("saved entry.png", img.size)
