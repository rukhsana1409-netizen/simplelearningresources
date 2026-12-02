#!/usr/bin/env python3
"""Grade 1 Science - Light and Its Sources Practice.

Plan approved by her 2026-12-01 with three refinements. Five
student pages plus a separate 1-page Parent Guide. This is a
worksheet pack that helps children apply what they learned from
the mini-textbook "Light and Its Sources" (finalized and locked
2026-12-01, muse/grade1-handoff commit 4a4494b8). The worksheets
build understanding, not simply repeat textbook sentences.

Refinements (binding):
1. Page 3: the unlit room is visually dark and the toy is not
   clearly visible, so the pictures show that light is needed
   to see.
2. Page 5 Part A Question 1 uses a lit candle (not the Sun).
   Choices: lit candle, Moon, mirror. Correct answer: lit
   candle. The Parent Guide notes that children must not
   handle real flames.
3. Page 4: two faint dotted pathways without arrowheads run
   Sun to ball and ball to eye. Children complete the arrows
   in the correct directions.

Revision 2026-12-01 (her final-review corrections): the Page 2
star is a scientifically recognizable point of light in a
night sky, not a five-pointed cartoon star; the Page 3 dark
room shows the toy's outline barely visible; Page 5 Question 3
is numbered "3." like Questions 1 and 2. Only Pages 2, 3, and
5 changed. Page 1, Page 4, and the Parent Guide are unchanged.

Page 1 What Gives Off Light? (circle): tell a true light
source from an object that only reflects light. Circle Sun,
lamp, firefly. Do not circle Moon, mirror, ball.
Page 2 Natural or Human-Made? (sort): draw a line from each
light source to the right box. Natural: Sun, star, firefly.
Human-made: lamp, flashlight, streetlight.
Page 3 Light Helps Us See (match): draw a line to show if you
can see. Sunny park: I can see. Bedroom with the lamp on:
I can see. Dark room: I cannot see.
Page 4 Follow the Light (draw): draw the arrows. Arrow 1
points from the Sun to the ball. Arrow 2 points from the
ball to the eye.
Page 5 Show What You Know (mixed + observation): Part A,
1. the lit candle, 2. flashlight to Human-Made, star to
Natural, 3. reflection. Part B, Look Around: draw a light
source found at home and something that reflects light.

Parent Guide: answers for all five pages, how to help,
what your child learns, support for children who find it
hard, the Flashlight and Ball activity, and the flame
safety note. No standards codes on student pages or the
Parent Guide. No printable answer key beyond the guide.

Shared design code (logo, header, footer) is imported
verbatim from build_phonics_az.py. Do not fork it here.
The Page 4 Sun, ball, and eye are vector-drawn in the
textbook's style (copied verbatim from
build_light_and_its_sources.py). Do not merge this builder
to main or deploy. The previews are for her one visual
review only.
"""

import hashlib
import math
import os
import subprocess

from reportlab.lib.colors import HexColor
from reportlab.lib.pagesizes import letter as _letter  # noqa: F401
from reportlab.pdfgen import canvas
from reportlab.pdfbase.pdfmetrics import stringWidth

from build_phonics_az import (NAVY, PAGE_HEIGHT, PAGE_WIDTH, TEAL,
                              draw_footer, draw_header, draw_logo)

TITLE = "Light and Its Sources"
SUBTITLE = "Practice"

ADULT_GREY = HexColor("#37474F")
PANEL_FILL = HexColor("#F4F9F9")
PANEL_STROKE = HexColor("#D9E7E7")
BOX_STROKE = HexColor("#7FA3B5")
LIGHT_TEAL = HexColor("#E3F2F2")
LIGHT_GREEN = HexColor("#E8F5E9")
LIGHT_GOLD = HexColor("#FFF8E1")
GOLD = HexColor("#F4B63E")
CORAL = HexColor("#E86A6A")
DOTTED_GREY = HexColor("#7A8A99")

# Vector illustration colours, copied from the textbook builder
# so Page 4 matches the textbook diagram exactly.
SUN_YELLOW = HexColor("#F7C948")
SUN_LIGHT = HexColor("#FCEFC0")
BALL_RED = HexColor("#D64545")
STROKE = 2.0  # one consistent outline weight for every vector shape

OUT_DIR = os.path.join(os.path.expanduser("~"), "workspace", "your_files",
                       "light-and-its-sources-practice")
IMG_DIR = OUT_DIR  # watercolor illustration JPEGs live beside the PDFs

# ---------------------------------------------------------------------------
# Approved content, verbatim
# ---------------------------------------------------------------------------

P1_INSTRUCTION = "Circle the things that give off their own light."
# Row 1 left to right, then row 2: answers are not in a pattern.
P1_ITEMS = [
    ("sun.jpg", "Sun"),
    ("mirror.jpg", "mirror"),
    ("lamp.jpg", "lamp"),
    ("moon.jpg", "Moon"),
    ("firefly.jpg", "firefly"),
    ("ball.jpg", "ball"),
]
P1_ANSWERS = ["Sun", "lamp", "firefly"]

