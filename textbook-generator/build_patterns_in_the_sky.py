#!/usr/bin/env python3
"""Build the Grade 1 Science mini-textbook: Patterns in the Sky.

Book 6 of the Grade 1 Science Mini-Textbook Series (Earth Science;
1-ESS1-1 and 1-ESS1-2). Clean, traditional elementary textbook
layout. All illustrations are vector-drawn with reportlab primitives.
No raster images, no AI art, no worksheet header/logo.

Illustration style (one consistent, restrained educational style,
copied from Books 1-5): every single closed shape carries a navy
outline at one consistent stroke weight, flat palette (navy, gold,
teal, warm neutrals), no decorative elements. The Sun, Moon and
stars are drawn as simple vector shapes; the summer scene has a ball
and flowers, the winter scene has a snowman. No children, no faces.

Approved text with her 2026-12-07 corrections, which override the
plan where they conflict:
- Page 2: the Sun "appears to move across the sky".
- Page 3: the Moon can sometimes be seen during the day too.
- Page 4: "The Moon looks like it changes shape." and "The Moon
  looks different on different nights." The heading reads "The Moon
  Looks Like It Changes Shape", so the page never states that the
  Moon itself physically changes shape.
- Page 5: stars visible at night, not during the day; no claim
  about identical star positions night after night.
- Page 6: seasonal objects (ball and flowers in summer, snowman in
  winter) instead of human figures. Relative daylight comparison
  only, no hours or numbers.
- Page 7: recap updated to match the corrections.

Second round of her corrections (2026-12-07), Pages 2, 5, 7 only;
Pages 1, 3, 4, 6 approved unchanged:
- Page 2 heading: "The Sun Appears to Move Across the Sky."
- Page 5: no "come out" wording; "We can see stars in the night
  sky." / "The night sky is dark." / "We can look for the stars
  every night."
- Page 7 recap line 4: "We can see stars in the night sky."
- Page 4 keeps "The Moon looks a little different each night." as
  approved; it was approved unchanged in this round.

The layout helpers (heading, body, footer, labels) are reused from
Book 5: a new book changes the CONTENT below and its illustration
functions, not the layout engine.
"""

import hashlib
import math
import os
import subprocess

from pypdf import PdfReader, PdfWriter
from reportlab.lib.colors import HexColor
from reportlab.lib.pagesizes import LETTER
from reportlab.lib.styles import ParagraphStyle
from reportlab.pdfbase.pdfmetrics import stringWidth
from reportlab.pdfgen import canvas
from reportlab.platypus import Paragraph

OUT_DIR = os.path.expanduser(
    "~/workspace/your_files/patterns-in-the-sky")
BUNDLE = os.path.join(OUT_DIR, "patterns-in-the-sky.pdf")

PAGE_W, PAGE_H = LETTER  # 612 x 792
MARGIN = 54
CONTENT_W = PAGE_W - 2 * MARGIN  # 504

NAVY = HexColor("#1F3A5F")
NAVY_DARK = HexColor("#16304A")
INK = HexColor("#202A33")
GRAY = HexColor("#5A6B7A")
LIGHT_GRAY = HexColor("#C9D2D9")
GOLD = HexColor("#F4B63E")
GOLD_DARK = HexColor("#D9A400")
TEAL = HexColor("#1F8A8A")
GREEN = HexColor("#4E9A51")
LEAF = HexColor("#5FA85C")
BROWN = HexColor("#8B5A2B")
ORANGE = HexColor("#E8862E")
CREAM = HexColor("#F7F0DC")
RED = HexColor("#C0392B")
SKY = HexColor("#DCEEF5")
DUSK = HexColor("#DCE4EC")
WHITE = HexColor("#FFFFFF")

STROKE = 2.0  # one consistent outline weight for every illustration

TITLE_FONT = "Helvetica-Bold"
BODY_FONT = "Helvetica"

BODY_STYLE = ParagraphStyle(
    "body", fontName=BODY_FONT, fontSize=18, leading=27,
    textColor=INK, alignment=0, spaceAfter=0)

