#!/usr/bin/env python3
"""Grade 1 Science - Sound and Vibrations Practice, REFRESH v2.

Two corrections to refresh v1 after her review of Pages 3-5
on 2026-12-12 (Page 4 approved as-is). Page 3: the three
double-headed arrows beneath the sound waves are removed,
leaving the dotted line blank for children to draw
right-pointing arrows from the drum toward their ears; the
watercolor drum and the wave curves are preserved exactly,
and the printed instruction ("Draw arrows on the dotted
line. Show the sound traveling from the drum through the
air to our ears.") already matches that drawing task, so
wording is unchanged. Page 5: the unclear flat book is
replaced with the approved closed red watercolor book from
Light and Materials Practice (reused, no new image
generation), whitened and trimmed to its content box, in
the same cell with the same label, size box and position.
All other wording, activities, answers and layouts are
unchanged. Pages 1, 2, 4 and the Parent Guide are copied
byte-for-byte from refresh v1; the bundle is assembled
from the five singles. Review build only: not finalized,
locked, pushed, merged or published.

Refresh v1 notes follow.

Minor consistency update (Grade 1 Science Option A, audit
2026-12-11 section 2): Pages 3, 4 and 5 Part B only. The
vector drum/bird are replaced with the approved plain
watercolor drum-plain-v2.jpg / bird-plain-v2.jpg from the
refreshed Book 3 textbook (no baked-in sound marks, no new
image generation). All vector overlays (dotted path,
wavefronts, double arrows, sound arcs at their exact
original centres, radii and angles, labels) and all
wording, activities, answers and page structure are
unchanged. Pages 1, 2 and the Parent Guide are copied
byte-for-byte from the current pack; the bundle is
assembled from the five singles. Review build only: not
finalized, locked, pushed, merged or published.

Original builder docstring follows.

Grade 1 Science - Sound and Vibrations Practice.

Plan approved by her 2026-12-02, with one Page 1 change: the
direction reads "Circle the pictures that show a sound." (not
"that make a sound"). Five student pages plus a separate
1-page Parent Guide. This is a worksheet pack that helps
children apply what they learned from the mini-textbook
"Sound and Vibrations" (Book 3, finalized and locked
2026-12-02, muse/grade1-handoff commit 86417652). The
worksheets build understanding, not simply repeat textbook
sentences.

Page 1 What Makes a Sound? (circle): circle the pictures
that show a sound. Bell ringing, dog barking, bird singing,
and drum being hit show a sound; rock sitting still and a
closed book do not. The sound pictures visibly show the
action with sound marks; the quiet pictures look still with
no marks, so the answer is clear from the picture alone.
Page 2 What Vibrates to Make a Sound? (match): draw a line
from each picture to what we do to make it vibrate. Drum to
hit it; rubber band to pull it and let it go; ruler to flick
it. Then circle the word that finishes the sentence: when it
stops vibrating, the sound stops.
Page 3 How Does Sound Travel? (draw): draw arrows along the
faint dotted pathway from the drum through the air to our
ears. The diagram matches textbook Page 5: drum on the left,
wavefronts travelling right through the air, small
double-headed arrows showing the air vibrating, and the
label "To our ears" at the end of the path. No face or ear
is drawn anywhere.
Page 4 Loud or Soft? High or Low? (circle): two clearly
separated sections. Part A: a drum hit hard (large sound
marks) is loud; a drum touched softly (small sound marks)
is soft. Larger and smaller marks are correct here because
size shows loudness. Part B: a small bird makes a high
sound; a big drum makes a low sound. The sound marks are
the SAME size for both, so nothing implies high means loud
or low means quiet.
Page 5 Show What You Know (mixed): Part A asks which picture
makes a sound (bell), what sound travels through (air), and
what sound a small bird makes (high). Part B draws curved
sound marks leaving a pre-drawn drum.

Parent Guide: answers for all five pages, how to help,
what your child learns, support for children who find it
hard, and the Rubber Band Box activity. No standards codes
on student pages or the Parent Guide. The approved "For
adults" guidance lives in for-adults-guidance.txt for the
future website resource page, never in the guide PDF.

Shared design code (logo, header, footer) is imported
verbatim from build_phonics_az.py. Do not fork it here.
The vector drum, bird, sound arcs, wavefronts, and
double-headed arrows are copied verbatim from
build_sound_and_vibrations.py (Book 3) so the diagrams
match the textbook exactly. Do not merge this builder to
main or deploy. The previews are for her one visual review
only.
"""

import hashlib
import math
import os
import shutil
import subprocess