P2_INSTRUCTION = "Draw a line from each light source to the right box."
# Row 1 left to right, then row 2: answers are not in a pattern.
P2_ITEMS = [
    ("sun.jpg", "Sun"),
    ("flashlight.jpg", "flashlight"),
    ("firefly.jpg", "firefly"),
    ("lamp.jpg", "lamp"),
    ("star.jpg", "star"),
    ("streetlight.jpg", "streetlight"),
]
P2_NATURAL = ["Sun", "star", "firefly"]
P2_HUMAN = ["lamp", "flashlight", "streetlight"]

P3_INSTRUCTION = "Draw a line to show if you can see."
P3_SCENES = [
    ("park-scene.jpg", "I can see"),
    ("bedroom-scene.jpg", "I can see"),
    ("dark-room-scene.jpg", "I cannot see"),
]

P4_INSTRUCTION = [
    "Draw arrows to show how light travels.",
    "Light goes from the Sun to the ball. Then it bounces off "
    "the ball to your eye.",
]

P5_INSTRUCTION = "Circle and draw. Then look around your home."
P5_Q1_ITEMS = [
    ("candle.jpg", "candle"),
    ("moon.jpg", "Moon"),
    ("mirror.jpg", "mirror"),
]
P5_Q1_ANSWER = "candle"
P5_Q2_ITEMS = [
    ("flashlight.jpg", "flashlight"),
    ("star.jpg", "star"),
]
P5_Q3_SENTENCE = ("When light bounces off an object, "
                  "we call it ___.")
P5_Q3_CHOICES = ["reflection", "darkness"]
P5_Q3_ANSWER = "reflection"
P5_SAFETY = "Ask an adult to help. Do not look at the Sun."

ADULT_GUIDANCE = ("Light is all around your child. Point out "
                  "lamps, the Sun, and mirrors at home. Ask: "
                  "Does it make its own light, or does light "
                  "bounce off it? Let your child try first. "
                  "Then talk about what they found.")


def _fit(text, font, size, max_w, what):
    """Fail the build if a line would overflow its panel."""
    w = stringWidth(text, font, size)
    assert w <= max_w, "%s is %.1fpt, over %dpt: %r" % (
        what, w, max_w, text)
    return w


def _draw_image(pdf, path, cx, cy, w, h):
    """Draw a JPEG illustration centred at (cx, cy), fitted
    inside a w-by-h box while preserving its aspect ratio.
    The picture is centred in the box; any leftover space
    stays empty. JPEGs embed as DCT, so the PDF stays small."""
    from PIL import Image as _PILImage
    with _PILImage.open(path) as im:
        iw, ih = im.size
    scale = min(w / iw, h / ih)
    dw, dh = iw * scale, ih * scale
    pdf.drawImage(path, cx - dw / 2, cy - dh / 2,
                  width=dw, height=dh, preserveAspectRatio=True,
                  mask="auto")


def _panel(pdf, x, y, w, h, fill=PANEL_FILL, stroke=PANEL_STROKE):
    """A light rounded panel. (x, y) is the bottom-left corner."""
    pdf.setFillColor(fill)
    pdf.setStrokeColor(stroke)
    pdf.setLineWidth(1)
    pdf.roundRect(x, y, w, h, 14, stroke=1, fill=1)


