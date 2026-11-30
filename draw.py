#!/usr/bin/env python3
"""Render the news-29 front page (1024x1024) for entry b26, cards-before-hero."""
from PIL import Image, ImageDraw, ImageFont
import os

W, H = 1024, 1024
NAVY = (16, 34, 64)
NAVY2 = (24, 52, 96)
CREAM = (250, 246, 236)
PAPER = (255, 253, 247)
INK = (18, 18, 18)
GREY = (90, 90, 90)
RED = (200, 38, 38)
TEAL = (14, 120, 110)
AMBER = (176, 118, 8)
GREEN = (34, 130, 70)
BLUE = (30, 90, 180)
LINE = (180, 172, 158)

def font(size, bold=False, serif=False):
    names = []
    if serif:
        names = ["DejaVuSerif-Bold.ttf", "DejaVuSerif.ttf"] if bold else ["DejaVuSerif.ttf", "DejaVuSerif-Bold.ttf"]
    elif bold:
        names = ["DejaVuSans-Bold.ttf", "DejaVuSans.ttf"]
    else:
        names = ["DejaVuSans.ttf", "DejaVuSans-Bold.ttf"]
    for n in names:
        for base in ("/usr/share/fonts/truetype/dejavu/", "/usr/share/fonts/"):
            p = os.path.join(base, n)
            if os.path.exists(p):
                try:
                    return ImageFont.truetype(p, size)
                except Exception:
                    pass
    return ImageFont.load_default()

