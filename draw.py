#!/usr/bin/env python3
"""Build-time only: renders entry.png for news-image-20261205 (revision).

Newspaper front page summing up Saturday, 5 December 2026.
Revision changes vs the first entry: a different, bigger lead (the
overnight Russian strikes on Ukraine), a wider spread of regions and
fields, and only stories verified in 5 December round-ups. Uses Pillow
at build time only; the shipped main.py is stdlib-only.
"""
from PIL import Image, ImageDraw, ImageFont

W = H = 1024
PAPER = (250, 246, 236)
INK = (24, 24, 22)
RED = (158, 28, 28)
BLUE = (28, 64, 120)
PURPLE = (90, 30, 90)
TEAL = (14, 92, 86)
GOLD = (146, 104, 16)
GREY = (90, 88, 82)
LINE = (60, 58, 52)
BODY = (52, 50, 46)

SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def load(path, size):
    return ImageFont.truetype(path, size)


def wrap_lines(draw, text, fnt, max_w):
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


def draw_para(draw, x, y, text, fnt, max_w, leading, color=INK):
    for ln in wrap_lines(draw, text, fnt, max_w):
        draw.text((x, y), ln, font=fnt, fill=color)
        y += leading
    return y


# ---------------------------------------------------------------- icons

def icon_burst(draw, ox, oy):
    pts = []
    for i in range(12):
        ang = i * 30
        r = 34 if i % 2 == 0 else 14
        import math
        pts.append((ox + 40 + r * math.cos(math.radians(ang)),
                    oy + 32 + r * math.sin(math.radians(ang))))
    draw.polygon(pts, fill=RED, outline=LINE)
    draw.ellipse([ox + 30, oy + 22, ox + 50, oy + 42], fill=(255, 220, 80))


def icon_chart(draw, ox, oy):
    draw.rectangle([ox, oy, ox + 82, oy + 62], outline=LINE, width=2)
    bars = [12, 26, 18, 34, 14]
    for i, b in enumerate(bars):
        bx = ox + 8 + i * 15
        draw.rectangle([bx, oy + 56 - b, bx + 10, oy + 56], fill=RED)
    draw.line([(ox + 6, oy + 14), (ox + 76, oy + 44)], fill=RED, width=3)
    draw.polygon([(ox + 76, oy + 44), (ox + 66, oy + 40), (ox + 74, oy + 54)],
                 fill=RED)


def icon_cuba_flag(draw, ox, oy):
    draw.rectangle([ox, oy, ox + 82, oy + 62], outline=LINE, width=2)
    for i, c in enumerate([(0, 40, 120), (255, 255, 255), (0, 40, 120),
                           (255, 255, 255), (0, 40, 120)]):
        draw.rectangle([ox + 2, oy + 2 + i * 12, ox + 80, oy + 14 + i * 12],
                       fill=c)
    draw.polygon([(ox + 2, oy + 2), (ox + 40, oy + 32), (ox + 2, oy + 60)],
                 fill=(200, 16, 46))
    draw.ellipse([ox + 12, oy + 24, ox + 22, oy + 34], fill=(255, 255, 255))


def icon_shield(draw, ox, oy):
    draw.polygon([(ox + 40, oy), (ox + 78, oy + 14), (ox + 78, oy + 38),
                  (ox + 40, oy + 62), (ox + 2, oy + 38), (ox + 2, oy + 14)],
                 outline=PURPLE, width=3)
    draw.line([(ox + 24, oy + 30), (ox + 36, oy + 44), (ox + 60, oy + 18)],
              fill=PURPLE, width=4)


def icon_chess(draw, ox, oy):
    for r in range(4):
        for c in range(4):
            if (r + c) % 2 == 0:
                draw.rectangle([ox + c * 16, oy + r * 16,
                                ox + c * 16 + 16, oy + r * 16 + 16],
                               fill=(30, 30, 30))
    draw.rectangle([ox, oy, ox + 64, oy + 64], outline=LINE, width=2)
    draw.ellipse([ox + 40, oy + 8, ox + 56, oy + 24], fill=RED)


ICONS = {
    "burst": icon_burst,
    "chart": icon_chart,
    "cuba": icon_cuba_flag,
    "shield": icon_shield,
    "chess": icon_chess,
}

# ---------------------------------------------------------------- content

LEAD = {
    "tag": "LEAD STORY  •  UKRAINE",
    "color": RED,
    "headline": "Russian strikes kill 25 in Ukraine; German embassy in Kyiv damaged",
    "body": ("Moscow's overnight drone and missile attacks killed 25 people "
             "and damaged Germany's embassy in Kyiv, Berlin said. Germany "
             "summoned Russia's envoy and pledged more air-defence missiles."),
    "icon": "burst",
}

