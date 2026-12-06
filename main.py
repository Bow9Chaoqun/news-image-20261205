#!/usr/bin/env python3
"""The World in One Day — Saturday 5 December 2026.

Renders a 1024x1024 newspaper front page summing up the world news of
Saturday 5 December 2026, and writes it to entry.png. With Pillow present
the page is drawn from the bundled subset fonts in fonts/; without Pillow
the bundled entry.png is copied byte for byte, so a standard-library-only
sandbox still writes identical output. Two runs write identical bytes.

Output directory: $MAKEFUN_OUTPUT_DIR when set, else /output when it
exists, else the directory holding this file.
"""

import math
import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
PAGE_W = 1024
PAGE_H = 1024

INK = (24, 26, 34)
PAPER = (247, 243, 234)
NAVY = (16, 32, 64)
RED = (176, 32, 40)
GOLD = (214, 154, 32)
TEAL = (10, 110, 110)
PLUM = (104, 52, 120)
RUST = (190, 84, 24)
GREEN = (28, 110, 64)
GREY = (92, 96, 108)
CARD = (255, 253, 248)
LINE = (205, 198, 182)
SKY = (222, 234, 246)

HEADLINE = {
    "tag": "STRAIT OF HORMUZ",
    "title_lines": ["U.S. jet down over Hormuz", "as Gulf crisis deepens"],
    "body_lines": [
        "A U.S. F-16 crashed near the strait; a drone boat rescued the pilot.",
        "Iran claims five tankers exploded. A Houthi missile was downed.",
    ],
    "chips": ["F-16 DOWN", "PILOT RESCUED", "MISSILE DOWNED"],
}

STORIES = [
    {
        "place": "FUJIAN, CHINA",
        "color": RUST,
        "title": "Tunnel fire kills 26, traps bus",
        "body": "Truck blaze; driver held",
        "big": "26",
        "big_label": "dead",
        "icon": "flame",
    },
    {
        "place": "KYIV, UKRAINE",
        "color": NAVY,
        "title": "Russian strike kills at least 2",
        "body": "Allies urge peace talks",
        "big": "17",
        "big_label": "wounded",
        "icon": "burst",
    },
    {
        "place": "SAROV, RUSSIA",
        "color": PLUM,
        "title": "Blast at nuclear weapons centre",
        "body": "Munitions blast, officials say",
        "big": "5",
        "big_label": "dead",
        "icon": "atom",
    },
    {
        "place": "REKO DIQ, PAKISTAN",
        "color": TEAL,
        "title": "Gunmen seize 30 mine hostages",
        "body": "Separatists seized the site",
        "big": "30",
        "big_label": "hostages",
        "icon": "mountain",
    },
    {
        "place": "BANJUL, THE GAMBIA",
        "color": GREEN,
        "title": "Gambia votes, Barrow seeks 3rd term",
        "body": "Counting under way now",
        "big": "1.15M",
        "big_label": "voters",
        "icon": "drum",
    },
]

TICKER = [
    "MI6 warns on AI, urges China hotline",
    "Waltz named press secretary",
    "OECD: 3.2% world growth in 2026",
    "23 migrants die off Tunisia",
]


def output_path():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        out_dir = "/output" if os.path.isdir("/output") else HERE
    os.makedirs(out_dir, exist_ok=True)
    return os.path.join(out_dir, "entry.png")


def copy_bundled(dest):
    src = os.path.join(HERE, "entry.png")
    if os.path.abspath(src) != os.path.abspath(dest):
        shutil.copyfile(src, dest)


def font(name, size):
    from PIL import ImageFont

    return ImageFont.truetype(os.path.join(HERE, "fonts", name), size)


def text_w(draw, s, fnt):
    box = draw.textbbox((0, 0), s, font=fnt)
    return box[2] - box[0]


def draw_pill(draw, x, y, s, fill, fnt):
    w = text_w(draw, s, fnt) + 28
    draw.rounded_rectangle([x, y, x + w, y + 38], radius=19, fill=fill)
    draw.text((x + 14, y + 6), s, font=fnt, fill=(255, 255, 255))
    return w


