#!/usr/bin/env python3
"""Build the visual refresh of the Grade 1 Science mini-textbook:
Plant and Animal Parts and Their Functions.

Book 4 of the Grade 1 Science Mini-Textbook Series (1-LS1-1). This
refresh preserves the approved wording, page structure, and layouts,
replacing flat vector subjects with watercolor storybook illustrations.
Nine subjects are reused from the approved companion practice pack;
the whole sunflower, perched bird, cactus, and giraffe are new.
Scientific overlays (leader lines, labels, arrows, and the Page 3 sun)
remain vector so the teaching points stay precise.

Refresh v3 adds only the user-directed short leader line from the
Page 4 "beak" label to the bluebird's yellow beak. Pages 1, 2, 3,
5, 6, and 7 are carried over byte for byte from refresh v2.
"""

import hashlib
import math
import os
import re
import subprocess

from PIL import Image, ImageChops
from pypdf import PdfReader, PdfWriter
from reportlab.lib.colors import HexColor
from reportlab.lib.pagesizes import LETTER
from reportlab.lib.styles import ParagraphStyle
from reportlab.pdfbase.pdfmetrics import stringWidth
from reportlab.lib.utils import ImageReader
from reportlab.pdfgen import canvas
from reportlab.platypus import Paragraph

OUT_DIR = os.path.expanduser(
    "~/workspace/your_files/plant-and-animal-parts-and-their-functions")
BUNDLE = os.path.join(
    OUT_DIR, "plant-and-animal-parts-and-their-functions.pdf")
BUNDLE_V2 = os.path.join(
    OUT_DIR, "plant-and-animal-parts-and-their-functions-v2.pdf")
BUNDLE_REFRESH = os.path.join(
    OUT_DIR,
    "plant-and-animal-parts-and-their-functions-refresh-v3.pdf")
BUNDLE_REFRESH_PREV = os.path.join(
    OUT_DIR,
    "plant-and-animal-parts-and-their-functions-refresh-v2.pdf")
PRACTICE_DIR = os.path.expanduser(
    "~/workspace/your_files/"
    "plant-and-animal-parts-and-their-functions-practice")
ILLUSTRATION_DIR = os.path.join(OUT_DIR, "refresh-illustrations")
PREPPED_DIR = os.path.join(ILLUSTRATION_DIR, "prepped")

ASSET_SOURCES = {
    "sunflower": os.path.join(
        ILLUSTRATION_DIR,
        "media-generation-sunflower-whole-plant-0-"
        "ac991e71-8657-4be1-9f73-9e70ae2b81a4.webp"),
    "perched-bird": os.path.join(
        ILLUSTRATION_DIR,
        "media-generation-perched-bluebird-0-"
        "f22b1c1c-e1ff-4fa0-9995-a81e618c8937.webp"),
    "cactus": os.path.join(
        ILLUSTRATION_DIR,
        "media-generation-cactus-spines-0-"
        "e836238b-8d8f-4c6b-b21a-b9628fcf6239.webp"),
    "giraffe": os.path.join(
        ILLUSTRATION_DIR,
        "media-generation-giraffe-reaching-leaves-0-"
        "beb97fc9-16b4-4c6a-a5af-9610a0cfd5a3.webp"),
    "dog-running": os.path.join(PRACTICE_DIR, "dog-running.jpg"),
    "bird-flying": os.path.join(PRACTICE_DIR, "bird-flying.jpg"),
    "fish-swimming": os.path.join(PRACTICE_DIR, "fish-swimming.jpg"),
    "duck": os.path.join(PRACTICE_DIR, "duck-v3.jpg"),
    "woodpecker": os.path.join(PRACTICE_DIR, "woodpecker.jpg"),
    "burr": os.path.join(PRACTICE_DIR, "burr.jpg"),
    "velcro": os.path.join(PRACTICE_DIR, "velcro-v2.jpg"),
    "bird-wing": os.path.join(PRACTICE_DIR, "bird-wing.jpg"),
    "airplane": os.path.join(PRACTICE_DIR, "airplane-v2.jpg"),
    "duck-foot": os.path.join(PRACTICE_DIR, "duck-foot.jpg"),
    "flipper": os.path.join(PRACTICE_DIR, "flipper-v2.jpg"),
}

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
    "A <b>burr</b> has tiny hooks that help it stick to animal fur.",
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

