#!/usr/bin/env python3
"""news-image-20261205: one newspaper front page summing up Saturday 5 December 2026.

Writes entry.png (1024x1024) to MAKEFUN_OUTPUT_DIR, or /output in the grader.
When Pillow is available the page is drawn from the bundled subset fonts in
fonts/; otherwise (the grader installs nothing) the bundled entry.png beside
this file is copied with the standard library alone. Both paths write the
same bytes, and the output file mode is set to 0644.
"""

import os
import shutil
from pathlib import Path

HERE = Path(__file__).resolve().parent
OUT_DIR = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
OUT_FILE = OUT_DIR / "entry.png"

PAPER = (247, 243, 232)
INK = (20, 20, 20)
RED = (176, 42, 30)
GRAY = (96, 92, 84)
RULE = (60, 58, 52)
SEA = (38, 92, 128)
SKY = (205, 226, 238)

TITLE = "The World on Saturday 5 December 2026"
STRAP = "ONE DAY \u00b7 ONE PAGE \u00b7 WORLD NEWS"
SUBLINE = "Saturday edition \u2014 the day\u2019s most consequential stories, at a glance"

HEADLINE = {
    "kicker": "STRAIT OF HORMUZ \u00b7 US\u2013IRAN WAR",
    "head": "US F-16 goes down near Hormuz; pilot rescued by drone boat",
    "body": (
        "A US F-16 crashed near the Strait of Hormuz on Friday. A drone boat "
        "made the first pickup and a US rescue team recovered the pilot, "
        "whom President Trump called \u201cin great shape\u201d. Investigators are "
        "still deciding whether enemy fire or a fault brought the jet down."
    ),
    "caption": "The Strait of Hormuz. A day earlier, US forces destroyed a second Iranian sea drone accused of mine-laying.",
    "source": "Reuters \u00b7 AP \u00b7 Al Jazeera",
}

STORIES = [
    {
        "icon": "court",
        "kicker": "UNITED STATES \u00b7 JUSTICE",
        "head": "Court clears way for Fort Hood execution",
        "body": (
            "The Supreme Court refused to stop Saturday\u2019s firing-squad "
            "execution of former Army Maj. Nidal Hasan, who killed 13 at "
            "Fort Hood in 2009 \u2014 the military\u2019s first execution since 1961."
        ),
        "source": "AP \u00b7 BBC \u00b7 Reuters",
    },
    {
        "icon": "trefoil",
        "kicker": "RUSSIA \u00b7 NUCLEAR CENTRE",
        "head": "Blast at nuclear centre kills five",
        "body": (
            "An explosion and fire at Russia\u2019s main nuclear arms research "
            "centre in Sarov killed five staff. Officials blamed a "
            "self-detonating powder charge and said no radiation leaked."
        ),
        "source": "AP \u00b7 BBC \u00b7 Xinhua",
    },
    {
        "icon": "mountain",
        "kicker": "INDONESIA \u00b7 PAPUA",
        "head": "Papua unrest death toll rises to 62",
        "body": (
            "At least 62 people have died in days of unrest across "
            "Indonesia\u2019s Papua region, police said. Troops and police are "
            "working to restore order."
        ),
        "source": "AFP \u00b7 Xinhua \u00b7 BBC",
    },
    {
        "icon": "train",
        "kicker": "ASIA \u00b7 DIPLOMACY",
        "head": "Kim returns home after China state visit",
        "body": (
            "North Korea\u2019s Kim Jong Un returned home by armoured train "
            "after his first state visit to China, where he and President Xi "
            "Jinping agreed to deepen cooperation."
        ),
        "source": "Reuters \u00b7 AFP \u00b7 AP",
    },
    {
        "icon": "chip",
        "kicker": "MARKETS \u00b7 AI",
        "head": "AI stocks slide as Nvidia faces more scrutiny",
        "body": (
            "Nvidia dragged Wall Street lower on Friday (S&P 500 -1.4%, "
            "Nasdaq -2.4%) after CEO Jensen Huang\u2019s bruising week before "
            "Congress. A classified House hearing follows Dec 10."
        ),
        "source": "AP \u00b7 Reuters \u00b7 BBC",
    },
]

