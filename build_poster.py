#!/usr/bin/env python3
"""
Poster renderer for Thursday 26 November 2026.

Design notes (my own layout for this edition):
  The sheet is built from the top down in four horizontal bands.
  Band one is the nameplate.  Band two holds a single wide card for
  the day's biggest story.  Band three is a 2x2 arrangement of
  shorter cards plus one full-width card underneath it.  Band four
  is a plain text strip collecting the smaller items, followed by
  a small credit line at the very bottom.

  Stories are kept in a list of small records at the top of the
  file.  Rendering walks that list and asks a card painter to fill
  each rectangle; nothing in the painter knows which story it is
  drawing, it only receives text, colours and a box.
"""

from dataclasses import dataclass
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

SHEET = 1024
EDGE = 36
USABLE = SHEET - EDGE * 2
SPACE_BETWEEN = 12

NAVY = (8, 18, 38)
CARD_BG = (17, 35, 62)
CARD_EDGE = (55, 80, 112)
WHITEISH = (237, 242, 249)
GREYISH = (169, 185, 205)
GOLD = (222, 184, 66)
CORAL = (236, 100, 84)
MINT = (86, 199, 181)
BLUE = (110, 168, 235)

TYPEFACE_FOLDER = Path("/usr/share/fonts/truetype/dejavu")


@dataclass(frozen=True)
class Item:
    section: str
    title: str
    summary: str
    stripe: tuple


TOP_STORY = Item(
    section="LEAD - KUWAIT / IRAN ATTACK",
    title="TWO ITALIANS KILLED IN KUWAIT",
    summary=(
        "Two Italian technicians working for Rheinmetall Italia at an "
        "air-defence surveillance station in Kuwait are killed in an "
        "Iranian drone attack, Italy says. Two other people are "
        "injured, and Kuwait says its military detected several "
        "drones. It is the second reported Iranian attack on the "
        "US-allied Gulf state this month."
    ),
    stripe=CORAL,
)

MIDDLE_STORIES = [
    Item(
        section="YEMEN - SAUDI PORTS",
        title="HOUTHIS CLAIM PORT ATTACKS",
        summary=(
            "Yemen's Houthis say they attacked the Saudi ports of "
            "Jeddah and Jazan. The Saudi-led coalition says it "
            "intercepted eight drones and three Houthi missiles."
        ),
        stripe=GOLD,
    ),
    Item(
        section="EGYPT - GIZA",
        title="30 KILLED IN EGYPT FIRE",
        summary=(
            "Thirty people are killed and 25 injured in a truck "
            "fire in Egypt's Giza, officials say, and an "
            "investigation into the blaze is under way."
        ),
        stripe=CORAL,
    ),
    Item(
        section="USA - THANKSGIVING STORM",
        title="MACY'S PARADE POSTPONED",
        summary=(
            "New York postpones the 100th Macy's Thanksgiving Day "
            "Parade to Saturday over severe weather on the US East "
            "Coast - a first in the event's 100-year history."
        ),
        stripe=BLUE,
    ),
    Item(
        section="AFRICA - GUINEA-BISSAU",
        title="ELECTIONS DELAYED TO 2028",
        summary=(
            "Guinea-Bissau's military leaders delay presidential "
            "and legislative elections by about two years to "
            "November 2028 - a year after the coup that seized power."
        ),
        stripe=MINT,
    ),
]

BOTTOM_CARD = Item(
    section="TRADE - US / BRAZIL",
    title="US PROPOSES BRAZIL TARIFFS",
    summary=(
        "The United States proposes new tariffs on Brazilian imports, "
        "including a 10% duty on finished aircraft. Brazil expresses "
        "indignation over the proposed duties."
    ),
    stripe=GOLD,
)

BRIEF_ITEMS = (
    "UK net migration falls to 77,000, lowest in nearly 30 years apart from Covid years",
    "Trump demands a probe of GDP data he calls fake after Q3 growth is revised up to 4.3%",
    "Drone attack sets the Slavyansk ECO refinery in Russia's Krasnodar region on fire",
    "Brazil mid-November inflation eases to 0.22%, below forecasts",
    "Gerard Depardieu to stand trial for rape after losing an appeal in Paris",
)


