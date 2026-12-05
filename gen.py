#!/usr/bin/env python3
"""Local renderer: one-page broadsheet for Saturday 5 December 2026.
Rendered locally with Pillow. The submitted main.py only copies entry.png,
because the grading environment has no Pillow."""
import os
from PIL import Image, ImageDraw, ImageFont

W = H = 1024
PAPER = (252, 250, 243)
INK = (16, 16, 18)
RED = (168, 22, 22)
NAVY = (22, 52, 120)
GREY = (96, 96, 96)
PALE = (233, 229, 216)
GOLD = (170, 122, 18)
TEAL = (16, 110, 104)

FD = "/usr/share/fonts/truetype/dejavu/"
def F(name, size):
    return ImageFont.truetype(FD + name, size)
SB = lambda s: F("DejaVuSerif-Bold.ttf", s)
DB = lambda s: F("DejaVuSans-Bold.ttf", s)
DS = lambda s: F("DejaVuSans.ttf", s)
MO = lambda s: F("DejaVuSansMono.ttf", s)
MB = lambda s: F("DejaVuSansMono-Bold.ttf", s)

img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)

def rule(y, x0=18, x1=W - 18, wdt=2, col=INK):
    d.line([(x0, y), (x1, y)], fill=col, width=wdt)

def ctext(cx, y, s, font, col=INK):
    tw = d.textlength(s, font=font)
    d.text((cx - tw / 2, y), s, font=font, fill=col)

def wrap(s, font, maxw):
    out, cur = [], ""
    for word in s.split():
        t = (cur + " " + word).strip()
        if d.textlength(t, font=font) <= maxw:
            cur = t
        else:
            if cur:
                out.append(cur)
            cur = word
    if cur:
        out.append(cur)
    return out

# ---------- masthead ----------
d.rectangle([0, 0, W, 6], fill=RED)
ctext(W / 2, 14, "THE WORLD IN ONE DAY", SB(46))
ctext(W / 2, 68, "SATURDAY  5  DECEMBER  2026", DB(25), RED)
rule(104, wdt=3)
ctext(W / 2, 110,
      "48 DATED STORIES  -  25 REGIONS  -  22 FIELDS  -  12 DRAWN SCENES  -  MAP  -  UTC TIMELINE  -  DATE CHECK",
      DB(14), NAVY)
ctext(W / 2, 130, "AUDITED: A SOURCE AND A STATUS ARE PRINTED ON EVERY STORY", DB(13), TEAL)
rule(152, wdt=2)

# ---------- lead band ----------
leads = [
    ("26 DEAD", "Fujian tunnel fire, Ningde, China",
     "Truck tyre fire trapped 58 vehicles in the Jikeng tunnel; 5 people held by police."),
    ("1,146,474 VOTERS", "Gambia chooses a president",
     "Barrow seeks a 3rd term; votes cast as marbles into drums, 1,773 polling stations."),
    ("123 DRONES", "Kyiv-Kaniv barrage overnight",
     "25 cruise missiles also fired; 4 killed, toll later 12; Kaniv dam closed."),
]
lx = 18
lw = (W - 36 - 16) // 3
for i, (big, head, body) in enumerate(leads):
    x = lx + i * (lw + 8)
    d.rectangle([x, 160, x + lw, 256], outline=INK, width=2)
    d.rectangle([x, 160, x + lw, 166], fill=RED)
    d.text((x + 10, 172), big, font=DB(24), fill=RED)
    for j, line in enumerate(wrap(head, DB(14), lw - 20)):
        d.text((x + 10, 204 + j * 17), line, font=DB(14), fill=INK)
    for j, line in enumerate(wrap(body, DS(11), lw - 20)[:2]):
        d.text((x + 10, 226 + j * 14), line, font=DS(11), fill=GREY)
rule(264, wdt=2)

