# THE WORLD — Saturday 5 December 2026
# Bold modern tabloid front page: one day's world news in a single image.
# Drawn from scratch with PIL. Deterministic: no network, no clock, no random.
# Writes entry.png to $MAKEFUN_OUTPUT_DIR (default /output/entry.png)
# and also to entry.png beside this file when run locally.

import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024

FONT_DIR = "/usr/share/fonts/truetype/dejavu"


def font(name, size):
    return ImageFont.truetype(os.path.join(FONT_DIR, name), size)


F_BOLD = lambda s: font("DejaVuSans-Bold.ttf", s)          # noqa: E731
F_REG = lambda s: font("DejaVuSans.ttf", s)                # noqa: E731
F_SERIF_B = lambda s: font("DejaVuSerif-Bold.ttf", s)      # noqa: E731

INK = (17, 17, 20)
PAPER = (255, 255, 255)
RED = (210, 31, 43)
MAROON = (110, 15, 28)
GOLD = (242, 183, 5)
GREY = (110, 110, 118)


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap to pixel width; returns list of lines."""
    words = text.split()
    lines, cur = [], ""
    for word in words:
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= max_w or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def draw_text_block(draw, x, y, lines, fnt, fill, leading):
    for line in lines:
        draw.text((x, y), line, font=fnt, fill=fill)
        y += leading
    return y


# ---------------------------------------------------------------- stories
# Each story: (headline, detail, source). All first reported 5 Dec 2026.
# Details are kept short on purpose so every panel fits its box.

HERO = (
    "HOSTAGES SEIZED AT REKO DIQ MINE",
    "BLF militants stormed the copper-gold mine in Balochistan at dawn, "
    "taking 20+ employees hostage — including at least two Australians — "
    "and killing several. PM Sharif says freeing them is the top priority.",
    "Xinhua",
)

TOP5 = [
    ("US F-16 CRASHES NEAR HORMUZ",
     "Jet crashed Friday near Hormuz; pilot ejected off Oman, rescued "
     "by a US drone boat. (WION)",
     "WION"),
    ("MISSILE HITS KYIV MALL",
     "Russian strike on the Oasis mall killed at least 4 and wounded 12, "
     "officials said. (OneTurn)",
     "OneTurn"),
    ("TUNNEL FIRE KILLS 22 IN CHINA",
     "Truck fire in a Fujian highway tunnel killed at least 22; state "
     "media say 26. (Xinhua)",
     "Xinhua"),
    ("62 KILLED IN PAPUA UNREST",
     "Unrest in Indonesia's Papua region has killed at least 62 people "
     "this week. (Business Standard)",
     "Business Standard"),
    ("FLOODS SWAMP GAZA TENT CAMPS",
     "Floods damaged 2,800+ shelters in Gaza's tent camps as winter "
     "storms hit. (WION)",
     "WION"),
]

PANELS = [
    ("MIDDLE EAST & GULF", (142, 31, 47), [
        ("US DESTROYS 2ND IRANIAN SEA DRONE",
         "CENTCOM destroyed a sea drone suspected of laying mines in "
         "Hormuz — the second in a week. (WION)", "WION"),
        ("VANCE MEETS GULF OFFICIALS",
         "Vice President Vance met Qatari and Emirati officials as "
         "tensions ran high. (OneTurn)", "OneTurn"),
        ("IRAN SIGNALS OPENNESS TO TALKS",
         "President Pezeshkian signalled openness to negotiations at "
         "the ECO summit. (Business Standard)", "Business Standard"),
        ("IRAN CLAIMS FRIENDLY FIRE",
         "Tehran claims the F-16 that crashed near Hormuz was downed "
         "by friendly fire. (Inshorts)", "Inshorts"),
    ]),
    ("EUROPE", (31, 78, 121), [
        ("BRITAIN, FRANCE DENY PHONE CALL",
         "London and Paris deny a purported call on Ukraine; Russia "
         "summoned both envoys. (WION)", "WION"),
        ("EISENKOT REJECTS UNITY OFFER",
         "Gadi Eisenkot rejected Netanyahu's last-minute unity offer. "
         "(OneTurn)", "OneTurn"),
        ("5 DIE IN SAROV NUCLEAR CENTRE FIRE",
         "A fire at Russia's nuclear research centre in Sarov killed "
         "five people. (Xinhua)", "Xinhua"),
        ("LAGARDE ELECTED WEF CHAIR",
         "Christine Lagarde was elected chair of the World Economic "
         "Forum. (Business Standard)", "Business Standard"),
    ]),
    ("THE AMERICAS", (14, 107, 79), [
        ("LEAFLETS DROPPED OVER HAVANA", "", "OneTurn"),
        ("FORT HOOD EXECUTION CLEARED", "", "WION"),
        ("BOLTON GETS 6 MONTHS", "", "Business Standard"),
        ("WORLD'S LARGEST CROSSING OPENS", "", "Inshorts"),
        ("NYC CHEF DIES AFTER SUBWAY BEATING", "", "OneTurn"),
        ("KENNEDY CENTER MAY CLOSE 2 YEARS", "", "WION"),
    ]),
    ("MARKETS & MONEY", (122, 92, 0), [
        ("S&P 500 FALLS 1.47%",
         "US stocks fell on AI worries; the S&P 500 dropped 1.47%. "
         "(Business Standard)", "Business Standard"),
        ("NIKKEI SLIDES 2.7%",
         "Japan's Nikkei fell 2.7% as the AI sell-off spread to Asia. "
         "(OneTurn)", "OneTurn"),
        ("NVIDIA TRANSCRIPT RELEASED",
         "A House panel released a 253-page transcript of Nvidia CEO "
         "Jensen Huang's testimony. (WION)", "WION"),
        ("US EMPLOYERS CUT 6,000 JOBS",
         "American employers cut 6,000 jobs in November, data showed. "
         "(Business Standard)", "Business Standard"),
    ]),
]

BOTTOM = [
    ("ASIA, AFRICA & HEALTH", (91, 45, 142), [
        ("3 JAILED FOR LIFE OVER ABBY CHOI MURDER",
         "A Hong Kong court jailed three relatives for life for the "
         "murder of Abby Choi. (WION)", "WION"),
        ("EBOLA CASES PASS 12,500",
         "Africa CDC: the Ebola outbreak has passed 12,500 cases. "
         "(Xinhua)", "Xinhua"),
        ("EBOLA DEATH TOLL 6,166",
         "Africa CDC put Ebola deaths at 6,166 on Thursday. (Xinhua)",
         "Xinhua"),
        ("US MEASLES CASES TRIPLE",
         "US measles hit 6,943 cases in 2026 — three times the 2025 "
         "total, CDC said. (OneTurn)", "OneTurn"),
        ("MENINGITIS RISING IN GAZA CAMPS",
         "Meningitis rising in Gaza's flooded tent camps. "
         "(Business Standard)", "Business Standard"),
    ]),
    ("WORLD IN BRIEF", (51, 58, 69), [
        ("UN CHIEF RACE: 8 CANDIDATES",
         "Eight candidates are in the race, with divisions among the "
         "veto powers. (OneTurn)", "OneTurn"),
        ("WALTZ NAMED PRESS SECRETARY",
         "Trump named Mike Waltz press secretary; he starts 1 January "
         "2027. (WION)", "WION"),
        ("TRUMP: PILOT 'IN GREAT SHAPE'",
         "Trump confirmed the rescued F-16 pilot is 'in great shape'. "
         "(Inshorts)", "Inshorts"),
        ("CHELSEA v LIVERPOOL LEAD SATURDAY FIXTURES",
         "Chelsea v Liverpool headline Saturday's Premier League "
         "fixtures. (Business Standard)", "Business Standard"),
        ("GLOBAL GROWTH 3.2% IN 2026",
         "The OECD says the world economy grew 3.2% in 2026. "
         "(Xinhua)", "Xinhua"),
    ]),
]


def story_count():
    return 1 + len(TOP5) + sum(len(p[2]) for p in PANELS) + \
        sum(len(p[2]) for p in BOTTOM)


# ---------------------------------------------------------------- drawing

def draw_masthead(img, draw):
    draw.rectangle([0, 0, W, 100], fill=INK)
    draw.rectangle([0, 0, W, 6], fill=RED)
    draw.text((24, 22), "THE WORLD", font=F_SERIF_B(58), fill=PAPER)
    draw.text((24, 82), "ONE DAY  •  ONE PAGE  •  EVERY STORY THAT MATTERED",
              font=F_BOLD(11), fill=(200, 200, 205))
    draw.text((W - 24, 24), "SATURDAY", font=F_BOLD(24), fill=GOLD,
              anchor="ra")
    draw.text((W - 24, 54), "5 DECEMBER 2026", font=F_BOLD(24), fill=PAPER,
              anchor="ra")
    draw.text((W - 24, 82), "34 STORIES  •  ALL REPORTED TODAY",
              font=F_BOLD(11), fill=(200, 200, 205), anchor="ra")
    draw.rectangle([0, 100, W, 104], fill=RED)


def draw_hero_scene(draw, x0, y0, x1, y1):
    """Stylised flat-colour mine scene: dusk sky, desert mountains,
    terraced open pit, haul road, truck, helicopter, warning sign."""
    draw.rectangle([x0, y0, x1, y1], fill=(58, 10, 16))
    draw.rectangle([x0, y0, x1, y0 + 64], fill=(94, 22, 30))
    # sun disc
    draw.ellipse([x1 - 116, y0 + 16, x1 - 60, y0 + 72], fill=GOLD)
    # broad desert mountains
    draw.polygon([(x0, y0 + 168), (x0 + 110, y0 + 66),
                  (x0 + 250, y0 + 168)], fill=(150, 96, 44))
    draw.polygon([(x0 + 180, y0 + 168), (x0 + 300, y0 + 46),
                  (x1, y0 + 168)], fill=(122, 74, 34))
    # open pit: wide trapezoid narrowing downwards, with terrace lines
    pit_top, pit_bot = y0 + 168, y1 - 6
    draw.polygon([(x0 + 12, pit_top), (x0 + 348, pit_top),
                  (x0 + 296, pit_bot), (x0 + 64, pit_bot)],
                 fill=(140, 96, 50))
    for frac in (0.28, 0.54, 0.78):
        ty = pit_top + (pit_bot - pit_top) * frac
        lx = (x0 + 12) + ((x0 + 64) - (x0 + 12)) * frac
        rx = (x0 + 348) + ((x0 + 296) - (x0 + 348)) * frac
        draw.line([lx, ty, rx, ty], fill=(104, 66, 32), width=5)
    # haul road from bottom-left into the pit
    draw.polygon([(x0 + 8, y1), (x0 + 96, pit_top + 30),
                  (x0 + 122, pit_top + 30), (x0 + 52, y1)],
                 fill=(210, 170, 100))
    # dump truck on the road, clear of the pit
    tx, ty = x0 + 18, y1 - 36
    draw.rectangle([tx, ty, tx + 66, ty + 17], fill=(230, 230, 230))
    draw.rectangle([tx + 47, ty - 13, tx + 66, ty], fill=(230, 230, 230))
    draw.ellipse([tx + 7, ty + 15, tx + 21, ty + 29], fill=INK)
    draw.ellipse([tx + 43, ty + 15, tx + 57, ty + 29], fill=INK)
    # helicopter silhouette, upper left of the scene
    hx, hy = x0 + 28, y0 + 26
    draw.ellipse([hx, hy, hx + 66, hy + 15], fill=INK)
    draw.rectangle([hx + 62, hy + 5, hx + 104, hy + 9], fill=INK)
    draw.rectangle([hx + 28, hy - 8, hx + 32, hy], fill=INK)
    draw.rectangle([hx - 4, hy + 5, hx + 70, hy + 8], fill=INK)
    # warning sign, bottom-right corner
    sx, sy = x1 - 62, y1 - 48
    draw.rectangle([sx, sy, sx + 50, sy + 38], fill=GOLD)
    draw.rectangle([sx + 4, sy + 4, sx + 46, sy + 34], outline=INK, width=2)
    draw.text((sx + 25, sy + 19), "!", font=F_BOLD(24), fill=INK,
              anchor="mm")


def draw_hero(img, draw):
    y0, y1 = 104, 380
    draw.rectangle([0, y0, W, y1], fill=MAROON)
    # gold chip, sized to fit its text (176px wide at 12pt)
    draw.rectangle([24, y0 + 16, 228, y0 + 40], fill=GOLD)
    draw.text((34, y0 + 28), "HERO STORY  •  PAKISTAN", font=F_BOLD(12),
              fill=INK, anchor="lm")
    # headline on two balanced lines, set explicitly
    y = y0 + 52
    for line in ("HOSTAGES SEIZED AT", "REKO DIQ MINE"):
        draw.text((24, y), line, font=F_BOLD(42), fill=PAPER)
        y += 48
    sub = wrap(draw, HERO[1], F_REG(15), 600)
    y += 6
    y = draw_text_block(draw, 24, y, sub, F_REG(15), (235, 220, 215), 20)
    draw.text((24, y1 - 22), "Source: " + HERO[2] + "  •  Early Saturday, "
              "Balochistan", font=F_BOLD(12), fill=(220, 190, 185))
    draw_hero_scene(draw, 660, y0, 1000, y1)


def draw_top5(draw, x0, y0, x1, y1):
    draw.rectangle([x0, y0, x1, y1], fill=INK)
    draw.text((x0 + 16, y0 + 10), "TOP 5 TODAY", font=F_BOLD(20),
              fill=GOLD)
    draw.rectangle([x0, y0 + 40, x1, y0 + 44], fill=RED)
    y = y0 + 54
    for i, (head, detail, src) in enumerate(TOP5, 1):
        cx, cy = x0 + 30, y + 14
        draw.ellipse([cx - 15, cy - 15, cx + 15, cy + 15], fill=RED)
        draw.text((cx, cy), str(i), font=F_BOLD(17), fill=PAPER,
                  anchor="mm")
        tx = x0 + 52
        hl = wrap(draw, head, F_BOLD(14), x1 - tx - 12)
        y2 = draw_text_block(draw, tx, y, hl, F_BOLD(14), PAPER, 17)
        dt = wrap(draw, detail, F_REG(11), x1 - tx - 12)
        y2 = draw_text_block(draw, tx, y2 + 1, dt, F_REG(11),
                             (205, 205, 210), 14)
        y = y2 + 10
        if i < len(TOP5):
            draw.line([x0 + 16, y - 5, x1 - 16, y - 5], fill=(60, 60, 66))


def draw_panel(draw, x0, y0, x1, y1, title, colour, stories,
               compact=False, h_lead=14, d_lead=12, gap=2):
    draw.rectangle([x0, y0, x1, y1], fill=PAPER)
    draw.rectangle([x0, y0, x1, y0 + 26], fill=colour)
    draw.text((x0 + 10, y0 + 13), title, font=F_BOLD(14), fill=PAPER,
              anchor="lm")
    y = y0 + 32
    for head, detail, src in stories:
        if compact:
            # headline only, source appended — one short line each
            # (10pt bold: every headline + source fits 296px on one line)
            hl = wrap(draw, head + " (" + src + ")", F_BOLD(10),
                      x1 - x0 - 20)
            y = draw_text_block(draw, x0 + 10, y, hl, F_BOLD(10), INK,
                                13)
            y += 6
        else:
            hl = wrap(draw, head, F_BOLD(12), x1 - x0 - 20)
            y = draw_text_block(draw, x0 + 10, y, hl, F_BOLD(12), INK,
                                h_lead)
            dt = wrap(draw, detail, F_REG(10), x1 - x0 - 20)
            y = draw_text_block(draw, x0 + 10, y + 1, dt, F_REG(10),
                                (70, 70, 78), d_lead)
            y += gap
    return y


def draw_footer(draw):
    y0 = 964
    draw.rectangle([0, y0, W, H], fill=INK)
    draw.text((24, y0 + 12),
              "ALL 34 STORIES WERE FIRST REPORTED ON SATURDAY 5 DECEMBER 2026.",
              font=F_BOLD(12), fill=GOLD)
    draw.text((24, y0 + 32),
              "Sources: Xinhua  •  WION  •  OneTurn  •  Business Standard  •  "
              "Inshorts  •  THE WORLD — page 1 of 1",
              font=F_REG(11), fill=(200, 200, 205))
    draw.text((W - 24, y0 + 32), "THE WORLD", font=F_SERIF_B(14),
              fill=PAPER, anchor="ra")


def build():
    img = Image.new("RGB", (W, H), PAPER)
    draw = ImageDraw.Draw(img)

    draw_masthead(img, draw)
    draw_hero(img, draw)

    # middle band: 2x2 region grid left, Top 5 right
    gx0, gy0, gy1 = 8, 384, 768
    pw, ph = 316, 188
    positions = [(gx0, gy0), (gx0 + pw + 8, gy0),
                 (gx0, gy0 + ph + 8), (gx0 + pw + 8, gy0 + ph + 8)]
    for (title, colour, stories), (px, py) in zip(PANELS, positions):
        compact = len(stories) >= 6
        draw_panel(draw, px, py, px + pw, py + ph, title, colour, stories,
                   compact=compact, gap=1)
    draw_top5(draw, 656, 384, 1016, 768)

    # bottom band
    by0, by1 = 772, 960
    for (title, colour, stories), bx in zip(BOTTOM, (8, 516)):
        draw_panel(draw, bx, by0, bx + 500, by1, title, colour, stories,
                   gap=4)

    draw_footer(draw)
    return img


def main():
    img = build()
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output/entry.png")
    if out_dir.endswith(".png"):
        out_path = out_dir
    else:
        out_path = os.path.join(out_dir, "entry.png")
    os.makedirs(os.path.dirname(out_path) or ".", exist_ok=True)
    img.save(out_path, format="PNG", optimize=True)
    local = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                         "entry.png")
    if os.path.abspath(out_path) != os.path.abspath(local):
        img.save(local, format="PNG", optimize=True)
    print("wrote", out_path, img.size,
          os.path.getsize(out_path), "bytes;",
          story_count(), "stories")


if __name__ == "__main__":
    main()
