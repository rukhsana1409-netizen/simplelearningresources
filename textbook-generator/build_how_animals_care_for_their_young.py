#!/usr/bin/env python3
"""Build the Grade 1 Science mini-textbook: How Animals Care for Their
Young.

Book 5 of the Grade 1 Science Mini-Textbook Series (RCS Structure,
Function, and Information Processing; 1-LS1-2). Clean, traditional
elementary textbook layout. All illustrations are vector-drawn with
reportlab primitives. No raster images, no AI art, no worksheet
header/logo.

Illustration style (one consistent, restrained educational style, copied
from Books 1-4): every single closed shape carries a navy outline at
one consistent stroke weight, flat palette (navy, gold, teal, warm
neutrals), no decorative elements. The animals are a mother bird
feeding chicks, an emperor penguin with its chick, a dog with
puppies, and a bear with cubs. Page 6 makes the parent-offspring
behavior patterns especially clear: two cause-and-effect rows with
prominent arrows and labels.

The layout helpers (heading, body, footer, labels) are reused from
Book 4: a new book changes the CONTENT below and its illustration
functions, not the layout engine.
"""

import hashlib
import math
import os
import re
import subprocess

from pypdf import PdfReader, PdfWriter
from reportlab.lib.colors import HexColor
from reportlab.lib.pagesizes import LETTER
from reportlab.lib.styles import ParagraphStyle
from reportlab.pdfbase.pdfmetrics import stringWidth
from reportlab.pdfgen import canvas
from reportlab.platypus import Paragraph

OUT_DIR = os.path.expanduser(
    "~/workspace/your_files/how-animals-care-for-their-young")
BUNDLE = os.path.join(
    OUT_DIR, "how-animals-care-for-their-young.pdf")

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
SUN_LIGHT = HexColor("#FCEFC0")
TEAL = HexColor("#1F8A8A")
GREEN = HexColor("#4E9A51")
LEAF = HexColor("#5FA85C")
BROWN = HexColor("#8B5A2B")
DOG_BROWN = HexColor("#B07A45")
WOOD_LIGHT = HexColor("#E9C46A")
BOX_CREAM = HexColor("#E8DCC8")
ORANGE = HexColor("#E8862E")
SOIL = HexColor("#A67C52")
CREAM = HexColor("#F7F0DC")
RED = HexColor("#C0392B")
SKY = HexColor("#DCEEF5")
PENGUIN_GRAY = HexColor("#8A97A3")

STROKE = 2.0  # one consistent outline weight for every illustration

TITLE_FONT = "Helvetica-Bold"
BODY_FONT = "Helvetica"

BODY_STYLE = ParagraphStyle(
    "body", fontName=BODY_FONT, fontSize=18, leading=27,
    textColor=INK, alignment=0, spaceAfter=0)

SUB_STYLE = ParagraphStyle(
    "sub", fontName=TITLE_FONT, fontSize=20, leading=26,
    textColor=NAVY, alignment=0, spaceAfter=0)

CAPTION_STYLE = ParagraphStyle(
    "caption", fontName=BODY_FONT, fontSize=13.5, leading=18,
    textColor=INK, alignment=0, spaceAfter=0)

LABEL_STYLE = ParagraphStyle(
    "label", fontName=TITLE_FONT, fontSize=13.5, leading=18,
    textColor=NAVY, alignment=1, spaceAfter=0)


# ---------------------------------------------------------------------------
# Approved teaching text, verbatim, with her 2026-12-05 corrections:
# Page 2 uses "A parent is an animal that has offspring." and says
# many animal parents care for their young. Page 3 puppy whines when
# it needs help. Page 4 puppy stays consistent (mother comes to help).
# Page 5 specifies emperor penguins on the feet. Pages 6-7 use
# "Food, warmth, and protection help young animals survive and grow."
# ---------------------------------------------------------------------------

P2_SENTENCES = [
    "Animals have parents.",
    "A <b>parent</b> is an animal that has offspring.",
    "A young animal is called <b>offspring</b>.",
    "Offspring are the babies of animals.",
    "Many animal parents <b>care for</b> their young.",
    "To care for means to look after and help.",
    "Many parents help their offspring live and grow.",
]

P3_SENTENCES = [
    "Young animals have needs.",
    "A <b>need</b> is something an animal must have to live.",
    "Young animals need food, water, warmth, and safety.",
    "Young animals <b>communicate</b> their needs.",
    "To communicate means to tell or show what you need.",
    "A chick chirps when it is hungry.",
    "A puppy whines when it needs help.",
    "A baby penguin calls for its parent.",
    "Parents hear and see these signals.",
]

P4_SENTENCES = [
    "Parents <b>respond</b> to their young.",
    "To respond means to answer and help.",
    "When a chick chirps, its parent brings food.",
    "When a puppy whines, its mother comes to help it.",
    "When a baby penguin calls, its parent comes to it.",
    "Parents <b>feed</b> their young.",
    "To feed means to give food.",
    "Parents <b>protect</b> their young.",
    "To protect means to keep safe from harm.",
    "This helps the offspring <b>survive</b>.",
    "To survive means to live and grow.",
]

P5_SENTENCES = [
    "Parents feed their young.",
    "A mother bird brings food to her chicks.",
    "A mother dog feeds her puppies.",
    "Parents protect their young.",
    "An emperor penguin keeps its chick warm on its feet.",
    "A mother bear keeps her cubs close.",
    "Parents keep their young <b>safe</b>.",
    "Safe means free from harm.",
]

