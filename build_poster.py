#!/usr/bin/env python3
"""Poster generator for the Thursday 26 November 2026 news edition.

One square page in the shape of a broadsheet front: a masthead that
names the day, one dominant lead story, four smaller stories in a
two-by-two grid, a wide trade panel underneath, and a closing strip
that sweeps up the rest of the day.  The editorial wording lives in
plain data structures below; the helpers only handle boxes, fonts
and wrapped lines, so content can change without touching layout.
Every coordinate and string is fixed, so the PNG is deterministic.
"""

import os

from PIL import Image, ImageDraw, ImageFont

PAGE = 1024
MARGIN = 36
CONTENT = PAGE - MARGIN * 2
GAP = 12

BACKGROUND = (8, 18, 38)
PANEL = (17, 35, 62)
PANEL_LINE = (55, 80, 112)
INK = (237, 242, 249)
MUTED = (169, 185, 205)
GOLD = (222, 184, 66)
RED = (236, 100, 84)
TEAL = (86, 199, 181)
SKY = (110, 168, 235)

FONT_DIR = "/usr/share/fonts/truetype/dejavu"
FONT_BOLD = "DejaVuSans-Bold.ttf"
FONT_PLAIN = "DejaVuSans.ttf"

HERE = os.path.dirname(os.path.abspath(__file__))
OUT_FILE = os.path.join(HERE, "entry.png")

LEAD = {
    "kicker": "LEAD - KUWAIT / IRAN ATTACK",
    "headline": "TWO ITALIANS KILLED IN KUWAIT",
    "body": (
        "Two Italian technicians working for Rheinmetall Italia at an "
        "air-defence surveillance station in Kuwait are killed in an "
        "Iranian drone attack, Italy says. Two other people are "
        "injured, and Kuwait says its military detected several "
        "drones. It is the second reported Iranian attack on the "
        "US-allied Gulf state this month."
    ),
    "accent": RED,
}

GRID = [
    {
        "kicker": "YEMEN - SAUDI PORTS",
        "headline": "HOUTHIS CLAIM PORT ATTACKS",
        "body": (
            "Yemen's Houthis say they attacked the Saudi ports of "
            "Jeddah and Jazan. The Saudi-led coalition says it "
            "intercepted eight drones and three Houthi missiles."
        ),
        "accent": GOLD,
    },
    {
        "kicker": "EGYPT - GIZA",
        "headline": "30 KILLED IN EGYPT FIRE",
        "body": (
            "Thirty people are killed and 25 injured in a truck "
            "fire in Egypt's Giza, officials say, and an "
            "investigation into the blaze is under way."
        ),
        "accent": RED,
    },
    {
        "kicker": "USA - THANKSGIVING STORM",
        "headline": "MACY'S PARADE POSTPONED",
        "body": (
            "New York postpones the 100th Macy's Thanksgiving Day "
            "Parade to Saturday over severe weather on the US East "
            "Coast - a first in the event's 100-year history."
        ),
        "accent": SKY,
    },
    {
        "kicker": "AFRICA - GUINEA-BISSAU",
        "headline": "ELECTIONS DELAYED TO 2028",
        "body": (
            "Guinea-Bissau's military leaders delay presidential "
            "and legislative elections by about two years to "
            "November 2028 - a year after the coup that seized power."
        ),
        "accent": TEAL,
    },
]

WIDE = {
    "kicker": "TRADE - US / BRAZIL",
    "headline": "US PROPOSES BRAZIL TARIFFS",
    "body": (
        "The United States proposes new tariffs on Brazilian imports, "
        "including a 10% duty on finished aircraft. Brazil expresses "
        "indignation over the proposed duties."
    ),
    "accent": GOLD,
}

ALSO = [
    "UK net migration falls to 77,000, lowest in nearly 30 years apart from Covid years",
    "Trump demands a probe of GDP data he calls fake after Q3 growth is revised up to 4.3%",
    "Drone attack sets the Slavyansk ECO refinery in Russia's Krasnodar region on fire",
    "Brazil mid-November inflation eases to 0.22%, below forecasts",
    "Gerard Depardieu to stand trial for rape after losing an appeal in Paris",
]


def load_font(size, bold=False):
    name = FONT_BOLD if bold else FONT_PLAIN
    return ImageFont.truetype(os.path.join(FONT_DIR, name), size)


def wrap(draw, text, font, width):
    lines = []
    current = ""
    for word in text.split():
        trial = word if not current else current + " " + word
        if draw.textlength(trial, font=font) <= width or not current:
            current = trial
        else:
            lines.append(current)
            current = word
    if current:
        lines.append(current)
    return lines


def draw_text_block(draw, x, y, text, font, colour, width, leading):
    for line in wrap(draw, text, font, width):
        draw.text((x, y), line, font=font, fill=colour)
        y += leading
    return y


def draw_panel(draw, x, y, width, height, story, headline_size, body_size):
    draw.rounded_rectangle(
        [x, y, x + width, y + height], radius=12,
        fill=PANEL, outline=PANEL_LINE, width=2,
    )
    draw.rectangle([x, y + 10, x + 5, y + 52], fill=story["accent"])
    inner = width - 34
    cursor = draw_text_block(
        draw, x + 17, y + 11, story["kicker"],
        load_font(14, bold=True), story["accent"], inner, 18,
    )
    cursor = draw_text_block(
        draw, x + 17, cursor + 2, story["headline"],
        load_font(headline_size, bold=True), INK, inner, headline_size + 4,
    )
    draw_text_block(
        draw, x + 17, cursor + 4, story["body"],
        load_font(body_size), MUTED, inner, body_size + 5,
    )


def centred(draw, text, y, size, colour):
    font = load_font(size, bold=True)
    w = draw.textlength(text, font=font)
    draw.text(((PAGE - w) / 2, y), text, font=font, fill=colour)


def build():
    image = Image.new("RGB", (PAGE, PAGE), BACKGROUND)
    draw = ImageDraw.Draw(image)

    centred(draw, "THE WORLD IN ONE IMAGE", 22, 40, INK)
    centred(draw, "THURSDAY - 26 NOVEMBER 2026", 74, 21, GOLD)
    draw.rectangle([MARGIN, 110, PAGE - MARGIN, 114], fill=GOLD)

    y = 126
    draw_panel(draw, MARGIN, y, CONTENT, 182, LEAD, 30, 17)
    y += 182 + GAP

    half = (CONTENT - GAP) // 2
    for row in range(2):
        for col in range(2):
            story = GRID[row * 2 + col]
            draw_panel(
                draw, MARGIN + col * (half + GAP), y, half, 158,
                story, 19, 14,
            )
        y += 158 + GAP

    draw_panel(draw, MARGIN, y, CONTENT, 106, WIDE, 20, 15)
    y += 106 + GAP

    draw.rectangle([MARGIN, y, PAGE - MARGIN, y + 3], fill=GOLD)
    y = draw_text_block(
        draw, MARGIN, y + 11, "ALSO TODAY",
        load_font(16, bold=True), GOLD, CONTENT, 20,
    )
    joined = "  /  ".join(ALSO)
    draw_text_block(draw, MARGIN, y + 4, joined, load_font(14), INK, CONTENT, 19)

    centred(draw, "Wire reports of 26 November 2026 - One page, one day", 990, 13, MUTED)
    image.save(OUT_FILE, format="PNG")
    return OUT_FILE


if __name__ == "__main__":
    print("Poster saved to", build())