LABEL_STYLE = ParagraphStyle(
    "label", fontName=TITLE_FONT, fontSize=13.5, leading=18,
    textColor=NAVY, alignment=1, spaceAfter=0)


# ---------------------------------------------------------------------------
# Approved teaching text, verbatim, with her 2026-12-07 corrections.
# ---------------------------------------------------------------------------

P2_SENTENCES = [
    "We can <b>observe</b> the sky. To observe means to look carefully.",
    "When we observe the Sun, we see a <b>pattern</b>.",
    "A <b>pattern</b> is something that happens again and again in "
    "the same way.",
    "In the morning, the Sun <b>rises</b>. To rise means to come up.",
    "At noon, the Sun is high in the sky.",
    "In the evening, the Sun <b>sets</b>. To set means to go down.",
    "The Sun appears to move across the sky every day.",
]

P3_SENTENCES = [
    "During the day, the Sun lights up the sky.",
    "At night, the Sun is gone from the sky.",
    "We can see the Moon and the stars in the dark night sky.",
    "Sometimes we can see the Moon during the day too.",
    "We see stars at night. We do not see them during the day "
    "because the Sun is too bright.",
    "Day comes again and again. Night comes again and again.",
]

P4_SENTENCES = [
    "The Moon looks like it changes shape.",
    "Sometimes the Moon looks like a round circle.",
    "Sometimes it looks like a thin curve.",
    "Sometimes we cannot see the Moon at all.",
    "The Moon looks a little different each night.",
    "After many nights, the Moon looks round again.",
    "The Moon rises and sets, just like the Sun.",
    "What we see changes again and again.",
    "We can watch the Moon and tell what will happen next.",
]

P5_SENTENCES = [
    "We can see stars in the night sky.",
    "The night sky is dark.",
    "We can look for the stars every night.",
]

P6_SENTENCES = [
    "The Sun is up in the day. <b>Daylight</b> is the light we have "
    "during the day.",
    "The amount of daylight changes during the year.",
    "A <b>season</b> is a time of year.",
    "In summer, the days are long. The Sun is up for a long time.",
    "In winter, the days are short. The Sun is up for a short time.",
    "In spring and fall, the days are in between.",
    "We can tell the time of year by how much daylight there is.",
]

P7_FACTS = [
    "The Sun appears to move across the sky every day.",
    "We see the Sun in the day. We see the Moon and the stars at "
    "night. Sometimes we can see the Moon during the day too.",
    "The Moon looks like it changes shape. The Moon looks different "
    "on different nights.",
    "We can see stars in the night sky.",
    "In summer, there is more daylight. In winter, there is less "
    "daylight.",
]

P2_LABELS = ["morning", "noon", "evening"]
P3_LABELS = ["day", "night"]
P4_LABELS = ["round", "thin curve"]
P5_LABELS = ["day", "night"]
P6_LABELS = ["summer", "winter", "more daylight", "less daylight"]
P7_LABELS = ["day", "night"]

PAGE_NAMES = [
    "p1-cover",
    "p2-the-sun-moves-across-the-sky",
    "p3-day-and-night",
    "p4-the-moon-looks-like-it-changes-shape",
    "p5-stars-in-the-night-sky",
    "p6-days-are-longer-in-summer",
    "p7-remember-these-facts",
]


# ---------------------------------------------------------------------------
# Drawing helpers
# ---------------------------------------------------------------------------

def _arc_pts(cx, cy, r, a1, a2, n=24):
    """Points along a circular arc from angle a1 to a2 (degrees).
    a1 may be greater than a2, which walks the arc clockwise."""
    pts = []
    for i in range(n + 1):
        a = math.radians(a1 + (a2 - a1) * i / n)
        pts.append((cx + r * math.cos(a), cy + r * math.sin(a)))
    return pts