P5_CAPTIONS = [
    "A bird feeds its chicks.",
    "A dog feeds its puppies.",
    "An emperor penguin protects its chick.",
    "A bear protects its cubs.",
]

P6_SENTENCES = [
    "Parents and offspring follow <b>patterns</b>.",
    "A pattern is something that happens again and again.",
    "Young animals call when they need help.",
    "Parents hear the call and bring food.",
    "Young animals huddle close when they are cold.",
    "Parents keep them warm.",
    "These patterns help offspring survive.",
    "Food, warmth, and protection help young animals survive "
    "and grow.",
]

P6_LABELS = [
    "Young animals call.",
    "Parents bring food.",
    "Young animals huddle close.",
    "Parents keep them warm.",
]

P7_FACTS = [
    "Animals have parents. A young animal is called offspring.",
    "Young animals communicate their needs. They chirp, whine, "
    "and call.",
    "Parents respond. They feed, warm, and protect their young.",
    "Parents and offspring follow patterns. These patterns help "
    "offspring survive.",
    "Food, warmth, and protection help young animals survive "
    "and grow.",
]

PAGE_NAMES = [
    "p1-cover",
    "p2-what-are-parents-and-offspring",
    "p3-how-do-young-animals-communicate-their-needs",
    "p4-how-do-parent-animals-respond",
    "p5-feeding-and-protecting-young-animals",
    "p6-patterns-that-help-offspring-survive",
    "p7-remember-these-facts",
]


# ---------------------------------------------------------------------------
# Drawing helpers (copied from Book 4)
# ---------------------------------------------------------------------------

def _arrow(c, x1, y1, x2, y2, color=NAVY, width=STROKE, head=10):
    """A straight line with a filled triangle arrowhead at the far end."""
    dx, dy = x2 - x1, y2 - y1
    length = math.hypot(dx, dy)
    ux, uy = dx / length, dy / length
    c.setStrokeColor(color)
    c.setLineWidth(width)
    c.line(x1, y1, x2, y2)
    px, py = -uy, ux
    hw = head * 0.42
    bx, by = x2 - ux * head, y2 - uy * head
    p = c.beginPath()
    p.moveTo(x2, y2)
    p.lineTo(bx + px * hw, by + py * hw)
    p.lineTo(bx - px * hw, by - py * hw)
    p.close()
    c.setFillColor(color)
    c.drawPath(p, stroke=0, fill=1)


def _leader(c, tx, ty, px, py, text, size=13.5, align="left"):
    """A small navy label with a thin leader line to the part at (px, py).
    The line always leaves from the end of the text nearest the part,
    so it never crosses through the label itself. align is "left"
    (text starts at tx), "right" (text ends at tx), or "center"
    (text centred on tx)."""
    c.setFillColor(NAVY)
    c.setFont(TITLE_FONT, size)
    w = stringWidth(text, TITLE_FONT, size)
    if align == "left":
        c.drawString(tx, ty, text)
        lo, hi = tx, tx + w
    elif align == "right":
        c.drawRightString(tx, ty, text)
        lo, hi = tx - w, tx
    else:
        c.drawCentredString(tx, ty, text)
        lo, hi = tx - w / 2, tx + w / 2
    c.setStrokeColor(NAVY)
    c.setLineWidth(1)
    if px < lo:
        c.line(lo - 4, ty + 4, px, py)
    elif px > hi:
        c.line(hi + 4, ty + 4, px, py)
    else:
        c.line(tx, ty + 12, px, py)


def _label(c, text, cx, y, size=13.5):
    c.setFillColor(NAVY)
    c.setFont(TITLE_FONT, size)
    c.drawCentredString(cx, y, text)


def _wrap_label(c, text, cx, top_y, width=190):
    """A centred bold navy label, wrapped to width, drawn below top_y.
    Returns the bottom y."""
    p = Paragraph(text, LABEL_STYLE)
    w, h = p.wrap(width, 1000)
    p.drawOn(c, cx - w / 2, top_y - h)
    return top_y - h


def _wrap_caption(c, text, cx, top_y, width=240):
    """A centred caption, wrapped to width, drawn below top_y.
    Returns the bottom y."""
    p = Paragraph(text, CAPTION_STYLE)
    w, h = p.wrap(width, 1000)
    p.drawOn(c, cx - w / 2, top_y - h)
    return top_y - h