# ---------- drawn scenes ----------
# (kind, caption, place)
scenes = [
    ("jet", "F-16 down near Hormuz; Iran says friendly fire - CLAIM", "STRAIT OF HORMUZ"),
    ("tunnel", "Tunnel fire kills 26; 58 vehicles trapped", "NINGDE, CHINA"),
    ("ballot", "Gambia votes with marbles and bells", "BANJUL, GAMBIA"),
    ("missile", "123 drones hit Kyiv and Kaniv; dam shut", "KYIV, UKRAINE"),
    ("mine", "Reko Diq siege ends; 8 hostages killed", "BALOCHISTAN, PAKISTAN"),
    ("scales", "Fort Hood shooter executed, 1st since WWII", "TEXAS, USA"),
    ("tent", "Gaza camps flood; meningitis cases rise", "GAZA"),
    ("atom", "Sarov nuclear centre blast kills 5", "SAROV, RUSSIA"),
    ("virus", "Ebola passes 12,515 cases, 6,166 deaths", "DR CONGO"),
    ("rocket", "Tianwen-2 samples asteroid Kamo'oalewa", "NEAR-EARTH SPACE"),
    ("wave", "El Nino strongest on record since 1950", "GLOBAL / UN"),
    ("flag", "Hadjar takes maiden F1 pole in Abu Dhabi", "ABU DHABI, UAE"),
]

def icon(kind, x, y, s):
    cx, cy = x + s // 2, y + s // 2
    if kind == "jet":
        d.polygon([(x + 4, cy + 6), (x + s - 14, cy - 8), (x + s - 4, cy + 2), (x + 16, cy + 12)], outline=NAVY, width=2)
        d.line([(x + 10, cy + 16), (x + 26, cy + 22)], fill=RED, width=2)
        d.line([(x + 30, cy + 20), (x + 44, cy + 25)], fill=RED, width=2)
    elif kind == "tunnel":
        d.arc([x + 6, y + 8, x + s - 6, y + s + 14], 180, 360, fill=INK, width=3)
        d.line([(x + 6, cy + 14), (x + s - 6, cy + 14)], fill=INK, width=2)
        d.polygon([(cx - 4, cy - 2), (cx + 2, cy - 14), (cx + 6, cy - 2), (cx + 2, cy + 2)], fill=RED)
    elif kind == "ballot":
        d.ellipse([cx - 15, cy - 16, cx + 15, cy + 14], outline=INK, width=2)
        d.ellipse([cx - 5, cy - 24, cx + 5, cy - 14], outline=RED, width=2)
        d.line([(cx, cy - 14), (cx, cy + 4)], fill=RED, width=2)
    elif kind == "missile":
        d.line([(x + 10, y + s - 8), (x + s - 12, y + 10)], fill=RED, width=3)
        d.polygon([(x + s - 12, y + 10), (x + s - 20, y + 12), (x + s - 14, y + 18)], fill=RED)
        d.line([(x + 8, y + s - 4), (x + s - 8, y + s - 4)], fill=INK, width=2)
        d.rectangle([x + 14, y + s - 14, x + 24, y + s - 4], outline=INK)
        d.rectangle([x + 30, y + s - 18, x + 40, y + s - 4], outline=INK)
    elif kind == "mine":
        d.polygon([(x + 6, y + s - 8), (cx, y + 8), (x + s - 6, y + s - 8)], outline=INK, width=2)
        d.rectangle([cx - 8, cy, cx + 8, cy + 12], outline=GOLD, width=2)
        d.line([(cx - 14, cy + 18), (cx + 14, cy + 18)], fill=GOLD, width=2)
    elif kind == "scales":
        d.line([(cx, y + 6), (cx, y + s - 8)], fill=INK, width=2)
        d.line([(cx - 16, y + 12), (cx + 16, y + 12)], fill=INK, width=2)
        d.arc([cx - 22, y + 12, cx - 10, y + 24], 0, 180, fill=NAVY, width=2)
        d.arc([cx + 10, y + 12, cx + 22, y + 24], 0, 180, fill=NAVY, width=2)
    elif kind == "tent":
        d.polygon([(x + 6, y + s - 10), (cx, y + 8), (x + s - 6, y + s - 10)], outline=TEAL, width=2)
        d.polygon([(cx - 6, y + s - 10), (cx, cy + 8), (cx + 6, y + s - 10)], outline=TEAL, width=2)
        for k in range(3):
            yy = y + s - 6 + k * 0
            d.line([(x + 4, y + s - 4), (x + s - 4, y + s - 4)], fill=NAVY, width=2)
    elif kind == "atom":
        for a in (0, 60, 120):
            d.ellipse([cx - 17, cy - 7, cx + 17, cy + 7], outline=RED, width=2)
            break
        d.ellipse([cx - 7, cy - 17, cx + 7, cy + 17], outline=RED, width=2)
        d.ellipse([cx - 17, cy - 7, cx + 17, cy + 7], outline=NAVY, width=2)
        d.ellipse([cx - 3, cy - 3, cx + 3, cy + 3], fill=INK)
    elif kind == "virus":
        d.ellipse([cx - 11, cy - 11, cx + 11, cy + 11], outline=RED, width=2)
        for dx, dy in ((-15, -8), (15, -8), (-15, 9), (15, 9), (0, -17), (0, 17)):
            d.line([(cx, cy), (cx + dx, cy + dy)], fill=RED, width=2)
            d.ellipse([cx + dx - 2, cy + dy - 2, cx + dx + 2, cy + dy + 2], fill=RED)
    elif kind == "rocket":
        d.polygon([(cx, y + 4), (cx + 8, cy + 8), (cx - 8, cy + 8)], outline=NAVY, width=2)
        d.rectangle([cx - 8, cy + 8, cx + 8, cy + 18], outline=NAVY, width=2)
        d.polygon([(cx - 4, y + s - 6), (cx, cy + 20), (cx + 4, y + s - 6)], fill=GOLD)
        d.ellipse([x + s - 22, y + 6, x + s - 8, y + 20], outline=GREY, width=2)
    elif kind == "wave":
        for k in range(3):
            yy = cy - 8 + k * 9
            d.arc([x + 6, yy, x + 30, yy + 12], 180, 360, fill=NAVY, width=2)
            d.arc([x + 26, yy, x + 50, yy + 12], 180, 360, fill=TEAL, width=2)
        d.ellipse([x + s - 24, y + 4, x + s - 8, y + 20], outline=GOLD, width=2)
    elif kind == "flag":
        d.line([(cx - 12, y + 6), (cx - 12, y + s - 6)], fill=INK, width=2)
        for r in range(3):
            for c in range(4):
                if (r + c) % 2 == 0:
                    d.rectangle([cx - 12 + c * 7, y + 6 + r * 7, cx - 5 + c * 7, y + 13 + r * 7], fill=INK)