def _sun(c, cx, cy, r=26, ray=16):
    """A Sun: a gold circle with eight tapered gold rays."""
    for k in range(8):
        a = math.radians(45 * k)
        dx, dy = math.cos(a), math.sin(a)
        px, py = -dy, dx
        hw = 5.5 if r >= 22 else 4.0
        base_r = r - 2
        tip_r = r + ray
        p = c.beginPath()
        p.moveTo(cx + dx * base_r + px * hw,
                 cy + dy * base_r + py * hw)
        p.lineTo(cx + dx * tip_r, cy + dy * tip_r)
        p.lineTo(cx + dx * base_r - px * hw,
                 cy + dy * base_r - py * hw)
        p.close()
        c.setFillColor(GOLD)
        c.setStrokeColor(NAVY)
        c.setLineWidth(1.5)
        c.drawPath(p, stroke=1, fill=1)
    c.setFillColor(GOLD)
    c.setStrokeColor(NAVY)
    c.setLineWidth(STROKE)
    c.circle(cx, cy, r, stroke=1, fill=1)


def _moon(c, cx, cy, r=26):
    """A round Moon: a pale cream circle with a navy outline."""
    c.setFillColor(CREAM)
    c.setStrokeColor(NAVY)
    c.setLineWidth(STROKE)
    c.circle(cx, cy, r, stroke=1, fill=1)


def _half_moon(c, cx, cy, r=26):
    """A half Moon: the right half of a circle, cream filled."""
    pts = _arc_pts(cx, cy, r, -90, 90, 20)
    p = c.beginPath()
    p.moveTo(cx, cy - r)
    for (x, y) in pts[1:]:
        p.lineTo(x, y)
    p.lineTo(cx, cy - r)
    p.close()
    c.setFillColor(CREAM)
    c.setStrokeColor(NAVY)
    c.setLineWidth(STROKE)
    c.drawPath(p, stroke=1, fill=1)


def _crescent(c, cx, cy, r=26):
    """A thin curve Moon: a slim crescent, cream filled. Built from
    two arcs that meet at the top and bottom tips: the outer arc is
    the right side of a circle of radius r, the inner arc is a circle
    of radius 1.05r centred 0.35r to the left, so only a thin sliver
    of the Moon shows."""
    outer = _arc_pts(cx, cy, r, 91.64, -91.64, 24)
    inner = _arc_pts(cx - 0.35 * r, cy, 1.05 * r, -72.16, 72.16, 24)
    p = c.beginPath()
    p.moveTo(*outer[0])
    for pt in outer[1:]:
        p.lineTo(*pt)
    for pt in inner[1:]:
        p.lineTo(*pt)
    p.close()
    c.setFillColor(CREAM)
    c.setStrokeColor(NAVY)
    c.setLineWidth(STROKE)
    c.drawPath(p, stroke=1, fill=1)


def _hidden_moon(c, cx, cy, r=26):
    """The night the Moon cannot be seen: a faint dotted outline
    only, no fill."""
    c.setStrokeColor(GRAY)
    c.setLineWidth(1.5)
    c.setDash(3, 4)
    c.circle(cx, cy, r, stroke=1, fill=0)
    c.setDash()


def _star(c, cx, cy, r=12):
    """A five-pointed gold star."""
    pts = []
    for k in range(10):
        ang = math.radians(90 + 36 * k)
        rr = r if k % 2 == 0 else r * 0.45
        pts.append((cx + rr * math.cos(ang), cy + rr * math.sin(ang)))
    p = c.beginPath()
    p.moveTo(*pts[0])
    for pt in pts[1:]:
        p.lineTo(*pt)
    p.close()
    c.setFillColor(GOLD)
    c.setStrokeColor(NAVY)
    c.setLineWidth(1.5)
    c.drawPath(p, stroke=1, fill=1)


def _tree(c, x, ground_y, s=1.0):
    """A small green tree: a brown trunk and three overlapping
    foliage circles."""
    c.setFillColor(BROWN)
    c.setStrokeColor(NAVY)
    c.setLineWidth(1.5)
    c.rect(x - 4 * s, ground_y, 8 * s, 22 * s, stroke=1, fill=1)
    c.setFillColor(LEAF)
    for (dx, dy, rr) in ((-12, 30, 15), (12, 30, 15), (0, 44, 17)):
        c.circle(x + dx * s, ground_y + dy * s, rr * s,
                 stroke=1, fill=1)


