#!/usr/bin/env python3
"""Build the Grade 1 Science mini-textbook: Plant and Animal Parts and
Their Functions.

Book 4 of the Grade 1 Science Mini-Textbook Series (RCS Structure,
Function, and Information Processing; 1-LS1-1). Clean, traditional
elementary textbook layout. All illustrations are vector-drawn with
reportlab primitives. No raster images, no AI art, no worksheet
header/logo.

Illustration style (one consistent, restrained educational style, copied
from Books 1-3): every single closed shape carries a navy outline at
one consistent stroke weight, flat palette (navy, gold, teal, warm
neutrals), no decorative elements. A plant is shown with roots, stem,
leaves and flower; an animal is shown with its parts labelled. Page 5
shows four new real-life examples (duck, woodpecker, cactus, giraffe)
that were not taught on Pages 3 and 4, so the page applies the ideas
rather than repeating them. Page 6 shows three examples: burr to Velcro,
bird wing to airplane wing, duck foot to flipper.

The layout helpers (heading, body, footer, labels) are reused from
Book 3: a new book changes the CONTENT below and its illustration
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
    "~/workspace/your_files/plant-and-animal-parts-and-their-functions")
BUNDLE = os.path.join(
    OUT_DIR, "plant-and-animal-parts-and-their-functions.pdf")
BUNDLE_V2 = os.path.join(
    OUT_DIR, "plant-and-animal-parts-and-their-functions-v2.pdf")

# Pages 1-3 are unchanged from v1; their per-page PDFs and previews are
# byte-identical and are NOT regenerated. Their v1 hashes are asserted
# in build() so an accidental overwrite fails the build.
V1_UNCHANGED = {
    "p1-cover": "6b65e1fd",
    "p2-what-are-external-parts": "00f4adab",
    "p3-how-plant-parts-help-plants-survive-and-grow": "8975bc73",
}
REVISED = (3, 4, 5, 6)  # 0-based page indices for pages 4, 5, 6, 7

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


# ---------------------------------------------------------------------------
# Approved teaching text, verbatim. Vocabulary words are wrapped in <b>.
# Two approved edits are included: Page 3 leaves take in air; Page 6
# uses "learn from" wording (revised 2026-12-03, replacing "copy").
# Page 7 final sentence was revised the same day to "People can learn
# from plant and animal parts to solve problems."
# ---------------------------------------------------------------------------

P2_SENTENCES = [
    "Plants and animals have parts.",
    "A <b>part</b> is a piece of a plant or an animal.",
    "The parts we can see are called <b>external parts</b>.",
    "Each part has a job to do.",
    "The job of a part is called its <b>function</b>.",
]

P3_SENTENCES = [
    "A plant needs water, sunlight, and air to live and grow.",
    "Its parts help it get what it needs.",
    "To <b>survive</b> means to live and grow.",
    "<b>Roots</b> take in water from the soil.",
    "Roots hold the plant in the soil too.",
    "The <b>stem</b> holds the plant up.",
    "The stem carries water from the roots to the leaves.",
    "<b>Leaves</b> catch sunlight.",
    "Leaves take in air.",
    "Leaves use air and sunlight to make food for the plant.",
    "<b>Flowers</b> make seeds.",
    "Seeds grow into new plants.",
]

P4_SENTENCES = [
    "Animals need food, water, air, and a safe place to live.",
    "Their parts help them get what they need.",
    "<b>Legs</b> help animals move.",
    "A dog uses its legs to run.",
    "<b>Wings</b> help birds fly.",
    "A bird uses its wings to fly to food and to a safe place.",
    "<b>Fins</b> help fish swim.",
    "A fish uses its fins and tail to move through the water.",
    "A <b>beak</b> helps a bird eat.",
    "A bird uses its beak to pick up food.",
]

P5_SENTENCES = [
    "Look at these parts.",
    "Each part helps the plant or animal in real life.",
    "A duck has <b>webbed feet</b>.",
    "The webbed feet spread out like a paddle.",
    "They help the duck swim.",
    "A woodpecker has a strong <b>beak</b>.",
    "The beak helps the woodpecker find food in a tree.",
    "A cactus has <b>spines</b>.",
    "The spines protect the cactus.",
    "A giraffe has a long neck.",
    "The long neck helps the giraffe reach leaves high in a tree.",
]

P6_SENTENCES = [
    "People have problems to solve.",
    "People look at plants and animals.",
    "People <b>learn from</b> parts that work well to make something new.",
    "A <b>burr</b> is a seed that sticks to an animal's fur.",
    "People learned from the burr and made Velcro.",
    "A bird uses its wings to fly.",
    "People learned from bird wings when making airplanes.",
    "A duck uses its webbed feet to swim.",
    "People learned from duck feet and made flippers.",
]

P6_CAPTIONS = [
    "Velcro sticks things together.",
    "The airplane wing helps the airplane fly.",
    "Flippers help people swim.",
]

P7_FACTS = [
    "Plants and animals have parts. The parts we can see are called "
    "external parts.",
    "Each part has a job. The job of a part is called its function.",
    "Plant parts help plants get water, sunlight, and air. Roots, "
    "stems, leaves, and flowers each have a job.",
    "Animal parts help animals move, eat, and stay safe. Legs, wings, "
    "fins, and beaks each have a job.",
    "People can learn from plant and animal parts to solve problems.",
]

PAGE_NAMES = [
    "p1-cover",
    "p2-what-are-external-parts",
    "p3-how-plant-parts-help-plants-survive-and-grow",
    "p4-how-animal-parts-help-animals-meet-their-needs",
    "p5-parts-in-real-life",
    "p6-people-learn-from-plant-and-animal-parts",
    "p7-remember-these-facts",
]


# ---------------------------------------------------------------------------
# Drawing helpers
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


def _flower_head(c, cx, cy, r=26):
    """A sunflower head: gold petals around a brown centre."""
    c.setFillColor(GOLD)
    c.setStrokeColor(NAVY)
    c.setLineWidth(STROKE)
    for k in range(10):
        ang = math.radians(k * 36)
        px = cx + math.cos(ang) * r * 0.95
        py = cy + math.sin(ang) * r * 0.95
        c.ellipse(px - 7, py - 12, px + 7, py + 12, stroke=1, fill=1)
    c.setFillColor(BROWN)
    c.circle(cx, cy, r * 0.62, stroke=1, fill=1)


def _plant(c, cx, base_y, h=150, flower_r=26, roots=True):
    """A flowering plant: roots in the soil, a stem, two leaves and a
    sunflower head. base_y is the soil line; the flower sits at
    base_y + h. Returns the flower centre (fx, fy)."""
    top_y = base_y + h
    # Roots: thin brown lines fanning down from the stem base.
    if roots:
        c.setStrokeColor(BROWN)
        c.setLineWidth(1.5)
        for dx, dy in ((-16, -16), (-8, -20), (0, -22), (8, -20),
                       (16, -16)):
            c.line(cx, base_y + 2, cx + dx, base_y + dy)
    # Stem.
    c.setStrokeColor(NAVY)
    c.setLineWidth(STROKE)
    c.setFillColor(GREEN)
    c.rect(cx - 3, base_y, 6, top_y - base_y - flower_r + 6,
           stroke=1, fill=1)
    # Leaves: two green ellipses on the stem.
    c.setFillColor(LEAF)
    p = c.beginPath()
    p.moveTo(cx - 3, base_y + h * 0.38)
    p.curveTo(cx - 34, base_y + h * 0.30, cx - 38, base_y + h * 0.52,
              cx - 3, base_y + h * 0.48)
    p.close()
    c.drawPath(p, stroke=1, fill=1)
    p = c.beginPath()
    p.moveTo(cx + 3, base_y + h * 0.55)
    p.curveTo(cx + 34, base_y + h * 0.47, cx + 38, base_y + h * 0.69,
              cx + 3, base_y + h * 0.65)
    p.close()
    c.drawPath(p, stroke=1, fill=1)
    # Flower head.
    _flower_head(c, cx, top_y, r=flower_r)
    return cx, top_y


def _sun(c, cx, cy, r=26):
    """A small sun: a gold disc with short tapered rays."""
    c.setFillColor(GOLD)
    c.setStrokeColor(NAVY)
    c.setLineWidth(STROKE)
    c.circle(cx, cy, r, stroke=1, fill=1)
    c.setStrokeColor(GOLD_DARK)
    c.setLineWidth(2.5)
    for k in range(8):
        ang = math.radians(k * 45)
        x0 = cx + math.cos(ang) * (r + 4)
        y0 = cy + math.sin(ang) * (r + 4)
        x1 = cx + math.cos(ang) * (r + 14)
        y1 = cy + math.sin(ang) * (r + 14)
        c.line(x0, y0, x1, y1)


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
    c.setLineWidth(2)
    c.line(cx - 14 * s, cy + 2 * s, cx - 24 * s, cy + 8 * s)
    c.line(cx - 14 * s, cy - 2 * s, cx - 24 * s, cy - 4 * s)
    c.line(cx - 4 * s, cy - 10 * s, cx - 4 * s, cy - 18 * s)
    c.line(cx + 4 * s, cy - 10 * s, cx + 4 * s, cy - 18 * s)


def _dog_leg(c, cx, cy, lx_top, ly_top, lx_paw, ly_paw, s=1.0):
    """One dog leg: a tapered filled shape from the body down to a
    small rounded paw. (lx_top, ly_top) and (lx_paw, ly_paw) are
    dog-local offsets from the dog centre (cx, cy); the paw offset
    from the top makes the leg read as bent in a running stance."""
    p = c.beginPath()
    p.moveTo(cx + (lx_top - 2.6) * s, cy + ly_top * s)
    p.lineTo(cx + (lx_top + 2.6) * s, cy + ly_top * s)
    p.lineTo(cx + (lx_paw + 2.2) * s, cy + ly_paw * s)
    p.lineTo(cx + (lx_paw - 2.2) * s, cy + ly_paw * s)
    p.close()
    c.setFillColor(DOG_BROWN)
    c.setStrokeColor(NAVY)
    c.setLineWidth(1.5)
    c.drawPath(p, stroke=1, fill=1)
    # Rounded paw at the bottom.
    c.ellipse(cx + (lx_paw - 3.4) * s, cy + (ly_paw - 2.2) * s,
              cx + (lx_paw + 3.4) * s, cy + (ly_paw + 2.2) * s,
              stroke=1, fill=1)


def _dog(c, cx, cy, s=1.0):
    """A small dog in side view, facing right, in a running stance.
    Four clearly separate legs: the back legs push back, the front
    legs reach forward, each with a rounded paw. Same flat vector
    style and palette as before."""
    # Body: a warm brown oval, slightly deeper at the chest.
    c.setFillColor(DOG_BROWN)
    c.setStrokeColor(NAVY)
    c.setLineWidth(STROKE)
    c.ellipse(cx - 24 * s, cy - 12 * s, cx + 14 * s, cy + 10 * s,
              stroke=1, fill=1)
    # Head, floppy ear, muzzle, eye and nose.
    c.circle(cx + 18 * s, cy + 10 * s, 11 * s, stroke=1, fill=1)
    c.setFillColor(BROWN)
    c.ellipse(cx + 8 * s, cy + 8 * s, cx + 16 * s, cy + 22 * s,
              stroke=1, fill=1)
    c.setFillColor(DOG_BROWN)
    c.ellipse(cx + 24 * s, cy + 2 * s, cx + 34 * s, cy + 10 * s,
              stroke=1, fill=1)
    c.setFillColor(NAVY)
    c.circle(cx + 33 * s, cy + 8 * s, 2.5 * s, stroke=0, fill=1)
    c.circle(cx + 20 * s, cy + 13 * s, 2 * s, stroke=0, fill=1)
    # Tail: a thicker up-curved line with a round cap, wagging up.
    c.setStrokeColor(NAVY)
    c.setLineWidth(3.5)
    c.setLineCap(1)
    p = c.beginPath()
    p.moveTo(cx - 22 * s, cy + 2 * s)
    p.curveTo(cx - 30 * s, cy + 8 * s, cx - 30 * s, cy + 16 * s,
              cx - 24 * s, cy + 20 * s)
    c.drawPath(p, stroke=1, fill=0)
    c.setLineCap(0)
    # Four legs in a running stance, drawn last so they sit clearly
    # under the body. Back legs push back, front legs reach forward.
    # (lx_top, ly_top, lx_paw, ly_paw) in dog-local coordinates.
    _dog_leg(c, cx, cy, -16, -8, -26, -22, s)
    _dog_leg(c, cx, cy, -7, -10, -12, -23, s)
    _dog_leg(c, cx, cy, 3, -10, 9, -23, s)
    _dog_leg(c, cx, cy, 11, -8, 20, -22, s)


def _fish(c, cx, cy, s=1.0):
    """A small fish in side view, facing right."""
    c.setFillColor(TEAL)
    c.setStrokeColor(NAVY)
    c.setLineWidth(STROKE)
    c.ellipse(cx - 26 * s, cy - 13 * s, cx + 18 * s, cy + 13 * s,
              stroke=1, fill=1)
    # Tail: a gold triangle on the left.
    p = c.beginPath()
    p.moveTo(cx - 24 * s, cy)
    p.lineTo(cx - 40 * s, cy + 13 * s)
    p.lineTo(cx - 40 * s, cy - 13 * s)
    p.close()
    c.setFillColor(GOLD)
    c.drawPath(p, stroke=1, fill=1)
    # Dorsal fin on top.
    p = c.beginPath()
    p.moveTo(cx - 8 * s, cy + 12 * s)
    p.lineTo(cx + 2 * s, cy + 24 * s)
    p.lineTo(cx + 10 * s, cy + 12 * s)
    p.close()
    c.setFillColor(GOLD)
    c.drawPath(p, stroke=1, fill=1)
    # Eye and gill.
    c.setFillColor(NAVY)
    c.circle(cx + 11 * s, cy + 4 * s, 2 * s, stroke=0, fill=1)
    c.setStrokeColor(NAVY)
    c.setLineWidth(1.5)
    c.line(cx + 2 * s, cy + 8 * s, cx + 2 * s, cy - 8 * s)


def _webbed_foot(c, cx, cy, s=1.0):
    """One webbed foot seen from the front: a fan-shaped orange foot,
    spread like a paddle, with two short lines dividing it into
    three toes. cy is the top of the foot (the ankle)."""
    p = c.beginPath()
    p.moveTo(cx - 15 * s, cy)
    p.curveTo(cx - 15 * s, cy - 13 * s, cx + 15 * s, cy - 13 * s,
              cx + 15 * s, cy)
    p.close()
    c.setFillColor(ORANGE)
    c.setStrokeColor(NAVY)
    c.setLineWidth(STROKE)
    c.drawPath(p, stroke=1, fill=1)
    # Two toe divider lines.
    c.setStrokeColor(NAVY)
    c.setLineWidth(1.5)
    c.line(cx - 5 * s, cy - 1 * s, cx - 5 * s, cy - 11 * s)
    c.line(cx + 5 * s, cy - 1 * s, cx + 5 * s, cy - 11 * s)


def _duck(c, cx, cy, s=1.0):
    """A duck in side view, facing right, standing on webbed feet."""
    # Tail: a small pointed feather at the back, drawn first so the
    # body overlaps its base.
    p = c.beginPath()
    p.moveTo(cx - 22 * s, cy + 2 * s)
    p.lineTo(cx - 34 * s, cy + 12 * s)
    p.lineTo(cx - 20 * s, cy + 9 * s)
    p.close()
    c.setFillColor(CREAM)
    c.setStrokeColor(NAVY)
    c.setLineWidth(STROKE)
    c.drawPath(p, stroke=1, fill=1)
    # Legs and webbed feet: two feet side by side, spread like paddles.
    c.setStrokeColor(NAVY)
    c.setLineWidth(2)
    c.line(cx - 12 * s, cy - 13 * s, cx - 12 * s, cy - 20 * s)
    c.line(cx + 10 * s, cy - 13 * s, cx + 10 * s, cy - 20 * s)
    _webbed_foot(c, cx - 12 * s, cy - 20 * s, s=0.8)
    _webbed_foot(c, cx + 10 * s, cy - 20 * s, s=0.8)
    # Body: a cream oval.
    c.setFillColor(CREAM)
    c.ellipse(cx - 26 * s, cy - 14 * s, cx + 20 * s, cy + 10 * s,
              stroke=1, fill=1)
    # Wing: a small teal oval on the body.
    c.setFillColor(TEAL)
    c.ellipse(cx - 18 * s, cy - 6 * s, cx + 4 * s, cy + 6 * s,
              stroke=1, fill=1)
    # Head and flat orange beak.
    c.setFillColor(CREAM)
    c.circle(cx + 20 * s, cy + 14 * s, 10 * s, stroke=1, fill=1)
    p = c.beginPath()
    p.moveTo(cx + 28 * s, cy + 16 * s)
    p.lineTo(cx + 42 * s, cy + 12 * s)
    p.lineTo(cx + 28 * s, cy + 9 * s)
    p.close()
    c.setFillColor(ORANGE)
    c.drawPath(p, stroke=1, fill=1)
    c.setFillColor(NAVY)
    c.circle(cx + 22 * s, cy + 16 * s, 2 * s, stroke=0, fill=1)


def _woodpecker(c, cx, cy, s=1.0, tree_x=None):
    """A woodpecker clinging to a tree trunk, facing right. The trunk
    is drawn at tree_x (default just right of the bird)."""
    if tree_x is None:
        tree_x = cx + 34 * s
    # Tree trunk: a brown vertical band.
    c.setFillColor(BROWN)
    c.setStrokeColor(NAVY)
    c.setLineWidth(STROKE)
    c.rect(tree_x, cy - 46 * s, 16 * s, 92 * s, stroke=1, fill=1)
    # Body: navy oval, upright, braced against the trunk.
    c.setFillColor(NAVY)
    c.ellipse(cx - 12 * s, cy - 16 * s, cx + 12 * s, cy + 14 * s,
              stroke=1, fill=1)
    # White belly patch.
    c.setFillColor(CREAM)
    c.ellipse(cx - 6 * s, cy - 12 * s, cx + 10 * s, cy + 6 * s,
              stroke=0, fill=1)
    # Head with a red crest.
    c.setFillColor(NAVY)
    c.circle(cx + 2 * s, cy + 20 * s, 9 * s, stroke=1, fill=1)
    c.setFillColor(RED)
    c.ellipse(cx - 4 * s, cy + 24 * s, cx + 10 * s, cy + 32 * s,
              stroke=0, fill=1)
    # Long pointed beak touching the trunk.
    p = c.beginPath()
    p.moveTo(cx + 10 * s, cy + 22 * s)
    p.lineTo(tree_x, cy + 18 * s)
    p.lineTo(cx + 10 * s, cy + 16 * s)
    p.close()
    c.setFillColor(GOLD_DARK)
    c.drawPath(p, stroke=1, fill=1)
    c.setFillColor(NAVY)
    c.circle(cx + 4 * s, cy + 22 * s, 1.8 * s, stroke=0, fill=1)
    # Tail braced against the trunk below the body.
    p = c.beginPath()
    p.moveTo(cx - 4 * s, cy - 14 * s)
    p.lineTo(tree_x - 2 * s, cy - 34 * s)
    p.lineTo(cx + 2 * s, cy - 16 * s)
    p.close()
    c.setFillColor(NAVY)
    c.drawPath(p, stroke=1, fill=1)
    # Feet gripping the trunk.
    c.setStrokeColor(NAVY)
    c.setLineWidth(2)
    c.line(cx + 8 * s, cy - 6 * s, tree_x, cy - 6 * s)
    c.line(cx + 8 * s, cy - 12 * s, tree_x, cy - 12 * s)


def _cactus(c, cx, cy, s=1.0):
    """A cactus: a green column with two arms, short spines, in soil."""
    c.setFillColor(GREEN)
    c.setStrokeColor(NAVY)
    c.setLineWidth(STROKE)
    # Main column with a rounded top.
    p = c.beginPath()
    p.moveTo(cx - 12 * s, cy - 30 * s)
    p.lineTo(cx - 12 * s, cy + 18 * s)
    p.curveTo(cx - 12 * s, cy + 30 * s, cx + 12 * s, cy + 30 * s,
              cx + 12 * s, cy + 18 * s)
    p.lineTo(cx + 12 * s, cy - 30 * s)
    p.close()
    c.drawPath(p, stroke=1, fill=1)
    # Left arm: out, then up.
    p = c.beginPath()
    p.moveTo(cx - 12 * s, cy - 6 * s)
    p.lineTo(cx - 26 * s, cy - 6 * s)
    p.lineTo(cx - 26 * s, cy + 10 * s)
    p.curveTo(cx - 26 * s, cy + 18 * s, cx - 14 * s, cy + 18 * s,
              cx - 14 * s, cy + 10 * s)
    p.lineTo(cx - 14 * s, cy + 2 * s)
    p.close()
    c.drawPath(p, stroke=1, fill=1)
    # Right arm, a little higher.
    p = c.beginPath()
    p.moveTo(cx + 12 * s, cy + 2 * s)
    p.lineTo(cx + 26 * s, cy + 2 * s)
    p.lineTo(cx + 26 * s, cy + 18 * s)
    p.curveTo(cx + 26 * s, cy + 26 * s, cx + 14 * s, cy + 26 * s,
              cx + 14 * s, cy + 18 * s)
    p.lineTo(cx + 14 * s, cy + 10 * s)
    p.close()
    c.drawPath(p, stroke=1, fill=1)
    # Spines: short navy ticks sticking out of the column and arms.
    c.setStrokeColor(NAVY)
    c.setLineWidth(1.5)
    for sx, sy, dx, dy in (
            (-12, 0, -7, 0), (12, 8, 7, 0), (-12, 16, -7, 3),
            (12, 22, 7, 3), (-26, 4, -7, 0), (26, 12, 7, 0),
            (0, 28, 0, 7), (-6, -14, -4, -4), (6, -14, 4, -4)):
        c.line(cx + sx * s, cy + sy * s,
               cx + (sx + dx) * s, cy + (sy + dy) * s)
    # Soil line.
    c.setStrokeColor(BROWN)
    c.setLineWidth(2)
    c.line(cx - 34 * s, cy - 30 * s, cx + 34 * s, cy - 30 * s)


def _giraffe_leg(c, cx, cy, lx, s=1.0):
    """One giraffe leg: a tapered filled shape from the body down to
    the ground, with a slightly darker hoof at the bottom."""
    p = c.beginPath()
    p.moveTo(cx + (lx - 2.4) * s, cy - 8 * s)
    p.lineTo(cx + (lx + 2.4) * s, cy - 8 * s)
    p.lineTo(cx + (lx + 1.8) * s, cy - 33 * s)
    p.lineTo(cx + (lx - 1.8) * s, cy - 33 * s)
    p.close()
    c.setFillColor(WOOD_LIGHT)
    c.setStrokeColor(NAVY)
    c.setLineWidth(1.5)
    c.drawPath(p, stroke=1, fill=1)
    c.setFillColor(BROWN)
    c.rect(cx + (lx - 2.2) * s, cy - 36 * s, 4.4 * s, 3 * s,
           stroke=1, fill=1)


def _giraffe(c, cx, cy, s=1.0, tree_x=None):
    """A giraffe as one clear animal: a tan body with brown spots and
    four shaped legs, a wide neck rising from the shoulders straight
    to the head, and the head reaching up to the tree leaves on the
    right. The neck starts inside the body's front so body, neck and
    head read as a single animal. The tree is drawn at tree_x
    (default just right of the giraffe)."""
    if tree_x is None:
        tree_x = cx + 52 * s
    # Tree: a brown trunk and a green canopy.
    c.setFillColor(BROWN)
    c.setStrokeColor(NAVY)
    c.setLineWidth(STROKE)
    c.rect(tree_x - 5 * s, cy - 34 * s, 10 * s, 60 * s, stroke=1, fill=1)
    c.setFillColor(LEAF)
    c.circle(tree_x, cy + 40 * s, 20 * s, stroke=1, fill=1)
    c.circle(tree_x - 15 * s, cy + 30 * s, 13 * s, stroke=1, fill=1)
    c.circle(tree_x + 15 * s, cy + 30 * s, 13 * s, stroke=1, fill=1)
    # Legs: four shaped legs with hooves, drawn first so the body
    # overlaps their tops.
    for lx in (-20, -10, 4, 14):
        _giraffe_leg(c, cx, cy, lx, s)
    # Body: a tan oval, a little larger than before, with brown spots.
    c.setFillColor(WOOD_LIGHT)
    c.setStrokeColor(NAVY)
    c.setLineWidth(STROKE)
    c.ellipse(cx - 30 * s, cy - 14 * s, cx + 22 * s, cy + 10 * s,
              stroke=1, fill=1)
    c.setFillColor(BROWN)
    for sx, sy, r in ((-20, -2, 4), (-8, 4, 5), (4, -4, 4), (12, 2, 3),
                      (-2, -8, 3)):
        c.circle(cx + sx * s, cy + sy * s, r * s, stroke=0, fill=1)
    # Head centre: at the top of the neck, just under the leaves and
    # just left of the trunk so the muzzle touches the tree.
    hx, hy = tree_x - 16 * s, cy + 38 * s
    # Neck: one wide band from inside the body's front shoulder
    # straight up to the head. Wide at the shoulder, a little narrower
    # at the head, so it reads as a long neck, not a line.
    p = c.beginPath()
    p.moveTo(cx + 4 * s, cy - 4 * s)
    p.lineTo(cx + 20 * s, cy + 6 * s)
    p.lineTo(hx + 4 * s, hy + 2 * s)
    p.lineTo(hx - 8 * s, hy - 8 * s)
    p.close()
    c.setFillColor(WOOD_LIGHT)
    c.setStrokeColor(NAVY)
    c.setLineWidth(STROKE)
    c.drawPath(p, stroke=1, fill=1)
    # Neck spots.
    c.setFillColor(BROWN)
    c.circle(cx + 14 * s, cy + 10 * s, 3 * s, stroke=0, fill=1)
    c.circle(cx + 24 * s, cy + 22 * s, 3 * s, stroke=0, fill=1)
    # Head: an elongated oval at the top of the neck, overlapping the
    # neck's top edge so head and neck are clearly joined.
    c.setFillColor(WOOD_LIGHT)
    c.ellipse(hx - 13 * s, hy - 6 * s, hx + 11 * s, hy + 6 * s,
              stroke=1, fill=1)
    # Muzzle: a slightly darker oval at the front of the head.
    c.setFillColor(BROWN)
    c.ellipse(hx + 4 * s, hy - 4 * s, hx + 11 * s, hy + 2 * s,
              stroke=0, fill=1)
    c.setFillColor(NAVY)
    c.circle(hx + 2 * s, hy + 1 * s, 1.8 * s, stroke=0, fill=1)
    # Ossicones: two short knobs on top of the head.
    c.setStrokeColor(NAVY)
    c.setLineWidth(1.5)
    c.line(hx - 6 * s, hy + 5 * s, hx - 7 * s, hy + 11 * s)
    c.line(hx, hy + 5 * s, hx - 1 * s, hy + 11 * s)
    c.setFillColor(BROWN)
    c.circle(hx - 7 * s, hy + 12 * s, 2 * s, stroke=0, fill=1)
    c.circle(hx - 1 * s, hy + 12 * s, 2 * s, stroke=0, fill=1)


def _burr(c, cx, cy, s=1.0):
    """A burr: a small brown seed ball covered in short hooked spikes."""
    c.setFillColor(BROWN)
    c.setStrokeColor(NAVY)
    c.setLineWidth(STROKE)
    c.circle(cx, cy, 12 * s, stroke=1, fill=1)
    c.setStrokeColor(NAVY)
    c.setLineWidth(1.5)
    for k in range(12):
        ang = math.radians(k * 30)
        x0 = cx + math.cos(ang) * 12 * s
        y0 = cy + math.sin(ang) * 12 * s
        x1 = cx + math.cos(ang) * 20 * s
        y1 = cy + math.sin(ang) * 20 * s
        c.line(x0, y0, x1, y1)
        # Tiny hook at the tip.
        hx = x1 + math.cos(ang + 1.1) * 4 * s
        hy = y1 + math.sin(ang + 1.1) * 4 * s
        c.line(x1, y1, hx, hy)


def _velcro(c, cx, cy, s=1.0):
    """Two Velcro strips stuck together: a hook strip and a loop strip."""
    # Loop strip (cream, fuzzy edge) underneath.
    c.setFillColor(CREAM)
    c.setStrokeColor(NAVY)
    c.setLineWidth(STROKE)
    c.rect(cx - 30 * s, cy - 8 * s, 60 * s, 16 * s, stroke=1, fill=1)
    # Hook strip (gray) on top, slightly offset.
    c.setFillColor(LIGHT_GRAY)
    c.rect(cx - 30 * s, cy + 2 * s, 60 * s, 14 * s, stroke=1, fill=1)
    # Tiny hooks on the top strip.
    c.setStrokeColor(NAVY)
    c.setLineWidth(1.2)
    for hx in range(-24, 25, 8):
        x = cx + hx * s
        c.line(x, cy + 12 * s, x, cy + 16 * s)
        c.line(x, cy + 16 * s, x + 3 * s, cy + 14 * s)


def _airplane(c, cx, cy, s=1.0):
    """A small airplane in side view, facing right. The wing is the
    dominant feature: a large tapered teal shape rising from the
    fuselage, since the caption is about the wing."""
    # Fuselage: a pale blue capsule, tall enough to read as a body.
    c.setFillColor(SKY)
    c.setStrokeColor(NAVY)
    c.setLineWidth(STROKE)
    c.ellipse(cx - 34 * s, cy - 9 * s, cx + 34 * s, cy + 9 * s,
              stroke=1, fill=1)
    # Wing: a large tapered teal shape rising from the fuselage.
    p = c.beginPath()
    p.moveTo(cx - 10 * s, cy + 4 * s)
    p.lineTo(cx + 2 * s, cy + 32 * s)
    p.lineTo(cx + 14 * s, cy + 32 * s)
    p.lineTo(cx + 16 * s, cy + 4 * s)
    p.close()
    c.setFillColor(TEAL)
    c.drawPath(p, stroke=1, fill=1)
    # Tail fin at the back.
    p = c.beginPath()
    p.moveTo(cx - 30 * s, cy + 4 * s)
    p.lineTo(cx - 26 * s, cy + 18 * s)
    p.lineTo(cx - 18 * s, cy + 18 * s)
    p.lineTo(cx - 16 * s, cy + 4 * s)
    p.close()
    c.setFillColor(TEAL)
    c.drawPath(p, stroke=1, fill=1)
    # Windows.
    c.setFillColor(NAVY)
    for wx in (-12, 0, 12):
        c.circle(cx + wx * s, cy + 1 * s, 2 * s, stroke=0, fill=1)


def _flipper(c, cx, cy, s=1.0):
    """A swim flipper: a foot pocket and a long tapered blade."""
    # Blade: a long tapered teal shape.
    p = c.beginPath()
    p.moveTo(cx - 8 * s, cy + 6 * s)
    p.lineTo(cx + 26 * s, cy + 12 * s)
    p.lineTo(cx + 34 * s, cy + 2 * s)
    p.lineTo(cx + 26 * s, cy - 8 * s)
    p.lineTo(cx - 8 * s, cy - 6 * s)
    p.close()
    c.setFillColor(TEAL)
    c.setStrokeColor(NAVY)
    c.setLineWidth(STROKE)
    c.drawPath(p, stroke=1, fill=1)
    # Foot pocket: a navy-outlined band at the left end.
    c.setFillColor(NAVY)
    c.rect(cx - 20 * s, cy - 8 * s, 14 * s, 16 * s, stroke=1, fill=1)
    # Ridges along the blade.
    c.setStrokeColor(NAVY)
    c.setLineWidth(1.2)
    for rx in (4, 12, 20):
        c.line(cx + rx * s, cy + 8 * s, cx + rx * s, cy - 6 * s)


def _bird_wing(c, cx, cy, s=1.0):
    """A single bird wing: a long tapered teal shape, pointed at the
    tip, with three feather scallops along the trailing edge."""
    p = c.beginPath()
    p.moveTo(cx - 28 * s, cy + 12 * s)
    p.curveTo(cx - 6 * s, cy + 20 * s, cx + 18 * s, cy + 16 * s,
              cx + 32 * s, cy + 4 * s)
    p.lineTo(cx + 26 * s, cy - 2 * s)
    p.lineTo(cx + 16 * s, cy - 6 * s)
    p.lineTo(cx + 8 * s, cy - 2 * s)
    p.lineTo(cx - 2 * s, cy - 8 * s)
    p.lineTo(cx - 12 * s, cy - 4 * s)
    p.lineTo(cx - 20 * s, cy - 8 * s)
    p.close()
    c.setFillColor(TEAL)
    c.setStrokeColor(NAVY)
    c.setLineWidth(STROKE)
    c.drawPath(p, stroke=1, fill=1)


def _duck_foot(c, cx, cy, s=1.0):
    """A single webbed duck foot: the same fan-shaped foot as on the
    duck, spread like a paddle. cy is the top of the foot."""
    _webbed_foot(c, cx, cy, s=s)


# ---------------------------------------------------------------------------
# Page furniture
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
        "Learning Made Simple | Plant and Animal Parts and Their "
        "Functions | Page %d" % page_no)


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
    lines = ["Plant and Animal Parts", "and Their Functions"]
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
    # A tall sunflower with roots, stem, leaves and flower, and a bird
    # perched nearby. No labels on the cover.
    c.setStrokeColor(BROWN)
    c.setLineWidth(2)
    c.line(120, 178, 340, 178)
    _plant(c, 230, 178, h=180, flower_r=30)
    _bird(c, 430, 300, s=1.3)
    c.setFillColor(GRAY)
    c.setFont(BODY_FONT, 14)
    c.drawCentredString(PAGE_W / 2, 100, "Learning Made Simple")
    c.showPage()


def _page2(c):
    _heading(c, "What Are External Parts?")
    _body(c, P2_SENTENCES, 664)
    # Two labelled diagrams side by side: a flowering plant on the
    # left, a bird on the right. Labels in navy with leader lines.
    fx, fy = _plant(c, 170, 180, h=140, flower_r=24)
    _leader(c, 60, 150, 170, 172, "root", align="left")
    _leader(c, 60, 250, 167, 250, "stem", align="left")
    _leader(c, 218, 268, 196, 268, "leaf", align="left")
    _leader(c, 218, 322, 190, 322, "flower", align="left")
    _bird(c, 440, 260, s=1.15)
    _leader(c, 400, 318, 424, 264, "wing", align="right")
    _leader(c, 500, 296, 464, 270, "beak", align="left")
    _leader(c, 400, 218, 440, 244, "leg", align="right")
    _footer(c, 2)
    c.showPage()


def _page3(c):
    _heading(c, "How Plant Parts Help Plants Survive and Grow")
    bottom = _body(c, P3_SENTENCES, 664, space_after=10)
    print("page3 text bottom: %.0f" % bottom)
    # A labelled plant diagram in the space below the text (the text
    # ends at y=220, so every diagram element stays below y=215 and
    # above the footer rule at y=50). The plant stands in soil on the
    # left; the sun shines on the leaves from above, and a wavy arrow
    # brings air to the leaves from the right. Blue arrows show water
    # coming in from the soil and moving up the stem.
    c.setStrokeColor(BROWN)
    c.setLineWidth(2)
    c.line(85, 110, 295, 110)
    fx, fy = _plant(c, 195, 110, h=78, flower_r=19)
    # Water: teal arrows from below the soil into the roots, and up
    # the stem. The water label sits below the soil on the left, clear
    # of the arrows and of the footer.
    _arrow(c, 150, 78, 168, 92, color=TEAL, width=1.5, head=7)
    _arrow(c, 240, 78, 222, 92, color=TEAL, width=1.5, head=7)
    _arrow(c, 195, 122, 195, 140, color=TEAL, width=1.5, head=7)
    _label(c, "water", 105, 62)
    # Sun: top right, kept small so its rays stay clear of the text.
    # The sunlight label sits to the sun's left; the gold arrow runs
    # from the sun down to the leaves.
    _sun(c, 475, 195, r=13)
    _label(c, "sunlight", 398, 195)
    _arrow(c, 450, 182, 245, 155, color=GOLD_DARK, width=1.5, head=7)
    # Air: a wavy arrow from the right edge to the leaves.
    p = c.beginPath()
    p.moveTo(545, 130)
    p.curveTo(500, 142, 470, 118, 430, 130)
    p.curveTo(400, 140, 380, 122, 350, 128)
    c.setStrokeColor(TEAL)
    c.setLineWidth(1.5)
    c.drawPath(p, stroke=1, fill=0)
    _arrow(c, 350, 128, 330, 126, color=TEAL, width=1.5, head=7)
    _label(c, "air", 520, 148)
    # Part labels with leaders, placed so no leader crosses another
    # label, an arrow, or a leaf.
    _leader(c, 95, 104, 178, 102, "root", align="right")
    _leader(c, 95, 121, 187, 124, "stem", align="right")
    _leader(c, 320, 140, 228, 156, "leaf", align="left")
    _leader(c, 285, 185, 220, 190, "flower", align="left")
    _footer(c, 3)
    c.showPage()


def _page4(c):
    _heading(c, "How Animal Parts Help Animals Meet Their Needs")
    bottom = _body(c, P4_SENTENCES, 664, space_after=16)
    print("page4 text bottom: %.0f" % bottom)
    # Three labelled animals in a row, each doing what its parts help
    # it do: a dog running, a bird flying, a fish swimming.
    _dog(c, 130, 150, s=1.1)
    _label(c, "legs", 130, 106)
    _bird(c, 306, 160, s=1.25)
    _label(c, "wings", 306, 208)
    _label(c, "beak", 362, 188)
    _fish(c, 480, 150, s=1.1)
    _label(c, "fins", 480, 112)
    _label(c, "tail", 414, 150)
    _footer(c, 4)
    c.showPage()


def _page5(c):
    _heading(c, "Parts in Real Life")
    bottom = _body(c, P5_SENTENCES, 664, space_after=8)
    print("page5 text bottom: %.0f" % bottom)
    # Four labelled pictures in a 2 by 2 grid. These are new examples,
    # not the ones taught on Pages 3 and 4.
    # Top left: a duck, webbed feet labelled below it.
    _duck(c, 170, 215, s=0.85)
    _label(c, "webbed feet", 170, 168)
    # Top right: a woodpecker at a tree. The beak label sits to the
    # left with a leader to the beak, clear of the trunk.
    _woodpecker(c, 420, 215, s=0.85)
    _leader(c, 355, 244, 447, 232, "beak", align="left")
    # Bottom left: a cactus, spines labelled below it.
    _cactus(c, 170, 110, s=0.85)
    _label(c, "spines", 170, 62)
    # Bottom right: a giraffe reaching up to a tree, neck labelled
    # below it.
    _giraffe(c, 420, 110, s=0.8)
    _label(c, "neck", 420, 62)
    _footer(c, 5)
    c.showPage()


def _page6(c):
    _heading(c, "People Learn from Plant and Animal Parts")
    bottom = _body(c, P6_SENTENCES, 664, space_after=12)
    print("page6 text bottom: %.0f" % bottom)
    # Three rows. Each row shows the plant or animal part on the left,
    # an arrow, and the human invention on the right, with a caption
    # under the row saying what the invention does.
    rows = (
        (lambda cx, cy: _burr(c, cx, cy, s=1.0),
         lambda cx, cy: _velcro(c, cx, cy, s=1.0),
         P6_CAPTIONS[0]),
        (lambda cx, cy: _bird_wing(c, cx, cy, s=1.0),
         lambda cx, cy: _airplane(c, cx, cy, s=0.9),
         P6_CAPTIONS[1]),
        (lambda cx, cy: _duck_foot(c, cx, cy, s=1.4),
         lambda cx, cy: _flipper(c, cx, cy, s=1.0),
         P6_CAPTIONS[2]),
    )
    for i, (part, made, caption) in enumerate(rows):
        ry = 252 - i * 72
        part(120, ry)
        _arrow(c, 185, ry, 235, ry, head=9)
        made(370, ry)
        _label(c, caption, 306, ry - 34, size=13.5)
    _footer(c, 6)
    c.showPage()


def _page7(c):
    _heading(c, "Remember These Facts")
    _body(c, P7_FACTS, 664, space_after=24)
    # A sunflower and a bird side by side, echoing the cover. No
    # labels.
    c.setStrokeColor(BROWN)
    c.setLineWidth(2)
    c.line(140, 130, 300, 130)
    _plant(c, 220, 130, h=120, flower_r=24, roots=True)
    _bird(c, 420, 190, s=1.2)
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
                 + P6_CAPTIONS)


def build():
    os.makedirs(OUT_DIR, exist_ok=True)
    c = canvas.Canvas(BUNDLE_V2, pagesize=LETTER)
    _page_cover(c)
    _page2(c)
    _page3(c)
    _page4(c)
    _page5(c)
    _page6(c)
    _page7(c)
    c.save()

    reader = PdfReader(BUNDLE_V2)
    assert len(reader.pages) == 7, "bundle must have 7 pages"
    # Split only the revised pages into per-page v2 PDFs. Pages 1-3
    # are byte-identical to v1 and are not re-split.
    for i in REVISED:
        name = PAGE_NAMES[i]
        w = PdfWriter()
        w.add_page(reader.pages[i])
        with open(os.path.join(
                OUT_DIR,
                "plant-and-animal-parts-and-their-functions-%s-v2.pdf"
                % name), "wb") as f:
            w.write(f)

    # Previews for the revised pages only, 300 dpi, fresh -v2 names.
    for i in REVISED:
        page_no = i + 1
        subprocess.run(["pdftoppm", "-png", "-r", "300", "-singlefile",
                        "-f", str(page_no), "-l", str(page_no),
                        BUNDLE_V2,
                        os.path.join(OUT_DIR, "preview-%d-v2" % page_no)],
                       check=True)

    # Pages 1-3 v1 files must be untouched.
    for name, expected in V1_UNCHANGED.items():
        path = os.path.join(
            OUT_DIR,
            "plant-and-animal-parts-and-their-functions-%s.pdf" % name)
        assert _sha8(path) == expected, \
            "v1 page %s was modified" % name

    # Verbatim text checks: every approved sentence present, no dash.
    text = "\n".join((p.extract_text() or "") for p in reader.pages)
    norm = " ".join(text.split())
    for s in ALL_SENTENCES:
        ps = _plain(s)
        assert ps in norm, "missing approved sentence: %s" % ps
    assert "\u2014" not in text, "em dash found"
    assert "\u2013" not in text, "en dash found"
    # The v1 approved edit on Page 3.
    assert "Leaves take in air. Leaves use air and sunlight to make "
    "food for the plant." in norm, "Page 3 leaves-and-air edit missing"
    # The v2 revisions: Page 6 "learn from" wording and title, Page 7
    # final sentence. The word "copy" must appear nowhere.
    assert "People Learn from Plant and Animal Parts" in norm, \
        "Page 6 title missing"
    assert "People Copy Plant and Animal Parts" not in norm, \
        "old Page 6 title still present"
    assert "People learned from bird wings when making airplanes." \
        in norm, "Page 6 airplane wording missing"
    assert "People can learn from plant and animal parts to solve "
    "problems." in norm, "Page 7 final sentence missing"
    assert "copy" not in norm.lower(), "'copy' must not appear"
    # Page 6 captions.
    for cap in P6_CAPTIONS:
        assert cap in norm, "missing caption: %s" % cap
    # No child, no pitch, no questions except the Page 2 heading.
    assert "child" not in norm, "'child' must not appear"
    assert "pitch" not in norm, "'pitch' must not appear"
    assert text.count("?") == 1, "unexpected question mark count: %d" % (
        text.count("?"))
    # No Book 1/2/3 content re-taught here. "sunlight" is fine, but the
    # standalone word "light" (the physics topic) must not appear.
    assert not re.search(r"\blight\b", norm), \
        "standalone 'light' must not appear"
    for word in ("sound", "vibrat", "transparent", "translucent",
                 "opaque", "shadow", "material"):
        assert word not in norm, "Book 1/2/3 word re-taught: %s" % word
    # Vocabulary is bold where first introduced.
    bold_src = (" ".join(P2_SENTENCES + P3_SENTENCES + P4_SENTENCES
                         + P5_SENTENCES + P6_SENTENCES))
    for word in ("<b>part</b>", "<b>external parts</b>",
                 "<b>function</b>", "<b>survive</b>", "<b>Roots</b>",
                 "<b>stem</b>", "<b>Leaves</b>", "<b>Flowers</b>",
                 "<b>webbed feet</b>", "<b>spines</b>",
                 "<b>learn from</b>", "<b>burr</b>"):
        assert word in bold_src, "vocabulary not bolded: %s" % word
    for p in reader.pages:
        assert float(p.mediabox.width) == 612
        assert float(p.mediabox.height) == 792

    print("built %s %s" % (BUNDLE_V2, _sha8(BUNDLE_V2)))
    for i in REVISED:
        name = PAGE_NAMES[i]
        path = os.path.join(
            OUT_DIR,
            "plant-and-animal-parts-and-their-functions-%s-v2.pdf" % name)
        print("  %s %s" % (name, _sha8(path)))


if __name__ == "__main__":
    build()