from reportlab.lib.colors import HexColor
from reportlab.lib.pagesizes import letter as _letter  # noqa: F401
from reportlab.pdfgen import canvas
from reportlab.pdfbase.pdfmetrics import stringWidth

from build_phonics_az import (NAVY, PAGE_HEIGHT, PAGE_WIDTH, TEAL,
                              draw_footer, draw_header, draw_logo)

TITLE = "Sound and Vibrations"
SUBTITLE = "Practice"

ADULT_GREY = HexColor("#37474F")
PANEL_FILL = HexColor("#F4F9F9")
PANEL_STROKE = HexColor("#D9E7E7")
BOX_STROKE = HexColor("#7FA3B5")
LIGHT_TEAL = HexColor("#E3F2F2")
LIGHT_GREEN = HexColor("#E8F5E9")
LIGHT_GOLD = HexColor("#FFF8E1")
GOLD = HexColor("#F4B63E")
GOLD_DARK = HexColor("#D9A400")
SUN_LIGHT = HexColor("#FCEFC0")
CORAL = HexColor("#E86A6A")
DOTTED_GREY = HexColor("#7A8A99")

# Vector illustration colours, copied from the textbook
# builder so the diagrams match Book 3 exactly.
STROKE = 2.0  # one consistent outline weight for every vector shape

OUT_DIR = os.path.join(os.path.expanduser("~"), "workspace", "your_files",
                       "sound-and-vibrations-practice")
IMG_DIR = OUT_DIR  # watercolor illustration JPEGs live beside the PDFs
# Approved plain drum/bird from the refreshed Book 3 textbook.
REFRESH_IMG_DIR = os.path.join(os.path.expanduser("~"), "workspace",
                               "your_files", "sound-and-vibrations",
                               "illustrations-refresh")
PLAIN_DRUM = os.path.join(REFRESH_IMG_DIR, "drum-plain-v2.jpg")
PLAIN_BIRD = os.path.join(REFRESH_IMG_DIR, "bird-plain-v2.jpg")
# Approved reusable closed storybook for the Page 5
# correction: the red watercolor book from Light and
# Materials Practice. A whitened, trimmed derivative is
# written beside the PDFs so no cream wash box shows.
BOOK_SOURCE = os.path.join(os.path.expanduser("~"), "workspace",
                           "your_files",
                           "light-and-materials-practice",
                           "book.jpg")
BOOK_CLOSED = os.path.join(OUT_DIR, "book-closed-storybook.jpg")


def _prepare_closed_book():
    """Whiten the cream wash background of the approved red
    book to pure white and trim to the book content box.
    Near-white, low-saturation pixels (wash, shadow, page
    cream) become white; the saturated red cover and brown
    outlines are untouched. The crop box is the book outline
    in the 1344x1792 source, excluding a wash blotch to the
    left of the book and the ground shadow below it."""
    from PIL import Image, ImageChops
    im = Image.open(BOOK_SOURCE).convert("RGB")
    assert im.size == (1344, 1792), im.size
    r, g, b = im.split()
    mx = ImageChops.lighter(ImageChops.lighter(r, g), b)
    mn = ImageChops.darker(ImageChops.darker(r, g), b)
    diff = ImageChops.subtract(mx, mn)
    low_sat = diff.point(lambda v: 255 if v < 55 else 0)
    bright = mn.point(lambda v: 255 if v > 150 else 0)
    mask = ImageChops.multiply(low_sat, bright)
    out = Image.composite(
        Image.new("RGB", im.size, (255, 255, 255)), im, mask)
    out.crop((235, 190, 1090, 1605)).save(BOOK_CLOSED,
                                          quality=92)

# ---------------------------------------------------------------------------
# Approved content, verbatim
# ---------------------------------------------------------------------------

P1_INSTRUCTION = "Circle the pictures that show a sound."
# Shuffled so no answer is given away by position. Top row is
# bell, rock, dog; bottom row is bird, book, drum. Sound:
# bell, dog, bird, drum. Quiet: rock, book.
P1_ITEMS = [
    ("bell.jpg", "bell"),
    ("rock.jpg", "rock"),
    ("dog.jpg", "dog"),
    ("bird.jpg", "bird"),
    ("book.jpg", "book"),
    ("drum.jpg", "drum"),
]
P1_ANSWERS = {
    "bell": True, "dog": True, "bird": True, "drum": True,
    "rock": False, "book": False,
}