def _bare_tree(c, x, ground_y, s=1.0):
    """A bare winter tree: a brown trunk with bare branches."""
    c.setStrokeColor(BROWN)
    c.setLineWidth(2.5)
    c.line(x, ground_y, x, ground_y + 30 * s)
    c.line(x, ground_y + 22 * s, x - 14 * s, ground_y + 40 * s)
    c.line(x, ground_y + 26 * s, x + 14 * s, ground_y + 44 * s)
    c.line(x, ground_y + 18 * s, x - 10 * s, ground_y + 30 * s)
    c.line(x, ground_y + 30 * s, x + 4 * s, ground_y + 48 * s)


def _snowman(c, cx, ground_y, s=1.0):
    """A snowman: three stacked white circles, a carrot nose, coal
    eyes and buttons, and stick arms. No face beyond the eyes and
    nose, and no child."""
    c.setFillColor(WHITE)
    c.setStrokeColor(NAVY)
    c.setLineWidth(STROKE)
    c.circle(cx, ground_y + 22 * s, 22 * s, stroke=1, fill=1)
    c.circle(cx, ground_y + 52 * s, 16 * s, stroke=1, fill=1)
    c.circle(cx, ground_y + 76 * s, 11 * s, stroke=1, fill=1)
    # Eyes and carrot nose.
    c.setFillColor(NAVY)
    c.circle(cx - 4 * s, ground_y + 79 * s, 1.6 * s, stroke=0, fill=1)
    c.circle(cx + 4 * s, ground_y + 79 * s, 1.6 * s, stroke=0, fill=1)
    p = c.beginPath()
    p.moveTo(cx, ground_y + 75 * s)
    p.lineTo(cx + 12 * s, ground_y + 73 * s)
    p.lineTo(cx, ground_y + 71 * s)
    p.close()
    c.setFillColor(ORANGE)
    c.drawPath(p, stroke=0, fill=1)
    # Buttons.
    c.setFillColor(NAVY)
    c.circle(cx, ground_y + 56 * s, 1.6 * s, stroke=0, fill=1)
    c.circle(cx, ground_y + 48 * s, 1.6 * s, stroke=0, fill=1)
    # Stick arms.
    c.setStrokeColor(BROWN)
    c.setLineWidth(2)
    c.line(cx - 15 * s, ground_y + 54 * s, cx - 30 * s,
           ground_y + 64 * s)
    c.line(cx + 15 * s, ground_y + 54 * s, cx + 30 * s,
           ground_y + 64 * s)


def _ball(c, cx, cy, r=14):
    """A red ball with a gold stripe curving across it."""
    c.setFillColor(RED)
    c.setStrokeColor(NAVY)
    c.setLineWidth(STROKE)
    c.circle(cx, cy, r, stroke=1, fill=1)
    c.setStrokeColor(GOLD)
    c.setLineWidth(3)
    p = c.beginPath()
    p.moveTo(cx - r + 2, cy + 2)
    p.curveTo(cx - r / 2, cy + 8, cx + r / 2, cy + 8,
              cx + r - 2, cy + 2)
    c.drawPath(p, stroke=1, fill=0)


def _flower(c, x, ground_y, s=1.0, petal=RED):
    """A small flower: a green stem and five petals around a gold
    centre."""
    c.setStrokeColor(GREEN)
    c.setLineWidth(2)
    c.line(x, ground_y, x, ground_y + 16 * s)
    c.setFillColor(petal)
    c.setStrokeColor(NAVY)
    c.setLineWidth(1)
    for k in range(5):
        a = math.radians(90 + 72 * k)
        c.circle(x + 4.5 * s * math.cos(a),
                 ground_y + 20 * s + 4.5 * s * math.sin(a),
                 2.8 * s, stroke=1, fill=1)
    c.setFillColor(GOLD)
    c.circle(x, ground_y + 20 * s, 2.8 * s, stroke=1, fill=1)


def _ground(c, x1, x2, y, color=BROWN):
    c.setStrokeColor(color)
    c.setLineWidth(2)
    c.line(x1, y, x2, y)