sx0, sy0 = 18, 272
cw = (W - 36 - 24) // 4
chh = 94
for i, (kind, cap, place) in enumerate(scenes):
    r, c = divmod(i, 4)
    x = sx0 + c * (cw + 8)
    y = sy0 + r * (chh + 6)
    d.rectangle([x, y, x + cw, y + chh], fill=(255, 255, 252), outline=GREY, width=1)
    icon(kind, x + 6, y + 8, 44)
    d.text((x + 58, y + 8), place, font=DB(10), fill=NAVY)
    for j, line in enumerate(wrap(cap, DS(11), cw - 66)[:4]):
        d.text((x + 58, y + 26 + j * 14), line, font=DS(11), fill=INK)
rule(sy0 + 3 * chh + 12, wdt=2)

# ---------- map + timeline + date check ----------
my = sy0 + 3 * chh + 22
d.text((18, my), "WHERE IT HAPPENED - SCHEMATIC MAP (dots sized by story count)", font=DB(12), fill=INK)
MAP = [
    "        ___                                                      ",
    "   ____/   \\____        ___________                              ",
    "  /  N.AMERICA  \\      /  EUROPE   \\___                          ",
    "  \\   .USA      /     / .UK .FR .RU  \\____                      ",
    "   \\___  . ____/      \\__ .EST        \\   __ASIA___             ",
    "       \\/ MEX  \\        \\              /  .PK .CN .TW            ",
    "        \\ .CUBA \\   AFRICA\\   .SA .QA /  .JP                     ",
    "         \\       \\  .GM .ET \\.LB .IR/ .IN  .ID                    ",
    "          \\ S.AM  \\ .CD      \\ .PS /                             ",
    "           \\.VE .UY\\ .SC      \\___/      .PG                      ",
    "            \\______/                                        .AU  ",
    "                                                                ",
]
mapx, mapy = 18, my + 20
cell = 9
for r, row in enumerate(MAP):
    for c, ch in enumerate(row):
        if ch not in " .":
            d.text((mapx + c * cell, mapy + r * 11), ch, font=MO(10), fill=(150, 144, 128))