def _bird(c, cx, cy, s=1.0):
    """A small bird in side view, facing right."""
    c.setFillColor(TEAL)
    c.setStrokeColor(NAVY)
    c.setLineWidth(STROKE)
    c.ellipse(cx - 16 * s, cy - 10 * s, cx + 12 * s, cy + 10 * s,
              stroke=1, fill=1)
    c.circle(cx + 12 * s, cy + 10 * s, 8 * s, stroke=1, fill=1)
    p = c.beginPath()
    p.moveTo(cx + 19 * s, cy + 12 * s)
    p.lineTo(cx + 28 * s, cy + 9 * s)
    p.lineTo(cx + 19 * s, cy + 6 * s)
    p.close()
    c.setFillColor(GOLD_DARK)
    c.drawPath(p, stroke=0, fill=1)
    c.setFillColor(NAVY)
    c.circle(cx + 14 * s, cy + 12 * s, 1.8 * s, stroke=0, fill=1)
    c.setStrokeColor(NAVY)
    c.setLineWidth(1.5)
    q = c.beginPath()
    q.moveTo(cx - 8 * s, cy + 4 * s)
    q.curveTo(cx - 2 * s, cy - 2 * s, cx + 6 * s, cy - 2 * s,
              cx + 8 * s, cy + 4 * s)
    c.drawPath(q, stroke=1, fill=0)
    # Tail: two lines at the back.
    c.setLineWidth(2)
    c.line(cx - 14 * s, cy + 2 * s, cx - 24 * s, cy + 8 * s)
    c.line(cx - 14 * s, cy - 2 * s, cx - 24 * s, cy - 4 * s)
    # Legs: two short lines with tiny feet.
    c.setLineWidth(2.5)
    c.line(cx - 4 * s, cy - 10 * s, cx - 4 * s, cy - 18 * s)
    c.line(cx + 4 * s, cy - 10 * s, cx + 4 * s, cy - 18 * s)
    c.setLineWidth(2)
    c.line(cx - 7 * s, cy - 18 * s, cx - 1 * s, cy - 18 * s)
    c.line(cx + 1 * s, cy - 18 * s, cx + 7 * s, cy - 18 * s)


def _dog_leg(c, cx, cy, lx_top, ly_top, lx_paw, ly_paw, s=1.0):
    """One dog leg: a sturdy tapered shape from the body down to a
    rounded paw. Wide enough to read as a real leg, nearly vertical
    so the dog stands squarely."""
    p = c.beginPath()
    p.moveTo(cx + (lx_top - 3.5) * s, cy + ly_top * s)
    p.lineTo(cx + (lx_top + 3.5) * s, cy + ly_top * s)
    p.lineTo(cx + (lx_paw + 3) * s, cy + ly_paw * s)
    p.lineTo(cx + (lx_paw - 3) * s, cy + ly_paw * s)
    p.close()
    c.setFillColor(DOG_BROWN)
    c.setStrokeColor(NAVY)
    c.setLineWidth(1.5)
    c.drawPath(p, stroke=1, fill=1)
    c.ellipse(cx + (lx_paw - 4.5) * s, cy + (ly_paw - 2) * s,
              cx + (lx_paw + 4.5) * s, cy + (ly_paw + 2.8) * s,
              stroke=1, fill=1)


def _dog(c, cx, cy, s=1.0):
    """A small dog in side view, facing right. Four sturdy tapered
    legs with rounded paws, a rounded body, a head with a floppy ear
    and snout, and a curved tail."""
    c.setFillColor(DOG_BROWN)
    c.setStrokeColor(NAVY)
    c.setLineWidth(STROKE)
    c.ellipse(cx - 24 * s, cy - 12 * s, cx + 14 * s, cy + 11 * s,
              stroke=1, fill=1)
    c.circle(cx + 18 * s, cy + 11 * s, 11 * s, stroke=1, fill=1)
    c.setFillColor(BROWN)
    c.ellipse(cx + 8 * s, cy + 9 * s, cx + 16 * s, cy + 23 * s,
              stroke=1, fill=1)
    c.setFillColor(DOG_BROWN)
    c.ellipse(cx + 24 * s, cy + 3 * s, cx + 34 * s, cy + 11 * s,
              stroke=1, fill=1)
    c.setFillColor(NAVY)
    c.circle(cx + 33 * s, cy + 9 * s, 2.5 * s, stroke=0, fill=1)
    c.circle(cx + 20 * s, cy + 14 * s, 2 * s, stroke=0, fill=1)
    c.setStrokeColor(NAVY)
    c.setLineWidth(3.5)
    c.setLineCap(1)
    p = c.beginPath()
    p.moveTo(cx - 22 * s, cy + 2 * s)
    p.curveTo(cx - 30 * s, cy + 8 * s, cx - 30 * s, cy + 16 * s,
              cx - 24 * s, cy + 20 * s)
    c.drawPath(p, stroke=1, fill=0)
    c.setLineCap(0)
    _dog_leg(c, cx, cy, -15, -8, -17, -22, s)
    _dog_leg(c, cx, cy, -6, -10, -7, -23, s)
    _dog_leg(c, cx, cy, 4, -10, 5, -23, s)
    _dog_leg(c, cx, cy, 12, -8, 13, -22, s)


# ---------------------------------------------------------------------------
# New animals for Book 5
# ---------------------------------------------------------------------------

