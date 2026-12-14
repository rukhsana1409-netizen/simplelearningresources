#!/usr/bin/env python3
"""Build the Grade 1 Science mini-textbook: Light and Materials.

Book 2 of the Grade 1 Science Mini-Textbook Series (RCS Waves: Light & Sound).
VISUAL REFRESH v2 (2026-12-11): two corrections to refresh v1 only.
Page 4: "A sheer curtain is translucent too." Pages 6 and 7: the tree
shadow is redrawn as a ground-projected tree silhouette (narrow trunk
strip from the trunk base widening into a lobed leafy canopy mass),
extending along the ground away from the Sun (Sun left, shadow right).
Pages 1, 2, 3, and 5 reuse the refresh v1 per-page PDFs byte for byte,
and the bundle is assembled from the seven per-page PDFs. Everything
else is unchanged from refresh v1. Not finalized, locked, pushed,
merged, or published; for visual review of Pages 4, 6, and 7 only.

Illustration style (one consistent, restrained educational style, copied
from Book 1): every single closed shape carries a navy outline at one
consistent stroke weight, flat palette (navy, gold, teal, warm neutrals),
tapered rays, no cartoon faces, no decorative elements. The three
light-behavior diagrams (Pages 3, 4, 5) share one Sun, one arrow function,
and one material panel so they read as one set: transparent lets most light
pass straight through, translucent scatters it, opaque blocks it. Page 2
repeats the same three diagrams in miniature, one row per behavior.

The layout helpers (heading, body, footer, sun, arrow, labels) are reused
from Book 1: a new book changes the CONTENT below and its illustration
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

OUT_DIR = os.path.expanduser("~/workspace/your_files/light-and-materials")
BUNDLE = os.path.join(OUT_DIR, "light-and-materials-refresh-v2.pdf")
IMG_DIR = os.path.join(OUT_DIR, "illustrations-refresh")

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
BROWN = HexColor("#8B5A2B")
BALL_RED = HexColor("#D64545")
GLASS = HexColor("#EDF5F9")
FROST = HexColor("#C7D0D9")
SHADOW = HexColor("#5A6B7A")
GROUND_GREEN = HexColor("#8FA98F")
WOOD_GRAIN = HexColor("#6B4423")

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
    "A <b>material</b> is what something is made of.",
    "When light reaches an object, it can pass through the material, "
    "or it can be blocked.",
    "Some materials let most light pass through.",
    "Some materials let only some light pass through.",
    "Some materials block light completely.",
]

P3_SENTENCES = [
    "A <b>transparent</b> material lets most light pass through it.",
    "We can see clearly through a transparent material.",
    "A window is made of clear glass.",
    "Clear glass is transparent.",
    "We can see the world outside through a window.",
]

P4_SENTENCES = [
    "A <b>translucent</b> material lets light pass through it, but the "
    "light spreads out in different directions.",
    "We can see light through a translucent material, but we cannot see "
    "clearly through it.",
    "Things look blurry behind a translucent material.",
    "Frosted glass is translucent.",
    "A sheer curtain is translucent too.",
]

P5_SENTENCES = [
    "An <b>opaque</b> material does not let light pass through it.",
    "We cannot see through an opaque material.",
    "Wood is opaque.",
    "A book is opaque too.",
    "Light cannot pass through a wall.",
]

P6_SENTENCES = [
    "When light hits an opaque object, the light is blocked.",
    "A dark shape forms behind the object.",
    "We call this dark shape a <b>shadow</b>.",
    "A shadow needs light and an opaque object.",
    "A tree makes a shadow on a sunny day.",
]

P7_FACTS = [
    "A material is what something is made of.",
    "Transparent materials let most light pass through. "
    "We can see clearly through them.",
    "Translucent materials let light pass through, but the light spreads "
    "out in different directions. Things look blurry through them.",
    "Opaque materials do not let light pass through. "
    "We cannot see through them.",
    "A shadow is the dark shape that forms when an opaque object "
    "blocks light.",
]

PAGE_NAMES = [
    "p1-cover",
    "p2-what-happens-to-light",
    "p3-transparent-materials",
    "p4-translucent-materials",
    "p5-opaque-materials",
    "p6-how-do-shadows-form",
    "p7-remember-these-facts",
]


# ---------------------------------------------------------------------------
# Drawing helpers (reused from Book 1)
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


def _tree_shadow(c, trunk_x, ground_y, length):
    """One connected ground-projected tree silhouette, drawn as a single
    vector path in the approved shadow color. A narrow trunk strip runs
    along the ground from the trunk base, away from the Sun, then flares
    (with a concave notch on each side, like branches) into a leafy
    canopy mass: a flattened, elongated shape whose outline is a series
    of soft lobes along the top, around the far end, and back along the
    bottom, so it reads as a tree lying on the ground, never a plain
    oval or rectangle. The same design is used on Pages 6 and 7; only
    the length changes with the space to the right of each tree."""
    x0 = trunk_x - 6            # shadow starts under the trunk base
    cy = ground_y + 3           # shadow centreline, just above ground
    trunk_half = 4.5            # narrow trunk strip; canopy is a
    # flattened mass about 40pt tall (lobes reach cy +/- 20)
    tip_x = x0 + length                 # far end of the canopy shadow
    # Canopy shadow is about as wide as the tree canopy, elongated a
    # little along the ground; the trunk strip takes the remaining
    # length, so Page 7 (less room) gets a shorter trunk strip rather
    # than a squashed canopy.
    span = min(128, length * 0.64)      # canopy length along the ground
    flare_x = tip_x - span              # where trunk meets canopy

    def pt(frac, dy):
        return (flare_x + span * frac, cy + dy)

    p = c.beginPath()
    # Top edge of the trunk strip, from the trunk base to the flare.
    p.moveTo(x0, cy + trunk_half)
    p.curveTo(x0 + length * 0.20, cy + trunk_half + 0.5,
              flare_x - span * 0.10, cy + trunk_half + 1.5,
              flare_x, cy + trunk_half + 2)
    # Concave branch notch, then the lobed top edge of the canopy.
    # (end fraction, end height, control heights) per lobe: alternating
    # peaks and valleys give the leafy, scalloped outline.
    top_lobes = [
        (0.09, 16, 9, 17),
        (0.23, 14, 20, 15),
        (0.38, 20, 14, 21),
        (0.53, 15, 21, 16),
        (0.68, 20, 15, 21),
        (0.82, 15, 20, 16),
        (0.92, 17, 15, 18),
    ]
    prev_f, prev_dy = 0.0, trunk_half + 2
    for frac, dy, c1_dy, c2_dy in top_lobes:
        p.curveTo(*pt(prev_f + (frac - prev_f) * 0.35, c1_dy),
                  *pt(prev_f + (frac - prev_f) * 0.70, c2_dy),
                  *pt(frac, dy))
        prev_f, prev_dy = frac, dy
    # Rounded, lobed far end of the canopy, down to the bottom edge.
    p.curveTo(*pt(0.985, 15), *pt(1.0, 8), tip_x, cy + 3)
    p.curveTo(tip_x + 1, cy - 4, *pt(0.985, -11), *pt(0.93, -13))
    # Lobed bottom edge of the canopy, back toward the trunk.
    bottom_lobes = [
        (0.80, -13, -18, -14),
        (0.66, -19, -13, -20),
        (0.51, -14, -20, -15),
        (0.37, -19, -14, -20),
        (0.23, -13, -18, -14),
        (0.11, -17, -13, -18),
        (0.03, -10, -15, -11),
    ]
    prev_f = 0.93
    for frac, dy, c1_dy, c2_dy in bottom_lobes:
        p.curveTo(*pt(prev_f + (frac - prev_f) * 0.35, c1_dy),
                  *pt(prev_f + (frac - prev_f) * 0.70, c2_dy),
                  *pt(frac, dy))
        prev_f = frac
    # Concave branch notch back into the bottom edge of the trunk strip.
    p.curveTo(*pt(-0.02, -trunk_half - 3),
              flare_x - span * 0.10, cy - trunk_half - 1.5,
              flare_x - span * 0.16, cy - trunk_half - 0.5)
    p.curveTo(x0 + length * 0.20, cy - trunk_half - 0.5,
              x0 + 6, cy - trunk_half,
              x0, cy - trunk_half)
    p.close()
    c.setFillColor(SHADOW)
    c.drawPath(p, stroke=0, fill=1)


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


def _label(c, text, cx, y, size=13.5):
    c.setFillColor(NAVY)
    c.setFont(TITLE_FONT, size)
    c.drawCentredString(cx, y, text)


def _img(c, stem, cx, cy, max_w, max_h, bottom=None):
    """Place a prepped storybook JPEG fitted in a box, centered at cx.
    If bottom is given, the image bottom sits there instead of centering.
    (Same helper as the refreshed Book 1 builder.)"""
    from PIL import Image as PILImage
    path = os.path.join(IMG_DIR, stem + ".jpg")
    iw, ih = PILImage.open(path).size
    scale = min(max_w / iw, max_h / ih)
    w, h = iw * scale, ih * scale
    y = bottom if bottom is not None else cy - h / 2
    c.drawImage(path, cx - w / 2, y, w, h)
    return cx - w / 2, y, w, h


# ---------------------------------------------------------------------------
# Material panels (one shared rectangle, three fills, so the three diagrams
# read as one set)
# ---------------------------------------------------------------------------

def _window(c, x0, y0, x1, y1):
    """A clear window: pale glass in a navy frame."""
    c.setFillColor(GLASS)
    c.setStrokeColor(NAVY)
    c.setLineWidth(STROKE)
    c.rect(x0, y0, x1 - x0, y1 - y0, stroke=1, fill=1)


def _frosted(c, x0, y0, x1, y1):
    """A frosted glass panel: milky fill in a navy frame."""
    c.setFillColor(FROST)
    c.setStrokeColor(NAVY)
    c.setLineWidth(STROKE)
    c.rect(x0, y0, x1 - x0, y1 - y0, stroke=1, fill=1)


def _wood(c, x0, y0, x1, y1, grain=True):
    """A wooden block: brown fill in a navy frame, with two grain lines
    (grain=False for the small Page 2 mini panel, where they would fall
    outside the block)."""
    c.setFillColor(BROWN)
    c.setStrokeColor(NAVY)
    c.setLineWidth(STROKE)
    c.rect(x0, y0, x1 - x0, y1 - y0, stroke=1, fill=1)
    if grain:
        c.setStrokeColor(WOOD_GRAIN)
        c.setLineWidth(1)
        c.line(x0 + 8, y0 + 60, x1 - 8, y0 + 60)
        c.line(x0 + 8, y0 + 120, x1 - 8, y0 + 120)


# ---------------------------------------------------------------------------
# Page furniture
# ---------------------------------------------------------------------------

def _heading(c, text, size=24):
    # Shrink the heading until it fits the content width (the Page 2
    # heading is long). Never below 18pt.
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
        "Learning Made Simple | Light and Materials | Page %d" % page_no)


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
    c.drawCentredString(PAGE_W / 2, 600, "Light and Materials")
    c.setFillColor(INK)
    c.setFont(BODY_FONT, 18)
    c.drawCentredString(PAGE_W / 2, 560, "A Grade 1 Science Book")
    c.setStrokeColor(NAVY)
    c.setLineWidth(1.2)
    c.line(PAGE_W / 2 - 60, 538, PAGE_W / 2 + 60, 538)
    # Sun shining down through a window.
    _img(c, 'sun', PAGE_W / 2, 445, 140, 140)
    _window(c, PAGE_W / 2 - 60, 215, PAGE_W / 2 + 60, 345)
    _arrow(c, PAGE_W / 2 - 26, 372, PAGE_W / 2 - 26, 180)
    _arrow(c, PAGE_W / 2 + 26, 372, PAGE_W / 2 + 26, 180)
    c.setFillColor(GRAY)
    c.setFont(BODY_FONT, 14)
    c.drawCentredString(PAGE_W / 2, 100, "Learning Made Simple")
    c.showPage()


def _page2(c):
    _heading(c, "What Happens When Light Reaches an Object?")
    _body(c, P2_SENTENCES, 664)
    # Three-part diagram: the same Sun, arrows, and panels as Pages 3-5,
    # one row per behavior, each labeled. Transparent lets light pass
    # straight through, translucent spreads it out, opaque blocks it.
    rows = [
        ("transparent", _window, "through", 335),
        ("translucent", _frosted, "spread", 225),
        ("opaque", _wood, "blocked", 115),
    ]
    for label, panel_fn, kind, cy in rows:
        _img(c, 'sun', 95, cy, 62, 62)
        if kind == "blocked":
            panel_fn(c, 250, cy - 28, 360, cy + 28, grain=False)
        else:
            panel_fn(c, 250, cy - 28, 360, cy + 28)
        for dy in (-16, 0, 16):
            y = cy + dy
            if kind == "through":
                _arrow(c, 140, y, 500, y)
            else:
                _arrow(c, 140, y, 250, y)
        if kind == "spread":
            _arrow(c, 362, cy + 14, 488, cy + 34)
            _arrow(c, 362, cy + 6, 498, cy + 14)
            _arrow(c, 362, cy, 502, cy)
            _arrow(c, 362, cy - 6, 498, cy - 14)
            _arrow(c, 362, cy - 14, 488, cy - 34)
        _label(c, label, 305, cy - 48, size=12)
    _footer(c, 2)
    c.showPage()


def _page3(c):
    _heading(c, "Transparent Materials")
    _body(c, P3_SENTENCES, 664)
    # Diagram: straight arrows pass through a clear window and continue
    # straight on the other side.
    _img(c, 'sun', 95, 260, 90, 90)
    _label(c, "Sun", 95, 198)
    _window(c, 250, 170, 360, 350)
    for y in (215, 260, 305):
        _arrow(c, 145, y, 515, y)
    _label(c, "light passes through", 305, 135)
    _footer(c, 3)
    c.showPage()


def _page4(c):
    _heading(c, "Translucent Materials")
    _body(c, P4_SENTENCES, 664)
    # Diagram: arrows enter frosted glass, then spread out (fan) in
    # different directions on the other side.
    _img(c, 'sun', 95, 260, 90, 90)
    _label(c, "Sun", 95, 198)
    _frosted(c, 250, 170, 360, 350)
    for y in (215, 260, 305):
        _arrow(c, 145, y, 250, y)
    _arrow(c, 362, 295, 495, 345)
    _arrow(c, 362, 275, 505, 305)
    _arrow(c, 362, 260, 510, 260)
    _arrow(c, 362, 245, 505, 215)
    _arrow(c, 362, 225, 495, 175)
    _label(c, "light spreads out", 305, 135)
    _footer(c, 4)
    c.showPage()


def _page5(c):
    _heading(c, "Opaque Materials")
    _body(c, P5_SENTENCES, 664)
    # Diagram: arrows hit a wooden block and stop at its surface.
    _img(c, 'sun', 95, 260, 90, 90)
    _label(c, "Sun", 95, 198)
    _wood(c, 250, 170, 360, 350)
    for y in (215, 260, 305):
        _arrow(c, 145, y, 250, y)
    _label(c, "light is blocked", 305, 135)
    _footer(c, 5)
    c.showPage()


def _page6(c):
    _heading(c, "How Do Shadows Form?")
    _body(c, P6_SENTENCES, 664)
    # Diagram: Sun (left) shines on a tree (middle); the light is blocked
    # and a shadow falls on the ground to the right of the tree.
    ground = 150
    c.setStrokeColor(GROUND_GREEN)
    c.setLineWidth(1.5)
    c.line(MARGIN, ground, PAGE_W - MARGIN, ground)
    _img(c, 'sun', 110, 300, 110, 110)
    _img(c, 'tree', 300, 0, 110, 150, bottom=ground)
    # The tree image's white background erases the ground line behind it;
    # redraw the same approved line either side of the trunk.
    c.setStrokeColor(GROUND_GREEN)
    c.setLineWidth(1.5)
    c.line(248, ground, 293, ground)
    c.line(307, ground, 352, ground)
    # Shadow: one connected tree-shaped shadow starting at the trunk base
    # and extending right, away from the Sun.
    _tree_shadow(c, 300, ground, 232)
    # Light arrows from the Sun to the tree, stopping at the tree.
    _arrow(c, 165, 300, 255, 245)
    _arrow(c, 165, 265, 262, 213)
    _label(c, "light", 215, 340)
    _label(c, "opaque object", 300, 122)
    _label(c, "shadow", 415, 122)
    _footer(c, 6)
    c.showPage()


def _page7(c):
    _heading(c, "Remember These Facts")
    _body(c, P7_FACTS, 664, space_after=24)
    # Small Sun and a tree with a shadow, anchored low.
    ground = 150
    c.setStrokeColor(GROUND_GREEN)
    c.setLineWidth(1.5)
    c.line(MARGIN, ground, PAGE_W - MARGIN, ground)
    _img(c, 'sun', 200, 220, 118, 118)
    _img(c, 'tree', 412, 0, 110, 150, bottom=ground)
    c.setStrokeColor(GROUND_GREEN)
    c.setLineWidth(1.5)
    c.line(360, ground, 405, ground)
    c.line(419, ground, 464, ground)
    # Same tree-shaped shadow as Page 6: starts at the trunk base,
    # extends right, away from the Sun.
    _tree_shadow(c, 412, ground, 140)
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


UNCHANGED = (0, 1, 2, 4)  # Pages 1, 2, 3, 5 reuse refresh v1 singles


def build():
    import shutil
    import tempfile
    os.makedirs(OUT_DIR, exist_ok=True)
    # Render all seven pages to a temp file; only Pages 4, 6, and 7 are
    # taken from it. Unchanged pages reuse the refresh v1 per-page PDFs
    # byte for byte, guaranteeing byte-identity with refresh v1.
    fd, tmp = tempfile.mkstemp(suffix=".pdf")
    os.close(fd)
    try:
        c = canvas.Canvas(tmp, pagesize=LETTER)
        _page_cover(c)
        _page2(c)
        _page3(c)
        _page4(c)
        _page5(c)
        _page6(c)
        _page7(c)
        c.save()
        rendered = PdfReader(tmp)
        assert len(rendered.pages) == 7, "render must have 7 pages"
        for i, name in enumerate(PAGE_NAMES):
            v2_path = os.path.join(
                OUT_DIR, "light-and-materials-%s-refresh-v2.pdf" % name)
            if i in UNCHANGED:
                v1_path = os.path.join(
                    OUT_DIR, "light-and-materials-%s-refresh-v1.pdf" % name)
                shutil.copyfile(v1_path, v2_path)
                with open(v1_path, "rb") as f:
                    v1_bytes = f.read()
                with open(v2_path, "rb") as f:
                    assert f.read() == v1_bytes, "page %d not identical" % (i + 1)
            else:
                w = PdfWriter()
                w.add_page(rendered.pages[i])
                with open(v2_path, "wb") as f:
                    w.write(f)
    finally:
        os.unlink(tmp)

    # Assemble the bundle losslessly from the seven per-page PDFs.
    writer = PdfWriter()
    for name in PAGE_NAMES:
        single = PdfReader(os.path.join(
            OUT_DIR, "light-and-materials-%s-refresh-v2.pdf" % name))
        assert len(single.pages) == 1
        writer.add_page(single.pages[0])
    with open(BUNDLE, "wb") as f:
        writer.write(f)

    reader = PdfReader(BUNDLE)
    assert len(reader.pages) == 7, "bundle must have 7 pages"

    subprocess.run(["pdftoppm", "-png", "-r", "300", BUNDLE,
                    os.path.join(OUT_DIR, "book2-refresh-v2-page")], check=True)

    # Verbatim text checks: every approved sentence present, no dash.
    text = "\n".join((p.extract_text() or "") for p in reader.pages)
    norm = " ".join(text.split())
    for s in ALL_SENTENCES:
        ps = _plain(s)
        assert ps in norm, "missing approved sentence: %s" % ps
    assert "\u2014" not in text, "em dash found"
    assert "\u2013" not in text, "en dash found"
    # Corrected wording: "most light", never "all light".
    assert "most light" in norm, "corrected 'most light' missing"
    assert "all light" not in norm, "'all light' still present"
    assert "spreads out in different directions" in norm
    assert "blurry" in norm
    # Refresh v2 correction: sheer curtain, never thin curtain.
    assert "A sheer curtain is translucent too." in norm
    assert "thin curtain" not in norm, "old Page 4 sentence still present"
    # The only question marks are the two approved section headings.
    assert text.count("?") == 2, "unexpected question mark count: %d" % (
        text.count("?"))
    # No Book 1 content re-taught here.
    for word in ("light source", "natural", "human-made", "reflection"):
        assert word not in norm, "Book 1 word re-taught: %s" % word
    for p in reader.pages:
        assert float(p.mediabox.width) == 612
        assert float(p.mediabox.height) == 792

    print("built %s %s" % (BUNDLE, _sha8(BUNDLE)))
    for name in PAGE_NAMES:
        path = os.path.join(OUT_DIR, "light-and-materials-%s-refresh-v2.pdf" % name)
        print("  %s %s" % (name, _sha8(path)))


if __name__ == "__main__":
    build()