def typeface(points, heavy=False):
    filename = "DejaVuSans-Bold.ttf" if heavy else "DejaVuSans.ttf"
    return ImageFont.truetype(str(TYPEFACE_FOLDER / filename), points)


def split_into_lines(painter, words_text, font, max_width):
    """Greedy line breaker: keep adding words while they still fit.

    Revised after the first render: a single word that is wider
    than the column on its own must still be emitted as its own
    line instead of being dropped or looping forever, which the
    ``or not pending`` guard below now handles explicitly.
    """
    result = []
    pending = []
    for token in words_text.split(" "):
        attempt = " ".join(pending + [token])
        fits = painter.textlength(attempt, font=font) <= max_width
        if fits or not pending:
            pending.append(token)
        else:
            result.append(" ".join(pending))
            pending = [token]
    if pending:
        result.append(" ".join(pending))
    return result


def stamp_paragraph(painter, origin_x, origin_y, text, font, colour, max_width, step):
    y = origin_y
    for rendered_line in split_into_lines(painter, text, font, max_width):
        painter.text((origin_x, y), rendered_line, font=font, fill=colour)
        y += step
    return y


def paint_card(painter, left, top, box_w, box_h, item, title_points, body_points):
    painter.rounded_rectangle(
        (left, top, left + box_w, top + box_h),
        radius=12, fill=CARD_BG, outline=CARD_EDGE, width=2,
    )
    painter.rectangle((left, top + 10, left + 5, top + 52), fill=item.stripe)
    text_width = box_w - 34
    writing_at = stamp_paragraph(
        painter, left + 17, top + 11, item.section,
        typeface(14, heavy=True), item.stripe, text_width, 18,
    )
    writing_at = stamp_paragraph(
        painter, left + 17, writing_at + 2, item.title,
        typeface(title_points, heavy=True), WHITEISH, text_width,
        title_points + 4,
    )
    stamp_paragraph(
        painter, left + 17, writing_at + 4, item.summary,
        typeface(body_points), GREYISH, text_width, body_points + 5,
    )


def centred_line(painter, wording, y_pos, points, colour):
    chosen = typeface(points, heavy=True)
    painter.text(
        ((SHEET - painter.textlength(wording, font=chosen)) / 2, y_pos),
        wording, font=chosen, fill=colour,
    )


def assemble_sheet():
    canvas = Image.new("RGB", (SHEET, SHEET), NAVY)
    painter = ImageDraw.Draw(canvas)

    centred_line(painter, "THE WORLD IN ONE IMAGE", 22, 40, WHITEISH)
    centred_line(painter, "THURSDAY - 26 NOVEMBER 2026", 74, 21, GOLD)
    painter.rectangle((EDGE, 110, SHEET - EDGE, 114), fill=GOLD)

    cursor_y = 126
    paint_card(painter, EDGE, cursor_y, USABLE, 182, TOP_STORY, 30, 17)
    cursor_y += 182 + SPACE_BETWEEN

    column_w = (USABLE - SPACE_BETWEEN) // 2
    index = 0
    for _row in (0, 1):
        for column_offset in (0, column_w + SPACE_BETWEEN):
            paint_card(
                painter, EDGE + column_offset, cursor_y,
                column_w, 158, MIDDLE_STORIES[index], 19, 14,
            )
            index += 1
        cursor_y += 158 + SPACE_BETWEEN

    paint_card(painter, EDGE, cursor_y, USABLE, 106, BOTTOM_CARD, 20, 15)
    cursor_y += 106 + SPACE_BETWEEN

    painter.rectangle((EDGE, cursor_y, SHEET - EDGE, cursor_y + 3), fill=GOLD)
    cursor_y = stamp_paragraph(
        painter, EDGE, cursor_y + 11, "ALSO TODAY",
        typeface(16, heavy=True), GOLD, USABLE, 20,
    )
    stamp_paragraph(
        painter, EDGE, cursor_y + 4, "  /  ".join(BRIEF_ITEMS),
        typeface(14), WHITEISH, USABLE, 19,
    )

    centred_line(
        painter, "Wire reports of 26 November 2026 - One page, one day",
        990, 13, GREYISH,
    )
    target = Path(__file__).resolve().parent / "entry.png"
    canvas.save(target, format="PNG")
    return target


if __name__ == "__main__":
    finished = assemble_sheet()
    print(f"Wrote poster: {finished}")