def _chick(c, cx, cy, s=1.0, beak_open=True):
    """A baby bird (chick): a round fluffy cream body, a small head,
    and an open orange beak pointing up and right. cy is the ground
    (feet) line."""
    # Legs.
    c.setStrokeColor(NAVY)
    c.setLineWidth(2)
    c.line(cx - 4 * s, cy + 6 * s, cx - 4 * s, cy)
    c.line(cx + 4 * s, cy + 6 * s, cx + 4 * s, cy)
    c.line(cx - 7 * s, cy, cx - 1 * s, cy)
    c.line(cx + 1 * s, cy, cx + 7 * s, cy)
    # Body: a round fluffy ball.
    c.setFillColor(CREAM)
    c.setStrokeColor(NAVY)
    c.setLineWidth(STROKE)
    c.ellipse(cx - 13 * s, cy + 4 * s, cx + 13 * s, cy + 26 * s,
              stroke=1, fill=1)
    # Head: a smaller ball on top, slightly forward.
    c.circle(cx + 4 * s, cy + 28 * s, 9 * s, stroke=1, fill=1)
    # Wing: a small gold oval on the body.
    c.setFillColor(GOLD)
    c.ellipse(cx - 10 * s, cy + 10 * s, cx + 2 * s, cy + 20 * s,
              stroke=1, fill=1)
    # Eye.
    c.setFillColor(NAVY)
    c.circle(cx + 6 * s, cy + 30 * s, 1.8 * s, stroke=0, fill=1)
    # Beak: open, two small orange triangles pointing up-right.
    p = c.beginPath()
    p.moveTo(cx + 12 * s, cy + 30 * s)
    p.lineTo(cx + 22 * s, cy + 34 * s)
    p.lineTo(cx + 12 * s, cy + 32 * s)
    p.close()
    c.setFillColor(ORANGE)
    c.drawPath(p, stroke=0, fill=1)
    if beak_open:
        p = c.beginPath()
        p.moveTo(cx + 12 * s, cy + 28 * s)
        p.lineTo(cx + 22 * s, cy + 26 * s)
        p.lineTo(cx + 12 * s, cy + 26 * s)
        p.close()
        c.drawPath(p, stroke=0, fill=1)


def _sound_marks(c, x, y, s=1.0):
    """Two small navy arcs to the right of (x, y), like sound
    travelling out from a beak or mouth."""
    c.setStrokeColor(NAVY)
    c.setLineWidth(1.8)
    c.arc(x, y - 8 * s, x + 16 * s, y + 8 * s,
          startAng=-55, extent=110)
    c.arc(x + 7 * s, y - 13 * s, x + 23 * s, y + 13 * s,
          startAng=-55, extent=110)


def _nest(c, cx, cy, w=130, s=1.0):
    """A nest: a brown bowl with a flat rim and a few twig lines.
    (cx, cy) is the centre of the rim; the bowl hangs below it."""
    hw = w * s / 2
    hh = 30 * s
    p = c.beginPath()
    p.moveTo(cx - hw, cy)
    p.curveTo(cx - hw, cy - hh, cx + hw, cy - hh, cx + hw, cy)
    p.close()
    c.setFillColor(BROWN)
    c.setStrokeColor(NAVY)
    c.setLineWidth(STROKE)
    c.drawPath(p, stroke=1, fill=1)
    # Rim: a slightly darker band across the top.
    c.setFillColor(SOIL)
    c.ellipse(cx - hw, cy - 5 * s, cx + hw, cy + 5 * s,
              stroke=1, fill=1)
    # Twig lines across the bowl.
    c.setStrokeColor(NAVY)
    c.setLineWidth(1.2)
    c.line(cx - hw * 0.7, cy - 12 * s, cx + hw * 0.7, cy - 12 * s)
    c.line(cx - hw * 0.55, cy - 21 * s, cx + hw * 0.55, cy - 21 * s)


def _penguin(c, cx, cy, s=1.0):
    """An emperor penguin standing, facing right. cy is the ground
    (feet) line. Black back and head, white belly, a gold patch on
    the neck, and orange feet."""
    # Feet: two flat orange ovals on the ground.
    c.setFillColor(ORANGE)
    c.setStrokeColor(NAVY)
    c.setLineWidth(STROKE)
    c.ellipse(cx - 14 * s, cy - 3 * s, cx - 2 * s, cy + 3 * s,
              stroke=1, fill=1)
    c.ellipse(cx + 2 * s, cy - 3 * s, cx + 14 * s, cy + 3 * s,
              stroke=1, fill=1)
    # Body: a tall black oval.
    c.setFillColor(NAVY)
    c.ellipse(cx - 20 * s, cy + 2 * s, cx + 20 * s, cy + 82 * s,
              stroke=1, fill=1)
    # Belly: a white oval on the front.
    c.setFillColor(CREAM)
    c.ellipse(cx - 13 * s, cy + 6 * s, cx + 13 * s, cy + 66 * s,
              stroke=0, fill=1)
    # Flippers: two thin black shapes on the sides.
    c.setFillColor(NAVY)
    c.ellipse(cx - 24 * s, cy + 22 * s, cx - 16 * s, cy + 62 * s,
              stroke=1, fill=1)
    c.ellipse(cx + 16 * s, cy + 22 * s, cx + 24 * s, cy + 62 * s,
              stroke=1, fill=1)
    # Head: a black circle on top of the body.
    c.circle(cx, cy + 86 * s, 13 * s, stroke=1, fill=1)
    # Gold patch on the neck, on the front side.
    c.setFillColor(GOLD)
    c.ellipse(cx + 2 * s, cy + 72 * s, cx + 14 * s, cy + 84 * s,
              stroke=0, fill=1)
    # White patch around the eye.
    c.setFillColor(CREAM)
    c.ellipse(cx + 2 * s, cy + 88 * s, cx + 12 * s, cy + 96 * s,
              stroke=0, fill=1)
    # Beak: an orange triangle pointing right.
    p = c.beginPath()
    p.moveTo(cx + 11 * s, cy + 88 * s)
    p.lineTo(cx + 23 * s, cy + 85 * s)
    p.lineTo(cx + 11 * s, cy + 82 * s)
    p.close()
    c.setFillColor(ORANGE)
    c.drawPath(p, stroke=0, fill=1)
    # Eye.
    c.setFillColor(NAVY)
    c.circle(cx + 7 * s, cy + 91 * s, 1.8 * s, stroke=0, fill=1)


