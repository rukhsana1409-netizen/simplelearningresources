#!/usr/bin/env python3
"""Grade 1 Science - Light and Materials Practice.

VISUAL REFRESH v1 (2026-12-11, Option A final step, minor
consistency update): reuse-only subject swaps from the shared
approved Light set (faceless sun.jpg, tree.jpg, red ball.jpg).
Page 2: the three vector Sun icons become the faceless Sun,
fitted in the current icon footprint; panels and dotted light
paths untouched. Page 4: vector Sun and tree become the shared
Sun and tree (same 110x150 tree box and ground-line redraw as
the approved Book 2 textbook refresh); ground line stays
vector and the shadow drawing space to the right stays
completely blank. Page 5 Part B only: vector Sun and ball
become the shared Sun and red ball, ball bottom on the ground
line, drawing space blank; Part A untouched. Pages 1, 3 and
the Parent Guide are copied byte for byte from the current
finals (bundle v2). Wording, activities, answers, item order
and page structure unchanged. Not finalized, locked, pushed,
merged, or published; changed Pages 2, 4, 5 are for her visual
approval only. Original builder docstring follows.

Plan approved by her 2026-12-02 with three refinements. Five
student pages plus a separate 1-page Parent Guide. This is a
worksheet pack that helps children apply what they learned from
the mini-textbook "Light and Materials" (Book 2, finalized and
locked 2026-12-02, muse/grade1-handoff commit 1ae0ce84). The
worksheets build understanding, not simply repeat textbook
sentences.

Refinements (binding):
1. Branding: the correct Learning Made Simple worksheet header,
   consistent with the existing approved resources. Do NOT use
   "Learn My Letters" anywhere.
2. Terminology, consistent with Book 2: transparent lets most
   light through and we see clearly; translucent lets light
   through but spreads it out in different directions, so
   things look blurry; opaque blocks light; a shadow forms
   when an object blocks light and extends away from the
   light source.
3. Page 2 labels, exact child-friendly wording: "Most light
   passes through", "Light spreads out", "Light is blocked".

Page 1 Transparent, Translucent, or Opaque? (match): draw a
line from each of six familiar materials to the right word.
Window and water bottle to transparent; frosted glass and
curtain to translucent; wooden board and book to opaque. The
pictures and the words are shuffled so no answer is given
away by position.
Page 2 What Can Light Pass Through? (draw): draw the light
along faint dotted pathways. Clear window: straight through.
Frosted glass: spreading out. Wooden board: stopping.
Page 3 Can You See Through It? (circle): the same red ball
behind clear glass (clearly), frosted glass (blurry), and a
wooden board (cannot see). Circle the word that tells what
you see.
Page 4 Light and Shadows (draw): the child draws the tree's
shadow on their own, on the blank ground to the right of the
tree. The shadow starts at the trunk base and goes to the
right, away from the Sun. It is shaped like the tree.
Page 5 Show What You Know (mixed): Part A circles the right
picture for three questions (most light through, blurry,
blocks light and makes a shadow). Part B draws the ball's
shadow on a sunny day, independently, with plenty of space.

Parent Guide: answers for all five pages, how to help,
what your child learns, support for children who find it
hard, and the Flashlight and Materials activity. No standards
codes on student pages or the Parent Guide. The approved
"For adults" guidance lives in for-adults-guidance.txt for
the future website resource page, never in the guide PDF.

Shared design code (logo, header, footer) is imported
verbatim from build_phonics_az.py. Do not fork it here.
The vector Sun, ball, tree, shadow, and material panels are
copied verbatim from build_light_and_materials.py (Book 2)
so the diagrams match the textbook exactly. Do not merge
this builder to main or deploy. The previews are for her
one visual review only.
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

TITLE = "Light and Materials"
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
# so the diagrams match Book 2 exactly.
SUN_YELLOW = HexColor("#F7C948")
SUN_LIGHT = HexColor("#FCEFC0")
BALL_RED = HexColor("#D64545")
GREEN = HexColor("#4E9A51")
BROWN = HexColor("#8B5A2B")
GLASS = HexColor("#EDF5F9")
FROST = HexColor("#C7D0D9")
SHADOW = HexColor("#5A6B7A")
GROUND_GREEN = HexColor("#8FA98F")
WOOD_GRAIN = HexColor("#6B4423")
STROKE = 2.0  # one consistent outline weight for every vector shape

OUT_DIR = os.path.join(os.path.expanduser("~"), "workspace", "your_files",
                       "light-and-materials-practice")
IMG_DIR = OUT_DIR  # watercolor illustration JPEGs live beside the PDFs
# Shared approved Light illustration set (faceless Sun, tree, red
# ball), same files the Book 1 and Book 2 textbook refreshes use.
SHARED_IMG_DIR = os.path.join(os.path.expanduser("~"), "workspace",
                              "your_files", "light-and-its-sources",
                              "illustrations-refresh")

# ---------------------------------------------------------------------------
# Approved content, verbatim
# ---------------------------------------------------------------------------

P1_INSTRUCTION = "Draw a line to the right word."
# Shuffled so no answer is given away by position. Row 1 is
# window, board; row 2 is curtain, water bottle; row 3 is
# frosted glass, book.
P1_ITEMS = [
    ("window.jpg", "window"),
    ("board.jpg", "wooden board"),
    ("curtain.jpg", "curtain"),
    ("bottle.jpg", "water bottle"),
    ("frosted-glass.jpg", "frosted glass"),
    ("book.jpg", "book"),
]
# Words on the right, top to bottom: opaque, transparent,
# translucent. Shuffled so the lines are not all horizontal.
P1_WORDS = ["opaque", "transparent", "translucent"]
P1_ANSWERS = {
    "window": "transparent",
    "water bottle": "transparent",
    "frosted glass": "translucent",
    "curtain": "translucent",
    "wooden board": "opaque",
    "book": "opaque",
}

P2_INSTRUCTION = "Trace the light paths. See what happens to the light."
P2_LABELS = ["Most light passes through",
             "Light spreads out",
             "Light is blocked"]
P2_MATERIALS = ["Clear Glass", "Frosted Glass", "Wood"]

P3_INSTRUCTION = "Circle the words that tell what you see."
# The same red ball in all three scenes. The word choices are
# shuffled per row so the correct answer is not in a pattern:
# row 1 middle, row 2 bottom, row 3 top.
P3_SCENES = [
    ("ball-clear.jpg", ["blurry", "clearly", "cannot see"],
     "clearly"),
    ("ball-blurry.jpg", ["clearly", "cannot see", "blurry"],
     "blurry"),
    ("board.jpg", ["cannot see", "blurry", "clearly"],
     "cannot see"),
]

P4_INSTRUCTION = [
    "Draw the shadow.",
    "The shadow starts at the tree. It goes away from the Sun.",
]

P5_INSTRUCTION = "Circle the right picture. Then draw a shadow."
# Part A picture order is shuffled per question so the correct
# answer is not in a pattern: Q1 first, Q2 third, Q3 second.
P5_Q1 = "1. Which one lets most light pass through?"
P5_Q1_ITEMS = [("window.jpg", "window"),
               ("frosted-glass.jpg", "frosted glass"),
               ("board.jpg", "wooden board")]
P5_Q1_ANSWER = "window"
P5_Q2 = "2. Which one makes things look blurry?"
P5_Q2_ITEMS = [("window.jpg", "window"),
               ("board.jpg", "wooden board"),
               ("frosted-glass.jpg", "frosted glass")]
P5_Q2_ANSWER = "frosted glass"
P5_Q3 = "3. Which one blocks light and makes a shadow?"
P5_Q3_ITEMS = [("frosted-glass.jpg", "frosted glass"),
               ("board.jpg", "wooden board"),
               ("window.jpg", "window")]
P5_Q3_ANSWER = "wooden board"
P5_PART_B = "It is a sunny day. Draw the shadow of the ball."

ADULT_GUIDANCE = ("Talk about light and materials as you go "
                  "through the day. Look through a window, a "
                  "thin curtain, and a closed door. Ask what "
                  "the child can see and why. When you are "
                  "outside, look at shadows together and "
                  "notice where they fall. Let the child try "
                  "the flashlight activity and describe what "
                  "happens in their own words.")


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


def _shared_img(pdf, stem, cx, cy, max_w, max_h, bottom=None):
    """Place a shared approved Light JPEG fitted in a box, centred
    at cx. If bottom is given, the image bottom sits there instead
    of centring. Same helper as the approved textbook refresh
    builders."""
    from PIL import Image as _PILImage
    path = os.path.join(SHARED_IMG_DIR, stem + ".jpg")
    with _PILImage.open(path) as im:
        iw, ih = im.size
    scale = min(max_w / iw, max_h / ih)
    w, h = iw * scale, ih * scale
    y = bottom if bottom is not None else cy - h / 2
    pdf.drawImage(path, cx - w / 2, y, width=w, height=h)
    return cx - w / 2, y, w, h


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


def _guide_text(pdf, x, y, text, font="Helvetica", size=11,
                max_w=500, leading=12):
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
# Vector drawing helpers, copied verbatim from the textbook builder
# (build_light_and_materials.py) so the Sun, ball, tree, shadow,
# and material panels match Book 2 exactly.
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


def _tree_shadow(c, trunk_x, ground_y, strip_end, blob_cx, blob_rx):
    """One connected tree-shaped shadow: a narrow trunk shadow along the
    ground from the trunk base, widening into a rounded canopy shadow at
    the far end. The blob overlaps the strip, so the shape is connected,
    never a detached oval."""
    c.setFillColor(SHADOW)
    c.rect(trunk_x - 7, ground_y - 3,
           strip_end - (trunk_x - 7), 8, stroke=0, fill=1)
    c.ellipse(blob_cx - blob_rx, ground_y - 3,
              blob_cx + blob_rx, ground_y + 15, stroke=0, fill=1)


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
    """A wooden block: brown fill in a navy frame, with two grain lines."""
    c.setFillColor(BROWN)
    c.setStrokeColor(NAVY)
    c.setLineWidth(STROKE)
    c.rect(x0, y0, x1 - x0, y1 - y0, stroke=1, fill=1)
    if grain:
        c.setStrokeColor(WOOD_GRAIN)
        c.setLineWidth(1)
        c.line(x0 + 8, y0 + 30, x1 - 8, y0 + 30)
        c.line(x0 + 8, y0 + 60, x1 - 8, y0 + 60)


def _dotted_path(c, x1, y1, x2, y2):
    """A faint dotted pathway with NO arrowhead. The child
    completes the arrow along it. Light grey, thin, dashed."""
    c.setStrokeColor(DOTTED_GREY)
    c.setLineWidth(1.5)
    c.setDash(5, 4)
    c.line(x1, y1, x2, y2)
    c.setDash()  # back to solid


def _sun_label(c, cx, y):
    c.setFillColor(NAVY)
    c.setFont("Helvetica-Bold", 11)
    c.drawCentredString(cx, y, "Sun")


# ---------------------------------------------------------------------------
# Page 1 -- Transparent, Translucent, or Opaque? (match)
# ---------------------------------------------------------------------------

def build_p1_page(path):
    pdf = canvas.Canvas(path, pagesize=(PAGE_WIDTH, PAGE_HEIGHT))
    _header(pdf)
    _page_title(pdf, "Transparent, Translucent, or Opaque?", None,
                P1_INSTRUCTION)
    img = lambda name: os.path.join(IMG_DIR, name)
    # Six pictures in two columns on the left, three rows. The
    # pictures are shuffled so no answer is given away by
    # position: row 1 is window, board; row 2 is curtain,
    # water bottle; row 3 is frosted glass, book.
    xs = [130, 300]
    ys = [510, 370, 230]
    for i, (name, label) in enumerate(P1_ITEMS):
        _pic_label(pdf, img(name), xs[i % 2], ys[i // 2],
                   150, 100, label)
    # Three word panels on the right, shuffled top to bottom:
    # opaque, transparent, translucent.
    for word, cy in zip(P1_WORDS, ys):
        _panel(pdf, 420, cy - 28, 152, 56, fill=PANEL_FILL,
               stroke=BOX_STROKE)
        _fit(word, "Helvetica-Bold", 15, 140, "category word")
        pdf.setFillColor(NAVY)
        pdf.setFont("Helvetica-Bold", 15)
        pdf.drawCentredString(496, cy - 5, word)
    draw_footer(pdf)
    pdf.showPage()
    pdf.save()


# ---------------------------------------------------------------------------
# Page 2 -- What Can Light Pass Through? (draw the light)
# ---------------------------------------------------------------------------

def build_p2_page(path):
    pdf = canvas.Canvas(path, pagesize=(PAGE_WIDTH, PAGE_HEIGHT))
    _header(pdf)
    _page_title(pdf, "What Can Light Pass Through?", None,
                P2_INSTRUCTION)
    # Three spacious panels stacked vertically, in the
    # textbook's vector style. Each has a Sun on the left and
    # a material panel in the middle. The child draws the
    # arrows along the faint dotted pathways.
    panels = [
        ("window", "Clear Glass", "Most light passes through", 505),
        ("frosted", "Frosted Glass", "Light spreads out", 345),
        ("wood", "Wood", "Light is blocked", 185),
    ]
    for kind, material, label, cy in panels:
        # Refresh: faceless shared Sun fitted inside the old
        # vector icon footprint (rays reached cy +/- 41 and
        # x 54 to 136; the label sits at cy - 42 and the dotted
        # paths start at x 145), so nothing collides with the
        # row above, the label below, or the paths.
        _shared_img(pdf, "sun", 95, cy, 76, 76)
        _sun_label(pdf, 95, cy - 42)
        if kind == "window":
            _window(pdf, 250, cy - 45, 360, cy + 45)
            # Straight through the window and on to the right.
            for dy in (-28, 0, 28):
                _dotted_path(pdf, 145, cy + dy, 515, cy + dy)
        elif kind == "frosted":
            _frosted(pdf, 250, cy - 45, 360, cy + 45)
            # To the glass, then fanning out in different
            # directions on the other side.
            for dy in (-28, 0, 28):
                _dotted_path(pdf, 145, cy + dy, 250, cy + dy)
            _dotted_path(pdf, 362, cy + 28, 495, cy + 40)
            _dotted_path(pdf, 362, cy + 14, 505, cy + 20)
            _dotted_path(pdf, 362, cy, 510, cy)
            _dotted_path(pdf, 362, cy - 14, 505, cy - 20)
            _dotted_path(pdf, 362, cy - 28, 495, cy - 40)
        else:
            _wood(pdf, 250, cy - 45, 360, cy + 45)
            # To the board, and stopping there.
            for dy in (-28, 0, 28):
                _dotted_path(pdf, 145, cy + dy, 250, cy + dy)
        # Material label above the panel, centred over it.
        _fit(material, "Helvetica-Bold", 13, 400,
             "material label")
        pdf.setFillColor(NAVY)
        pdf.setFont("Helvetica-Bold", 13)
        pdf.drawCentredString(305, cy + 62, material)
        _fit(label, "Helvetica-Bold", 13, 400, "panel label")
        pdf.setFillColor(NAVY)
        pdf.setFont("Helvetica-Bold", 13)
        pdf.drawCentredString(305, cy - 65, label)
    draw_footer(pdf)
    pdf.showPage()
    pdf.save()


# ---------------------------------------------------------------------------
# Page 3 -- Can You See Through It? (circle)
# ---------------------------------------------------------------------------

def build_p3_page(path):
    pdf = canvas.Canvas(path, pagesize=(PAGE_WIDTH, PAGE_HEIGHT))
    _header(pdf)
    _page_title(pdf, "Can You See Through It?", None,
                P3_INSTRUCTION)
    img = lambda name: os.path.join(IMG_DIR, name)
    # Three scene rows. The same red ball appears in every
    # scene: clearly through clear glass, blurry through
    # frosted glass, hidden behind the wooden board.
    scene_ys = [495, 340, 185]
    for (name, choices, _answer), cy in zip(P3_SCENES, scene_ys):
        _draw_image(pdf, img(name), 150, cy, 200, 130)
        # Three word choices stacked on the right. The child
        # circles the one that tells what they see.
        for j, word in enumerate(choices):
            py = cy + 42 - j * 42
            _panel(pdf, 375, py - 19, 160, 38, fill=PANEL_FILL,
                   stroke=BOX_STROKE)
            _fit(word, "Helvetica-Bold", 13, 140, "choice word")
            pdf.setFillColor(NAVY)
            pdf.setFont("Helvetica-Bold", 13)
            pdf.drawCentredString(455, py - 5, word)
    draw_footer(pdf)
    pdf.showPage()
    pdf.save()


# ---------------------------------------------------------------------------
# Page 4 -- Light and Shadows (draw the shadow)
# ---------------------------------------------------------------------------

def build_p4_page(path):
    pdf = canvas.Canvas(path, pagesize=(PAGE_WIDTH, PAGE_HEIGHT))
    _header(pdf)
    _page_title(pdf, "Light and Shadows", None, P4_INSTRUCTION)
    # One large scene: a Sun on the left, a tree in the middle,
    # and a ground line. The ground to the right of the tree is
    # left completely blank so the child draws the shadow on
    # their own. No dotted outline or pre-drawn shadow.
    ground = 210
    pdf.setStrokeColor(GROUND_GREEN)
    pdf.setLineWidth(1.5)
    pdf.line(54, ground, PAGE_WIDTH - 54, ground)
    # Refresh: shared faceless Sun at the old vector Sun centre
    # (110, 430), fitted inside its footprint (rays reached
    # x 38 to 182, y 358 to 502; label at 355), so the Sun
    # position and shadow direction are unchanged.
    _shared_img(pdf, "sun", 110, 430, 136, 136)
    _sun_label(pdf, 110, 355)
    # Refresh: shared tree in the same 110x150 box, trunk base
    # on the ground line at x 300, as the approved Book 2
    # textbook refresh. The image ends at x 351, so the shadow
    # drawing space to the right stays completely blank.
    _shared_img(pdf, "tree", 300, 0, 110, 150, bottom=ground)
    # The tree image's white background erases the ground line
    # behind it; redraw the same approved line either side of
    # the trunk (same segments as the textbook refresh).
    pdf.setStrokeColor(GROUND_GREEN)
    pdf.setLineWidth(1.5)
    pdf.line(248, ground, 293, ground)
    pdf.line(307, ground, 352, ground)
    draw_footer(pdf)
    pdf.showPage()
    pdf.save()


# ---------------------------------------------------------------------------
# Page 5 -- Show What You Know (mixed review)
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
    questions = [
        (P5_Q1, P5_Q1_ITEMS, 548, 505),
        (P5_Q2, P5_Q2_ITEMS, 428, 385),
        (P5_Q3, P5_Q3_ITEMS, 308, 265),
    ]
    for question, items, qy, cy in questions:
        _fit(question, "Helvetica-Bold", 12, 532, "Part A question")
        pdf.setFillColor(NAVY)
        pdf.setFont("Helvetica-Bold", 12)
        pdf.drawString(40, qy, question)
        for (name, label), cx in zip(items, [130, 306, 482]):
            _pic_label(pdf, img(name), cx, cy, 90, 65, label,
                       label_size=11)
    # --- Part B ---
    pdf.setFillColor(TEAL)
    pdf.setFont("Helvetica-Bold", 13)
    pdf.drawString(40, 200, "Part B")
    _fit(P5_PART_B, "Helvetica-Bold", 12, 532, "Part B sentence")
    pdf.setFillColor(NAVY)
    pdf.setFont("Helvetica-Bold", 12)
    pdf.drawString(40, 180, P5_PART_B)
    # A sunny day: a Sun on the left and a ball on the ground.
    # Plenty of empty space to the right for the child to draw
    # the ball's shadow, starting at the ball and going away
    # from the Sun. No dotted outline here.
    ground = 95
    pdf.setStrokeColor(GROUND_GREEN)
    pdf.setLineWidth(1.5)
    pdf.line(54, ground, PAGE_WIDTH - 54, ground)
    # Refresh, Part B only: shared faceless Sun at the old
    # vector Sun centre (105, 135), fitted inside its footprint
    # (rays reached y 102 to 168; Part B sentence at y 180), and
    # the shared red ball at the old ball size (60pt across,
    # centre x 290) with its bottom on the ground line. The
    # drawing space to the right stays completely blank.
    _shared_img(pdf, "sun", 105, 135, 62, 62)
    _shared_img(pdf, "ball", 290, 0, 60, 60, bottom=ground)
    # The ball image's white corners erase the ground line
    # behind them; redraw the same approved line so it runs up
    # to the ball exactly as on the current page, where the
    # vector ball covered the line inside its disc. The lower
    # half of the line runs full width under the tangent point;
    # the upper half stops at the disc edge (x 283 and 297).
    pdf.setStrokeColor(GROUND_GREEN)
    pdf.setLineWidth(1.5)
    pdf.saveState()
    _clip = pdf.beginPath()
    _clip.rect(54, ground - 0.75, PAGE_WIDTH - 108, 0.75)
    pdf.clipPath(_clip, stroke=0, fill=0)
    pdf.line(54, ground, PAGE_WIDTH - 54, ground)
    pdf.restoreState()
    pdf.line(54, ground, 283, ground)
    pdf.line(297, ground, PAGE_WIDTH - 54, ground)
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
        "Page 1: Ask your child to name each picture first. "
        "Then let your child draw a line from each picture "
        "to transparent, translucent, or opaque.",
        "Page 2: Trace the light paths together first. Then "
        "let your child trace the dotted lines and see what "
        "happens to the light: straight through the Clear "
        "Glass, spreading out after the Frosted Glass, "
        "stopping at the Wood.",
        "Page 3: Talk about each picture first. Ask: Can you "
        "see the ball? Is it clear, blurry, or gone? Then "
        "let your child circle the word.",
        "Page 4: Let your child draw the shadow on their own. "
        "Say: The shadow starts at the tree and goes away from "
        "the Sun. It is shaped like the tree.",
        "Page 5: Let your child try Part A first. For Part B, "
        "let your child draw the ball's shadow on their own. "
        "The shadow starts at the ball and goes away from "
        "the Sun.",
    ]),
    ("What your child learns", [
        "Your child learns to name and sort transparent, "
        "translucent, and opaque materials, to show how "
        "light passes through, spreads out, or is blocked, "
        "and to draw a shadow that starts at an object and "
        "goes away from the Sun.",
    ]),
    ("Answers", [
        ("Page 1", "Window and water bottle to transparent. "
                   "Frosted glass and curtain to translucent. "
                   "Wooden board and book to opaque."),
        ("Page 2", "Clear Glass: the light passes straight "
                   "through. Frosted Glass: the light passes "
                   "through but spreads out. Wood: the light "
                   "is blocked."),
        ("Page 3", "Clear window: clearly. Frosted glass: "
                   "blurry. Wooden board: cannot see."),
        ("Page 4", "The shadow starts at the trunk and goes "
                   "to the right, away from the Sun. It is "
                   "shaped like the tree. Any reasonable "
                   "tree-shaped shadow is correct."),
        ("Page 5", "Part A: 1. The clear window. 2. The "
                   "frosted glass. 3. The wooden board. Part "
                   "B: The ball's shadow starts at the ball "
                   "and goes to the right, rounded like the "
                   "ball."),
    ]),
    ("If your child finds it hard", [
        "Page 1: Name each picture together first. Ask: Can "
        "light pass through it? Can you see through it "
        "clearly?",
        "Page 2: Trace one light path together, then let "
        "your child do the rest.",
        "Page 3: Cover the frosted glass picture and ask: Is "
        "the ball clear or blurry? Then uncover it.",
        "Page 4: Say: The shadow starts at the tree and goes "
        "to the right. Then let your child draw it.",
        "Page 5: Let your child point or say the answer. You "
        "can circle it.",
    ]),
    ("Try this next: Flashlight and Materials", [
        "In a dim room, shine a flashlight through a clear "
        "plastic cup, a piece of wax paper, and a book. Ask "
        "your child: What happens to the light? The cup lets "
        "most light through. The wax paper lets light "
        "through but spreads it out. The book blocks the "
        "light. Never shine a flashlight in eyes. Never look "
        "at the Sun.",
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
    y = _guide_text(pdf, 56, 616, GUIDE_INTRO, size=11,
                    max_w=500, leading=12)
    y = 574
    for heading, items in GUIDE_SECTIONS:
        pdf.setFillColor(TEAL)
        pdf.setFont("Helvetica-Bold", 13)
        pdf.drawString(40, y, heading)
        # Tightened from 16 so the longer revised Page 2
        # entries still fit on one page.
        y -= 14
        pdf.setFillColor(NAVY)
        if heading == "Answers":
            for label, text in items:
                pdf.setFont("Helvetica-Bold", 11)
                pdf.drawString(56, y, label + ":")
                lw = stringWidth(label + ": ", "Helvetica-Bold", 11)
                y = _guide_text(pdf, 56 + lw, y, text,
                                size=11, max_w=500 - lw,
                                leading=12)
                y -= 1
        else:
            for para in items:
                y = _guide_text(pdf, 56, y, para, size=11,
                                max_w=500, leading=12)
                y -= 1
        # Tightened from 4 for the same reason.
        y -= 2
    assert y >= 70, "Parent Guide overflowed: ended at y=%.1f" % y
    pdf.setFillColor(ADULT_GREY)
    pdf.setFont("Helvetica", 10)
    pdf.drawCentredString(
        PAGE_WIDTH / 2, 58,
        "Grade 1 Science: Light and Materials Practice. "
        "For parents, not for the child.")
    draw_footer(pdf)
    pdf.showPage()
    pdf.save()


# ---------------------------------------------------------------------------
# Refresh v1 build: Pages 2, 4, 5 rebuilt; Pages 1, 3 and the
# Parent Guide copied byte for byte from the current finals;
# bundle assembled losslessly from the five per-page PDFs.
# ---------------------------------------------------------------------------

SUFFIX = "refresh-v1"
PAGE_SLUGS = ["transparent-translucent-or-opaque",
              "what-can-light-pass-through",
              "can-you-see-through-it",
              "light-and-shadows",
              "show-what-you-know"]
# Current finals (v2 bundle is the locked final; Page 2 and the
# guide have -v2 singles, the other singles are the finals).
CURRENT_BUNDLE = "light-and-materials-practice-v2.pdf"
CURRENT_BUNDLE_SHA256 = (
    "aa36f2a1225450cc31aae3776606b73e781899ec98b28a0fb5f78b49cfe4fcc0")
CURRENT_SINGLES = {
    1: "light-and-materials-practice-p1-"
       "transparent-translucent-or-opaque.pdf",
    3: "light-and-materials-practice-p3-can-you-see-through-it.pdf",
}
CURRENT_GUIDE = "light-and-materials-practice-parent-guide-v2.pdf"


def _single_name(page_no):
    return ("light-and-materials-practice-p%d-%s-%s.pdf"
            % (page_no, PAGE_SLUGS[page_no - 1], SUFFIX))


def main():
    import shutil
    from pypdf import PdfReader, PdfWriter
    os.makedirs(OUT_DIR, exist_ok=True)
    for name in ["window.jpg", "frosted-glass.jpg", "board.jpg"]:
        p = os.path.join(IMG_DIR, name)
        assert os.path.exists(p), "missing image: %s" % p
    for stem in ["sun", "tree", "ball"]:
        p = os.path.join(SHARED_IMG_DIR, stem + ".jpg")
        assert os.path.exists(p), "missing shared image: %s" % p
    _fit(TITLE, "Helvetica-Bold", 18, 318, "header title")
    _fit(SUBTITLE, "Helvetica-Bold", 12, 318, "header subtitle")

    current_bundle = os.path.join(OUT_DIR, CURRENT_BUNDLE)
    assert _sha256(current_bundle) == CURRENT_BUNDLE_SHA256, \
        "current final bundle hash mismatch"

    singles = {}
    # Untouched Pages 1 and 3: byte-for-byte copies of the
    # current final singles.
    for page_no, current_name in CURRENT_SINGLES.items():
        src = os.path.join(OUT_DIR, current_name)
        dst = os.path.join(OUT_DIR, _single_name(page_no))
        shutil.copyfile(src, dst)
        assert _sha256(dst) == _sha256(src), \
            "page %d copy not byte-identical" % page_no
        singles[page_no] = dst
    # Changed Pages 2, 4, 5: rebuilt singles.
    for page_no, builder in [(2, build_p2_page), (4, build_p4_page),
                             (5, build_p5_page)]:
        dst = os.path.join(OUT_DIR, _single_name(page_no))
        builder(dst)
        singles[page_no] = dst
    # Parent Guide: byte-for-byte copy of the current final.
    guide_src = os.path.join(OUT_DIR, CURRENT_GUIDE)
    guide = os.path.join(
        OUT_DIR,
        "light-and-materials-practice-parent-guide-%s.pdf" % SUFFIX)
    shutil.copyfile(guide_src, guide)
    assert _sha256(guide) == _sha256(guide_src), \
        "guide copy not byte-identical"

    # Bundle assembled losslessly from the five singles.
    bundle = os.path.join(
        OUT_DIR, "light-and-materials-practice-%s.pdf" % SUFFIX)
    writer = PdfWriter()
    for page_no in range(1, 6):
        pages = PdfReader(singles[page_no]).pages
        assert len(pages) == 1
        writer.add_page(pages[0])
    with open(bundle, "wb") as f:
        writer.write(f)

    # Previews of the changed pages only, 300 dpi, fresh names,
    # rendered from the final bundle.
    previews = {}
    for page_no in (2, 4, 5):
        stem = os.path.join(
            OUT_DIR, "book2-practice-refresh-page-%d" % page_no)
        subprocess.run(
            ["pdftoppm", "-png", "-r", "300", "-f", str(page_no),
             "-l", str(page_no), "-singlefile", bundle, stem],
            check=True)
        previews[page_no] = stem + ".png"
        assert os.path.getsize(previews[page_no]) > 0

    # Verification: page count, Letter size, text identical to
    # the current final on every page and the guide, no em/en
    # dash, no standards codes, no wrong brand.
    reader = PdfReader(bundle)
    current = PdfReader(current_bundle)
    assert len(reader.pages) == 5
    for i in range(5):
        page = reader.pages[i]
        assert float(page.mediabox.width) == 612
        assert float(page.mediabox.height) == 792
        new_text = " ".join((page.extract_text() or "").split())
        old_text = " ".join(
            (current.pages[i].extract_text() or "").split())
        assert new_text == old_text, \
            "page %d text differs from current final" % (i + 1)
    guide_text = " ".join(
        (p.extract_text() or "") for p in PdfReader(guide).pages)
    current_guide_text = " ".join(
        (p.extract_text() or "")
        for p in PdfReader(guide_src).pages)
    assert " ".join(guide_text.split()) == \
        " ".join(current_guide_text.split()), "guide text differs"
    all_text = "\n".join(
        (p.extract_text() or "") for p in reader.pages) + guide_text
    assert "\u2014" not in all_text, "em dash found"
    assert "\u2013" not in all_text, "en dash found"
    assert "Learn My Letters" not in all_text
    for code in ("PS4", "SL.1", "L.1", "RI.1", "RL.1"):
        assert code not in all_text, "standards code %r" % code

    for path in [bundle] + [singles[i] for i in range(1, 6)] + \
            [guide] + [previews[i] for i in (2, 4, 5)]:
        print("%s %d bytes sha256 %s"
              % (os.path.basename(path), os.path.getsize(path),
                 _sha256(path)))
    print("text checks: clean; untouched pages and guide "
          "byte-identical")


if __name__ == "__main__":
    main()
