#!/usr/bin/env python3
"""Render the news-image-20261203 front page (local build tool, Pillow).

Reads the 40 dated 3-December stories embedded below, draws a 1024x1024
front page — masthead THE WORLD, lead BUFFETT DEAD AT 96, seven regional
panels plus a markets panel — and writes entry.png next to this file.
Deterministic: fixed layout, fixed strings, no network, no timestamps,
no randomness; two runs write byte-identical files.

The submitted program is main.py, which copies entry.png to /output;
this renderer is kept in the repo so the image's provenance is visible.
"""

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (247, 243, 234)
INK = (17, 17, 17)
RED = (163, 18, 18)
GREY = (90, 86, 78)

SERIF_B = "/usr/share/fonts/truetype/noto/NotoSerif-Bold.ttf"
SERIF = "/usr/share/fonts/truetype/noto/NotoSerif-Regular.ttf"
SANS = "/usr/share/fonts/truetype/noto/NotoSans-Regular.ttf"
SANS_B = "/usr/share/fonts/truetype/noto/NotoSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def fit(draw, text, fnt, max_w):
    """Truncate text with an ellipsis until it fits max_w pixels."""
    if draw.textlength(text, font=fnt) <= max_w:
        return text
    ell = "..."
    while text and draw.textlength(text + ell, font=fnt) > max_w:
        text = text[:-1]
    return text + ell


PANELS = [
    ("NORTH AMERICA", [
        "M7.5 quake strikes off Alaska; tsunami warning issued",
        "M6.8 quake shakes southern Mexico",
        "Trump urges Congress to approve $1.5T military budget",
        "California sues Kalshi over illegal sports betting",
        "Hackers breach US Air Force Cloud One",
        "Canada suspects AI cyberattacks on government networks",
    ]),
    ("SOUTH AMERICA", [
        "Mercosur summit opens in Montevideo, Uruguay",
        "Brazil's GDP falls 0.4% in Q3; Ibovespa drops 2.08%",
    ]),
    ("EUROPE", [
        "Russian drones strike Kyiv; German embassy damaged, 24 killed",
        "EU boards suspected Russian shadow-fleet ship in Arabian Sea",
        "BBC reviews its Israel-Palestine coverage",
        "Sinner has knee surgery; Australian Open in doubt",
    ]),
    ("AFRICA", [
        "Migrant boat sinks off Mauritania; 224 dead",
        "41 elephants die in Botswana's Kalahari",
        "DR Congo halts cobalt exports",
        "African nations buy into De Beers",
        "Funeral fraud in Cape Town: 122 bodies found",
    ]),
    ("MIDDLE EAST", [
        "Israeli strike kills two MSF staff at Gaza clinic",
        "UN report: Israel committed war crimes in Lebanon",
        "Iran used Starlink in attacks on US forces",
        "Saudi coalition destroys missile launch pad in Yemen",
    ]),
    ("ASIA", [
        "India passes Delimitation Bill: 850 seats, 33% women quota",
        "China tested a space weapon in orbit, Pentagon confirms",
        "Bus crash in Myanmar kills 24",
        "India vs New Zealand 2nd Test ends in a draw",
    ]),
    ("OCEANIA", [
        "Australia's GDP grows 0.3% in Q3",
        "Lani Pallister smashes 800m freestyle world record",
        "Bondi terror attack: one year on",
        "Victoria Cross for David Anthony Hore",
    ]),
    ("MARKETS & MORE", [
        "Brent crude above $96 on Hormuz shipping fears",
        "November: first month 2C above pre-industrial levels",
        "Pantone names Aqua Splash its 2027 Colour of the Year",
        "Oxford word of the year: 'slopaganda'",
        "OpenAI countersues Apple over trade secrets",
        "LA under flash-flood warnings as winter storm hits",
        "Schumer survives leadership challenge",
        "World's largest wildlife crossing opens in California",
    ]),
]

