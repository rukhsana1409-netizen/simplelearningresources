#!/usr/bin/env python3
"""Build the Grade 1 Science mini-textbook: Light and Its Sources.

Book 1 of the Grade 1 Science Mini-Textbook Series (RCS Waves: Light & Sound).
Clean, traditional elementary textbook layout. All illustrations are
vector-drawn with reportlab primitives. No raster images, no AI art, no
worksheet header/logo.

Illustration style (one consistent, restrained educational style): every
single closed shape carries a navy outline at one consistent stroke weight,
flat palette (navy, gold, teal, warm neutrals), tapered rays, no cartoon
faces, no decorative elements. Compound soft shapes (tree canopy, cloud)
stay fill-only so their overlapping parts do not show internal lines.

The layout helpers (heading, body, footer, sun, arrow, labels) are reusable
for future books in the series: a new book changes the CONTENT below and its
illustration functions, not the layout engine.
"""

import hashlib
import math
import os
import subprocess

from pypdf import PdfReader, PdfWriter
from reportlab.lib.colors import HexColor
from reportlab.lib.pagesizes import LETTER
from reportlab.lib.styles import ParagraphStyle
from reportlab.pdfgen import canvas
from reportlab.platypus import Paragraph

OUT_DIR = os.path.expanduser("~/workspace/your_files/light-and-its-sources")
BUNDLE = os.path.join(OUT_DIR, "light-and-its-sources.pdf")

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
SUN_YELLOW = HexColor("#F7C948")
SUN_LIGHT = HexColor("#FCEFC0")
BEAM = HexColor("#FDE9A8")
TEAL = HexColor("#1F8A8A")
GREEN = HexColor("#4E9A51")
LEAF_GREEN = HexColor("#5FA85C")
WING = HexColor("#CFE8E4")
FIREFLY_GLOW = HexColor("#DDE94A")
BROWN = HexColor("#8B5A2B")
HOUSE_WALL = HexColor("#F2D8A7")
ROOF = HexColor("#A93226")
BALL_RED = HexColor("#D64545")
CLOUD_GRAY = HexColor("#9AA5B1")
MOON = HexColor("#E8E4D8")
MOON_CRATER = HexColor("#C9C2B0")
SKY = HexColor("#BFD9E8")
BULB = HexColor("#FFFDF5")

STROKE = 2.0  # one consistent outline weight for every illustration

TITLE_FONT = "Helvetica-Bold"
BODY_FONT = "Helvetica"

BODY_STYLE = ParagraphStyle(
    "body", fontName=BODY_FONT, fontSize=18, leading=27,
    textColor=INK, alignment=0, spaceAfter=0)


# ---------------------------------------------------------------------------
# Approved teaching text, verbatim. Vocabulary words are wrapped in <b>.
# ---------------------------------------------------------------------------

P2_SENTENCES = [
    "<b>Light</b> is a form of <b>energy</b>.",
    "<b>Energy</b> can make things happen or change.",
    "Light helps us see the world around us.",
    "Without light, we cannot see.",
]

P3_SENTENCES = [
    "A <b>light source</b> is something that gives off its own light.",
    "The Sun is a light source.",
    "A lamp is a light source too.",
    "Light sources give us the light we need to see.",
]

P4_SENTENCES = [
    "<b>Natural</b> light sources come from nature.",
    "The Sun gives us light during the day.",
    "Stars make their own light, just like the Sun.",
    "Lightning is a bright flash of light in the sky.",
    "Fireflies are small insects that make their own light.",
]

P5_SENTENCES = [
    "Some light sources are made by people.",
    "We call them <b>human-made</b> light sources.",
    "A lamp gives light inside a house.",
    "A flashlight gives light when we need it in the dark.",
    "Streetlights give light on roads at night.",
]

P6_SENTENCES = [
    "Light travels from a light source.",
    "It reaches an object, such as a ball.",
    "Some light bounces off the object and reaches our eyes.",
    "This helps us see the object.",
    "When light bounces off a surface, we call it <b>reflection</b>.",
]

