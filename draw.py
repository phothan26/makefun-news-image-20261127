#!/usr/bin/env python3
"""Draw THE WORLD — Friday 27 November 2026 in one image.

A 1024x1024 broadsheet front page: one lead panel plus five cards,
all drawn flat with Pillow. No network, no fonts beyond DejaVu.

Stories (all first reported 27 Nov 2026, picked to dodge the day's
most-covered headlines — Kuwait, Gaza, Thanksgiving, Black Friday,
Ukraine, the EU budget, Hormuz, Ebola, New Zealand's hung parliament):
  LEAD  BepiColombo safe in Mercury orbit after a glitch
  1     Africa's coastal cities are sinking (Science Advances)
  2     Kenya cult leader convicted over 123 deaths
  3     Global Canopy Atlas maps the world's forests in 3D
  4     Seoul repatriates six North Korean fishermen
  5     Arsenal part ways with Champions League-winning coach
"""
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (248, 244, 234)
INK = (24, 24, 24)
NAVY = (20, 38, 61)
NAVY_LT = (38, 68, 102)
RED = (178, 58, 44)
GOLD = (198, 152, 58)
SEA = (46, 111, 138)
CREAM = (248, 244, 234)
MUTED = (74, 74, 74)
LINE = (20, 38, 61)

SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(d, text, fnt, max_w):
    """Greedy word wrap returning lines that fit max_w."""
    words = text.split()
    lines, cur = [], ""
    for word in words:
        trial = (cur + " " + word).strip()
        if d.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def text_block(d, x, y, lines, fnt, fill, leading):
    for line in lines:
        d.text((x, y), line, font=fnt, fill=fill)
        y += leading
    return y


def kicker(d, x, y, text, color):
    d.text((x, y), text, font=font(SANS_B, 15), fill=color)
    return y + 22


def headline(d, x, y, text, fnt, max_w, fill, leading):
    return text_block(d, x, y, wrap(d, text, fnt, max_w), fnt, fill, leading)


def body(d, x, y, text, max_w, fill=INK, size=17):
    f = font(SANS, size)
    return text_block(d, x, y, wrap(d, text, f, max_w), f, fill, size + 5)


def card(d, x, y, w, h, edge=LINE, fill=PAPER):
    d.rectangle([x, y, x + w - 1, y + h - 1], fill=fill, outline=edge, width=2)


def illu_mercury(d, x, y, w, h):
    # Dark sky, cratered Mercury, the stacked probe on its orbit.
    d.rectangle([x, y, x + w - 1, y + h - 1], fill=(14, 26, 42))
    for sx, sy in ((30, 18), (70, 60), (200, 26), (240, 80), (120, 12), (180, 110)):
        d.ellipse([x + sx - 2, y + sy - 2, x + sx + 2, y + sy + 2], fill=(220, 220, 200))
    cx, cy = x + w // 2 - 30, y + h // 2 + 22
    d.ellipse([cx - 118, cy - 30, cx + 118, cy + 30], outline=(120, 170, 190), width=2)
    # Mercury disc with craters.
    d.ellipse([cx - 52, cy - 52, cx + 52, cy + 52], fill=(168, 152, 132))
    for px, py, pr in ((-28, -18, 9), (14, -26, 7), (26, 12, 11), (-8, 22, 8), (2, 2, 5)):
        d.ellipse([cx + px - pr, cy + py - pr, cx + px + pr, cy + py + pr],
                  outline=(120, 106, 88), width=2)
    # The probe: gold body, two solar panels, on the orbit line.
    px, py = cx + 96, cy - 34
    d.rectangle([px - 8, py - 6, px + 8, py + 6], fill=GOLD, outline=(240, 220, 140), width=1)
    d.rectangle([px - 34, py - 4, px - 10, py + 4], fill=(70, 110, 160))
    d.rectangle([px + 10, py - 4, px + 34, py + 4], fill=(70, 110, 160))
    d.line([px, py + 6, px, py + 14], fill=GOLD, width=2)


def illu_sinking(d, x, y, w, h):
    # A skyline tilting into rising water.
    d.rectangle([x, y, x + w - 1, y + h - 1], fill=(214, 228, 232))
    d.rectangle([x, y + h - 34, x + w - 1, y + h - 1], fill=SEA)
    for bx, bw, bh, tilt in ((16, 34, 30, -6), (58, 26, 38, 4), (92, 40, 26, -3), (140, 30, 36, 6), (178, 36, 28, -5), (222, 28, 38, 3)):
        top = y + h - 34 - bh
        d.polygon([(x + bx, y + h - 34), (x + bx + tilt, top),
                   (x + bx + bw + tilt, top), (x + bx + bw, y + h - 34)],
                  fill=(90, 110, 130), outline=INK)
    d.line([x + 8, y + h - 52, x + w - 8, y + h - 52], fill=SEA, width=3)
    d.line([x + 30, y + h - 62, x + 90, y + h - 62], fill=SEA, width=2)
    d.line([x + 150, y + h - 58, x + 220, y + h - 58], fill=SEA, width=2)


