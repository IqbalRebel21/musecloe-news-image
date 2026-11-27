#!/usr/bin/env python3
"""Draw 'The World in One Day - Friday 27 November 2026' as a 1024x1024
newspaper front page. Rendered at 2x and downscaled for crisp text.
Deterministic: no network, no randomness, no timestamps in the image."""
import textwrap
from PIL import Image, ImageDraw, ImageFont

S = 2                      # supersample factor
W, H = 1024, 1024
NAVY = (22, 35, 63)
NAVY2 = (15, 24, 48)
CREAM = (246, 241, 227)
PAPER = (251, 248, 239)
RED = (164, 30, 34)
GOLD = (201, 162, 39)
GOLD_L = (232, 199, 102)
INK = (28, 28, 28)
GREY = (90, 90, 90)
LINE = (180, 172, 150)
WHITE = (255, 255, 255)

FDIR = "/usr/share/fonts/truetype/"
SERIF_B = FDIR + "liberation/LiberationSerif-Bold.ttf"
SERIF = FDIR + "liberation/LiberationSerif-Regular.ttf"
SERIF_I = FDIR + "liberation/LiberationSerif-Italic.ttf"
SANS_B = FDIR + "liberation/LiberationSans-Bold.ttf"
SANS = FDIR + "liberation/LiberationSans-Regular.ttf"
SANS_I = FDIR + "liberation/LiberationSans-Italic.ttf"
DJVU_B = FDIR + "dejavu/DejaVuSans-Bold.ttf"

def F(path, size):
    return ImageFont.truetype(path, int(size * S))

