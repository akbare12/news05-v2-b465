#!/usr/bin/env python3
"""Render the Saturday 5 December 2026 news poster (1024x1024) at build time."""
import os
from PIL import Image, ImageDraw, ImageFont

W = H = 1024
NAVY = (13, 27, 62)
NAVY2 = (20, 42, 92)
CREAM = (246, 241, 230)
PAPER = (255, 252, 244)
INK = (24, 26, 34)
GRAY = (96, 100, 112)
AMBER = (240, 165, 32)
RED = (190, 38, 44)
TEAL = (14, 116, 120)
GREEN = (34, 128, 74)
SKY = (168, 205, 232)
LAND = (120, 170, 120)
LINE = (205, 198, 180)

FONT_DIRS = ["/usr/share/fonts/truetype/dejavu/", "/usr/share/fonts/truetype/liberation/"]


def font(size, bold=False, serif=False):
    if serif:
        names = ["DejaVuSerif-Bold.ttf" if bold else "DejaVuSerif.ttf",
                 "LiberationSerif-Bold.ttf" if bold else "LiberationSerif-Regular.ttf"]
    else:
        names = ["DejaVuSans-Bold.ttf" if bold else "DejaVuSans.ttf",
                 "LiberationSans-Bold.ttf" if bold else "LiberationSans-Regular.ttf"]
    for d in FONT_DIRS:
        for n in names:
            p = os.path.join(d, n)
            if os.path.exists(p):
                return ImageFont.truetype(p, size)
    return ImageFont.load_default()