def _panel(c, x, y, w, h, fill):
    """A rounded sky panel with a navy outline."""
    c.setFillColor(fill)
    c.setStrokeColor(NAVY)
    c.setLineWidth(STROKE)
    c.roundRect(x, y, w, h, 8, stroke=1, fill=1)


def _label(c, text, cx, y, size=13.5):
    c.setFillColor(NAVY)
    c.setFont(TITLE_FONT, size)
    c.drawCentredString(cx, y, text)


# ---------------------------------------------------------------------------
# Page furniture (copied from Book 5)
# ---------------------------------------------------------------------------

def _heading(c, text, size=24):
    # Shrink the heading until it fits the content width. Never below 18pt.
    while size > 18 and stringWidth(text, TITLE_FONT, size) > CONTENT_W:
        size -= 1
    c.setFillColor(NAVY)
    c.setFont(TITLE_FONT, size)
    c.drawString(MARGIN, 722, text)
    c.setStrokeColor(NAVY)
    c.setLineWidth(1.2)
    c.line(MARGIN, 704, PAGE_W - MARGIN, 704)


def _footer(c, page_no):
    c.setStrokeColor(LIGHT_GRAY)
    c.setLineWidth(0.6)
    c.line(MARGIN, 50, PAGE_W - MARGIN, 50)
    c.setFillColor(GRAY)
    c.setFont(BODY_FONT, 10)
    c.drawCentredString(
        PAGE_W / 2, 34,
        "Learning Made Simple | Patterns in the Sky | Page %d"
        % page_no)


def _body(c, sentences, top_y, space_after=22):
    """Draw each sentence as its own paragraph. Returns the bottom y."""
    y = top_y
    for s in sentences:
        p = Paragraph(s, BODY_STYLE)
        w, h = p.wrap(CONTENT_W, 1000)
        y -= h
        p.drawOn(c, MARGIN, y)
        y -= space_after
    return y


# ---------------------------------------------------------------------------
# Pages
# ---------------------------------------------------------------------------

def _page_cover(c):
    size = 40
    while size > 18 and stringWidth(
            "Patterns in the Sky", TITLE_FONT, size) > CONTENT_W:
        size -= 1
    c.setFillColor(NAVY)
    c.setFont(TITLE_FONT, size)
    c.drawCentredString(PAGE_W / 2, 622, "Patterns in the Sky")
    c.setFillColor(INK)
    c.setFont(BODY_FONT, 18)
    c.drawCentredString(PAGE_W / 2, 534, "A Grade 1 Science Book")
    c.setStrokeColor(NAVY)
    c.setLineWidth(1.2)
    c.line(PAGE_W / 2 - 60, 512, PAGE_W / 2 + 60, 512)
    # A large Sun with tapered rays on the left, and a Moon with gold
    # stars on the right, showing day and night together. No faces.
    _sun(c, 200, 320, r=60, ray=26)
    _moon(c, 420, 320, r=52)
    _star(c, 345, 400, r=13)
    _star(c, 490, 395, r=12)
    _star(c, 505, 285, r=11)
    _star(c, 330, 255, r=11)
    c.setFillColor(GRAY)
    c.setFont(BODY_FONT, 14)
    c.drawCentredString(PAGE_W / 2, 100, "Learning Made Simple")
    c.showPage()