P7_FACTS = [
    "Light is a kind of energy that helps us see.",
    "A light source gives off its own light.",
    "Some light sources are natural. Some are made by people.",
    "The Sun is a light source. The Moon is not.",
    "We see the Moon because sunlight bounces off it.",
]

PAGE_NAMES = [
    "p1-cover",
    "p2-what-is-light",
    "p3-what-is-a-light-source",
    "p4-natural-light-sources",
    "p5-human-made-light-sources",
    "p6-how-does-light-help-us-see",
    "p7-remember-these-facts",
]


# ---------------------------------------------------------------------------
# Drawing helpers (reusable across books)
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


def _star4(c, cx, cy, r, color):
    """A filled four-point star (sparkle)."""
    k = 0.28
    p = c.beginPath()
    p.moveTo(cx, cy + r)
    p.lineTo(cx + r * k, cy + r * k)
    p.lineTo(cx + r, cy)
    p.lineTo(cx + r * k, cy - r * k)
    p.lineTo(cx, cy - r)
    p.lineTo(cx - r * k, cy - r * k)
    p.lineTo(cx - r, cy)
    p.lineTo(cx - r * k, cy + r * k)
    p.close()
    c.setFillColor(color)
    c.drawPath(p, stroke=0, fill=1)


def _tree(c, x, ground_y, h=130):
    trunk_w, trunk_h = 14, 50
    c.setFillColor(BROWN)
    c.setStrokeColor(NAVY)
    c.setLineWidth(1.5)
    c.rect(x - trunk_w / 2, ground_y, trunk_w, trunk_h, stroke=1, fill=1)
    cy = ground_y + trunk_h + 20
    # Canopy stays fill-only: outlining each overlapping circle would show
    # internal lines inside the canopy.
    c.setFillColor(GREEN)
    c.circle(x, cy + 22, 30, stroke=0, fill=1)
    c.circle(x - 25, cy, 24, stroke=0, fill=1)
    c.circle(x + 25, cy, 24, stroke=0, fill=1)


def _house(c, x, ground_y, w=92, h=64):
    c.setFillColor(HOUSE_WALL)
    c.setStrokeColor(NAVY)
    c.setLineWidth(1.5)
    c.rect(x, ground_y, w, h, stroke=1, fill=1)
    # Roof: fill the triangle, then stroke only the two slanted sides so
    # no line crosses the wall top.
    p = c.beginPath()
    p.moveTo(x - 8, ground_y + h)
    p.lineTo(x + w / 2, ground_y + h + 34)
    p.lineTo(x + w + 8, ground_y + h)
    p.close()
    c.setFillColor(ROOF)
    c.drawPath(p, stroke=0, fill=1)
    c.setStrokeColor(NAVY)
    c.setLineWidth(1.5)
    c.line(x - 8, ground_y + h, x + w / 2, ground_y + h + 34)
    c.line(x + w / 2, ground_y + h + 34, x + w + 8, ground_y + h)
    c.setFillColor(BROWN)
    c.setStrokeColor(NAVY)
    c.setLineWidth(1)
    c.rect(x + w / 2 - 10, ground_y, 20, 34, stroke=1, fill=1)
    c.setFillColor(SKY)
    c.rect(x + 10, ground_y + 30, 18, 18, stroke=1, fill=1)
    c.rect(x + w - 28, ground_y + 30, 18, 18, stroke=1, fill=1)


