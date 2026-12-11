#!/usr/bin/env python3
"""Grade 1 Science - Patterns in the Sky Practice.

Plan approved by her 2026-12-10 with two changes:
(1) Page 2 is a visual MATCHING activity, not a sequencing
activity: four Moon pictures matched to four appearance
descriptions, with no timeline, no arrows joining pictures in
order, no numbering that reads as a sequence, and no words
like "first", "next", "then", or "after" in a sequence sense.
No phase names anywhere. (2) Page 5 "Look at the sky tonight"
box includes a checkbox option "I did not see the Moon", and
the Parent Guide is updated accordingly. Pages 1, 3, and 4 as
planned. All science, design, and curriculum guardrails
retained.

v2 revision (2026-12-10, her review of the built v1 pack):
Pages 1-4 APPROVED exactly as shown and are carried over
byte-identical from v1. Page 5 only: smaller Suns in Row 1
and Row 4 and slightly smaller seasonal objects, so the
pictures have breathing room and no ray touches a box
border. Rows 2 and 3, all questions, answer order, and the
Moon observation are unchanged. This builder assembles the
v2 bundle from the locked v1 pages 1-4 plus a freshly built
Page 5; it never rebuilds Pages 1-4 or touches the Parent
Guide.

Five student pages plus a separate 1-page Parent Guide.
Companion to the approved Book 6 mini-textbook "Patterns in
the Sky" (finalized and locked 2026-12-07, muse/grade1-handoff
commit 05d4ee41). VECTOR ONLY: every picture is drawn with
reportlab primitives. No generated images, no voice, no stock
photos, no downloads. Data cost 0%.

Vector drawing functions (_sun, _moon, _half_moon, _crescent,
_hidden_moon, _star, _tree, _bare_tree, _snowman, _ball,
_flower, _ground, _label) are copied verbatim from the
textbook builder build_patterns_in_the_sky_REF.py (SHA-256
verified a916bc99). The REF _panel is renamed _sky_panel
here because the worksheet light panel helper already uses
the name _panel; the body is unchanged. The header, footer,
and logo come from build_phonics_az, which carries the
canonical Learning Made Simple logo verbatim from
generate_worksheet.py::draw_logo. Page structure, per-page
PDF splitting, preview rendering, and verification follow
build_plant_and_animal_parts_and_their_functions_practice.py.

Do NOT finalize, lock, commit, push, merge, deploy, upload
to R2, or publish. Present for one visual review only.
"""

import hashlib
import math
import os
import subprocess

from reportlab.lib.colors import HexColor
from reportlab.lib.pagesizes import letter as _letter  # noqa: F401
from reportlab.pdfbase.pdfmetrics import stringWidth
from reportlab.pdfgen import canvas

from build_phonics_az import (NAVY, PAGE_HEIGHT, PAGE_WIDTH, TEAL,
                              draw_footer, draw_header, draw_logo)

TITLE = "Patterns in the Sky"
SUBTITLE = "Practice"

ADULT_GREY = HexColor("#37474F")
PANEL_FILL = HexColor("#F4F9F9")
PANEL_STROKE = HexColor("#D9E7E7")
BOX_STROKE = HexColor("#7FA3B5")
LIGHT_TEAL = HexColor("#E3F2F2")
LIGHT_BLUE = HexColor("#C9E4F0")
GOLD = HexColor("#F4B63E")

# Textbook palette (from the REF builder).
NAVY_DARK = HexColor("#16304A")
INK = HexColor("#202A33")
GRAY = HexColor("#5A6B7A")
LIGHT_GRAY = HexColor("#C9D2D9")
GOLD_DARK = HexColor("#D9A400")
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

OUT_DIR = os.path.join(os.path.expanduser("~"), "workspace",
                       "your_files", "patterns-in-the-sky")


# ---------------------------------------------------------------------------
# Vector drawing functions, verbatim from the textbook REF builder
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


def _sky_panel(c, x, y, w, h, fill):
    """A rounded sky panel with a navy outline."""
    c.setFillColor(fill)
    c.setStrokeColor(NAVY)
    c.setLineWidth(STROKE)
    c.roundRect(x, y, w, h, 8, stroke=1, fill=1)


def _label(c, text, cx, y, size=13.5):
    c.setFillColor(NAVY)
    c.setFont("Helvetica-Bold", size)
    c.drawCentredString(cx, y, text)


# ---------------------------------------------------------------------------
# Worksheet layout helpers (from the Book 4 practice builder)
# ---------------------------------------------------------------------------

def _fit(text, font, size, max_w, what):
    """Fail the build if a line would overflow its panel."""
    w = stringWidth(text, font, size)
    assert w <= max_w, "%s is %.1fpt, over %dpt: %r" % (
        what, w, max_w, text)
    return w


def _panel(pdf, x, y, w, h, fill=PANEL_FILL, stroke=BOX_STROKE):
    """A light rounded panel. (x, y) is the bottom-left corner."""
    pdf.setFillColor(fill)
    pdf.setStrokeColor(stroke)
    pdf.setLineWidth(1)
    pdf.roundRect(x, y, w, h, 14, stroke=1, fill=1)


def _header(pdf):
    draw_header(pdf, TITLE, SUBTITLE, title_size=22,
                subtitle_size=15)


def _page_title(pdf, title, subtitle, instruction):
    """Page title at 642, subtitle at 624 (teal bold 12.5),
    instruction line(s) at 606 (and 588). subtitle may be
    None, in which case instruction lines start at 624.
    instruction is a string (one line) or a list of lines.
    Returns 592, the y of the top of the content area."""
    _fit(title, "Helvetica-Bold", 15, 532, "page title")
    pdf.setFillColor(NAVY)
    pdf.setFont("Helvetica-Bold", 15)
    pdf.drawCentredString(PAGE_WIDTH / 2, 642, title)
    if subtitle:
        _fit(subtitle, "Helvetica-Bold", 12.5, 532,
             "page subtitle")
        pdf.setFillColor(TEAL)
        pdf.setFont("Helvetica-Bold", 12.5)
        pdf.drawCentredString(PAGE_WIDTH / 2, 624, subtitle)
        iy = 606
    else:
        iy = 624
    pdf.setFillColor(ADULT_GREY)
    pdf.setFont("Helvetica", 12)
    lines = instruction if isinstance(instruction, list) \
        else [instruction]
    for line in lines:
        _fit(line, "Helvetica", 12, 532, "instruction")
        pdf.drawCentredString(PAGE_WIDTH / 2, iy, line)
        iy -= 18
    return 592