def _prep_assets():
    """Whiten near-white backgrounds, trim, and write JPEG embeds.

    Reused practice-pack scenes keep their painted backgrounds; only
    near-white pixels are softened to pure white to avoid seams.
    """
    os.makedirs(PREPPED_DIR, exist_ok=True)
    for stem, path in ASSET_SOURCES.items():
        im = Image.open(path).convert("RGB")
        r, g, b = im.split()
        mn = ImageChops.darker(ImageChops.darker(r, g), b)
        mx = ImageChops.lighter(ImageChops.lighter(r, g), b)
        white_mask = mn.point(
            lambda v: 0 if v <= 225 else 255 if v >= 245
            else int((v - 225) * 255 / 20))
        im = Image.composite(
            Image.new("RGB", im.size, "white"), im, white_mask)
        dark_mask = mn.point(lambda v: 255 if v < 242 else 0)
        sat_mask = ImageChops.subtract(mx, mn).point(
            lambda v: 255 if v > 18 else 0)
        mask = ImageChops.lighter(dark_mask, sat_mask)
        box = mask.getbbox()
        pad = 14
        box = (max(0, box[0] - pad), max(0, box[1] - pad),
               min(im.width, box[2] + pad),
               min(im.height, box[3] + pad))
        im = im.crop(box)
        im.thumbnail((1100, 1100), Image.LANCZOS)
        im.save(os.path.join(PREPPED_DIR, stem + ".jpg"),
                quality=90, optimize=True)


def _image(c, stem, x, y, w, h):
    """Fit an illustration inside a box, centred. Returns its rect."""
    path = os.path.join(PREPPED_DIR, stem + ".jpg")
    with Image.open(path) as im:
        iw, ih = im.size
    scale = min(w / iw, h / ih)
    dw, dh = iw * scale, ih * scale
    dx, dy = x + (w - dw) / 2, y + (h - dh) / 2
    c.drawImage(ImageReader(path), dx, dy, dw, dh,
                preserveAspectRatio=True, mask="auto")
    return dx, dy, dw, dh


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
    _image(c, "sunflower", 140, 132, 155, 345)
    _image(c, "perched-bird", 325, 190, 225, 225)
    c.setFillColor(GRAY)
    c.setFont(BODY_FONT, 14)
    c.drawCentredString(PAGE_W / 2, 100, "Learning Made Simple")
    c.showPage()


def _page2(c):
    _heading(c, "What Are External Parts?")
    _body(c, P2_SENTENCES, 664)
    _image(c, "sunflower", 92, 102, 155, 292)
    _leader(c, 58, 132, 150, 132, "root", align="left")
    _leader(c, 58, 205, 169, 205, "stem", align="left")
    _leader(c, 232, 270, 207, 270, "leaf", align="left")
    _leader(c, 232, 338, 207, 338, "flower", align="left")
    _image(c, "perched-bird", 325, 128, 230, 245)
    _leader(c, 348, 334, 430, 272, "wing", align="right")
    _leader(c, 500, 350, 540, 312, "beak", align="right")
    _leader(c, 348, 164, 448, 178, "leg", align="right")
    _footer(c, 2)
    c.showPage()


