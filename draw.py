#!/usr/bin/env python3
"""Build-time only: renders entry.png for news-image-20261205.

Newspaper front-page collage summing up Saturday, 5 December 2026.
Uses Pillow at build time only; the shipped main.py is stdlib-only.
"""
import textwrap
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (250, 246, 236)
INK = (24, 24, 22)
RED = (158, 28, 28)
BLUE = (28, 64, 120)
TEAL = (14, 92, 86)
GOLD = (146, 104, 16)
GREY = (90, 88, 82)
LINE = (60, 58, 52)

SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    words = text.split()
    lines, cur = [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def para(draw, x, y, text, fnt, max_w, leading, color=INK):
    lines = wrap(draw, text, fnt, max_w)
    for ln in lines:
        draw.text((x, y), ln, font=fnt, fill=color)
        y += leading
    return y


def panel(draw, x, y, w, h, tag, tag_color, headline, body, icon=None):
    draw.rectangle([x, y, x + w, y + h], outline=LINE, width=2)
    draw.rectangle([x, y, x + w, y + 34], fill=tag_color)
    draw.text((x + 12, y + 7), tag, font=font(SANS_B, 17), fill=(255, 255, 255))
    tx = x + 14
    ty = y + 46
    tw = w - 28
    if icon is not None:
        icon(draw, x + w - 96, y + 44)
        tw = w - 124
    ty = para(draw, tx, ty, headline, font(SERIF_B, 25), tw, 30)
    para(draw, tx, ty + 6, body, font(SANS, 18), w - 28, 24, color=(52, 50, 46))


def icon_chart(draw, ox, oy):
    # rising bar chart with arrow
    draw.rectangle([ox, oy, ox + 82, oy + 62], outline=LINE, width=2)
    bars = [12, 20, 16, 30, 44]
    for i, b in enumerate(bars):
        bx = ox + 8 + i * 15
        draw.rectangle([bx, oy + 56 - b, bx + 10, oy + 56], fill=RED)
    draw.line([(ox + 6, oy + 44), (ox + 76, oy + 8)], fill=RED, width=3)
    draw.polygon([(ox + 76, oy + 8), (ox + 66, oy + 8), (ox + 76, oy + 18)], fill=RED)


def icon_globe(draw, ox, oy):
    draw.ellipse([ox, oy, ox + 62, oy + 62], outline=BLUE, width=3)
    draw.ellipse([ox + 14, oy - 8, ox + 48, oy + 70], outline=BLUE, width=2)
    draw.line([(ox, oy + 31), (ox + 62, oy + 31)], fill=BLUE, width=2)
    draw.arc([ox + 4, oy + 12, ox + 58, oy + 50], 200, 340, fill=BLUE, width=2)


def icon_flag(draw, ox, oy):
    draw.rectangle([ox, oy, ox + 78, oy + 52], outline=LINE, width=2)
    draw.rectangle([ox + 2, oy + 2, ox + 76, oy + 18], fill=(0, 0, 0))
    draw.rectangle([ox + 2, oy + 18, ox + 76, oy + 35], fill=(200, 16, 46))
    draw.rectangle([ox + 2, oy + 35, ox + 76, oy + 50], fill=(255, 206, 0))


def icon_dome(draw, ox, oy):
    draw.rectangle([ox + 6, oy + 44, ox + 76, oy + 58], fill=TEAL)
    draw.rectangle([ox + 14, oy + 30, ox + 68, oy + 44], fill=TEAL)
    draw.pieslice([ox + 18, oy + 2, ox + 64, oy + 36], 180, 360, fill=TEAL)
    draw.rectangle([ox + 38, oy - 4, ox + 44, oy + 4], fill=TEAL)


def icon_chess(draw, ox, oy):
    for r in range(4):
        for c in range(4):
            if (r + c) % 2 == 0:
                draw.rectangle([ox + c * 16, oy + r * 16,
                                ox + c * 16 + 16, oy + r * 16 + 16],
                               fill=(30, 30, 30))
    draw.rectangle([ox, oy, ox + 64, oy + 64], outline=LINE, width=2)
    draw.ellipse([ox + 40, oy + 8, ox + 56, oy + 24], fill=RED)


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    d.rectangle([6, 6, W - 7, H - 7], outline=INK, width=3)

    # ---- masthead ----
    d.text((W // 2, 34), "THE WORLD IN A DAY", font=font(SERIF_B, 62),
           fill=INK, anchor="ma")
    d.text((W // 2, 108), "SATURDAY, 5 DECEMBER 2026  •  ONE DAY, ONE PAGE",
           font=font(SANS_B, 21), fill=RED, anchor="ma")
    d.line([(30, 146), (W - 30, 146)], fill=INK, width=3)
    d.line([(30, 152), (W - 30, 152)], fill=INK, width=1)

    # ---- lead story ----
    lx, ly, lw, lh = 24, 168, 976, 252
    d.rectangle([lx, ly, lx + lw, ly + lh], outline=LINE, width=2)
    d.rectangle([lx, ly, lx + lw, ly + 38], fill=RED)
    d.text((lx + 14, ly + 8), "LEAD STORY  •  ECONOMY", font=font(SANS_B, 19),
           fill=(255, 255, 255))
    icon_chart(d, lx + lw - 150, ly + 58)
    y = para(d, lx + 16, ly + 52,
             "India's central bank lifts rates to 6% to fight inflation",
             font(SERIF_B, 34), lw - 190, 40)
    para(d, lx + 16, y + 10,
         "The Reserve Bank of India raised its repo rate by 50 basis points "
         "to 6% on Saturday, its sharpest move in years, as price pressures "
         "bite. Borrowing costs rise for millions of households.",
         font(SANS, 20), lw - 190, 27, color=(52, 50, 46))

    # ---- row 1: two panels ----
    y1 = 440
    panel(d, 24, y1, 482, 218, "AID  •  AFRICA", BLUE,
          "UN appeals for $2.8bn to avert famine in the Horn of Africa",
          "The UN says millions face hunger as drought and conflict bite. "
          "The appeal covers food, water and health aid.",
          icon=icon_globe)
    panel(d, 518, y1, 482, 218, "EUROPE  •  DIPLOMACY", (90, 30, 90),
          "Germany summons Russia's envoy after Kyiv embassy hit",
          "Berlin protests after a drone strike damaged its embassy in "
          "Kyiv. Moscow denies targeting diplomats.",
          icon=icon_flag)

    # ---- row 2: two panels ----
    y2 = 674
    panel(d, 24, y2, 482, 218, "INDIA  •  POLITICS", TEAL,
          "Parliament passes bill reserving a third of seats for women",
          "The Rajya Sabha approved 33% women's reservation and a redrawing "
          "of parliamentary constituencies.",
          icon=icon_dome)
    panel(d, 518, y2, 482, 218, "SPORT  •  CHESS", GOLD,
          "Gukesh draws Game 9; Sindarov keeps chess crown lead",
          "The world title match stays tense as the Uzbek holds a two-point "
          "lead with games still to play.",
          icon=icon_chess)

    # ---- also-today strip ----
    ay = 904
    d.rectangle([24, ay, 1000, ay + 70], outline=LINE, width=2)
    d.text((36, ay + 8), "ALSO TODAY", font=font(SANS_B, 17), fill=RED)
    para(d, 36, ay + 32,
         "Magnitude 5.5 quake shakes central Turkey  •  Cheetah gives birth "
         "to four cubs at Kuno  •  Vance in Iran outreach talks  •  Kim ends "
         "China visit",
         font(SANS, 16), 952, 21, color=(52, 50, 46))

    # ---- footer ----
    d.text((W // 2, 984),
           "The news of Saturday, 5 December 2026 — in one image.",
           font=font(SERIF, 18), fill=GREY, anchor="ma")

    img.save("entry.png", optimize=True)
    print("saved entry.png")


if __name__ == "__main__":
    main()