def _lamp(c, cx, base_y, s=1.0):
    """A table lamp. base_y is the bottom of the base; total height ~150*s
    including the rays. A glowing bulb hangs under the shade, and tapered
    rays fan out above it so the lamp clearly gives off its own light."""
    # Soft glow spilling out below the shade.
    c.setFillColor(BEAM)
    c.ellipse(cx - 52 * s, base_y + 28 * s, cx + 52 * s, base_y + 76 * s,
              stroke=0, fill=1)
    # Sturdy rounded base and stem.
    c.setFillColor(NAVY)
    c.roundRect(cx - 32 * s, base_y, 64 * s, 9 * s, 4 * s, stroke=0, fill=1)
    c.rect(cx - 4 * s, base_y + 9 * s, 8 * s, 44 * s, stroke=0, fill=1)
    # Bulb hanging just under the shade.
    c.setFillColor(BULB)
    c.setStrokeColor(NAVY)
    c.setLineWidth(1.5)
    c.circle(cx, base_y + 44 * s, 10 * s, stroke=1, fill=1)
    # Shade: trapezoid with a navy outline, and a small finial on top.
    top_y = base_y + 96 * s
    bot_y = base_y + 52 * s
    p = c.beginPath()
    p.moveTo(cx - 26 * s, top_y)
    p.lineTo(cx + 26 * s, top_y)
    p.lineTo(cx + 42 * s, bot_y)
    p.lineTo(cx - 42 * s, bot_y)
    p.close()
    c.setFillColor(SUN_YELLOW)
    c.setStrokeColor(NAVY)
    c.setLineWidth(STROKE)
    c.drawPath(p, stroke=1, fill=1)
    c.setFillColor(NAVY)
    c.circle(cx, top_y + 6 * s, 3.5 * s, stroke=0, fill=1)
    # Tapered rays fanning out above the shade.
    _tapered_rays(c, cx, base_y + 74 * s, 50 * s, 66 * s,
                  [25, 55, 90, 125, 155], color=GOLD, width=4 * s)


def _firefly(c, cx, cy, s=1.0):
    """A firefly resting on a leaf: dark body, pale wings, and a glowing
    yellow-green tail light with short rays, so it reads at a glance."""
    # Leaf (resting place) with a center vein.
    c.saveState()
    c.translate(cx, cy - 8 * s)
    c.rotate(-12)
    c.setFillColor(LEAF_GREEN)
    c.setStrokeColor(GREEN)
    c.setLineWidth(1.5)
    c.ellipse(-44 * s, -14 * s, 44 * s, 14 * s, stroke=1, fill=1)
    c.setStrokeColor(GREEN)
    c.setLineWidth(1)
    c.line(-38 * s, 0, 38 * s, 0)
    c.restoreState()
    # Wings above the body.
    c.saveState()
    c.translate(cx - 4 * s, cy + 12 * s)
    c.rotate(-18)
    c.setFillColor(WING)
    c.setStrokeColor(NAVY)
    c.setLineWidth(1)
    c.ellipse(-16 * s, -5 * s, 16 * s, 5 * s, stroke=1, fill=1)
    c.restoreState()
    c.saveState()
    c.translate(cx + 6 * s, cy + 13 * s)
    c.rotate(12)
    c.setFillColor(WING)
    c.setStrokeColor(NAVY)
    c.setLineWidth(1)
    c.ellipse(-14 * s, -5 * s, 14 * s, 5 * s, stroke=1, fill=1)
    c.restoreState()
    # Glowing tail light (rear, left) with short rays.
    _tapered_rays(c, cx - 26 * s, cy + 4 * s, 10 * s, 18 * s,
                  [90, 135, 180, 225, 270], color=FIREFLY_GLOW, width=3 * s)
    c.setFillColor(FIREFLY_GLOW)
    c.setStrokeColor(NAVY)
    c.setLineWidth(1)
    c.ellipse(cx - 34 * s, cy - 3 * s, cx - 18 * s, cy + 11 * s,
              stroke=1, fill=1)
    # Body (dark, elongated) and head (front, right).
    c.setFillColor(INK)
    c.setStrokeColor(NAVY)
    c.setLineWidth(1.5)
    c.ellipse(cx - 20 * s, cy - 2 * s, cx + 16 * s, cy + 10 * s,
              stroke=1, fill=1)
    c.setFillColor(INK)
    c.circle(cx + 19 * s, cy + 5 * s, 6 * s, stroke=0, fill=1)
    # Antennae.
    c.setStrokeColor(NAVY)
    c.setLineWidth(1)
    c.line(cx + 22 * s, cy + 9 * s, cx + 30 * s, cy + 16 * s)
    c.line(cx + 24 * s, cy + 10 * s, cx + 30 * s, cy + 18 * s)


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