def draw_jet(draw, cx, cy, s, color):
    pts = [
        (cx - s, cy + s * 0.35),
        (cx - s * 0.15, cy - s * 0.1),
        (cx + s * 0.55, cy - s * 0.55),
        (cx + s, cy - s * 0.62),
        (cx + s * 0.62, cy - s * 0.05),
        (cx + s * 0.95, cy + s * 0.3),
        (cx + s * 0.35, cy + s * 0.3),
        (cx - s * 0.2, cy + s * 0.55),
    ]
    draw.polygon(pts, fill=color)


def draw_ship(draw, x, y, w, color):
    draw.polygon(
        [(x, y), (x + w, y), (x + w - 16, y + 22), (x + 16, y + 22)], fill=color
    )
    draw.rectangle([x + w * 0.3, y - 18, x + w * 0.55, y], fill=color)
    draw.rectangle([x + w * 0.62, y - 10, x + w * 0.78, y], fill=color)


def draw_flame(draw, cx, cy, s, color):
    draw.polygon(
        [
            (cx, cy - s),
            (cx + s * 0.55, cy - s * 0.1),
            (cx + s * 0.7, cy + s * 0.45),
            (cx + s * 0.3, cy + s),
            (cx - s * 0.3, cy + s),
            (cx - s * 0.7, cy + s * 0.45),
            (cx - s * 0.5, cy - s * 0.15),
        ],
        fill=color,
    )
    draw.ellipse(
        [cx - s * 0.28, cy + s * 0.25, cx + s * 0.28, cy + s * 0.85],
        fill=(255, 205, 90),
    )


def draw_burst(draw, cx, cy, s, color):
    draw.rectangle([cx - s * 0.7, cy - s * 0.2, cx + s * 0.7, cy + s], fill=color)
    for dx, dy in [(-0.5, -0.9), (0.0, -1.1), (0.5, -0.9), (-0.85, -0.45), (0.85, -0.45)]:
        draw.line(
            [cx, cy - s * 0.2, cx + s * dx, cy + s * dy], fill=(230, 120, 40), width=6
        )
    draw.ellipse(
        [cx - 10, cy - s * 0.2 - 10, cx + 10, cy - s * 0.2 + 10], fill=(230, 120, 40)
    )


def draw_atom(draw, cx, cy, s, color):
    draw.ellipse([cx - s, cy - s, cx + s, cy + s], outline=color, width=5)
    draw.ellipse([cx - 9, cy - 9, cx + 9, cy + 9], fill=color)
    for ang in (30, 150, 270):
        a = math.radians(ang)
        ex, ey = cx + math.cos(a) * s, cy + math.sin(a) * s
        draw.ellipse([ex - 7, ey - 7, ex + 7, ey + 7], fill=color)


def draw_mountain(draw, cx, cy, s, color):
    draw.polygon(
        [(cx - s, cy + s), (cx - s * 0.25, cy - s * 0.7), (cx + s * 0.2, cy + s * 0.1)],
        fill=color,
    )
    draw.polygon(
        [(cx - s * 0.1, cy + s), (cx + s * 0.45, cy - s), (cx + s, cy + s)],
        fill=(70, 130, 130),
    )


def draw_drum(draw, cx, cy, s, color):
    draw.rectangle([cx - s * 0.65, cy - s * 0.3, cx + s * 0.65, cy + s], fill=color)
    draw.rectangle(
        [cx - s * 0.65, cy - s * 0.3, cx + s * 0.65, cy - s * 0.05],
        fill=(255, 255, 255),
    )
    draw.ellipse([cx - 12, cy - s - 4, cx + 12, cy - s + 20], fill=GOLD)


ICONS = {
    "flame": draw_flame,
    "burst": draw_burst,
    "atom": draw_atom,
    "mountain": draw_mountain,
    "drum": draw_drum,
}


