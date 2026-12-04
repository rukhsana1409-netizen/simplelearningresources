#!/usr/bin/env python3
"""Grade 1 Science - Plant and Animal Parts and Their Functions Practice.

Plan approved by her 2026-12-04, with two adjustments: (1) Page 4
uses water-repellent fabric for the lotus leaf pair, shown as a
bright yellow raincoat with water drops beading and rolling off
it, and the Parent Guide explains the relationship accurately
(scientists learned from the lotus leaf and made water-repellent
fabric; raincoats are made from the fabric; a raincoat was NOT
invented from a lotus leaf). (2) The Parent Guide leaf-and-water
activity compares TWO different leaves and observes whether the
drops stay, spread, or roll off, without assuming every leaf
behaves like a lotus leaf. Five student pages plus a separate
1-page Parent Guide. This pack helps children apply what they
learned from the mini-textbook "Plant and Animal Parts and Their
Functions" (Book 4, finalized and locked 2026-12-03,
muse/grade1-handoff commit ee64e730). The worksheets build
understanding, not simply repeat textbook sentences.

Page 1 Match the Parts: draw a line from each part to what it
does. Part A plant parts (root, stem, leaf, flower) to their
jobs; Part B animal parts (leg, wing, fin, beak) to their jobs.
The function pills are shuffled so no answer sits under its
picture. The four plant pictures are reused on Page 2.
Page 2 How Do Plant Parts Help?: circle the part that does each
job. Four questions, three pictures each, shuffled so the answer
is never in the same position. Same four plant pictures as Page 1.
Page 3 How Do Animal Parts Help?: draw a line from each animal
to the part that helps it. Whole animals in action on the left
(dog running, bird flying, fish swimming, woodpecker at a tree),
part pills on the right, shuffled.
Page 4 Inspired by Nature: draw a line from each part to what
people made. Burr to Velcro, bird wing to airplane wing, duck
foot to flipper, lotus leaf to water-repellent fabric (shown as
a raincoat). No labels on the matching pictures.
Page 5 Design Like Nature!: a simple engineering challenge. A
rain problem, circle the part that helps (the lotus leaf), then
draw an idea that uses the lotus leaf idea that water rolls off.

Parent Guide: answers for all five pages, how to help, what
your child learns, support for children who find it hard, and
the Two Leaves and Water Drops activity. No standards codes on
student pages or the Parent Guide. The approved "For adults"
guidance lives in for-adults-guidance.txt for the future website
resource page, never in the guide PDF.

Shared design code (logo, header, footer) is imported verbatim
from build_phonics_az.py. Do not fork it here. The header title
is the full pack title at 15pt because the title is long; the
subtitle is "Practice". The previews are for her one visual
review only. Do not lock, commit, push, upload, or publish.

V2 REVISION (2026-12-04, directed by her; for one complete
visual review only): Page 1 is replaced by a sorting page
("Plant Parts or Animal Parts?"), Page 4 keeps its concept
but redraws all four inventions as new pictures (velcro-v2,
airplane-v2, flipper-v2, raincoat-v2) in clean bordered boxes
with labels under the pictures, Page 5 is replaced by a swim
engineering challenge (duck webbed feet, position 2), and the
Parent Guide is updated to match. Pages 2 and 3 are UNCHANGED:
the v2 run never rebuilds them; the v2 bundle is assembled
from the new P1, P4, P5 pages plus the existing P2/P3
per-page PDFs, copied losslessly. The v1 page builders are
kept as build_p*_page_v1 so the v1 pack can still be rebuilt.
"""

import hashlib
import os
import subprocess

from reportlab.lib.colors import HexColor
from reportlab.lib.pagesizes import letter as _letter  # noqa: F401
from reportlab.pdfgen import canvas
from reportlab.pdfbase.pdfmetrics import stringWidth

from build_phonics_az import (NAVY, PAGE_HEIGHT, PAGE_WIDTH, TEAL,
                              draw_footer, draw_header, draw_logo)

TITLE = "Plant and Animal Parts and Their Functions"
SUBTITLE = "Practice"

ADULT_GREY = HexColor("#37474F")
PANEL_FILL = HexColor("#F4F9F9")
PANEL_STROKE = HexColor("#D9E7E7")
BOX_STROKE = HexColor("#7FA3B5")
LIGHT_TEAL = HexColor("#E3F2F2")
LIGHT_BLUE = HexColor("#C9E4F0")
GOLD = HexColor("#F4B63E")

OUT_DIR = os.path.join(os.path.expanduser("~"), "workspace", "your_files",
                       "plant-and-animal-parts-and-their-functions-practice")
IMG_DIR = OUT_DIR  # watercolor illustration JPEGs live beside the PDFs

# ---------------------------------------------------------------------------
# Approved content, verbatim
# ---------------------------------------------------------------------------

P1_INSTRUCTION = "Draw a line from each part to what it does."
P1A_TITLE = "Plant Parts"
# Pictures left to right: root, stem, leaf, flower. Pills below,
# shuffled: catches sunlight, takes in water, makes seeds, holds
# the plant up. Answers: root to takes in water (pill 2), stem to
# holds the plant up (pill 4), leaf to catches sunlight (pill 1),
# flower to makes seeds (pill 3).
P1A_IMAGES = ["root.jpg", "stem.jpg", "leaf.jpg", "flower.jpg"]
P1A_PILLS = ["catches sunlight", "takes in water", "makes seeds",
             "holds the plant up"]
P1B_TITLE = "Animal Parts"
# Pictures left to right: dog legs, bird wing, fish fin, bird
# beak. Pills below, shuffled: helps birds fly, helps a bird eat,
# helps animals move, helps fish swim. Answers: leg to helps
# animals move (pill 3), wing to helps birds fly (pill 1), fin
# to helps fish swim (pill 4), beak to helps a bird eat (pill 2).
P1B_IMAGES = ["dog-legs.jpg", "bird-wing.jpg", "fish-fin.jpg",
              "bird-beak.jpg"]
P1B_PILLS = ["helps birds fly", "helps a bird eat",
             "helps animals move", "helps fish swim"]

# --- V2 Page 1: Plant Parts or Animal Parts? (sorting) ---
# Direction (exact): "Draw a line from each picture to the
# correct box." Eight pictures in two rows of four, shuffled
# so plant and animal parts are mixed. Row 1: root, legs,
# leaf, wings. Row 2: stem, fins, flower, beak. Two large
# labeled boxes at the bottom: "Plant Parts" (left) and
# "Animal Parts" (right). Answers: Plant Parts: root, stem,
# leaf, flower. Animal Parts: legs, wings, fins, beak.
P1_V2_TITLE = "Plant Parts or Animal Parts?"
P1_V2_INSTRUCTION = "Draw a line from each picture to the correct box."
P1_V2_ROW1 = ["root.jpg", "dog-legs.jpg", "leaf.jpg",
              "bird-wing.jpg"]
P1_V2_ROW2 = ["stem.jpg", "fish-fin.jpg", "flower.jpg",
              "bird-beak.jpg"]
P1_V2_BOX_LEFT = "Plant Parts"
P1_V2_BOX_RIGHT = "Animal Parts"

P2_INSTRUCTION = "Circle the part that does each job."
# Three pictures per question, shuffled so the answer is never in
# the same position. Answers: Q1 root (2), Q2 stem (1), Q3 leaf
# (3), Q4 flower (2). The same four plant pictures as Page 1.
P2_QUESTIONS = [
    ("1. Which part takes in water?",
     ["leaf.jpg", "root.jpg", "flower.jpg"]),
    ("2. Which part holds the plant up?",
     ["stem.jpg", "flower.jpg", "leaf.jpg"]),
    ("3. Which part catches sunlight?",
     ["flower.jpg", "stem.jpg", "leaf.jpg"]),
    ("4. Which part makes seeds?",
     ["root.jpg", "flower.jpg", "stem.jpg"]),
]

P3_INSTRUCTION = "Draw a line from each animal to the part that helps it."
# Whole animals in action on the left, top to bottom: dog running,
# bird flying, fish swimming, woodpecker at a tree. Part pills on
# the right, shuffled: wings, beak, legs, fins. Answers: dog to
# legs (pill 3), bird to wings (pill 1), fish to fins (pill 4),
# woodpecker to beak (pill 2).
P3_IMAGES = ["dog-running.jpg", "bird-flying.jpg",
             "fish-swimming.jpg", "woodpecker.jpg"]
P3_PILLS = ["wings", "beak", "legs", "fins"]