def _guide_header(pdf):
    """The brand header for the Parent Guide, without the
    Name and Date fields (this page is for the adult, not
    the child)."""
    pdf.setFillColor(TEAL)
    pdf.rect(0, PAGE_HEIGHT - 14, PAGE_WIDTH, 14, stroke=0, fill=1)
    draw_logo(pdf, 60, PAGE_HEIGHT - 86)
    pdf.setStrokeColor(TEAL)
    pdf.setLineWidth(1)
    pdf.line(218, PAGE_HEIGHT - 88, 218, PAGE_HEIGHT - 48)
    pdf.setFillColor(TEAL)
    pdf.setFont("Helvetica-Bold", 15)
    pdf.drawString(234, PAGE_HEIGHT - 68, TITLE)
    pdf.setFillColor(NAVY)
    pdf.setFont("Helvetica-Bold", 13)
    pdf.drawString(234, PAGE_HEIGHT - 90, "Parent Guide")
    pdf.setStrokeColor(TEAL)
    pdf.setLineWidth(1.6)
    pdf.line(60, PAGE_HEIGHT - 104, PAGE_WIDTH - 60,
             PAGE_HEIGHT - 104)


def _pill(pdf, text, cx, cy, w=128, h=38, size=11.5):
    """A word or phrase in a light rounded pill, centred at
    (cx, cy). The child draws a line to it."""
    _panel(pdf, cx - w / 2, cy - h / 2, w, h)
    _fit(text, "Helvetica-Bold", size, w - 16, "pill text")
    pdf.setFillColor(NAVY)
    pdf.setFont("Helvetica-Bold", size)
    pdf.drawCentredString(cx, cy - 4, text)


def _sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def _wrap_lines(text, font, size, max_w):
    """Wrap a paragraph to the given width. Returns a list
    of lines."""
    words = text.split(" ")
    lines = []
    cur = ""
    for w in words:
        trial = (cur + " " + w).strip()
        if stringWidth(trial, font, size) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def _guide_text(pdf, x, y, text, font="Helvetica", size=11,
                max_w=500, leading=12):
    """Draw a wrapped paragraph. Returns the y below it."""
    for line in _wrap_lines(text, font, size, max_w):
        pdf.setFont(font, size)
        pdf.drawString(x, y, line)
        y -= leading
    return y

# ---------------------------------------------------------------------------
# Approved content, verbatim
# ---------------------------------------------------------------------------

# --- Page 1: Where Is the Sun? ---
# Three Sun pictures in one wide sky panel, as in textbook
# Page 2: morning Sun low on the left, noon Sun high, evening
# Sun low on the right, with the curved arrow over them. The
# word pills below are SHUFFLED (evening, morning, noon) so
# the matching is real, not positional. Answers: morning Sun
# to morning (pill 2), noon Sun to noon (pill 3), evening Sun
# to evening (pill 1). Then circle the noon picture, the Sun
# high in the sky.
P1_TITLE = "Where Is the Sun?"
P1_SUBTITLE = "The Sun appears to move across the sky."
P1_INSTRUCTION = [
    "Draw a line from each Sun picture to the word that goes with it.",
    "Then circle the picture that shows the Sun high in the sky.",
]
P1_WORDS = ["evening", "morning", "noon"]
P1_CLOSING = "The Sun rises in the morning and sets in the evening."

# --- Page 2: The Moon Looks Different (APPROVED CHANGE) ---
# A visual MATCHING activity, not a sequence. Four Moon
# pictures on the left, four appearance descriptions on the
# right, both in shuffled order. No timeline, no arrows
# joining pictures in order, no numbering, no words like
# "first", "next", "then", or "after" in a sequence sense.
# No phase names anywhere.
# Moons top to bottom: thin curve, round circle, not there
# (faint dotted outline), half circle.
# Pills top to bottom: half circle, round circle, not there,
# thin curve.
# Answers: thin curve to thin curve (pill 4), round circle to
# round circle (pill 2), not there to not there (pill 3),
# half circle to half circle (pill 1).
P2_TITLE = "The Moon Looks Different"
P2_SUBTITLE = "The Moon looks different on different nights."
P2_INSTRUCTION = "Draw a line from each Moon to how it looks."
P2_PILLS = ["half circle", "round circle", "not there", "thin curve"]
P2_CLOSING = "The Moon looks like it changes shape."

# --- Page 3: Day or Night? ---
# Six small sky pictures in two rows of three, shuffled.
# Row 1: night (Moon and stars), day (Sun and tree),
# sometimes (Moon in a light daytime sky). Row 2: day (Sun),
# night (Moon and stars), night (Moon and stars). Three boxes
# below: Day, Night, Sometimes.
# Answers: Day takes the two Sun pictures. Night takes the
# three Moon and stars pictures. Sometimes takes the Moon in
# the daytime sky.
P3_TITLE = "Day or Night?"
P3_SUBTITLE = "We can see stars in the night sky."
P3_INSTRUCTION = [
    "Draw a line from each sky picture to the box it goes in.",
    "The Moon can sometimes be seen during the day too.",
]

# --- Page 4: More Daylight or Less Daylight? ---
# Summer scene (Sun high, green tree, ball, flowers) and
# winter scene (Sun low, bare tree, snowman), as in textbook
# Page 6. A plain gold bar under each scene, long for summer,
# short for winter, with no labels and no numbers. The word
# pills below are shuffled: less daylight on the left, more
# daylight on the right. Answers: summer to more daylight,
# winter to less daylight. Then circle summer for more
# daylight and winter for less daylight. One short line names
# spring and fall as in between.
P4_TITLE = "More Daylight or Less Daylight?"
P4_SUBTITLE = ("In summer, there is more daylight. "
               "In winter, there is less daylight.")
P4_INSTRUCTION = [
    "Draw a line from each season to how much daylight it has.",
    "Then circle the season with more daylight and the season "
    "with less daylight.",
]
P4_IN_BETWEEN = "In spring and fall, the days are in between."