P2_INSTRUCTION = [
    "Draw a line from each picture to what we do to make it vibrate.",
    "Then circle the correct word.",
]
# Pictures on the left, top to bottom: drum, rubber band,
# ruler. Actions on the right, top to bottom: pull it and
# let it go, flick it, hit it. Shuffled so the lines are not
# all horizontal.
P2_ITEMS = [
    ("drum.jpg", "drum"),
    ("rubber-band.jpg", "rubber band"),
    ("ruler.jpg", "ruler"),
]
P2_ACTIONS = ["pull it and let it go", "flick it", "hit it"]
P2_ANSWERS = {
    "drum": "hit it",
    "rubber band": "pull it and let it go",
    "ruler": "flick it",
}
P2_SENTENCE = "When it stops vibrating, the sound (stops / keeps going)."
P2_SENTENCE_ANSWER = "stops"

P3_INSTRUCTION = [
    "Draw arrows on the dotted line.",
    "Show the sound traveling from the drum through the air to our ears.",
]
P3_READING = "Sound travels through the air to our ears."

P4_INSTRUCTION = [
    "Part A: Circle loud or soft under each drum.",
    "Part B: Circle high or low under each picture.",
]
P4_PART_A = "Loud or Soft"
P4_PART_B = "High or Low"
# Part A: drum 1 is hit hard (large marks) and loud; drum 2
# is touched softly (small marks) and soft. Larger and
# smaller marks are correct here because size shows loudness.
# Part B: the bird is high and the drum is low. The sound
# marks are the SAME size for both, so nothing implies high
# means loud or low means quiet.
P4_A_ANSWER = ["loud", "soft"]
P4_B_ANSWER = ["high", "low"]

P5_INSTRUCTION = [
    "Part A: Answer each question.",
    "Part B: Draw curved sound marks leaving the drum.",
]
# Part A answers are in different positions so no pattern
# gives them away: Q1 first, Q2 middle, Q3 second.
P5_Q1 = "1. Which picture makes a sound?"
P5_Q1_ITEMS = [("bell.jpg", "bell"),
               ("rock.jpg", "rock"),
               ("book.jpg", "book")]
P5_Q1_ANSWER = "bell"
P5_Q2 = "2. Sound travels through the ___ to our ears."
P5_Q2_WORDS = ["drum", "air", "bird"]
P5_Q2_ANSWER = "air"
P5_Q3 = "3. A small bird makes a ___ sound."
P5_Q3_WORDS = ["low", "high"]
P5_Q3_ANSWER = "high"
P5_PART_B = "Draw the Sound Waves"

ADULT_GUIDANCE = ("Talk about sounds as you go through the "
                  "day. Ask what makes each sound and what is "
                  "vibrating. Listen for loud and soft sounds, "
                  "and for high and low sounds. Let your child "
                  "try the rubber band activity and describe "
                  "what happens in their own words.")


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

def _plain_img(pdf, path, cx, cy, w=None, h=None):
    """Draw an approved plain illustration (whitened/trimmed
    JPEG, technique from build_sound_and_vibrations_refresh_v3
    ._img): specify w or h, position by centre, mask=None so
    the white background sits invisibly on the white page.
    Returns (x, y, w, h)."""
    from PIL import Image as _PILImage
    with _PILImage.open(path) as im:
        iw, ih = im.size
    if w is None:
        w = h * iw / ih
    if h is None:
        h = w * ih / iw
    x, y = cx - w / 2, cy - h / 2
    pdf.drawImage(path, x, y, width=w, height=h,
                  preserveAspectRatio=True, mask=None)
    return x, y, w, h


def _panel(pdf, x, y, w, h, fill=PANEL_FILL, stroke=BOX_STROKE):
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


def _choice_word(pdf, word, cx, cy, w=110, h=40, size=13):
    """A word in a light panel, centred at (cx, cy). The
    child circles the right one."""
    _panel(pdf, cx - w / 2, cy - h / 2, w, h)
    _fit(word, "Helvetica-Bold", size, w - 16, "choice word")
    pdf.setFillColor(NAVY)
    pdf.setFont("Helvetica-Bold", size)
    pdf.drawCentredString(cx, cy - 5, word)


# ---------------------------------------------------------------------------
# Vector drawing helpers, copied verbatim from the textbook builder
# (build_sound_and_vibrations.py) so the drum, bird, sound arcs,
# wavefronts, and vibration arrows match Book 3 exactly.
# ---------------------------------------------------------------------------