def wrap(draw, text, fnt, width):
    words, lines, cur = text.split(), [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if draw.textlength(trial, font=fnt) <= width or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def text_block(draw, x, y, text, fnt, width, fill=INK, leading=None, max_lines=9):
    leading = leading or int(fnt.size * 1.18)
    for line in wrap(draw, text, fnt, width)[:max_lines]:
        draw.text((x, y), line, font=fnt, fill=fill)
        y += leading
    return y


def chip(draw, x, y, num, color=RED):
    draw.ellipse([x, y, x + 24, y + 24], fill=color)
    s = str(num)
    f = font(13, bold=True)
    draw.text((x + 12 - draw.textlength(s, font=f) / 2, y + 4), s, font=f, fill=(255, 255, 255))


def pill(draw, x, y, label):
    colors = {"CONFIRMED": GREEN, "REPORTED": (176, 116, 10), "CLAIM": RED}
    f = font(9, bold=True)
    w = draw.textlength(label, font=f) + 14
    draw.rounded_rectangle([x, y, x + w, y + 16], radius=8, fill=colors.get(label, GRAY))
    draw.text((x + 7, y + 3), label, font=f, fill=(255, 255, 255))
    return x + w


def scene(draw, kind, x, y, w, h):
    """Small drawn scene panel; kind selects the motif."""
    draw.rounded_rectangle([x, y, x + w, y + h], radius=6, fill=SKY)
    ground = y + h - max(8, h // 6)
    draw.rectangle([x, ground, x + w, y + h], fill=(96, 140, 92))
    cx = x + w // 2
    if kind == "court":
        draw.polygon([(x + 12, y + 18), (cx, y + 6), (x + w - 12, y + 18)], fill=NAVY)
        for i in range(5):
            px = x + 16 + i * (w - 32) // 4
            draw.rectangle([px - 3, y + 20, px + 3, ground - 4], fill=PAPER)
        draw.rectangle([cx - 1, y + 6, cx + 1, y + 26], fill=INK)
        draw.rectangle([cx + 1, y + 6, cx + 17, y + 14], fill=RED)
    elif kind == "mine":
        draw.polygon([(x + 4, ground), (x + w // 3, y + 12), (x + w // 2, ground)], fill=(120, 96, 78))
        draw.polygon([(x + w // 3, ground), (x + 2 * w // 3, y + 8), (x + w - 6, ground)], fill=(150, 118, 92))
        draw.rectangle([cx - 14, ground - 16, cx + 14, ground], fill=(70, 58, 48))
        draw.ellipse([cx - 6, ground - 10, cx + 6, ground + 2], fill=(30, 26, 22))
    elif kind == "dam":
        draw.rectangle([x + 8, ground - 22, x + w - 8, ground], fill=(150, 156, 166))
        for i in range(4):
            px = x + 16 + i * (w - 32) // 3
            draw.line([px, ground - 22, px, ground], fill=(110, 116, 126), width=3)
        draw.rectangle([x, ground, x + w, y + h], fill=(70, 130, 190))
        for dx, dy in [(18, 12), (w // 2, 8), (w - 22, 14)]:
            draw.line([x + dx - 7, y + dy, x + dx + 7, y + dy], fill=INK, width=2)
            draw.ellipse([x + dx - 3, y + dy - 3, x + dx + 3, y + dy + 3], fill=RED)
    elif kind == "ballot":
        draw.rectangle([cx - 20, y + 16, cx + 20, ground], fill=(210, 180, 120), outline=INK)
        draw.rectangle([cx - 12, y + 12, cx + 12, y + 17], fill=INK)
        draw.ellipse([cx - 6, y + 2, cx + 6, y + 14], fill=AMBER, outline=INK)
        draw.ellipse([cx - 5, ground - 14, cx + 5, ground - 4], fill=TEAL)
    elif kind == "missile":
        draw.polygon([(x + 10, ground - 6), (x + w - 18, y + 10), (x + w - 8, y + 20),
                      (x + 22, ground)], fill=(220, 224, 230), outline=INK)
        draw.polygon([(x + 10, ground - 6), (x + 4, ground + 2), (x + 22, ground)], fill=AMBER)
        draw.ellipse([x + w - 34, y + 8, x + w - 24, y + 18], fill=RED)
    elif kind == "tent":
        draw.polygon([(x + 8, ground), (cx, y + 14), (x + w - 8, ground)], fill=(226, 220, 200), outline=INK)
        draw.polygon([(cx - 8, ground), (cx, y + 26), (cx + 8, ground)], fill=(90, 80, 64))
        for i in range(6):
            px = x + 8 + i * (w - 16) // 5
            draw.line([px, y + 4, px - 4, y + 16], fill=(70, 110, 190), width=2)
        draw.rectangle([x, ground, x + w, y + h], fill=(90, 140, 200))
    elif kind == "dome":
        r = min(26, w // 3)
        top = y + max(4, h // 8)
        draw.pieslice([cx - r, top, cx + r, top + 2 * r], 180, 360, fill=TEAL)
        draw.rectangle([cx - r, top + r, cx + r, ground], fill=(232, 224, 204), outline=INK)
        for i in range(3):
            px = cx - r + 6 + i * max(8, (2 * r - 12) // 2)
            draw.rectangle([px, top + r + 4, px + 6, ground - 3], fill=NAVY2)
    elif kind == "convoy":
        for i in range(3):
            px = x + 8 + i * (w - 16) // 3
            draw.rounded_rectangle([px, ground - 18, px + 26, ground - 4], radius=4, fill=NAVY2)
            draw.ellipse([px + 3, ground - 7, px + 10, ground], fill=INK)
            draw.ellipse([px + 16, ground - 7, px + 23, ground], fill=INK)
    elif kind == "tanker":
        draw.polygon([(x + 8, ground - 8), (x + w - 8, ground - 8), (x + w - 20, ground + 4),
                      (x + 20, ground + 4)], fill=(60, 66, 80))
        draw.rectangle([x + 16, ground - 20, x + w - 30, ground - 8], fill=(180, 60, 50))
        draw.rectangle([x + w - 28, ground - 28, x + w - 16, ground - 8], fill=PAPER, outline=INK)
        draw.rectangle([x, ground + 4, x + w, y + h], fill=(70, 130, 190))
    elif kind == "race":
        draw.rectangle([x, ground - 4, x + w, y + h], fill=(70, 70, 78))
        draw.rounded_rectangle([x + 10, ground - 20, x + w - 12, ground - 8], radius=6, fill=RED)
        draw.polygon([(cx - 8, ground - 20), (cx + 2, ground - 30), (cx + 16, ground - 20)], fill=NAVY)
        draw.ellipse([x + 16, ground - 12, x + 30, ground + 2], fill=INK)
        draw.ellipse([x + w - 32, ground - 12, x + w - 18, ground + 2], fill=INK)
    elif kind == "football":
        draw.rectangle([x, y + h // 2, x + w, y + h], fill=(52, 140, 74))
        draw.ellipse([cx - 13, y + 10, cx + 13, y + 36], fill=(255, 255, 255), outline=INK)
        draw.polygon([(cx, y + 17), (cx + 7, y + 23), (cx + 4, y + 31), (cx - 4, y + 31),
                      (cx - 7, y + 23)], fill=INK)
    elif kind == "fire":
        draw.ellipse([x + 8, y + 6, x + 34, y + 32], fill=AMBER)
        draw.polygon([(cx, y + 12), (cx + 14, ground), (cx - 14, ground)], fill=RED)
        draw.polygon([(cx, y + 26), (cx + 8, ground), (cx - 8, ground)], fill=AMBER)
        draw.line([x + w - 30, y + 10, x + w - 12, y + 28], fill=RED, width=4)
        draw.ellipse([x + w - 32, y + 8, x + w - 10, y + 30], outline=RED, width=3)
    else:  # plane
        draw.polygon([(x + 8, ground - 14), (x + w - 10, ground - 22), (x + w - 4, ground - 16),
                      (x + 16, ground - 6)], fill=(235, 238, 242), outline=INK)
        draw.polygon([(cx, ground - 18), (cx + 12, ground - 32), (cx + 20, ground - 18)], fill=TEAL)
        draw.line([x + 10, ground + 2, x + w - 14, ground + 2], fill=GRAY, width=2)


HEROES = [
    (1, "USA · MILITARY JUSTICE", "court",
     "USA executes Nidal Hasan by firing squad",
     "Executed at 19:17 UTC — the first US military execution since 1961.",
     "Ends a decades-long death-row case and revives debate over military capital punishment.",
     "US Army / wire reports", "CONFIRMED"),
    (2, "PAKISTAN · REKO DIQ", "mine",
     "Reko Diq siege ends: 8 hostages dead",
     "7 gunmen killed as the mine siege ended; 1,000+ people evacuated.",
     "A flagship copper-gold project faces a hard security reckoning.",
     "Pakistani officials / wire reports", "CONFIRMED"),
    (3, "UKRAINE · WAR", "dam",
     "Ukraine strikes kill 12+; Kaniv dam road shut",
     "123 drones and 25 cruise missiles in the overnight barrage.",
     "Energy and river crossings stay in the crosshairs as winter deepens.",
     "Ukrainian officials / wire reports", "REPORTED"),
]

CARDS = [
    (4, "ballot", "Gambia votes with marbles", "Barrow seeks a new term; 1.15M voters, 7 candidates.", "Election officials", "CONFIRMED"),
    (5, "missile", "Houthi missile toward Riyadh", "A launch toward the Saudi capital was reported.", "Regional reports", "REPORTED"),
    (6, "tent", "Gaza tents flood in rain", "Displaced families bailed out flooded shelters.", "Aid groups / wire", "REPORTED"),
    (7, "dome", "Doha Forum opens", "Leaders gathered in Qatar for diplomacy talks.", "Forum organisers", "CONFIRMED"),
    (8, "convoy", "Machado convoy in Venezuela", "Opposition figure Machado travelled by convoy.", "Wire reports", "REPORTED"),
    (9, "tanker", "Iran IRGC: 5 tankers seized", "Tehran's IRGC claimed five tankers were taken.", "IRGC statement", "CLAIM"),
    (10, "race", "Hadjar takes pole position", "Hadjar topped qualifying to start first.", "Race timing", "CONFIRMED"),
    (11, "football", "Chelsea 3-0 Liverpool", "Chelsea swept Liverpool aside by three goals.", "Match reports", "CONFIRMED"),
    (12, "fire", "Sydney fire bans near 40C", "Total fire bans as heat neared 40 degrees.", "Weather bureau", "CONFIRMED"),
    (13, "plane", "SpiceJet halts flights", "The Indian carrier paused operations.", "Airline / wire", "REPORTED"),
]

ALSO = [
    (14, "Bitcoin $40.8-42k; $4.3B liquidations", "Markets whipsawed.", "Markets"),
    (15, "Tianwen-2 targets Kamo'oalewa", "Asteroid mission presses on.", "Space agencies"),
    (16, "Congo fighting near Uvira", "Clashes reported in the east.", "Wire reports"),
    (17, "New Zealand recount ordered", "Tight result, recount set.", "Electoral officials"),
    (18, "Greece cyber hit on tax portal", "Tax services disrupted online.", "BBC"),
    (19, "Bolivia diesel strike bites", "Fuel protests bite.", "Wire reports"),
    (20, "Uganda bus crash: 10 dead", "A highway crash killed ten people.", "Police / wire"),
    (21, "Italy: Meloni sets agenda", "Premier sets priorities.", "Italian press"),
    (22, "Lebanon: Hezbollah vows response", "The group pledged retaliation.", "Regional reports"),
    (23, "India: Modi hosts summit", "Leaders meet for talks.", "Indian officials"),
    (24, "Ukraine ZNPP on diesel: IAEA", "Plant on generators.", "IAEA"),
    (25, "Mauritania boat capsizes", "A boat overturned off the coast.", "AFP"),
    (26, "Brazil: Bolsonaro sentence", "Sentence set by court.", "Brazilian courts"),
    (27, "Chess: Sindarov v Gukesh", "A marquee clash on the board.", "FIDE"),
    (28, "SpaceX launches NROL-132", "Security payload lifts off.", "SpaceX / NRO"),
    (29, "Uganda / Sudan RSF spillover", "RSF border tensions.", "Regional reports"),
    (30, "Germany: Mercedes 7B deal", "A 7-billion deal was announced.", "Company reports"),
    (31, "France eases tourist visas", "Visas eased for visitors.", "French officials"),
    (32, "Wall St stress test results", "Banks face annual check.", "US regulators"),
]

KPIS = [("12+", "Ukraine deaths", "3"), ("8", "Reko Diq hostages", "2"),
        ("1961", "last US military execution", "1"), ("123", "drones over Ukraine", "3"),
        ("7", "Gambia candidates", "4"), ("1.15M", "Gambia voters", "4"),
        ("5", "tankers, IRGC CLAIM", "9")]

TIMELINE = [("19:17 UTC", "Hasan executed (1)"), ("SATURDAY", "Reko Diq siege ends (2)"),
            ("OVERNIGHT", "123 drones + 25 missiles (3)"), ("VOTING DAY", "Gambia marble ballot (4)"),
            ("QUALIFYING", "Hadjar on pole (10)"), ("FULL TIME", "Chelsea 3-0 Liverpool (11)")]

# pin positions as fractions of the map box, stories 1-13
PINS = {1: (.16, .30), 2: (.66, .30), 3: (.55, .20), 4: (.40, .46), 5: (.565, .44),
        6: (.53, .33), 7: (.60, .40), 8: (.24, .52), 9: (.625, .35), 10: (.645, .45),
        11: (.455, .22), 12: (.86, .78), 13: (.70, .40)}


def draw_map(draw, x, y, w, h):
    draw.rounded_rectangle([x, y, x + w, y + h], radius=8, fill=(196, 222, 240), outline=LINE)
    draw.text((x + 10, y + 6), "WORLD MAP · STORIES 1-13", font=font(11, bold=True), fill=NAVY)
    continents = [
        [(.04, .18), (.20, .10), (.28, .20), (.24, .36), (.16, .42), (.08, .34)],          # N America
        [(.20, .48), (.28, .50), (.27, .68), (.22, .82), (.18, .66)],                      # S America
        [(.43, .16), (.52, .12), (.54, .24), (.47, .30), (.43, .26)],                      # Europe
        [(.43, .34), (.55, .32), (.58, .48), (.52, .68), (.46, .60), (.42, .46)],          # Africa
        [(.55, .14), (.78, .10), (.86, .24), (.76, .40), (.64, .46), (.56, .30)],          # Asia
        [(.78, .62), (.90, .60), (.92, .76), (.82, .82), (.77, .72)],                      # Australia
    ]
    for poly in continents:
        draw.polygon([(x + px * w, y + 22 + py * (h - 30)) for px, py in poly],
                     fill=LAND, outline=(84, 128, 84))
    for num, (px, py) in PINS.items():
        cx, cy = x + px * w, y + 22 + py * (h - 30)
        draw.ellipse([cx - 9, cy - 9, cx + 9, cy + 9], fill=RED, outline=(255, 255, 255), width=2)
        s, f = str(num), font(10, bold=True)
        draw.text((cx - draw.textlength(s, font=f) / 2, cy - 6), s, font=f, fill=(255, 255, 255))


def render(path):
    img = Image.new("RGB", (W, H), CREAM)
    d = ImageDraw.Draw(img)

    # masthead
    d.rectangle([0, 0, W, 92], fill=AMBER)
    d.text((18, 10), "THE DAILY WORLD", font=font(15, bold=True), fill=RED)
    d.text((18, 30), "Saturday 5 December 2026", font=font(40, bold=True, serif=True), fill=NAVY)
    d.ellipse([884, 8, 1012, 86], fill=NAVY)
    d.text((908, 22), "32 STORIES", font=font(16, bold=True), fill=AMBER)
    d.text((900, 44), "6 CONTINENTS", font=font(13, bold=True), fill=(255, 255, 255))
    d.text((724, 18), "13 drawn scenes", font=font(14, bold=True), fill=NAVY)
    d.text((724, 40), "map · date check · KPI", font=font(12), fill=(90, 60, 10))

    # ticker
    d.rectangle([0, 92, W, 118], fill=NAVY)
    ticker = ("HASAN EXECUTED 19:17 UTC  •  REKO DIQ SIEGE ENDS, 8 HOSTAGES DEAD  •  "
              "UKRAINE: 12+ KILLED  •  GAMBIA VOTES")
    d.text((14, 98), ticker, font=font(14, bold=True), fill=AMBER)

    # hero trio
    for i, (num, kicker, kind, head, body, why, source, status) in enumerate(HEROES):
        x = 10 + i * 338
        d.rounded_rectangle([x, 126, x + 330, 350], radius=10, fill=PAPER, outline=LINE)
        chip(d, x + 10, 134, num)
        d.text((x + 42, 138), kicker, font=font(12, bold=True), fill=TEAL)
        scene(d, kind, x + 10, 164, 310, 62)
        y = text_block(d, x + 10, 232, head, font(19, bold=True, serif=True), 310, leading=22, max_lines=2)
        y = text_block(d, x + 10, max(y, 276), body, font(12), 310, fill=(52, 54, 64), leading=15, max_lines=2)
        y = text_block(d, x + 10, 302, "WHY IT MATTERS: " + why, font(10, bold=True), 310,
                       fill=NAVY2, leading=12, max_lines=2)
        pill(d, x + 10, 328, status)
        d.text((x + 104, 330), source, font=font(10), fill=GRAY)

    # ALSO panel, left column, stories 14-32
    d.rounded_rectangle([10, 358, 330, 886], radius=10, fill=NAVY, outline=NAVY)
    d.text((20, 364), "ALSO TODAY · 14-32", font=font(14, bold=True), fill=AMBER)
    y = 388
    for num, head, detail, source in ALSO:
        chip(d, 20, y, num, color=RED)
        text_block(d, 52, y - 1, head, font(12, bold=True), 268, fill=(255, 255, 255),
                   leading=14, max_lines=1)
        d.text((52, y + 14), detail, font=font(10), fill=SKY)
        sw = d.textlength(source, font=font(10, bold=True))
        d.text((322 - sw, y + 14), source, font=font(10, bold=True), fill=AMBER)
        y += 26

    # ten cards, stories 4-13
    for i, (num, kind, head, body, source, status) in enumerate(CARDS):
        x = 338 + (i % 2) * 342
        y = 358 + (i // 2) * 57
        d.rounded_rectangle([x, y, x + 334, y + 52], radius=8, fill=PAPER, outline=LINE)
        scene(d, kind, x + 6, y + 6, 62, 40)
        chip(d, x + 74, y + 6, num, color=NAVY2)
        text_block(d, x + 104, y + 5, head, font(13, bold=True), 224, leading=15, max_lines=1)
        text_block(d, x + 74, y + 26, body, font(10), 168, fill=(52, 54, 64), leading=11, max_lines=2)
        pill(d, x + 248, y + 32, status)

    # UTC timeline
    d.rounded_rectangle([338, 648, 642, 762], radius=10, fill=NAVY, outline=NAVY)
    d.text((350, 654), "UTC TIMELINE · SATURDAY", font=font(13, bold=True), fill=AMBER)
    y = 676
    for when, what in TIMELINE:
        d.text((350, y), when, font=font(11, bold=True), fill=SKY)
        d.text((452, y), what, font=font(11), fill=(255, 255, 255))
        y += 14

    # date check, two lines
    d.rounded_rectangle([338, 770, 642, 886], radius=10, fill=(255, 244, 214), outline=AMBER)
    d.text((350, 778), "DATE CHECK", font=font(14, bold=True), fill=RED)
    text_block(d, 350, 800,
               "Edition dated Saturday 5 December 2026; every story above is from this date.",
               font(12), 280, leading=15, max_lines=2)
    text_block(d, 350, 836,
               "Left out as 4 Dec: F-16, Fujian 26, Bolton, jobs -6,000, Tunisia, Sarov.",
               font(12, bold=True), 280, fill=NAVY, leading=15, max_lines=2)

    # world map lower-right
    draw_map(d, 650, 648, 364, 238)

    # KPI strip along the bottom
    d.rectangle([0, 894, W, 958], fill=NAVY2)
    kw = W // len(KPIS)
    for i, (value, label, sup) in enumerate(KPIS):
        x = i * kw
        if i:
            d.line([x, 902, x, 950], fill=(70, 96, 150), width=2)
        d.text((x + 12, 900), value, font=font(26, bold=True), fill=(255, 255, 255))
        vw = d.textlength(value, font=font(26, bold=True))
        d.text((x + 14 + vw, 900), sup, font=font(13, bold=True), fill=AMBER)
        text_block(d, x + 12, 932, label, font(10), kw - 18, fill=SKY, leading=11, max_lines=2)

    # footer legend
    d.rectangle([0, 958, W, H], fill=CREAM)
    x = 14
    for label, meaning in [("CONFIRMED", "verified"), ("REPORTED", "single-source"),
                           ("CLAIM", "asserted, unverified")]:
        x = pill(d, x, 968, label) + 6
        d.text((x, 970), meaning, font=font(11), fill=INK)
        x += d.textlength(meaning, font=font(11)) + 22
    d.text((14, 992), "32 dated, sourced stories · 6 continents · 13 drawn scenes · "
                      "superscripts in the KPI strip point to story numbers.",
           font=font(12, bold=True), fill=NAVY)

    img.save(path)
    return path


if __name__ == "__main__":
    here = os.path.dirname(os.path.abspath(__file__))
    print(render(os.path.join(here, "entry.png")))