# --- Page 5: Show What You Know ---
# Four short checks, one per teaching idea. The question is
# on the left, three small pictures on the right. Answer
# positions vary: Q1 position 1, Q2 position 3, Q3 position 2,
# Q4 position 1.
# Q1: morning Sun (low left), noon Sun (high), evening Sun
# (low right). Answer: the morning Sun, position 1.
# Q2: round Moon, half Moon, thin curve Moon. Answer: the
# thin curve, position 3.
# Q3: day (Sun), night (Moon and stars), day (Sun and tree).
# Answer: night, position 2.
# Q4: summer (ball and flowers), winter (snowman), winter
# (bare tree and low Sun). Answer: summer, position 1.
# Then the "Look at the sky tonight" box: draw the Moon as
# seen tonight, circle day or night, or check the
# "I did not see the Moon" box (APPROVED CHANGE).
P5_TITLE = "Show What You Know"
P5_SUBTITLE = "Circle the right picture in each row."
P5_QUESTIONS = [
    ["1. Which picture shows", "the Sun in the morning?"],
    ["2. Which Moon looks", "like a thin curve?"],
    ["3. Which picture", "shows night?"],
    ["4. Which season has", "more daylight?"],
]
P5_BOX_TITLE = "Look at the sky tonight"
P5_DRAW_LINE = ["Draw the Moon", "as you see it."]
P5_CIRCLE_ONE = "Circle one:"
P5_NOT_SEEN = "I did not see the Moon"

# --- Parent Guide ---
GUIDE_TITLE = "How to Use This Pack"
GUIDE_INTRO = ("Read the textbook together first, or remind "
               "your child of the key ideas: the Sun appears to "
               "move across the sky, the Moon looks different on "
               "different nights, and summer has more daylight "
               "than winter. Let your child try first, and praise "
               "every good try.")
ADULT_GUIDANCE = ("Look at the sky together often, and let your "
                  "child describe what they see in their own "
                  "words. Ask what is the same each day and what "
                  "looks different. Praise careful looking and "
                  "honest answers. Keep it short and fun, and "
                  "follow your child's questions wherever they "
                  "lead.")
GUIDE_FOOTER = ("Grade 1 Science: Patterns in the Sky Practice. "
                "For parents, not for the child.")

GUIDE_SECTIONS = [
    ("How to help", [
        "Page 1: The Sun is low in the morning, high at noon, "
        "and low again in the evening. Draw a line from each "
        "picture to its word, and circle the Sun high in the "
        "sky.",
        "Page 2: Name what each Moon looks like together. Then "
        "draw a line from each Moon to how it looks. Some nights "
        "we cannot see the Moon at all.",
        "Page 3: Look at each sky picture together. Ask: Is it "
        "day or night? Then draw a line from each picture to "
        "the box it goes in. The Moon in a light daytime sky "
        "goes in Sometimes.",
        "Page 4: Talk about the two seasons first. Summer has "
        "a long gold bar and winter has a short gold bar. Then "
        "draw a line from each season to how much daylight it "
        "has, and circle summer and winter.",
        "Page 5: Read each question together and circle the "
        "right picture in each row. Then look at the sky "
        "tonight together and draw the Moon as you see it. If "
        "you cannot see the Moon, check the box.",
    ]),
    ("What your child learns", [
        "Say where the Sun is morning, noon, and evening, "
        "tell how the Moon looks on different nights, sort sky "
        "pictures into day, night, and sometimes, and compare "
        "daylight in summer and winter.",
    ]),
    ("Answers", [
        ("Page 1", "Morning Sun to morning, noon Sun to noon, "
                   "evening Sun to evening. Circle the noon "
                   "picture, the Sun high in the sky."),
        ("Page 2", "Thin curve to thin curve, round circle to "
                   "round circle, not there to not there, half "
                   "circle to half circle."),
        ("Page 3", "Day: the two Sun pictures. Night: the "
                   "three Moon and stars pictures. Sometimes: "
                   "the Moon in the daytime sky."),
        ("Page 4", "Summer to more daylight, winter to less "
                   "daylight. Circle summer for more daylight "
                   "and winter for less daylight."),
        ("Page 5", "1. The morning Sun, first picture. 2. The "
                   "thin curve Moon, third picture. 3. Night, "
                   "middle picture. 4. Summer, first picture. "
                   "In the sky box, any drawing of the Moon as "
                   "seen is correct, or the box checked for not "
                   "seeing the Moon."),
    ]),
    ("If your child finds it hard", [
        "Pages 1 to 3: Name the pictures together first. Let "
        "your child point instead of drawing lines. You can "
        "draw the line.",
        "Page 4: Point to the long bar and the short bar and "
        "ask which one is longer.",
        "Page 5: Do one row at a time. For the sky box, look "
        "together and talk about what you see before drawing.",
    ]),
    ("Try this next: Watch the Moon", [
        "Look at the Moon together for three nights and draw "
        "its shape each night. Some nights the Moon cannot be "
        "seen, and that is fine. Check the box instead of "
        "guessing a shape. Notice when it gets dark in summer "
        "and in winter.",
    ]),
    ("For adults", [ADULT_GUIDANCE]),
]


# ---------------------------------------------------------------------------
# Page 1 -- Where Is the Sun?
# ---------------------------------------------------------------------------