def _penguin_chick(c, cx, cy, s=1.0):
    """A baby penguin: a round fluffy grey chick with a white face,
    standing on thin legs. cy is the ground (feet) line."""
    c.setStrokeColor(NAVY)
    c.setLineWidth(2)
    c.line(cx - 4 * s, cy + 4 * s, cx - 4 * s, cy)
    c.line(cx + 4 * s, cy + 4 * s, cx + 4 * s, cy)
    c.line(cx - 7 * s, cy, cx - 1 * s, cy)
    c.line(cx + 1 * s, cy, cx + 7 * s, cy)
    # Body: a round grey ball.
    c.setFillColor(PENGUIN_GRAY)
    c.setStrokeColor(NAVY)
    c.setLineWidth(STROKE)
    c.ellipse(cx - 13 * s, cy + 2 * s, cx + 13 * s, cy + 28 * s,
              stroke=1, fill=1)
    # Head: a grey circle with a white face patch.
    c.circle(cx, cy + 32 * s, 10 * s, stroke=1, fill=1)
    c.setFillColor(CREAM)
    c.ellipse(cx - 2 * s, cy + 30 * s, cx + 10 * s, cy + 40 * s,
              stroke=0, fill=1)
    # Beak: a small black triangle pointing right.
    p = c.beginPath()
    p.moveTo(cx + 9 * s, cy + 34 * s)
    p.lineTo(cx + 17 * s, cy + 32 * s)
    p.lineTo(cx + 9 * s, cy + 30 * s)
    p.close()
    c.setFillColor(NAVY)
    c.drawPath(p, stroke=0, fill=1)
    # Eye.
    c.circle(cx + 4 * s, cy + 36 * s, 1.8 * s, stroke=0, fill=1)
    # Tiny flipper.
    c.setFillColor(PENGUIN_GRAY)
    c.ellipse(cx - 15 * s, cy + 10 * s, cx - 9 * s, cy + 22 * s,
              stroke=1, fill=1)


def _bear_leg(c, cx, cy, top_x, paw_x, s=1.0):
    """One bear leg: a sturdy tapered column from under the body
    down to a rounded paw on the ground. Much wider than a stick
    leg, so the bear stands on real legs."""
    p = c.beginPath()
    p.moveTo(cx + (top_x - 5) * s, cy + 26 * s)
    p.lineTo(cx + (top_x + 5) * s, cy + 26 * s)
    p.lineTo(cx + (paw_x + 4) * s, cy + 2 * s)
    p.lineTo(cx + (paw_x - 4) * s, cy + 2 * s)
    p.close()
    c.setFillColor(BROWN)
    c.setStrokeColor(NAVY)
    c.setLineWidth(1.5)
    c.drawPath(p, stroke=1, fill=1)
    c.ellipse(cx + (paw_x - 5.5) * s, cy, cx + (paw_x + 5.5) * s,
              cy + 5 * s, stroke=1, fill=1)


def _bear(c, cx, cy, s=1.0):
    """A mother bear in side view, facing right, standing on four
    sturdy legs. cy is the ground line. The body is one full rounded
    shape with a clear shoulder hump and a gently sagging belly, the
    legs are thick tapered columns with rounded paws, and the head
    has a rounded snout and small round ears."""
    # Legs first, so the body covers their tops.
    for top_x, paw_x in ((-26, -28), (-13, -12), (10, 12), (23, 25)):
        _bear_leg(c, cx, cy, top_x, paw_x, s)
    # Body: one closed path, full and rounded, with a shoulder hump
    # rising over the front shoulders and a gently sagging belly.
    c.setFillColor(BROWN)
    c.setStrokeColor(NAVY)
    c.setLineWidth(STROKE)
    p = c.beginPath()
    p.moveTo(cx - 34 * s, cy + 24 * s)
    p.curveTo(cx - 36 * s, cy + 44 * s, cx - 24 * s, cy + 56 * s,
              cx - 8 * s, cy + 58 * s)
    p.curveTo(cx + 4 * s, cy + 64 * s, cx + 14 * s, cy + 64 * s,
              cx + 26 * s, cy + 56 * s)
    p.curveTo(cx + 34 * s, cy + 48 * s, cx + 34 * s, cy + 34 * s,
              cx + 26 * s, cy + 24 * s)
    p.curveTo(cx + 10 * s, cy + 20 * s, cx - 16 * s, cy + 20 * s,
              cx - 34 * s, cy + 24 * s)
    p.close()
    c.drawPath(p, stroke=1, fill=1)
    # Tiny tail at the rear.
    c.circle(cx - 34 * s, cy + 36 * s, 5 * s, stroke=1, fill=1)
    # Head: a big circle at the front, overlapping the body.
    c.circle(cx + 34 * s, cy + 60 * s, 15 * s, stroke=1, fill=1)
    # Ears: two small round ears on top of the head.
    c.circle(cx + 24 * s, cy + 72 * s, 5.5 * s, stroke=1, fill=1)
    c.circle(cx + 36 * s, cy + 74 * s, 5.5 * s, stroke=1, fill=1)
    # Snout: a lighter rounded muzzle at the front of the head.
    c.setFillColor(WOOD_LIGHT)
    c.ellipse(cx + 38 * s, cy + 52 * s, cx + 52 * s, cy + 62 * s,
              stroke=1, fill=1)
    # Nose and eye.
    c.setFillColor(NAVY)
    c.circle(cx + 49 * s, cy + 58 * s, 2.5 * s, stroke=0, fill=1)
    c.circle(cx + 36 * s, cy + 64 * s, 2 * s, stroke=0, fill=1)


