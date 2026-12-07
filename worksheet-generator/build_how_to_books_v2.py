#!/usr/bin/env python3
"""Grade 1 Writing -- How-To Books: Writing the Steps, v2
(Learning Made Simple).

v2 adds the All About fact-writing pair (approved Grade 1 Literacy
Revision Plan, Fix 1, 2026-12-05). Six student pages plus a revised
Parent Guide. Pages 1-4 are carried over BYTE-IDENTICAL from the
approved v1 finals (pages-v3); they are never rebuilt. Only Page 5,
Page 6, and the Parent Guide are built here.

Internal planning standards: W.1.2 (informative writing: name a
topic, supply facts, close the piece) and W.1.8 (recall information
from experience to answer a question). Standards codes are planning
only and never appear on the child pages or the Parent Guide. No
printable answer key: this is an open-ended writing pack.

Pages:
  P1: Pick Your How-To (v1, carried over byte-identical).
  P2: Draw the Steps (v1, carried over byte-identical).
  P3: Write the Steps (v1, carried over byte-identical).
  P4: Close It and Check It (v1, carried over byte-identical).
  P5: All About a Topic -- pick a topic, write three true facts.
      No step numbers, no time words, no order: the facts are
      independent, which is what makes this different from
      how-to writing.
  P6: Draw It and Check It -- draw the topic, close with a
      favorite fact, tick a three-item checklist.
  Parent Guide: v1 guide content plus a new All About section
      (how to help on Pages 5 and 6, and the checklist answers).
      v1 had no Parent Guide PDF; the v1 guide content comes
      from the approved resource-page notes and the live
      "For adults" guidance.

Canonical header/footer: build_phonics_az (draw_header/draw_footer,
verbatim draw_logo). Handwriting lines: build_first_writing.
Title uses size 20 (measured: 316.7pt, fits the 318pt title area).

Run with the repo venv:
  ../.venv/bin/python build_how_to_books_v2.py
Build only, for review. No lock, handoff, integration, or publish.
v1 bundle SHA-256: 7b644223e2af04850e1c0b036eff80a84714f27ccc444daa5cb7b598a6d1214b

2026-12-05 corrections (her review of the v2 pages): Pages 5-6
header title is "All About Writing: Sharing Facts" (not the
how-to title); Page 6 closing line gets a two-row handwriting
guide so the child can finish "My favorite fact is"; the final
checklist item reads "Did I write a closing sentence?". Pages
1-4 are untouched by these corrections.
"""
import hashlib
import os
import shutil

from reportlab.lib.colors import HexColor
from reportlab.lib.pagesizes import LETTER
from reportlab.lib.utils import ImageReader
from reportlab.pdfbase.pdfmetrics import stringWidth
from reportlab.pdfgen import canvas

from build_first_writing import _handwriting_lines  # noqa: E402
from build_phonics_az import (  # noqa: E402
    INK, NAVY, PAGE_HEIGHT, PAGE_WIDTH, TEAL,
    draw_footer, draw_header, draw_logo,
)

PACK_TITLE = "How-To Books: Writing the Steps"
# Pages 5-6 carry their own header title so the informational
# writing is clearly distinguished from how-to writing
# (2026-12-05 correction). 307.8pt at size 20, fits the 318pt
# title area. Subtitles stay "All About a Topic" / "Draw It and
# Check It".
ALL_ABOUT_TITLE = "All About Writing: Sharing Facts"
GRAY = HexColor("#37474F")
GUIDE = HexColor("#7FA3B5")
CORAL = HexColor("#E86A6A")
GOLD = HexColor("#F4B63E")
TEAL_DARK = HexColor("#14707A")
PANEL = HexColor("#F4F9F9")
PANEL_BORDER = HexColor("#D9E7E7")
FRAME_BORDER = HexColor("#BFD9D9")
TIP_FILL = HexColor("#FFF8E1")
TIP_BORDER = HexColor("#F0D9A0")

# Step colours shared by Pages 2 and 3 so the drawing frames and
# the writing sections match: (word, fill, number-text colour).
STEP_COLORS = [
    ("First", TEAL, HexColor("#FFFFFF")),
    ("Next", GOLD, NAVY),
    ("Then", NAVY, HexColor("#FFFFFF")),
    ("Last", CORAL, HexColor("#FFFFFF")),
]