def build_p1_page(path):
    pdf = canvas.Canvas(path, pagesize=(PAGE_WIDTH, PAGE_HEIGHT))
    _header(pdf)
    _page_title(pdf, P1_TITLE, P1_SUBTITLE, P1_INSTRUCTION)
    # One wide sky panel holding all three Suns, as in textbook
    # Page 2. The curved arrow is drawn first so the noon Sun
    # sits over it, keeping the picture clean.
    _sky_panel(pdf, 40, 400, 532, 180, SKY)
    _ground(pdf, 52, 560, 425)
    pdf.setStrokeColor(NAVY)
    pdf.setLineWidth(2.5)
    p = pdf.beginPath()
    p.moveTo(140, 505)
    p.curveTo(200, 572, 412, 572, 472, 505)
    pdf.drawPath(p, stroke=1, fill=0)
    # Arrowhead at the evening end, pointing down-right.
    ux, uy = 0.707, -0.707
    tip = (472, 505)
    bx, by = tip[0] - ux * 14, tip[1] - uy * 14
    px, py = -uy, ux
    hw = 6
    q = pdf.beginPath()
    q.moveTo(*tip)
    q.lineTo(bx + px * hw, by + py * hw)
    q.lineTo(bx - px * hw, by - py * hw)
    q.close()
    pdf.setFillColor(NAVY)
    pdf.drawPath(q, stroke=0, fill=1)
    _tree(pdf, 306, 425, s=0.9)
    _sun(pdf, 140, 462, r=22, ray=13)
    _sun(pdf, 306, 525, r=22, ray=13)
    _sun(pdf, 472, 462, r=22, ray=13)
    # Word pills below, shuffled: evening, morning, noon.
    for word, cx in zip(P1_WORDS, [130, 306, 482]):
        _pill(pdf, word, cx, 350, w=150, h=42, size=13)
    _fit(P1_CLOSING, "Helvetica-Bold", 12.5, 532, "P1 closing")
    pdf.setFillColor(TEAL)
    pdf.setFont("Helvetica-Bold", 12.5)
    pdf.drawCentredString(PAGE_WIDTH / 2, 292, P1_CLOSING)
    draw_footer(pdf)
    pdf.showPage()
    pdf.save()


# ---------------------------------------------------------------------------
# Page 2 -- The Moon Looks Different (matching, not sequencing)
# ---------------------------------------------------------------------------

def build_p2_page(path):
    pdf = canvas.Canvas(path, pagesize=(PAGE_WIDTH, PAGE_HEIGHT))
    _header(pdf)
    _page_title(pdf, P2_TITLE, P2_SUBTITLE, P2_INSTRUCTION)
    # Four Moon pictures on the left, four appearance pills on
    # the right, both in shuffled order. No numbers, no arrows
    # joining the pictures, no timeline, no sequence words.
    # Moons top to bottom: thin curve, round circle, not there,
    # half circle.
    ys = [520, 420, 320, 220]
    _crescent(pdf, 150, ys[0], r=30)
    _moon(pdf, 150, ys[1], r=30)
    _hidden_moon(pdf, 150, ys[2], r=30)
    _half_moon(pdf, 150, ys[3], r=30)
    for pill, cy in zip(P2_PILLS, ys):
        _pill(pdf, pill, 462, cy, w=170, h=44, size=13)
    # A few small gold stars in the open middle, placed off the
    # matching rows so they never read as links between pictures.
    _star(pdf, 300, 552, r=8)
    _star(pdf, 318, 372, r=8)
    _star(pdf, 298, 272, r=8)
    _star(pdf, 312, 172, r=8)
    _fit(P2_CLOSING, "Helvetica-Bold", 13, 532, "P2 closing")
    pdf.setFillColor(TEAL)
    pdf.setFont("Helvetica-Bold", 13)
    pdf.drawCentredString(PAGE_WIDTH / 2, 128, P2_CLOSING)
    draw_footer(pdf)
    pdf.showPage()
    pdf.save()


# ---------------------------------------------------------------------------
# Page 3 -- Day or Night?
# ---------------------------------------------------------------------------

def _p3_day_sun_tree(pdf, x, y, w, h):
    """A light blue day panel with a Sun and a small tree."""
    cx = x + w / 2
    _sky_panel(pdf, x, y, w, h, SKY)
    _ground(pdf, x + 10, x + w - 10, y + 12)
    _sun(pdf, cx + 28, y + 68, r=16, ray=10)
    _tree(pdf, x + 38, y + 12, s=0.6)


def _p3_day_sun(pdf, x, y, w, h):
    """A light blue day panel with the Sun high and a small tree."""
    cx = x + w / 2
    _sky_panel(pdf, x, y, w, h, SKY)
    _ground(pdf, x + 10, x + w - 10, y + 12)
    _sun(pdf, cx, y + 72, r=18, ray=11)
    _tree(pdf, x + 30, y + 12, s=0.55)


def _p3_night(pdf, x, y, w, h, seed=0):
    """A dark night panel with a Moon and gold stars."""
    cx = x + w / 2
    _sky_panel(pdf, x, y, w, h, NAVY)
    _ground(pdf, x + 10, x + w - 10, y + 12, color=CREAM)
    _moon(pdf, cx + 28, y + 66, r=14)
    _star(pdf, x + 32, y + 78, r=8)
    _star(pdf, x + 62, y + 92, r=7)
    _star(pdf, x + 108, y + 88, r=8)
    _star(pdf, x + 130, y + 58, r=7)
    if seed:
        _star(pdf, x + 48, y + 48, r=6)
    _tree(pdf, x + 36, y + 12, s=0.55)


def _p3_day_moon(pdf, x, y, w, h):
    """A light blue daytime panel with the Moon in it: the
    Sometimes picture. The Moon can sometimes be seen during
    the day too."""
    cx = x + w / 2
    _sky_panel(pdf, x, y, w, h, SKY)
    _ground(pdf, x + 10, x + w - 10, y + 12)
    _moon(pdf, cx + 28, y + 66, r=14)
    _tree(pdf, x + 38, y + 12, s=0.6)


def build_p3_page(path):
    pdf = canvas.Canvas(path, pagesize=(PAGE_WIDTH, PAGE_HEIGHT))
    _header(pdf)
    _page_title(pdf, P3_TITLE, P3_SUBTITLE, P3_INSTRUCTION)
    xs = [40, 226, 412]
    # Row 1: night, day (Sun and tree), sometimes (daytime Moon).
    _p3_night(pdf, xs[0], 470, 160, 110)
    _p3_day_sun_tree(pdf, xs[1], 470, 160, 110)
    _p3_day_moon(pdf, xs[2], 470, 160, 110)
    # Row 2: day (Sun high), night, night.
    _p3_day_sun(pdf, xs[0], 340, 160, 110)
    _p3_night(pdf, xs[1], 340, 160, 110, seed=1)
    _p3_night(pdf, xs[2], 340, 160, 110, seed=0)
    # Three boxes below: Day, Night, Sometimes.
    for x, label in zip(xs, ["Day", "Night", "Sometimes"]):
        pdf.setFillColor(WHITE)
        pdf.setStrokeColor(TEAL)
        pdf.setLineWidth(2)
        pdf.roundRect(x, 100, 160, 175, 14, stroke=1, fill=1)
        _fit(label, "Helvetica-Bold", 16, 140, "P3 box label")
        pdf.setFillColor(TEAL)
        pdf.setFont("Helvetica-Bold", 16)
        pdf.drawCentredString(x + 80, 245, label)
    draw_footer(pdf)
    pdf.showPage()
    pdf.save()