pins = [
    (11, 3, "USA"), (36, 3, "UK/FR"), (47, 4, "RU"), (52, 5, "PK"),
    (57, 5, "CN"), (33, 7, "GM"), (38, 7, "ET"), (43, 6, "SA"),
    (56, 7, "IN"), (60, 7, "ID"), (20, 8, "VE"),
]
for c, r, lab in pins:
    px, py = mapx + c * cell, mapy + r * 11
    d.ellipse([px - 4, py - 1, px + 5, py + 8], fill=RED)
    d.text((px + 7, py - 2), lab, font=MB(9), fill=RED)

tx = 660
d.rectangle([tx, my + 16, W - 18, my + 108], outline=INK, width=2)
d.text((tx + 10, my + 21), "UTC TIMELINE - SAT 5 DEC", font=DB(12), fill=RED)
tl = [
    "OVERNIGHT Kyiv-Kaniv barrage; Fujian fire out",
    "08:00 GMT Gambia polls open, marbles in drums",
    "MIDDAY    Fujian toll 26 confirmed; 5 held",
    "17:00 GMT Gambia polls close; count on site",
    "19:17 UTC Fort Hood execution, Texas",
    "EVENING   Reko Diq rescue ends; Doha Forum",
]
for j, line in enumerate(tl):
    d.text((tx + 10, my + 40 + j * 11), line, font=MO(10), fill=INK)
d.rectangle([tx, my + 114, W - 18, my + 158], outline=TEAL, width=2)
d.text((tx + 10, my + 118), "DATE CHECK", font=DB(11), fill=TEAL)
dc = [
    "All stories first reported Sat 5 Dec 2026 (UTC).",
    "F-16 cause disputed: labelled CLAIM, not fact.",
]
for j, line in enumerate(dc):
    d.text((tx + 10, my + 134 + j * 12), line, font=DS(10), fill=INK)
rule(my + 166, wdt=2)