def _cub(c, cx, cy, s=0.55):
    """A bear cub: the same shape as the mother bear, smaller."""
    _bear(c, cx, cy, s=s)


def _feeding_bird(c, cx, cy, s=1.0):
    """A parent bird perched and leaning down-left toward its chicks,
    drawn with the same clear parts as _bird: a teal body, a head with
    an eye and an orange beak, a wing, a tail and legs. (cx, cy) is
    the body centre."""
    # Body: a teal ellipse.
    c.setFillColor(TEAL)
    c.setStrokeColor(NAVY)
    c.setLineWidth(STROKE)
    c.ellipse(cx - 16 * s, cy - 10 * s, cx + 16 * s, cy + 10 * s,
              stroke=1, fill=1)
    # Head: a circle at the front, slightly lowered.
    c.circle(cx - 13 * s, cy + 7 * s, 8 * s, stroke=1, fill=1)
    # Beak: an orange triangle pointing down-left to the chick.
    p = c.beginPath()
    p.moveTo(cx - 19 * s, cy + 9 * s)
    p.lineTo(cx - 29 * s, cy + 0 * s)
    p.lineTo(cx - 18 * s, cy + 2 * s)
    p.close()
    c.setFillColor(ORANGE)
    c.drawPath(p, stroke=0, fill=1)
    # Eye.
    c.setFillColor(NAVY)
    c.circle(cx - 11 * s, cy + 9 * s, 1.8 * s, stroke=0, fill=1)
    # Wing: a small curved line on the body.
    c.setStrokeColor(NAVY)
    c.setLineWidth(1.5)
    q = c.beginPath()
    q.moveTo(cx - 8 * s, cy + 4 * s)
    q.curveTo(cx - 2 * s, cy - 2 * s, cx + 6 * s, cy - 2 * s,
              cx + 8 * s, cy + 4 * s)
    c.drawPath(q, stroke=1, fill=0)
    # Tail: two lines at the back.
    c.setLineWidth(2)
    c.line(cx + 14 * s, cy + 3 * s, cx + 24 * s, cy + 8 * s)
    c.line(cx + 14 * s, cy - 3 * s, cx + 24 * s, cy + 1 * s)
    # Legs: two short lines from the body down to the nest rim,
    # with tiny feet.
    c.setLineWidth(2.5)
    c.line(cx - 5 * s, cy - 10 * s, cx - 5 * s, cy - 19 * s)
    c.line(cx + 5 * s, cy - 10 * s, cx + 5 * s, cy - 19 * s)
    c.setLineWidth(2)
    c.line(cx - 8 * s, cy - 19 * s, cx - 2 * s, cy - 19 * s)
    c.line(cx + 2 * s, cy - 19 * s, cx + 8 * s, cy - 19 * s)


def _feeding_scene(c, cx, base_y, s=1.0):
    """A mother bird feeding two chicks in a nest. The nest sits on
    base_y; the two chicks sit inside it with their beaks open, and
    the parent bird is perched on the nest rim, leaning down to the
    nearer chick with a small bit of food in its beak."""
    # Nest.
    _nest(c, cx, base_y + 30 * s, w=130, s=s)
    # Two chicks inside the nest, beaks open upward.
    _chick(c, cx - 28 * s, base_y + 30 * s, s=0.9)
    _chick(c, cx + 18 * s, base_y + 30 * s, s=0.85)
    # Parent bird perched on the right rim, leaning down-left to the
    # nearer chick. Its beak tip lands just above that chick's head.
    _feeding_bird(c, cx + 52 * s, base_y + 72 * s, s=s)
    # A small bit of food (a worm) between the parent beak and the
    # nearer chick's open beak.
    c.setStrokeColor(BROWN)
    c.setLineWidth(2)
    p = c.beginPath()
    p.moveTo(cx + 26 * s, base_y + 68 * s)
    p.curveTo(cx + 22 * s, base_y + 62 * s, cx + 28 * s, base_y + 58 * s,
              cx + 24 * s, base_y + 54 * s)
    c.drawPath(p, stroke=1, fill=0)