# ---------------------------------------------------------------------------
# Page 4 -- More Daylight or Less Daylight?
# ---------------------------------------------------------------------------

def build_p4_page(path):
    pdf = canvas.Canvas(path, pagesize=(PAGE_WIDTH, PAGE_HEIGHT))
    _header(pdf)
    _page_title(pdf, P4_TITLE, P4_SUBTITLE, P4_INSTRUCTION)
    # Summer scene on the left, winter scene on the right, as in
    # textbook Page 6. No children, no faces, no numbers.
    _sky_panel(pdf, 40, 380, 256, 180, SKY)
    _ground(pdf, 50, 286, 395)
    _sun(pdf, 150, 520, r=18, ray=11)
    _tree(pdf, 95, 395, s=0.75)
    _ball(pdf, 205, 410, r=13)
    _flower(pdf, 140, 395, s=0.9, petal=RED)
    _flower(pdf, 168, 395, s=0.9, petal=GOLD_DARK)
    _flower(pdf, 248, 395, s=0.9, petal=RED)
    _sky_panel(pdf, 316, 380, 256, 180, DUSK)
    _ground(pdf, 326, 562, 395, color=LIGHT_GRAY)
    _sun(pdf, 520, 430, r=16, ray=10)
    _bare_tree(pdf, 360, 395, s=0.8)
    _snowman(pdf, 455, 395, s=0.7)
    _label(pdf, "summer", 168, 358)
    _label(pdf, "winter", 444, 358)
    # Plain gold daylight bars, no labels, no numbers: long for
    # summer, short for winter.
    pdf.setFillColor(GOLD)
    pdf.setStrokeColor(NAVY)
    pdf.setLineWidth(1.5)
    pdf.rect(52, 315, 232, 14, stroke=1, fill=1)
    pdf.rect(330, 315, 76, 14, stroke=1, fill=1)
    # Word pills below, shuffled: less daylight on the left,
    # more daylight on the right.
    _pill(pdf, "less daylight", 160, 262, w=170, h=44, size=13)
    _pill(pdf, "more daylight", 452, 262, w=170, h=44, size=13)
    _fit(P4_IN_BETWEEN, "Helvetica-Bold", 13, 532, "P4 in between")
    pdf.setFillColor(TEAL)
    pdf.setFont("Helvetica-Bold", 13)
    pdf.drawCentredString(PAGE_WIDTH / 2, 200, P4_IN_BETWEEN)
    draw_footer(pdf)
    pdf.showPage()
    pdf.save()

# ---------------------------------------------------------------------------
# Page 5 -- Show What You Know
# ---------------------------------------------------------------------------

def _p5_mini_sky(pdf, x, y, w, h, fill):
    """A small sky panel for a Page 5 choice picture."""
    _sky_panel(pdf, x, y, w, h, fill)


def _p5_sun_low(pdf, x, y, w, h, side):
    """A small day panel with the Sun low on one side.
    v2: smaller Sun (r=9, ray=6) and smaller tree (s=0.4) so
    the picture has breathing room; position unchanged."""
    cx = x + w / 2
    _p5_mini_sky(pdf, x, y, w, h, SKY)
    _ground(pdf, x + 6, x + w - 6, y + 8)
    sx = cx - 16 if side == "left" else cx + 16
    _sun(pdf, sx, y + 26, r=9, ray=6)
    _tree(pdf, x + w - 22 if side == "left" else x + 22, y + 8, s=0.4)


def _p5_sun_high(pdf, x, y, w, h):
    """A small day panel with the Sun high.
    v2: smaller Sun (r=9, ray=6) and smaller tree (s=0.4);
    the high Sun now clears the top border by 7pt (was 1pt);
    position unchanged."""
    cx = x + w / 2
    _p5_mini_sky(pdf, x, y, w, h, SKY)
    _ground(pdf, x + 6, x + w - 6, y + 8)
    _sun(pdf, cx, y + 40, r=9, ray=6)
    _tree(pdf, x + 22, y + 8, s=0.4)


def _p5_moon_pic(pdf, x, y, w, h, kind):
    """A small night panel with one Moon: round, half, or thin."""
    cx = x + w / 2
    cy = y + h / 2 + 2
    _p5_mini_sky(pdf, x, y, w, h, NAVY)
    if kind == "round":
        _moon(pdf, cx, cy, r=15)
    elif kind == "half":
        _half_moon(pdf, cx, cy, r=15)
    else:
        _crescent(pdf, cx, cy, r=15)
    _star(pdf, x + 14, y + h - 12, r=6)
    _star(pdf, x + w - 14, y + 14, r=6)


def _p5_day_pic(pdf, x, y, w, h, tree=False):
    """A small day panel with the Sun."""
    cx = x + w / 2
    _p5_mini_sky(pdf, x, y, w, h, SKY)
    _ground(pdf, x + 6, x + w - 6, y + 8)
    _sun(pdf, cx + 12, y + 38, r=13, ray=8)
    if tree:
        _tree(pdf, x + 22, y + 8, s=0.45)


def _p5_night_pic(pdf, x, y, w, h):
    """A small night panel with the Moon and stars."""
    cx = x + w / 2
    _p5_mini_sky(pdf, x, y, w, h, NAVY)
    _ground(pdf, x + 6, x + w - 6, y + 8, color=CREAM)
    _moon(pdf, cx + 16, y + 38, r=12)
    _star(pdf, x + 14, y + 44, r=7)
    _star(pdf, x + 30, y + 52, r=6)
    _star(pdf, x + w - 14, y + 14, r=6)
    _tree(pdf, x + 20, y + 8, s=0.45)


