#!/usr/bin/env python3
"""Grade 1 Science - Light and Materials Practice.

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
        _sun(pdf, 95, cy, 26, rays=8, ray_len=12)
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
    _sun(pdf, 110, 430, 55, rays=8, ray_len=14)
    _sun_label(pdf, 110, 355)
    _tree(pdf, 300, ground, h=130)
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
    _sun(pdf, 105, 135, 20, rays=8, ray_len=10)
    _ball(pdf, 290, ground + 30, 30)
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


def _render_previews(bundle, guide):
    """Regenerate all preview PNGs at 300 dpi from the FINAL
    bundle and the FINAL Parent Guide with pdftoppm. Previews
    must come from the final files, never from an earlier
    build."""
    for i in range(1, 6):
        subprocess.run(
            ["pdftoppm", "-png", "-r", "300", "-f", str(i),
             "-l", str(i), "-singlefile", bundle,
             os.path.join(OUT_DIR, "preview-%d" % i)],
            check=True)
    subprocess.run(
        ["pdftoppm", "-png", "-r", "300", "-singlefile", guide,
         os.path.join(OUT_DIR, "preview-guide")],
        check=True)
    for name in ["preview-%d.png" % i for i in range(1, 6)] + \
            ["preview-guide.png"]:
        p = os.path.join(OUT_DIR, name)
        assert os.path.exists(p) and os.path.getsize(p) > 0, \
            "%s missing" % name


def main():
    from pypdf import PdfReader, PdfWriter
    os.makedirs(OUT_DIR, exist_ok=True)
    # Every picture the pack uses must exist before building.
    for name in ["window.jpg", "bottle.jpg", "frosted-glass.jpg",
                 "curtain.jpg", "board.jpg", "book.jpg",
                 "ball-clear.jpg", "ball-blurry.jpg"]:
        p = os.path.join(IMG_DIR, name)
        assert os.path.exists(p), "missing image: %s" % p
    # The header title and subtitle start at x=234 and must
    # end inside the right margin (552).
    _fit(TITLE, "Helvetica-Bold", 18, 318, "header title")
    _fit(SUBTITLE, "Helvetica-Bold", 12, 318,
         "header subtitle")
    bundle = os.path.join(
        OUT_DIR, "light-and-materials-practice.pdf")
    guide = os.path.join(
        OUT_DIR,
        "light-and-materials-practice-parent-guide.pdf")
    _build_bundle(bundle)
    build_parent_guide(guide)
    # The approved "For adults" guidance for the future
    # website resource page. It lives here as a text file,
    # never inside the Parent Guide PDF.
    with open(os.path.join(OUT_DIR, "for-adults-guidance.txt"),
              "w") as f:
        f.write(ADULT_GUIDANCE + "\n")
    # Individual per-page PDFs, split losslessly from the
    # final bundle (pypdf copies each page object
    # verbatim, so the vector text and pictures are
    # identical to the combined pack). Never build these
    # from the raster preview PNGs.
    page_names = ["transparent-translucent-or-opaque",
                  "what-can-light-pass-through",
                  "can-you-see-through-it",
                  "light-and-shadows",
                  "show-what-you-know"]
    bundle_pages = PdfReader(bundle).pages
    for i, slug in enumerate(page_names):
        single = PdfWriter()
        single.add_page(bundle_pages[i])
        single_path = os.path.join(
            OUT_DIR,
            "light-and-materials-practice-p%d-%s.pdf"
            % (i + 1, slug))
        with open(single_path, "wb") as f:
            single.write(f)
    _render_previews(bundle, guide)
    for name in ["light-and-materials-practice.pdf",
                 "light-and-materials-practice-parent-guide.pdf",
                 "light-and-materials-practice-p1-"
                 "transparent-translucent-or-opaque.pdf",
                 "light-and-materials-practice-p2-"
                 "what-can-light-pass-through.pdf",
                 "light-and-materials-practice-p3-"
                 "can-you-see-through-it.pdf",
                 "light-and-materials-practice-p4-"
                 "light-and-shadows.pdf",
                 "light-and-materials-practice-p5-"
                 "show-what-you-know.pdf"]:
        path = os.path.join(OUT_DIR, name)
        print("%s %d bytes sha256 %s"
              % (name, os.path.getsize(path), _sha256(path)))
    # No em dash or en dash anywhere in the pack's text, no
    # standards codes on student pages or the Parent Guide,
    # and no "Learn My Letters" anywhere.
    for name in ["light-and-materials-practice.pdf",
                 "light-and-materials-practice-"
                 "parent-guide.pdf"]:
        text = " ".join(
            (p.extract_text() or "")
            for p in PdfReader(os.path.join(OUT_DIR, name)).pages)
        norm = " ".join(text.split())
        assert "\u2014" not in text, "em dash in %s" % name
        assert "\u2013" not in text, "en dash in %s" % name
        assert "Learn My Letters" not in norm, \
            "wrong brand in %s" % name
        for code in ("PS4", "SL.1", "L.1", "RI.1", "RL.1"):
            assert code not in norm, \
                "standards code %r in %s" % (code, name)
    bundle_pages_text = [
        " ".join((PdfReader(bundle).pages[i].extract_text()
                  or "").split())
        for i in range(5)]
    # Page 1: the instruction, all six picture labels, and
    # the three category words.
    p1 = bundle_pages_text[0]
    for frag in [P1_INSTRUCTION] + \
            [label for _, label in P1_ITEMS] + P1_WORDS:
        assert frag in p1, "Page 1 fragment missing: %r" % frag
    # Page 2: the instruction, the three material labels,
    # and the three exact behavior labels.
    p2 = bundle_pages_text[1]
    for frag in [P2_INSTRUCTION] + P2_MATERIALS + P2_LABELS + \
            ["Sun"]:
        assert frag in p2, "Page 2 fragment missing: %r" % frag
    # Page 3: the instruction and the three choice words.
    p3 = bundle_pages_text[2]
    for frag in [P3_INSTRUCTION, "clearly", "blurry",
                 "cannot see"]:
        assert frag in p3, "Page 3 fragment missing: %r" % frag
    # Page 4: both instruction lines.
    p4 = bundle_pages_text[3]
    for frag in P4_INSTRUCTION + ["Sun"]:
        assert frag in p4, "Page 4 fragment missing: %r" % frag
    # Page 5: the instruction, both part headings, the three
    # questions, the three picture labels, and the Part B
    # sentence.
    p5 = bundle_pages_text[4]
    for frag in [P5_INSTRUCTION, "Part A", "Part B",
                 P5_Q1, P5_Q2, P5_Q3, P5_PART_B,
                 "window", "frosted glass", "wooden board"]:
        assert frag in p5, "Page 5 fragment missing: %r" % frag
    # In the Parent Guide: the answers, the Flashlight and
    # Materials activity, and its safety.
    guide_text = " ".join(
        (p.extract_text() or "")
        for p in PdfReader(guide).pages)
    guide_norm = " ".join(guide_text.split())
    for frag in ["Window and water bottle to transparent.",
                 "Clear Glass: the light passes straight "
                 "through.",
                 "Frosted Glass: the light passes through but "
                 "spreads out.",
                 "Wood: the light is blocked.",
                 "Clear window: clearly.",
                 "The shadow starts at the trunk and goes to "
                 "the right, away from the Sun.",
                 "Part A: 1. The clear window.",
                 "Flashlight and Materials",
                 "Never shine a flashlight in eyes.",
                 "Never look at the Sun."]:
        assert frag in guide_norm, \
            "Parent Guide fragment missing: %r" % frag
    # The "For adults" guidance lives in its own text file
    # for the future website resource page, not in the
    # Parent Guide. Confirm the guide carries its own
    # "What your child learns" paraphrase instead.
    assert "Talk about light and materials as you go through " \
        "the day." not in guide_norm, \
        "For adults text leaked into guide"
    # The guidance file holds the exact approved 58 words.
    guidance = open(os.path.join(
        OUT_DIR, "for-adults-guidance.txt")).read().strip()
    assert guidance == ADULT_GUIDANCE, "guidance file mismatch"
    assert len(guidance.split()) == 58, \
        "guidance word count %d, expected 58" % (
            len(guidance.split()))
    print("text checks: clean")


if __name__ == "__main__":
    main()