def _page3(c):
    _heading(c, "How Plant Parts Help Plants Survive and Grow")
    bottom = _body(c, P3_SENTENCES, 664, space_after=10)
    print("page3 text bottom: %.0f" % bottom)
    c.setStrokeColor(BROWN)
    c.setLineWidth(2)
    c.line(85, 110, 295, 110)
    _image(c, "sunflower", 145, 82, 95, 130)
    _arrow(c, 150, 78, 172, 94, color=TEAL, width=1.5, head=7)
    _arrow(c, 240, 78, 214, 94, color=TEAL, width=1.5, head=7)
    _arrow(c, 193, 116, 193, 134, color=TEAL, width=1.5, head=7)
    _label(c, "water", 105, 62)
    _sun(c, 475, 195, r=13)
    _label(c, "sunlight", 398, 195)
    _arrow(c, 450, 182, 222, 158, color=GOLD_DARK, width=1.5, head=7)
    p = c.beginPath()
    p.moveTo(545, 130)
    p.curveTo(500, 142, 470, 118, 430, 130)
    p.curveTo(400, 140, 380, 122, 350, 128)
    c.setStrokeColor(TEAL)
    c.setLineWidth(1.5)
    c.drawPath(p, stroke=1, fill=0)
    _arrow(c, 350, 128, 330, 126, color=TEAL, width=1.5, head=7)
    _label(c, "air", 520, 148)
    _leader(c, 105, 94, 178, 96, "root", align="right")
    _leader(c, 105, 116, 190, 119, "stem", align="right")
    _leader(c, 258, 150, 208, 154, "leaf", align="left")
    _leader(c, 258, 188, 216, 188, "flower", align="left")
    _footer(c, 3)
    c.showPage()


def _page4(c):
    _heading(c, "How Animal Parts Help Animals Meet Their Needs")
    bottom = _body(c, P4_SENTENCES, 664, space_after=16)
    print("page4 text bottom: %.0f" % bottom)
    _image(c, "dog-running", 48, 92, 150, 112)
    _label(c, "legs", 123, 78)
    _image(c, "bird-flying", 220, 92, 170, 124)
    _label(c, "wings", 285, 224)
    _label(c, "beak", 372, 224)
    _image(c, "fish-swimming", 404, 92, 154, 112)
    _label(c, "fins", 508, 78)
    _label(c, "tail", 425, 214)
    c.setStrokeColor(NAVY)
    c.setLineWidth(1)
    c.line(425, 208, 432, 155)
    # Short leader from the "beak" label to the bluebird's yellow
    # beak (beak spans about x 321-325, y 168-171 on the page).
    c.line(357, 218, 325, 170)
    _footer(c, 4)
    c.showPage()


def _page5(c):
    _heading(c, "Parts in Real Life")
    bottom = _body(c, P5_SENTENCES, 664, space_after=8)
    print("page5 text bottom: %.0f" % bottom)
    _image(c, "duck", 68, 174, 205, 102)
    _label(c, "webbed feet", 170, 160)
    _image(c, "woodpecker", 362, 158, 116, 122)
    _leader(c, 330, 248, 434, 240, "beak", align="left")
    _image(c, "cactus", 112, 70, 116, 84)
    _label(c, "spines", 170, 58)
    _image(c, "giraffe", 328, 70, 214, 84)
    _label(c, "neck", 420, 58)
    _footer(c, 5)
    c.showPage()


def _page6(c):
    _heading(c, "People Learn from Plant and Animal Parts")
    bottom = _body(c, P6_SENTENCES, 664, space_after=12)
    print("page6 text bottom: %.0f" % bottom)
    rows = (
        ("burr", "velcro", P6_CAPTIONS[0]),
        ("bird-wing", "airplane", P6_CAPTIONS[1]),
        ("duck-foot", "flipper", P6_CAPTIONS[2]),
    )
    for i, (part, made, caption) in enumerate(rows):
        ry = 252 - i * 72
        _image(c, part, 82, ry - 22, 116, 44)
        _arrow(c, 215, ry, 285, ry, head=9)
        _image(c, made, 338, ry - 22, 124, 44)
        _label(c, caption, 306, ry - 36, size=13.5)
    _footer(c, 6)
    c.showPage()