ASSETS_DIR = os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "assets", "how-to-books")
OUT_DIR = os.path.expanduser("~/workspace/your_files/how-to-books-v2")
V1_PAGES_DIR = os.path.expanduser(
    "~/workspace/your_files/how-to-books/pages-v3")


def _image_frame(pdf, path, x0, y0, w, h):
    """Draw an image inside a rounded-rectangle frame, center-cropped."""
    p = pdf.beginPath()
    p.roundRect(x0, y0, w, h, 10)
    pdf.saveState()
    pdf.clipPath(p, stroke=0, fill=0)
    iw, ih = ImageReader(path).getSize()
    scale = max(w / iw, h / ih)
    sw = iw * scale
    sh = ih * scale
    pdf.drawImage(ImageReader(path), x0 + (w - sw) / 2,
                  y0 + (h - sh) / 2, sw, sh, mask="auto")
    pdf.restoreState()
    pdf.setStrokeColor(FRAME_BORDER)
    pdf.setLineWidth(1.2)
    pdf.roundRect(x0, y0, w, h, 10, stroke=1, fill=0)


def _single_line(pdf, x, y, width):
    """One simple, spacious writing line: a single solid baseline
    with no top or midline guide. Used for short phrases (a topic
    name, a book title) where a full handwriting guide would add
    clutter. Returns y.
    """
    pdf.setStrokeColor(GUIDE)
    pdf.setLineWidth(1.4)
    pdf.line(x, y, x + width, y)
    return y


def _spacious_lines(pdf, x, y_top, width, rows=1, row_h=36, gap=14):
    """Handwriting guide rows with generous height and spacing.
    Each row: solid top, dashed midline, solid baseline. row_h is
    the top-to-baseline height; gap is the space between one row's
    baseline and the next row's top. Returns the baseline y of the
    last row. Taller than the shared 30pt guide so first-grade
    letter formation has comfortable room.
    """
    last_baseline = y_top - row_h
    for i in range(rows):
        top = y_top - i * (row_h + gap)
        pdf.setStrokeColor(GUIDE)
        pdf.setLineWidth(1)
        pdf.setDash()
        pdf.line(x, top, x + width, top)
        pdf.setDash(4, 3)
        pdf.line(x, top - row_h / 2, x + width, top - row_h / 2)
        pdf.setDash()
        pdf.setLineWidth(1.4)
        pdf.line(x, top - row_h, x + width, top - row_h)
        last_baseline = top - row_h
    return last_baseline


def _instruction(pdf, text):
    pdf.setFillColor(NAVY)
    pdf.setFont("Helvetica-Bold", 15)
    pdf.drawCentredString(PAGE_WIDTH / 2, 642, text)


# ---------------------------------------------------------------------------
# Page 1 -- Pick Your How-To
# ---------------------------------------------------------------------------
CHOICES = [
    ("howto-wash-hands.jpg", "Wash", "Hands"),
    ("howto-make-sandwich.jpg", "Make a", "Sandwich"),
    ("howto-plant-seed.jpg", "Plant a", "Seed"),
    ("howto-brush-teeth.jpg", "Brush", "Teeth"),
]


def _pick_how_to(pdf):
    _instruction(pdf, "Circle a picture OR write your own how-to idea.")
    # 2x2 choice cards, each 258 x 122.
    for i, (img, line1, line2) in enumerate(CHOICES):
        col, row = i % 2, i // 2
        x0 = 40 + col * 274
        y0 = 506 - row * 134
        pdf.setFillColor(HexColor("#FFFFFF"))
        pdf.setStrokeColor(FRAME_BORDER)
        pdf.setLineWidth(1.4)
        pdf.roundRect(x0, y0, 258, 122, 12, stroke=1, fill=1)
        _image_frame(pdf, os.path.join(ASSETS_DIR, img),
                     x0 + 10, y0 + 11, 108, 100)
        # Empty circle to colour in for the chosen how-to.
        pdf.setStrokeColor(NAVY)
        pdf.setLineWidth(1.5)
        pdf.circle(x0 + 230, y0 + 96, 12, stroke=1, fill=0)
        pdf.setFillColor(NAVY)
        pdf.setFont("Helvetica-Bold", 14)
        pdf.drawString(x0 + 126, y0 + 68, line1)
        pdf.drawString(x0 + 126, y0 + 46, line2)
    # My own idea: one simple, spacious writing line for a short
    # topic name.
    pdf.setFillColor(TEAL)
    pdf.setFont("Helvetica-Bold", 12)
    pdf.drawString(40, 352, "My own idea:")
    _single_line(pdf, 140, 324, 432)
    # My book title: "How to" at the start of a single clear
    # handwriting line, writing space continuing to its right.
    # No extra guides above it.
    pdf.setFillColor(TEAL)
    pdf.setFont("Helvetica-Bold", 12)
    pdf.drawString(40, 296, "My book title:")
    _single_line(pdf, 40, 268, 532)
    pdf.setFillColor(NAVY)
    pdf.setFont("Helvetica-Bold", 13)
    pdf.drawString(40, 268, "How to")
    # Bottom band: what I need (left) and draw the finished result (right).
    pdf.setFillColor(TEAL)
    pdf.setFont("Helvetica-Bold", 12)
    pdf.drawString(40, 236, "What do I need?")
    _spacious_lines(pdf, 40, 224, 240, rows=3, gap=20)
    pdf.setFillColor(TEAL)
    pdf.setFont("Helvetica-Bold", 12)
    pdf.drawString(300, 236, "Draw what it looks like")
    pdf.drawString(300, 220, "when you are done.")
    pdf.setStrokeColor(FRAME_BORDER)
    pdf.setLineWidth(1.4)
    pdf.roundRect(300, 76, 272, 132, 12, stroke=1, fill=0)