P4_INSTRUCTION = ("People learn from plant and animal parts. "
                  "Draw a line from each part to what people made.")
# Features on the left, top to bottom: burr, bird wing, duck foot,
# lotus leaf. Inventions on the right, shuffled: airplane wing,
# raincoat, Velcro, flipper. Answers: burr to Velcro (3), bird
# wing to airplane wing (1), duck foot to flipper (4), lotus leaf
# to raincoat (2). The raincoat stands for water-repellent fabric.
P4_LEFT = ["burr.jpg", "bird-wing.jpg", "duck-foot.jpg",
           "lotus-leaf.jpg"]
# V1 inventions (kept for the v1 builder only).
P4_RIGHT_V1 = ["airplane-wing.jpg", "raincoat.jpg", "velcro.jpg",
               "flipper.jpg"]
# V2 inventions: the same shuffled order as v1 (airplane wing,
# raincoat, Velcro, flipper) so the answers do not change, but
# all four pictures are redrawn and each sits in its own clean
# bordered box with its label UNDER the picture.
P4_RIGHT = ["airplane-v2.jpg", "raincoat-v2.jpg", "velcro-v2.jpg",
            "flipper-v2.jpg"]
P4_LABELS = ["airplane wing", "raincoat", "Velcro", "flipper"]

P5_PROBLEM = "It is raining. We need to stay dry."
P5_CIRCLE = "Which part helps? Circle it."
# Three pictures in a row, shuffled: duck foot, lotus leaf, bird
# wing. Answer: the lotus leaf (position 2). The lotus leaf and
# duck foot pictures are reused from Page 4, the bird wing from
# Page 1.
P5_CHOICES = ["duck-foot.jpg", "lotus-leaf.jpg", "bird-wing.jpg"]
P5_DRAW = "Draw your idea."
P5_DRAW_LINE = ("Draw something that helps people stay dry. "
                "Use the idea from the lotus leaf.")

# --- V2 Page 5: Design Like Nature! (swim challenge) ---
# A swim problem, circle the part that helps (the duck's
# webbed feet, position 2), then draw an idea that uses the
# duck's webbed feet idea. The three pictures are reused
# from Page 4 (bird wing, duck foot, burr). No human figures.
P5_V2_PROBLEM = ("It is hard to swim in water. "
                 "We want to help people swim.")
P5_V2_PROBLEM_LINES = ["It is hard to swim in water.",
                       "We want to help people swim."]
P5_V2_CIRCLE = "Which part helps? Circle it."
P5_V2_CHOICES = ["bird-wing.jpg", "duck-foot.jpg", "burr.jpg"]
# V3 Page 5: same three choices in the same order, but the
# middle picture is a whole duck with its orange webbed feet
# clearly visible (duck-v3.jpg), replacing the isolated
# duck-foot.jpg close-up, which was hard for children to
# recognize. Page 4 still uses duck-foot.jpg and is unchanged.
P5_V3_CHOICES = ["bird-wing.jpg", "duck-v3.jpg", "burr.jpg"]
P5_V2_DRAW = "Draw your idea."
P5_V2_DRAW_LINE = ("Draw something that helps people swim. "
                   "Use the idea from the duck's webbed feet.")

ADULT_GUIDANCE = ("Talk about plant and animal parts as you go "
                  "through the day. Ask what each part does and "
                  "how it helps. Look at a houseplant together "
                  "and name its root, stem, leaves, and flower. "
                  "Let your child try the two-leaves activity "
                  "and the design challenge, and describe their "
                  "idea in their own words.")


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


def _panel(pdf, x, y, w, h, fill=PANEL_FILL, stroke=BOX_STROKE):
    """A light rounded panel. (x, y) is the bottom-left corner."""
    pdf.setFillColor(fill)
    pdf.setStrokeColor(stroke)
    pdf.setLineWidth(1)
    pdf.roundRect(x, y, w, h, 14, stroke=1, fill=1)