def _sound_arcs(c, cx, cy, radii, a0, a1, color=NAVY, width=2.0):
    """Curved sound marks: concentric arcs centred on (cx, cy), spanning
    angles a0 to a1 (degrees, 0 is to the right, counter-clockwise)."""
    c.setStrokeColor(color)
    c.setLineWidth(width)
    for r in radii:
        c.arc(cx - r, cy - r, cx + r, cy + r, startAng=a0, extent=a1 - a0)


def _double_arrow(c, x1, y1, x2, y2, color=NAVY, width=STROKE, head=10):
    """A straight line with a filled triangle arrowhead at both ends.
    Used to show a fast back and forth (vibration) movement."""
    dx, dy = x2 - x1, y2 - y1
    length = math.hypot(dx, dy)
    ux, uy = dx / length, dy / length
    c.setStrokeColor(color)
    c.setLineWidth(width)
    c.line(x1, y1, x2, y2)
    px, py = -uy, ux
    hw = head * 0.42
    for ex, ey, s in ((x2, y2, 1), (x1, y1, -1)):
        bx, by = ex - ux * s * head, ey - uy * s * head
        p = c.beginPath()
        p.moveTo(ex, ey)
        p.lineTo(bx + px * hw, by + py * hw)
        p.lineTo(bx - px * hw, by - py * hw)
        p.close()
        c.setFillColor(color)
        c.drawPath(p, stroke=0, fill=1)


def _wavefront(c, x, cy, h=80, bulge=18, color=NAVY, width=2.0):
    """One sound wavefront: a ')' shaped curve, bulging to the right,
    used in a row to show sound travelling through the air."""
    p = c.beginPath()
    p.moveTo(x, cy - h / 2)
    p.curveTo(x + bulge, cy - h / 4, x + bulge, cy + h / 4, x, cy + h / 2)
    c.setStrokeColor(color)
    c.setLineWidth(width)
    c.drawPath(p, stroke=1, fill=0)


def _drum(c, cx, cy, w=70, h=50):
    """A drum: gold cylinder body with a pale drumhead on top."""
    c.setFillColor(GOLD)
    c.setStrokeColor(NAVY)
    c.setLineWidth(STROKE)
    c.rect(cx - w / 2, cy - h / 2, w, h, stroke=1, fill=1)
    c.setFillColor(SUN_LIGHT)
    c.ellipse(cx - w / 2, cy + h / 2 - 8, cx + w / 2, cy + h / 2 + 8,
              stroke=1, fill=1)
    c.setStrokeColor(NAVY)
    c.setLineWidth(1)
    c.line(cx - w / 2, cy + h / 2 - 13, cx + w / 2, cy + h / 2 - 13)
    c.line(cx - w / 2, cy - h / 2 + 12, cx + w / 2, cy - h / 2 + 12)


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


def _dotted_path(c, x1, y1, x2, y2):
    """A faint dotted pathway with NO arrowhead. The child
    completes the arrow along it. Light grey, thin, dashed."""
    c.setStrokeColor(DOTTED_GREY)
    c.setLineWidth(1.5)
    c.setDash(5, 4)
    c.line(x1, y1, x2, y2)
    c.setDash()  # back to solid


# ---------------------------------------------------------------------------
# Page 1 -- What Makes a Sound? (circle)
# ---------------------------------------------------------------------------