def _p5_summer_pic(pdf, x, y, w, h):
    """A small summer scene: Sun, tree, ball, flowers.
    v2: smaller Sun (r=8, ray=5, centre 2pt lower), smaller
    tree (s=0.45), smaller ball (r=8), smaller flower
    (s=0.55, moved 2pt right) for breathing room."""
    cx = x + w / 2
    _p5_mini_sky(pdf, x, y, w, h, SKY)
    _ground(pdf, x + 6, x + w - 6, y + 8)
    _sun(pdf, cx + 18, y + 42, r=8, ray=5)
    _tree(pdf, x + 20, y + 8, s=0.45)
    _ball(pdf, cx + 8, y + 18, r=8)
    _flower(pdf, x + w - 18, y + 8, s=0.55, petal=RED)


def _p5_winter_pic(pdf, x, y, w, h, snowman=True):
    """A small winter scene: low Sun, bare tree, snowman. With
    the snowman the Sun sits at the top left so it never hides
    behind the snowman; without it the Sun sits low at the
    right, as in the textbook winter scene.
    v2: smaller Sun (r=8, ray=5) in both cases, smaller bare
    tree (s=0.5), smaller snowman (s=0.38). The snowman-case
    Sun centre moved to (x+19, y+43): it now clears the left
    and top borders by 6pt (was 4pt and 1pt)."""
    _p5_mini_sky(pdf, x, y, w, h, DUSK)
    _ground(pdf, x + 6, x + w - 6, y + 8, color=LIGHT_GRAY)
    if snowman:
        _sun(pdf, x + 19, y + 43, r=8, ray=5)
    else:
        _sun(pdf, x + w - 20, y + 22, r=8, ray=5)
    _bare_tree(pdf, x + 22, y + 8, s=0.5)
    if snowman:
        _snowman(pdf, x + w / 2 + 8, y + 8, s=0.38)


def build_p5_page(path):
    pdf = canvas.Canvas(path, pagesize=(PAGE_WIDTH, PAGE_HEIGHT))
    _header(pdf)
    _page_title(pdf, P5_TITLE, P5_SUBTITLE, "")
    # Four rows. Question on the left (two lines), three small
    # pictures on the right. Answer positions: Q1 first, Q2
    # third, Q3 middle, Q4 first.
    xs = [296, 392, 488]
    pw, ph = 84, 62
    rows = [
        (548, [_p5_sun_low, _p5_sun_high, _p5_sun_low],
         [("left",), (), ("right",)]),
        (460, [_p5_moon_pic, _p5_moon_pic, _p5_moon_pic],
         [("round",), ("half",), ("thin",)]),
        (372, [_p5_day_pic, _p5_night_pic, _p5_day_pic],
         [(False,), (), (True,)]),
        (284, [_p5_summer_pic, _p5_winter_pic, _p5_winter_pic],
         [(), (True,), (False,)]),
    ]
    for (cy, drawers, argsets), lines in zip(rows, P5_QUESTIONS):
        pdf.setFillColor(NAVY)
        pdf.setFont("Helvetica-Bold", 12)
        for i, line in enumerate(lines):
            _fit(line, "Helvetica-Bold", 12, 240, "P5 question")
            pdf.drawString(40, cy + 8 - i * 18, line)
        for drawer, args, x in zip(drawers, argsets, xs):
            drawer(pdf, x, cy - ph / 2, pw, ph, *args)
    # "Look at the sky tonight" box.
    _panel(pdf, 40, 62, 532, 140, fill=LIGHT_TEAL, stroke=TEAL)
    _fit(P5_BOX_TITLE, "Helvetica-Bold", 13, 500, "P5 box title")
    pdf.setFillColor(NAVY)
    pdf.setFont("Helvetica-Bold", 13)
    pdf.drawString(56, 184, P5_BOX_TITLE)
    pdf.setStrokeColor(BOX_STROKE)
    pdf.setLineWidth(1)
    pdf.rect(56, 78, 84, 84, stroke=1, fill=0)
    pdf.setFillColor(ADULT_GREY)
    pdf.setFont("Helvetica", 12)
    for i, line in enumerate(P5_DRAW_LINE):
        _fit(line, "Helvetica", 12, 170, "P5 draw line")
        pdf.drawString(152, 140 - i * 18, line)
    _fit(P5_CIRCLE_ONE, "Helvetica-Bold", 12, 200, "P5 circle one")
    pdf.setFillColor(NAVY)
    pdf.setFont("Helvetica-Bold", 12)
    pdf.drawString(340, 150, P5_CIRCLE_ONE)
    for word, bx in (("day", 340), ("night", 398)):
        w = 52 if word == "day" else 62
        pdf.setFillColor(WHITE)
        pdf.setStrokeColor(TEAL)
        pdf.setLineWidth(1.5)
        pdf.roundRect(bx, 112, w, 30, 8, stroke=1, fill=1)
        _fit(word, "Helvetica-Bold", 12, w - 10, "P5 day night")
        pdf.setFillColor(NAVY)
        pdf.setFont("Helvetica-Bold", 12)
        pdf.drawCentredString(bx + w / 2, 122, word)
    # Checkbox option for a night the Moon cannot be seen.
    pdf.setStrokeColor(NAVY)
    pdf.setLineWidth(1.5)
    pdf.rect(340, 78, 16, 16, stroke=1, fill=0)
    _fit(P5_NOT_SEEN, "Helvetica-Bold", 11.5, 210,
         "P5 not seen")
    pdf.setFillColor(NAVY)
    pdf.setFont("Helvetica-Bold", 11.5)
    pdf.drawString(362, 82, P5_NOT_SEEN)
    draw_footer(pdf)
    pdf.showPage()
    pdf.save()


# ---------------------------------------------------------------------------
# Parent Guide (separate 1-page PDF, never bundled with the student pages)
# ---------------------------------------------------------------------------