def _header(pdf):
    # The pack title is long, so it is set at 15pt; it still
    # fits inside the teal rule (310.9pt of the 318pt available).
    draw_header(pdf, TITLE, SUBTITLE, title_size=15,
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
    the child). The pack title is set at 15pt so the long
    title fits."""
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


def _pill(pdf, text, cx, cy, w=128, h=38, size=11.5):
    """A function or part phrase in a light rounded pill,
    centred at (cx, cy). The child draws a line to it."""
    _panel(pdf, cx - w / 2, cy - h / 2, w, h)
    _fit(text, "Helvetica-Bold", size, w - 16, "pill text")
    pdf.setFillColor(NAVY)
    pdf.setFont("Helvetica-Bold", size)
    pdf.drawCentredString(cx, cy - 4, text)


def _subheading(pdf, text, y):
    """A teal bold section subheading, left aligned."""
    pdf.setFillColor(TEAL)
    pdf.setFont("Helvetica-Bold", 13)
    pdf.drawString(40, y, text)


def _rain_cloud(pdf, cx, cy):
    """A small vector rain cloud: soft blue cloud with three
    rain drops below it. No people, no AI picture needed."""
    pdf.setFillColor(LIGHT_BLUE)
    pdf.setStrokeColor(NAVY)
    pdf.setLineWidth(1.5)
    pdf.circle(cx - 22, cy + 2, 16, stroke=1, fill=1)
    pdf.circle(cx, cy + 10, 20, stroke=1, fill=1)
    pdf.circle(cx + 22, cy + 2, 16, stroke=1, fill=1)
    pdf.roundRect(cx - 38, cy - 12, 76, 18, 8, stroke=1, fill=1)
    # Short rain lines that stay inside the problem panel (the
    # panel bottom is at cy - 31, so the lines end at cy - 29).
    pdf.setStrokeColor(NAVY)
    pdf.setLineWidth(2)
    for dx in (-20, 0, 20):
        pdf.line(cx + dx, cy - 20, cx + dx, cy - 29)


# ---------------------------------------------------------------------------
# Page 1 (v1) -- Match the Parts
# ---------------------------------------------------------------------------

def build_p1_page_v1(path):
    pdf = canvas.Canvas(path, pagesize=(PAGE_WIDTH, PAGE_HEIGHT))
    _header(pdf)
    _page_title(pdf, "Match the Parts", None, P1_INSTRUCTION)
    img = lambda name: os.path.join(IMG_DIR, name)
    xs = [100, 234, 368, 502]
    # Part A: four plant pictures in a row, four function pills
    # below, shuffled. Open space between the rows for the lines.
    _subheading(pdf, P1A_TITLE, 575)
    for name, cx in zip(P1A_IMAGES, xs):
        _draw_image(pdf, img(name), cx, 512, 110, 100)
    for pill, cx in zip(P1A_PILLS, xs):
        _pill(pdf, pill, cx, 392)
    # Part B: four animal part pictures in a row, four function
    # pills below, shuffled.
    _subheading(pdf, P1B_TITLE, 340)
    for name, cx in zip(P1B_IMAGES, xs):
        _draw_image(pdf, img(name), cx, 275, 110, 100)
    for pill, cx in zip(P1B_PILLS, xs):
        _pill(pdf, pill, cx, 158)
    draw_footer(pdf)
    pdf.showPage()
    pdf.save()


# ---------------------------------------------------------------------------
# Page 1 (v2) -- Plant Parts or Animal Parts? (sorting)
# ---------------------------------------------------------------------------

def build_p1_page(path):
    pdf = canvas.Canvas(path, pagesize=(PAGE_WIDTH, PAGE_HEIGHT))
    _header(pdf)
    _page_title(pdf, P1_V2_TITLE, None, P1_V2_INSTRUCTION)
    img = lambda name: os.path.join(IMG_DIR, name)
    xs = [100, 234, 368, 502]
    # Two rows of four pictures at the top, shuffled so plant
    # and animal parts are mixed. Row 1: root, legs, leaf,
    # wings. Row 2: stem, fins, flower, beak.
    for name, cx in zip(P1_V2_ROW1, xs):
        _draw_image(pdf, img(name), cx, 525, 110, 100)
    for name, cx in zip(P1_V2_ROW2, xs):
        _draw_image(pdf, img(name), cx, 405, 110, 100)
    # Two large labeled boxes at the bottom, side by side,
    # with teal borders and bold labels at the top. The
    # interiors stay empty: the child draws a line from each
    # picture down to the correct box. Generous space between
    # the picture rows and the boxes so the lines are easy
    # to draw.
    for x, label in ((40, P1_V2_BOX_LEFT),
                     (316, P1_V2_BOX_RIGHT)):
        pdf.setFillColor(HexColor("#FFFFFF"))
        pdf.setStrokeColor(TEAL)
        pdf.setLineWidth(2)
        pdf.roundRect(x, 95, 256, 205, 14, stroke=1, fill=1)
        _fit(label, "Helvetica-Bold", 16, 220, "P1 box label")
        pdf.setFillColor(TEAL)
        pdf.setFont("Helvetica-Bold", 16)
        pdf.drawCentredString(x + 128, 272, label)
    draw_footer(pdf)
    pdf.showPage()
    pdf.save()


# ---------------------------------------------------------------------------
# Page 2 -- How Do Plant Parts Help? (circle)
# ---------------------------------------------------------------------------

def build_p2_page(path):
    pdf = canvas.Canvas(path, pagesize=(PAGE_WIDTH, PAGE_HEIGHT))
    _header(pdf)
    _page_title(pdf, "How Do Plant Parts Help?", None,
                P2_INSTRUCTION)
    img = lambda name: os.path.join(IMG_DIR, name)
    # Four questions, each with three small pictures in a row.
    # The same four plant pictures as Page 1, reused in
    # different orders so the answer is never in the same
    # position: Q1 root (2), Q2 stem (1), Q3 leaf (3),
    # Q4 flower (2).
    ys = [(570, 515), (445, 390), (320, 265), (195, 140)]
    for (question, names), (qy, cy) in zip(P2_QUESTIONS, ys):
        _fit(question, "Helvetica-Bold", 12, 532, "P2 question")
        pdf.setFillColor(NAVY)
        pdf.setFont("Helvetica-Bold", 12)
        pdf.drawString(40, qy, question)
        for name, cx in zip(names, [130, 306, 482]):
            _draw_image(pdf, img(name), cx, cy, 110, 80)
    draw_footer(pdf)
    pdf.showPage()
    pdf.save()


# ---------------------------------------------------------------------------
# Page 3 -- How Do Animal Parts Help? (match)
# ---------------------------------------------------------------------------

def build_p3_page(path):
    pdf = canvas.Canvas(path, pagesize=(PAGE_WIDTH, PAGE_HEIGHT))
    _header(pdf)
    _page_title(pdf, "How Do Animal Parts Help?", None,
                P3_INSTRUCTION)
    img = lambda name: os.path.join(IMG_DIR, name)
    # Four action pictures on the left, four part pills on the
    # right, shuffled: wings, beak, legs, fins. Answers: dog to
    # legs, bird to wings, fish to fins, woodpecker to beak.
    ys = [520, 400, 280, 160]
    for name, cy in zip(P3_IMAGES, ys):
        _draw_image(pdf, img(name), 160, cy, 160, 105)
    for pill, cy in zip(P3_PILLS, ys):
        _pill(pdf, pill, 465, cy, w=170, h=44, size=13)
    draw_footer(pdf)
    pdf.showPage()
    pdf.save()


# ---------------------------------------------------------------------------
# Page 4 (v1) -- Inspired by Nature (match)
# ---------------------------------------------------------------------------

def build_p4_page_v1(path):
    pdf = canvas.Canvas(path, pagesize=(PAGE_WIDTH, PAGE_HEIGHT))
    _header(pdf)
    _page_title(pdf, "Inspired by Nature", None, P4_INSTRUCTION)
    img = lambda name: os.path.join(IMG_DIR, name)
    # Four rows: a plant or animal feature on the left, what
    # people made on the right, shuffled. Answers: burr to
    # Velcro, bird wing to airplane wing, duck foot to flipper,
    # lotus leaf to water-repellent fabric, shown as a raincoat.
    # No labels on the matching pictures.
    ys = [520, 400, 280, 160]
    for name, cy in zip(P4_LEFT, ys):
        _draw_image(pdf, img(name), 160, cy, 160, 105)
    for name, cy in zip(P4_RIGHT_V1, ys):
        _draw_image(pdf, img(name), 452, cy, 160, 105)
    draw_footer(pdf)
    pdf.showPage()
    pdf.save()


# ---------------------------------------------------------------------------
# Page 4 (v2) -- Inspired by Nature (match, clearer inventions)
# ---------------------------------------------------------------------------

def build_p4_page(path):
    pdf = canvas.Canvas(path, pagesize=(PAGE_WIDTH, PAGE_HEIGHT))
    _header(pdf)
    _page_title(pdf, "Inspired by Nature", None, P4_INSTRUCTION)
    img = lambda name: os.path.join(IMG_DIR, name)
    # Four rows: a plant or animal feature on the left, what
    # people made on the right, shuffled in the same order as
    # v1 (airplane wing, raincoat, Velcro, flipper) so the
    # answers do not change. Answers: burr to Velcro, bird
    # wing to airplane wing, duck foot to flipper, lotus leaf
    # to water-repellent fabric, shown as a raincoat. No labels
    # on the left-side pictures. Each invention sits in its own
    # clean bordered box, with its label UNDER the picture.
    ys = [520, 400, 280, 160]
    for name, cy in zip(P4_LEFT, ys):
        _draw_image(pdf, img(name), 150, cy, 160, 105)
    for name, label, cy in zip(P4_RIGHT, P4_LABELS, ys):
        pdf.setFillColor(HexColor("#FFFFFF"))
        pdf.setStrokeColor(BOX_STROKE)
        pdf.setLineWidth(1.5)
        pdf.roundRect(350, cy - 58, 222, 116, 12, stroke=1, fill=1)
        _draw_image(pdf, img(name), 461, cy + 16, 190, 78)
        _fit(label, "Helvetica-Bold", 12.5, 200, "P4 label")
        pdf.setFillColor(NAVY)
        pdf.setFont("Helvetica-Bold", 12.5)
        pdf.drawCentredString(461, cy - 44, label)
    draw_footer(pdf)
    pdf.showPage()
    pdf.save()


# ---------------------------------------------------------------------------
# Page 5 (v1) -- Design Like Nature! (engineering challenge)
# ---------------------------------------------------------------------------

def build_p5_page_v1(path):
    pdf = canvas.Canvas(path, pagesize=(PAGE_WIDTH, PAGE_HEIGHT))
    _header(pdf)
    _page_title(pdf, "Design Like Nature!", None, [])
    img = lambda name: os.path.join(IMG_DIR, name)
    # Step 1: the problem in a box, with a small vector rain
    # cloud. No people drawn.
    _panel(pdf, 40, 522, 532, 63, fill=LIGHT_TEAL, stroke=TEAL)
    _rain_cloud(pdf, 95, 553)
    _fit(P5_PROBLEM, "Helvetica-Bold", 14, 400, "P5 problem")
    pdf.setFillColor(NAVY)
    pdf.setFont("Helvetica-Bold", 14)
    pdf.drawCentredString(345, 550, P5_PROBLEM)
    # Step 2: which part helps? Three pictures in a row,
    # shuffled: duck foot, lotus leaf, bird wing. Answer: the
    # lotus leaf (position 2).
    _fit(P5_CIRCLE, "Helvetica-Bold", 13, 532, "P5 circle")
    pdf.setFillColor(NAVY)
    pdf.setFont("Helvetica-Bold", 13)
    pdf.drawString(40, 497, P5_CIRCLE)
    for name, cx in zip(P5_CHOICES, [130, 306, 482]):
        _draw_image(pdf, img(name), cx, 438, 130, 85)
    # Step 3: draw the idea. A big empty drawing box, 255pt
    # tall, full width minus margins, thin border.
    _fit(P5_DRAW, "Helvetica-Bold", 13, 532, "P5 draw")
    pdf.setFillColor(NAVY)
    pdf.setFont("Helvetica-Bold", 13)
    pdf.drawString(40, 372, P5_DRAW)
    _fit(P5_DRAW_LINE, "Helvetica", 12, 532, "P5 draw line")
    pdf.setFillColor(ADULT_GREY)
    pdf.setFont("Helvetica", 12)
    pdf.drawString(40, 350, P5_DRAW_LINE)
    pdf.setStrokeColor(BOX_STROKE)
    pdf.setLineWidth(1)
    pdf.rect(40, 80, 532, 255, stroke=1, fill=0)
    draw_footer(pdf)
    pdf.showPage()
    pdf.save()


# ---------------------------------------------------------------------------
# Page 5 (v2) -- Design Like Nature! (swim engineering challenge)
# ---------------------------------------------------------------------------

def build_p5_page(path):
    pdf = canvas.Canvas(path, pagesize=(PAGE_WIDTH, PAGE_HEIGHT))
    _header(pdf)
    _page_title(pdf, "Design Like Nature!", None, [])
    img = lambda name: os.path.join(IMG_DIR, name)
    # Step 1: the problem in a box, text only, no picture.
    _panel(pdf, 40, 522, 532, 63, fill=LIGHT_TEAL, stroke=TEAL)
    pdf.setFillColor(NAVY)
    pdf.setFont("Helvetica-Bold", 14)
    for i, line in enumerate(P5_V2_PROBLEM_LINES):
        _fit(line, "Helvetica-Bold", 14, 480, "P5 problem")
        pdf.drawCentredString(PAGE_WIDTH / 2, 564 - i * 20, line)
    # Step 2: which part helps? Three pictures in a row:
    # bird wing, duck webbed foot, burr. Answer: the duck's
    # webbed feet (position 2).
    _fit(P5_V2_CIRCLE, "Helvetica-Bold", 13, 532, "P5 circle")
    pdf.setFillColor(NAVY)
    pdf.setFont("Helvetica-Bold", 13)
    pdf.drawString(40, 497, P5_V2_CIRCLE)
    for name, cx in zip(P5_V2_CHOICES, [130, 306, 482]):
        _draw_image(pdf, img(name), cx, 438, 130, 85)
    # Step 3: draw the idea. A big empty drawing box, 255pt
    # tall, full width minus margins, thin border, the same
    # size as the v1 Page 5 box.
    _fit(P5_V2_DRAW, "Helvetica-Bold", 13, 532, "P5 draw")
    pdf.setFillColor(NAVY)
    pdf.setFont("Helvetica-Bold", 13)
    pdf.drawString(40, 372, P5_V2_DRAW)
    _fit(P5_V2_DRAW_LINE, "Helvetica", 12, 532, "P5 draw line")
    pdf.setFillColor(ADULT_GREY)
    pdf.setFont("Helvetica", 12)
    pdf.drawString(40, 350, P5_V2_DRAW_LINE)
    pdf.setStrokeColor(BOX_STROKE)
    pdf.setLineWidth(1)
    pdf.rect(40, 80, 532, 255, stroke=1, fill=0)
    draw_footer(pdf)
    pdf.showPage()
    pdf.save()


def build_p5_page_v3(path):
    """Page 5 (v3): identical to the v2 Page 5 except the
    middle choice picture. The isolated duck-foot.jpg
    close-up is replaced by duck-v3.jpg, a whole duck with
    its orange webbed feet clearly visible. Same problem
    box, same circle line, same three choices in the same
    order (bird wing, duck's webbed feet, burr), same draw
    heading and draw line, same 255pt drawing box."""
    pdf = canvas.Canvas(path, pagesize=(PAGE_WIDTH, PAGE_HEIGHT))
    _header(pdf)
    _page_title(pdf, "Design Like Nature!", None, [])
    img = lambda name: os.path.join(IMG_DIR, name)
    # Step 1: the problem in a box, text only, no picture.
    _panel(pdf, 40, 522, 532, 63, fill=LIGHT_TEAL, stroke=TEAL)
    pdf.setFillColor(NAVY)
    pdf.setFont("Helvetica-Bold", 14)
    for i, line in enumerate(P5_V2_PROBLEM_LINES):
        _fit(line, "Helvetica-Bold", 14, 480, "P5 problem")
        pdf.drawCentredString(PAGE_WIDTH / 2, 564 - i * 20, line)
    # Step 2: which part helps? Three pictures in a row:
    # bird wing, whole duck with orange webbed feet, burr.
    # Answer: the duck's webbed feet (position 2).
    _fit(P5_V2_CIRCLE, "Helvetica-Bold", 13, 532, "P5 circle")
    pdf.setFillColor(NAVY)
    pdf.setFont("Helvetica-Bold", 13)
    pdf.drawString(40, 497, P5_V2_CIRCLE)
    for name, cx in zip(P5_V3_CHOICES, [130, 306, 482]):
        _draw_image(pdf, img(name), cx, 438, 130, 85)
    # Step 3: draw the idea. A big empty drawing box, 255pt
    # tall, full width minus margins, thin border, the same
    # size as the v2 Page 5 box.
    _fit(P5_V2_DRAW, "Helvetica-Bold", 13, 532, "P5 draw")
    pdf.setFillColor(NAVY)
    pdf.setFont("Helvetica-Bold", 13)
    pdf.drawString(40, 372, P5_V2_DRAW)
    _fit(P5_V2_DRAW_LINE, "Helvetica", 12, 532, "P5 draw line")
    pdf.setFillColor(ADULT_GREY)
    pdf.setFont("Helvetica", 12)
    pdf.drawString(40, 350, P5_V2_DRAW_LINE)
    pdf.setStrokeColor(BOX_STROKE)
    pdf.setLineWidth(1)
    pdf.rect(40, 80, 532, 255, stroke=1, fill=0)
    draw_footer(pdf)
    pdf.showPage()
    pdf.save()


# ---------------------------------------------------------------------------
# Parent Guide (separate 1-page PDF, never bundled with the student pages)
# ---------------------------------------------------------------------------

GUIDE_TITLE = "How to Use This Pack"
GUIDE_INTRO = ("Read the textbook together first, or remind "
               "your child of the key ideas: plants and animals "
               "have parts, each part has a job, and people learn "
               "from plant and animal parts. Point to the pictures "
               "and talk about them. Let your child try first, and "
               "give a hint only when stuck. Praise every good try.")
GUIDE_SECTIONS = [
    ("How to help", [
        "Page 1: Name each part first. Then draw a line from "
        "each picture to what it does. Roots take in water. "
        "Stems hold the plant up. Leaves catch sunlight. "
        "Flowers make seeds. Legs help animals move. Wings help "
        "birds fly. Fins help fish swim. A beak helps a bird eat.",
        "Page 2: Read each question together. Circle the part "
        "that does the job. Name the parts together first if stuck.",
        "Page 3: Name each animal first. Then draw a line from "
        "each animal to the part that helps it.",
        "Page 4: Talk about each pair first. Burr to Velcro. "
        "Bird wing to airplane wing. Duck foot to flipper. "
        "Scientists learned from the lotus leaf, where water "
        "rolls off, and made water-repellent fabric. Raincoats "
        "are made from this fabric, so water rolls off them too. "
        "A raincoat was not invented from a lotus leaf. The leaf "
        "gave scientists the idea for the fabric.",
        "Page 5: Read the problem together. Circle the part that "
        "helps us stay dry. Then draw an idea that uses the lotus "
        "leaf idea that water rolls off.",
    ]),
    ("What your child learns", [
        "Name plant and animal parts, say what each part does, "
        "match parts to inventions people learned from, and "
        "design a simple solution inspired by nature.",
    ]),
    ("Answers", [
        ("Page 1", "Root to takes in water, stem to holds the "
                   "plant up, leaf to catches sunlight, flower to "
                   "makes seeds. Leg to helps animals move, wing "
                   "to helps birds fly, fin to helps fish swim, "
                   "beak to helps a bird eat."),
        ("Page 2", "1. Root. 2. Stem. 3. Leaf. 4. Flower."),
        ("Page 3", "Dog to legs, bird to wings, fish to fins, "
                   "woodpecker to beak."),
        ("Page 4", "Burr to Velcro, bird wing to airplane wing, "
                   "duck foot to flipper, lotus leaf to "
                   "water-repellent fabric, shown as a raincoat."),
        ("Page 5", "The lotus leaf. Any reasonable drawing that "
                   "uses the lotus leaf idea is correct."),
    ]),
    ("If your child finds it hard", [
        "Pages 1 to 3: Name the parts together first. Let your "
        "child point instead of drawing lines. You can draw the line.",
        "Page 4: Talk about one pair at a time. Start with the "
        "burr and Velcro.",
        "Page 5: Talk about the problem first. Ask: What keeps "
        "water off? Accept any reasonable idea and let your child "
        "explain it in their own words.",
    ]),
    ("Try this next: Two Leaves and Water Drops", [
        "Pick two different leaves, for example a cabbage leaf "
        "and a leaf from a tree or a houseplant. Put a few drops "
        "of water on each. Does the water stay in round drops, "
        "spread out flat, or roll off? Different leaves behave "
        "differently. The lotus leaf is special because water "
        "rolls off it, but most leaves are not like that. Do it "
        "outside or over a tray. Wash hands after. Do not pick "
        "leaves from plants you do not know. Ask an adult first. "
        "Do not handle spines.",
    ]),
]


GUIDE_SECTIONS_V2 = [
    ("How to help", [
        "Page 1: Name each picture together. Ask: Is this a "
        "plant part or an animal part? Then draw a line from "
        "each picture to the correct box. Roots, stems, leaves, "
        "and flowers are plant parts. Legs, wings, fins, and "
        "beaks are animal parts.",
        "Page 2: Read each question together. Circle the part "
        "that does the job. Name the parts together first if stuck.",
        "Page 3: Name each animal first. Then draw a line from "
        "each animal to the part that helps it.",
        "Page 4: Talk about each pair first. Burr to Velcro. "
        "Bird wing to airplane wing. Duck webbed foot to flipper. "
        "Scientists learned from the lotus leaf, where water "
        "rolls off, and made water-repellent fabric. Raincoats "
        "are made from this fabric, so water rolls off them too. "
        "A raincoat was not invented from a lotus leaf. The leaf "
        "gave scientists the idea for the fabric. The labels "
        "under the inventions help your child name each one.",
        "Page 5: Read the problem together. Circle the part that "
        "helps us swim. Then draw an idea that uses the duck's "
        "webbed feet idea. Ask: What helps us move through the "
        "water?",
    ]),
    ("What your child learns", [
        "Name plant and animal parts, sort parts into plant "
        "parts and animal parts, say what each part does, match "
        "parts to inventions people learned from, and design a "
        "simple solution inspired by nature.",
    ]),
    ("Answers", [
        ("Page 1", "Plant Parts: root, stem, leaf, flower. "
                   "Animal Parts: legs, wings, fins, beak."),
        ("Page 2", "1. Root. 2. Stem. 3. Leaf. 4. Flower."),
        ("Page 3", "Dog to legs, bird to wings, fish to fins, "
                   "woodpecker to beak."),
        ("Page 4", "Burr to Velcro, bird wing to airplane wing, "
                   "duck foot to flipper, lotus leaf to "
                   "water-repellent fabric, shown as a raincoat."),
        ("Page 5", "The duck's webbed feet. Any reasonable "
                   "drawing inspired by webbed feet is correct, "
                   "such as flippers."),
    ]),
    ("If your child finds it hard", [
        "Pages 1 to 3: Name the parts together first. Let your "
        "child point instead of drawing lines. You can draw the line.",
        "Page 4: Talk about one pair at a time. Start with the "
        "burr and Velcro.",
        "Page 5: Talk about the problem first. Ask: What helps "
        "a duck swim? Accept any reasonable idea and let your "
        "child explain it in their own words.",
    ]),
    ("Try this next: Two Leaves and Water Drops", [
        "Pick two different leaves, for example a cabbage leaf "
        "and a leaf from a tree or a houseplant. Put a few drops "
        "of water on each. Does the water stay in round drops, "
        "spread out flat, or roll off? Different leaves behave "
        "differently. The lotus leaf is special because water "
        "rolls off it, but most leaves are not like that. Do it "
        "outside or over a tray. Wash hands after. Do not pick "
        "leaves from plants you do not know. Ask an adult first. "
        "Do not handle spines.",
    ]),
]


def build_parent_guide(path, sections=None):
    """Build the Parent Guide. sections defaults to the v2
    sections; pass GUIDE_SECTIONS for the v1 guide. If the
    content overflows, tighten ONLY the structural spacing
    (gap after section headings, gap between sections); body
    leading and all wording stay unchanged."""
    sections = sections if sections is not None \
        else GUIDE_SECTIONS_V2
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
    for heading, items in sections:
        pdf.setFillColor(TEAL)
        pdf.setFont("Helvetica-Bold", 13)
        pdf.drawString(40, y, heading)
        y -= 16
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
        y -= 4
    assert y >= 70, "Parent Guide overflowed: ended at y=%.1f" % y
    pdf.setFillColor(ADULT_GREY)
    pdf.setFont("Helvetica", 10)
    pdf.drawCentredString(
        PAGE_WIDTH / 2, 58,
        "Grade 1 Science: Plant and Animal Parts and Their "
        "Functions Practice. For parents, not for the child.")
    draw_footer(pdf)
    pdf.showPage()
    pdf.save()


def build_parent_guide_v1(path):
    """Build the v1 Parent Guide (kept so the v1 pack can
    still be rebuilt)."""
    build_parent_guide(path, GUIDE_SECTIONS)


def _build_bundle_v1(path):
    """Assemble the bundle from the five freshly built
    pages, copied losslessly."""
    from pypdf import PdfReader, PdfWriter
    tmp = []
    builders = [build_p1_page_v1, build_p2_page, build_p3_page,
                build_p4_page_v1, build_p5_page_v1]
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


def _build_bundle_v2(path):
    """Assemble the v2 bundle: the NEW P1, P4, P5 pages,
    freshly built, plus the EXISTING P2/P3 per-page PDFs,
    copied losslessly and never rebuilt. Page order: new P1,
    unchanged P2, unchanged P3, new P4, new P5."""
    from pypdf import PdfReader, PdfWriter
    tmp = []
    for num, builder in ((1, build_p1_page), (4, build_p4_page),
                         (5, build_p5_page)):
        p = os.path.join(OUT_DIR, "_tmp_v2_p%d.pdf" % num)
        builder(p)
        tmp.append(p)
    sources = [
        os.path.join(OUT_DIR, "_tmp_v2_p1.pdf"),
        os.path.join(
            OUT_DIR,
            "plant-and-animal-parts-and-their-functions-"
            "practice-p2-how-do-plant-parts-help.pdf"),
        os.path.join(
            OUT_DIR,
            "plant-and-animal-parts-and-their-functions-"
            "practice-p3-how-do-animal-parts-help.pdf"),
        os.path.join(OUT_DIR, "_tmp_v2_p4.pdf"),
        os.path.join(OUT_DIR, "_tmp_v2_p5.pdf"),
    ]
    for p in sources:
        assert os.path.exists(p), "missing bundle source: %s" % p
    writer = PdfWriter()
    for p in sources:
        for page in PdfReader(p).pages:
            writer.add_page(page)
    with open(path, "wb") as f:
        writer.write(f)
    for p in tmp:
        os.remove(p)


def _build_bundle_v3(path):
    """Assemble the v3 bundle: the EXISTING v2 per-page PDFs
    for Pages 1-4, copied losslessly and never rebuilt, plus
    the NEW v3 Page 5. Page order: v2 P1, v2 P2, v2 P3,
    v2 P4, new v3 P5. Only the middle picture on Page 5
    changes."""
    from pypdf import PdfReader, PdfWriter
    p5_tmp = os.path.join(OUT_DIR, "_tmp_v3_p5.pdf")
    build_p5_page_v3(p5_tmp)
    sources = [
        os.path.join(
            OUT_DIR,
            "plant-and-animal-parts-and-their-functions-"
            "practice-p1-plant-parts-or-animal-parts.pdf"),
        os.path.join(
            OUT_DIR,
            "plant-and-animal-parts-and-their-functions-"
            "practice-p2-how-do-plant-parts-help.pdf"),
        os.path.join(
            OUT_DIR,
            "plant-and-animal-parts-and-their-functions-"
            "practice-p3-how-do-animal-parts-help.pdf"),
        os.path.join(
            OUT_DIR,
            "plant-and-animal-parts-and-their-functions-"
            "practice-p4-inspired-by-nature-v2.pdf"),
        p5_tmp,
    ]
    for p in sources:
        assert os.path.exists(p), "missing bundle source: %s" % p
    writer = PdfWriter()
    for p in sources:
        for page in PdfReader(p).pages:
            writer.add_page(page)
    with open(path, "wb") as f:
        writer.write(f)
    os.remove(p5_tmp)


def _render_preview_5_v3(bundle):
    """Regenerate ONLY preview-5-v3.png at 300 dpi from the
    FINAL v3 bundle with pdftoppm, page 5 only. All other
    previews are UNCHANGED and are never overwritten."""
    subprocess.run(
        ["pdftoppm", "-png", "-r", "300", "-f", "5",
         "-l", "5", "-singlefile", bundle,
         os.path.join(OUT_DIR, "preview-5-v3")],
        check=True)
    p = os.path.join(OUT_DIR, "preview-5-v3.png")
    assert os.path.exists(p) and os.path.getsize(p) > 0, \
        "preview-5-v3.png missing"


def _render_previews_v2(bundle, guide):
    """Regenerate ONLY the four new v2 preview PNGs at 300
    dpi from the FINAL v2 bundle and the FINAL v2 Parent
    Guide with pdftoppm. preview-2.png and preview-3.png
    are UNCHANGED and are never overwritten."""
    for i, name in ((1, "preview-1-v2"), (4, "preview-4-v2"),
                    (5, "preview-5-v2")):
        subprocess.run(
            ["pdftoppm", "-png", "-r", "300", "-f", str(i),
             "-l", str(i), "-singlefile", bundle,
             os.path.join(OUT_DIR, name)],
            check=True)
    subprocess.run(
        ["pdftoppm", "-png", "-r", "300", "-singlefile", guide,
         os.path.join(OUT_DIR, "preview-guide-v2")],
        check=True)
    for name in ["preview-1-v2.png", "preview-4-v2.png",
                 "preview-5-v2.png", "preview-guide-v2.png"]:
        p = os.path.join(OUT_DIR, name)
        assert os.path.exists(p) and os.path.getsize(p) > 0, \
            "%s missing" % name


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


def main_v1():
    from pypdf import PdfReader, PdfWriter
    os.makedirs(OUT_DIR, exist_ok=True)
    # Every picture the pack uses must exist before building.
    for name in ["root.jpg", "stem.jpg", "leaf.jpg", "flower.jpg",
                 "dog-legs.jpg", "bird-wing.jpg", "fish-fin.jpg",
                 "bird-beak.jpg", "dog-running.jpg",
                 "bird-flying.jpg", "fish-swimming.jpg",
                 "woodpecker.jpg", "burr.jpg", "duck-foot.jpg",
                 "lotus-leaf.jpg", "velcro.jpg",
                 "airplane-wing.jpg", "flipper.jpg",
                 "raincoat.jpg"]:
        p = os.path.join(IMG_DIR, name)
        assert os.path.exists(p), "missing image: %s" % p
    # The header title and subtitle start at x=234 and must
    # end inside the right margin (552).
    _fit(TITLE, "Helvetica-Bold", 15, 318, "header title")
    _fit(SUBTITLE, "Helvetica-Bold", 12, 318,
         "header subtitle")
    bundle = os.path.join(
        OUT_DIR,
        "plant-and-animal-parts-and-their-functions-practice.pdf")
    guide = os.path.join(
        OUT_DIR,
        "plant-and-animal-parts-and-their-functions-practice-"
        "parent-guide.pdf")
    _build_bundle_v1(bundle)
    build_parent_guide_v1(guide)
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
    page_names = ["match-the-parts",
                  "how-do-plant-parts-help",
                  "how-do-animal-parts-help",
                  "inspired-by-nature",
                  "design-like-nature"]
    bundle_pages = PdfReader(bundle).pages
    for i, slug in enumerate(page_names):
        single = PdfWriter()
        single.add_page(bundle_pages[i])
        single_path = os.path.join(
            OUT_DIR,
            "plant-and-animal-parts-and-their-functions-"
            "practice-p%d-%s.pdf" % (i + 1, slug))
        with open(single_path, "wb") as f:
            single.write(f)
    _render_previews(bundle, guide)
    for name in ["plant-and-animal-parts-and-their-functions-"
                 "practice.pdf",
                 "plant-and-animal-parts-and-their-functions-"
                 "practice-parent-guide.pdf",
                 "plant-and-animal-parts-and-their-functions-"
                 "practice-p1-match-the-parts.pdf",
                 "plant-and-animal-parts-and-their-functions-"
                 "practice-p2-how-do-plant-parts-help.pdf",
                 "plant-and-animal-parts-and-their-functions-"
                 "practice-p3-how-do-animal-parts-help.pdf",
                 "plant-and-animal-parts-and-their-functions-"
                 "practice-p4-inspired-by-nature.pdf",
                 "plant-and-animal-parts-and-their-functions-"
                 "practice-p5-design-like-nature.pdf"]:
        path = os.path.join(OUT_DIR, name)
        print("%s %d bytes sha256 %s"
              % (name, os.path.getsize(path), _sha256(path)))
    # No em dash or en dash anywhere in the pack's text, no
    # standards codes on student pages or the Parent Guide,
    # no "copy" anywhere, and no "child" on the student
    # pages. (The Parent Guide is written for the adult and
    # uses "your child" in its approved headings and body,
    # as in the Sound and Vibrations Practice guide.)
    for name in ["plant-and-animal-parts-and-their-functions-"
                 "practice.pdf",
                 "plant-and-animal-parts-and-their-functions-"
                 "practice-parent-guide.pdf"]:
        text = " ".join(
            (p.extract_text() or "")
            for p in PdfReader(os.path.join(OUT_DIR, name)).pages)
        norm = " ".join(text.split())
        assert "\u2014" not in text, "em dash in %s" % name
        assert "\u2013" not in text, "en dash in %s" % name
        assert "Learn My Letters" not in norm, \
            "wrong brand in %s" % name
        assert "copy" not in norm.lower(), \
            "copy in %s" % name
        for code in ("PS4", "SL.1", "L.1", "RI.1", "RL.1",
                     "1-LS1", "1-LS3"):
            assert code not in norm, \
                "standards code %r in %s" % (code, name)
    bundle_text = " ".join(
        (p.extract_text() or "")
        for p in PdfReader(bundle).pages)
    bundle_norm = " ".join(bundle_text.split())
    assert "child" not in bundle_norm.lower(), \
        "child in student bundle"
    bundle_pages_text = [
        " ".join((PdfReader(bundle).pages[i].extract_text()
                  or "").split())
        for i in range(5)]
    # Page 1: the direction, both part headings, and all eight
    # function pills.
    p1 = bundle_pages_text[0]
    for frag in [P1_INSTRUCTION, P1A_TITLE, P1B_TITLE] + \
            P1A_PILLS + P1B_PILLS:
        assert frag in p1, "Page 1 fragment missing: %r" % frag
    # Page 2: the direction and all four questions.
    p2 = bundle_pages_text[1]
    for frag in [P2_INSTRUCTION] + \
            [q for q, _ in P2_QUESTIONS]:
        assert frag in p2, "Page 2 fragment missing: %r" % frag
    # Page 3: the direction and all four part pills.
    p3 = bundle_pages_text[2]
    for frag in [P3_INSTRUCTION] + P3_PILLS:
        assert frag in p3, "Page 3 fragment missing: %r" % frag
    # Page 4: the direction, with "learn from" wording.
    p4 = bundle_pages_text[3]
    assert P4_INSTRUCTION in p4, \
        "Page 4 direction missing"
    assert "learn from" in p4, "Page 4 learn-from missing"
    # Page 5: the problem, the circle line, the draw heading,
    # and the draw line.
    p5 = bundle_pages_text[4]
    for frag in [P5_PROBLEM, P5_CIRCLE, P5_DRAW, P5_DRAW_LINE]:
        assert frag in p5, "Page 5 fragment missing: %r" % frag
    # In the Parent Guide: the lotus explanation, the Two
    # Leaves activity, and its safety.
    guide_text = " ".join(
        (p.extract_text() or "")
        for p in PdfReader(guide).pages)
    guide_norm = " ".join(guide_text.split())
    for frag in ["Scientists learned from the lotus leaf",
                 "A raincoat was not invented from a lotus leaf.",
                 "Two Leaves and Water Drops",
                 "Different leaves behave differently.",
                 "Do not pick leaves from plants you do not know.",
                 "Do not handle spines.",
                 "Root to takes in water",
                 "Burr to Velcro",
                 "The lotus leaf. Any reasonable drawing"]:
        assert frag in guide_norm, \
            "Parent Guide fragment missing: %r" % frag
    # The "For adults" guidance lives in its own text file
    # for the future website resource page, not in the
    # Parent Guide. Confirm the guide carries its own
    # "What your child learns" paraphrase instead.
    assert "Talk about plant and animal parts as you go " \
        "through the day." not in guide_norm, \
        "For adults text leaked into guide"
    # The guidance file holds the exact approved 53 words.
    guidance = open(os.path.join(
        OUT_DIR, "for-adults-guidance.txt")).read().strip()
    assert guidance == ADULT_GUIDANCE, "guidance file mismatch"
    assert len(guidance.split()) == 53, \
        "guidance word count %d, expected 53" % (
            len(guidance.split()))
    print("text checks: clean")


def main_v2():
    """Build the v2 revision: new P1, P4, P5 pages and the
    new Parent Guide, then assemble the v2 bundle from the
    new pages plus the EXISTING P2/P3 per-page PDFs. Pages
    2 and 3 are never rebuilt. for-adults-guidance.txt is
    never written or edited. Nothing is locked, committed,
    pushed, uploaded, or published."""
    from pypdf import PdfReader, PdfWriter
    os.makedirs(OUT_DIR, exist_ok=True)
    # Every picture the v2 pack uses must exist before
    # building. The old v1 invention pictures (velcro.jpg,
    # airplane-wing.jpg, flipper.jpg, raincoat.jpg) are NOT
    # used by v2 and are not required here.
    for name in ["root.jpg", "stem.jpg", "leaf.jpg", "flower.jpg",
                 "dog-legs.jpg", "bird-wing.jpg", "fish-fin.jpg",
                 "bird-beak.jpg", "burr.jpg", "duck-foot.jpg",
                 "lotus-leaf.jpg", "velcro-v2.jpg",
                 "airplane-v2.jpg", "flipper-v2.jpg",
                 "raincoat-v2.jpg"]:
        p = os.path.join(IMG_DIR, name)
        assert os.path.exists(p), "missing image: %s" % p
    # The unchanged P2/P3 per-page PDFs must still be the
    # approved files before they are merged into the v2
    # bundle.
    p2_path = os.path.join(
        OUT_DIR,
        "plant-and-animal-parts-and-their-functions-"
        "practice-p2-how-do-plant-parts-help.pdf")
    p3_path = os.path.join(
        OUT_DIR,
        "plant-and-animal-parts-and-their-functions-"
        "practice-p3-how-do-animal-parts-help.pdf")
    assert _sha256(p2_path)[:8] == "8097e0ef", \
        "P2 per-page PDF changed"
    assert _sha256(p3_path)[:8] == "64056835", \
        "P3 per-page PDF changed"
    # The header title and subtitle start at x=234 and must
    # end inside the right margin (552).
    _fit(TITLE, "Helvetica-Bold", 15, 318, "header title")
    _fit(SUBTITLE, "Helvetica-Bold", 12, 318,
         "header subtitle")
    bundle = os.path.join(
        OUT_DIR,
        "plant-and-animal-parts-and-their-functions-"
        "practice-v2.pdf")
    guide = os.path.join(
        OUT_DIR,
        "plant-and-animal-parts-and-their-functions-"
        "practice-parent-guide-v2.pdf")
    _build_bundle_v2(bundle)
    build_parent_guide(guide)
    # Individual per-page PDFs for the NEW pages only,
    # split losslessly from the final v2 bundle (pypdf
    # copies each page object verbatim, so the vector text
    # and pictures are identical to the combined pack).
    # Never build these from the raster preview PNGs. The
    # P2/P3 per-page PDFs are NOT regenerated.
    bundle_pages = PdfReader(bundle).pages
    new_pages = [(1, "plant-parts-or-animal-parts"),
                 (4, "inspired-by-nature-v2"),
                 (5, "design-like-nature-v2")]
    for num, slug in new_pages:
        single = PdfWriter()
        single.add_page(bundle_pages[num - 1])
        single_path = os.path.join(
            OUT_DIR,
            "plant-and-animal-parts-and-their-functions-"
            "practice-p%d-%s.pdf" % (num, slug))
        with open(single_path, "wb") as f:
            single.write(f)
    _render_previews_v2(bundle, guide)
    for name in ["plant-and-animal-parts-and-their-functions-"
                 "practice-v2.pdf",
                 "plant-and-animal-parts-and-their-functions-"
                 "practice-parent-guide-v2.pdf",
                 "plant-and-animal-parts-and-their-functions-"
                 "practice-p1-plant-parts-or-animal-parts.pdf",
                 "plant-and-animal-parts-and-their-functions-"
                 "practice-p4-inspired-by-nature-v2.pdf",
                 "plant-and-animal-parts-and-their-functions-"
                 "practice-p5-design-like-nature-v2.pdf"]:
        path = os.path.join(OUT_DIR, name)
        print("%s %d bytes sha256 %s"
              % (name, os.path.getsize(path), _sha256(path)))
    # The unchanged files must still be byte-identical to
    # the approved hashes.
    assert _sha256(p2_path)[:8] == "8097e0ef", \
        "P2 per-page PDF changed during v2 build"
    assert _sha256(p3_path)[:8] == "64056835", \
        "P3 per-page PDF changed during v2 build"
    for name, want in (("preview-2.png", "6f3910f4"),
                       ("preview-3.png", "f610a7fa")):
        got = _sha256(os.path.join(OUT_DIR, name))[:8]
        assert got == want, "%s changed: %s" % (name, got)
    # Page counts and sizes: 5 Letter pages in the bundle,
    # 1 Letter page in the guide.
    assert len(bundle_pages) == 5, \
        "v2 bundle has %d pages" % len(bundle_pages)
    for i, page in enumerate(bundle_pages):
        w = float(page.mediabox.width)
        h = float(page.mediabox.height)
        assert (w, h) == (612.0, 792.0), \
            "v2 bundle page %d is %sx%s" % (i + 1, w, h)
    guide_pages = PdfReader(guide).pages
    assert len(guide_pages) == 1, \
        "v2 guide has %d pages" % len(guide_pages)
    w = float(guide_pages[0].mediabox.width)
    h = float(guide_pages[0].mediabox.height)
    assert (w, h) == (612.0, 792.0), \
        "v2 guide is %sx%s" % (w, h)
    # No em dash or en dash anywhere in the pack's text, no
    # standards codes on student pages or the Parent Guide,
    # no "copy" anywhere, and no "child" on the student
    # pages. (The Parent Guide is written for the adult and
    # uses "your child" in its approved headings and body,
    # as in the Sound and Vibrations Practice guide.)
    for name in ["plant-and-animal-parts-and-their-functions-"
                 "practice-v2.pdf",
                 "plant-and-animal-parts-and-their-functions-"
                 "practice-parent-guide-v2.pdf"]:
        text = " ".join(
            (p.extract_text() or "")
            for p in PdfReader(os.path.join(OUT_DIR, name)).pages)
        norm = " ".join(text.split())
        assert "\u2014" not in text, "em dash in %s" % name
        assert "\u2013" not in text, "en dash in %s" % name
        assert "Learn My Letters" not in norm, \
            "wrong brand in %s" % name
        assert "copy" not in norm.lower(), \
            "copy in %s" % name
        for code in ("PS4", "SL.1", "L.1", "RI.1", "RL.1",
                     "1-LS1", "1-LS3"):
            assert code not in norm, \
                "standards code %r in %s" % (code, name)
    bundle_text = " ".join(
        (p.extract_text() or "")
        for p in PdfReader(bundle).pages)
    bundle_norm = " ".join(bundle_text.split())
    assert "child" not in bundle_norm.lower(), \
        "child in student bundle"
    bundle_pages_text = [
        " ".join((PdfReader(bundle).pages[i].extract_text()
                  or "").split())
        for i in range(5)]
    # Page 1 (v2): the title, the direction, and both box
    # labels, verbatim.
    p1 = bundle_pages_text[0]
    for frag in [P1_V2_TITLE, P1_V2_INSTRUCTION,
                 P1_V2_BOX_LEFT, P1_V2_BOX_RIGHT]:
        assert frag in p1, "Page 1 fragment missing: %r" % frag
    # Page 2: the direction and all four questions.
    p2 = bundle_pages_text[1]
    for frag in [P2_INSTRUCTION] + \
            [q for q, _ in P2_QUESTIONS]:
        assert frag in p2, "Page 2 fragment missing: %r" % frag
    # Page 3: the direction and all four part pills.
    p3 = bundle_pages_text[2]
    for frag in [P3_INSTRUCTION] + P3_PILLS:
        assert frag in p3, "Page 3 fragment missing: %r" % frag
    # Page 4 (v2): the direction, with "learn from" wording,
    # and all four invention labels.
    p4 = bundle_pages_text[3]
    assert P4_INSTRUCTION in p4, \
        "Page 4 direction missing"
    assert "learn from" in p4, "Page 4 learn-from missing"
    for frag in P4_LABELS:
        assert frag in p4, "Page 4 label missing: %r" % frag
    # Page 5 (v2): the problem, the circle line, the draw
    # heading, and the draw line, verbatim.
    p5 = bundle_pages_text[4]
    for frag in [P5_V2_PROBLEM, P5_V2_CIRCLE, P5_V2_DRAW,
                 P5_V2_DRAW_LINE]:
        assert frag in p5, "Page 5 fragment missing: %r" % frag
    # In the Parent Guide (v2): the updated Page 1, Page 4,
    # and Page 5 entries, the lotus explanation, the Two
    # Leaves activity, and its safety.
    guide_text = " ".join(
        (p.extract_text() or "")
        for p in PdfReader(guide).pages)
    guide_norm = " ".join(guide_text.split())
    for frag in ["Scientists learned from the lotus leaf",
                 "A raincoat was not invented from a lotus leaf.",
                 "Two Leaves and Water Drops",
                 "Different leaves behave differently.",
                 "Do not pick leaves from plants you do not know.",
                 "Do not handle spines.",
                 "Plant Parts: root, stem, leaf, flower.",
                 "Animal Parts: legs, wings, fins, beak.",
                 "Burr to Velcro",
                 "The duck's webbed feet.",
                 "Name plant and animal parts, sort parts into "
                 "plant parts and animal parts",
                 "Ask: Is this a plant part or an animal part?",
                 "What helps us move through the water?",
                 "What helps a duck swim?",
                 "The labels under the inventions help your "
                 "child name each one."]:
        assert frag in guide_norm, \
            "Parent Guide fragment missing: %r" % frag
    # The "For adults" guidance lives in its own text file
    # for the future website resource page, not in the
    # Parent Guide. Confirm the guide carries its own
    # "What your child learns" paraphrase instead, and that
    # the guidance file is still the exact approved 53 words
    # (read only; the v2 run never writes it).
    assert "Talk about plant and animal parts as you go " \
        "through the day." not in guide_norm, \
        "For adults text leaked into guide"
    guidance = open(os.path.join(
        OUT_DIR, "for-adults-guidance.txt")).read().strip()
    assert guidance == ADULT_GUIDANCE, "guidance file mismatch"
    assert len(guidance.split()) == 53, \
        "guidance word count %d, expected 53" % (
            len(guidance.split()))
    print("text checks: clean")


def main_v3():
    """Build the v3 revision: Page 5 ONLY. The middle choice
    picture changes from the isolated duck-foot.jpg close-up
    to duck-v3.jpg, a whole duck with its orange webbed feet
    clearly visible. Pages 1-4, the Parent Guide, and
    for-adults-guidance.txt are never rebuilt. The v3 bundle
    is assembled by merging the EXISTING v2 per-page PDFs
    for Pages 1-4 with the new v3 Page 5. Nothing is locked,
    committed, pushed, uploaded, or published."""
    from pypdf import PdfReader, PdfWriter
    os.makedirs(OUT_DIR, exist_ok=True)
    # The new duck picture must exist. duck-foot.jpg must
    # still exist too: Page 4 uses it and is unchanged.
    for name in ["duck-v3.jpg", "duck-foot.jpg",
                 "bird-wing.jpg", "burr.jpg"]:
        p = os.path.join(IMG_DIR, name)
        assert os.path.exists(p), "missing image: %s" % p
    # The v2 files must still be the approved versions before
    # they are merged into the v3 bundle.
    v2_bundle = os.path.join(
        OUT_DIR,
        "plant-and-animal-parts-and-their-functions-"
        "practice-v2.pdf")
    assert _sha256(v2_bundle)[:8] == "0c457fec", \
        "v2 bundle changed"
    v2_pages = {
        1: ("plant-and-animal-parts-and-their-functions-"
            "practice-p1-plant-parts-or-animal-parts.pdf",
            "a99b2871"),
        2: ("plant-and-animal-parts-and-their-functions-"
            "practice-p2-how-do-plant-parts-help.pdf",
            "8097e0ef"),
        3: ("plant-and-animal-parts-and-their-functions-"
            "practice-p3-how-do-animal-parts-help.pdf",
            "64056835"),
        4: ("plant-and-animal-parts-and-their-functions-"
            "practice-p4-inspired-by-nature-v2.pdf",
            "9adecca6"),
    }
    for num, (name, want) in v2_pages.items():
        got = _sha256(os.path.join(OUT_DIR, name))[:8]
        assert got == want, "v2 P%d per-page PDF changed: %s" % (
            num, got)
    _fit(TITLE, "Helvetica-Bold", 15, 318, "header title")
    _fit(SUBTITLE, "Helvetica-Bold", 12, 318,
         "header subtitle")
    bundle = os.path.join(
        OUT_DIR,
        "plant-and-animal-parts-and-their-functions-"
        "practice-v3.pdf")
    _build_bundle_v3(bundle)
    # The new Page 5 per-page PDF, split losslessly from the
    # final v3 bundle (pypdf copies the page object
    # verbatim). Never build it from the raster preview PNG.
    bundle_pages = PdfReader(bundle).pages
    single = PdfWriter()
    single.add_page(bundle_pages[4])
    single_path = os.path.join(
        OUT_DIR,
        "plant-and-animal-parts-and-their-functions-"
        "practice-p5-design-like-nature-v3.pdf")
    with open(single_path, "wb") as f:
        single.write(f)
    _render_preview_5_v3(bundle)
    for name in ["plant-and-animal-parts-and-their-functions-"
                 "practice-v3.pdf",
                 "plant-and-animal-parts-and-their-functions-"
                 "practice-p5-design-like-nature-v3.pdf"]:
        path = os.path.join(OUT_DIR, name)
        print("%s %d bytes sha256 %s"
              % (name, os.path.getsize(path), _sha256(path)))
    # The v2 files must still be byte-identical to the
    # approved hashes after the v3 build.
    assert _sha256(v2_bundle)[:8] == "0c457fec", \
        "v2 bundle changed during v3 build"
    for num, (name, want) in v2_pages.items():
        got = _sha256(os.path.join(OUT_DIR, name))[:8]
        assert got == want, "v2 P%d changed during v3 build" % num
    for name, want in (("preview-1-v2.png", "a9503616"),
                       ("preview-2.png", "6f3910f4"),
                       ("preview-3.png", "f610a7fa"),
                       ("preview-4-v2.png", "cc115815"),
                       ("preview-5-v2.png", "35146054"),
                       ("preview-guide-v2.png", "fd57399f"),
                       ("plant-and-animal-parts-and-their-"
                        "functions-practice-parent-guide-v2.pdf",
                        "26cea227")):
        got = _sha256(os.path.join(OUT_DIR, name))[:8]
        assert got == want, "%s changed: %s" % (name, got)
    # Page counts and sizes: 5 Letter pages in the v3 bundle.
    assert len(bundle_pages) == 5, \
        "v3 bundle has %d pages" % len(bundle_pages)
    for i, page in enumerate(bundle_pages):
        w = float(page.mediabox.width)
        h = float(page.mediabox.height)
        assert (w, h) == (612.0, 792.0), \
            "v3 bundle page %d is %sx%s" % (i + 1, w, h)
    # No em dash or en dash anywhere, no standards codes, no
    # "copy" anywhere, and no "child" on the student pages.
    bundle_text = " ".join(
        (p.extract_text() or "")
        for p in PdfReader(bundle).pages)
    bundle_norm = " ".join(bundle_text.split())
    assert "\u2014" not in bundle_text, "em dash in v3 bundle"
    assert "\u2013" not in bundle_text, "en dash in v3 bundle"
    assert "Learn My Letters" not in bundle_norm, \
        "wrong brand in v3 bundle"
    assert "copy" not in bundle_norm.lower(), \
        "copy in v3 bundle"
    assert "child" not in bundle_norm.lower(), \
        "child in student bundle"
    for code in ("PS4", "SL.1", "L.1", "RI.1", "RL.1",
                 "1-LS1", "1-LS3"):
        assert code not in bundle_norm, \
            "standards code %r in v3 bundle" % code
    # Page 5 (v3): the problem, the circle line, the draw
    # heading, and the draw line, verbatim. Only the middle
    # picture changed.
    p5 = " ".join((PdfReader(bundle).pages[4].extract_text()
                   or "").split())
    for frag in [P5_V2_PROBLEM, P5_V2_CIRCLE, P5_V2_DRAW,
                 P5_V2_DRAW_LINE]:
        assert frag in p5, "Page 5 fragment missing: %r" % frag
    print("text checks: clean")


def main():
    """Run the v3 revision (Page 5 picture only)."""
    main_v3()


if __name__ == "__main__":
    main()