def build_p1_page(path):
    pdf = canvas.Canvas(path, pagesize=(PAGE_WIDTH, PAGE_HEIGHT))
    draw_header(pdf, PACK_TITLE, "Pick Your How-To", title_size=20)
    _pick_how_to(pdf)
    draw_footer(pdf)
    pdf.showPage()
    pdf.save()


# ---------------------------------------------------------------------------
# Page 2 -- Order the Steps
# ---------------------------------------------------------------------------
def _order_steps(pdf):
    _instruction(pdf, "Draw your four steps in order.")
    # 2x2 drawing frames, each 258 x 276, generous drawing space.
    for i, (word, color, text_color) in enumerate(STEP_COLORS):
        col, row = i % 2, i // 2
        x0 = 40 + col * 274
        y0 = 352 - row * 288
        pdf.setFillColor(HexColor("#FFFFFF"))
        pdf.setStrokeColor(FRAME_BORDER)
        pdf.setLineWidth(1.4)
        pdf.roundRect(x0, y0, 258, 276, 12, stroke=1, fill=1)
        # Number circle and temporal word at the top of the frame.
        pdf.setFillColor(color)
        pdf.circle(x0 + 30, y0 + 246, 17, stroke=0, fill=1)
        pdf.setFillColor(text_color)
        pdf.setFont("Helvetica-Bold", 18)
        pdf.drawCentredString(x0 + 30, y0 + 240, str(i + 1))
        pdf.setFillColor(NAVY)
        pdf.setFont("Helvetica-Bold", 17)
        pdf.drawString(x0 + 54, y0 + 240, word)


def build_p2_page(path):
    pdf = canvas.Canvas(path, pagesize=(PAGE_WIDTH, PAGE_HEIGHT))
    draw_header(pdf, PACK_TITLE, "Order the Steps", title_size=20)
    _order_steps(pdf)
    draw_footer(pdf)
    pdf.showPage()
    pdf.save()


# ---------------------------------------------------------------------------
# Page 3 -- Write the Steps
# ---------------------------------------------------------------------------
def _write_steps(pdf):
    _instruction(pdf, "Write each step. Use the time words.")
    # Four full-width panels, each 532 x 126, one consistent,
    # spacious handwriting area per step. Steps 1-2 carry a light
    # sentence starter aligned naturally on the row baseline;
    # Steps 3-4 are open lines.
    for i, (word, color, text_color) in enumerate(STEP_COLORS):
        y0 = 502 - i * 144
        pdf.setFillColor(PANEL)
        pdf.setStrokeColor(PANEL_BORDER)
        pdf.setLineWidth(1)
        pdf.roundRect(40, y0, 532, 126, 12, stroke=1, fill=1)
        pdf.setFillColor(color)
        pdf.circle(72, y0 + 98, 15, stroke=0, fill=1)
        pdf.setFillColor(text_color)
        pdf.setFont("Helvetica-Bold", 15)
        pdf.drawCentredString(72, y0 + 93, str(i + 1))
        pdf.setFillColor(NAVY)
        pdf.setFont("Helvetica-Bold", 16)
        pdf.drawString(96, y0 + 92, word)
        _spacious_lines(pdf, 56, y0 + 60, 500, rows=1, row_h=36)
        if i < 2:
            pdf.setFillColor(NAVY)
            pdf.setFont("Helvetica-Bold", 13)
            pdf.drawString(56, y0 + 24, word + ", ")