def build_parent_guide(path):
    """Build the Parent Guide. If the content overflows,
    tighten ONLY the structural spacing (gap after section
    headings, gap between sections); body leading and all
    wording stay unchanged."""
    pdf = canvas.Canvas(path, pagesize=(PAGE_WIDTH, PAGE_HEIGHT))
    _guide_header(pdf)
    pdf.setFillColor(NAVY)
    pdf.setFont("Helvetica-Bold", 16)
    pdf.drawCentredString(PAGE_WIDTH / 2, 656, GUIDE_TITLE)
    pdf.setFillColor(PANEL_FILL)
    pdf.setStrokeColor(PANEL_STROKE)
    pdf.setLineWidth(1)
    pdf.roundRect(40, 586, 532, 54, 14, stroke=1, fill=1)
    pdf.setFillColor(NAVY)
    y = _guide_text(pdf, 56, 616, GUIDE_INTRO, size=11,
                    max_w=500, leading=12)
    y = 574
    for heading, items in GUIDE_SECTIONS:
        pdf.setFillColor(TEAL)
        pdf.setFont("Helvetica-Bold", 13)
        pdf.drawString(40, y, heading)
        y -= 12
        pdf.setFillColor(NAVY)
        if heading == "Answers":
            for label, text in items:
                pdf.setFont("Helvetica-Bold", 11)
                pdf.drawString(56, y, label + ":")
                lw = stringWidth(label + ": ", "Helvetica-Bold", 11)
                y = _guide_text(pdf, 56 + lw, y, text,
                                size=11, max_w=500 - lw,
                                leading=12)
        else:
            for para in items:
                y = _guide_text(pdf, 56, y, para, size=11,
                                max_w=500, leading=12)
        y -= 2
    assert y >= 70, "Parent Guide overflowed: ended at y=%.1f" % y
    pdf.setFillColor(ADULT_GREY)
    pdf.setFont("Helvetica", 10)
    pdf.drawCentredString(PAGE_WIDTH / 2, 58, GUIDE_FOOTER)
    draw_footer(pdf)
    pdf.showPage()
    pdf.save()


# ---------------------------------------------------------------------------
# Build, split, preview, verify
# ---------------------------------------------------------------------------

def _build_bundle(path):
    """Assemble the bundle from the five freshly built pages,
    copied losslessly."""
    from pypdf import PdfReader, PdfWriter
    tmp = []
    builders = [build_p1_page, build_p2_page, build_p3_page,
                build_p4_page, build_p5_page]
    sources = []
    for i, builder in enumerate(builders):
        p = os.path.join(OUT_DIR, "_tmp_p%d.pdf" % (i + 1))
        builder(p)
        tmp.append(p)
        sources.append(p)
    writer = PdfWriter()
    for p in sources:
        for page in PdfReader(p).pages:
            writer.add_page(page)
    with open(path, "wb") as f:
        writer.write(f)
    for p in tmp:
        os.remove(p)


def _render_previews(bundle, guide):
    """Regenerate all preview PNGs at 300 dpi from the FINAL
    bundle and the FINAL Parent Guide with pdftoppm. Previews
    must come from the final files, never from an earlier
    build."""
    for i in range(1, 6):
        subprocess.run(
            ["pdftoppm", "-png", "-r", "300", "-f", str(i),
             "-l", str(i), "-singlefile", bundle,
             os.path.join(OUT_DIR, "preview-%d-v1" % i)],
            check=True)
    subprocess.run(
        ["pdftoppm", "-png", "-r", "300", "-singlefile", guide,
         os.path.join(OUT_DIR, "preview-guide-v1")],
        check=True)
    for name in ["preview-%d-v1.png" % i for i in range(1, 6)] + \
            ["preview-guide-v1.png"]:
        p = os.path.join(OUT_DIR, name)
        assert os.path.exists(p) and os.path.getsize(p) > 0, \
            "%s missing" % name


def _md5(path):
    h = hashlib.md5()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def _render_page(pdf_path, page_no, dpi, out_prefix):
    subprocess.run(
        ["pdftoppm", "-png", "-r", str(dpi), "-f", str(page_no),
         "-l", str(page_no), "-singlefile", pdf_path, out_prefix],
        check=True)
    return out_prefix + ".png"


# ---------------------------------------------------------------------------
# v2: assemble the revised bundle from the LOCKED v1 pages 1-4 plus a
# freshly built Page 5. Pages 1-4 are never rebuilt here: a rebuild
# would change their bytes through the embedded PDF timestamp, so
# the v1 per-page PDFs are copied losslessly into the v2 bundle.
# Only Page 5, its per-page PDF, and its preview are new in v2.
# The Parent Guide is untouched by this builder run.
# ---------------------------------------------------------------------------

V1_SINGLES = [
    ("patterns-in-the-sky-practice-p1-where-is-the-sun-v1.pdf",
     "cab2e765a65d9c88666fede4d13a0094f03dc5f62b0f574551ba998608eeba8c"),
    ("patterns-in-the-sky-practice-p2-the-moon-looks-different-v1.pdf",
     "c729d0ef04bb7717a018254a5ec6a18b8459efeefb0d0690a6e1e6474ea13dc3"),
    ("patterns-in-the-sky-practice-p3-day-or-night-v1.pdf",
     "176c0ce0df4f8227c91d91a993f0c3176f7af50c65197de89093053faaf3d302"),
    ("patterns-in-the-sky-practice-p4-more-daylight-or-less-daylight-v1.pdf",
     "529313995590acb35cd41037d30b597c9a5c736c07604998657069ff61711fa2"),
]
V1_BUNDLE = "patterns-in-the-sky-practice-v1.pdf"
V1_P5_SINGLE = "patterns-in-the-sky-practice-p5-show-what-you-know-v1.pdf"


def _build_bundle_v2(path):
    """Assemble bundle v2: locked v1 pages 1-4 plus fresh Page 5."""
    from pypdf import PdfReader, PdfWriter
    tmp_p5 = os.path.join(OUT_DIR, "_tmp_p5_v2.pdf")
    build_p5_page(tmp_p5)
    writer = PdfWriter()
    for name, _ in V1_SINGLES:
        for page in PdfReader(os.path.join(OUT_DIR, name)).pages:
            writer.add_page(page)
    for page in PdfReader(tmp_p5).pages:
        writer.add_page(page)
    with open(path, "wb") as f:
        writer.write(f)
    os.remove(tmp_p5)