# ---------------------------------------------------------------------------
# Page furniture (copied from Book 4)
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
        "Learning Made Simple | How Animals Care for Their Young "
        "| Page %d" % page_no)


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
    # Two-line title: the full title is too long for one line at cover
    # size, so it is split at the natural break. Shrink until both
    # lines fit the content width.
    lines = ["How Animals Care", "for Their Young"]
    size = 40
    while size > 18 and max(
            stringWidth(t, TITLE_FONT, size) for t in lines) > CONTENT_W:
        size -= 1
    c.setFillColor(NAVY)
    c.setFont(TITLE_FONT, size)
    c.drawCentredString(PAGE_W / 2, 622, lines[0])
    c.drawCentredString(PAGE_W / 2, 574, lines[1])
    c.setFillColor(INK)
    c.setFont(BODY_FONT, 18)
    c.drawCentredString(PAGE_W / 2, 534, "A Grade 1 Science Book")
    c.setStrokeColor(NAVY)
    c.setLineWidth(1.2)
    c.line(PAGE_W / 2 - 60, 512, PAGE_W / 2 + 60, 512)
    # A mother bird feeding two chicks in a nest on the left, and a
    # penguin standing with a chick beside it on the right. No labels
    # on the cover.
    c.setStrokeColor(BROWN)
    c.setLineWidth(2)
    c.line(80, 178, 540, 178)
    _feeding_scene(c, 200, 178, s=1.0)
    _penguin(c, 450, 178, s=1.0)
    _penguin_chick(c, 398, 178, s=0.85)
    c.setFillColor(GRAY)
    c.setFont(BODY_FONT, 14)
    c.drawCentredString(PAGE_W / 2, 100, "Learning Made Simple")
    c.showPage()


def _page2(c):
    _heading(c, "What Are Parents and Offspring?")
    bottom = _body(c, P2_SENTENCES, 664, space_after=14)
    print("page2 text bottom: %.0f" % bottom)
    # Two labelled pairs side by side: a parent bird with a chick on
    # the left, a parent penguin with a chick on the right.
    c.setStrokeColor(BROWN)
    c.setLineWidth(2)
    c.line(80, 150, 540, 150)
    _bird(c, 140, 215, s=1.15)
    _chick(c, 215, 150, s=0.95)
    _label(c, "parent", 140, 268)
    _label(c, "offspring", 215, 208)
    _penguin(c, 420, 150, s=1.0)
    _penguin_chick(c, 480, 150, s=0.85)
    _label(c, "parent", 420, 258)
    _label(c, "offspring", 480, 210)
    _footer(c, 2)
    c.showPage()


def _page3(c):
    _heading(c, "How Do Young Animals Communicate Their Needs?")
    bottom = _body(c, P3_SENTENCES, 664, space_after=10)
    print("page3 text bottom: %.0f" % bottom)
    # Three labelled pictures in a row: a chick chirping, a puppy
    # whining, a baby penguin calling. Each has sound marks.
    _chick(c, 120, 200, s=1.1)
    _sound_marks(c, 148, 232, s=1.0)
    _label(c, "chirp", 120, 168)
    _dog(c, 300, 210, s=0.7)
    _sound_marks(c, 336, 228, s=1.0)
    _label(c, "whine", 300, 168)
    _penguin_chick(c, 480, 200, s=1.1)
    _sound_marks(c, 500, 234, s=1.0)
    _label(c, "call", 480, 168)
    _footer(c, 3)
    c.showPage()


def _page4(c):
    _heading(c, "How Do Parent Animals Respond?")
    bottom = _body(c, P4_SENTENCES, 664, space_after=8)
    print("page4 text bottom: %.0f" % bottom)
    # Three labelled pictures in a row: a parent bird bringing food
    # to a chick, a mother dog coming to her puppies, a parent
    # penguin coming to its chick.
    _bird(c, 120, 235, s=1.0)
    # A small bit of food (a worm) hanging from the parent's beak.
    c.setStrokeColor(BROWN)
    c.setLineWidth(2)
    p = c.beginPath()
    p.moveTo(146, 244)
    p.curveTo(150, 238, 144, 234, 148, 228)
    c.drawPath(p, stroke=1, fill=0)
    _chick(c, 165, 170, s=0.9)
    _label(c, "brings food", 140, 128)
    _dog(c, 280, 205, s=0.75)
    _dog(c, 345, 175, s=0.45)
    _dog(c, 375, 175, s=0.4)
    _label(c, "comes to help", 325, 128)
    _penguin(c, 465, 170, s=0.95)
    _penguin_chick(c, 510, 170, s=0.8)
    _label(c, "comes to it", 490, 128)
    _footer(c, 4)
    c.showPage()


def _page5(c):
    _heading(c, "Feeding and Protecting Young Animals")
    bottom = _body(c, P5_SENTENCES, 664, space_after=10)
    print("page5 text bottom: %.0f" % bottom)
    # Four labelled pictures in a 2 by 2 grid.
    # Top left: a bird feeding chicks in a nest.
    _feeding_scene(c, 170, 300, s=0.75)
    _wrap_caption(c, P5_CAPTIONS[0], 170, 290, width=240)
    # Top right: a mother dog with her puppies.
    _dog(c, 420, 330, s=0.8)
    _dog(c, 472, 305, s=0.45)
    _dog(c, 502, 305, s=0.4)
    _wrap_caption(c, P5_CAPTIONS[1], 455, 290, width=240)
    # Bottom left: an emperor penguin keeping its chick warm on its
    # feet. The chick stands in front of the penguin, between its
    # feet, tucked under its belly.
    _penguin(c, 170, 130, s=0.85)
    _penguin_chick(c, 170, 128, s=0.7)
    _wrap_caption(c, P5_CAPTIONS[2], 170, 118, width=240)
    # Bottom right: a mother bear keeping her cubs close. The cubs
    # stand beside her, clearly separate from each other.
    _bear(c, 415, 130, s=0.85)
    _cub(c, 487, 130, s=0.5)
    _cub(c, 535, 130, s=0.45)
    _wrap_caption(c, P5_CAPTIONS[3], 465, 118, width=240)
    _footer(c, 5)
    c.showPage()