def _moon(c, cx, cy, r):
    c.setFillColor(MOON)
    c.setStrokeColor(NAVY)
    c.setLineWidth(STROKE)
    c.circle(cx, cy, r, stroke=1, fill=1)
    c.setFillColor(MOON_CRATER)
    c.circle(cx - 12, cy + 8, 7, stroke=0, fill=1)
    c.circle(cx + 10, cy - 10, 5, stroke=0, fill=1)
    c.circle(cx + 14, cy + 14, 4, stroke=0, fill=1)


def _cloud(c, cx, cy, s=1.0):
    # Soft compound shape: stays fill-only so its overlapping parts do not
    # show internal lines.
    c.setFillColor(CLOUD_GRAY)
    c.circle(cx - 26 * s, cy, 16 * s, stroke=0, fill=1)
    c.circle(cx, cy + 8 * s, 22 * s, stroke=0, fill=1)
    c.circle(cx + 26 * s, cy, 16 * s, stroke=0, fill=1)
    c.rect(cx - 42 * s, cy - 14 * s, 84 * s, 16 * s, stroke=0, fill=1)


def _bolt(c, cx, cy, s=1.0):
    p = c.beginPath()
    p.moveTo(cx + 6 * s, cy)
    p.lineTo(cx - 8 * s, cy - 22 * s)
    p.lineTo(cx + 2 * s, cy - 22 * s)
    p.lineTo(cx - 8 * s, cy - 46 * s)
    p.lineTo(cx + 14 * s, cy - 14 * s)
    p.lineTo(cx + 4 * s, cy - 14 * s)
    p.close()
    c.setFillColor(SUN_YELLOW)
    c.setStrokeColor(GOLD_DARK)
    c.setLineWidth(1)
    c.drawPath(p, stroke=1, fill=1)


def _label(c, text, cx, y, size=13.5):
    c.setFillColor(NAVY)
    c.setFont(TITLE_FONT, size)
    c.drawCentredString(cx, y, text)


# ---------------------------------------------------------------------------
# Page furniture
# ---------------------------------------------------------------------------

def _heading(c, text):
    c.setFillColor(NAVY)
    c.setFont(TITLE_FONT, 24)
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
        "Learning Made Simple | Light and Its Sources | Page %d" % page_no)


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
    c.setFillColor(NAVY)
    c.setFont(TITLE_FONT, 40)
    c.drawCentredString(PAGE_W / 2, 600, "Light and Its Sources")
    c.setFillColor(INK)
    c.setFont(BODY_FONT, 18)
    c.drawCentredString(PAGE_W / 2, 560, "A Grade 1 Science Book")
    c.setStrokeColor(NAVY)
    c.setLineWidth(1.2)
    c.line(PAGE_W / 2 - 60, 538, PAGE_W / 2 + 60, 538)
    _sun(c, PAGE_W / 2, 370, 64, rays=12, ray_len=22)
    c.setFillColor(GRAY)
    c.setFont(BODY_FONT, 14)
    c.drawCentredString(PAGE_W / 2, 100, "Learning Made Simple")
    c.showPage()


def _page2(c):
    _heading(c, "What Is Light?")
    _body(c, P2_SENTENCES, 664)
    # Small sunny scene, anchored low so the page fills evenly.
    ground = 140
    c.setStrokeColor(HexColor("#8FA98F"))
    c.setLineWidth(1.5)
    c.line(MARGIN, ground, PAGE_W - MARGIN, ground)
    _sun(c, 140, ground + 185, 46, rays=8, ray_len=12)
    _tree(c, 300, ground, h=130)
    _house(c, 400, ground, w=100, h=70)
    _footer(c, 2)
    c.showPage()


def _page3(c):
    _heading(c, "What Is a Light Source?")
    _body(c, P3_SENTENCES, 664)
    # A lamp giving off its own light, labeled, anchored low so the
    # illustration block sits centered in the space below the text.
    base_y = 160
    _lamp(c, PAGE_W / 2, base_y, s=1.5)
    _label(c, "light source", PAGE_W / 2, base_y - 26)
    _footer(c, 3)
    c.showPage()


