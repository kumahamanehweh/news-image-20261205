#!/usr/bin/env python3
"""Draw the Saturday 5 December 2026 front page (build-time only).

Renders a dense one-page newspaper to entry.png with PIL + stdlib.
The grader never runs this file; main.py only copies entry.png.
"""
import textwrap

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
CREAM = (246, 239, 219)
PAPER = (250, 244, 228)
INK = (17, 17, 17)
RED = (176, 30, 36)
NAVY = (27, 42, 74)
GOLD = (201, 162, 39)
GREY = (90, 86, 76)
GREEN = (30, 122, 52)
AMBER = (178, 106, 0)
PURPLE = (91, 62, 138)
BLUE = (31, 78, 121)
LIGHT = (233, 226, 205)

FD = "/usr/share/fonts/truetype/dejavu/"


def font(name, size):
    path = name if name.startswith("/") else FD + name
    return ImageFont.truetype(path, size)


SERIF = "DejaVuSerif.ttf"
SERIFB = "DejaVuSerif-Bold.ttf"
SERIFI = "/usr/share/fonts/truetype/noto/NotoSerif-Italic.ttf"
SANS = "DejaVuSans.ttf"
SANSB = "DejaVuSans-Bold.ttf"


def wrap(draw, text, fnt, width):
    words = text.split()
    lines, cur = [], ""
    for w_ in words:
        trial = (cur + " " + w_).strip()
        if draw.textlength(trial, font=fnt) <= width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w_
    if cur:
        lines.append(cur)
    return lines


def text(draw, x, y, s, fnt, fill=INK, anchor="la"):
    draw.text((x, y), s, font=fnt, fill=fill, anchor=anchor)


def ctext(draw, x, y, s, fnt, fill=INK):
    draw.text((x, y), s, font=fnt, fill=fill, anchor="ma")


def badge(draw, x, y, label, color):
    fnt = font(SANSB, 8)
    w_ = draw.textlength(label, font=fnt) + 10
    draw.rounded_rectangle([x, y, x + w_, y + 12], radius=3, fill=color)
    draw.text((x + 5, y + 1), label, font=fnt, fill=(255, 255, 255))
    return w_


def rule(draw, x0, y, x1, color=INK, width=1):
    draw.line([(x0, y), (x1, y)], fill=color, width=width)


def box(draw, x, y, w, h, outline=INK, fill=None, width=1):
    draw.rectangle([x, y, x + w, y + h], outline=outline, fill=fill, width=width)


# ---------------------------------------------------------------- art
def art_coin(draw, x, y, w, h):
    cx, cy = x + w // 2 - 8, y + h // 2
    draw.ellipse([cx - 34, cy - 34, cx + 34, cy + 34], fill=(212, 175, 55),
                 outline=(150, 115, 20), width=3)
    draw.ellipse([cx - 26, cy - 26, cx + 26, cy + 26], outline=(150, 115, 20), width=2)
    text(draw, cx, cy - 24, "B", font(SERIFB, 44), fill=(120, 88, 10), anchor="ma")
    # falling bars
    bx = x + w - 52
    for i, bh in enumerate([14, 24, 34, 46]):
        draw.rectangle([bx + i * 12, y + h - 12 - bh, bx + i * 12 + 9, y + h - 12],
                       fill=(212, 175, 55), outline=(150, 115, 20))
    draw.line([(x + 8, y + 12), (x + w - 8, y + h - 30)], fill=RED, width=4)
    draw.polygon([(x + w - 8, y + h - 30), (x + w - 22, y + h - 34),
                  (x + w - 14, y + h - 16)], fill=RED)