def _header(pdf):
    draw_header(pdf, TITLE, SUBTITLE, title_size=18,
                subtitle_size=12)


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
    the child). Uses the pack title so it fits."""
    pdf.setFillColor(TEAL)
    pdf.rect(0, PAGE_HEIGHT - 14, PAGE_WIDTH, 14, stroke=0, fill=1)
    draw_logo(pdf, 60, PAGE_HEIGHT - 86)
    pdf.setStrokeColor(TEAL)
    pdf.setLineWidth(1)
    pdf.line(218, PAGE_HEIGHT - 88, 218, PAGE_HEIGHT - 48)
    pdf.setFillColor(TEAL)
    pdf.setFont("Helvetica-Bold", 18)
    pdf.drawString(234, PAGE_HEIGHT - 68, TITLE)
    pdf.setFillColor(NAVY)
    pdf.setFont("Helvetica-Bold", 15)
    pdf.drawString(234, PAGE_HEIGHT - 90, "Parent Guide")
    pdf.setStrokeColor(TEAL)
    pdf.setLineWidth(1.6)
    pdf.line(60, PAGE_HEIGHT - 104, PAGE_WIDTH - 60,
             PAGE_HEIGHT - 104)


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


def _guide_text(pdf, x, y, text, font="Helvetica", size=11.5,
                max_w=500, leading=12.5):
    """Draw a wrapped paragraph. Returns the y below it."""
    for line in _wrap_lines(text, font, size, max_w):
        pdf.setFont(font, size)
        pdf.drawString(x, y, line)
        y -= leading
    return y


def _sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def _label(pdf, text, cx, y, size=13):
    """A centred navy bold label under a picture."""
    _fit(text, "Helvetica-Bold", size, 200, "label")
    pdf.setFillColor(NAVY)
    pdf.setFont("Helvetica-Bold", size)
    pdf.drawCentredString(cx, y, text)


def _pic_label(pdf, image, cx, cy, w, h, label, label_size=13):
    """A picture centred at (cx, cy) in a w-by-h box, with
    its word label centred below it."""
    _draw_image(pdf, image, cx, cy, w, h)
    _label(pdf, label, cx, cy - h / 2 - 16, size=label_size)


# ---------------------------------------------------------------------------
# Vector drawing helpers for Page 4, copied verbatim from the textbook
# builder (build_light_and_its_sources.py) so the Sun, ball, and eye
# match the textbook diagram exactly.
# ---------------------------------------------------------------------------

def _arrow(c, x1, y1, x2, y2, color=NAVY, width=STROKE, head=13):
    """A straight line with a filled triangle arrowhead at (x2, y2)."""
    dx, dy = x2 - x1, y2 - y1
    length = math.hypot(dx, dy)
    ux, uy = dx / length, dy / length
    bx, by = x2 - ux * head, y2 - uy * head
    c.setStrokeColor(color)
    c.setLineWidth(width)
    c.line(x1, y1, bx, by)
    px, py = -uy, ux
    hw = head * 0.42
    p = c.beginPath()
    p.moveTo(x2, y2)
    p.lineTo(bx + px * hw, by + py * hw)
    p.lineTo(bx - px * hw, by - py * hw)
    p.close()
    c.setFillColor(color)
    c.drawPath(p, stroke=0, fill=1)


def _tapered_rays(c, cx, cy, r1, r2, angles, color=GOLD, width=4.0):
    """Tapered triangular rays: wide at the base, pointed at the tip."""
    c.setFillColor(color)
    for a in angles:
        rad = math.radians(a)
        ux, uy = math.cos(rad), math.sin(rad)
        px, py = -uy, ux
        bx, by = cx + ux * r1, cy + uy * r1
        tx, ty = cx + ux * r2, cy + uy * r2
        p = c.beginPath()
        p.moveTo(bx + px * width, by + py * width)
        p.lineTo(tx, ty)
        p.lineTo(bx - px * width, by - py * width)
        p.close()
        c.drawPath(p, stroke=0, fill=1)


def _sun(c, cx, cy, r, rays=12, ray_len=14, color=GOLD):
    """Polished Sun: tapered rays, gold disc with a navy outline, and a
    small pale highlight so the disc reads warm, not flat."""
    _tapered_rays(c, cx, cy, r + 3, r + 3 + ray_len,
                  [i * 360.0 / rays for i in range(rays)], color=color,
                  width=max(3.0, r * 0.10))
    c.setFillColor(color)
    c.setStrokeColor(NAVY)
    c.setLineWidth(STROKE)
    c.circle(cx, cy, r, stroke=1, fill=1)
    c.setFillColor(SUN_LIGHT)
    c.circle(cx - r * 0.28, cy + r * 0.28, r * 0.26, stroke=0, fill=1)


def _ball(c, cx, cy, r):
    c.saveState()
    p = c.beginPath()
    p.circle(cx, cy, r)
    c.clipPath(p, stroke=0, fill=0)
    c.setFillColor(BALL_RED)
    c.rect(cx - r, cy - r, 2 * r, 2 * r, stroke=0, fill=1)
    c.setFillColor(HexColor("#FFFFFF"))
    c.rect(cx - r, cy - 9, 2 * r, 18, stroke=0, fill=1)
    c.restoreState()
    c.setStrokeColor(NAVY)
    c.setLineWidth(STROKE)
    c.circle(cx, cy, r, stroke=1, fill=0)


def _eye(c, cx, cy, w=56):
    h = w * 0.32
    p = c.beginPath()
    p.moveTo(cx - w / 2, cy)
    p.curveTo(cx - w / 4, cy + h, cx + w / 4, cy + h, cx + w / 2, cy)
    p.curveTo(cx + w / 4, cy - h, cx - w / 4, cy - h, cx - w / 2, cy)
    p.close()
    c.setStrokeColor(NAVY)
    c.setLineWidth(STROKE)
    c.setFillColor(HexColor("#FFFFFF"))
    c.drawPath(p, stroke=1, fill=1)
    c.setFillColor(NAVY)
    c.circle(cx, cy, w * 0.16, stroke=0, fill=1)
    c.setFillColor(HexColor("#000000"))
    c.circle(cx, cy, w * 0.08, stroke=0, fill=1)
    c.setFillColor(HexColor("#FFFFFF"))
    c.circle(cx + w * 0.05, cy + w * 0.05, w * 0.028, stroke=0, fill=1)


def _dotted_path(c, x1, y1, x2, y2):
    """A faint dotted pathway with NO arrowhead. The child
    completes the arrow along it. Light grey, thin, dashed."""
    c.setStrokeColor(DOTTED_GREY)
    c.setLineWidth(1.5)
    c.setDash(5, 4)
    c.line(x1, y1, x2, y2)
    c.setDash()  # back to solid


# ---------------------------------------------------------------------------
# Page 1 -- What Gives Off Light? (circle)
# ---------------------------------------------------------------------------

def build_p1_page(path):
    pdf = canvas.Canvas(path, pagesize=(PAGE_WIDTH, PAGE_HEIGHT))
    _header(pdf)
    _page_title(pdf, "What Gives Off Light?", None, P1_INSTRUCTION)
    img = lambda name: os.path.join(IMG_DIR, name)
    # Six pictures in two rows of three. The light sources
    # (Sun, lamp, firefly) are not in a pattern: row 1 is
    # Sun, mirror, lamp; row 2 is Moon, firefly, ball.
    xs = [126, 306, 486]
    ys = [465, 225]
    for i, (name, label) in enumerate(P1_ITEMS):
        _pic_label(pdf, img(name), xs[i % 3], ys[i // 3],
                   165, 165, label)
    draw_footer(pdf)
    pdf.showPage()
    pdf.save()


# ---------------------------------------------------------------------------
# Page 2 -- Natural or Human-Made? (sort)
# ---------------------------------------------------------------------------

def build_p2_page(path):
    pdf = canvas.Canvas(path, pagesize=(PAGE_WIDTH, PAGE_HEIGHT))
    _header(pdf)
    _page_title(pdf, "Natural or Human-Made?", None, P2_INSTRUCTION)
    img = lambda name: os.path.join(IMG_DIR, name)
    # Six pictures in two rows of three. Row 1 is Sun,
    # flashlight, firefly; row 2 is lamp, star, streetlight.
    xs = [126, 306, 486]
    ys = [490, 350]
    for i, (name, label) in enumerate(P2_ITEMS):
        _pic_label(pdf, img(name), xs[i % 3], ys[i // 3],
                   120, 120, label)
    # Two large boxes side by side. The child draws a line
    # from each picture to the right box.
    _panel(pdf, 60, 95, 220, 105, fill=LIGHT_GREEN,
           stroke=TEAL)
    _panel(pdf, 332, 95, 220, 105, fill=LIGHT_GOLD,
           stroke=GOLD)
    _fit("Natural", "Helvetica-Bold", 16, 200, "Natural box")
    pdf.setFillColor(NAVY)
    pdf.setFont("Helvetica-Bold", 16)
    pdf.drawCentredString(170, 140, "Natural")
    _fit("Human-Made", "Helvetica-Bold", 16, 200, "Human-Made box")
    pdf.drawCentredString(442, 140, "Human-Made")
    draw_footer(pdf)
    pdf.showPage()
    pdf.save()


# ---------------------------------------------------------------------------
# Page 3 -- Light Helps Us See (match)
# ---------------------------------------------------------------------------

def build_p3_page(path):
    pdf = canvas.Canvas(path, pagesize=(PAGE_WIDTH, PAGE_HEIGHT))
    _header(pdf)
    _page_title(pdf, "Light Helps Us See", None, P3_INSTRUCTION)
    img = lambda name: os.path.join(IMG_DIR, name)
    # Three scene rows on the left. The dark room picture is
    # genuinely dark and its toy is not clearly visible, so
    # the pictures show that light is needed to see.
    scene_ys = [495, 340, 185]
    for (name, _answer), cy in zip(P3_SCENES, scene_ys):
        _draw_image(pdf, img(name), 175, cy, 240, 140)
    # Two outcome boxes on the right. "I can see" sits level
    # with the sunny park; "I cannot see" sits level with
    # the dark room. The bedroom scene draws up to "I can see".
    _panel(pdf, 410, 467, 152, 56, fill=LIGHT_TEAL, stroke=TEAL)
    _panel(pdf, 410, 157, 152, 56, fill=PANEL_FILL,
           stroke=BOX_STROKE)
    _fit("I can see", "Helvetica-Bold", 15, 140, "I can see box")
    pdf.setFillColor(NAVY)
    pdf.setFont("Helvetica-Bold", 15)
    pdf.drawCentredString(486, 487, "I can see")
    _fit("I cannot see", "Helvetica-Bold", 15, 140,
         "I cannot see box")
    pdf.drawCentredString(486, 177, "I cannot see")
    draw_footer(pdf)
    pdf.showPage()
    pdf.save()


# ---------------------------------------------------------------------------
# Page 4 -- Follow the Light (draw the arrows)
# ---------------------------------------------------------------------------

def build_p4_page(path):
    pdf = canvas.Canvas(path, pagesize=(PAGE_WIDTH, PAGE_HEIGHT))
    _header(pdf)
    _page_title(pdf, "Follow the Light", None, P4_INSTRUCTION)
    # A small example arrow at the top, with its word under it.
    _arrow(pdf, 275, 538, 335, 538, head=12)
    pdf.setFillColor(NAVY)
    pdf.setFont("Helvetica-Bold", 11)
    pdf.drawCentredString(305, 520, "arrow")
    # The main diagram, vector-drawn in the textbook's style:
    # a large Sun on the left, a ball in the middle, an eye on
    # the right. No arrows and no labels on the diagram itself.
    sun_cx, sun_cy, sun_r = 110, 295, 60
    ball_cx, ball_cy, ball_r = 306, 295, 55
    eye_cx, eye_cy, eye_w = 498, 295, 85
    _sun(pdf, sun_cx, sun_cy, sun_r)
    _ball(pdf, ball_cx, ball_cy, ball_r)
    _eye(pdf, eye_cx, eye_cy, w=eye_w)
    # Two faint dotted pathways WITHOUT arrowheads. The child
    # completes the arrows along them in the correct
    # directions: Sun to ball, then ball to eye.
    # Path 1: from just past the Sun's ray tips to just
    # before the ball's left edge, level with the centres.
    _dotted_path(pdf, 194, 295, 245, 295)
    # Path 2: from the ball's upper right to just before
    # the eye's left edge, the same angled line the
    # textbook diagram uses.
    _dotted_path(pdf, 344, 333, 452, 287)
    draw_footer(pdf)
    pdf.showPage()
    pdf.save()


# ---------------------------------------------------------------------------
# Page 5 -- Show What You Know (mixed + observation)
# ---------------------------------------------------------------------------

def build_p5_page(path):
    pdf = canvas.Canvas(path, pagesize=(PAGE_WIDTH, PAGE_HEIGHT))
    _header(pdf)
    _page_title(pdf, "Show What You Know", None, P5_INSTRUCTION)
    img = lambda name: os.path.join(IMG_DIR, name)
    # --- Part A ---
    pdf.setFillColor(TEAL)
    pdf.setFont("Helvetica-Bold", 13)
    pdf.drawString(40, 568, "Part A")
    # Item 1: circle the light source. The choices are the
    # lit candle, the Moon, and the mirror. The Sun is not
    # used here.
    pdf.setFillColor(NAVY)
    pdf.setFont("Helvetica-Bold", 12)
    pdf.drawString(40, 548, "1. Circle the light source.")
    xs = [130, 306, 482]
    for (name, label), cx in zip(P5_Q1_ITEMS, xs):
        _pic_label(pdf, img(name), cx, 495, 110, 80, label)
    # Item 2: draw a line to the right word. The flashlight
    # goes to Human-Made, the star goes to Natural. The two
    # lines do not cross.
    pdf.setFillColor(NAVY)
    pdf.setFont("Helvetica-Bold", 12)
    pdf.drawString(40, 418, "2. Draw a line to the right word.")
    _pic_label(pdf, img("flashlight.jpg"), 150, 360, 95, 70,
               "flashlight")
    _pic_label(pdf, img("star.jpg"), 290, 360, 95, 70, "star")
    _panel(pdf, 420, 368, 132, 42, fill=LIGHT_GOLD, stroke=GOLD)
    _panel(pdf, 420, 318, 132, 42, fill=LIGHT_GREEN, stroke=TEAL)
    _fit("Human-Made", "Helvetica-Bold", 13, 120, "Human-Made word")
    pdf.setFillColor(NAVY)
    pdf.setFont("Helvetica-Bold", 13)
    pdf.drawCentredString(486, 382, "Human-Made")
    _fit("Natural", "Helvetica-Bold", 13, 120, "Natural word")
    pdf.drawCentredString(486, 332, "Natural")
    # Item 3: circle the word that fills the sentence. The
    # number "3." is drawn in the same bold navy type as the
    # "1." and "2." of Items 1 and 2, directly before the
    # centred sentence.
    pdf.setFillColor(ADULT_GREY)
    pdf.setFont("Helvetica", 12)
    _fit(P5_Q3_SENTENCE, "Helvetica", 12, 532, "item 3 sentence")
    _num_w = stringWidth("3. ", "Helvetica-Bold", 12)
    _sent_w = stringWidth(P5_Q3_SENTENCE, "Helvetica", 12)
    assert _num_w + _sent_w <= 532, "item 3 line overflows"
    _start_x = PAGE_WIDTH / 2 - (_num_w + _sent_w) / 2
    pdf.setFillColor(NAVY)
    pdf.setFont("Helvetica-Bold", 12)
    pdf.drawString(_start_x, 285, "3.")
    pdf.setFillColor(ADULT_GREY)
    pdf.setFont("Helvetica", 12)
    pdf.drawString(_start_x + _num_w, 285, P5_Q3_SENTENCE)
    _panel(pdf, 180, 235, 120, 35, fill=PANEL_FILL,
           stroke=BOX_STROKE)
    _panel(pdf, 312, 235, 120, 35, fill=PANEL_FILL,
           stroke=BOX_STROKE)
    _fit("reflection", "Helvetica-Bold", 13, 110, "reflection word")
    pdf.setFillColor(NAVY)
    pdf.setFont("Helvetica-Bold", 13)
    pdf.drawCentredString(240, 247, "reflection")
    _fit("darkness", "Helvetica-Bold", 13, 110, "darkness word")
    pdf.drawCentredString(372, 247, "darkness")
    # --- Part B ---
    pdf.setFillColor(TEAL)
    pdf.setFont("Helvetica-Bold", 13)
    pdf.drawString(40, 210, "Part B: Look Around")
    pdf.setFillColor(NAVY)
    pdf.setFont("Helvetica-Bold", 11)
    _fit("A light source I found at home", "Helvetica-Bold", 11,
         250, "Part B box 1 label")
    pdf.drawCentredString(165, 195, "A light source I found at home")
    _fit("Something that reflects light", "Helvetica-Bold", 11,
         250, "Part B box 2 label")
    pdf.drawCentredString(447, 195, "Something that reflects light")
    pdf.setFillColor(HexColor("#FFFFFF"))
    pdf.setStrokeColor(BOX_STROKE)
    pdf.setLineWidth(1.2)
    pdf.roundRect(40, 95, 250, 85, 12, stroke=1, fill=1)
    pdf.roundRect(322, 95, 250, 85, 12, stroke=1, fill=1)
    pdf.setFillColor(ADULT_GREY)
    pdf.setFont("Helvetica", 10.5)
    _fit(P5_SAFETY, "Helvetica", 10.5, 532, "safety line")
    pdf.drawCentredString(PAGE_WIDTH / 2, 78, P5_SAFETY)
    draw_footer(pdf)
    pdf.showPage()
    pdf.save()


# ---------------------------------------------------------------------------
# Parent Guide (separate 1-page PDF, never bundled with the student pages)
# ---------------------------------------------------------------------------

GUIDE_TITLE = "How to Use This Pack"
GUIDE_INTRO = ("Read the textbook together first, or remind "
               "your child of the key ideas. Point to the "
               "pictures and talk about them. Let your child "
               "try first, and give a hint only when stuck. "
               "Praise every good try.")
GUIDE_SECTIONS = [
    ("How to help", [
        "Page 1: Read the instruction aloud. Ask: Which "
        "things give off their own light? The Sun, the lamp, "
        "and the firefly do. The Moon, the mirror, and the "
        "ball only reflect light.",
        "Page 2: Let your child draw a line from each picture "
        "to Natural or Human-Made. If stuck, ask: Did people "
        "make it, or does it come from nature?",
        "Page 3: Talk about each picture first. Ask: Is there "
        "light here? Can you see? Then let your child draw "
        "the lines.",
        "Page 4: Trace the dotted lines together first. Then "
        "let your child draw the arrows: from the Sun to the "
        "ball, then from the ball to the eye.",
        "Page 5: Let your child try Part A first. For Part B, "
        "help your child look around the home and write the "
        "words if needed. Children must not handle real "
        "flames. An adult lights and handles any candle.",
    ]),
    ("What your child learns", [
        "Your child learns to tell a light source from "
        "something that only reflects light, to sort light "
        "sources into natural and human-made, to see that "
        "light is needed to see, to follow the path of light "
        "from a source to an object and then to the eye, and "
        "that light bouncing off an object is called "
        "reflection.",
    ]),
    ("Answers", [
        ("Page 1", "Circle the Sun, the lamp, and the "
                   "firefly. Do not circle the Moon, the "
                   "mirror, or the ball."),
        ("Page 2", "Natural: Sun, star, firefly. Human-made: "
                   "lamp, flashlight, streetlight."),
        ("Page 3", "Sunny park: I can see. Bedroom with the "
                   "lamp on: I can see. Dark room: I cannot "
                   "see."),
        ("Page 4", "Arrow 1 points from the Sun to the ball. "
                   "Arrow 2 points from the ball to the eye."),
        ("Page 5", "Part A: 1. The lit candle. 2. Flashlight "
                   "to Human-Made, star to Natural. "
                   "3. Reflection. Part B: Any correct light "
                   "source and any correct reflector your "
                   "child finds at home."),
    ]),
    ("If your child finds it hard", [
        "Page 1: Point to each picture and ask: Does it make "
        "its own light, or does light bounce off it?",
        "Page 2: Sort two pictures together first, then let "
        "your child do the rest.",
        "Page 3: Cover the dark room picture and ask: Can you "
        "see the toy now? Then uncover it.",
        "Page 4: Trace the dotted lines with a finger first, "
        "then draw the arrows.",
        "Page 5: Let your child point or say the answer. You "
        "can write the words.",
    ]),
    ("Try this next: Flashlight and Ball", [
        "In a dim room, shine a flashlight on a ball. Ask your "
        "child: Where is the bright spot? Can you see the "
        "ball? The light travels from the flashlight to the "
        "ball, then bounces off the ball to your eyes. That "
        "is why you can see it. Never shine a flashlight in "
        "eyes. Never look at the Sun. Do not touch a hot "
        "bulb. An adult stays with your child the whole time.",
    ]),
]


def build_parent_guide(path):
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
    y = _guide_text(pdf, 56, 616, GUIDE_INTRO, size=11.5,
                    max_w=500, leading=12.5)
    y = 574
    for heading, items in GUIDE_SECTIONS:
        pdf.setFillColor(TEAL)
        pdf.setFont("Helvetica-Bold", 13)
        pdf.drawString(40, y, heading)
        y -= 16
        pdf.setFillColor(NAVY)
        if heading == "Answers":
            for label, text in items:
                pdf.setFont("Helvetica-Bold", 11.5)
                pdf.drawString(56, y, label + ":")
                lw = stringWidth(label + ": ", "Helvetica-Bold",
                                 11.5)
                y = _guide_text(pdf, 56 + lw, y, text,
                                size=11.5, max_w=500 - lw,
                                leading=12.5)
                y -= 1
        else:
            for para in items:
                y = _guide_text(pdf, 56, y, para, size=11.5,
                                max_w=500, leading=12.5)
                y -= 1
        y -= 4
    assert y >= 70, "Parent Guide overflowed: ended at y=%.1f" % y
    pdf.setFillColor(ADULT_GREY)
    pdf.setFont("Helvetica", 10)
    pdf.drawCentredString(
        PAGE_WIDTH / 2, 58,
        "Grade 1 Science: Light and Its Sources Practice. "
        "For parents, not for the child.")
    draw_footer(pdf)
    pdf.showPage()
    pdf.save()


def _build_bundle(path):
    """Assemble the bundle from the five freshly built
    pages, copied losslessly."""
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


def _render_previews(bundle):
    """Regenerate ONLY the revised preview PNGs (2, 3, 5) at
    300 dpi from the FINAL bundle with pdftoppm. Previews 1
    and 4 and the guide preview are unchanged in this
    revision and are left exactly as they are. Previews must
    come from the final files, never from an earlier build."""
    for i in (2, 3, 5):
        subprocess.run(
            ["pdftoppm", "-png", "-r", "300", "-f", str(i),
             "-l", str(i), "-singlefile", bundle,
             os.path.join(OUT_DIR, "preview-%d" % i)],
            check=True)
    for name in ["preview-%d.png" % i for i in (2, 3, 5)]:
        p = os.path.join(OUT_DIR, name)
        assert os.path.exists(p) and os.path.getsize(p) > 0, \
            "%s missing" % name


def main():
    from pypdf import PdfReader, PdfWriter
    os.makedirs(OUT_DIR, exist_ok=True)
    # Every picture the pack uses must exist before building.
    for name in ["sun.jpg", "lamp.jpg", "firefly.jpg", "moon.jpg",
                 "mirror.jpg", "ball.jpg", "star.jpg",
                 "flashlight.jpg", "streetlight.jpg",
                 "park-scene.jpg", "bedroom-scene.jpg",
                 "dark-room-scene.jpg", "candle.jpg"]:
        p = os.path.join(IMG_DIR, name)
        assert os.path.exists(p), "missing image: %s" % p
    # The header title and subtitle start at x=234 and must
    # end inside the right margin (552).
    _fit(TITLE, "Helvetica-Bold", 18, 318, "header title")
    _fit(SUBTITLE, "Helvetica-Bold", 12, 318,
         "header subtitle")
    bundle = os.path.join(
        OUT_DIR, "light-and-its-sources-practice.pdf")
    guide = os.path.join(
        OUT_DIR,
        "light-and-its-sources-practice-parent-guide.pdf")
    _build_bundle(bundle)
    # The Parent Guide is unchanged in this revision: do NOT
    # rebuild it. The existing guide PDF is kept as is.
    assert os.path.exists(guide), "Parent Guide missing: %s" % guide
    # Individual per-page PDFs, split losslessly from the
    # final bundle (pypdf copies each page object
    # verbatim, so the vector text and pictures are
    # identical to the combined pack). Never build these
    # from the raster preview PNGs.
    page_names = ["what-gives-off-light",
                  "natural-or-human-made",
                  "light-helps-us-see",
                  "follow-the-light",
                  "show-what-you-know"]
    bundle_pages = PdfReader(bundle).pages
    for i, slug in enumerate(page_names):
        single = PdfWriter()
        single.add_page(bundle_pages[i])
        single_path = os.path.join(
            OUT_DIR,
            "light-and-its-sources-practice-p%d-%s.pdf"
            % (i + 1, slug))
        with open(single_path, "wb") as f:
            single.write(f)
    _render_previews(bundle)
    for name in ["light-and-its-sources-practice.pdf",
                 "light-and-its-sources-practice-parent-guide.pdf",
                 "light-and-its-sources-practice-p1-"
                 "what-gives-off-light.pdf",
                 "light-and-its-sources-practice-p2-"
                 "natural-or-human-made.pdf",
                 "light-and-its-sources-practice-p3-"
                 "light-helps-us-see.pdf",
                 "light-and-its-sources-practice-p4-"
                 "follow-the-light.pdf",
                 "light-and-its-sources-practice-p5-"
                 "show-what-you-know.pdf"]:
        path = os.path.join(OUT_DIR, name)
        print("%s %d bytes sha256 %s"
              % (name, os.path.getsize(path), _sha256(path)))
    # No em dash or en dash anywhere in the pack's text, no
    # standards codes on student pages or the Parent Guide.
    for name in ["light-and-its-sources-practice.pdf",
                 "light-and-its-sources-practice-"
                 "parent-guide.pdf"]:
        text = " ".join(
            (p.extract_text() or "")
            for p in PdfReader(os.path.join(OUT_DIR, name)).pages)
        norm = " ".join(text.split())
        assert "\u2014" not in text, "em dash in %s" % name
        assert "\u2013" not in text, "en dash in %s" % name
        for code in ("PS4", "SL.1", "L.1", "RI.1", "RL.1"):
            assert code not in norm, \
                "standards code %r in %s" % (code, name)
    bundle_pages_text = [
        " ".join((PdfReader(bundle).pages[i].extract_text()
                  or "").split())
        for i in range(5)]
    # Page 1: the instruction and all six labels, verbatim.
    p1 = bundle_pages_text[0]
    for frag in [P1_INSTRUCTION] + [label for _, label in P1_ITEMS]:
        assert frag in p1, "Page 1 fragment missing: %r" % frag
    # Page 2: the instruction, all six labels, and both boxes.
    p2 = bundle_pages_text[1]
    for frag in [P2_INSTRUCTION] + \
            [label for _, label in P2_ITEMS] + \
            ["Natural", "Human-Made"]:
        assert frag in p2, "Page 2 fragment missing: %r" % frag
    # Page 3: the instruction and both outcome labels.
    p3 = bundle_pages_text[2]
    for frag in [P3_INSTRUCTION, "I can see", "I cannot see"]:
        assert frag in p3, "Page 3 fragment missing: %r" % frag
    # Page 4: both instruction lines and the example arrow label.
    p4 = bundle_pages_text[3]
    for frag in P4_INSTRUCTION + ["arrow"]:
        assert frag in p4, "Page 4 fragment missing: %r" % frag
    # Page 5: the instruction, both part headings, the item
    # labels, the sentence, the two word choices, the two
    # observation box labels, and the safety line. The lit
    # candle is the Question 1 choice; the Sun is not used
    # as a choice here.
    p5 = bundle_pages_text[4]
    for frag in [P5_INSTRUCTION, "Part A", "Part B: Look Around",
                 "1. Circle the light source.",
                 "2. Draw a line to the right word.",
                 "candle", "Moon", "mirror",
                 "flashlight", "star", "Human-Made", "Natural",
                 P5_Q3_SENTENCE, "3. " + P5_Q3_SENTENCE,
                 "reflection", "darkness",
                 "A light source I found at home",
                 "Something that reflects light", P5_SAFETY]:
        assert frag in p5, "Page 5 fragment missing: %r" % frag
    # In the Parent Guide: the answers, the flame safety
    # note, the Flashlight and Ball activity, and its safety.
    guide_text = " ".join(
        (p.extract_text() or "")
        for p in PdfReader(guide).pages)
    guide_norm = " ".join(guide_text.split())
    for frag in ["Circle the Sun, the lamp, and the firefly.",
                 "Natural: Sun, star, firefly.",
                 "Sunny park: I can see.",
                 "Arrow 1 points from the Sun to the ball.",
                 "Part A: 1. The lit candle.",
                 "Children must not handle real flames.",
                 "Flashlight and Ball",
                 "Never shine a flashlight in eyes.",
                 "Never look at the Sun."]:
        assert frag in guide_norm, \
            "Parent Guide fragment missing: %r" % frag
    # The "For adults" guidance lives on the website
    # resource page, not in the Parent Guide. Confirm the
    # guide carries its own "What your child learns"
    # paraphrase instead of the guidance text.
    assert "Light is all around your child." not in guide_norm, \
        "For adults text leaked into guide"
    print("text checks: clean")


if __name__ == "__main__":
    main()