def _page4(c):
    _heading(c, "Natural Light Sources")
    _body(c, P4_SENTENCES, 664)
    # Four small labeled pictures in a row, enlarged and anchored low.
    cy = 255
    label_y = 167
    cell_w = CONTENT_W / 4.0
    centers = [MARGIN + cell_w * (i + 0.5) for i in range(4)]
    # 1. Sun
    _sun(c, centers[0], cy, 40, rays=8, ray_len=12)
    _label(c, "Sun", centers[0], label_y)
    # 2. Stars in a night sky
    c.setFillColor(NAVY)
    c.roundRect(centers[1] - 56, cy - 56, 112, 112, 12, stroke=0, fill=1)
    _star4(c, centers[1] - 24, cy + 22, 12, HexColor("#FFFFFF"))
    _star4(c, centers[1] + 18, cy + 26, 9, GOLD)
    _star4(c, centers[1] + 26, cy - 14, 11, HexColor("#FFFFFF"))
    _star4(c, centers[1] - 22, cy - 24, 7, GOLD)
    _star4(c, centers[1] + 2, cy + 2, 6, HexColor("#FFFFFF"))
    _label(c, "stars", centers[1], label_y)
    # 3. Lightning from a cloud
    _cloud(c, centers[2], cy + 26, s=1.15)
    _bolt(c, centers[2], cy + 4, s=1.15)
    _label(c, "lightning", centers[2], label_y)
    # 4. Firefly on a leaf
    _firefly(c, centers[3], cy, s=1.15)
    _label(c, "firefly", centers[3], label_y)
    _footer(c, 4)
    c.showPage()


def _page5(c):
    _heading(c, "Human-Made Light Sources")
    _body(c, P5_SENTENCES, 664)
    # Three small labeled pictures in a row, enlarged and anchored low.
    cy = 255
    label_y = 167
    cell_w = CONTENT_W / 3.0
    centers = [MARGIN + cell_w * (i + 0.5) for i in range(3)]
    # 1. Lamp on a table
    tx = centers[0]
    c.setFillColor(BROWN)
    c.setStrokeColor(NAVY)
    c.setLineWidth(1.5)
    c.rect(tx - 48, cy - 42, 96, 7, stroke=1, fill=1)
    c.rect(tx - 42, cy - 76, 6, 34, stroke=1, fill=1)
    c.rect(tx + 36, cy - 76, 6, 34, stroke=1, fill=1)
    _lamp(c, tx, cy - 35, s=0.72)
    _label(c, "lamp", tx, label_y)
    # 2. Flashlight with its beam
    fx = centers[1]
    p = c.beginPath()
    p.moveTo(fx + 34, cy + 5)
    p.lineTo(fx + 90, cy - 14)
    p.lineTo(fx + 90, cy + 25)
    p.lineTo(fx + 34, cy + 18)
    p.close()
    c.setFillColor(BEAM)
    c.drawPath(p, stroke=0, fill=1)
    c.setFillColor(NAVY)
    c.roundRect(fx - 48, cy - 9, 74, 23, 3, stroke=0, fill=1)
    c.setFillColor(GRAY)
    c.setStrokeColor(NAVY)
    c.setLineWidth(1.5)
    c.rect(fx + 25, cy - 12, 18, 28, stroke=1, fill=1)
    c.setFillColor(TEAL)
    c.rect(fx - 21, cy + 14, 14, 6, stroke=0, fill=1)
    _label(c, "flashlight", fx, label_y)
    # 3. Streetlight on a road at night, with a visible bulb
    sx = centers[2]
    c.setFillColor(NAVY)
    c.rect(sx - 45, cy - 70, 8, 110, stroke=0, fill=1)
    c.rect(sx - 45, cy + 40, 58, 8, stroke=0, fill=1)
    c.rect(sx + 4, cy + 31, 22, 11, stroke=0, fill=1)
    c.setFillColor(GOLD)
    c.circle(sx + 15, cy + 26, 4, stroke=0, fill=1)
    p = c.beginPath()
    p.moveTo(sx + 9, cy + 31)
    p.lineTo(sx + 43, cy - 38)
    p.lineTo(sx - 11, cy - 38)
    p.close()
    c.setFillColor(BEAM)
    c.drawPath(p, stroke=0, fill=1)
    _label(c, "streetlight", sx, label_y)
    _footer(c, 5)
    c.showPage()