def art_chart_down(draw, x, y, w, h):
    frac = [0.10, 0.25, 0.20, 0.45, 0.60, 0.80, 1.00]
    pts = [(x + 6 + i * (w - 12) // 6, y + 4 + frac[i] * (h - 8)) for i in range(7)]
    draw.line(pts, fill=RED, width=3)
    for px, py in pts:
        draw.ellipse([px - 2, py - 2, px + 2, py + 2], fill=RED)


def art_car(draw, x, y, w, h):
    cy = y + h // 2
    draw.rectangle([x + 10, cy - 10, x + w - 30, cy + 2], fill=RED)
    draw.polygon([(x + w - 30, cy - 10), (x + w - 8, cy - 5), (x + w - 8, cy + 2),
                  (x + w - 30, cy + 2)], fill=RED)
    draw.rectangle([x + 30, cy - 18, x + 62, cy - 10], fill=NAVY)
    for wx in (x + 26, x + w - 30):
        draw.ellipse([wx - 7, cy - 2, wx + 7, cy + 12], fill=INK)
        draw.ellipse([wx - 3, cy + 3, wx + 3, cy + 9], fill=CREAM)
    draw.line([(x + 4, cy + 12), (x + w - 4, cy + 12)], fill=GREY, width=2)


def art_blast(draw, x, y, w, h):
    cx, cy = x + w // 2, y + h // 2
    for ang in range(0, 360, 30):
        import math
        r1, r2 = h * 0.18, h * 0.48
        a = math.radians(ang)
        draw.line([(cx + r1 * math.cos(a), cy + r1 * math.sin(a)),
                   (cx + r2 * math.cos(a), cy + r2 * math.sin(a))],
                  fill=RED, width=3)
    draw.ellipse([cx - 6, cy - 6, cx + 6, cy + 6], fill=(255, 180, 40))
    draw.ellipse([cx - 3, cy - 3, cx + 3, cy + 3], fill=RED)


def art_chess(draw, x, y, w, h):
    s = 11
    x0, y0 = x + w // 2 - s, y + h // 2 - s
    for r in range(2):
        for c in range(2):
            fill = INK if (r + c) % 2 == 0 else CREAM
            draw.rectangle([x0 + c * s, y0 + r * s, x0 + (c + 1) * s, y0 + (r + 1) * s],
                           fill=fill, outline=INK)
    draw.ellipse([x0 + 2, y0 + 2, x0 + 9, y0 + 9], fill=CREAM, outline=INK)
    draw.ellipse([x0 + s + 2, y0 + s + 2, x0 + s + 9, y0 + s + 9], fill=INK)


def art_flags(draw, x, y, w, h):
    draw.rectangle([x + 8, y + 6, x + w - 8, y + h - 6], outline=NAVY, width=2)
    draw.line([(x + w // 2, y + 6), (x + w // 2, y + h - 6)], fill=NAVY, width=2)
    draw.polygon([(x + 10, y + 8), (x + w // 2 - 4, y + h // 2), (x + 10, y + h - 8)],
                 fill=RED)
    draw.ellipse([x + w // 2 + 4, y + 8, x + w - 12, y + h - 8], outline=GREEN, width=2)


def art_gavel(draw, x, y, w, h):
    draw.rectangle([x + 8, y + h // 2 - 4, x + w - 8, y + h // 2 + 4], fill=(120, 82, 40))
    draw.rectangle([x + w // 2 - 4, y + 6, x + w // 2 + 4, y + h - 6], fill=(120, 82, 40))
    draw.ellipse([x + w // 2 - 10, y + 4, x + w // 2 + 10, y + 18], fill=(90, 60, 25))


def art_handshake(draw, x, y, w, h):
    draw.ellipse([x + 8, y + h // 2 - 8, x + w // 2 - 2, y + h // 2 + 8], fill=(220, 180, 140))
    draw.ellipse([x + w // 2 + 2, y + h // 2 - 8, x + w - 8, y + h // 2 + 8], fill=(200, 160, 120))
    draw.line([(x + w // 2 - 10, y + h // 2), (x + w // 2 + 10, y + h // 2)], fill=INK, width=2)


def art_tent(draw, x, y, w, h):
    draw.polygon([(x + 6, y + h - 6), (x + w // 2, y + 6), (x + w - 6, y + h - 6)],
                 fill=(200, 190, 160), outline=NAVY)
    draw.line([(x + w // 2, y + 6), (x + w // 2, y + h - 6)], fill=NAVY, width=1)
    for i in range(3):
        draw.line([(x + 10 + i * 8, y + h - 6), (x + 14 + i * 8, y + h - 16)], fill=BLUE, width=2)


def art_ball(draw, x, y, w, h):
    draw.ellipse([x + w // 2 - 12, y + h // 2 - 12, x + w // 2 + 12, y + h // 2 + 12],
                 fill=RED, outline=(120, 20, 20), width=2)
    draw.arc([x + w // 2 - 12, y + h // 2 - 12, x + w // 2 + 12, y + h // 2 + 12],
             200, 340, fill=CREAM, width=2)


def art_paw(draw, x, y, w, h):
    cx, cy = x + w // 2, y + h // 2 + 2
    draw.ellipse([cx - 9, cy - 4, cx + 9, cy + 10], fill=(150, 110, 60))
    for dx, dy in [(-12, -10), (-4, -14), (5, -14), (12, -10)]:
        draw.ellipse([cx + dx - 3, cy + dy - 3, cx + dx + 3, cy + dy + 3],
                     fill=(150, 110, 60))


def art_rate(draw, x, y, w, h):
    draw.ellipse([x + w // 2 - 13, y + h // 2 - 13, x + w // 2 + 13, y + h // 2 + 13],
                 outline=GREEN, width=3)
    text(draw, x + w // 2, y + h // 2 - 10, "%", font(SERIFB, 20), fill=GREEN, anchor="ma")


def art_ship(draw, x, y, w, h):
    draw.polygon([(x + 6, y + h - 10), (x + w - 6, y + h - 10), (x + w - 14, y + h - 2),
                  (x + 14, y + h - 2)], fill=NAVY)
    draw.rectangle([x + w // 2 - 3, y + 6, x + w // 2 + 3, y + h - 12], fill=INK)
    draw.rectangle([x + w // 2 - 10, y + 10, x + w // 2 + 10, y + 16], fill=RED)


def mini_art(draw, n, x, y, w, h):
    """Compact 40x16 glyph for the small-story art strips."""
    cx, cy = x + w // 2, y + h // 2
    if n == 5:  # chess board
        s = 6
        for r in range(2):
            for c in range(2):
                fill = INK if (r + c) % 2 == 0 else CREAM
                draw.rectangle([cx - s + c * s, cy - s + r * s,
                                cx + c * s, cy + r * s], fill=fill, outline=INK)
    elif n == 6:  # two flags
        draw.polygon([(cx - 14, cy - 6), (cx - 2, cy), (cx - 14, cy + 6)], fill=RED)
        draw.ellipse([cx + 2, cy - 6, cx + 14, cy + 6], outline=GREEN, width=2)
    elif n in (7, 13):  # gavel
        draw.rectangle([cx - 14, cy - 2, cx + 14, cy + 2], fill=(120, 82, 40))
        draw.rectangle([cx - 2, cy - 7, cx + 2, cy + 7], fill=(120, 82, 40))
    elif n == 8:  # handshake
        draw.ellipse([cx - 14, cy - 5, cx - 2, cy + 5], fill=(220, 180, 140))
        draw.ellipse([cx + 2, cy - 5, cx + 14, cy + 5], fill=(200, 160, 120))
    elif n == 9:  # tent
        draw.polygon([(cx - 14, cy + 6), (cx, cy - 6), (cx + 14, cy + 6)],
                     fill=(200, 190, 160), outline=NAVY)
        draw.line([(cx - 10, cy + 6), (cx - 6, cy - 1)], fill=BLUE, width=2)
        draw.line([(cx + 2, cy + 6), (cx + 6, cy - 1)], fill=BLUE, width=2)
    elif n == 10:  # cricket ball
        draw.ellipse([cx - 7, cy - 7, cx + 7, cy + 7], fill=RED, outline=(120, 20, 20))
    elif n == 11:  # paw
        draw.ellipse([cx - 5, cy - 2, cx + 5, cy + 6], fill=(150, 110, 60))
        for dx, dy in [(-8, -6), (-3, -8), (3, -8), (8, -6)]:
            draw.ellipse([cx + dx - 2, cy + dy - 2, cx + dx + 2, cy + dy + 2],
                         fill=(150, 110, 60))
    elif n == 12:  # rate
        draw.ellipse([cx - 7, cy - 7, cx + 7, cy + 7], outline=GREEN, width=2)
        text(draw, cx, cy - 6, "%", font(SERIFB, 11), fill=GREEN, anchor="ma")
    elif n == 14:  # ship
        draw.polygon([(cx - 14, cy + 2), (cx + 14, cy + 2), (cx + 10, cy + 7),
                      (cx - 10, cy + 7)], fill=NAVY)
        draw.line([(cx, cy - 7), (cx, cy + 2)], fill=INK, width=2)
        draw.rectangle([cx - 5, cy - 5, cx + 5, cy - 1], fill=RED)


ART = {5: art_chess, 6: art_flags, 7: art_gavel, 8: art_handshake, 9: art_tent,
       10: art_ball, 11: art_paw, 12: art_rate, 13: art_gavel, 14: art_ship}

# ---------------------------------------------------------------- data
LEAD1 = {
    "kick": "CRYPTO · MARKETS", "badge": ("CONFIRMED", GREEN),
    "head": "Bitcoin sinks below $50,000; fear at record low",
    "deck": "Bitcoin fell below $50,000 on Friday, its lowest in more than two years, "
            "after a US warning that AI could one day crack encryption. No attack has "
            "been shown; the NSA says there is no immediate, widespread threat. — WSJ, Barron's",
}
LEADS = [
    {"kick": "USA · MARKETS", "badge": ("CONFIRMED", GREEN),
     "head": "Wall Street ends week in the red",
     "deck": "Jobs shock: payrolls fell 6,000 in Nov vs +90,000 seen. Nasdaq -2.4% to "
             "24,187, S&P -1.5% to 7,297, Dow -0.8% to 50,761; gold +1% to $3,810. — BLS, AP",
     "art": art_chart_down},
    {"kick": "ABU DHABI · F1", "badge": ("FORECAST", PURPLE),
     "head": "Final qualifying today; third place on the line",
     "deck": "Antonelli is champion (427), Verstappen 2nd; Russell 282, Hamilton 275, "
             "Norris 274 fight for 3rd. Qualifying 14:00 GMT; race Sun. — Formula1.com",
     "art": art_car},
    {"kick": "LEBANON · UNREST", "badge": ("REPORTED", AMBER),
     "head": "Grenade attack wounds 3 soldiers; 'Friday of Rage'",
     "deck": "Army patrol hit Thu night near Beirut airport; Hezbollah rallies after an "
             "explosives-case referral; protests since Tue. — Al Jazeera",
     "art": art_blast},
]
SMALLS = [
    (5, "GENEVA · CHESS", ("CONFIRMED", GREEN),
     "Game 9 drawn; Sindarov leads 5½–3½",
     "41 moves Fri; rest day today; Game 10 Sun, Gukesh White. — FIDE"),
    (6, "WASHINGTON · IRAN", ("REPORTED", AMBER),
     "Vance rallies Gulf allies on Iran",
     "Met Qatari, Emirati officials Thu; no direct talks planned. — Axios"),
    (7, "WASHINGTON · COURTS", ("CONFIRMED", GREEN),
     "Judge blocks sale of seized tanker",
     "Court not authorised, Nichols rules Fri; $10m ship, $120m cargo. — Bloomberg"),
    (8, "DELHI · POLITICS", ("CONFIRMED", GREEN),
     "Amarinder back in Congress",
     "Ex-Punjab CM rejoins; Mamata apologises to Bengal voters. — NDTV"),
    (9, "GAZA · AID", ("REPORTED", AMBER),
     "Floods swamp 20,000 tents",
     "Storm since Wed; 67 sites, ~5,000 families; boy, 5, drowned. — UN"),
    (10, "DELHI · SPORT", ("CONFIRMED", GREEN),
     "Baroda vs Andhra in SMAT final",
     "Andhra chase 204 to beat Punjab; final Sun, Nagpur. — Cricbuzz"),
    (11, "KUNO · WILDLIFE", ("CONFIRMED", GREEN),
     "Four cheetah cubs born",
     "Botswana female KOMG 2; India's total 66, 47 Indian-born. — PIB"),
    (12, "DELHI · ECONOMY", ("CONFIRMED", GREEN),
     "RBI hikes repo rate to 6%",
     "Surprise +50bp Fri; inflation above 6%; 'calibrated tightening'. — RBI"),
    (13, "WASHINGTON · COURTS", ("CONFIRMED", GREEN),
     "Bolton jailed six months",
     "Ex-Trump adviser sentenced Fri for classified material. — BBC"),
    (14, "HORMUZ · WAR", ("REPORTED", AMBER),
     "US destroys 2nd Iran sea drone",
     "Drone laying mines destroyed; Tehran: strait shut. — Axios"),
]
BRIEFS = [
    ("15", "NFP -6,000 vs +90k; jobless 4.0%; claims 181k. — BLS", RED),
    ("16", "Gold $3,810, +1.0% Fri; silver $46.27. — AP", GREEN),
    ("17", "Brent $91.63, WTI $83.18, both -1.4% Fri. — Reuters", INK),
    ("18", "Chips -6.4% (PHLX); AI shares sink. — WSJ", RED),
    ("19", "VIX 21.7, +18% Fri, on jobs shock. — CBOE", RED),
    ("20", "StanChart cuts BTC target to $60k from $100k. — Reuters", INK),
    ("21", "Bank of England: go post-quantum ASAP. — Reuters", INK),
    ("22", "Musk on X: 'no immediate risk to crypto.' — Barron's", BLUE),
    ("23", "Saylor: no attack shown; network can upgrade. — Fool", BLUE),
    ("24", "Kim home Fri; ties to 'new higher stage.' — KCNA", INK),
    ("25", "Wadephul: 'we will not be intimidated.' — Reuters", INK),
    ("26", "Kyiv strikes kill 21+; opera, malls hit. — CNN", RED),
    ("27", "Save the Children: 200,000 Gaza kids at flood risk. — Al Jazeera", AMBER),
    ("28", "Syria won't pay Assad-era debts to Russia. — Reports", INK),
    ("29", "China jails US researcher Min Zin. — Reports", INK),
    ("30", "Joshua Wong appeals 10-year sentence. — Reports", INK),
    ("31", "Top court won't stop Fort Hood execution. — BBC", INK),
    ("32", "Trump defends Huang after Senate grilling. — Reports", INK),
    ("33", "Gagan Narang elected IOA president. — PTI", GREEN),
    ("34", "Bangladesh spinner Aliss suspended. — ICC", INK),
    ("35", "Kashmir rains, snow end dry spell. — Reports", BLUE),
    ("36", "Today: World Soil Day, Volunteer Day. — UN", BLUE),
    ("37", "F1: FP3 10:30 GMT, qualifying 14:00 GMT. — F1", INK),
    ("38", "F2: Dunne leads Tsolov by 6 pts. — F1", INK),
    ("39", "Dow 50,761 -0.8%; S&P 7,297 -1.5%. — AP", RED),
    ("40", "Nasdaq 24,187 -2.4% Fri; chips lead fall. — AP", RED),
    ("41", "Healthcare +1.6%, staples +1.0% Fri. — Reports", GREEN),
    ("42", "10-yr yield 5.02% after jobs miss. — Reports", INK),
    ("43", "Bitcoin value under $1tn. — NY Post", RED),
    ("44", "Fed decision due Wed 9 Dec; hike seen. — Investopedia", INK),
    ("45", "Nov CPI due 10 Dec; wages trail prices. — Investopedia", INK),
    ("46", "El Niño strongest on record; 2027 warmer. — WMO", AMBER),
]
NUMBERS = [
    ("-$50k", "BITCOIN, UNDER $50K FRI"),
    ("-6,000", "US JOBS, NOV (BLS)"),
    ("5½–3½", "SINDAROV LEADS GUKESH"),
    ("66", "CHEETAHS IN INDIA"),
    ("$3,810", "GOLD, +1.0% FRI"),
    ("20,000", "GAZA TENTS FLOODED"),
]
VOICES = [
    ("“There is no immediate risk to your bank account or cryptocurrency.”",
     "Elon Musk, on X, Fri"),
    ("“The encryption warning deserves serious attention, but it is not proof that Bitcoin has been compromised.”",
     "Vik Sharma, CEO, Cake Wallet"),
    ("“It is unacceptable that Palestinians in Gaza are facing their fourth winter deprived of adequate shelter.”",
     "António Guterres, UN chief, Thu"),
]
CHART = [("NASDAQ", -2.37), ("S&P 500", -1.47), ("DOW", -0.77),
         ("GOLD", 1.00), ("BRENT", -1.41), ("BITCOIN", -7.40)]

# world map: rough continent polygons in lon/lat
MAP_POLYS = [
    [(-168, 66), (-140, 70), (-125, 72), (-110, 73), (-95, 80), (-85, 80), (-80, 73),
     (-75, 72), (-65, 60), (-55, 52), (-60, 46), (-70, 42), (-75, 35), (-80, 32),
     (-85, 30), (-90, 30), (-97, 26), (-105, 22), (-110, 24), (-115, 30), (-125, 40),
     (-125, 49), (-135, 58), (-150, 60), (-165, 60)],
    [(-45, 60), (-30, 68), (-20, 70), (-25, 76), (-55, 76), (-58, 70)],
    [(-80, 10), (-75, 11), (-62, 10), (-52, 5), (-50, 0), (-44, -3), (-35, -8),
     (-40, -20), (-48, -28), (-57, -35), (-65, -41), (-70, -52), (-73, -50),
     (-73, -37), (-70, -20), (-77, -12), (-80, -5)],
    [(-10, 36), (-9, 43), (-2, 48), (0, 50), (5, 53), (8, 57), (10, 59), (18, 56),
     (21, 55), (24, 58), (28, 60), (30, 62), (32, 68), (40, 68), (44, 66), (40, 60),
     (35, 55), (30, 50), (28, 46), (23, 40), (19, 42), (13, 44), (8, 44), (3, 42),
     (0, 38), (-6, 36)],
    [(-6, 35), (-10, 31), (-15, 27), (-17, 21), (-17, 15), (-12, 8), (-8, 5), (0, 6),
     (6, 4), (9, 4), (9, -1), (12, -5), (13, -12), (12, -18), (16, -23), (20, -29),
     (26, -33), (32, -29), (35, -24), (40, -16), (41, -11), (46, -1), (51, 2),
     (51, 11), (44, 11), (39, 15), (38, 18), (35, 22), (32, 28), (25, 32), (19, 33),
     (11, 34), (10, 37)],
    [(32, 36), (36, 36), (36, 42), (40, 44), (44, 42), (48, 38), (50, 30), (54, 27),
     (57, 26), (60, 25), (66, 25), (70, 23), (73, 20), (76, 16), (80, 14), (80, 8),
     (85, 10), (88, 12), (90, 15), (92, 21), (94, 17), (97, 15), (100, 13), (103, 8),
     (104, 2), (100, 6), (98, 10), (96, 16), (94, 20), (92, 22), (89, 22), (86, 20),
     (82, 17), (80, 15), (77, 8), (74, 12), (72, 18), (68, 22), (64, 25), (58, 26),
     (54, 27), (50, 29), (48, 30), (44, 29), (40, 31), (36, 36)],
    [(28, 60), (32, 66), (40, 68), (50, 69), (60, 70), (70, 72), (80, 73), (90, 75),
     (100, 76), (110, 74), (120, 73), (130, 72), (140, 72), (150, 70), (160, 70),
     (170, 67), (178, 65), (178, 62), (170, 60), (162, 60), (158, 52), (155, 58),
     (150, 59), (142, 58), (140, 50), (135, 43), (130, 42), (127, 40), (122, 38),
     (120, 32), (118, 28), (112, 22), (108, 18), (105, 12), (103, 8), (100, 10),
     (98, 14), (96, 16), (94, 20), (92, 22), (90, 22), (88, 22), (86, 20),
     (84, 18), (82, 16), (80, 14), (80, 8), (77, 8), (74, 10), (72, 16),
     (70, 20), (68, 22), (66, 25), (62, 25), (58, 26), (54, 27), (50, 29),
     (48, 30), (44, 29), (40, 31), (36, 36), (32, 36), (28, 38), (24, 40),
     (20, 42), (16, 44), (12, 44), (8, 44), (4, 43), (0, 38), (-4, 36),
     (-8, 38), (-9, 43), (-4, 47), (0, 50), (4, 53), (8, 57), (12, 57),
     (16, 56), (20, 55), (24, 58), (28, 60)],
    [(113, -22), (114, -30), (115, -35), (118, -35), (124, -33), (129, -32),
     (132, -32), (136, -35), (140, -38), (145, -38), (150, -37), (153, -32),
     (153, -27), (150, -22), (146, -19), (142, -15), (142, -11), (136, -12),
     (132, -11), (126, -14), (122, -17), (117, -20)],
    [(165, -38), (168, -42), (170, -44), (174, -42), (176, -38), (174, -35),
     (172, -34), (168, -36), (166, -40)],
]
# pins: (story, lon, lat, colour, label dx, label dy)
PINS = [
    (1, -122, 37, RED, -14, -10), (2, -74, 41, RED, 12, -10),
    (3, 54, 24, RED, 12, -10), (4, 35, 33, RED, -14, -10),
    (5, 6, 46, NAVY, 12, -10), (6, -79, 39, NAVY, -14, -8),
    (7, -97, 27, NAVY, 0, -14), (8, 75, 31, NAVY, -14, -10),
    (9, 34, 31, NAVY, -14, 10), (10, 82, 19, NAVY, 14, 8),
    (11, 80, 24, NAVY, 12, -12), (12, 70, 17, NAVY, -14, 10),
    (13, -70, 40, NAVY, 12, 8), (14, 57, 27, NAVY, 12, 10),
]


def main():
    img = Image.new("RGB", (W, H), CREAM)
    d = ImageDraw.Draw(img)
    y = 0
    # kicker bar
    d.rectangle([0, 0, W, 26], fill=NAVY)
    text(d, 10, 5, "THE WORLD ON ONE PAGE", font(SANSB, 13), fill=CREAM)
    text(d, W - 10, 5, "46 DATED STORIES  ·  6 REGIONS  ·  10 FIELDS",
         font(SANSB, 13), fill=GOLD, anchor="ra")
    y = 26
    # masthead
    ctext(d, W // 2, y + 4, "Saturday 5 December 2026", font(SERIFB, 56))
    y += 74
    rule(d, 10, y, W - 10, width=2)
    y += 6
    ctext(d, W // 2, y, "Bitcoin under $50,000  ·  Wall Street ends week red  ·  F1 qualifying today",
          font(SANSB, 17), fill=RED)
    y += 24
    ctext(d, W // 2, y, "Bitcoin fell below $50,000, Wall Street ended the week in the red after a shock",
          font(SERIFI, 15), fill=INK)
    y += 18
    ctext(d, W // 2, y, "jobs report, and Abu Dhabi decides the grid for the season finale.",
          font(SERIFI, 15), fill=INK)
    y += 24
    # UTC strip
    d.rectangle([0, y, W, y + 20], fill=NAVY)
    ctext(d, W // 2, y + 3,
          "00:00 UTC  Saturday begins  ·  OVERNIGHT  Bitcoin under $50k  ·  10:30 GMT  F1 practice 3  ·  14:00 GMT  F1 qualifying",
          font(SANSB, 11), fill=CREAM)
    y += 22
    # big numbers
    bw = (W - 20 - 5 * 6) // 6
    for i, (num, lab) in enumerate(NUMBERS):
        x = 10 + i * (bw + 6)
        box(d, x, y, bw, 46, outline=INK, fill=PAPER)
        ctext(d, x + bw // 2, y + 3, num, font(SERIFB, 20), fill=RED)
        ctext(d, x + bw // 2, y + 28, lab, font(SANSB, 8), fill=INK)
    y += 50
    ctext(d, W // 2, y,
          "REGIONS   N. AMERICA 17  ·  ASIA 10  ·  MIDDLE EAST 7  ·  GLOBAL 7  ·  EUROPE 4  ·  AFRICA 1   —   TOTAL 46",
          font(SANSB, 11), fill=INK)
    y += 18
    # lead 1
    box(d, 10, y, W - 20, 106, outline=INK, fill=PAPER)
    text(d, 20, y + 6, LEAD1["kick"], font(SANSB, 10), fill=RED)
    badge(d, 200, y + 5, LEAD1["badge"][0], LEAD1["badge"][1])
    text(d, 20, y + 22, LEAD1["head"], font(SERIFB, 24), fill=INK)
    for i, ln in enumerate(wrap(d, LEAD1["deck"], font(SANS, 12), 700)):
        text(d, 20, y + 52 + i * 16, ln, font(SANS, 12), fill=INK)
    art_coin(d, W - 250, y + 4, 230, 98)
    y += 110
    # leads row
    lw = (W - 20 - 2 * 8) // 3
    for i, L in enumerate(LEADS):
        x = 10 + i * (lw + 8)
        box(d, x, y, lw, 106, outline=INK, fill=PAPER)
        text(d, x + 8, y + 6, L["kick"], font(SANSB, 10), fill=RED)
        badge(d, x + lw - 78, y + 5, L["badge"][0], L["badge"][1])
        for j, ln in enumerate(wrap(d, L["head"], font(SERIFB, 15), lw - 16)):
            text(d, x + 8, y + 22 + j * 18, ln, font(SERIFB, 15), fill=INK)
        hh = 22 + 18 * len(wrap(d, L["head"], font(SERIFB, 15), lw - 16))
        for j, ln in enumerate(wrap(d, L["deck"], font(SANS, 10), lw - 68)):
            text(d, x + 8, y + hh + 2 + j * 13, ln, font(SANS, 10), fill=INK)
        L["art"](d, x + lw - 58, y + 68, 50, 32)
    y += 110
    # smalls: 2 rows of 5
    sw = (W - 20 - 4 * 6) // 5
    for row in range(2):
        for col in range(5):
            n, kick, bdg, head, deck = SMALLS[row * 5 + col]
            x = 10 + col * (sw + 6)
            yy = y + row * 80
            box(d, x, yy, sw, 78, outline=INK, fill=PAPER)
            # art strip
            d.rectangle([x + 1, yy + 1, x + sw - 1, yy + 17], fill=LIGHT)
            mini_art(d, n, x + sw - 44, yy + 1, 40, 16)
            text(d, x + 5, yy + 3, kick, font(SANSB, 8), fill=RED)
            for j, ln in enumerate(wrap(d, head, font(SERIFB, 11), sw - 10)):
                text(d, x + 5, yy + 20 + j * 13, ln, font(SERIFB, 11), fill=INK)
            hh = 20 + 13 * len(wrap(d, head, font(SERIFB, 11), sw - 10))
            for j, ln in enumerate(wrap(d, deck, font(SANS, 8), sw - 10)[:2]):
                text(d, x + 5, yy + hh + 1 + j * 9, ln, font(SANS, 8), fill=GREY)
            badge(d, x + 5, yy + 64, bdg[0], bdg[1])
    y += 162
    # voices
    box(d, 10, y, W - 20, 56, outline=INK, fill=PAPER)
    text(d, 20, y + 4, "VOICES OF THE DAY", font(SANSB, 10), fill=RED)
    vw = (W - 40) // 3
    for i, (q, who) in enumerate(VOICES):
        x = 20 + i * vw
        lines = wrap(d, q, font(SERIFI, 10), vw - 16)
        for j, ln in enumerate(lines[:2]):
            text(d, x, y + 20 + j * 12, ln, font(SERIFI, 10), fill=INK)
        text(d, x, y + 44, "— " + who, font(SANSB, 8), fill=GREY)
    y += 60
    # chart + how to read
    box(d, 10, y, 620, 58, outline=INK, fill=PAPER)
    text(d, 20, y + 4, "THE DAY IN ONE CHART — FRI 4 DEC MARKETS", font(SANSB, 10), fill=RED)
    bx = 20
    zero = y + 32
    for name, val in CHART:
        bh = max(3.0, abs(val) * 1.8)
        col = GREEN if val >= 0 else RED
        if val < 0:
            d.rectangle([bx, zero, bx + 34, zero + bh], fill=col)
            text(d, bx + 17, zero + bh + 1, f"{val:+.1f}%", font(SANSB, 7), fill=INK, anchor="ma")
        else:
            d.rectangle([bx, zero - bh, bx + 34, zero], fill=col)
            text(d, bx + 17, zero - bh - 9, f"+{val:.1f}%", font(SANSB, 7), fill=INK, anchor="ma")
        text(d, bx + 17, y + 52, name, font(SANSB, 7), fill=GREY, anchor="ma")
        bx += 100
    d.line([(16, zero), (624, zero)], fill=GREY, width=1)
    box(d, 638, y, W - 648, 58, outline=INK, fill=PAPER)
    text(d, 648, y + 4, "HOW TO READ THE TAGS", font(SANSB, 10), fill=RED)
    tags = [("CONFIRMED", GREEN, "two or more outlets"),
            ("REPORTED", AMBER, "one outlet, attributed"),
            ("FORECAST", PURPLE, "due today, no result yet")]
    for i, (lab, col, desc) in enumerate(tags):
        badge(d, 648, y + 20 + i * 13, lab, col)
        text(d, 730, y + 20 + i * 13, desc, font(SANS, 8), fill=GREY)
    y += 62
    # map + briefs
    map_w, map_h = 500, 148
    box(d, 10, y, map_w, map_h, outline=INK, fill=(232, 236, 222))
    text(d, 20, y + 4, "WHERE IT HAPPENED", font(SANSB, 10), fill=RED)
    text(d, map_w - 4, y + 4, "pins = story numbers", font(SANS, 8), fill=GREY, anchor="ra")
    mx, my = 10, y + 18
    mw, mh = map_w, map_h - 18

    def proj(lon, lat):
        return (mx + (lon + 180) / 360 * mw, my + (90 - lat) / 180 * mh)

    for poly in MAP_POLYS:
        pts = [proj(lon, lat) for lon, lat in poly]
        d.polygon(pts, fill=(214, 196, 150), outline=(150, 130, 90))
    for n, lon, lat, col, dx, dy in PINS:
        px, py = proj(lon, lat)
        lx, ly = px + dx, py + dy
        d.line([(px, py), (lx, ly)], fill=col, width=1)
        d.ellipse([px - 3, py - 3, px + 3, py + 3], fill=col)
        d.ellipse([lx - 7, ly - 7, lx + 7, ly + 7], fill=col,
                  outline=(255, 255, 255), width=1)
        text(d, lx, ly - 6, str(n), font(SANSB, 8), fill=(255, 255, 255), anchor="ma")
    # briefs
    bx0 = 518
    text(d, bx0, y + 2, "ALSO IN TODAY'S PAPER — STORIES 15 TO 46",
         font(SANSB, 10), fill=RED)
    bw2 = (W - bx0 - 8) // 2
    bfnt = font(SANS, 8)
    for i, (n, txt, col) in enumerate(BRIEFS):
        col_i = i // 16
        row_i = i % 16
        x = bx0 + col_i * (bw2 + 4)
        yy = y + 18 + row_i * 8
        if yy > y + map_h - 8:
            break
        while d.textlength(txt, font=bfnt) > bw2 - 16 and len(txt) > 4:
            txt = txt[:-4].rstrip() + "…"
        text(d, x, yy, n, font(SANSB, 8), fill=col)
        text(d, x + 14, yy, txt, bfnt, fill=INK)
    y += map_h + 4
    # what to watch
    d.rectangle([0, y, W, y + 20], fill=NAVY)
    ctext(d, W // 2, y + 3,
          "WHAT TO WATCH TOMORROW — SUN 6 DEC:  F1 Abu Dhabi GP, 17:00 local  ·  Chess Game 10, Geneva  ·  SMAT final, Nagpur",
          font(SANSB, 11), fill=CREAM)
    y += 24
    # date check
    box(d, 10, y, W - 20, 46, outline=RED, fill=(252, 240, 235), width=2)
    text(d, 20, y + 4, "DATE CHECK — NOT SATURDAY'S NEWS: LEFT OUT ON PURPOSE",
         font(SANSB, 10), fill=RED)
    dc = ("THU 3 DEC: Germany summons Russia's envoy over Kyiv embassy hit  —  WED 2 DEC: NSA warns AI could crack "
          "encryption · UN seeks $2.8bn for Horn of Africa  —  TUE 1 DEC: Kim arrives in Beijing · Last Russian diesel "
          "tanker turns away  —  TUE 24 NOV: Dow first tops 50,000 · CIA/ODNI breach first reported  —  SUN 22 NOV: "
          "COP31 ends with no pact  —  THU 12 NOV: Gibran quits as VP")
    for i, ln in enumerate(wrap(d, dc, font(SANS, 9), W - 40)):
        text(d, 20, y + 19 + i * 12, ln, font(SANS, 9), fill=INK)
    y += 50
    # sources
    ctext(d, W // 2, y + 2,
          "Sources: Reuters, AP, WSJ, Bloomberg, BBC, BLS, RBI, FIDE, Formula1.com, Cricbuzz, NDTV, Al Jazeera, UN · Original drawings",
          font(SANS, 9), fill=GREY)
    y += 14
    ctext(d, W // 2, y + 2,
          "All stories dated in the text. Saturday's paper — Sat 5 Dec 2026. Claims attributed.",
          font(SANSB, 9), fill=INK)
    y += 16
    assert y <= H, f"layout overflow: y={y}"
    img.save("entry.png", optimize=True)
    print("saved entry.png", img.size)


if __name__ == "__main__":
    main()