def render():
    from PIL import Image, ImageDraw

    img = Image.new("RGB", (PAGE_W, PAGE_H), PAPER)
    d = ImageDraw.Draw(img)

    f_mast = font("DejaVuSerif-Bold.ttf", 54)
    f_date = font("DejaVuSans-Bold.ttf", 34)
    f_tag = font("DejaVuSans-Bold.ttf", 25)
    f_head = font("DejaVuSerif-Bold.ttf", 50)
    f_body = font("DejaVuSans.ttf", 28)
    f_chip = font("DejaVuSans-Bold.ttf", 24)
    f_place = font("DejaVuSans-Bold.ttf", 22)
    f_title = font("DejaVuSans-Bold.ttf", 34)
    f_card = font("DejaVuSans.ttf", 24)
    f_big = font("DejaVuSans-Bold.ttf", 54)
    f_biglabel = font("DejaVuSans-Bold.ttf", 20)
    f_big_small = font("DejaVuSans-Bold.ttf", 36)
    f_tick_h = font("DejaVuSans-Bold.ttf", 25)
    f_tick = font("DejaVuSans.ttf", 24)

    # Masthead
    d.rectangle([0, 0, PAGE_W, 118], fill=NAVY)
    d.text((36, 18), "THE WORLD IN ONE DAY", font=f_mast, fill=(255, 255, 255))
    d.text((38, 78), "Saturday 5 December 2026", font=f_date, fill=(255, 214, 120))
    d.rectangle([0, 118, PAGE_W, 126], fill=RED)

    # Headline block
    draw_pill(d, 36, 140, HEADLINE["tag"], RED, f_tag)
    hy = 188
    for line in HEADLINE["title_lines"]:
        d.text((36, hy), line, font=f_head, fill=INK)
        hy += 60
    hy += 4
    for line in HEADLINE["body_lines"]:
        d.text((36, hy), line, font=f_body, fill=(52, 56, 68))
        hy += 37
    hy += 8
    cx = 36
    for chip in HEADLINE["chips"]:
        w = text_w(d, chip, f_chip) + 30
        d.rounded_rectangle([cx, hy, cx + w, hy + 42], radius=10, outline=RED, width=3)
        d.text((cx + 15, hy + 8), chip, font=f_chip, fill=RED)
        cx += w + 18
    # Gulf graphic, top right, clear of the headline text
    gx, gy = 806, 140
    d.rounded_rectangle([gx, gy, 988, gy + 138], radius=14, fill=SKY)
    draw_jet(d, gx + 92, gy + 48, 56, NAVY)
    draw_ship(d, gx + 24, gy + 108, 134, (40, 90, 150))
    d.line([gx + 8, gy + 130, gx + 174, gy + 130], fill=(40, 90, 150), width=4)

    d.line([36, 456, 988, 456], fill=LINE, width=3)

    # Five story rows: big number block, place pill with body beside it,
    # then the title on its own line.
    ry = 468
    row_h = 84
    for story in STORIES:
        d.rounded_rectangle(
            [36, ry, 988, ry + row_h], radius=12, fill=CARD, outline=LINE, width=2
        )
        d.rectangle([36, ry, 48, ry + row_h], fill=story["color"])
        # Number block (smaller face for long figures like 1.15M)
        bf = f_big if len(story["big"]) <= 3 else f_big_small
        bw = text_w(d, story["big"], bf)
        d.text((180 - bw, ry + 8), story["big"], font=bf, fill=story["color"])
        lw = text_w(d, story["big_label"], f_biglabel)
        d.text((176 - lw, ry + 62), story["big_label"], font=f_biglabel, fill=GREY)
        d.line([186, ry + 12, 186, ry + row_h - 12], fill=LINE, width=2)
        # Place pill, body text beside it, title below
        pw = draw_pill(d, 206, ry + 8, story["place"], story["color"], f_place)
        d.text((206 + pw + 16, ry + 13), story["body"], font=f_card, fill=(66, 70, 82))
        d.text((206, ry + 46), story["title"], font=f_title, fill=INK)
        # Icon at the right edge, vertically centred
        ICONS[story["icon"]](d, 948, ry + row_h // 2, 23, story["color"])
        ry += row_h + 5

    # Ticker strip: header plus two rows of two items
    d.rectangle([0, 912, PAGE_W, 1024], fill=NAVY)
    d.text((36, 918), "ALSO TODAY", font=f_tick_h, fill=(255, 214, 120))
    rows = [(TICKER[0], TICKER[1]), (TICKER[2], TICKER[3])]
    ty = 950
    for left, right in rows:
        d.text((36, ty), left, font=f_tick, fill=(255, 255, 255))
        d.text((540, ty), right, font=f_tick, fill=(255, 255, 255))
        ty += 34

    return img


def main():
    dest = output_path()
    try:
        img = render()
    except ImportError:
        copy_bundled(dest)
        return 0
    img.save(dest, format="PNG", compress_level=9)
    bundled = os.path.join(HERE, "entry.png")
    if os.path.abspath(bundled) != os.path.abspath(dest):
        img.save(bundled, format="PNG", compress_level=9)
    return 0


if __name__ == "__main__":
    sys.exit(main())