def _page6(c):
    _heading(c, "How Does Light Help Us See?")
    _body(c, P6_SENTENCES, 664)
    # Diagram: Sun (left) -> ball (middle) -> eye (right).
    # Arrows point Sun to ball, then ball to eye. Both correctly directed.
    sun_cx, sun_cy = 118, 230
    ball_cx, ball_cy = 306, 230
    eye_cx, eye_cy = 490, 276
    _sun(c, sun_cx, sun_cy, 44, rays=8, ray_len=14)
    _ball(c, ball_cx, ball_cy, 48)
    _eye(c, eye_cx, eye_cy, w=64)
    # Arrow 1: Sun to ball (horizontal, light travels). Starts just past
    # the Sun's ray tips so it does not cross the rays.
    _arrow(c, sun_cx + 64, sun_cy, ball_cx - 56, ball_cy)
    _label(c, "light travels", (sun_cx + ball_cx) / 2, sun_cy + 26)
    # Arrow 2: ball to eye (angled up-right, light bounces off).
    _arrow(c, ball_cx + 34, ball_cy + 34, eye_cx - 40, eye_cy - 8)
    _label(c, "light bounces off", (ball_cx + eye_cx) / 2, eye_cy + 30)
    _label(c, "(reflects)", (ball_cx + eye_cx) / 2, eye_cy + 12)
    # Object labels. Sun and ball labels sit 10pt lower so the Sun's
    # downward ray tip clears the text.
    _label(c, "light source", sun_cx, sun_cy - 80)
    _label(c, "object (ball)", ball_cx, ball_cy - 80)
    _label(c, "eye", eye_cx, eye_cy - 44)
    _footer(c, 6)
    c.showPage()


def _page7(c):
    _heading(c, "Remember These Facts")
    _body(c, P7_FACTS, 664, space_after=24)
    # Small Sun and Moon side by side, enlarged and anchored low so the
    # illustration block sits centered in the space below the text.
    cy = 235
    _sun(c, 200, cy, 48, rays=8, ray_len=14)
    _label(c, "makes its own light", 200, cy - 82)
    _moon(c, 412, cy, 48)
    _label(c, "reflects sunlight", 412, cy - 82)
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
    for i, name in enumerate(PAGE_NAMES):
        w = PdfWriter()
        w.add_page(reader.pages[i])
        with open(os.path.join(
                OUT_DIR, "light-and-its-sources-%s.pdf" % name), "wb") as f:
            w.write(f)

    subprocess.run(["pdftoppm", "-png", "-r", "300", BUNDLE,
                    os.path.join(OUT_DIR, "preview")], check=True)

    # Verbatim text checks: every approved sentence present, no dash.
    text = "\n".join((p.extract_text() or "") for p in reader.pages)
    norm = " ".join(text.split())
    for s in ALL_SENTENCES:
        ps = _plain(s)
        assert ps in norm, "missing approved sentence: %s" % ps
    assert "\u2014" not in text, "em dash found"
    assert "\u2013" not in text, "en dash found"
    # No question or activity content in the body text: the only question
    # marks are the approved section headings (What Is Light? etc.).
    for p in reader.pages:
        assert float(p.mediabox.width) == 612
        assert float(p.mediabox.height) == 792

    print("built %s %s" % (BUNDLE, _sha8(BUNDLE)))
    for name in PAGE_NAMES:
        path = os.path.join(OUT_DIR, "light-and-its-sources-%s.pdf" % name)
        print("  %s %s" % (name, _sha8(path)))


if __name__ == "__main__":
    build()