def wrap(d, text, f, maxw):
    words = text.split()
    lines, cur = [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if d.textlength(t, font=f) <= maxw:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines

def txt(d, x, y, s, f, fill=INK):
    d.text((x, y), s, font=f, fill=fill)

def para(d, x, y, text, f, maxw, lh, fill=INK):
    yy = y
    for ln in wrap(d, text, f, maxw):
        d.text((x, yy), ln, font=f, fill=fill)
        yy += lh
    return yy

def badge(d, x, y, label, color):
    f = font(8, True)
    w = int(d.textlength(label, font=f)) + 10
    d.rounded_rectangle([x, y, x + w, y + 14], radius=2, fill=color)
    d.text((x + 5, y + 2), label, font=f, fill=(255, 255, 255))
    return w

BADGE_COL = {"OFFICIAL": NAVY2, "CONFIRMED": TEAL, "REPORTED": AMBER, "CLAIM": RED}

CARDS = [
    (2, "MIDDLE EAST · Strait of Hormuz", "CONFLICT", "CLAIM",
     "Iran's Guards say 3 tankers hit mines in Hormuz",
     "Not verified: US says main lanes are clear. Sun 29 Nov.",
     "Tasnim · Al Jazeera · CENTCOM", "3 TANKERS, IRAN SAYS"),
    (3, "EASTERN EUROPE · Kyiv", "DIPLOMACY", "CONFIRMED",
     "Zelensky offers a ceasefire on the current front line",
     "\u201cA very careful compromise,\u201d he says. About 08:00 UTC report.",
     "Al Jazeera · Kyiv Post", "CEASEFIRE OFFER"),
    (4, "ASIA-PACIFIC · Inner Mongolia", "SPACE", "OFFICIAL",
     "Shenzhou-23 lands with Pakistan's first astronaut",
     "189 days in orbit for two of the three crew. 21:21 UTC landing.",
     "Xinhua · CMSA · RTHK", "LANDED 21:21 UTC"),
    (5, "EUROPE · Bern", "REFERENDUM", "OFFICIAL",
     "Swiss voters ease limits on arms exports",
     "54.3% yes in the national referendum. 11:00 UTC polls close.",
     "swissinfo · AFP", "54.3% YES"),
    (6, "MIDDLE EAST · Jerusalem", "SECURITY", "OFFICIAL",
     "Israel backs pilot deployment of Gaza stabilisation force",
     "Its task: disarm Hamas. Ben-Gvir votes no. Sun 29 Nov.",
     "France 24 · CNBC · Arab News", "PILOT APPROVED"),
    (7, "SOUTH ASIA · Kohlu, Pakistan", "ATTACK", "CONFIRMED",
     "Gunmen kill 11 coal miners in Balochistan",
     "11 dead, taken from two trucks, police say. Sun 29 Nov.",
     "Reuters · Dawn · Arab News", "11 MINERS KILLED"),
    (8, "AFRICA · West Kordofan, Sudan", "CONFLICT", "REPORTED",
     "Drone strikes kill 14 civilians in Sudan",
     "14 dead: 8 in a car, 6 in a restaurant. Sun 29 Nov.",
     "AFP · Sudan Tribune", "14 KILLED"),
    (9, "EUROPE · Crete, Greece", "MIGRATION", "OFFICIAL",
     "Crete sees 2,027 migrant arrivals in one day",
     "2,027 in 24 h, most this year, minister says. Sun 29 Nov.",
     "Kathimerini · AA · Greek Herald", "2,027 ARRIVALS"),
    (10, "SOUTH ASIA · Shariatpur, Bangladesh", "UNREST", "CONFIRMED",
     "Lockdown clashes kill 2 in Bangladesh",
     "2 dead as Awami League lockdown begins. Sun 29 Nov.",
     "Dhaka Tribune · TBS · ANI", "2 KILLED"),
    (11, "EUROPE · Bologna, Italy", "SPORT", "OFFICIAL",
     "Italy beat Spain to win a 4th straight Davis Cup",
     "Italy 2-1 Spain, their 4th title in a row. About 22:00 UTC title won.",
     "ITF · Tennis Majors", "ITALY 2-1 SPAIN"),
    (12, "LATIN AMERICA · Quito, Ecuador", "ELECTION", "CONFIRMED",
     "Ecuador votes early for mayors; Quito mayor Mu\u00f1oz leads",
     "39.9% for Mu\u00f1oz; 79% of tallies counted. 22:00 UTC polls close.",
     "Primicias · Vistazo · Extra", "PARTIAL COUNT"),
    (13, "NORTH AMERICA · Cape Canaveral, USA", "SPACE", "OFFICIAL",
     "SpaceX launches Cygnus XL cargo ship to the ISS",
     "About 11,000 lb of cargo; due at ISS 1 Dec. 15:47 UTC launch.",
     "NASA · SpaceX · Space.com", "LAUNCHED 15:47 UTC"),
]

BRIEFS = [
    (14, "Kyiv: 101 of 140 Russian drones downed", "Air Force"),
    (15, "Ukraine: Russian strikes kill at least 3", "AP"),
    (16, "Moscow: says it downed 1,017 drones — CLAIM", "MoD"),
    (17, "Russia: drones hit a rubber factory", "Kyiv Independent"),
    (18, "Albania: second day of street clashes", "Euronews"),
    (19, "Moldova: Gagauzia elects a governor", "Moldova 1"),
    (20, "Vatican: Pope Leo XIV opens Advent", "Vatican News"),
    (21, "Football: Arsenal 2-2 Man City", "Premier League"),
    (22, "Rugby: France beat South Africa 40-34", "AP"),
    (23, "MotoGP: Fernandez wins in Valencia", "MotoGP"),
    (24, "Chess: Sindarov leads Gukesh 3-2 in Geneva", "FIDE"),
    (25, "Israel: Netanyahu-Eisenkot talks fail", "Reuters"),
    (26, "Riyadh: says it downed 3 missiles — CLAIM", "Coalition"),
    (27, "Pakistan: to send troops to Saudi Arabia", "AP"),
    (28, "Gulf: US says it hit Iran mine boat — CLAIM", "CENTCOM"),
    (29, "Iran: says US drone hit a fishing boat — CLAIM", "Xinhua"),
    (30, "Jordan: church attack toll rises to 10", "Petra"),
    (31, "OPEC+: puts off 2027 quotas until June", "OPEC"),
    (32, "Formula 1: Antonelli wins Qatar Grand Prix", "F1"),
    (33, "Kazakhstan: council elections, 58.6% turnout", "CEC"),
    (34, "Libya: recalls its ambassador to Ukraine", "AA"),
    (35, "Algeria: FLN leads local election results", "ANIE"),
    (36, "DR Congo: Ebola deaths pass 6,000", "AFP"),
    (37, "Karachi: building collapse toll rises to 16", "Dawn"),
    (38, "India: highway crash kills 13 pilgrims", "Police"),
    (39, "Seoul: Kim-Xi summit not confirmed", "Korea Times"),
    (40, "China: rocket puts 4 satellites in orbit", "Xinhua"),
    (41, "Cricket: NZ lead India by 243 runs", "Cricinfo"),
    (42, "United States: storms delay over 5,000 flights", "AP"),
    (43, "Skiing: Shiffrin's 100th slalom podium", "AP"),
]

PILLS = [("Europe", 11), ("Middle East", 9), ("Eastern Europe", 5), ("South Asia", 4),
         ("Africa", 4), ("North America", 3), ("East Asia", 2), ("Asia-Pacific", 1),
         ("Latin America", 1), ("Central Asia", 1), ("Global", 1), ("Oceania", 1)]
KPI = [("186", "SEATS · SPAIN RIGHT"), ("3", "TANKERS · HORMUZ"),
       ("1,246", "DRONES CLAIMED"), ("2,027", "ARRIVALS · CRETE"),
       ("54.3%", "SWISS YES VOTE"), ("6,000", "EBOLA DEATHS")]
UTC = [("08:00", "Zelensky ceasefire offer"), ("11:00", "Swiss polls shut"),
       ("15:47", "Cygnus launch"), ("19:00", "Spain polls shut"),
       ("21:21", "Shenzhou lands"), ("22:00", "Italy win · Ecuador polls shut")]

def scene(d, n, x, y, w, h):
    """Small drawn scene for card n inside box (x,y,w,h). Distinct sky + shapes."""
    skies = {2: (170, 205, 225), 3: (190, 210, 235), 4: (20, 30, 60), 5: (200, 220, 235),
             6: (225, 205, 170), 7: (215, 195, 160), 8: (235, 215, 170), 9: (150, 195, 225),
             10: (210, 190, 175), 11: (200, 225, 200), 12: (220, 210, 185), 13: (25, 35, 70)}
    d.rectangle([x, y, x + w, y + h], fill=skies[n])
    cx, cy = x + w // 2, y + h // 2
    if n == 2:  # tanker + mines in strait
        d.rectangle([x, y + h - 14, x + w, y + h], fill=(40, 90, 130))
        d.rectangle([x + 30, y + 12, x + w - 30, y + 26], fill=(120, 40, 35))
        d.rectangle([x + 55, y + 4, x + 75, y + 12], fill=(90, 90, 90))
        for mx, my in ((x + 18, y + h - 8), (x + w - 26, y + h - 6)):
            d.ellipse([mx - 4, my - 4, mx + 4, my + 4], fill=(30, 30, 30))
            d.line([mx - 6, my, mx + 6, my], fill=(30, 30, 30), width=1)
            d.line([mx, my - 6, mx, my + 6], fill=(30, 30, 30), width=1)
        d.polygon([(x + 8, y + 26), (x + 30, y + 8), (x + 52, y + 26)], fill=(200, 120, 40))
    elif n == 3:  # dove + flag stripes
        d.polygon([(x + 10, y + 8), (x + w - 10, y + 8), (x + w - 10, y + 16), (x + 10, y + 16)], fill=(40, 90, 180))
        d.polygon([(x + 10, y + 16), (x + w - 10, y + 16), (x + w - 10, y + 24), (x + 10, y + 24)], fill=(250, 210, 60))
        d.ellipse([cx - 16, cy - 4, cx + 16, cy + 10], fill=(255, 255, 255))
        d.polygon([(cx + 12, cy - 2), (cx + 34, cy - 12), (cx + 30, cy + 2)], fill=(255, 255, 255))
        d.ellipse([cx - 20, cy - 10, cx - 10, cy], fill=(255, 255, 255))
    elif n == 4:  # capsule + parachute, night
        for sx, sy in ((x + 14, y + 6), (x + w - 20, y + 10), (cx, y + 4)):
            d.ellipse([sx - 1, sy - 1, sx + 1, sy + 1], fill=(255, 255, 255))
        d.arc([cx - 26, y + 2, cx + 26, y + 30], 180, 360, fill=(230, 90, 60), width=3)
        d.line([cx - 24, y + 16, cx - 8, y + 30], fill=(255, 255, 255), width=1)
        d.line([cx + 24, y + 16, cx + 8, y + 30], fill=(255, 255, 255), width=1)
        d.rounded_rectangle([cx - 9, y + 28, cx + 9, y + h - 6], radius=4, fill=(220, 220, 220))
        d.rectangle([x, y + h - 5, x + w, y + h], fill=(120, 90, 60))
    elif n == 5:  # ballot box + cross
        d.rectangle([cx - 18, y + 16, cx + 18, y + h - 6], fill=(240, 240, 240))
        d.rectangle([cx - 22, y + 12, cx + 22, y + 18], fill=(200, 40, 40))
        d.rectangle([cx - 6, y + 6, cx + 6, y + 12], fill=(255, 255, 255))
        d.rectangle([cx - 14, y + 24, cx + 14, y + 30], fill=(200, 40, 40))
        d.rectangle([cx - 14, y + 24, cx + 14, y + 30], outline=(255, 255, 255), width=1)
        d.text((cx - 11, y + 24), "YES", font=font(7, True), fill=(255, 255, 255))
    elif n == 6:  # shield / force helmets
        d.polygon([(cx, y + 4), (cx + 22, y + 12), (cx + 22, y + 26), (cx, y + h - 6), (cx - 22, y + 26), (cx - 22, y + 12)], fill=(40, 90, 160))
        d.polygon([(cx, y + 8), (cx + 17, y + 14), (cx + 17, y + 25), (cx, y + h - 10), (cx - 17, y + 25), (cx - 17, y + 14)], fill=(255, 255, 255))
        d.text((cx - 4, y + 14), "✓", font=font(12, True), fill=(40, 90, 160))
    elif n == 7:  # mountains + truck
        d.polygon([(x, y + h), (x + 30, y + 8), (x + 60, y + h)], fill=(140, 110, 80))
        d.polygon([(x + 40, y + h), (x + 75, y + 2), (x + w, y + h)], fill=(110, 85, 60))
        d.rectangle([x + 8, y + h - 16, x + 48, y + h - 6], fill=(180, 60, 40))
        d.ellipse([x + 14, y + h - 7, x + 20, y + h - 1], fill=(20, 20, 20))
        d.ellipse([x + 38, y + h - 7, x + 44, y + h - 1], fill=(20, 20, 20))
    elif n == 8:  # drone over desert town
        d.rectangle([x, y + h - 12, x + w, y + h], fill=(190, 160, 110))
        for bx in (x + 8, x + 34, x + 60):
            d.rectangle([bx, y + h - 24, bx + 20, y + h - 12], fill=(150, 120, 80))
        d.ellipse([cx - 7, y + 8, cx + 7, y + 18], fill=(40, 40, 40))
        d.line([cx - 16, y + 10, cx + 16, y + 10], fill=(40, 40, 40), width=2)
        d.line([cx - 16, y + 16, cx + 16, y + 16], fill=(40, 40, 40), width=2)
    elif n == 9:  # boat + waves
        d.rectangle([x, y + h - 12, x + w, y + h], fill=(40, 110, 170))
        d.arc([x + 6, y + h - 10, x + 30, y + h + 2], 180, 360, fill=(255, 255, 255), width=2)
        d.arc([x + w - 32, y + h - 10, x + w - 8, y + h + 2], 180, 360, fill=(255, 255, 255), width=2)
        d.polygon([(cx - 22, y + h - 14), (cx + 22, y + h - 14), (cx + 14, y + h - 4), (cx - 14, y + h - 4)], fill=(200, 90, 40))
        d.polygon([(cx, y + 4), (cx, y + h - 16), (cx + 16, y + h - 16)], fill=(255, 255, 255))
    elif n == 10:  # street + crowd dots
        d.rectangle([x, y + h - 10, x + w, y + h], fill=(120, 120, 120))
        for i, px in enumerate(range(x + 10, x + w - 8, 14)):
            d.ellipse([px, y + 12 + (i % 3) * 6, px + 7, y + 19 + (i % 3) * 6], fill=(30, 30, 30))
            d.rectangle([px, y + 20 + (i % 3) * 6, px + 7, y + h - 4], fill=(30 + i * 8 % 60, 60, 120))
    elif n == 11:  # tennis court + trophy
        d.rectangle([x, y + h - 16, x + w, y + h], fill=(60, 140, 90))
        d.line([cx, y + h - 16, cx, y + h], fill=(255, 255, 255), width=1)
        d.ellipse([cx - 6, y + 6, cx + 6, y + 18], fill=(230, 200, 60))
        d.line([cx - 6, y + 12, cx - 14, y + 22], fill=(230, 200, 60), width=2)
        d.line([cx + 6, y + 12, cx + 14, y + 22], fill=(230, 200, 60), width=2)
        d.rectangle([cx - 8, y + 22, cx + 8, y + 26], fill=(230, 200, 60))
    elif n == 12:  # ballot + city
        for bx in (x + 6, x + 26, x + 46, x + 66):
            d.rectangle([bx, y + 14, bx + 14, y + h - 6], fill=(150, 150, 150))
        d.rectangle([cx - 16, y + 22, cx + 16, y + h - 6], fill=(240, 240, 240))
        d.rectangle([cx - 19, y + 18, cx + 19, y + 23], fill=(40, 90, 160))
        d.text((cx - 4, y + 26), "✓", font=font(12, True), fill=(34, 130, 70))
    elif n == 13:  # rocket launch, night
        d.rectangle([cx - 5, y + 4, cx + 5, y + 24], fill=(240, 240, 240))
        d.polygon([(cx - 5, y + 4), (cx, y - 2), (cx + 5, y + 4)], fill=(200, 60, 40))
        d.polygon([(cx - 8, y + 20), (cx - 5, y + 14), (cx - 5, y + 24)], fill=(200, 60, 40))
        d.polygon([(cx + 8, y + 20), (cx + 5, y + 14), (cx + 5, y + 24)], fill=(200, 60, 40))
        d.polygon([(cx - 4, y + 24), (cx + 4, y + 24), (cx + 8, y + h - 4), (cx - 8, y + h - 4)], fill=(250, 160, 40))
        for sx, sy in ((x + 12, y + 6), (x + w - 14, y + 10)):
            d.ellipse([sx - 1, sy - 1, sx + 1, sy + 1], fill=(255, 255, 255))

def draw_card(d, c, x, y, w, h):
    n, kicker, cat, badge_lbl, head, body, src, callout = c
    d.rectangle([x, y, x + w, y + h], fill=PAPER, outline=LINE, width=1)
    # number circle + scene strip
    d.rectangle([x + 1, y + 1, x + w - 1, y + 40], fill=(235, 230, 220))
    scene(d, n, x + 1, y + 1, w - 2, 39)
    d.ellipse([x + 4, y + 4, x + 22, y + 22], fill=NAVY)
    d.text((x + 4, y + 6), str(n), font=font(11, True), fill=(255, 255, 255))
    # callout chip top-right over scene
    f7 = font(7, True)
    cw = int(d.textlength(callout, font=f7)) + 8
    d.rectangle([x + w - cw - 3, y + 4, x + w - 3, y + 17], fill=(18, 18, 18))
    d.text((x + w - cw + 1, y + 6), callout, font=f7, fill=(255, 220, 90))
    yy = y + 45
    d.text((x + 6, yy), kicker, font=font(7, True), fill=RED)
    yy += 11
    d.text((x + 6, yy), cat, font=font(7, True), fill=GREY)
    bw = badge(d, x + w - 62, yy - 1, badge_lbl, BADGE_COL[badge_lbl])
    yy += 12
    yy = para(d, x + 6, yy, head, font(11, True), w - 12, 13)
    yy = para(d, x + 6, yy + 1, body, font(8), w - 12, 10, fill=(60, 60, 60))
    d.text((x + 6, y + h - 11), src, font=font(7), fill=GREY)

def draw_top(d):
    # utility bar (dark navy) + masthead (dark navy, white title)
    d.rectangle([0, 0, W, 20], fill=NAVY)
    d.text((8, 4), "THE WORLD IN ONE DAY", font=font(9, True), fill=(255, 220, 90))
    s = "43 STORIES · 12 REGIONS · 13 DRAWN SCENES"
    d.text((W - 8 - d.textlength(s, font=font(9, True)), 4), s, font=font(9, True), fill=(255, 255, 255))
    d.rectangle([0, 20, W, 84], fill=NAVY)
    d.text((8, 24), "Sunday 29 November 2026", font=font(30, True, serif=True), fill=(255, 255, 255))
    d.text((8, 62), "Spain swings right, Iran claims 3 tankers hit Hormuz mines, Zelensky offers a front-line ceasefire",
           font=font(12, False, serif=True), fill=(255, 210, 120))
    # UTC strip
    d.rectangle([0, 84, W, 102], fill=(240, 234, 220))
    d.text((8, 89), "SUNDAY IN UTC", font=font(8, True), fill=NAVY)
    xx = 92
    for t, label in UTC:
        d.text((xx, 89), t, font=font(8, True), fill=RED)
        xx += int(d.textlength(t, font=font(8, True))) + 4
        d.text((xx, 89), label, font=font(8), fill=INK)
        xx += int(d.textlength(label, font=font(8))) + 14
    # region pills, one row
    d.rectangle([0, 102, W, 122], fill=PAPER)
    xx = 8
    f8 = font(8)
    for name, cnt in PILLS:
        s = f"{name} {cnt}"
        w = int(d.textlength(s, font=f8)) + 12
        d.rounded_rectangle([xx, 106, xx + w, 119], radius=6, fill=(235, 230, 215), outline=LINE)
        d.text((xx + 6, 108), s, font=f8, fill=INK)
        xx += w + 4
    d.line([0, 122, W, 122], fill=LINE, width=1)

def draw_cards(d):
    x0, y0 = 8, 126
    cw, ch, gx, gy = 247, 130, 4, 4
    for i, c in enumerate(CARDS):
        r, col = divmod(i, 4)
        draw_card(d, c, x0 + col * (cw + gx), y0 + r * (ch + gy), cw, ch)
    return y0 + 3 * ch + 2 * gy  # 536

def draw_hero(d, y):
    # hero in the middle: Spain, full width, dark teal band
    h = 130
    d.rectangle([8, y, W - 8, y + h], fill=(14, 60, 66))
    d.rectangle([8, y, W - 8, y + h], outline=LINE, width=1)
    # left scene: parliament + seat semicircle
    sx, sy, sw, sh = 16, y + 8, 300, h - 16
    d.rectangle([sx, sy, sx + sw, sy + sh], fill=(190, 210, 225))
    d.rectangle([sx, sy + sh - 34, sx + sw, sy + sh], fill=(200, 190, 170))
    d.rectangle([sx + 60, sy + 62, sx + 240, sy + sh - 34], fill=(245, 240, 225))
    d.polygon([(sx + 60, sy + 62), (sx + 150, sy + 30), (sx + 240, sy + 62)], fill=(220, 200, 160))
    for i in range(5):
        d.rectangle([sx + 78 + i * 32, sy + 70, sx + 92 + i * 32, sy + sh - 34], fill=(200, 190, 160))
    # seat semicircle: PP blue 132, Vox green 52, PSOE red 116, Others grey 48
    import math
    cx, cy, r = sx + 150, sy + 58, 44
    segs = [(132, (30, 90, 180)), (52, (34, 130, 70)), (116, (200, 50, 50)), (48, (150, 150, 150))]
    a0 = 180.0
    for seats, col in segs:
        a1 = a0 + 180.0 * seats / 350.0
        d.pieslice([cx - r, cy - r, cx + r, cy + r], a0, a1, fill=col)
        a0 = a1
    d.ellipse([cx - 16, cy - 16, cx + 16, cy + 16], fill=(190, 210, 225))
    d.text((cx - 13, cy - 8), "186", font=font(13, True), fill=NAVY)
    d.text((sx + 6, sy + sh - 12), "Reports: turnout over 79%, highest since 1982", font=font(8), fill=(30, 30, 30))
    d.ellipse([sx + 6, sy + 6, sx + 26, sy + 26], fill=NAVY)
    d.text((sx + 10, sy + 9), "1", font=font(12, True), fill=(255, 255, 255))
    # right text
    tx = 330
    d.text((tx, y + 10), "MADRID · EUROPE · ELECTION", font=font(9, True), fill=(255, 210, 120))
    badge(d, tx + 640, y + 9, "OFFICIAL", NAVY2)
    d.text((tx, y + 26), "Spain's right wins 186 of 350", font=font(22, True, serif=True), fill=(255, 255, 255))
    d.text((tx, y + 52), "seats; Sánchez concedes", font=font(22, True, serif=True), fill=(255, 255, 255))
    d.text((tx, y + 80), "SEATS IN CONGRESS · 99.7% COUNTED · INTERIOR MINISTRY", font=font(8, True), fill=(200, 220, 230))
    yy = y + 90
    d.rectangle([tx, yy, tx + 118, yy + 14], fill=(30, 90, 180))
    d.text((tx + 6, yy + 2), "PP 132 + UPN 2", font=font(8, True), fill=(255, 255, 255))
    d.rectangle([tx + 122, yy, tx + 182, yy + 14], fill=(34, 130, 70))
    d.text((tx + 128, yy + 2), "Vox 52", font=font(8, True), fill=(255, 255, 255))
    d.rectangle([tx + 186, yy, tx + 256, yy + 14], fill=(150, 150, 150))
    d.text((tx + 192, yy + 2), "Others 48", font=font(8, True), fill=(255, 255, 255))
    d.rectangle([tx + 260, yy, tx + 330, yy + 14], fill=(200, 50, 50))
    d.text((tx + 266, yy + 2), "PSOE 116", font=font(8, True), fill=(255, 255, 255))
    d.text((tx, y + 108), "WHY IT MATTERS: Ends Sánchez's 8 years in power. PP + Vox pass the 176-seat",
           font=font(9), fill=(255, 255, 255))
    d.text((tx, y + 120), "majority; Congress meets 23 Dec. 19:00 UTC polls close · Interior Ministry · RTÉ · CNN · France 24",
           font=font(9), fill=(230, 230, 230))
    return y + h

def draw_kpi(d, y):
    h = 40
    bw = (W - 16 - 5 * 4) // 6
    for i, (num, label) in enumerate(KPI):
        x = 8 + i * (bw + 4)
        fill = NAVY if i % 2 == 0 else (240, 234, 220)
        fg = (255, 255, 255) if i % 2 == 0 else INK
        sub = (200, 220, 230) if i % 2 == 0 else GREY
        d.rectangle([x, y, x + bw, y + h], fill=fill, outline=LINE, width=1)
        d.text((x + 8, y + 3), num, font=font(15, True), fill=fg)
        d.text((x + 8, y + 23), label, font=font(7, True), fill=sub)
    return y + h

def draw_map(d, y):
    h = 84
    d.rectangle([8, y, W - 8, y + h], fill=(215, 228, 238), outline=LINE, width=1)
    d.text((14, y + 3), "WHERE IT HAPPENED", font=font(9, True), fill=NAVY)
    d.text((W - 220, y + 3), "pins = picture numbers", font=font(8), fill=GREY)
    # rough continents as tan blobs
    land = (205, 185, 140)
    blobs = [(60, 26, 120, 46), (170, 18, 90, 30), (250, 22, 110, 40), (330, 30, 70, 26),
             (430, 20, 80, 34), (520, 34, 60, 22), (600, 26, 110, 38), (760, 40, 90, 30),
             (860, 24, 90, 34), (700, 58, 120, 24)]
    for bx, by, bw, bh in blobs:
        d.ellipse([8 + bx, y + by, 8 + bx + bw, y + by + bh], fill=land)
    pins = [(1, 250, 34), (2, 430, 40), (3, 380, 28), (4, 640, 30), (5, 330, 26),
            (6, 440, 48), (7, 540, 44), (8, 400, 56), (9, 360, 40), (10, 580, 50),
            (11, 330, 36), (12, 120, 52), (13, 170, 40)]
    for n, px, py in pins:
        d.ellipse([px - 8, y + py - 8, px + 8, y + py + 8], fill=RED, outline=(255, 255, 255), width=1)
        lab = str(n)
        d.text((px - (3 if n < 10 else 6), y + py - 6), lab, font=font(8, True), fill=(255, 255, 255))
    d.text((14, y + h - 12), "1 Madrid · 2 Hormuz · 3 Kyiv · 4 Inner Mongolia · 5 Bern · 6 Jerusalem · 7 Kohlu · 8 W. Kordofan · 9 Crete · 10 Shariatpur · 11 Bologna · 12 Quito · 13 C. Canaveral",
           font=font(7), fill=INK)
    return y + h

def draw_also(d, y):
    d.text((8, y), "ALSO ON SUNDAY 29 NOVEMBER", font=font(10, True), fill=NAVY)
    d.text((300, y + 1), "30 more stories, each with its source", font=font(8), fill=GREY)
    y += 14
    f8 = font(8)
    for i in range(15):
        yy = y + i * 10
        for col in (0, 1):
            n, head, src = BRIEFS[i + col * 15]
            x = 8 + col * 504
            d.text((x, yy), str(n), font=font(8, True), fill=NAVY)
            d.text((x + 18, yy), head, font=f8, fill=INK)
            w = d.textlength(head, font=f8)
            d.text((x + 18 + int(w) + 4, yy), f"({src})", font=f8, fill=GREY)
    return y + 15 * 10

def draw_bottom(d, y):
    # DATE CHECK, red border
    d.rectangle([8, y, W - 8, y + 26], outline=RED, width=2, fill=(255, 245, 245))
    badge(d, 14, y + 6, "DATE CHECK", RED)
    d.text((96, y + 3), "Not Sunday's news — Sat 28: Taiwan local elections · Victoria votes · Kunar blast · Myanmar air strikes ·",
           font=font(8), fill=INK)
    d.text((96, y + 14), "LA quake · Libertadores final · Falklands ruling.   Not yet happened — Mon 30: Duterte ICC trial opens.",
           font=font(8), fill=INK)
    y += 30
    # HOW SURE footer
    d.rectangle([8, y, W - 8, y + 22], fill=NAVY)
    d.text((12, y + 5), "HOW SURE:", font=font(8, True), fill=(255, 220, 90))
    xx = 76
    for label, desc in [("OFFICIAL", "an authority's word"), ("CONFIRMED", "2+ outlets"),
                        ("REPORTED", "witnesses or one outlet"), ("CLAIM", "one side, unverified")]:
        w = badge(d, xx, y + 4, label, BADGE_COL[label])
        xx += w + 4
        d.text((xx, y + 5), desc, font=font(8), fill=(255, 255, 255))
        xx += int(d.textlength(desc, font=font(8))) + 14
    d.text((12, y + 24), "Times are UTC. 'Sun 29 Nov' = hour not reported · all scenes are drawn.",
           font=font(7), fill=GREY)
    return y + 36

def main():
    img = Image.new("RGB", (W, H), CREAM)
    d = ImageDraw.Draw(img)
    draw_top(d)
    y = draw_cards(d)
    y = draw_hero(d, y + 4)
    y = draw_kpi(d, y + 4)
    y = draw_map(d, y + 4)
    y = draw_also(d, y + 4)
    draw_bottom(d, y + 2)
    img.save("entry.png", format="PNG", optimize=True)

if __name__ == "__main__":
    main()