def illu_gavel(d, x, y, w, h):
    # Scales of justice over a court bench.
    d.rectangle([x, y, x + w - 1, y + h - 1], fill=(232, 226, 208))
    cx = x + w // 2
    d.line([cx, y + 12, cx, y + h - 22], fill=INK, width=4)
    d.line([cx - 52, y + 22, cx + 52, y + 22], fill=INK, width=4)
    for sgn in (-1, 1):
        ex = cx + sgn * 52
        d.line([ex, y + 22, ex, y + 40], fill=INK, width=2)
        d.polygon([(ex - 20, y + 40), (ex + 20, y + 40), (ex, y + 58)], fill=RED)
    d.rectangle([cx - 34, y + h - 22, cx + 34, y + h - 12], fill=INK)


def illu_canopy(d, x, y, w, h):
    # Layered tree canopy with LiDAR beams and height bars.
    d.rectangle([x, y, x + w - 1, y + h - 1], fill=(226, 238, 226))
    for tx, th, col in ((20, 30, (46, 110, 60)), (70, 40, (34, 92, 52)),
                        (120, 34, (60, 128, 70)), (170, 44, (34, 92, 52)),
                        (220, 36, (46, 110, 60))):
        d.ellipse([x + tx, y + h - 30 - th, x + tx + 44, y + h - 14], fill=col)
        d.rectangle([x + tx + 19, y + h - 26, x + tx + 25, y + h - 10], fill=(90, 64, 40))
    for bx in (40, 110, 180, 240):
        d.line([x + bx, y + 6, x + bx + 26, y + h - 34], fill=GOLD, width=2)
    d.rectangle([x + w - 34, y + 8, x + w - 26, y + h - 30], fill=NAVY_LT)
    d.rectangle([x + w - 22, y + 22, x + w - 14, y + h - 30], fill=SEA)


def illu_boat(d, x, y, w, h):
    # A small fishing boat crossing a dashed sea border.
    d.rectangle([x, y, x + w - 1, y + h - 1], fill=(216, 232, 238))
    mid = x + w // 2
    for yy in range(y + 8, y + h - 8, 14):
        d.line([mid, yy, mid, yy + 7], fill=RED, width=3)
    for wy in (y + h - 46, y + h - 30, y + h - 16):
        d.line([x + 10, wy, x + w - 10, wy], fill=SEA, width=3)
    bx, by = x + 60, y + h - 78
    d.polygon([(bx, by + 16), (bx + 110, by + 16), (bx + 96, by + 34), (bx + 14, by + 34)],
              fill=(120, 72, 44), outline=INK)
    d.line([bx + 55, by + 16, bx + 55, by - 18], fill=INK, width=3)
    d.polygon([(bx + 55, by - 18), (bx + 55, by + 12), (bx + 88, by + 12)], fill=CREAM, outline=INK)