def _page2(c):
    _heading(c, "The Sun Appears to Move Across the Sky")
    bottom = _body(c, P2_SENTENCES, 664, space_after=10)
    print("page2 text bottom: %.0f" % bottom)
    # Three Sun scenes in a row above one ground line: morning low
    # on the left, noon high in the middle, evening low on the right.
    # A curved arrow arcs over them to show the apparent path. A
    # small tree sits on the ground line for scale.
    _ground(c, 80, 540, 145)
    _tree(c, 306, 145, s=0.9)
    _sun(c, 140, 195, r=26, ray=14)
    _sun(c, 306, 258, r=26, ray=14)
    _sun(c, 472, 195, r=26, ray=14)
    # Curved arrow from the morning Sun to the evening Sun, arcing
    # over the noon Sun. Arrowhead at the evening end, pointing
    # down-right along the curve.
    c.setStrokeColor(NAVY)
    c.setLineWidth(2.5)
    p = c.beginPath()
    p.moveTo(140, 245)
    p.curveTo(200, 320, 412, 320, 472, 245)
    c.drawPath(p, stroke=1, fill=0)
    # Arrowhead: tangent at the end is 3 * (end - control2).
    ux, uy = 0.625, -0.781
    tip = (472, 245)
    bx, by = tip[0] - ux * 14, tip[1] - uy * 14
    px, py = -uy, ux
    hw = 6
    q = c.beginPath()
    q.moveTo(*tip)
    q.lineTo(bx + px * hw, by + py * hw)
    q.lineTo(bx - px * hw, by - py * hw)
    q.close()
    c.setFillColor(NAVY)
    c.drawPath(q, stroke=0, fill=1)
    _label(c, "morning", 140, 122)
    _label(c, "noon", 306, 122)
    _label(c, "evening", 472, 122)
    _footer(c, 2)
    c.showPage()


def _page3(c):
    _heading(c, "Day and Night")
    bottom = _body(c, P3_SENTENCES, 664, space_after=10)
    print("page3 text bottom: %.0f" % bottom)
    # Two side-by-side scenes. Day: a light blue sky with a Sun and
    # a small tree. Night: a dark navy sky with a Moon and gold stars
    # and the same small tree. No Sun in the night scene.
    _panel(c, 54, 180, 230, 160, SKY)
    _ground(c, 64, 274, 200)
    _sun(c, 200, 295, r=20, ray=12)
    _tree(c, 120, 200, s=0.8)
    _label(c, "day", 169, 158)
    _panel(c, 328, 180, 230, 160, NAVY)
    _ground(c, 338, 548, 200, color=CREAM)
    _moon(c, 470, 295, r=18)
    _star(c, 380, 310, r=10)
    _star(c, 420, 325, r=9)
    _star(c, 500, 320, r=10)
    _star(c, 450, 270, r=8)
    _star(c, 390, 265, r=8)
    _tree(c, 390, 200, s=0.8)
    _label(c, "night", 443, 158)
    _footer(c, 3)
    c.showPage()


def _page4(c):
    _heading(c, "The Moon Looks Like It Changes Shape")
    bottom = _body(c, P4_SENTENCES, 664, space_after=10)
    print("page4 text bottom: %.0f" % bottom)
    # A row of four small Moons, showing what is seen over nights:
    # a round circle, a half, a thin curve, and a faint dotted
    # outline for the night it cannot be seen. A few gold stars
    # around them. No phase names anywhere.
    _moon(c, 120, 240, r=30)
    _half_moon(c, 230, 240, r=30)
    _crescent(c, 340, 240, r=30)
    _hidden_moon(c, 450, 240, r=30)
    _star(c, 180, 295, r=9)
    _star(c, 290, 300, r=8)
    _star(c, 400, 295, r=9)
    _star(c, 510, 290, r=8)
    _star(c, 65, 250, r=8)
    _star(c, 520, 210, r=8)
    _label(c, "round", 120, 195)
    _label(c, "thin curve", 340, 195)
    _footer(c, 4)
    c.showPage()


def _page5(c):
    _heading(c, "Stars in the Night Sky")
    bottom = _body(c, P5_SENTENCES, 664, space_after=14)
    print("page5 text bottom: %.0f" % bottom)
    # Two side-by-side sky panels. Day: a bright sky with a Sun and
    # a small tree, no stars visible. Night: a dark navy sky with a
    # Moon, gold stars, and the same small tree. The page shows stars
    # visible at night and not during the day; it does not compare
    # star positions.
    _panel(c, 54, 220, 230, 250, SKY)
    _ground(c, 64, 274, 235)
    _sun(c, 200, 400, r=24, ray=14)
    _tree(c, 120, 235, s=0.9)
    _label(c, "day", 169, 198)
    _panel(c, 328, 220, 230, 250, NAVY)
    _ground(c, 338, 548, 235, color=CREAM)
    _moon(c, 490, 400, r=20)
    _star(c, 370, 420, r=11)
    _star(c, 420, 445, r=10)
    _star(c, 480, 440, r=9)
    _star(c, 520, 405, r=10)
    _star(c, 380, 360, r=9)
    _star(c, 440, 375, r=8)
    _star(c, 510, 350, r=9)
    _tree(c, 395, 235, s=0.9)
    _label(c, "night", 443, 198)
    _footer(c, 5)
    c.showPage()