LEAD_STANDFIRST = (
    "Warren Buffett, the investor who built Berkshire Hathaway into an "
    "empire, dies aged 96 \u2014 the end of an era on Wall Street."
)
SECOND_LEAD = (
    "KIM IN BEIJING \u2014 FIRST STATE VISIT TO CHINA IN 15 YEARS  \u00b7  "
    "MICHAEL CAINE DEAD AT 93"
)


def draw_panel(draw, x, y, w, title, stories):
    f_head = font(SANS_B, 15)
    f_body = font(SANS, 14)
    draw.text((x, y), title, font=f_head, fill=RED)
    draw.line([(x, y + 22), (x + w, y + 22)], fill=INK, width=1)
    yy = y + 30
    for s in stories:
        line = fit(draw, "\u2022  " + s, f_body, w - 4)
        draw.text((x, yy), line, font=f_body, fill=INK)
        yy += 19
    return yy


def main():
    img = Image.new("RGB", (W, H), PAPER)
    draw = ImageDraw.Draw(img)

    # Masthead
    f_mast = font(SERIF_B, 74)
    mast = "THE WORLD"
    mw = draw.textlength(mast, font=f_mast)
    draw.text(((W - mw) / 2, 14), mast, font=f_mast, fill=INK)
    f_date = font(SANS_B, 19)
    date = "THURSDAY 3 DECEMBER 2026"
    dw = draw.textlength(date, font=f_date)
    draw.text(((W - dw) / 2, 100), date, font=f_date, fill=RED)
    draw.line([(28, 128), (W - 28, 128)], fill=INK, width=3)
    draw.line([(28, 133), (W - 28, 133)], fill=INK, width=1)

    # Lead block
    f_kick = font(SANS_B, 17)
    draw.text((28, 146), "OBITUARY", font=f_kick, fill=RED)
    f_head = font(SERIF_B, 58)
    draw.text((28, 168), "BUFFETT DEAD AT 96", font=f_head, fill=INK)
    f_stand = font(SERIF, 19)
    # Word-wrap the standfirst over two lines instead of truncating it.
    words = LEAD_STANDFIRST.split(" ")
    lines, cur = [], ""
    for wd in words:
        trial = (cur + " " + wd).strip()
        if draw.textlength(trial, font=f_stand) <= W - 56:
            cur = trial
        else:
            lines.append(cur)
            cur = wd
    lines.append(cur)
    yy = 238
    for ln in lines[:2]:
        draw.text((28, yy), ln, font=f_stand, fill=INK)
        yy += 24
    f_second = font(SANS_B, 16)
    draw.text((28, 290), fit(draw, SECOND_LEAD, f_second, W - 56),
              font=f_second, fill=INK)
    draw.line([(28, 316), (W - 28, 316)], fill=INK, width=2)

    # Regional grid: 2 columns x 4 rows, row height = tallest panel
    col_w = 476
    xs = [28, 28 + col_w + 16]
    rows = [(0, 1), (2, 3), (4, 5), (6, 7)]
    y = 330
    for left_i, right_i in rows:
        row_h = 0
        for i in (left_i, right_i):
            _, stories = PANELS[i]
            row_h = max(row_h, 30 + len(stories) * 19 + 8)
        for col, i in enumerate((left_i, right_i)):
            title, stories = PANELS[i]
            draw_panel(draw, xs[col], y, col_w, title, stories)
        y += row_h + 12

    # Footer
    draw.line([(28, y + 2), (W - 28, y + 2)], fill=INK, width=2)
    f_foot = font(SANS_B, 15)
    foot = "THE WORLD  \u00b7  THURSDAY 3 DECEMBER 2026  \u00b7  40 STORIES FROM 7 REGIONS"
    fw = draw.textlength(foot, font=f_foot)
    draw.text(((W - fw) / 2, y + 12), foot, font=f_foot, fill=GREY)

    img.save("entry.png", format="PNG")
    print(f"wrote entry.png ({img.size[0]}x{img.size[1]})")


if __name__ == "__main__":
    main()