def build_p3_page(path):
    pdf = canvas.Canvas(path, pagesize=(PAGE_WIDTH, PAGE_HEIGHT))
    draw_header(pdf, PACK_TITLE, "Write the Steps", title_size=20)
    _write_steps(pdf)
    draw_footer(pdf)
    pdf.showPage()
    pdf.save()


# ---------------------------------------------------------------------------
# Page 4 -- Close It and Check It
# ---------------------------------------------------------------------------
def _lightbulb(pdf, cx, cy, r):
    """Small vector lightbulb for the Helpful Tip panel."""
    pdf.setFillColor(GOLD)
    pdf.setStrokeColor(NAVY)
    pdf.setLineWidth(1.2)
    pdf.circle(cx, cy + 4, r, stroke=1, fill=1)
    pdf.setFillColor(NAVY)
    pdf.roundRect(cx - 6, cy - r - 2, 12, 7, 2, stroke=0, fill=1)
    pdf.setStrokeColor(NAVY)
    pdf.setLineWidth(1.2)
    pdf.line(cx - 4, cy - r - 5, cx + 4, cy - r - 5)


CHECKS = [
    "Did I name my how-to?",
    "Are my steps in order?",
    "Did I include a true fact or helpful tip?",
    "Did I close my book?",
]


def _close_check(pdf):
    _instruction(pdf, "Finish your book. Then check it.")
    # Closing line: "Now you can" starter on a single clear line.
    pdf.setFillColor(TEAL)
    pdf.setFont("Helvetica-Bold", 12)
    pdf.drawString(40, 614, "My closing line:")
    _single_line(pdf, 40, 586, 532)
    pdf.setFillColor(NAVY)
    pdf.setFont("Helvetica-Bold", 13)
    pdf.drawString(40, 586, "Now you can")
    # My Helpful Tip panel.
    pdf.setFillColor(TIP_FILL)
    pdf.setStrokeColor(TIP_BORDER)
    pdf.setLineWidth(1.2)
    pdf.roundRect(40, 380, 532, 180, 12, stroke=1, fill=1)
    _lightbulb(pdf, 66, 528, 13)
    pdf.setFillColor(NAVY)
    pdf.setFont("Helvetica-Bold", 14)
    pdf.drawString(88, 532, "My Helpful Tip")
    pdf.setFillColor(GRAY)
    pdf.setFont("Helvetica", 11)
    pdf.drawString(88, 514, "Write one tip that helps someone do your how-to.")
    _spacious_lines(pdf, 56, 492, 500, rows=2, row_h=36, gap=20)
    # Checklist panel.
    pdf.setFillColor(PANEL)
    pdf.setStrokeColor(PANEL_BORDER)
    pdf.setLineWidth(1)
    pdf.roundRect(40, 140, 532, 220, 12, stroke=1, fill=1)
    pdf.setFillColor(TEAL)
    pdf.setFont("Helvetica-Bold", 11)
    pdf.drawString(58, 340, "CHECKLIST")
    pdf.setFillColor(GRAY)
    pdf.setFont("Helvetica", 10.5)
    pdf.drawString(150, 340, "Tick each box when it is true.")
    for i, text in enumerate(CHECKS):
        y = 316 - i * 48
        pdf.setStrokeColor(NAVY)
        pdf.setLineWidth(1.4)
        pdf.roundRect(58, y, 18, 18, 3, stroke=1, fill=0)
        pdf.setFillColor(NAVY)
        pdf.setFont("Helvetica", 13)
        pdf.drawString(88, y + 4, text)
    pdf.setFillColor(NAVY)
    pdf.setFont("Helvetica-Bold", 13)
    pdf.drawCentredString(
        PAGE_WIDTH / 2, 104,
        "You wrote a real how-to book. Great work!")


def build_p4_page(path):
    pdf = canvas.Canvas(path, pagesize=(PAGE_WIDTH, PAGE_HEIGHT))
    draw_header(pdf, PACK_TITLE, "Close It and Check It", title_size=20)
    _close_check(pdf)
    draw_footer(pdf)
    pdf.showPage()
    pdf.save()