def build_p1_page(path):
    pdf = canvas.Canvas(path, pagesize=(PAGE_WIDTH, PAGE_HEIGHT))
    _header(pdf)
    _page_title(pdf, "What Makes a Sound?", None, P1_INSTRUCTION)
    img = lambda name: os.path.join(IMG_DIR, name)
    # Six pictures in three columns and two rows. Shuffled so
    # no answer is given away by position: top row is bell,
    # rock, dog; bottom row is bird, book, drum. The sound
    # pictures visibly show the action with sound marks; the
    # rock and the book look still with no marks.
    xs = [106, 306, 506]
    ys = [490, 300]
    for i, (name, label) in enumerate(P1_ITEMS):
        _pic_label(pdf, img(name), xs[i % 3], ys[i // 3],
                   160, 110, label)
    draw_footer(pdf)
    pdf.showPage()
    pdf.save()


# ---------------------------------------------------------------------------
# Page 2 -- What Vibrates to Make a Sound? (match)
# ---------------------------------------------------------------------------

def build_p2_page(path):
    pdf = canvas.Canvas(path, pagesize=(PAGE_WIDTH, PAGE_HEIGHT))
    _header(pdf)
    _page_title(pdf, "What Vibrates to Make a Sound?", None,
                P2_INSTRUCTION)
    img = lambda name: os.path.join(IMG_DIR, name)
    # Three picture rows on the left, three action panels on
    # the right. The actions are shuffled top to bottom (pull
    # it and let it go, flick it, hit it) so the lines are not
    # all horizontal: drum goes to hit it, rubber band goes to
    # pull it and let it go, ruler goes to flick it.
    ys = [520, 400, 280]
    for i, (name, label) in enumerate(P2_ITEMS):
        _pic_label(pdf, img(name), 150, ys[i], 130, 90, label)
    for action, cy in zip(P2_ACTIONS, ys):
        _panel(pdf, 380, cy - 22, 180, 44)
        _fit(action, "Helvetica-Bold", 13, 164, "action phrase")
        pdf.setFillColor(NAVY)
        pdf.setFont("Helvetica-Bold", 13)
        pdf.drawCentredString(470, cy - 5, action)
    # The finishing sentence, with the two words to choose
    # from in parentheses. The child circles the right one.
    _fit(P2_SENTENCE, "Helvetica-Bold", 13, 532, "P2 sentence")
    pdf.setFillColor(NAVY)
    pdf.setFont("Helvetica-Bold", 13)
    pdf.drawCentredString(PAGE_WIDTH / 2, 185, P2_SENTENCE)
    draw_footer(pdf)
    pdf.showPage()
    pdf.save()


# ---------------------------------------------------------------------------
# Page 3 -- How Does Sound Travel? (draw the arrows)
# ---------------------------------------------------------------------------

def build_p3_page(path):
    pdf = canvas.Canvas(path, pagesize=(PAGE_WIDTH, PAGE_HEIGHT))
    _header(pdf)
    _page_title(pdf, "How Does Sound Travel?", None,
                P3_INSTRUCTION)
    # One wide travel diagram in the textbook's vector style.
    # A drum on the left, a faint dotted pathway through the
    # air, wavefronts travelling right, and "To our ears" at
    # the end of the path. No face or ear is drawn anywhere.
    # Refresh v2: the three double-headed arrows that sat
    # beneath the wavefronts in refresh v1 are removed, so
    # the dotted line is blank for the child to draw
    # right-pointing arrows along it. Drum, dotted path and
    # wave curves are exact refresh v1.
    cy = 400
    # Plain watercolor drum (approved textbook asset, no
    # baked-in marks). Taller/narrower than the vector drum:
    # w=78 gives h=85.3, top 445.6, bottom 360.4, right edge
    # 159, so the dotted path still starts clear at x=175 and
    # the label stays at its original y=352.
    _plain_img(pdf, PLAIN_DRUM, 120, 403, w=78)
    _label(pdf, "drum", 120, cy - 32 - 16)
    # The dotted pathway the child draws arrows along, from
    # the drum to the end of the wave path.
    _dotted_path(pdf, 175, cy, 460, cy)
    # Three wavefronts on the pathway, travelling right.
    for x in (230, 310, 390):
        _wavefront(pdf, x, cy, h=70, bulge=16)
    _label(pdf, "air", 310, cy + 52)
    _label(pdf, "To our ears", 510, cy, size=12)
    # The reading line below the diagram.
    _fit(P3_READING, "Helvetica-Bold", 13, 532, "P3 reading")
    pdf.setFillColor(NAVY)
    pdf.setFont("Helvetica-Bold", 13)
    pdf.drawCentredString(PAGE_WIDTH / 2, 260, P3_READING)
    draw_footer(pdf)
    pdf.showPage()
    pdf.save()


# ---------------------------------------------------------------------------
# Page 4 -- Loud or Soft? High or Low? (circle)
# ---------------------------------------------------------------------------

def build_p4_page(path):
    pdf = canvas.Canvas(path, pagesize=(PAGE_WIDTH, PAGE_HEIGHT))
    _header(pdf)
    _page_title(pdf, "Loud or Soft? High or Low?", None,
                P4_INSTRUCTION)
    # --- Part A: Loud or Soft ---
    pdf.setFillColor(TEAL)
    pdf.setFont("Helvetica-Bold", 13)
    pdf.drawString(40, 560, P4_PART_A)
    # Drum 1 is hit hard: LARGE sound marks, and it is loud.
    # Drum 2 is touched softly: SMALL sound marks, and it is
    # soft. Larger and smaller marks are correct here because
    # size shows loudness.
    # Plain drums, w=68 (h=74.3, top 483.2, bottom 408.8):
    # both arc sets keep their exact original centres, radii
    # and angles, and even the small soft arcs (lowest point
    # y=486.8) stay clear above the drumhead. Arc size alone
    # still encodes loud (large) vs soft (small).
    _plain_img(pdf, PLAIN_DRUM, 180, 446, w=68)
    _sound_arcs(pdf, 180, 482, [30, 46], 20, 160)
    _plain_img(pdf, PLAIN_DRUM, 430, 446, w=68)
    _sound_arcs(pdf, 430, 482, [14, 21], 20, 160)
    for cx, word in ((140, "loud"), (220, "soft")):
        _choice_word(pdf, word, cx, 385, w=75, h=38)
    for cx, word in ((390, "loud"), (470, "soft")):
        _choice_word(pdf, word, cx, 385, w=75, h=38)
    # --- Part B: High or Low ---
    pdf.setFillColor(TEAL)
    pdf.setFont("Helvetica-Bold", 13)
    pdf.drawString(40, 330, P4_PART_B)
    # A small bird makes a high sound; a big drum makes a low
    # sound. The sound marks are the SAME size for both
    # (identical medium arcs), so nothing implies high means
    # loud or low means quiet. High and low are told apart
    # only by the pictures themselves.
    # Plain small bird, h=58 (image w=66.7; the subject fills
    # x 282-992 of 1000, so image cx=171 centres the subject
    # at x=180 under its arcs; subject top y=259, bottom 209).
    # Big plain drum w=84 (h=91.9, top 280.9, bottom 189.1),
    # clearly bigger than the bird, as before. Both arc sets
    # keep exact original centres and identical radii
    # [22, 33], so high/low is told apart only by picture.
    _plain_img(pdf, PLAIN_BIRD, 171, 238, h=58)
    _sound_arcs(pdf, 180, 262, [22, 33], 20, 160)
    _plain_img(pdf, PLAIN_DRUM, 430, 235, w=84)
    _sound_arcs(pdf, 430, 279, [22, 33], 20, 160)
    for cx, word in ((140, "high"), (220, "low")):
        _choice_word(pdf, word, cx, 160, w=75, h=38)
    for cx, word in ((390, "high"), (470, "low")):
        _choice_word(pdf, word, cx, 160, w=75, h=38)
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
    pdf.drawString(40, 560, "Part A")
    # Q1: which picture makes a sound? The bell is first.
    _fit(P5_Q1, "Helvetica-Bold", 12, 532, "Part A Q1")
    pdf.setFillColor(NAVY)
    pdf.setFont("Helvetica-Bold", 12)
    pdf.drawString(40, 540, P5_Q1)
    for (name, label), cx in zip(P5_Q1_ITEMS, [130, 306, 482]):
        # Refresh v2: the book cell (cx 482, same 90x65 box,
        # same label) uses the recognizable closed red
        # storybook reused from Light and Materials Practice
        # instead of the unclear flat book.jpg. Bell and rock
        # keep their exact refresh v1 pictures.
        path = BOOK_CLOSED if label == "book" else img(name)
        _pic_label(pdf, path, cx, 495, 90, 65, label,
                   label_size=11)
    # Q2: what does sound travel through? The word bank is
    # drum, air, bird, so the answer sits in the middle.
    _fit(P5_Q2, "Helvetica-Bold", 12, 532, "Part A Q2")
    pdf.setFillColor(NAVY)
    pdf.setFont("Helvetica-Bold", 12)
    pdf.drawString(40, 420, P5_Q2)
    for word, cx in zip(P5_Q2_WORDS, [130, 306, 482]):
        _choice_word(pdf, word, cx, 380)
    # Q3: what sound does a small bird make? The words are
    # low then high, so the answer sits on the right.
    _fit(P5_Q3, "Helvetica-Bold", 12, 532, "Part A Q3")
    pdf.setFillColor(NAVY)
    pdf.setFont("Helvetica-Bold", 12)
    pdf.drawString(40, 300, P5_Q3)
    for word, cx in zip(P5_Q3_WORDS, [200, 412]):
        _choice_word(pdf, word, cx, 260)
    # --- Part B ---
    pdf.setFillColor(TEAL)
    pdf.setFont("Helvetica-Bold", 13)
    pdf.drawString(40, 210, "Part B")
    _fit(P5_PART_B, "Helvetica-Bold", 12, 532, "Part B sentence")
    pdf.setFillColor(NAVY)
    pdf.setFont("Helvetica-Bold", 12)
    pdf.drawString(40, 190, P5_PART_B)
    # A drum pre-drawn in the centre. Plenty of empty space
    # on both sides for the child to draw curved sound marks
    # leaving the drum.
    # Plain drum, no baked-in marks, w=80 (h=87.5, top 170.7,
    # bottom 83.3, x 266-346): blank drawing space remains on
    # both sides for the child to draw the sound marks.
    _plain_img(pdf, PLAIN_DRUM, 306, 127, w=80)
    draw_footer(pdf)
    pdf.showPage()
    pdf.save()


# ---------------------------------------------------------------------------
# Parent Guide (separate 1-page PDF, never bundled with the student pages)
# ---------------------------------------------------------------------------

GUIDE_TITLE = "How to Use This Pack"
GUIDE_INTRO = ("Read the textbook together first, or remind "
               "your child of the key ideas: sound is made "
               "when something vibrates, and sound travels "
               "through the air to our ears. Point to the "
               "pictures and talk about them. Let your child "
               "try first, and give a hint only when stuck. "
               "Praise every good try.")
GUIDE_SECTIONS = [
    ("How to help", [
        "Page 1: Ask your child to name each picture first. "
        "Then let your child circle the pictures that show "
        "a sound. The bell rings, the dog barks, the bird "
        "sings, and the drum is being hit. The rock and the "
        "book sit still and quiet.",
        "Page 2: Let your child draw a line from each picture "
        "to what we do to make it vibrate. Then read the "
        "sentence together and let your child circle the "
        "word that finishes it.",
        "Page 3: Trace the dotted line together first. Then "
        "let your child draw the arrows from the drum "
        "through the air to our ears.",
        "Page 4: For Part A, ask: Which drum is louder? For "
        "Part B, ask: Which sound is higher, the bird or "
        "the drum? Then let your child circle the word.",
        "Page 5: Let your child try Part A first. For Part B, "
        "let your child draw curved sound marks leaving "
        "the drum on both sides.",
    ]),
    ("What your child learns", [
        "Your child learns to name things that make sounds, "
        "to show that vibrating objects make sounds, to "
        "follow how sound travels through the air to our "
        "ears, and to tell loud from soft and high from low.",
    ]),
    ("Answers", [
        ("Page 1", "Bell, dog, bird, and drum show a sound. "
                   "Rock and book do not."),
        ("Page 2", "Drum to hit it. Rubber band to pull it "
                   "and let it go. Ruler to flick it. The "
                   "sentence ends with stops."),
        ("Page 3", "Arrows go along the dotted line from the "
                   "drum through the air to our ears. Sound "
                   "travels through the air."),
        ("Page 4", "Part A: the first drum is loud, the "
                   "second drum is soft. Part B: the bird is "
                   "high, the drum is low."),
        ("Page 5", "Part A: 1. The bell. 2. Air. 3. High. "
                   "Part B: any reasonable curved sound marks "
                   "leaving the drum on both sides."),
    ]),
    ("If your child finds it hard", [
        "Page 1: Point to each picture and ask: Is it making "
        "a sound right now? Can you see the sound marks?",
        "Page 2: Act out each action together: hit a drum, "
        "pull a rubber band, flick a ruler. Then match them.",
        "Page 3: Trace one part of the dotted line together, "
        "then let your child do the rest.",
        "Page 4: Clap loudly, then softly. Hum a high note, "
        "then a low note. Then let your child circle.",
        "Page 5: Let your child point or say the answer. You "
        "can circle it.",
    ]),
    ("Try this next: Rubber Band Box", [
        "Stretch a rubber band around a small empty box. "
        "Pull it and let it go. Watch it move back and "
        "forth and listen to the sound. Try a thick rubber "
        "band and a thin one. Ask: What is moving? What "
        "happens when it stops moving? An adult helps "
        "stretch the band. Do not snap it near faces. Do "
        "not put rubber bands in mouths. Bonus game: close "
        "your eyes and name three sounds you hear around "
        "the house.",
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
        "Grade 1 Science: Sound and Vibrations Practice. "
        "For parents, not for the child.")
    draw_footer(pdf)
    pdf.showPage()
    pdf.save()


PAGE_SLUGS = ["what-makes-a-sound",
              "what-vibrates-to-make-a-sound",
              "how-does-sound-travel",
              "loud-or-soft-high-or-low",
              "show-what-you-know"]


def _single_name(i):
    return ("sound-and-vibrations-practice-refresh-v2-p%d-%s.pdf"
            % (i + 1, PAGE_SLUGS[i]))


def main():
    from pypdf import PdfReader, PdfWriter
    os.makedirs(OUT_DIR, exist_ok=True)
    for p in [PLAIN_DRUM, PLAIN_BIRD, BOOK_SOURCE] + [
            os.path.join(IMG_DIR, n) for n in
            ("bell.jpg", "rock.jpg", "book.jpg")]:
        assert os.path.exists(p), "missing image: %s" % p
    _prepare_closed_book()
    _fit(TITLE, "Helvetica-Bold", 18, 318, "header title")
    _fit(SUBTITLE, "Helvetica-Bold", 12, 318, "header subtitle")

    # Untouched Pages 1, 2, 4 and Parent Guide: byte-for-byte
    # copies of the refresh v1 files (Page 4 approved as-is
    # on 2026-12-12).
    copies = {
        0: "sound-and-vibrations-practice-refresh-v1-p1-"
           "what-makes-a-sound.pdf",
        1: "sound-and-vibrations-practice-refresh-v1-p2-"
           "what-vibrates-to-make-a-sound.pdf",
        3: "sound-and-vibrations-practice-refresh-v1-p4-"
           "loud-or-soft-high-or-low.pdf",
    }
    singles = []
    for i in range(5):
        dst = os.path.join(OUT_DIR, _single_name(i))
        if i in copies:
            shutil.copyfile(os.path.join(OUT_DIR, copies[i]), dst)
        singles.append(dst)
    guide_src = os.path.join(
        OUT_DIR,
        "sound-and-vibrations-practice-refresh-v1-parent-guide.pdf")
    guide = os.path.join(
        OUT_DIR,
        "sound-and-vibrations-practice-refresh-v2-parent-guide.pdf")
    shutil.copyfile(guide_src, guide)

    # Changed Pages 3 and 5 rebuilt as singles. Page 4 is
    # the byte-for-byte refresh v1 copy above, not rebuilt.
    build_p3_page(singles[2])
    build_p5_page(singles[4])

    # Bundle assembled losslessly from the five singles.
    bundle = os.path.join(
        OUT_DIR, "sound-and-vibrations-practice-refresh-v2.pdf")
    writer = PdfWriter()
    for p in singles:
        for page in PdfReader(p).pages:
            writer.add_page(page)
    with open(bundle, "wb") as f:
        writer.write(f)

    # 300 dpi previews of the changed pages, from the bundle,
    # under new filenames (her app caches same-name files).
    for i in (3, 5):
        subprocess.run(
            ["pdftoppm", "-png", "-r", "300", "-f", str(i),
             "-l", str(i), "-singlefile", bundle,
             os.path.join(
                 OUT_DIR,
                 "book3-practice-refresh-v2-page-%d" % i)],
            check=True)

    for name in [os.path.basename(bundle)] + \
            [_single_name(i) for i in range(5)] + \
            [os.path.basename(guide)] + \
            ["book3-practice-refresh-v2-page-%d.png" % i
             for i in (3, 5)] + \
            [os.path.basename(BOOK_CLOSED)]:
        path = os.path.join(OUT_DIR, name)
        print("%s %d bytes sha256 %s"
              % (name, os.path.getsize(path), _sha256(path)))

    # Text guards: no em/en dash, no standards codes, and the
    # approved fragments on the changed pages.
    for name in [os.path.basename(bundle), os.path.basename(guide)]:
        text = " ".join(
            (p.extract_text() or "")
            for p in PdfReader(os.path.join(OUT_DIR, name)).pages)
        assert "\u2014" not in text, "em dash in %s" % name
        assert "\u2013" not in text, "en dash in %s" % name
        for code in ("PS4", "SL.1", "L.1", "RI.1", "RL.1"):
            assert code not in " ".join(text.split()), \
                "standards code %r in %s" % (code, name)
    pages = [" ".join((PdfReader(bundle).pages[i].extract_text()
                       or "").split()) for i in range(5)]
    for frag in P3_INSTRUCTION + [P3_READING, "drum", "air",
                                  "To our ears"]:
        assert frag in pages[2], "Page 3 fragment missing: %r" % frag
    for frag in P4_INSTRUCTION + [P4_PART_A, P4_PART_B,
                                  "loud", "soft", "high", "low"]:
        assert frag in pages[3], "Page 4 fragment missing: %r" % frag
    for frag in P5_INSTRUCTION + ["Part A", "Part B", P5_Q1,
                                  P5_Q2, P5_Q3, P5_PART_B,
                                  "bell", "rock", "book"] + \
            P5_Q2_WORDS + P5_Q3_WORDS:
        assert frag in pages[4], "Page 5 fragment missing: %r" % frag
    print("text checks: clean")


if __name__ == "__main__":
    main()