def main():
    from pypdf import PdfReader, PdfWriter
    os.makedirs(OUT_DIR, exist_ok=True)
    bundle_v1 = os.path.join(OUT_DIR, V1_BUNDLE)
    bundle = os.path.join(OUT_DIR, "patterns-in-the-sky-practice-v2.pdf")
    single_p5 = os.path.join(
        OUT_DIR, "patterns-in-the-sky-practice-p5-show-what-you-know-v2.pdf")
    _build_bundle_v2(bundle)
    # Individual Page 5 PDF, split losslessly from the final
    # v2 bundle. Never build it from the raster preview PNG.
    bundle_pages = PdfReader(bundle).pages
    assert len(bundle_pages) == 5, "bundle v2 must have 5 pages"
    single = PdfWriter()
    single.add_page(bundle_pages[4])
    with open(single_p5, "wb") as f:
        single.write(f)
    # Preview for Page 5 only, at 300 dpi, from the FINAL v2
    # bundle. Pages 1-4 keep their v1 previews.
    subprocess.run(
        ["pdftoppm", "-png", "-r", "300", "-f", "5", "-l", "5",
         "-singlefile", bundle,
         os.path.join(OUT_DIR, "preview-5-v2")],
        check=True)
    assert os.path.exists(os.path.join(OUT_DIR, "preview-5-v2.png"))

    # --- Verification 1: v1 pages 1-4 untouched; all PDFs Letter. ---
    for name, want in V1_SINGLES:
        got = _sha256(os.path.join(OUT_DIR, name))
        assert got == want, "v1 single changed: %s" % name
    for path in [bundle, single_p5]:
        for page in PdfReader(path).pages:
            assert float(page.mediabox.width) == 612, \
                "width wrong in %s" % path
            assert float(page.mediabox.height) == 792, \
                "height wrong in %s" % path
    assert len(PdfReader(single_p5).pages) == 1, \
        "P5 single must be 1 page"
    print("VERIFICATION 1 PASS: v1 pages 1-4 byte-identical "
          "(hashes unchanged); bundle v2 and P5 single Letter 612x792")

    # --- Verification 2: ZERO raster images. ---
    for path in [bundle, single_p5]:
        out = subprocess.run(
            ["pdfimages", "-list", path], capture_output=True,
            text=True, check=True).stdout
        lines = [ln for ln in out.splitlines()
                 if ln.strip() and not ln.startswith("page")
                 and not ln.startswith("---")]
        assert not lines, "raster images in %s: %s" % (path, lines)
    print("VERIFICATION 2 PASS: zero raster images in bundle v2 "
          "and P5 single")

    # --- Verification 3: bundle v2 pages 1-4 pixel-identical to
    # v1 bundle pages at 400 dpi; P5 single pixel-identical to
    # bundle v2 page 5 at 400 dpi. ---
    for i in range(1, 5):
        a = _render_page(bundle_v1, i, 400, "/tmp/psp2_v1_p%d" % i)
        b = _render_page(bundle, i, 400, "/tmp/psp2_v2_p%d" % i)
        assert _md5(a) == _md5(b), \
            "bundle v2 page %d differs from v1 at 400 dpi" % i
        os.remove(a)
        os.remove(b)
    b5 = _render_page(bundle, 5, 400, "/tmp/psp2_bundle_p5")
    s5 = _render_page(single_p5, 1, 400, "/tmp/psp2_single_p5")
    assert _md5(b5) == _md5(s5), "P5 single differs from bundle v2 p5"
    os.remove(b5)
    os.remove(s5)
    print("VERIFICATION 3 PASS: bundle v2 pages 1-4 "
          "pixel-identical to v1 at 400 dpi; P5 single "
          "pixel-identical to bundle v2 page 5")

    # --- Verification 4: preview-5-v2 byte-identical to a fresh
    # 300 dpi render of bundle v2 page 5. ---
    fresh = _render_page(bundle, 5, 300, "/tmp/psp2_fresh_prev5")
    kept = os.path.join(OUT_DIR, "preview-5-v2.png")
    assert _md5(fresh) == _md5(kept), \
        "preview-5-v2 differs from fresh 300 dpi render"
    os.remove(fresh)
    print("VERIFICATION 4 PASS: preview-5-v2 byte-identical to "
          "fresh 300 dpi render")

    # --- Verification 5: Page 5 text byte-identical to v1 Page 5;
    # no dashes, codes, copy, child; approved fragments present. ---
    p5_v1 = " ".join(
        (PdfReader(os.path.join(OUT_DIR, V1_P5_SINGLE)).pages[0]
         .extract_text() or "").split())
    p5_v2 = " ".join(
        (PdfReader(single_p5).pages[0].extract_text() or "").split())
    assert p5_v1 == p5_v2, "Page 5 text changed from v1"
    assert "\u2014" not in p5_v2, "em dash on Page 5 v2"
    assert "\u2013" not in p5_v2, "en dash on Page 5 v2"
    assert "copy" not in p5_v2.lower(), "copy on Page 5 v2"
    for code in ("PS4", "SL.1", "L.1", "RI.1", "RL.1",
                 "1-LS1", "1-ESS1", "ESS1"):
        assert code not in p5_v2, \
            "standards code %r on Page 5 v2" % code
    assert "child" not in p5_v2.lower(), "child on Page 5 v2"
    for frag in [P5_TITLE, P5_SUBTITLE, P5_BOX_TITLE,
                 P5_DRAW_LINE[0], P5_DRAW_LINE[1], P5_CIRCLE_ONE,
                 "day", "night", P5_NOT_SEEN]:
        assert frag in p5_v2, "Page 5 fragment missing: %r" % frag
    for lines in P5_QUESTIONS:
        for line in lines:
            assert line in p5_v2, \
                "Page 5 question missing: %r" % line
    print("VERIFICATION 5 PASS: Page 5 text byte-identical to v1; "
          "no dashes, codes, copy, child; all fragments present")

    for name in ["patterns-in-the-sky-practice-v2.pdf",
                 "patterns-in-the-sky-practice-p5-show-what-you-know-v2.pdf",
                 "preview-5-v2.png"]:
        path = os.path.join(OUT_DIR, name)
        if name.endswith(".pdf"):
            print("%s %d bytes sha256 %s"
                  % (name, os.path.getsize(path), _sha256(path)))
        else:
            print("%s %d bytes md5 %s"
                  % (name, os.path.getsize(path), _md5(path)))
    print("builder sha256 %s"
          % _sha256(os.path.abspath(__file__)))
    print("BUILD COMPLETE. Data cost 0 percent (vector only).")


if __name__ == "__main__":
    main()