# ---------------------------------------------------------------------------
# Page 5 -- All About a Topic (NEW in v2)
# ---------------------------------------------------------------------------
def _all_about_topic(pdf):
    _instruction(pdf, "Pick a topic. Write three true facts about it.")
    # My topic is: one simple, spacious writing line for a short
    # topic name.
    pdf.setFillColor(TEAL)
    pdf.setFont("Helvetica-Bold", 12)
    pdf.drawString(40, 614, "My topic is:")
    _single_line(pdf, 140, 586, 432)
    # Three fact panels, each 532 x 148. All three use the same
    # teal number circle: the facts have no order, so no step
    # colours and no time words appear anywhere on this page.
    for i in range(3):
        y0 = 408 - i * 160
        pdf.setFillColor(PANEL)
        pdf.setStrokeColor(PANEL_BORDER)
        pdf.setLineWidth(1)
        pdf.roundRect(40, y0, 532, 148, 12, stroke=1, fill=1)
        pdf.setFillColor(TEAL)
        pdf.circle(72, y0 + 120, 15, stroke=0, fill=1)
        pdf.setFillColor(HexColor("#FFFFFF"))
        pdf.setFont("Helvetica-Bold", 15)
        pdf.drawCentredString(72, y0 + 115, str(i + 1))
        pdf.setFillColor(NAVY)
        pdf.setFont("Helvetica-Bold", 16)
        pdf.drawString(96, y0 + 114, "Fact %d" % (i + 1))
        _spacious_lines(pdf, 56, y0 + 100, 500, rows=2,
                        row_h=36, gap=14)


def build_p5_page(path):
    pdf = canvas.Canvas(path, pagesize=(PAGE_WIDTH, PAGE_HEIGHT))
    draw_header(pdf, ALL_ABOUT_TITLE, "All About a Topic", title_size=20)
    _all_about_topic(pdf)
    draw_footer(pdf)
    pdf.showPage()
    pdf.save()


# ---------------------------------------------------------------------------
# Page 6 -- Draw It and Check It (NEW in v2)
# ---------------------------------------------------------------------------
CHECKS_P6 = [
    "Did I name my topic?",
    "Did I write three true facts?",
    "Did I write a closing sentence?",
]


def _draw_check(pdf):
    _instruction(pdf, "Draw your topic. Then check your facts.")
    # Drawing box, labeled above it. 532 x 200: shrunk 40pt from
    # the first v2 build so the closing line below gets a proper
    # two-row writing area (2026-12-05 correction). Top stays
    # at 600, so the gap under the label is unchanged.
    pdf.setFillColor(TEAL)
    pdf.setFont("Helvetica-Bold", 12)
    pdf.drawString(40, 614, "Draw your topic here.")
    pdf.setFillColor(HexColor("#FFFFFF"))
    pdf.setStrokeColor(FRAME_BORDER)
    pdf.setLineWidth(1.4)
    pdf.roundRect(40, 400, 532, 200, 12, stroke=1, fill=1)
    # Closing line: "My favorite fact is" starter on the first
    # row of a two-row handwriting guide, so a Grade 1 child
    # has room to finish the sentence in their own words.
    # Same _spacious_lines style as the fact panels on Page 5.
    pdf.setFillColor(TEAL)
    pdf.setFont("Helvetica-Bold", 12)
    pdf.drawString(40, 372, "My closing line:")
    _spacious_lines(pdf, 40, 358, 532, rows=2, row_h=36, gap=14)
    pdf.setFillColor(NAVY)
    pdf.setFont("Helvetica-Bold", 13)
    pdf.drawString(40, 322, "My favorite fact is")
    # Checklist panel. 148 tall with 40pt row spacing (was 156
    # tall, 44pt spacing): the 8pt saved helps fit the extra
    # writing row above without moving the closing line.
    pdf.setFillColor(PANEL)
    pdf.setStrokeColor(PANEL_BORDER)
    pdf.setLineWidth(1)
    pdf.roundRect(40, 112, 532, 148, 12, stroke=1, fill=1)
    pdf.setFillColor(TEAL)
    pdf.setFont("Helvetica-Bold", 11)
    pdf.drawString(58, 240, "CHECKLIST")
    pdf.setFillColor(GRAY)
    pdf.setFont("Helvetica", 10.5)
    pdf.drawString(150, 240, "Tick each box when it is true.")
    for i, text in enumerate(CHECKS_P6):
        y = 216 - i * 40
        pdf.setStrokeColor(NAVY)
        pdf.setLineWidth(1.4)
        pdf.roundRect(58, y, 18, 18, 3, stroke=1, fill=0)
        pdf.setFillColor(NAVY)
        pdf.setFont("Helvetica", 13)
        pdf.drawString(88, y + 4, text)
    pdf.setFillColor(NAVY)
    pdf.setFont("Helvetica-Bold", 13)
    pdf.drawCentredString(
        PAGE_WIDTH / 2, 96,
        "You wrote a real All About page. Great work!")