def _page6(c):
    _heading(c, "Days Are Longer in Summer")
    bottom = _body(c, P6_SENTENCES, 664, space_after=10)
    print("page6 text bottom: %.0f" % bottom)
    # Two side-by-side scenes. Summer: the Sun high in a bright sky,
    # a green tree, a ball and flowers. Winter: the Sun low, the sky
    # getting dark early, a bare tree, a snowman. No children, no
    # faces. Under each scene a plain gold bar shows the daylight
    # with no numbers: a long bar for summer, a short bar for winter.
    _panel(c, 54, 175, 234, 110, SKY)
    _ground(c, 64, 278, 185)
    _sun(c, 170, 255, r=18, ray=11)
    _tree(c, 105, 185, s=0.75)
    _ball(c, 215, 198, r=13)
    _flower(c, 150, 185, s=0.9, petal=RED)
    _flower(c, 180, 185, s=0.9, petal=GOLD_DARK)
    _flower(c, 255, 185, s=0.9, petal=RED)
    _label(c, "summer", 171, 158)
    _panel(c, 324, 175, 234, 110, DUSK)
    _ground(c, 334, 548, 185, color=LIGHT_GRAY)
    _sun(c, 525, 215, r=16, ray=10)
    _bare_tree(c, 375, 185, s=0.8)
    _snowman(c, 450, 185, s=0.7)
    _label(c, "winter", 441, 158)
    # Daylight bars, no numbers.
    c.setFillColor(GOLD)
    c.setStrokeColor(NAVY)
    c.setLineWidth(1.5)
    c.rect(54, 118, 234, 14, stroke=1, fill=1)
    c.rect(324, 118, 76, 14, stroke=1, fill=1)
    _label(c, "more daylight", 171, 100)
    _label(c, "less daylight", 362, 100)
    _footer(c, 6)
    c.showPage()


def _page7(c):
    _heading(c, "Remember These Facts")
    bottom = _body(c, P7_FACTS, 664, space_after=24)
    print("page7 text bottom: %.0f" % bottom)
    # A small Sun, a Moon, and three gold stars in one row. The Sun
    # sits on the left, labelled "day". The Moon and stars sit on the
    # right, labelled "night". No faces.
    _sun(c, 170, 235, r=30, ray=16)
    _moon(c, 360, 235, r=26)
    _star(c, 425, 245, r=12)
    _star(c, 465, 260, r=11)
    _star(c, 495, 225, r=11)
    _label(c, "day", 170, 165)
    _label(c, "night", 425, 165)
    _footer(c, 7)
    c.showPage()


# ---------------------------------------------------------------------------
# Build, split, preview, verify
# ---------------------------------------------------------------------------