def illu_pitch(d, x, y, w, h):
    # A football pitch with a ball and a red card.
    d.rectangle([x, y, x + w - 1, y + h - 1], fill=(52, 122, 74))
    d.rectangle([x, y, x + w - 1, y + h - 1], outline=CREAM, width=2)
    d.line([x + w // 2, y, x + w // 2, y + h - 1], fill=CREAM, width=2)
    d.ellipse([x + w // 2 - 34, y + h // 2 - 34, x + w // 2 + 34, y + h // 2 + 34],
              outline=CREAM, width=2)
    bx, by = x + 74, y + h // 2
    d.ellipse([bx - 15, by - 15, bx + 15, by + 15], fill=CREAM, outline=INK, width=2)
    d.ellipse([bx - 4, by - 4, bx + 4, by + 4], fill=INK)
    rx, ry = x + w - 84, y + 12
    d.rectangle([rx, ry, rx + 34, ry + 48], fill=RED, outline=(120, 20, 10), width=2)


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # Masthead band.
    d.rectangle([0, 0, W - 1, 95], fill=NAVY)
    d.text((24, 14), "THE WORLD", font=font(SERIF_B, 58), fill=CREAM)
    d.text((24, 76), "SIX STORIES · ONE DAY", font=font(SANS_B, 13), fill=(200, 216, 228))
    date = "FRIDAY 27 NOVEMBER 2026"
    df = font(SANS_B, 22)
    d.text((W - 24 - d.textlength(date, font=df), 22), date, font=df, fill=CREAM)
    d.line([W - 24 - d.textlength(date, font=df), 62, W - 24, 62],
           fill=(200, 216, 228), width=2)

    # ---- Lead panel: BepiColombo ----
    lx, ly, lw, lh = 24, 108, 976, 280
    d.rectangle([lx, ly, lx + lw - 1, ly + lh - 1], fill=NAVY, outline=NAVY, width=2)
    tx = lx + 20
    kicker(d, tx, ly + 14, "SPACE · MERCURY", GOLD)
    y = headline(d, tx, ly + 40, "BEPICOLOMBO SURVIVES ITS MERCURY ARRIVAL",
                 font(SERIF_B, 40), 620, CREAM, 46)
    y = body(d, tx, y + 6, "ESA confirms the probe is safe in orbit after a software glitch cut its thruster burn short.",
             620, fill=CREAM, size=19)
    body(d, tx, y + 2, "28 of 37 minutes burned; a wider orbit than planned — science starts April 2027.",
         620, fill=(214, 226, 236), size=19)
    illu_mercury(d, lx + 680, ly + 40, 276, 200)

    # ---- Row 2: three cards ----
    ry, rh = 400, 236
    cards2 = [
        (24, 317, "AFRICA · CLIMATE", "AFRICAN CITIES ARE SINKING",
         "Lagos sinks 5mm a year.",
         "7m people at flood risk by 2050.", illu_sinking, NAVY_LT),
        (353, 317, "AFRICA · JUSTICE", "CULT LEADER GUILTY: 123 DEATHS",
         "Mombasa convicts Paul Mackenzie.",
         "123 followers fasted to death.", illu_gavel, NAVY_LT),
        (682, 318, "ENVIRONMENT · SCIENCE", "THE WORLD'S FORESTS IN 3D",
         "3,458 laser surveys, 56 countries.",
         "Largest 3D forest map ever.", illu_canopy, NAVY_LT),
    ]
    for x, w, kick, head, l1, l2, illu, kcol in cards2:
        card(d, x, ry, w, rh)
        kicker(d, x + 14, ry + 10, kick, kcol)
        y = headline(d, x + 14, ry + 34, head, font(SERIF_B, 23), w - 28, INK, 27)
        y = body(d, x + 14, y + 4, l1, w - 28, size=15)
        body(d, x + 14, y + 2, l2, w - 28, size=15)
        illu(d, x + 14, ry + rh - 92, w - 28, 78)

    # ---- Row 3: two wide cards ----
    ry3, rh3 = 648, 328
    cards3 = [
        (24, 482, "ASIA · DIPLOMACY", "SIX FISHERMEN SAIL HOME; ONE STAYS",
         "Seoul repatriates six North Koreans found adrift near Ulleung Island.",
         "Boat crossed the sea border at 08:33; the seventh chose to defect.", illu_boat),
        (518, 482, "SPORT · FOOTBALL", "ARSENAL PART WITH CHAMPIONS LEAGUE WINNER",
         "Renée Slegers leaves by mutual consent after a poor start to the season.",
         "18 months after lifting the trophy; sixth in the WSL, 12 points off top.", illu_pitch),
    ]
    for x, w, kick, head, l1, l2, illu in cards3:
        card(d, x, ry3, w, rh3)
        kicker(d, x + 16, ry3 + 12, kick, NAVY_LT)
        y = headline(d, x + 16, ry3 + 38, head, font(SERIF_B, 30), w - 32, INK, 35)
        y = body(d, x + 16, y + 6, l1, w - 32, size=17)
        body(d, x + 16, y + 2, l2, w - 32, size=17)
        illu(d, x + 16, ry3 + rh3 - 96, w - 32, 80)

    # Footer.
    d.text((24, 990), "Drawn in code · The World in one image",
           font=font(SANS, 13), fill=MUTED)
    src = "Sources: ESA · Science Advances · Reuters · AP · Nature Ecol. Evol. · BBC"
    d.text((W - 24 - d.textlength(src, font=font(SANS, 13)), 990), src,
           font=font(SANS, 13), fill=MUTED)

    img.save("entry.png", optimize=True)
    print("saved entry.png", img.size)


if __name__ == "__main__":
    main()