def build_p6_page(path):
    pdf = canvas.Canvas(path, pagesize=(PAGE_WIDTH, PAGE_HEIGHT))
    draw_header(pdf, ALL_ABOUT_TITLE, "Draw It and Check It", title_size=20)
    _draw_check(pdf)
    draw_footer(pdf)
    pdf.showPage()
    pdf.save()


# ---------------------------------------------------------------------------
# Parent Guide (NEW in v2; v1 had no Parent Guide PDF)
# ---------------------------------------------------------------------------
def _guide_header(pdf):
    """The brand header for the Parent Guide, without the
    Name and Date fields (this page is for the adult, not
    the child). Uses the short pack title so it fits."""
    pdf.setFillColor(TEAL)
    pdf.rect(0, PAGE_HEIGHT - 14, PAGE_WIDTH, 14, stroke=0, fill=1)
    draw_logo(pdf, 60, PAGE_HEIGHT - 86)
    pdf.setStrokeColor(TEAL)
    pdf.setLineWidth(1)
    pdf.line(218, PAGE_HEIGHT - 88, 218, PAGE_HEIGHT - 48)
    pdf.setFillColor(TEAL)
    pdf.setFont("Helvetica-Bold", 22)
    pdf.drawString(234, PAGE_HEIGHT - 68, "How-To Books")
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


def _guide_text(pdf, x, y, text, font="Helvetica", size=12,
                max_w=500, leading=15):
    """Draw a wrapped paragraph. Returns the y below it."""
    for line in _wrap_lines(text, font, size, max_w):
        pdf.setFont(font, size)
        pdf.drawString(x, y, line)
        y -= leading
    return y


GUIDE_TITLE = "How to Use This Pack"
GUIDE_INTRO = ("This pack helps a child write a short how-to book "
               "about something they know how to do, using one "
               "topic all the way through. Let the child pick the "
               "topic. A familiar how-to works best: washing hands, "
               "making a sandwich, planting a seed, or brushing "
               "teeth, or their own idea. One page a day works well.")
GUIDE_SECTIONS = [
    ("How to help", [
        "Page 1: circle a picture or write your own idea, then "
        "name the book and draw what it looks like when done.",
        "Page 2: draw the four steps in order, one picture in "
        "each frame.",
        "Page 3: write one sentence for each step, using First, "
        "Next, Then, and Last.",
        "Page 4: write a closing line and one helpful tip, then "
        "tick the checklist.",
    ]),
    ("All About pages", [
        "Page 5: help your child pick a topic they know well, "
        "like a pet, a sport, or the seasons. Each fact is one "
        "true thing about the topic. The facts do not need an "
        "order, and no time words are used.",
        "Page 6: the drawing shows the topic. The closing line "
        "starts with My favorite fact is. The checklist is done "
        "when your child can say yes to all three: named the "
        "topic, wrote three true facts, wrote a closing sentence.",
    ]),
    ("For adults", [
        "Let your child pick one how-to they know well, like "
        "washing hands, making a sandwich, planting a seed, or "
        "brushing teeth. Help them name the steps in order and "
        "write each with a time word, then add one true fact or "
        "helpful tip. If your child cannot think of a how-to, "
        "offer two familiar ones and let them choose.",
    ]),
    ("What your child learns", [
        "A how-to names a topic, gives steps in order with time "
        "words, and closes the book. An All About page names a "
        "topic, gives true facts, and closes with a favorite "
        "fact. The facts have no order, which is different from "
        "how-to steps.",
    ]),
    ("Answers", [
        ("Page 1 to Page 4", "Your child's own how-to, steps, "
                              "tip, and checklist."),
        ("Page 5", "Three true facts of their own about the "
                   "topic they picked."),
        ("Page 6", "A drawing of the topic, a favorite fact, "
                   "and three yes ticks."),
    ]),
]