def _page6(c):
    _heading(c, "Patterns That Help Offspring Survive")
    bottom = _body(c, P6_SENTENCES, 664, space_after=10)
    print("page6 text bottom: %.0f" % bottom)
    # Two pattern rows. Each row shows the young animal's signal on
    # the left, a big arrow, and the parent's response on the right,
    # with a bold label above each picture stating the cause and the
    # effect. The rows, arrows and labels are the pattern itself, so
    # they are kept large and unambiguous.
    # Row 1: a chick chirps, then its parent brings food.
    _wrap_label(c, P6_LABELS[0], 120, 330, width=190)
    _wrap_label(c, P6_LABELS[1], 400, 330, width=190)
    _chick(c, 120, 240, s=1.1)
    _sound_marks(c, 148, 272, s=1.0)
    _arrow(c, 200, 262, 260, 262, width=3.0, head=14)
    _bird(c, 380, 262, s=1.0)
    _chick(c, 425, 235, s=0.85)
    # Row 2: puppies huddle close, then their mother keeps them warm.
    _wrap_label(c, P6_LABELS[2], 120, 200, width=190)
    _wrap_label(c, P6_LABELS[3], 400, 200, width=190)
    _dog(c, 100, 120, s=0.5)
    _dog(c, 132, 120, s=0.45)
    _arrow(c, 200, 132, 260, 132, width=3.0, head=14)
    _dog(c, 380, 125, s=0.8)
    _dog(c, 436, 105, s=0.45)
    _dog(c, 466, 105, s=0.4)
    _footer(c, 6)
    c.showPage()


def _page7(c):
    _heading(c, "Remember These Facts")
    bottom = _body(c, P7_FACTS, 664, space_after=24)
    print("page7 text bottom: %.0f" % bottom)
    # A mother bird feeding chicks and a penguin with a chick,
    # echoing the cover. No labels.
    c.setStrokeColor(BROWN)
    c.setLineWidth(2)
    c.line(80, 130, 540, 130)
    _feeding_scene(c, 200, 130, s=1.0)
    _penguin(c, 450, 130, s=1.0)
    _penguin_chick(c, 398, 130, s=0.85)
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
                 + P5_SENTENCES + P6_SENTENCES + P7_FACTS
                 + P5_CAPTIONS + P6_LABELS)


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
                OUT_DIR,
                "how-animals-care-for-their-young-%s.pdf" % name),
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
    assert "\u2014" not in text, "em dash found"
    assert "\u2013" not in text, "en dash found"
    # Her 2026-12-05 corrections, verbatim.
    assert "A parent is an animal that has offspring." in norm, \
        "Page 2 parent wording missing"
    assert "Many animal parents care for their young." in norm, \
        "Page 2 many-parents wording missing"
    assert "A puppy whines when it needs help." in norm, \
        "Page 3 puppy wording missing"
    assert "When a puppy whines, its mother comes to help it." in norm, \
        "Page 4 puppy wording missing"
    assert "An emperor penguin keeps its chick warm on its feet." \
        in norm, "Page 5 emperor penguin wording missing"
    assert "An emperor penguin protects its chick." in norm, \
        "Page 5 emperor penguin caption missing"
    assert "Food, warmth, and protection help young animals survive " \
        "and grow." in norm, "Pages 6-7 final line missing"
    assert "grow up strong" not in norm, \
        "'grow up strong' must not appear"
    assert "copy" not in norm.lower(), "'copy' must not appear"
    # Page 6 labels.
    for lab in P6_LABELS:
        assert lab in norm, "missing Page 6 label: %s" % lab
    # No child, no questions except the Page 2, 3 and 4 headings.
    assert "child" not in norm, "'child' must not appear"
    assert text.count("?") == 3, "unexpected question mark count: %d" % (
        text.count("?"))
    # No Book 1/2/3 content re-taught here.
    for word in ("light", "sound", "vibrat", "transparent",
                 "translucent", "opaque", "shadow", "material"):
        assert word not in norm, "Book 1/2/3 word re-taught: %s" % word
    # Vocabulary is bold where first introduced.
    bold_src = (" ".join(P2_SENTENCES + P3_SENTENCES + P4_SENTENCES
                         + P5_SENTENCES + P6_SENTENCES))
    for word in ("<b>parent</b>", "<b>offspring</b>",
                 "<b>care for</b>", "<b>need</b>",
                 "<b>communicate</b>", "<b>respond</b>",
                 "<b>feed</b>", "<b>protect</b>", "<b>survive</b>",
                 "<b>safe</b>", "<b>patterns</b>"):
        assert word in bold_src, "vocabulary not bolded: %s" % word
    for p in reader.pages:
        assert float(p.mediabox.width) == 612
        assert float(p.mediabox.height) == 792

    print("built %s %s" % (BUNDLE, _sha8(BUNDLE)))
    for name in PAGE_NAMES:
        path = os.path.join(
            OUT_DIR,
            "how-animals-care-for-their-young-%s.pdf" % name)
        print("  %s %s" % (name, _sha8(path)))


if __name__ == "__main__":
    build()