def _page7(c):
    _heading(c, "Remember These Facts")
    _body(c, P7_FACTS, 664, space_after=24)
    _image(c, "sunflower", 140, 72, 155, 242)
    _image(c, "perched-bird", 335, 108, 205, 205)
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
    _prep_assets()

    # Draw the book, then assemble the final bundle with the exact
    # refresh-v2 pages for unchanged Pages 1, 2, 3, 5, 6, and 7.
    # Their per-page PDFs are copied byte for byte below. Only
    # Page 4 (added beak leader line) comes from the drawn bundle.
    drawn_bundle = os.path.join(
        OUT_DIR,
        "plant-and-animal-parts-and-their-functions-refresh-v3-drawn.pdf")
    c = canvas.Canvas(drawn_bundle, pagesize=LETTER)
    _page_cover(c)
    _page2(c)
    _page3(c)
    _page4(c)
    _page5(c)
    _page6(c)
    _page7(c)
    c.save()

    drawn = PdfReader(drawn_bundle)
    refresh_prev = PdfReader(BUNDLE_REFRESH_PREV)
    assert len(drawn.pages) == 7, "drawn bundle must have 7 pages"
    assert len(refresh_prev.pages) == 7, "refresh v2 must have 7 pages"

    writer = PdfWriter()
    for i in range(7):
        if i == 3:  # corrected Page 4 only
            writer.add_page(drawn.pages[i])
        else:
            writer.add_page(refresh_prev.pages[i])
    with open(BUNDLE_REFRESH, "wb") as f:
        writer.write(f)
    os.remove(drawn_bundle)

    reader = PdfReader(BUNDLE_REFRESH)
    assert len(reader.pages) == 7, "bundle must have 7 pages"
    for i, name in enumerate(PAGE_NAMES):
        out_path = os.path.join(
            OUT_DIR,
            "plant-and-animal-parts-and-their-functions-%s-"
            "refresh-v3.pdf" % name)
        if i == 3:
            w = PdfWriter()
            w.add_page(reader.pages[i])
            with open(out_path, "wb") as f:
                w.write(f)
        else:
            prev_path = os.path.join(
                OUT_DIR,
                "plant-and-animal-parts-and-their-functions-%s-"
                "refresh-v2.pdf" % name)
            with open(prev_path, "rb") as src, open(out_path, "wb") as dst:
                dst.write(src.read())
    for page_no in range(1, 8):
        subprocess.run(["pdftoppm", "-png", "-r", "300", "-singlefile",
                        "-f", str(page_no), "-l", str(page_no),
                        BUNDLE_REFRESH,
                        os.path.join(
                            OUT_DIR,
                            "preview-%d-refresh-v3" % page_no)],
                       check=True)

    # Wording is identical to refresh v2 on every page; refresh v3
    # adds only the Page 4 beak leader line.
    for i, (new_page, old_page) in enumerate(
            zip(reader.pages, refresh_prev.pages), start=1):
        new_text = " ".join((new_page.extract_text() or "").split())
        old_text = " ".join((old_page.extract_text() or "").split())
        assert new_text == old_text, (
            "page %d wording differs from refresh v2" % i)

    text = "\n".join((p.extract_text() or "") for p in reader.pages)
    norm = " ".join(text.split())
    for sentence in ALL_SENTENCES:
        plain = _plain(sentence)
        assert plain in norm, "missing approved sentence: %s" % plain
    assert "A burr has tiny hooks that help it stick to animal fur." in norm
    assert "A burr is a seed that sticks to an animal's fur." not in norm
    assert "\u2014" not in text, "em dash found"
    assert "\u2013" not in text, "en dash found"
    assert "People Learn from Plant and Animal Parts" in norm
    assert "People can learn from plant and animal parts to solve " \
        "problems." in norm
    assert "copy" not in norm.lower(), "'copy' must not appear"
    assert "child" not in norm, "'child' must not appear"
    assert text.count("?") == 1, "unexpected question mark count"
    for p in reader.pages:
        assert float(p.mediabox.width) == 612
        assert float(p.mediabox.height) == 792

    print("built %s %s" % (BUNDLE_REFRESH, _sha8(BUNDLE_REFRESH)))
    for name in PAGE_NAMES:
        path = os.path.join(
            OUT_DIR,
            "plant-and-animal-parts-and-their-functions-%s-"
            "refresh-v3.pdf" % name)
        print("  %s %s" % (name, _sha8(path)))

if __name__ == "__main__":
    build()