def build_parent_guide(path):
    pdf = canvas.Canvas(path, pagesize=(PAGE_WIDTH, PAGE_HEIGHT))
    _guide_header(pdf)
    pdf.setFillColor(NAVY)
    pdf.setFont("Helvetica-Bold", 16)
    pdf.drawCentredString(PAGE_WIDTH / 2, 656, GUIDE_TITLE)
    intro_lines = _wrap_lines(GUIDE_INTRO, "Helvetica", 12, 500)
    panel_h = len(intro_lines) * 15 + 24
    panel_y0 = 640 - panel_h
    pdf.setFillColor(PANEL)
    pdf.setStrokeColor(PANEL_BORDER)
    pdf.setLineWidth(1)
    pdf.roundRect(40, panel_y0, 532, panel_h, 14, stroke=1, fill=1)
    pdf.setFillColor(NAVY)
    _guide_text(pdf, 56, 640 - 18, GUIDE_INTRO, size=12,
                max_w=500, leading=15)
    # First heading sits below the intro panel, never on it.
    y = panel_y0 - 12
    for heading, items in GUIDE_SECTIONS:
        pdf.setFillColor(TEAL)
        pdf.setFont("Helvetica-Bold", 13)
        pdf.drawString(40, y, heading)
        y -= 17
        pdf.setFillColor(NAVY)
        if heading == "Answers":
            for label, text in items:
                pdf.setFont("Helvetica-Bold", 12)
                pdf.drawString(56, y, label + ":")
                lw = stringWidth(label + ": ", "Helvetica-Bold", 12)
                y = _guide_text(pdf, 56 + lw, y, text, size=12,
                                max_w=500 - lw, leading=15)
                y -= 2
        else:
            for para in items:
                y = _guide_text(pdf, 56, y, para, size=12,
                                max_w=500, leading=15)
                y -= 1
        y -= 10
    assert y > 70, "Parent Guide overflowed: y=%s" % y
    pdf.setFillColor(GRAY)
    pdf.setFont("Helvetica", 10)
    pdf.drawCentredString(
        PAGE_WIDTH / 2, 58,
        "Grade 1 Reading: How-To Books. "
        "For parents, not for the child.")
    draw_footer(pdf)
    pdf.showPage()
    pdf.save()


def _sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


# ---------------------------------------------------------------------------
# Driver (v2 pack)
# ---------------------------------------------------------------------------
def main():
    pages_dir = os.path.join(OUT_DIR, "pages")
    previews_dir = os.path.join(OUT_DIR, "previews")
    os.makedirs(pages_dir, exist_ok=True)
    os.makedirs(previews_dir, exist_ok=True)
    # Pages 1-4: carried over BYTE-IDENTICAL from the approved
    # v1 finals. Never rebuilt.
    page_pdfs = []
    for i in range(1, 5):
        src = os.path.join(
            V1_PAGES_DIR, "how-to-books-page-%02d.pdf" % i)
        dst = os.path.join(
            pages_dir, "how-to-books-v2-page-%02d.pdf" % i)
        shutil.copyfile(src, dst)
        assert _sha256(src) == _sha256(dst), "copy mismatch page %d" % i
        page_pdfs.append(dst)
        print("carried over page %d (byte-identical to v1)" % i)
    # Pages 5 and 6: built fresh.
    for i, builder in ((5, build_p5_page), (6, build_p6_page)):
        p = os.path.join(
            pages_dir, "how-to-books-v2-page-%02d.pdf" % i)
        builder(p)
        page_pdfs.append(p)
        print("built page %d" % i)
    # Parent Guide: built fresh.
    guide = os.path.join(OUT_DIR, "how-to-books-v2-parent-guide.pdf")
    build_parent_guide(guide)
    print("built Parent Guide")
    # Bundle: 6 student pages, lossless pypdf merge.
    from pypdf import PdfReader, PdfWriter
    writer = PdfWriter()
    for p in page_pdfs:
        for page in PdfReader(p).pages:
            writer.add_page(page)
    bundle = os.path.join(OUT_DIR, "how-to-books-v2.pdf")
    with open(bundle, "wb") as f:
        writer.write(f)
    assert len(PdfReader(bundle).pages) == 6
    print("bundle: %s (6 pages)" % bundle)
    print("bundle sha256: %s" % _sha256(bundle))
    for p in page_pdfs + [guide]:
        print("%s  %s" % (_sha256(p)[:8], os.path.basename(p)))


if __name__ == "__main__":
    main()
