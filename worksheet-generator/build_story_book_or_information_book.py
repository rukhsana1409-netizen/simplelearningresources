#!/usr/bin/env python3
"""Grade 1 Reading - Story Book or Information Book? (RL.1.5).

Plan approved by her 2026-11-25 with her refinements. Four student
pages plus a separate 1-page Parent Guide. This pack is the ONLY
pack that sorts books by story or information. It must not become
retelling, sequencing, narrator work (R19), text-features work
(R15), or a two-information-book comparison (R20). Every answer
must be visible from the cover, the line, or the picture; no
inference beyond the page.

Story books: Theo and the Lost Mitten (realistic), Sam and the
Talking Fish, Luna's Magic Umbrella, The Day the Cat Danced.
Information books: All About Bees, How Apples Grow, Animals in
Winter, All About the Moon. The story set mixes one realistic
story with three clearly made-up ones, so the child does not
learn the wrong rule that story means magic.

P1 Meet the Two Kinds: the teach box is her verbatim wording.
Two large covers, draw a line from each book to its kind. The
kind pills sit below the covers on the opposite side, so the
lines cross and the answer is not given away by position.
P2 Sort the Books: six covers in two rows of three, interleaved
so no row or column is all one kind. Two radio rows under each
cover. Then a word-bank exercise: two sentence finishes and two
picture-supported bank items (characters and events; facts about
a topic). The child draws a line from each bank item to its
sentence.
P3 Which Book Is It From? Four lines, verbatim, with a small
picture that supports comprehension WITHOUT giving away the
answer: no speech bubble on the fish, Luna standing with her
umbrella on a rooftop (not flying), bees at a hive, apples on
a tree. The decision rests on the WORDS.
P4 Which Book Would You Pick? Three questions, two cover
thumbnails each, the correct side varies (right, left, right).
Self-check at the bottom.

Parent Guide: How to Use, how-to-help one line per page, what
your child learns, answers for all four pages, four practical
tips, difficulty support (point, speak, or dictate; P3 read
the lines aloud; P4 talk through what the child wants first),
extension with two real books at home or the library.

"For adults" guidance (60 words, website metadata only, never
printed in the guide):
"Some books tell stories and some teach facts. Help your child
ask: does it tell about characters and what happens to them, or
teach facts about a topic? Stories can be real-life or
make-believe. Point to the characters in a story book and the
real things in an information book. Then let your child sort a
book of their own."

Shared design code (logo, header, footer) is imported verbatim
from build_phonics_az.py. Do not fork it here. Do not merge
this builder to main or deploy. The review PDF is for her
one visual review only.

PROCESS CATCH from Resource 20 (do not repeat it): the
R20 builder did NOT regenerate preview PNGs, so a preview
was stale after a guide-only rebuild. This builder
regenerates all five preview PNGs from the final bundle
and guide with pdftoppm at 300 dpi, and main() asserts
every preview file exists before reporting.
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

TITLE = "Story Book or Information Book?"
SUBTITLE = "Grade 1 Reading | Story Book or Information Book?"

ADULT_GREY = HexColor("#37474F")
PANEL_FILL = HexColor("#F4F9F9")
PANEL_STROKE = HexColor("#D9E7E7")
BOX_STROKE = HexColor("#7FA3B5")
LIGHT_TEAL = HexColor("#E3F2F2")
GOLD = HexColor("#F4B63E")
CORAL = HexColor("#E86A6A")

OUT_DIR = os.path.join(os.path.expanduser("~"), "workspace", "your_files",
                       "story-book-or-information-book")
IMG_DIR = OUT_DIR  # watercolor illustration JPEGs live beside the PDFs

TEACH_BOX_LINES = [
    "Story books tell about characters and what happens to them.",
    "Stories can be real-life or make-believe.",
    "Information books teach us facts about real things.",
]

P3_LINES = [
    "The fish said, 'Come and play with me!'",
    "Bees live in a hive. Bees make honey.",
    "Luna held her umbrella, and up she flew!",
    "Apples grow on trees. Apples are red, green, or yellow.",
]

P4_QUESTIONS = [
    "You want to learn how bees make honey. Which book do you pick?",
    "You want a funny story about a cat. Which book do you pick?",
    "You want to learn about the moon. Which book do you pick?",
]

SELF_CHECK = ("Did I pick a story book for a story, and an information "
              "book to learn facts?")

ADULT_GUIDANCE = ("Some books tell stories and some teach facts. Help "
                  "your child ask: does it tell about characters and "
                  "what happens to them, or teach facts about a topic? "
                  "Stories can be real-life or make-believe. Point to "
                  "the characters in a story book and the real things "
                  "in an information book. Then let your child sort a "
                  "book of their own.")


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


def _adult_line(pdf, text, y=74):
    """Centred adult line at y (74 by default). Splits into
    two lines if the text would run past the page edges."""
    pdf.setFillColor(ADULT_GREY)
    pdf.setFont("Helvetica-Bold", 10.5)
    if stringWidth(text, "Helvetica-Bold", 10.5) <= 560:
        pdf.drawCentredString(PAGE_WIDTH / 2, y, text)
        return
    words = text.split(" ")
    best = None
    for i in range(2, len(words) - 1):
        w1 = stringWidth(" ".join(words[:i]), "Helvetica-Bold",
                         10.5)
        w2 = stringWidth(" ".join(words[i:]), "Helvetica-Bold",
                         10.5)
        if best is None or max(w1, w2) < best[0]:
            best = (max(w1, w2), i)
    i = best[1]
    pdf.drawCentredString(PAGE_WIDTH / 2, y + 6,
                          " ".join(words[:i]))
    pdf.drawCentredString(PAGE_WIDTH / 2, y - 10,
                          " ".join(words[i:]))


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


def _panel(pdf, x, y, w, h):
    """A light rounded panel. (x, y) is the bottom-left corner."""
    pdf.setFillColor(PANEL_FILL)
    pdf.setStrokeColor(PANEL_STROKE)
    pdf.setLineWidth(1)
    pdf.roundRect(x, y, w, h, 14, stroke=1, fill=1)


def _header(pdf):
    draw_header(pdf, TITLE, SUBTITLE, title_size=18,
                subtitle_size=12)


def _word_pills(pdf, x, y, words, size=13):
    """Word-choice pills in a row. Each pill is a rounded
    rectangle with the word in bold. The child circles the
    pill that fits. y is the bottom of the pills. Returns
    the x after the last pill."""
    for w in words:
        ww = stringWidth(w, "Helvetica-Bold", size) + 22
        pdf.setFillColor(HexColor("#FFFFFF"))
        pdf.setStrokeColor(BOX_STROKE)
        pdf.setLineWidth(1.2)
        pdf.roundRect(x, y, ww, 26, 8, stroke=1, fill=1)
        pdf.setFillColor(NAVY)
        pdf.setFont("Helvetica-Bold", size)
        pdf.drawCentredString(x + ww / 2, y + 9, w)
        x += ww + 10
    return x


def _pill_centred(pdf, cx, y, word, size=13):
    """One word-choice pill centred at cx, bottom at y."""
    ww = stringWidth(word, "Helvetica-Bold", size) + 22
    pdf.setFillColor(HexColor("#FFFFFF"))
    pdf.setStrokeColor(BOX_STROKE)
    pdf.setLineWidth(1.2)
    pdf.roundRect(cx - ww / 2, y, ww, 26, 8, stroke=1, fill=1)
    pdf.setFillColor(NAVY)
    pdf.setFont("Helvetica-Bold", size)
    pdf.drawCentredString(cx, y + 9, word)


def _remember_box(pdf, y, h, lines, width=532):
    """A Remember panel with a teal title and centred lines
    of text. (x, y) is the bottom-left corner, x is always
    40. The title sits 18 below the top edge and the lines
    start 38 below it, so a one-line box needs height 48
    and a two-line box needs height 68."""
    _panel(pdf, 40, y, width, h)
    pdf.setFillColor(TEAL)
    pdf.setFont("Helvetica-Bold", 13)
    pdf.drawCentredString(40 + width / 2, y + h - 18,
                          "Remember")
    pdf.setFillColor(NAVY)
    pdf.setFont("Helvetica", 12.5)
    ly = y + h - 38
    for line in lines:
        _fit(line, "Helvetica", 12.5, width - 32,
             "Remember line")
        pdf.drawCentredString(40 + width / 2, ly, line)
        ly -= 17


def _draw_segments(pdf, x, y, segments, size=13):
    """Draw (text, font, color) segments left to right
    from x at baseline y. A segment may be ("__blank__",
    width) to draw a ruled blank of that width instead of
    text. Returns the x after the last segment."""
    for seg in segments:
        if seg[0] == "__blank__":
            pdf.setStrokeColor(NAVY)
            pdf.setLineWidth(1)
            pdf.line(x, y - 3, x + seg[1], y - 3)
            x += seg[1]
            continue
        text, font, color = seg
        pdf.setFillColor(color)
        pdf.setFont(font, size)
        pdf.drawString(x, y, text)
        x += stringWidth(text, font, size)
    return x


def _segments_width(segments, size=13):
    """Total width of a segment list (blanks count by width)."""
    total = 0
    for seg in segments:
        if seg[0] == "__blank__":
            total += seg[1]
        else:
            total += stringWidth(seg[0], seg[1], size)
    return total


def _draw_centred_segments(pdf, y, segments, size=13):
    """Draw a segment list centred on the page at baseline y."""
    total = _segments_width(segments, size)
    _draw_segments(pdf, (PAGE_WIDTH - total) / 2, y, segments,
                   size=size)


def _writing_line(pdf, x1, x2, y):
    """A light ruled writing line for the child to write on."""
    pdf.setStrokeColor(HexColor("#B9CBD6"))
    pdf.setLineWidth(0.6)
    pdf.line(x1, y, x2, y)


def _self_check(pdf, y, h, lines):
    """The self-check panel: lines, each with an empty
    checkbox the child ticks. Title 15 below the top
    edge, first line 31 below it, 14pt leading. For one
    line, h=50 leaves the checkbox clear of the panel's
    bottom edge. y is the bottom of the panel."""
    _panel(pdf, 40, y, 532, h)
    pdf.setFillColor(TEAL)
    pdf.setFont("Helvetica-Bold", 13)
    pdf.drawCentredString(PAGE_WIDTH / 2, y + h - 15,
                          "Check your work")
    pdf.setFillColor(NAVY)
    pdf.setFont("Helvetica", 12.5)
    ly = y + h - 31
    for line in lines:
        pdf.setStrokeColor(BOX_STROKE)
        pdf.setLineWidth(1.2)
        pdf.rect(56, ly - 3, 12, 12, stroke=1, fill=0)
        pdf.setFillColor(NAVY)
        pdf.drawString(76, ly, line)
        ly -= 14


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


def _guide_text(pdf, x, y, text, font="Helvetica", size=12,
                max_w=500, leading=13):
    """Draw a wrapped paragraph. Returns the y below it."""
    for line in _wrap_lines(text, font, size, max_w):
        pdf.setFont(font, size)
        pdf.drawString(x, y, line)
        y -= leading
    return y


def _teach_box(pdf, y, h, lines):
    """A light panel with centred lines and no title. y is
    the bottom, h the height. Lines at 12.5pt, first
    baseline h-24 below the top edge, 17pt leading."""
    _panel(pdf, 40, y, 532, h)
    pdf.setFillColor(NAVY)
    pdf.setFont("Helvetica", 12.5)
    ly = y + h - 24
    for line in lines:
        _fit(line, "Helvetica", 12.5, 500, "teach line")
        pdf.drawCentredString(PAGE_WIDTH / 2, ly, line)
        ly -= 17


def _sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


# ---------------------------------------------------------------------------
# Page 1 -- Meet the Two Kinds (RL.1.5)
# ---------------------------------------------------------------------------

def _p1_teach_box(pdf, y, h):
    """The P1 teach box: her verbatim wording, three lines at
    13.5pt with generous leading and a gap between the two
    sentences, so it stays light and readable for first
    graders. y is the bottom, h the height."""
    _panel(pdf, 40, y, 532, h)
    pdf.setFillColor(NAVY)
    pdf.setFont("Helvetica", 13.5)
    ly = y + h - 28
    for i, line in enumerate(TEACH_BOX_LINES):
        _fit(line, "Helvetica", 13.5, 500, "teach line")
        pdf.drawCentredString(PAGE_WIDTH / 2, ly, line)
        ly -= 20
        if i == 1:
            ly -= 8


def _cover_cell(pdf, x, y, w, h, image, title, img_w, title_size=12,
                img_bottom=22):
    """A book cover: light panel, scene image on top, title
    in bold below. (x, y) is the bottom-left corner. The
    image is img_w wide (3:4); the panel height is
    img_h + img_bottom + 8, so the title sits 12 above the
    bottom edge and the image starts img_bottom above it.
    img_bottom is 22 by default (Page 4 mini covers); Page 1
    passes 40 so the title sits clearly below the picture."""
    img_h = img_w * 4 / 3
    _panel(pdf, x, y, w, h)
    _draw_image(pdf, image, x + w / 2, y + img_bottom + img_h / 2,
                img_w, img_h)
    _fit(title, "Helvetica-Bold", title_size, w - 12, "cover title")
    pdf.setFillColor(NAVY)
    pdf.setFont("Helvetica-Bold", title_size)
    pdf.drawCentredString(x + w / 2, y + 12, title)


def build_p1_page(path):
    pdf = canvas.Canvas(path, pagesize=(PAGE_WIDTH, PAGE_HEIGHT))
    _header(pdf)
    _page_title(pdf, "Meet the Two Kinds",
                "Some books tell stories. Some books teach facts.",
                "Draw a line from each book to its kind.")
    _p1_teach_box(pdf, 492, 100)
    img = lambda name: os.path.join(IMG_DIR, name)
    # Covers sit lower and taller than before, with the
    # image starting 40 above the panel bottom, so each
    # title sits clearly below its picture (19pt of clear
    # space), and 50pt of open space below the panels
    # gives the child room to draw the connecting lines.
    _cover_cell(pdf, 40, 180, 240, 288, img("sbi-theo-mitten.jpg"),
                "Theo and the Lost Mitten", 180, 12.5,
                img_bottom=40)
    _cover_cell(pdf, 332, 180, 240, 288, img("sbi-apples.jpg"),
                "How Apples Grow", 180, 12.5, img_bottom=40)
    # The kind pills sit below the covers on the opposite
    # side, so the lines cross and the answer is not given
    # away by position.
    _pill_centred(pdf, 155, 104, "Information Book", size=13)
    _pill_centred(pdf, 457, 104, "Story Book", size=13)
    _adult_line(pdf, "For grown-ups: Read the two kinds aloud "
                     "first, then let your child draw the lines.")
    draw_footer(pdf)
    pdf.showPage()
    pdf.save()


# ---------------------------------------------------------------------------
# Page 2 -- Sort the Books (RL.1.5)
# ---------------------------------------------------------------------------

def _p2_cover(pdf, x, y, image, title):
    """One P2 sort cell: panel 170 x 196, image 96x128,
    title, two radio rows. (x, y) is the bottom-left."""
    _panel(pdf, x, y, 170, 196)
    _draw_image(pdf, image, x + 85, y + 124, 96, 128)
    _fit(title, "Helvetica-Bold", 12, 158, "P2 cover title")
    pdf.setFillColor(NAVY)
    pdf.setFont("Helvetica-Bold", 12)
    pdf.drawCentredString(x + 85, y + 46, title)
    for j, kind in enumerate(("Story Book", "Information Book")):
        by = y + 28 - j * 18
        pdf.setStrokeColor(BOX_STROKE)
        pdf.setLineWidth(1.2)
        pdf.circle(x + 20, by + 4, 7, stroke=1, fill=0)
        pdf.setFillColor(NAVY)
        pdf.setFont("Helvetica-Bold", 11.5)
        pdf.drawString(x + 34, by, kind)


def _p2_bank_chip(pdf, x, y, w, image, phrase):
    """One word-bank chip: a small picture plus its phrase.
    The child draws a line from the chip to its sentence."""
    pdf.setFillColor(HexColor("#FFFFFF"))
    pdf.setStrokeColor(BOX_STROKE)
    pdf.setLineWidth(1)
    pdf.roundRect(x, y, w, 36, 8, stroke=1, fill=1)
    _draw_image(pdf, image, x + 18, y + 18, 24, 32)
    pdf.setFillColor(NAVY)
    pdf.setFont("Helvetica-Bold", 12)
    pdf.drawString(x + 36, y + 13, phrase)


def build_p2_page(path):
    pdf = canvas.Canvas(path, pagesize=(PAGE_WIDTH, PAGE_HEIGHT))
    _header(pdf)
    _page_title(pdf, "Sort the Books",
                "Circle Story Book or Information Book.",
                "Look at each cover. Circle its kind. Then "
                "finish the sentences.")
    img = lambda name: os.path.join(IMG_DIR, name)
    # Six covers, interleaved so no row or column is all
    # one kind. Row 1: story, information, story.
    # Row 2: information, story, information.
    # The cards are 12pt shorter than the first build so
    # 16pt of clear space sits between the second row and
    # the sentence panel below.
    _p2_cover(pdf, 40, 396, img("sbi-talking-fish.jpg"),
              "Sam and the Talking Fish")
    _p2_cover(pdf, 221, 396, img("sbi-bees.jpg"),
              "All About Bees")
    _p2_cover(pdf, 402, 396, img("sbi-luna-umbrella.jpg"),
              "Luna's Magic Umbrella")
    _p2_cover(pdf, 40, 192, img("sbi-winter-animals.jpg"),
              "Animals in Winter")
    _p2_cover(pdf, 221, 192, img("sbi-cat-danced.jpg"),
              "The Day the Cat Danced")
    _p2_cover(pdf, 402, 192, img("sbi-moon.jpg"),
              "All About the Moon")
    # Word bank: two sentence finishes, then two
    # picture-supported bank items to match to them. The
    # panel is 12pt taller than the first build and the
    # sentences sit higher, so 13pt of clear space sits
    # between the second sentence blank and the bank
    # chips below it.
    _panel(pdf, 40, 88, 532, 88)
    _draw_segments(pdf, 56, 162,
                   [("A story book tells about ", "Helvetica-Bold",
                     NAVY), ("__blank__", 110),
                    (".", "Helvetica-Bold", NAVY)], size=13)
    _draw_segments(pdf, 56, 144,
                   [("An information book teaches ",
                     "Helvetica-Bold", NAVY), ("__blank__", 110),
                    (".", "Helvetica-Bold", NAVY)], size=13)
    _p2_bank_chip(pdf, 56, 92, 173, img("sbi-theo-mitten.jpg"),
                  "characters and events")
    _p2_bank_chip(pdf, 245, 92, 152, img("sbi-bees.jpg"),
                  "facts about a topic")
    _adult_line(pdf, "For grown-ups: Let your child circle each "
                     "kind first, then finish the sentences "
                     "together.")
    draw_footer(pdf)
    pdf.showPage()
    pdf.save()


# ---------------------------------------------------------------------------
# Page 3 -- Which Book Is It From? (RL.1.5)
# ---------------------------------------------------------------------------

def _p3_row(pdf, y, image, line):
    """One P3 row: a small picture, the line in large clear
    text, and the two kind pills below it. y is the bottom
    of the 532 x 112 panel."""
    _panel(pdf, 40, y, 532, 112)
    _draw_image(pdf, image, 96, y + 56, 96, 96)
    _fit(line, "Helvetica-Bold", 13, 400, "P3 line")
    pdf.setFillColor(NAVY)
    pdf.setFont("Helvetica-Bold", 13)
    pdf.drawString(160, y + 72, line)
    _word_pills(pdf, 160, y + 18, ["Story Book", "Information Book"],
                size=12)


def build_p3_page(path):
    pdf = canvas.Canvas(path, pagesize=(PAGE_WIDTH, PAGE_HEIGHT))
    _header(pdf)
    _page_title(pdf, "Which Book Is It From?",
                "Read each line. Circle where it comes from.",
                "Read each line aloud. Ask: What do the words "
                "tell you?")
    img = lambda name: os.path.join(IMG_DIR, name)
    # The small pictures support comprehension WITHOUT
    # giving away the answer: no speech bubble on the
    # fish, Luna standing (not flying), bees at a hive,
    # apples on a tree. The decision rests on the words.
    _p3_row(pdf, 480, img("sbi-p3-fish.jpg"), P3_LINES[0])
    _p3_row(pdf, 354, img("sbi-p3-bees.jpg"), P3_LINES[1])
    _p3_row(pdf, 228, img("sbi-p3-luna.jpg"), P3_LINES[2])
    _p3_row(pdf, 102, img("sbi-p3-apples.jpg"), P3_LINES[3])
    _adult_line(pdf, "For grown-ups: Read each line aloud. "
                     "Ask: What do the words tell you?")
    draw_footer(pdf)
    pdf.showPage()
    pdf.save()


# ---------------------------------------------------------------------------
# Page 4 -- Which Book Would You Pick? (RL.1.5)
# ---------------------------------------------------------------------------

def build_p4_page(path):
    pdf = canvas.Canvas(path, pagesize=(PAGE_WIDTH, PAGE_HEIGHT))
    _header(pdf)
    _page_title(pdf, "Which Book Would You Pick?",
                "Pick the book you need.",
                "Read each question. Circle the book you pick.")
    img = lambda name: os.path.join(IMG_DIR, name)
    # The correct side varies (right, left, right), so the
    # child cannot guess by position. Each row: question
    # baseline, then two mini cover panels. The self-check
    # panel sits clear of the adult line at y=74.
    rows = [
        (590, 459, img("sbi-cat-danced.jpg"),
         "The Day the Cat Danced", img("sbi-bees.jpg"),
         "All About Bees"),
        (445, 314, img("sbi-cat-danced.jpg"),
         "The Day the Cat Danced", img("sbi-moon.jpg"),
         "All About the Moon"),
        (300, 169, img("sbi-talking-fish.jpg"),
         "Sam and the Talking Fish", img("sbi-moon.jpg"),
         "All About the Moon"),
    ]
    for i, (qy, py, left_img, left_title,
            right_img, right_title) in enumerate(rows):
        _fit(P4_QUESTIONS[i], "Helvetica-Bold", 13, 532,
             "P4 question")
        pdf.setFillColor(NAVY)
        pdf.setFont("Helvetica-Bold", 13)
        pdf.drawString(40, qy, P4_QUESTIONS[i])
        _cover_cell(pdf, 81, py, 210, 121, left_img, left_title,
                    68, 11)
        _cover_cell(pdf, 321, py, 210, 121, right_img, right_title,
                    68, 11)
    _self_check(pdf, 92, 50, [SELF_CHECK])
    _adult_line(pdf, "For grown-ups: Talk through what your "
                     "child wants first. Then let your child "
                     "pick the book.")
    draw_footer(pdf)
    pdf.showPage()
    pdf.save()


# ---------------------------------------------------------------------------
# Parent Guide
# ---------------------------------------------------------------------------

GUIDE_TITLE = "How to Use This Pack"
GUIDE_INTRO = ("Read each page with your child. Point to "
               "the pictures and talk about them. Let your "
               "child try first, and give a hint only when "
               "stuck. Praise every good try.")
GUIDE_SECTIONS = [
    ("How to help", [
        "Page 1: Read the two kinds aloud. Point to each "
        "book cover and ask: Is it a story book or an "
        "information book?",
        "Page 2: Let your child circle the kind for each "
        "cover. Then finish the two sentences together.",
        "Page 3: Read each line aloud. Ask: What do the "
        "words tell you?",
        "Page 4: Talk through what your child wants first. "
        "Then let your child pick the book.",
    ]),
    ("What your child learns", [
        "Your child learns to tell a story book from an "
        "information book. A story book tells about "
        "characters and what happens to them. An "
        "information book teaches facts about a topic. "
        "Story books can be real-life or make-believe. "
        "Your child also learns to use the words in a book "
        "to tell which kind it is.",
    ]),
    ("Answers", [
        ("Page 1", "Theo and the Lost Mitten: Story Book. "
                   "How Apples Grow: Information Book."),
        ("Page 2", "Story Book: Sam and the Talking Fish, "
                   "Luna's Magic Umbrella, The Day the Cat "
                   "Danced. Information Book: All About Bees, "
                   "Animals in Winter, All About the Moon. A "
                   "story book tells about characters and "
                   "events. An information book teaches facts "
                   "about a topic."),
        ("Page 3", "1. Story Book. 2. Information Book. "
                   "3. Story Book. 4. Information Book."),
        ("Page 4", "1. All About Bees. 2. The Day the Cat "
                   "Danced. 3. All About the Moon."),
    ]),
    ("Four tips", [
        "Read the two kinds on Page 1 aloud first, before "
        "any page.",
        "Tell your child a story book can be real-life, "
        "like a lost mitten, or make-believe, like a "
        "talking fish.",
        "For an information book, ask: What does it teach "
        "us about real things?",
        "Let your child point to the picture before "
        "choosing the kind.",
    ]),
    ("If your child finds it hard", [
        "Page 3: Read each line aloud. Cover the picture "
        "first, so your child listens to the words.",
        "Page 4: Talk through what your child wants first. "
        "Your child may point to the book and explain their "
        "choice.",
    ]),
    ("Try this next", [
        "Take two real books from home or the library, one "
        "story book and one information book. Ask your "
        "child: How do you know?",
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
    y = _guide_text(pdf, 56, 616, GUIDE_INTRO, size=12,
                    max_w=500, leading=13)
    y = 574
    for heading, items in GUIDE_SECTIONS:
        pdf.setFillColor(TEAL)
        pdf.setFont("Helvetica-Bold", 13)
        pdf.drawString(40, y, heading)
        y -= 16
        pdf.setFillColor(NAVY)
        if heading == "Answers":
            for label, text in items:
                pdf.setFont("Helvetica-Bold", 12)
                pdf.drawString(56, y, label + ":")
                lw = stringWidth(label + ": ", "Helvetica-Bold",
                                 12)
                y = _guide_text(pdf, 56 + lw, y, text, size=12,
                                max_w=500 - lw, leading=13)
                y -= 1
        else:
            for para in items:
                y = _guide_text(pdf, 56, y, para, size=12,
                                max_w=500, leading=13)
                y -= 1
        y -= 4
    assert y >= 70, "Parent Guide overflowed: ended at y=%.1f" % y
    pdf.setFillColor(ADULT_GREY)
    pdf.setFont("Helvetica", 10)
    pdf.drawCentredString(
        PAGE_WIDTH / 2, 58,
        "Grade 1 Reading: Story Book or Information Book? "
        "For parents, not for the child.")
    draw_footer(pdf)
    pdf.showPage()
    pdf.save()


def _build_bundle(path):
    """Assemble the bundle from the four freshly built
    pages, copied losslessly."""
    from pypdf import PdfReader, PdfWriter
    tmp = []
    builders = [build_p1_page, build_p2_page, build_p3_page,
                build_p4_page]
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
    """Regenerate all five preview PNGs at 300 dpi from the
    FINAL bundle and guide with pdftoppm. This is the
    Resource 20 process catch: previews must come from
    the final files, never from an earlier build."""
    for i in range(1, 5):
        subprocess.run(
            ["pdftoppm", "-png", "-r", "300", "-f", str(i),
             "-l", str(i), "-singlefile", bundle,
             os.path.join(OUT_DIR, "preview-%d" % i)],
            check=True)
    subprocess.run(
        ["pdftoppm", "-png", "-r", "300", "-singlefile", guide,
         os.path.join(OUT_DIR, "preview-5")],
        check=True)
    for i in range(1, 6):
        p = os.path.join(OUT_DIR, "preview-%d.png" % i)
        assert os.path.exists(p) and os.path.getsize(p) > 0, \
            "preview-%d.png missing" % i


def main():
    from pypdf import PdfReader, PdfWriter
    os.makedirs(OUT_DIR, exist_ok=True)
    # The header title and subtitle start at x=234 and must
    # end inside the right margin (552).
    _fit(TITLE, "Helvetica-Bold", 18, 318, "header title")
    _fit(SUBTITLE, "Helvetica-Bold", 12, 318,
         "header subtitle")
    bundle = os.path.join(
        OUT_DIR,
        "story-book-or-information-book.pdf")
    guide = os.path.join(
        OUT_DIR,
        "story-book-or-information-book-parent-guide.pdf")
    review = os.path.join(
        OUT_DIR,
        "story-book-or-information-book-review.pdf")
    _build_bundle(bundle)
    build_parent_guide(guide)
    writer = PdfWriter()
    for src in (bundle, guide):
        for page in PdfReader(src).pages:
            writer.add_page(page)
    with open(review, "wb") as f:
        writer.write(f)
    # Individual per-page PDFs, split losslessly from the
    # final bundle (pypdf copies each page object
    # verbatim, so the vector text and pictures are
    # identical to the combined pack). Never build these
    # from the raster preview PNGs.
    page_names = ["meet-the-two-kinds",
                  "sort-the-books",
                  "which-book-is-it-from",
                  "which-book-would-you-pick"]
    bundle_pages = PdfReader(bundle).pages
    for i, slug in enumerate(page_names):
        single = PdfWriter()
        single.add_page(bundle_pages[i])
        single_path = os.path.join(
            OUT_DIR,
            "story-book-or-information-book-"
            "p%d-%s.pdf" % (i + 1, slug))
        with open(single_path, "wb") as f:
            single.write(f)
    _render_previews(bundle, guide)
    for name in ["story-book-or-information-book.pdf",
                 "story-book-or-information-book-parent-guide.pdf",
                 "story-book-or-information-book-review.pdf",
                 "story-book-or-information-book-p1-"
                 "meet-the-two-kinds.pdf",
                 "story-book-or-information-book-p2-"
                 "sort-the-books.pdf",
                 "story-book-or-information-book-p3-"
                 "which-book-is-it-from.pdf",
                 "story-book-or-information-book-p4-"
                 "which-book-would-you-pick.pdf"]:
        path = os.path.join(OUT_DIR, name)
        print("%s %d bytes sha256 %s"
              % (name, os.path.getsize(path), _sha256(path)))
    # No em dash or en dash anywhere in the pack's text, no
    # standards codes on student pages or the Parent Guide,
    # no first/third person language, no narrator language,
    # no "because", no "made-up" (the pack teaches the two
    # kinds with "characters and events" and "facts about
    # a topic", never with "made-up" as the definition).
    for name in ["story-book-or-information-book.pdf",
                 "story-book-or-information-book-"
                 "parent-guide.pdf"]:
        text = " ".join(
            (p.extract_text() or "")
            for p in PdfReader(os.path.join(OUT_DIR, name)).pages)
        norm = " ".join(text.split())
        assert "\u2014" not in text, "em dash in %s" % name
        assert "\u2013" not in text, "en dash in %s" % name
        assert "L.1" not in norm, \
            "standards code in %s" % name
        assert "RL.1" not in norm, \
            "standards code in %s" % name
        assert "first person" not in norm.lower(), \
            "first person in %s" % name
        assert "third person" not in norm.lower(), \
            "third person in %s" % name
        assert "narrator" not in norm.lower(), \
            "narrator language in %s" % name
        assert "because" not in norm.lower(), \
            "'because' in %s" % name
        assert "made-up" not in norm.lower(), \
            "'made-up' in %s" % name
    bundle_pages_text = [
        " ".join((PdfReader(bundle).pages[i].extract_text()
                  or "").split())
        for i in range(4)]
    bundle_norm = " ".join(bundle_pages_text)
    # No RL.1.5 sorting in the RL.1.9 pack is the reverse
    # boundary; here the pack IS RL.1.5, so no Resource 20
    # three-column fact sort and no retelling/sequencing.
    for bad in ("Both Books", "Only Book A", "Only Book B"):
        assert bad not in bundle_norm, \
            "R20 wording %r on a student page" % bad
    for bad in ("retell", "beginning, middle",
                "first, next, last"):
        assert bad not in bundle_norm.lower(), \
            "retelling/sequencing wording %r on a student " \
            "page" % bad
    # No text-features work (Resource 15 owns it). The P1
    # teach box no longer names photographs, diagrams, or
    # labels (removed at her direction 2026-11-28); the
    # pack never asks the child to find or use a text
    # feature.
    for bad in ("table of contents", "glossary", "caption",
                "find the heading"):
        assert bad not in bundle_norm.lower(), \
            "text-features wording %r on a student page" % bad
    # Page 1: the teach box, verbatim.
    p1 = bundle_pages_text[0]
    for frag in ("Story books tell about characters and what "
                 "happens to them. Stories can be real-life or "
                 "make-believe.",
                 "Information books teach us facts about real "
                 "things.",
                 "Theo and the Lost Mitten",
                 "How Apples Grow",
                 "Story Book", "Information Book"):
        assert frag in p1, "Page 1 fragment missing: %r" % frag
    # Page 2: all six covers, the two sentence finishes,
    # and the two word-bank phrases.
    p2 = bundle_pages_text[1]
    for frag in ("Sam and the Talking Fish",
                 "Luna's Magic Umbrella",
                 "The Day the Cat Danced",
                 "All About Bees", "Animals in Winter",
                 "All About the Moon",
                 "A story book tells about",
                 "characters and events",
                 "An information book teaches",
                 "facts about a topic"):
        assert frag in p2, "Page 2 fragment missing: %r" % frag
    # Page 3: the four lines, verbatim.
    p3 = bundle_pages_text[2]
    for frag in P3_LINES:
        assert frag in p3, "Page 3 line missing: %r" % frag
    # Page 4: the three questions and the self-check.
    p4 = bundle_pages_text[3]
    for frag in P4_QUESTIONS + [SELF_CHECK]:
        assert frag in p4, "Page 4 fragment missing: %r" % frag
    for title in ("All About Bees", "The Day the Cat Danced",
                  "All About the Moon", "Sam and the Talking Fish"):
        assert title in p4, \
            "Page 4 cover missing: %r" % title
    # In the Parent Guide: the modality support, the
    # extension, the realistic/make-believe point, and the
    # exact answers.
    guide_text = " ".join(
        (p.extract_text() or "")
        for p in PdfReader(guide).pages)
    guide_norm = " ".join(guide_text.split())
    assert "Your child may point to the book and explain " \
        "their choice." in guide_norm, \
        "P4 difficulty line missing from the guide"
    assert "How do you know?" in guide_norm, \
        "extension missing from the guide"
    assert "real-life or make-believe" in guide_norm, \
        "realistic/make-believe point missing from the guide"
    assert "Theo and the Lost Mitten: Story Book. How Apples " \
        "Grow: Information Book." in guide_norm, \
        "Page 1 answers missing from the guide"
    assert "Story Book: Sam and the Talking Fish, Luna's " \
        "Magic Umbrella, The Day the Cat Danced. Information " \
        "Book: All About Bees, Animals in Winter, All About " \
        "the Moon. A story book tells about characters and " \
        "events. An information book teaches facts about a " \
        "topic." in guide_norm, \
        "Page 2 answers missing from the guide"
    assert "1. Story Book. 2. Information Book. 3. Story " \
        "Book. 4. Information Book." in guide_norm, \
        "Page 3 answers missing from the guide"
    assert "1. All About Bees. 2. The Day the Cat Danced. " \
        "3. All About the Moon." in guide_norm, \
        "Page 4 answers missing from the guide"
    # The "For adults" guidance lives on the website
    # resource page, not in the Parent Guide. Confirm the
    # guide carries its own "What your child learns"
    # paraphrase instead of the guidance text, and that
    # the guidance is exactly 60 words.
    assert "Some books tell stories and some teach facts" \
        not in guide_norm, \
        "For adults text leaked into guide"
    assert len(ADULT_GUIDANCE.split()) == 60, \
        "For adults guidance is %d words, not 60" % len(
            ADULT_GUIDANCE.split())
    print("text checks: clean; For adults guidance is 60 words")


if __name__ == "__main__":
    main()