def _sha8(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        h.update(f.read())
    return h.hexdigest()[:8]


def _plain(text):
    return text.replace("<b>", "").replace("</b>", "")


ALL_SENTENCES = (P2_SENTENCES + P3_SENTENCES + P4_SENTENCES
                 + P5_SENTENCES + P6_SENTENCES + P7_FACTS)
ALL_LABELS = (P2_LABELS + P3_LABELS + P4_LABELS + P5_LABELS
              + P6_LABELS + P7_LABELS)


def build():
    os.makedirs(OUT_DIR, exist_ok=True)
    c = canvas.Canvas(BUNDLE, pagesize=LETTER)
    _page_cover(c)
    _page2(c)
    _page3(c)
    _page4(c)
    _page5(c)
    _page6(c)
    _page7(c)
    c.save()

    reader = PdfReader(BUNDLE)
    assert len(reader.pages) == 7, "bundle must have 7 pages"
    # Split every page into its own per-page PDF, losslessly.
    for i, name in enumerate(PAGE_NAMES):
        w = PdfWriter()
        w.add_page(reader.pages[i])
        with open(os.path.join(
                OUT_DIR, "patterns-in-the-sky-%s.pdf" % name),
                "wb") as f:
            w.write(f)

    # Previews for every page, 300 dpi.
    for i in range(7):
        page_no = i + 1
        subprocess.run(["pdftoppm", "-png", "-r", "300", "-singlefile",
                        "-f", str(page_no), "-l", str(page_no),
                        BUNDLE,
                        os.path.join(OUT_DIR, "preview-%d" % page_no)],
                       check=True)

    # Verbatim text checks: every approved sentence present, no dash.
    text = "\n".join((p.extract_text() or "") for p in reader.pages)
    norm = " ".join(text.split())
    for s in ALL_SENTENCES:
        ps = _plain(s)
        assert ps in norm, "missing approved sentence: %s" % ps
    for lab in ALL_LABELS:
        assert lab in norm, "missing label: %s" % lab
    assert "\u2014" not in text, "em dash found"
    assert "\u2013" not in text, "en dash found"
    # Her 2026-12-07 corrections, verbatim.
    assert "The Sun appears to move across the sky every day." in norm, \
        "Page 2 appears-to-move wording missing"
    assert "Sometimes we can see the Moon during the day too." in norm, \
        "Page 3 Moon-during-the-day wording missing"
    assert "The Moon looks like it changes shape." in norm, \
        "Page 4 looks-like wording missing"
    assert "The Moon looks different on different nights." in norm, \
        "Page 4 looks-different wording missing"
    assert "We can see stars in the night sky." in norm, \
        "Page 5/7 stars wording missing"
    assert "The Sun Appears to Move Across the Sky" in norm, \
        "Page 2 heading wording missing"
    # The old "come out" wording the corrections replaced must be gone.
    assert "come out" not in norm, \
        "'come out' must not appear"
    # The old wording the corrections replaced must be gone.
    assert "The Sun moves across the sky every day." not in norm, \
        "old Page 2 wording must not appear"
    assert "The Moon changes shape." not in norm, \
        "old Page 4 wording must not appear"
    assert "The Moon changes a little each night." not in norm, \
        "old Page 4 wording must not appear"
    assert "The change happens again and again." not in norm, \
        "old Page 4 wording must not appear"
    assert "same stars" not in norm, \
        "'same stars' must not appear"
    assert "find them again" not in norm, \
        "star-position prediction must not appear"
    assert "tonight" not in norm, "'tonight' must not appear"
    assert "tomorrow night" not in norm, "'tomorrow night' must not appear"
    # Scope guardrails: no advanced astronomy, no phase names, no
    # questions, no "child", no "copy".
    for word in ("orbit", "axis", "revolution", "rotation", "crescent",
                 "gibbous", "constellation", "phase", "full moon",
                 "new moon"):
        assert word not in norm.lower(), \
            "forbidden word present: %s" % word
    assert "child" not in norm, "'child' must not appear"
    assert "copy" not in norm.lower(), "'copy' must not appear"
    assert text.count("?") == 0, "unexpected question mark count: %d" % (
        text.count("?"))
    # Vocabulary is bold where first introduced. ("Daylight" is
    # capitalised in the sentence because it starts the sentence.)
    bold_src = " ".join(P2_SENTENCES + P6_SENTENCES)
    for word in ("<b>observe</b>", "<b>pattern</b>", "<b>rises</b>",
                 "<b>sets</b>", "<b>Daylight</b>", "<b>season</b>"):
        assert word in bold_src, "vocabulary not bolded: %s" % word
    for p in reader.pages:
        assert float(p.mediabox.width) == 612
        assert float(p.mediabox.height) == 792

    print("built %s %s" % (BUNDLE, _sha8(BUNDLE)))
    for name in PAGE_NAMES:
        path = os.path.join(
            OUT_DIR, "patterns-in-the-sky-%s.pdf" % name)
        print("  %s %s" % (name, _sha8(path)))


if __name__ == "__main__":
    build()