PANELS = [
    {
        "tag": "MARKETS  •  BITCOIN",
        "color": RED,
        "headline": "Bitcoin crashes below $50,000 as crypto fear hits record low",
        "body": ("The largest cryptocurrency slid under $50,000 on mounting "
                 "encryption-security concerns, with market fear at a record low."),
        "icon": "chart",
    },
    {
        "tag": "AMERICAS  •  CUBA",
        "color": BLUE,
        "headline": "Cuba condemns 'flagrant' airspace violation after jet over Havana",
        "body": ("Havana protested after a military jet flew over the capital, "
                 "in a violation condemned as flagrant."),
        "icon": "cuba",
    },
    {
        "tag": "MIDDLE EAST  •  LEBANON",
        "color": PURPLE,
        "headline": "Grenade attack wounds soldiers amid Hezbollah protests in Lebanon",
        "body": ("Three soldiers were injured in a grenade attack as protests "
                 "linked to Hezbollah flared in Lebanon."),
        "icon": "shield",
    },
    {
        "tag": "SPORT  •  CHESS",
        "color": GOLD,
        "headline": "Gukesh draws Game 9; Sindarov keeps two-point lead",
        "body": ("The world title match stayed tense after a 41-move draw; "
                 "the Uzbek leads with games still to play."),
        "icon": "chess",
    },
]

STRIP_ITEMS = [
    "Fire at Russia's Sarov nuclear centre kills five",
    "Kim ends first state visit to China",
    "Ex-Trump aide Bolton jailed for six months",
    "ADB approves $350m for Bangladesh",
]


def draw_panel(draw, x, y, w, h, story):
    draw.rectangle([x, y, x + w, y + h], outline=LINE, width=2)
    draw.rectangle([x, y, x + w, y + 34], fill=story["color"])
    draw.text((x + 12, y + 7), story["tag"], font=load(SANS_B, 17),
              fill=(255, 255, 255))
    icon = ICONS[story["icon"]]
    icon(draw, x + w - 98, y + 46)
    ty = draw_para(draw, x + 14, y + 46, story["headline"],
                   load(SERIF_B, 25), w - 130, 30)
    draw_para(draw, x + 14, ty + 8, story["body"], load(SANS, 18),
              w - 28, 24, color=BODY)


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    d.rectangle([6, 6, W - 7, H - 7], outline=INK, width=3)

    # ---- masthead ----
    d.text((W // 2, 34), "THE WORLD IN A DAY", font=load(SERIF_B, 62),
           fill=INK, anchor="ma")
    d.text((W // 2, 108), "SATURDAY, 5 DECEMBER 2026  •  ONE DAY, ONE PAGE",
           font=load(SANS_B, 21), fill=RED, anchor="ma")
    d.line([(30, 146), (W - 30, 146)], fill=INK, width=3)
    d.line([(30, 152), (W - 30, 152)], fill=INK, width=1)

    # ---- lead story ----
    lx, ly, lw, lh = 24, 168, 976, 252
    d.rectangle([lx, ly, lx + lw, ly + lh], outline=LINE, width=2)
    d.rectangle([lx, ly, lx + lw, ly + 38], fill=LEAD["color"])
    d.text((lx + 14, ly + 8), LEAD["tag"], font=load(SANS_B, 19),
           fill=(255, 255, 255))
    ICONS[LEAD["icon"]](d, lx + lw - 156, ly + 62)
    y = draw_para(d, lx + 16, ly + 52, LEAD["headline"],
                  load(SERIF_B, 33), lw - 200, 40)
    draw_para(d, lx + 16, y + 10, LEAD["body"], load(SANS, 20),
              lw - 200, 27, color=BODY)

    # ---- two rows of two panels, driven by the PANELS list ----
    positions = [(24, 440), (518, 440), (24, 674), (518, 674)]
    for story, (px, py) in zip(PANELS, positions):
        draw_panel(d, px, py, 482, 218, story)

    # ---- also-today strip ----
    ay = 904
    d.rectangle([24, ay, 1000, ay + 74], outline=LINE, width=2)
    d.text((36, ay + 8), "ALSO TODAY", font=load(SANS_B, 17), fill=RED)
    draw_para(d, 36, ay + 32, "  •  ".join(STRIP_ITEMS), load(SANS, 16),
              952, 21, color=BODY)

    # ---- footer ----
    d.text((W // 2, 988),
           "The news of Saturday, 5 December 2026 — in one image.",
           font=load(SERIF, 18), fill=GREY, anchor="ma")

    img.save("entry.png", optimize=True)
    print("saved entry.png")


if __name__ == "__main__":
    main()