def wrap(draw, text, font, max_w):
    """Greedy word wrap to pixel width (in 1024 coords)."""
    words = text.split()
    lines, cur = [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if draw.textlength(t, font=font) <= max_w * S:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines

def draw_lines(draw, lines, font, x, y, max_w, lh, fill=INK, align="left"):
    for ln in lines:
        if align == "center":
            w = draw.textlength(ln, font=font)
            draw.text(((x + max_w / 2) * S - w / 2, y * S), ln, font=font, fill=fill)
        else:
            draw.text((x * S, y * S), ln, font=font, fill=fill)
        y += lh
    return y

def pill(draw, x, y, text, font, bg, fg=WHITE, pad=7, h=20):
    w = draw.textlength(text, font=font) / S + pad * 2
    draw.rounded_rectangle([x * S, y * S, (x + w) * S, (y + h) * S],
                           radius=10 * S, fill=bg)
    draw.text(((x + pad) * S, (y + h / 2) * S), text, font=font, fill=fg,
              anchor="lm")
    return w

# ---------------------------------------------------------------- scenes
def scene(draw, kind, x, y, w, h):
    """Flat illustration inside box (x,y,w,h) in 1024 coords."""
    x0, y0, x1, y1 = x * S, y * S, (x + w) * S, (y + h) * S
    d = draw
    if kind == "kuwait":  # dusk, building, drone, sun
        d.rectangle([x0, y0, x1, y1], fill=(224, 150, 62))
        d.rectangle([x0, y1 - h * S * 0.28, x1, y1], fill=(196, 120, 48))
        d.ellipse([x1 - w * S * 0.28, y0 + h * S * 0.12, x1 - w * S * 0.06, y0 + h * S * 0.42],
                  fill=(245, 214, 130))
        d.rectangle([x0 + w * S * 0.10, y1 - h * S * 0.62, x0 + w * S * 0.34, y1 - h * S * 0.28],
                    fill=(70, 52, 40))
        d.rectangle([x0 + w * S * 0.16, y1 - h * S * 0.78, x0 + w * S * 0.19, y1 - h * S * 0.62],
                    fill=(70, 52, 40))
        cx, cy = x0 + w * S * 0.58, y0 + h * S * 0.34
        d.ellipse([cx - 16 * S, cy - 5 * S, cx + 16 * S, cy + 5 * S], fill=(40, 36, 32))
        d.line([cx - 26 * S, cy - 8 * S, cx + 26 * S, cy - 8 * S], fill=(40, 36, 32), width=2 * S)
        d.line([cx, cy + 5 * S, cx, cy + 16 * S], fill=(40, 36, 32), width=2 * S)
    elif kind == "storm":  # dark sky, rain, lightning
        d.rectangle([x0, y0, x1, y1], fill=(38, 52, 84))
        d.ellipse([x0 + w * S * 0.08, y0 + h * S * 0.06, x0 + w * S * 0.48, y0 + h * S * 0.34],
                  fill=(24, 34, 60))
        d.ellipse([x0 + w * S * 0.52, y0 + h * S * 0.02, x0 + w * S * 0.92, y0 + h * S * 0.30],
                  fill=(24, 34, 60))
        bx, by = x0 + w * S * 0.52, y0 + h * S * 0.30
        d.polygon([(bx, by), (bx - 12 * S, by + 34 * S), (bx - 2 * S, by + 34 * S),
                   (bx - 16 * S, by + 66 * S), (bx + 8 * S, by + 30 * S),
                   (bx - 2 * S, by + 30 * S)], fill=(250, 210, 60))
        for i in range(7):
            rx = x0 + (i + 0.5) * w * S / 7
            d.line([rx, y0 + h * S * 0.55, rx - 6 * S, y0 + h * S * 0.85],
                   fill=(160, 190, 230), width=2 * S)
    elif kind == "cyber":  # laptop with warning
        d.rectangle([x0, y0, x1, y1], fill=(233, 230, 222))
        d.rounded_rectangle([x0 + w * S * 0.22, y0 + h * S * 0.18, x0 + w * S * 0.78, y0 + h * S * 0.72],
                            radius=6 * S, fill=(30, 38, 58))
        d.rectangle([x0 + w * S * 0.16, y0 + h * S * 0.72, x0 + w * S * 0.84, y0 + h * S * 0.80],
                    fill=(90, 96, 110))
        cx, cy = x0 + w * S * 0.50, y0 + h * S * 0.45
        d.ellipse([cx - 20 * S, cy - 20 * S, cx + 20 * S, cy + 20 * S], fill=(200, 40, 40))
        d.rectangle([cx - 3 * S, cy - 12 * S, cx + 3 * S, cy + 4 * S], fill=WHITE)
        d.ellipse([cx - 3 * S, cy + 8 * S, cx + 3 * S, cy + 14 * S], fill=WHITE)
    elif kind == "kyiv":  # skyline, alert
        d.rectangle([x0, y0, x1, y1], fill=(70, 96, 140))
        for i, bh in enumerate((0.55, 0.75, 0.5, 0.85, 0.6)):
            bx = x0 + i * w * S / 5
            d.rectangle([bx + 3 * S, y1 - bh * h * S, bx + w * S / 5 - 3 * S, y1], fill=(40, 58, 90))
        d.ellipse([x1 - w * S * 0.22, y0 + h * S * 0.10, x1 - w * S * 0.06, y0 + h * S * 0.32],
                  fill=(240, 230, 200))
    elif kind == "ibiza":  # sea, capsized tanker
        d.rectangle([x0, y0, x1, y1], fill=(120, 170, 205))
        d.rectangle([x0, y0 + h * S * 0.55, x1, y1], fill=(52, 110, 150))
        d.polygon([(x0 + w * S * 0.30, y0 + h * S * 0.55), (x0 + w * S * 0.70, y0 + h * S * 0.55),
                   (x0 + w * S * 0.62, y0 + h * S * 0.38), (x0 + w * S * 0.38, y0 + h * S * 0.38)],
                  fill=(120, 40, 30))
        d.rectangle([x0 + w * S * 0.38, y0 + h * S * 0.30, x0 + w * S * 0.62, y0 + h * S * 0.38],
                    fill=(90, 30, 24))
        for i in range(3):
            wy = y0 + h * S * (0.68 + i * 0.12)
            d.arc([x0 + w * S * 0.1, wy, x0 + w * S * 0.9, wy + 14 * S], 0, 180,
                  fill=(200, 225, 240), width=2 * S)
    elif kind == "migration":  # bar chart 944 / 204 / 77
        d.rectangle([x0, y0, x1, y1], fill=(233, 230, 222))
        base = y1 - 8 * S
        vals = [(944, (120, 120, 120)), (204, (90, 90, 90)), (77, (164, 30, 34))]
        bw = w * S / 4
        for i, (v, col) in enumerate(vals):
            bh = (v / 944) * (h * S * 0.72)
            bx = x0 + (i + 0.5) * bw
            d.rectangle([bx - bw * 0.32, base - bh, bx + bw * 0.32, base], fill=col)
        d.line([x0 + 4 * S, base, x1 - 4 * S, base], fill=INK, width=1 * S)
    elif kind == "paris":  # courthouse + scales
        d.rectangle([x0, y0, x1, y1], fill=(226, 220, 205))
        d.polygon([(x0 + w * S * 0.15, y0 + h * S * 0.30), (x0 + w * S * 0.85, y0 + h * S * 0.30),
                   (x0 + w * S * 0.50, y0 + h * S * 0.08)], fill=(120, 110, 90))
        d.rectangle([x0 + w * S * 0.18, y0 + h * S * 0.30, x0 + w * S * 0.82, y0 + h * S * 0.38],
                    fill=(150, 140, 118))
        for i in range(4):
            cx = x0 + (0.26 + i * 0.16) * w * S
            d.rectangle([cx - 3 * S, y0 + h * S * 0.38, cx + 3 * S, y0 + h * S * 0.82],
                        fill=(150, 140, 118))
        d.rectangle([x0 + w * S * 0.15, y0 + h * S * 0.82, x0 + w * S * 0.85, y0 + h * S * 0.90],
                    fill=(120, 110, 90))
    elif kind == "hongkong":  # night skyline, lit windows
        d.rectangle([x0, y0, x1, y1], fill=(24, 28, 48))
        d.ellipse([x1 - w * S * 0.24, y0 + h * S * 0.08, x1 - w * S * 0.08, y0 + h * S * 0.28],
                  fill=(240, 230, 190))
        for i, bh in enumerate((0.5, 0.8, 0.62, 0.9, 0.55)):
            bx = x0 + i * w * S / 5
            d.rectangle([bx + 2 * S, y1 - bh * h * S, bx + w * S / 5 - 2 * S, y1], fill=(12, 16, 30))
            for wy in range(2):
                for wx in range(2):
                    d.rectangle([bx + (4 + wx * 8) * S, y1 - bh * h * S + (6 + wy * 12) * S,
                                 bx + (8 + wx * 8) * S, y1 - bh * h * S + (10 + wy * 12) * S],
                                fill=(250, 200, 80))
    elif kind == "tube":  # underground roundel
        d.rectangle([x0, y0, x1, y1], fill=(233, 230, 222))
        cx, cy = x0 + w * S * 0.5, y0 + h * S * 0.48
        r = h * S * 0.34
        d.ellipse([cx - r, cy - r, cx + r, cy + r], outline=(200, 30, 30), width=5 * S)
        d.rectangle([cx - w * S * 0.36, cy - 6 * S, cx + w * S * 0.36, cy + 6 * S], fill=(30, 60, 140))
    elif kind == "bamako":  # desert, sun
        d.rectangle([x0, y0, x1, y1], fill=(232, 196, 130))
        d.ellipse([x0 + w * S * 0.68, y0 + h * S * 0.10, x0 + w * S * 0.90, y0 + h * S * 0.38],
                  fill=(245, 180, 60))
        d.polygon([(x0, y1), (x0 + w * S * 0.35, y0 + h * S * 0.55),
                   (x0 + w * S * 0.70, y1)], fill=(196, 150, 90))
        d.rectangle([x0 + w * S * 0.08, y1 - h * S * 0.30, x0 + w * S * 0.26, y1 - h * S * 0.16],
                    fill=(120, 90, 60))
    elif kind == "berlin":  # dome
        d.rectangle([x0, y0, x1, y1], fill=(210, 205, 190))
        d.rectangle([x0 + w * S * 0.14, y0 + h * S * 0.55, x0 + w * S * 0.86, y0 + h * S * 0.92],
                    fill=(140, 132, 112))
        d.pieslice([x0 + w * S * 0.30, y0 + h * S * 0.10, x0 + w * S * 0.70, y0 + h * S * 0.62],
                   180, 360, fill=(110, 104, 88))
        d.rectangle([x0 + w * S * 0.47, y0 + h * S * 0.02, x0 + w * S * 0.53, y0 + h * S * 0.14],
                    fill=(110, 104, 88))
    elif kind == "chess":  # board + knight
        d.rectangle([x0, y0, x1, y1], fill=(240, 232, 210))
        sq = min(w, h) * S / 4
        ox, oy = x0 + (w * S - sq * 4) / 2, y0 + (h * S - sq * 4) / 2
        for r in range(4):
            for c in range(4):
                if (r + c) % 2 == 0:
                    d.rectangle([ox + c * sq, oy + r * sq, ox + (c + 1) * sq, oy + (r + 1) * sq],
                                fill=(60, 48, 36))
        f = F(DJVU_B, 26)
        d.text((ox + 1.5 * sq, oy + 1.5 * sq), "\u265e", font=f, fill=(20, 20, 20), anchor="mm")
        d.text((ox + 2.5 * sq, oy + 0.5 * sq), "\u265c", font=f, fill=(20, 20, 20), anchor="mm")
    elif kind == "shopping":  # bags + %
        d.rectangle([x0, y0, x1, y1], fill=(178, 34, 34))
        for i, bx in enumerate((0.24, 0.52)):
            d.rectangle([x0 + bx * w * S, y0 + h * S * 0.42, x0 + (bx + 0.22) * w * S, y0 + h * S * 0.86],
                        fill=(255, 255, 255) if i == 0 else (245, 210, 90))
            d.arc([x0 + (bx + 0.04) * w * S, y0 + h * S * 0.26, x0 + (bx + 0.18) * w * S, y0 + h * S * 0.52],
                  180, 360, fill=(255, 255, 255), width=2 * S)
        f = F(SANS_B, 22)
        d.text((x0 + w * S * 0.82, y0 + h * S * 0.30), "%", font=f, fill=(255, 220, 80), anchor="mm")
    elif kind == "kim":  # rocket
        d.rectangle([x0, y0, x1, y1], fill=(30, 34, 58))
        for i in range(14):
            d.ellipse([x0 + (i * 13 % int(w * S)), y0 + (i * 7 % int(h * S)),
                       x0 + (i * 13 % int(w * S)) + 2 * S, y0 + (i * 7 % int(h * S)) + 2 * S],
                      fill=WHITE)
        cx = x0 + w * S * 0.5
        d.polygon([(cx, y0 + h * S * 0.12), (cx - 10 * S, y0 + h * S * 0.42),
                   (cx + 10 * S, y0 + h * S * 0.42)], fill=(220, 220, 220))
        d.rectangle([cx - 10 * S, y0 + h * S * 0.42, cx + 10 * S, y0 + h * S * 0.66],
                    fill=(200, 40, 40))
        d.polygon([(cx - 10 * S, y0 + h * S * 0.60), (cx - 20 * S, y0 + h * S * 0.78),
                   (cx - 10 * S, y0 + h * S * 0.72)], fill=(220, 220, 220))
        d.polygon([(cx + 10 * S, y0 + h * S * 0.60), (cx + 20 * S, y0 + h * S * 0.78),
                   (cx + 10 * S, y0 + h * S * 0.72)], fill=(220, 220, 220))
        d.polygon([(cx - 6 * S, y0 + h * S * 0.66), (cx + 6 * S, y0 + h * S * 0.66),
                   (cx, y0 + h * S * 0.92)], fill=(250, 180, 60))

# ---------------------------------------------------------------- stories
# Pictured stories: (num, city, tag, scene, headline, body, source, badge)
HEROES = [
    (1, "KUWAIT CITY", "DRONE STRIKE", "kuwait",
     "Kuwait says Iranian drone killed two Italians",
     "Two Rheinmetall technicians die at an air-defence site; Tehran denies any role.",
     "Reuters \u00b7 BBC", "REPORTED"),
    (2, "NEW YORK", "STORM", "storm",
     "Thanksgiving storm cuts power to 900,000+",
     "Winds to 70 mph flood the East Coast; 2,200 flights delayed, 400 cancelled.",
     "Reuters \u00b7 AP", "REPORTED"),
    (3, "LONDON", "CYBER", "cyber",
     "Cyber incident knocks UK benefits systems offline",
     "DWP takes pension and benefit sites down; payments unaffected.",
     "BBC \u00b7 Guardian", "OFFICIAL"),
]
MEDIUM = [
    (4, "KYIV", "WAR", "kyiv",
     "Zelenskyy warns of grid attack",
     "Russia readies a new massive strike; Kyiv braces for blackouts.", "AP \u00b7 BBC", "ONGOING"),
    (5, "IBIZA", "DISASTER", "ibiza",
     "Tanker capsizes off Ibiza",
     "7,000 tonnes of diesel at risk; one crew member dies.", "BBC", "REPORTED"),
    (6, "LONDON", "MIGRATION", "migration",
     "UK net migration at lowest since 1997",
     "Net arrivals hit 77,000, down from 204,000.", "ONS \u00b7 Reuters", "REPORTED"),
    (7, "PARIS", "TRIAL", "paris",
     "Depardieu to stand trial over 2018 rape",
     "A Paris court orders the actor to face trial; he denies the charge.", "AP", "REPORTED"),
    (8, "HONG KONG", "ANNIVERSARY", "hongkong",
     "Hong Kong marks tower-fire anniversary",
     "Flowers and prayers for 168 dead; no ceremony held.", "AP", "REPORTED"),
    (9, "LONDON", "STRIKE", "tube",
     "Tube drivers begin eight days of strikes",
     "Drivers walk out for the first of eight strike days.", "Reuters", "REPORTED"),
    (10, "BAMAKO", "WAR", "bamako",
     "300+ Russians killed backing Mali\u2019s junta",
     "Leaked records list 349 deaths as Moscow props up the junta.", "Guardian", "REPORTED"),
    (11, "BERLIN", "PLOT", "berlin",
     "Germany arrests two Iraqis over synagogue plot",
     "Police say the men planned an attack on a synagogue in the capital.", "AP", "REPORTED"),
    (12, "GENEVA", "CHESS", "chess",
     "Gukesh, Sindarov draw Game 3, 1.5\u20131.5",
     "A 60-move Berlin marathon leaves the match level at the rest day.", "Chess.com", "REPORTED"),
    (13, "NEW YORK", "SHOPPING", "shopping",
     "Black Friday shoppers chase essentials",
     "Buyers pick up gifts and basics as deals run deeper than last year.", "Adobe", "FORECAST"),
]
# Also-listed stories 14-40: (num, city, text)
ALSO = [
    (14, "Brussels", "EU split over \u20ac45bn loan"),
    (15, "Paris", "Sarkozy faces tampering trial"),
    (16, "Helsinki", "Five nations buy BAE vehicles"),
    (17, "Kyiv", "Russian strikes hit industry"),
    (18, "Nevinnomyssk", "Drones hit chemical plant"),
    (19, "Tehran", "Iran arrests activist Mahmoudi"),
    (20, "Jerusalem", "Judges query Netanyahu charges"),
    (21, "Kinshasa", "Ebola cases pass 12,000"),
    (22, "Jakarta", "EU\u2013Indonesia finalise trade pact"),
    (23, "Kathmandu", "Nepal: 4,000 landslide dead"),
    (24, "Washington", "Trump seeks \u2018fake\u2019 GDP probe"),
    (25, "Atlanta", "Judge halts Georgia records order"),
    (26, "Wellington", "Luxon\u2019s bloc wins 65 of 130"),
    (27, "Christchurch", "India chase first Test win"),
    (28, "Seoul", "Six fishermen sent back North"),
    (29, "Taipei", "Last day of campaigning"),
    (30, "Riyadh", "Houthi projectile hits refinery"),
    (31, "Pyongyang", "Kim vows bigger arsenal"),
    (32, "Tokyo", "Inflation 2.9%, BOJ rise odds firm"),
    (33, "Berlin", "Bundestag passes \u20ac556bn budget"),
    (34, "Brisbane", "England rout Australia for 108"),
    (35, "Washington", "Musk: 2 shares per US child"),
    (36, "Ottawa", "Top court rules on Quebec symbols"),
    (37, "Madrid", "Campaigning ends before snap vote"),
    (38, "Pretoria", "Ramaphosa report buried"),
    (39, "Mogadishu", "Cabinet backs poll law changes"),
    (40, "Space", "SpaceX cleared for 1m satellites"),
]
NUMBERS = [
    ("900,000+", "left without power by the storm"),
    ("2", "killed in the Kuwait drone attack"),
    ("7,000 tonnes", "of diesel aboard the tanker off Ibiza"),
    ("\u20ac45bn", "the Ukraine loan splitting EU leaders"),
    ("77,000", "UK net migration, lowest since 1997"),
]
REGIONS = [("EUROPE", 15, (43, 76, 126)), ("MIDDLE EAST", 4, (138, 109, 27)),
           ("AFRICA", 4, (122, 74, 158)), ("ASIA", 7, (46, 125, 91)),
           ("AMERICAS", 6, (176, 58, 46)), ("OCEANIA", 3, (46, 125, 138)),
           ("WORLD", 1, (90, 90, 90))]
TIMELINE = [("00:26", "Chess Game 3 drawn"), ("01:49", "Musk\u2019s SpaceX gift"),
            ("02:03", "Kuwait strike kills two"), ("06:31", "Kospi closes +4.3%"),
            ("08:14", "DWP goes offline"), ("12:00", "Gaza strikes kill 10"),
            ("13:54", "Bundestag budget")]

# ---------------------------------------------------------------- page
def main():
    img = Image.new("RGB", (W * S, H * S), PAPER)
    d = ImageDraw.Draw(img)
    MX = 8  # margin

    # top bar
    d.rectangle([0, 0, W * S, 26 * S], fill=NAVY)
    f_top = F(SANS_B, 12)
    d.text((MX * S, 13 * S), "THE WORLD IN ONE DAY", font=f_top, fill=GOLD_L, anchor="lm")
    t = "40 STORIES \u00b7 7 REGIONS"
    d.text(((W - MX) * S, 13 * S), t, font=f_top, fill=GOLD_L, anchor="rm")

    # masthead
    f_date = F(SERIF_B, 62)
    d.text((W * S / 2, 62 * S), "Friday 27 November 2026", font=f_date, fill=NAVY, anchor="mm")

    # subhead
    f_sub = F(SERIF_I, 16)
    d.text((W * S / 2, 110 * S),
           "Kuwait drone strike kills two Italians \u00b7 Storm cuts power to 900,000+ \u00b7 UK benefits systems knocked offline",
           font=f_sub, fill=RED, anchor="mm")

    # region chips
    f_chip = F(SANS_B, 11)
    total_w = 0
    widths = []
    for name, n, col in REGIONS:
        w = d.textlength(f"{name} {n}", font=f_chip) / S + 16
        widths.append(w)
        total_w += w + 6
    total_w -= 6
    x = (W - total_w) / 2
    for (name, n, col), w in zip(REGIONS, widths):
        d.rounded_rectangle([x * S, 124 * S, (x + w) * S, 144 * S], radius=10 * S, fill=col)
        d.text(((x + w / 2) * S, 134 * S), f"{name} {n}", font=f_chip, fill=WHITE, anchor="mm")
        x += w + 6

    # timeline strip
    d.rectangle([0, 150 * S, W * S, 168 * S], fill=NAVY2)
    f_tl = F(SANS_B, 10)
    f_tl2 = F(SANS, 10)
    x = MX
    d.text((x * S, 159 * S), "THE DAY IN UTC", font=f_tl, fill=GOLD_L, anchor="lm")
    x += d.textlength("THE DAY IN UTC  ", font=f_tl) / S
    for tm, ev in TIMELINE:
        d.text((x * S, 159 * S), tm, font=f_tl, fill=GOLD_L, anchor="lm")
        x += d.textlength(tm + " ", font=f_tl) / S
        d.text((x * S, 159 * S), ev, font=f_tl2, fill=WHITE, anchor="lm")
        x += d.textlength(ev + "   ", font=f_tl2) / S

    # hero row: 3 cards + numbers sidebar
    hero_y, hero_h = 174, 250
    hero_w = 228
    side_w = 300
    gap = 8
    xs = [MX + i * (hero_w + gap) for i in range(3)]
    side_x = MX + 3 * (hero_w + gap)
    f_city = F(SANS_B, 11)
    f_tag = F(SANS_B, 10)
    f_h1 = F(SERIF_B, 19)
    f_b1 = F(SANS, 11.5)
    f_src = F(SANS, 9)
    f_badge = F(SANS_B, 8.5)
    for (num, city, tag, kind, head, body, src, badge), x in zip(HEROES, xs):
        d.rectangle([x * S, hero_y * S, (x + hero_w) * S, (hero_y + hero_h) * S],
                    fill=WHITE, outline=LINE, width=1 * S)
        scene(d, kind, x + 1, hero_y + 1, hero_w - 2, 112)
        d.ellipse([(x + hero_w - 26) * S, (hero_y + 8) * S, (x + hero_w - 6) * S, (hero_y + 28) * S],
                  fill=RED)
        f_num = F(SANS_B, 12)
        d.text(((x + hero_w - 16) * S, (hero_y + 18) * S), str(num), font=f_num,
               fill=WHITE, anchor="mm")
        ty = hero_y + 126
        d.text((x * S + 8 * S, ty * S), city, font=f_city, fill=INK, anchor="la")
        tw = d.textlength(tag, font=f_tag)
        d.text(((x + hero_w - 8) * S, ty * S), tag, font=f_tag, fill=RED, anchor="ra")
        d.line([(x + 8) * S, (ty + 16) * S, (x + hero_w - 8) * S, (ty + 16) * S], fill=LINE, width=1 * S)
        lines = wrap(d, head, f_h1, hero_w - 16)
        y = draw_lines(d, lines[:3], f_h1, x + 8, ty + 20, hero_w - 16, 21)
        lines = wrap(d, body, f_b1, hero_w - 16)
        draw_lines(d, lines[:2], f_b1, x + 8, y + 2, hero_w - 16, 13.5, fill=(60, 60, 60))
        by = hero_y + hero_h - 16
        d.text((x * S + 8 * S, by * S), src, font=f_src, fill=GREY, anchor="la")
        bw = d.textlength(badge, font=f_badge) / S + 10
        d.rounded_rectangle([(x + hero_w - 8 - bw) * S, (by - 7) * S, (x + hero_w - 8) * S, (by + 7) * S],
                            radius=6 * S, fill=(201, 162, 39))
        d.text(((x + hero_w - 8 - bw / 2) * S, by * S), badge, font=f_badge, fill=NAVY, anchor="mm")

    # numbers sidebar
    d.rectangle([side_x * S, hero_y * S, (side_x + side_w) * S, (hero_y + hero_h) * S], fill=NAVY)
    f_nhead = F(SANS_B, 12)
    d.text(((side_x + 12) * S, (hero_y + 14) * S), "THE DAY IN NUMBERS", font=f_nhead,
           fill=GOLD_L, anchor="la")
    f_nbig = F(SERIF_B, 22)
    f_nsm = F(SANS, 10.5)
    y = hero_y + 32
    for big, small in NUMBERS:
        d.text(((side_x + 12) * S, y * S), big, font=f_nbig, fill=WHITE, anchor="la")
        y += 25
        d.text(((side_x + 12) * S, y * S), small, font=f_nsm, fill=(200, 205, 220), anchor="la")
        y += 14
        d.line([(side_x + 12) * S, y * S, (side_x + side_w - 12) * S, y * S],
               fill=(70, 82, 120), width=1 * S)
        y += 6

    # medium rows
    def medium_row(y0, cards):
        mh = 180
        cw = 195
        f_mc = F(SANS_B, 10)
        f_mt = F(SANS_B, 9)
        f_mh = F(SERIF_B, 13.5)
        f_mb = F(SANS, 10)
        f_ms = F(SANS, 8)
        f_mbd = F(SANS_B, 8)
        for (num, city, tag, kind, head, body, src, badge), i in zip(cards, range(5)):
            x = MX + i * (cw + gap)
            d.rectangle([x * S, y0 * S, (x + cw) * S, (y0 + mh) * S],
                        fill=WHITE, outline=LINE, width=1 * S)
            scene(d, kind, x + 1, y0 + 1, cw - 2, 56)
            d.ellipse([(x + cw - 22) * S, (y0 + 6) * S, (x + cw - 6) * S, (y0 + 22) * S], fill=RED)
            f_mn = F(SANS_B, 10)
            d.text(((x + cw - 14) * S, (y0 + 14) * S), str(num), font=f_mn, fill=WHITE, anchor="mm")
            ty = y0 + 62
            d.text((x * S + 7 * S, ty * S), city, font=f_mc, fill=INK, anchor="la")
            d.text(((x + cw - 7) * S, ty * S), tag, font=f_mt, fill=RED, anchor="ra")
            lines = wrap(d, head, f_mh, cw - 14)
            yy = draw_lines(d, lines[:3], f_mh, x + 7, ty + 15, cw - 14, 15.5)
            lines = wrap(d, body, f_mb, cw - 14)
            draw_lines(d, lines[:2], f_mb, x + 7, yy + 1, cw - 14, 12, fill=(60, 60, 60))
            by = y0 + mh - 13
            d.text((x * S + 7 * S, by * S), src, font=f_ms, fill=GREY, anchor="la")
            bw = d.textlength(badge, font=f_mbd) / S + 8
            d.rounded_rectangle([(x + cw - 7 - bw) * S, (by - 6) * S, (x + cw - 7) * S, (by + 6) * S],
                                radius=5 * S, fill=(201, 162, 39))
            d.text(((x + cw - 7 - bw / 2) * S, by * S), badge, font=f_mbd, fill=NAVY, anchor="mm")

    medium_row(432, MEDIUM[:5])
    medium_row(620, MEDIUM[5:])

    # bottom: also-list + map
    by0 = 808
    d.line([MX * S, by0 * S, (W - MX) * S, by0 * S], fill=RED, width=2 * S)
    f_sec = F(SANS_B, 12)
    d.text((MX * S, (by0 + 6) * S), "ALSO ON FRIDAY 27 NOVEMBER", font=f_sec, fill=INK, anchor="la")
    f_item = F(SANS, 9)
    cols = [ALSO[i::3] for i in range(3)]
    col_w = 218
    for ci, col in enumerate(cols):
        x = MX + ci * col_w
        y = by0 + 24
        for num, city, text in col:
            line = f"{num}  {city} \u2014 {text}"
            ls = wrap(d, line, f_item, col_w - 6)
            y = draw_lines(d, ls[:2], f_item, x, y, col_w - 6, 11.5)
            y += 1
    # map
    map_x, map_w = 672, 344
    d.rectangle([map_x * S, (by0 + 6) * S, (map_x + map_w) * S, (by0 + 150) * S], fill=NAVY)
    d.text(((map_x + 10) * S, (by0 + 12) * S), "WHERE IT HAPPENED", font=f_sec, fill=GOLD_L, anchor="la")
    d.text(((map_x + map_w - 10) * S, (by0 + 12) * S), "pins = story numbers", font=F(SANS_I, 9),
           fill=(200, 205, 220), anchor="ra")
    # schematic continents (flat blobs)
    C = (214, 200, 150)
    mx, my = map_x * S, (by0 + 30) * S
    mw, mh = map_w * S, 116 * S
    def blob(pts):
        d.polygon([(mx + px * mw / 344, my + py * mh / 116) for px, py in pts], fill=C)
    blob([(15, 20), (60, 8), (110, 14), (135, 32), (100, 48), (55, 44), (25, 36)])  # N America
    blob([(52, 56), (82, 50), (98, 66), (82, 92), (58, 76)])                         # S America
    blob([(150, 22), (188, 10), (208, 24), (196, 46), (162, 40)])                     # Europe
    blob([(198, 50), (226, 46), (238, 64), (216, 84), (198, 68)])                     # Africa
    blob([(228, 12), (292, 6), (328, 20), (316, 44), (268, 42), (238, 28)])           # Asia
    blob([(302, 72), (326, 68), (336, 84), (314, 94), (298, 82)])                     # Oceania
    d.text((mx + 8 * S, my + mh - 10 * S), "ATLANTIC", font=F(SANS, 8), fill=(140, 150, 180), anchor="la")
    d.text((mx + mw - 8 * S, my + mh - 10 * S), "PACIFIC", font=F(SANS, 8), fill=(140, 150, 180), anchor="ra")
    pins = {1: (212, 32), 2: (52, 28), 3: (168, 28), 5: (172, 36),
            8: (288, 28), 10: (212, 60), 26: (322, 82)}
    f_pin = F(SANS_B, 8)
    for n, (px, py) in pins.items():
        cx, cy = mx + px * mw / 344, my + py * mh / 116
        d.ellipse([cx - 6 * S, cy - 6 * S, cx + 6 * S, cy + 6 * S], fill=RED, outline=WHITE, width=1 * S)
        d.text((cx, cy), str(n), font=f_pin, fill=WHITE, anchor="mm")

    # date check strip
    dy = 966
    d.rectangle([MX * S, dy * S, (W - MX) * S, (dy + 40) * S], outline=RED, width=2 * S, fill=(255, 244, 240))
    f_dc = F(SANS_B, 10)
    f_dct = F(SANS, 10)
    d.text(((MX + 8) * S, (dy + 6) * S), "DATE CHECK", font=f_dc, fill=RED, anchor="la")
    d.text(((MX + 78) * S, (dy + 6) * S),
           "Every story here happened, or was first reported, on Friday 27 November 2026 (in any time zone).",
           font=f_dct, fill=INK, anchor="la")
    d.text(((MX + 8) * S, (dy + 22) * S), "LEFT OUT \u2014 earlier dates:",
           font=f_dc, fill=RED, anchor="la")
    d.text(((MX + 148) * S, (dy + 22) * S),
           "Macy\u2019s parade postponed (26 Nov) \u00b7 Bangkok refinery blast (26 Nov) \u00b7 Cairo tanker fire (25 Nov) \u00b7 Trump India tariff (26 Nov)",
           font=f_dct, fill=INK, anchor="la")

    # sources
    f_src2 = F(SANS, 8.5)
    d.text((MX * S, 1012 * S),
           "Sources: Reuters \u00b7 BBC \u00b7 AP \u00b7 AFP \u00b7 ONS \u00b7 Guardian \u00b7 Chess.com \u00b7 PowerOutage.us \u00b7 KCNA \u00b7 DWP \u00b7 Electoral Commission \u2014 Scenes are drawn illustrations, not photographs.",
           font=f_src2, fill=GREY, anchor="la")

    img = img.resize((W, H), Image.LANCZOS)
    img.save("entry.jpg", quality=88, optimize=True)
    import os
    print("saved entry.jpg", os.path.getsize("entry.jpg"), "bytes")

if __name__ == "__main__":
    main()