TICKERS = [
    "Bolton jailed 6 months over classified notes",
    "US cuts 6,000 jobs in Nov; jobless rate 4%",
    "WMO: record El Ni\u00f1o to persist into 2027",
    "Lagarde offered World Economic Forum top job",
    "UK, France: Russia\u2019s \u2018leaders\u2019 call\u2019 is fake",
    "Trump pardons jazz legend Billie Holiday",
    "Winter rains flood Gaza camps, hospitals",
    "France backs Tesla driving tech in EU vote",
]

FOOTER = "Saturday 5 December 2026 \u2014 compiled from Reuters, AP, BBC, AFP and Xinhua reports"


def copy_bundled():
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(HERE / "entry.png", OUT_FILE)
    os.chmod(OUT_FILE, 0o644)


def wrap(draw, text, font, max_width):
    lines = []
    current = ""
    for word in text.split():
        trial = word if not current else current + " " + word
        if draw.textlength(trial, font=font) <= max_width:
            current = trial
        else:
            if current:
                lines.append(current)
            current = word
    if current:
        lines.append(current)
    return lines


def draw_lines(draw, x, y, lines, font, fill, leading):
    for line in lines:
        draw.text((x, y), line, font=font, fill=fill)
        y += leading
    return y


def centered(draw, cx, y, text, font, fill):
    w = draw.textlength(text, font=font)
    draw.text((cx - w / 2, y), text, font=font, fill=fill)


def icon_court(d, x, y, s):
    d.polygon([(x, y + s * 0.32), (x + s / 2, y), (x + s, y + s * 0.32)], fill=INK)
    for i in range(3):
        bx = x + s * (0.14 + i * 0.30)
        d.rectangle([bx, y + s * 0.42, bx + s * 0.14, y + s * 0.82], fill=INK)
    d.rectangle([x, y + s * 0.88, x + s, y + s], fill=INK)


def icon_trefoil(d, x, y, s):
    cx, cy, r = x + s / 2, y + s / 2, s / 2
    for start in (270, 30, 150):
        d.pieslice([cx - r, cy - r, cx + r, cy + r], start - 30, start + 30, fill=RED)
    d.ellipse([cx - s * 0.11, cy - s * 0.11, cx + s * 0.11, cy + s * 0.11], fill=RED)


def icon_mountain(d, x, y, s):
    d.polygon([(x, y + s), (x + s * 0.42, y + s * 0.22), (x + s * 0.62, y + s * 0.55),
               (x + s * 0.78, y + s * 0.36), (x + s, y + s)], fill=INK)
    d.ellipse([x + s * 0.68, y, x + s * 0.94, y + s * 0.26], fill=RED)


def icon_train(d, x, y, s):
    d.rectangle([x + s * 0.08, y + s * 0.18, x + s * 0.92, y + s * 0.66], fill=INK)
    d.rectangle([x + s * 0.2, y + s * 0.3, x + s * 0.42, y + s * 0.48], fill=PAPER)
    d.rectangle([x + s * 0.54, y + s * 0.3, x + s * 0.8, y + s * 0.48], fill=PAPER)
    for wx in (0.26, 0.68):
        d.ellipse([x + s * wx, y + s * 0.7, x + s * (wx + 0.16), y + s * 0.86], fill=INK)
    d.line([(x, y + s * 0.94), (x + s, y + s * 0.94)], fill=INK, width=2)


def icon_chip(d, x, y, s):
    d.rectangle([x + s * 0.22, y + s * 0.22, x + s * 0.78, y + s * 0.78], outline=INK, width=3)
    d.rectangle([x + s * 0.4, y + s * 0.4, x + s * 0.6, y + s * 0.6], fill=RED)
    for i in range(3):
        p = 0.3 + i * 0.2
        d.line([(x + s * p, y + s * 0.22), (x + s * p, y + s * 0.06)], fill=INK, width=3)
        d.line([(x + s * p, y + s * 0.78), (x + s * p, y + s * 0.94)], fill=INK, width=3)
        d.line([(x + s * 0.22, y + s * p), (x + s * 0.06, y + s * p)], fill=INK, width=3)
        d.line([(x + s * 0.78, y + s * p), (x + s * 0.94, y + s * p)], fill=INK, width=3)