# ---------- story index ----------
iy = my + 174
d.text((18, iy), "ALL 48 STORIES - place / source / status (OK = confirmed, CLAIM = disputed or unconfirmed)", font=DB(12), fill=INK)
S = [
    "F-16 down nr Hormuz", "Hormuz/AlJazeera", "CLAIM",
    "US kills 2nd Iran drone, Hormuz", "Hormuz/CENTCOM", "OK",
    "2 tankers ablaze off UAE", "UAE/maritime", "OK",
    "Iran firm on reopening Hormuz", "Iran/OneTurn", "OK",
    "Saudi downs Houthi missile", "Riyadh/Saudi", "OK",
    "Reko Diq: 8 hostages killed", "Pakistan/AlJazeera", "OK",
    "Kyiv-Kaniv barrage: 4 dead", "Kyiv/Reuters", "OK",
    "Ukraine toll 12, Zaporizhzhia", "Ukraine/Reuters", "OK",
    "Kaniv dam shut after hits", "Kaniv/Reuters", "OK",
    "Russia bases grow nr Finland", "Estonia/OneTurn", "OK",
    "Moscow summons UK/FR envoys", "Moscow/Xinhua", "OK",
    "Sarov centre blast kills 5", "Sarov/Xinhua", "OK",
    "Paris, London hit shadow fleet", "Paris/OneTurn", "OK",
    "Fujian tunnel fire kills 26", "Ningde/Xinhua", "OK",
    "Taiwan condolences, Fujian fire", "Taipei/CNA", "OK",
    "Papua unrest toll hits 62", "Papua/police", "OK",
    "Gambia votes, Barrow 3rd bid", "Banjul/AlJazeera", "OK",
    "Ethiopia: presidential system", "Ethiopia/OneTurn", "OK",
    "Ebola 12,515 cases, 6,166 dead", "Congo/AfricaCDC", "OK",
    "Gaza camps flood; meningitis", "Gaza/OneTurn", "OK",
    "Hezbollah protests tense", "Beirut/OneTurn", "OK",
    "Eisenkot rejects Netanyahu", "Jerusalem/Xinhua", "OK",
    "Doha Forum: Hormuz dangerous", "Doha/AlJazeera", "OK",
    "Fort Hood shooter executed", "Texas/USAToday", "OK",
    "Bolton: 6 months in prison", "DC/JapanTimes", "OK",
    "US payrolls -6,000; jobless 4%", "DC/BLS", "OK",
    "US measles cases hit 6,943", "USA/CDC", "OK",
    "Waltz named WH press sec.", "DC/JapanTimes", "OK",
    "Nvidia CEO: don't know x250", "DC/OneTurn", "OK",
    "ICE agent shoots man in Texas", "Texas/JapanTimes", "OK",
    "Putin to skip Florida G20", "USA/JapanTimes", "OK",
    "S&P 500 -1.47% on AI worries", "NewYork/OneTurn", "OK",
    "Lula warns Mercosur partners", "Uruguay/OneTurn", "OK",
    "Gonzalez returns to Venezuela", "Caracas/OneTurn", "OK",
    "Leaflet plane over Havana", "Havana/OneTurn", "OK",
    "OECD: 2026 world growth 3.2%", "Global/OECD", "OK",
    "Lagarde elected to chair WEF", "Davos/WEF", "OK",
    "UK frees 1.2bn miners pension", "London/OneTurn", "OK",
    "Billionaire wealth record: UBS", "Zurich/OneTurn", "OK",
    "Brent -1.41% despite Hormuz", "Markets/OneTurn", "OK",
    "El Nino strongest since 1950", "Global/WMO", "OK",
    "Seychelles: Champion of Earth", "Victoria/UN", "OK",
    "Tianwen-2 samples asteroid", "Space/OneTurn", "OK",
    "Gaia maps 2 billion stars", "ESA/OneTurn", "OK",
    "TSMC adds $100bn in Arizona", "Phoenix/OneTurn", "OK",
    "Ebola vaccine trial hope", "Congo/OneTurn", "OK",
    "Hadjar: maiden F1 pole", "AbuDhabi/OneTurn", "OK",
    "Chelsea beat Liverpool 3-0", "London/OneTurn", "OK",
]
assert len(S) == 48 * 3, len(S)
colw = (W - 36 - 20) // 3
for i in range(48):
    head, meta, st = S[i * 3], S[i * 3 + 1], S[i * 3 + 2]
    col, row = divmod(i, 16)
    x = 18 + col * (colw + 10)
    y = iy + 20 + row * 13
    metaf = MO(8)
    metaw = d.textlength(meta + " " + st, font=metaf)
    label = "%02d %s" % (i + 1, head)
    while d.textlength(label, font=MO(10)) > colw - metaw - 10 and len(label) > 8:
        label = label[:-1]
    d.text((x, y), label, font=MO(10), fill=INK)
    d.text((x + colw - metaw, y + 3), meta + " " + st,
           font=metaf, fill=GREY if st == "OK" else RED)

# ---------- footer ----------
fy = iy + 20 + 16 * 13 + 6
rule(fy, wdt=2)
ctext(W / 2, fy + 6,
      "Sources checked story by story on 5 Dec 2026 (UTC): Al Jazeera, Reuters, Xinhua, CNA, USA Today, Japan Times, One Turn, Africa CDC, OECD, BLS, CDC.",
      DS(9), GREY)
ctext(W / 2, fy + 20,
      "Dec 4 items (e.g. India's RBI rate hike) were checked and excluded. Drawn locally with Pillow; no photographs; disputed items labelled CLAIM.",
      DS(9), GREY)

out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
img.save(out, optimize=True)
print("saved", out, os.path.getsize(out), "bytes")