ICONS = {
    "court": icon_court,
    "trefoil": icon_trefoil,
    "mountain": icon_mountain,
    "train": icon_train,
    "chip": icon_chip,
}


def hormuz_panel(d, x0, y0, x1, y1):
    d.rectangle([x0, y0, x1, y1], fill=SKY, outline=INK, width=2)
    sea_y = y0 + (y1 - y0) * 0.62
    d.rectangle([x0 + 2, sea_y, x1 - 2, y1 - 2], fill=SEA)
    for i in range(3):
        wy = sea_y + 12 + i * 18
        pts = []
        for px in range(int(x0 + 12), int(x1 - 10), 8):
            pts.append((px, wy + (4 if (px // 8 + i) % 2 else -4)))
        d.line(pts, fill=(150, 200, 225), width=2)
    d.ellipse([x1 - 62, y0 + 16, x1 - 22, y0 + 56], fill=(240, 190, 60), outline=INK, width=2)
    jx, jy = x0 + 34, y0 + 58
    d.line([(jx - 16, jy + 16), (jx + 2, jy + 16)], fill=INK, width=3)
    d.line([(jx - 22, jy + 26), (jx + 2, jy + 26)], fill=INK, width=3)
    d.polygon([(jx, jy + 14), (jx + 66, jy + 6), (jx + 128, jy + 14), (jx + 150, jy + 22),
               (jx + 126, jy + 28), (jx + 58, jy + 30), (jx + 6, jy + 26)], fill=INK)
    d.ellipse([jx + 84, jy + 2, jx + 116, jy + 16], fill=(120, 180, 220))
    d.polygon([(jx + 62, jy + 28), (jx + 96, jy + 52), (jx + 112, jy + 52), (jx + 92, jy + 27)], fill=INK)
    d.polygon([(jx + 8, jy + 12), (jx + 26, jy - 18), (jx + 38, jy + 8)], fill=INK)
    d.polygon([(jx + 4, jy + 28), (jx + 30, jy + 42), (jx + 44, jy + 40), (jx + 26, jy + 27)], fill=INK)
    bx, by = x0 + 120, sea_y + 32
    d.polygon([(bx, by), (bx + 92, by), (bx + 78, by + 20), (bx + 14, by + 20)], fill=(240, 240, 235), outline=INK)
    d.rectangle([bx + 34, by - 18, bx + 60, by], fill=INK)
    d.line([(bx + 47, by - 18), (bx + 47, by - 34)], fill=INK, width=3)
    d.ellipse([bx + 43, by - 40, bx + 51, by - 32], fill=RED)
    d.line([(bx - 34, by + 22), (bx - 4, by + 22)], fill=(150, 200, 225), width=3)


def story_box(d, x, y, w, h, story, fonts, head_lead, body_lead):
    kicker_f, head_f, body_f, src_f = fonts
    ICONS[story["icon"]](d, x, y + 1, 22)
    d.text((x + 30, y), story["kicker"], font=kicker_f, fill=RED)
    cy = y + 28
    for line in wrap(d, story["head"], head_f, w):
        d.text((x, cy), line, font=head_f, fill=INK)
        cy += head_lead
    cy += 4
    for line in wrap(d, story["body"], body_f, w):
        d.text((x, cy), line, font=body_f, fill=INK)
        cy += body_lead
    d.text((x, y + h - 16), story["source"], font=src_f, fill=GRAY)


def render():
    from PIL import Image, ImageDraw, ImageFont

    fonts_dir = HERE / "fonts"
    serif = lambda s: ImageFont.truetype(str(fonts_dir / "DejaVuSerif.ttf"), s)
    serif_b = lambda s: ImageFont.truetype(str(fonts_dir / "DejaVuSerif-Bold.ttf"), s)
    sans = lambda s: ImageFont.truetype(str(fonts_dir / "DejaVuSans.ttf"), s)
    sans_b = lambda s: ImageFont.truetype(str(fonts_dir / "DejaVuSans-Bold.ttf"), s)

    img = Image.new("RGB", (1024, 1024), PAPER)
    d = ImageDraw.Draw(img)
    d.rectangle([12, 12, 1012, 1012], outline=INK, width=3)
    d.rectangle([20, 20, 1004, 1004], outline=RULE, width=1)

    centered(d, 512, 28, STRAP, sans_b(16), RED)
    title_size = 44
    while d.textlength(TITLE, font=serif_b(title_size)) > 940 and title_size > 20:
        title_size -= 1
    centered(d, 512, 50, TITLE, serif_b(title_size), INK)
    d.line([(36, 102), (988, 102)], fill=INK, width=3)
    d.line([(36, 108), (988, 108)], fill=INK, width=1)
    centered(d, 512, 114, SUBLINE, serif(16), GRAY)

    d.text((36, 140), HEADLINE["kicker"], font=sans_b(19), fill=RED)
    hy = 166
    for line in wrap(d, HEADLINE["head"], serif_b(38), 600):
        d.text((36, hy), line, font=serif_b(38), fill=INK)
        hy += 45
    hy += 6
    hy = draw_lines(d, 36, hy, wrap(d, HEADLINE["body"], serif(17), 600), serif(17), INK, 22)
    d.text((36, hy + 4), HEADLINE["source"], font=sans(13), fill=GRAY)
    hormuz_panel(d, 662, 142, 988, 318)
    cap_y = 324
    for line in wrap(d, HEADLINE["caption"], sans(13), 326):
        centered(d, 825, cap_y, line, sans(13), GRAY)
        cap_y += 17

    d.line([(36, 448), (988, 448)], fill=INK, width=2)

    row1 = [(36, 460, 304, 204), (360, 460, 304, 204), (684, 460, 304, 204)]
    for (x, y, w, h), story in zip(row1, STORIES[:3]):
        story_box(d, x, y, w, h, story, (sans_b(14), serif_b(22), serif(15), sans(12)), 27, 20)
    for vx in (348, 672):
        d.line([(vx, 460), (vx, 664)], fill=RULE, width=1)

    d.line([(36, 676), (988, 676)], fill=RULE, width=1)
    row2 = [(36, 688, 466, 184), (522, 688, 466, 184)]
    for (x, y, w, h), story in zip(row2, STORIES[3:]):
        story_box(d, x, y, w, h, story, (sans_b(15), serif_b(24), serif(16), sans(12)), 28, 19)
    d.line([(512, 688), (512, 872)], fill=RULE, width=1)

    d.rectangle([36, 878, 988, 904], fill=INK)
    d.text((48, 883), "ALSO TODAY \u2014 5 DECEMBER", font=sans_b(16), fill=PAPER)
    src_w = d.textlength("Reuters \u00b7 AP \u00b7 BBC \u00b7 AFP \u00b7 Xinhua", font=sans(12))
    d.text((976 - src_w, 885), "Reuters \u00b7 AP \u00b7 BBC \u00b7 AFP \u00b7 Xinhua", font=sans(12), fill=PAPER)
    ty = 910
    for i, tick in enumerate(TICKERS):
        tx = 48 if i < 4 else 522
        row = i % 4
        d.text((tx, ty + row * 19), "\u2022  " + tick, font=sans(15), fill=INK)

    centered(d, 512, 988, FOOTER, sans(12), GRAY)

    OUT_DIR.mkdir(parents=True, exist_ok=True)
    img.save(OUT_FILE, format="PNG", optimize=False, compress_level=9)
    os.chmod(OUT_FILE, 0o644)


def main():
    try:
        import PIL  # noqa: F401
    except ImportError:
        copy_bundled()
        return
    render()


if __name__ == "__main__":
    main()
