#!/usr/bin/env python3
"""Build the REFRESHED v3 Grade 1 Science mini-textbook: Sound and Vibrations.

Visual refresh v3: identical to refresh v2 except three targeted
corrections approved 2026-12-11 (Pages 1, 2, 6, 7 approved as-is):
(1) Page 3 vibration arrow moved down so its lower tip sits right
above the drumhead; (2) Page 4 rubber band replaced with
rubber-band-box-v3.jpg, a thick tan rubber band stretched taut
lengthwise across the open top of a small wooden box, its two
strands clear against the hollow interior; (3) Page 5 double-headed
air arrows replaced with right-pointing directional arrows from the
drum toward the listener, plus a small watercolor ear (ear-v3.jpg,
flipped so the ear opening faces the incoming sound) at the right
end of the wave path, with the 'To our ears' label below it.
Unchanged pages 1, 2, 6, 7 are reused byte-identically: their v3
per-page PDFs are copies of the v2 singles and the bundle is
assembled with pypdf from those v2 singles plus the newly rendered
Pages 3, 4, 5.

Book 3 of the Grade 1 Science Mini-Textbook Series (RCS Waves: Light & Sound).
Clean, traditional elementary textbook layout. All illustrations are
vector-drawn with reportlab primitives. No raster images, no AI art, no
worksheet header/logo.

Illustration style (one consistent, restrained educational style, copied
from Books 1 and 2): every single closed shape carries a navy outline at
one consistent stroke weight, flat palette (navy, gold, teal, warm
neutrals), no decorative elements. Sound is shown with curved sound
marks (arcs) leaving a vibrating object. No human faces are drawn; one small ear appears on Page 5. Page 2 shows the bell, the dog and the
bird in one neat row. Page 5 shows the sound travelling through the
air as a row of wavefronts, with small vibration marks in the air to
show the air vibrates too, ending in a small 'To our ears' label.
Page 7 shows a centered drum with sound waves extending outward on
both sides. Page 6 keeps
loud/soft separate from high/low: larger/smaller sound marks are used for
loudness ONLY, and the bird and the drum in the high/low panel share
sound marks of exactly the same size, so high is never shown as quiet
and low is never shown as loud.

The layout helpers (heading, body, footer, labels) are reused from
Book 2: a new book changes the CONTENT below and its illustration
functions, not the layout engine.
"""

import hashlib
import math
import os
import shutil
import subprocess

from pypdf import PdfReader, PdfWriter
from reportlab.lib.colors import HexColor
from reportlab.lib.pagesizes import LETTER
from reportlab.lib.styles import ParagraphStyle
from reportlab.pdfbase.pdfmetrics import stringWidth
from reportlab.pdfgen import canvas
from reportlab.platypus import Paragraph

OUT_DIR = os.path.expanduser("~/workspace/your_files/sound-and-vibrations")
BUNDLE = os.path.join(OUT_DIR, "sound-and-vibrations-refresh-v3.pdf")
ILLUS_DIR = os.path.join(OUT_DIR, "illustrations-refresh")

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
BROWN = HexColor("#8B5A2B")
DOG_BROWN = HexColor("#B07A45")
WOOD_LIGHT = HexColor("#E9C46A")
BOX_CREAM = HexColor("#E8DCC8")

STROKE = 2.0  # one consistent outline weight for every illustration

TITLE_FONT = "Helvetica-Bold"
BODY_FONT = "Helvetica"

BODY_STYLE = ParagraphStyle(
    "body", fontName=BODY_FONT, fontSize=18, leading=27,
    textColor=INK, alignment=0, spaceAfter=0)

SUB_STYLE = ParagraphStyle(
    "sub", fontName=TITLE_FONT, fontSize=20, leading=26,
    textColor=NAVY, alignment=0, spaceAfter=0)


# ---------------------------------------------------------------------------
# Approved teaching text, verbatim. Vocabulary words are wrapped in <b>.
# ---------------------------------------------------------------------------

P2_SENTENCES = [
    "<b>Sound</b> is what we hear.",
    "We hear sounds all around us.",
    "A bell rings. A dog barks. A bird sings.",
    "We hear sounds with our <b>ears</b>.",
]

P3_SENTENCES = [
    "Sound is made when something <b>vibrates</b>.",
    "To <b>vibrate</b> means to move back and forth very fast.",
    "This fast back and forth movement is called a <b>vibration</b>.",
    "When something vibrates, it makes a sound.",
    "When it stops vibrating, the sound stops.",
]

P4_SENTENCES = [
    "Many things vibrate to make sounds.",
    "A drum makes a sound when we hit it. "
    "Its top moves up and down very fast.",
    "A rubber band makes a sound when we pull it and let it go. "
    "It moves back and forth very fast.",
    "A ruler makes a sound when we hold it on the edge of a desk and "
    "flick it. It moves up and down very fast.",
]

P5_SENTENCES = [
    "Sound travels through the air to our ears.",
    "When a drum vibrates, it makes the air around it vibrate too.",
    "The sound moves through the air to our ears.",
    "Our ears hear the sound.",
    "We can hear a sound that is near. "
    "We can hear a sound that is far away too.",
]

P6A_SENTENCES = [
    "A <b>loud</b> sound is a strong sound.",
    "A <b>soft</b> sound is a quiet sound.",
    "When we hit a drum hard, it makes a loud sound.",
    "When we hit a drum softly, it makes a soft sound.",
]

P6B_SENTENCES = [
    "Sounds can be high or low.",
    "A small bird makes a <b>high</b> sound.",
    "A big drum makes a <b>low</b> sound.",
]

P7_FACTS = [
    "Sound is what we hear.",
    "Sound is made when something vibrates.",
    "A vibration is a fast back and forth movement.",
    "Sound travels through the air to our ears.",
    "Sounds can be loud or soft, high or low.",
]

PAGE_NAMES = [
    "p1-cover",
    "p2-what-is-sound",
    "p3-how-vibrations-make-sound",
    "p4-vibrating-objects",
    "p5-how-sound-travels-to-our-ears",
    "p6-loud-and-soft-high-and-low",
    "p7-remember-these-facts",
]

# Sound-mark sizes. Loudness is shown by size ONLY in the Page 6 top
# panel. The medium size is shared by the bird and the drum in the
# Page 6 bottom panel, so high and low are never shown as quiet/loud.
MARKS_LOUD = [30, 46]
MARKS_MEDIUM = [22, 33]
MARKS_SOFT = [14, 21]


# ---------------------------------------------------------------------------
# Drawing helpers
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


def _single_arrow(c, x1, y1, x2, y2, color=NAVY, width=1.5, head=8):
    """A straight line with a filled triangle arrowhead at the far end
    only. Used to show the direction sound travels."""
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


def _bell(c, cx, cy, s=1.0):
    """A small bell: a gold dome with a rim, a clapper, and a handle loop."""
    p = c.beginPath()
    p.moveTo(cx - 18 * s, cy - 8 * s)
    p.lineTo(cx - 13 * s, cy + 10 * s)
    p.curveTo(cx - 10 * s, cy + 20 * s, cx + 10 * s, cy + 20 * s,
              cx + 13 * s, cy + 10 * s)
    p.lineTo(cx + 18 * s, cy - 8 * s)
    p.close()
    c.setFillColor(GOLD)
    c.setStrokeColor(NAVY)
    c.setLineWidth(STROKE)
    c.drawPath(p, stroke=1, fill=1)
    c.setStrokeColor(NAVY)
    c.setLineWidth(1.5)
    c.line(cx - 18 * s, cy - 8 * s, cx + 18 * s, cy - 8 * s)
    c.setFillColor(GOLD_DARK)
    c.circle(cx, cy - 13 * s, 4 * s, stroke=0, fill=1)
    c.setStrokeColor(NAVY)
    c.line(cx, cy + 19 * s, cx, cy + 23 * s)
    c.circle(cx, cy + 27 * s, 4 * s, stroke=1, fill=0)


def _dog(c, cx, cy, s=1.0):
    """A small dog in side view, facing right."""
    c.setFillColor(DOG_BROWN)
    c.setStrokeColor(NAVY)
    c.setLineWidth(STROKE)
    c.ellipse(cx - 24 * s, cy - 12 * s, cx + 14 * s, cy + 10 * s,
              stroke=1, fill=1)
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
    c.setStrokeColor(NAVY)
    c.setLineWidth(2.5)
    for lx in (-18, -8, 2, 10):
        c.line(cx + lx * s, cy - 11 * s, cx + lx * s, cy - 22 * s)
    p = c.beginPath()
    p.moveTo(cx - 22 * s, cy + 2 * s)
    p.curveTo(cx - 30 * s, cy + 8 * s, cx - 30 * s, cy + 16 * s,
              cx - 24 * s, cy + 20 * s)
    c.setLineWidth(2)
    c.drawPath(p, stroke=1, fill=0)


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


def _rubber_band(c, cx, cy, s=1.0):
    """A rubber band stretched around a small box."""
    c.setFillColor(BOX_CREAM)
    c.setStrokeColor(NAVY)
    c.setLineWidth(STROKE)
    c.rect(cx - 22 * s, cy - 15 * s, 44 * s, 30 * s, stroke=1, fill=1)
    c.setStrokeColor(NAVY)
    c.setLineWidth(3)
    c.ellipse(cx - 32 * s, cy - 7 * s, cx + 32 * s, cy + 7 * s,
              stroke=1, fill=0)


def _rot_rect(c, cx, cy, w, h, angle_deg, fill):
    """A rectangle centred at (cx, cy), rotated by angle_deg (counter-
    clockwise). Returns the four corner points."""
    rad = math.radians(angle_deg)
    ca, sa = math.cos(rad), math.sin(rad)
    hw, hh = w / 2, h / 2
    pts = [(cx + x * ca - y * sa, cy + x * sa + y * ca)
           for x, y in ((-hw, -hh), (hw, -hh), (hw, hh), (-hw, hh))]
    p = c.beginPath()
    p.moveTo(*pts[0])
    for pt in pts[1:]:
        p.lineTo(*pt)
    p.close()
    c.setFillColor(fill)
    c.setStrokeColor(NAVY)
    c.setLineWidth(STROKE)
    c.drawPath(p, stroke=1, fill=1)
    return pts


def _ruler_and_desk(c, cx, cy):
    """A ruler held on the edge of a desk, its free end up. Returns the
    (x, y) of the free end, for the vibration arrow and sound marks."""
    # Desk: a horizontal top surface and a vertical side at the edge.
    c.setStrokeColor(NAVY)
    c.setLineWidth(2)
    c.line(cx - 70, cy - 12, cx - 5, cy - 12)
    c.line(cx - 5, cy - 12, cx - 5, cy - 48)
    # Ruler: 80 long, 11 high, angled 14 degrees up, centred so its left
    # end rests on the desk and its free end sticks out past the edge.
    rcx, rcy, ang = cx + 12, cy + 2, 14
    _rot_rect(c, rcx, rcy, 80, 11, ang, WOOD_LIGHT)
    # Tick marks across the ruler, perpendicular to its long edge.
    rad = math.radians(ang)
    ca, sa = math.cos(rad), math.sin(rad)
    # Perpendicular (pointing up from the ruler surface).
    px, py = -sa, ca
    c.setStrokeColor(NAVY)
    c.setLineWidth(1)
    for t in (-0.38, -0.19, 0.0, 0.19, 0.38):
        mx = rcx + t * 80 * ca
        my = rcy + t * 80 * sa
        # Tick runs from the top edge inward by 5pt.
        x0, y0 = mx + px * 5.5, my + py * 5.5
        x1, y1 = mx + px * 0.5, my + py * 0.5
        c.line(x0, y0, x1, y1)
    # Free end (right end centreline).
    fx = rcx + 40 * ca
    fy = rcy + 40 * sa
    return fx, fy


_IMG_CACHE = {}


def _img(c, name, cx=None, cy=None, w=None, h=None, bottom=None, right=None):
    """Draw a whitened/trimmed JPEG illustration. Specify w or h; position
    by centre (cx, cy), or by bottom/right edge. Returns (x, y, w, h)."""
    from PIL import Image
    if name not in _IMG_CACHE:
        _IMG_CACHE[name] = Image.open(os.path.join(ILLUS_DIR, name)).size
    iw, ih = _IMG_CACHE[name]
    if w is None:
        w = h * iw / ih
    if h is None:
        h = w * ih / iw
    x = (right - w) if right is not None else (cx - w / 2)
    y = bottom if bottom is not None else (cy - h / 2)
    c.drawImage(os.path.join(ILLUS_DIR, name), x, y, width=w, height=h,
                preserveAspectRatio=True, mask=None)
    return x, y, w, h


def _label(c, text, cx, y, size=13.5):
    c.setFillColor(NAVY)
    c.setFont(TITLE_FONT, size)
    c.drawCentredString(cx, y, text)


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
        "Learning Made Simple | Sound and Vibrations | Page %d" % page_no)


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
    c.drawCentredString(PAGE_W / 2, 600, "Sound and Vibrations")
    c.setFillColor(INK)
    c.setFont(BODY_FONT, 18)
    c.drawCentredString(PAGE_W / 2, 560, "A Grade 1 Science Book")
    c.setStrokeColor(NAVY)
    c.setLineWidth(1.2)
    c.line(PAGE_W / 2 - 60, 538, PAGE_W / 2 + 60, 538)
    # A drum with curved sound marks leaving it on both sides and above.
    # The marks sit well outside the drum, so they read as sound leaving
    # it, not as circles drawn on it.
    _img(c, "drum-plain-v2.jpg", cx=PAGE_W / 2, cy=380, w=117)
    _sound_arcs(c, PAGE_W / 2, 380, [88, 108], -55, 55)
    _sound_arcs(c, PAGE_W / 2, 380, [88, 108], 125, 235)
    _sound_arcs(c, PAGE_W / 2, 380, [88, 108], 25, 155)
    c.setFillColor(GRAY)
    c.setFont(BODY_FONT, 14)
    c.drawCentredString(PAGE_W / 2, 100, "Learning Made Simple")
    c.showPage()


def _page2(c):
    _heading(c, "What Is Sound?")
    _body(c, P2_SENTENCES, 664)
    # Three sound makers in one neat even row across the lower section,
    # left to right in the order the text names them: bell, dog, bird.
    # Each has its label below it and simple sound-wave marks above it.
    # No child, no face, no ear.
    # Reused practice pictures carry baked-in sound marks; no vector
    # arcs on this page (no loud/soft encoding here). Bottoms aligned.
    _img(c, "bell-v2.jpg", cx=132, bottom=205, w=132)
    _img(c, "dog-v2.jpg", cx=306, bottom=205, w=150)
    _img(c, "bird-v2.jpg", cx=480, bottom=205, w=132)
    _label(c, "bell", 132, 190)
    _label(c, "dog", 306, 190)
    _label(c, "bird", 480, 190)
    _footer(c, 2)
    c.showPage()


def _page3(c):
    _heading(c, "How Vibrations Make Sound")
    _body(c, P3_SENTENCES, 664)
    # A drum: a double-headed arrow above its top shows the fast up and
    # down movement, and curved sound marks leave the drum on both sides.
    _img(c, "drum-plain-v2.jpg", cx=306, cy=230, w=77)  # subject top ~270, below arrow
    _double_arrow(c, 306, 275, 306, 311)
    _sound_arcs(c, 306, 235, [64, 80], -45, 45)
    _sound_arcs(c, 306, 235, [64, 80], 135, 225)
    _label(c, "vibration", 306, 165)
    _footer(c, 3)
    c.showPage()


def _page4(c):
    _heading(c, "Vibrating Objects")
    _body(c, P4_SENTENCES, 664, space_after=18)
    # Three small labeled pictures in a row, each with a double-headed
    # arrow showing the movement and curved sound marks.
    # (1) Drum: hit, top moves up and down.
    _img(c, "drum-plain-v2.jpg", cx=124, cy=215, w=62)
    _double_arrow(c, 124, 258, 124, 292)
    _sound_arcs(c, 124, 215, [48, 62], -45, 45)
    _sound_arcs(c, 124, 215, [48, 62], 135, 225)
    _label(c, "drum", 124, 140)
    # (2) Rubber band: pulled and let go, moves back and forth.
    _img(c, "rubber-band-box-v3.jpg", cx=306, cy=215, w=70)
    _double_arrow(c, 276, 256, 336, 256)
    _sound_arcs(c, 306, 215, [38, 50], -45, 45)
    _sound_arcs(c, 306, 215, [38, 50], 135, 225)
    _label(c, "rubber band", 306, 140)
    # (3) Ruler: held on a desk edge and flicked, moves up and down.
    # Ruler picture: complete desk in frame; free (right) end of the
    # ruler at x=509, y=238 (tip pixel 862,62 of 880x548); arrow/arcs there.
    _img(c, "ruler-desk-v2.jpg", right=512, bottom=158, w=144)
    fx, fy = 509, 238
    _double_arrow(c, fx, fy + 10, fx, fy + 40)
    _sound_arcs(c, fx, fy, [30, 42], -55, 55)
    _label(c, "ruler", 488, 140)
    _footer(c, 4)
    c.showPage()


def _page5(c):
    _heading(c, "How Sound Travels to Our Ears")
    _body(c, P5_SENTENCES, 664)
    # A drum on the left, curved sound marks leaving it, then a row of
    # wavefronts travelling through the air toward the right. Small
    # Right-pointing arrows below the wavefronts show the direction
    # the sound travels, ending at a small ear at the right end of
    # the wave path with the "To our ears" label below it.
    _img(c, "drum-plain-v2.jpg", cx=120, cy=250, w=63)
    _sound_arcs(c, 120, 250, [48, 62], -45, 45)
    for x in (215, 285, 355, 425):
        _wavefront(c, x, 250, h=80, bulge=18)
    _single_arrow(c, 232, 192, 258, 192, head=8, width=1.5)
    _single_arrow(c, 302, 192, 328, 192, head=8, width=1.5)
    _single_arrow(c, 372, 192, 398, 192, head=8, width=1.5)
    # Ear at the right end of the wave path, opening facing the
    # incoming sound; a short arrow connects the last wavefront to it.
    _img(c, "ear-v3.jpg", cx=506, cy=250, h=82)
    _single_arrow(c, 450, 250, 472, 250, head=8, width=1.5)
    _label(c, "drum", 120, 185)
    _label(c, "air", 306, 305)
    _label(c, "To our ears", 506, 190)
    _footer(c, 5)
    c.showPage()


def _page6(c):
    _heading(c, "Loud and Soft, High and Low")
    y = 664
    # Page 6 carries more text than any other page (two sections, seven
    # sentences), so its gaps are a little tighter than the book's usual
    # spacing, leaving room for both illustration panels below.
    for style, s, gap in (
            (SUB_STYLE, "Loud and Soft Sounds", 6),
            (BODY_STYLE, P6A_SENTENCES[0], 10),
            (BODY_STYLE, P6A_SENTENCES[1], 10),
            (BODY_STYLE, P6A_SENTENCES[2], 10),
            (BODY_STYLE, P6A_SENTENCES[3], 10),
            (SUB_STYLE, "High and Low Sounds", 6),
            (BODY_STYLE, P6B_SENTENCES[0], 10),
            (BODY_STYLE, P6B_SENTENCES[1], 10),
            (BODY_STYLE, P6B_SENTENCES[2], 10)):
        p = Paragraph(s, style)
        w, h = p.wrap(CONTENT_W, 1000)
        y -= h
        p.drawOn(c, MARGIN, y)
        y -= gap
    # Top panel (loud and soft): a drum hit hard with LARGE sound marks,
    # and the same drum touched softly with SMALL sound marks. Size shows
    # loudness here, and only here. The marks are centred just above each
    # drumhead, so they read as sound leaving the drum, not as marks drawn
    # on it, and they stay clear of the text above.
    _img(c, "drum-plain-v2.jpg", cx=180, cy=250, w=51)
    _sound_arcs(c, 180, 287, MARKS_LOUD, 25, 155)
    _label(c, "loud", 180, 210)
    _img(c, "drum-plain-v2.jpg", cx=430, cy=250, w=51)
    _sound_arcs(c, 430, 287, MARKS_SOFT, 25, 155)
    _label(c, "soft", 430, 210)
    # Bottom panel (high and low): a small bird drawn higher, and a big
    # drum drawn lower. Both share the SAME SIZE medium sound marks, so
    # high is never shown as quiet and low is never shown as loud.
    _img(c, "bird-plain-v2.jpg", cx=180, cy=140, h=58)
    _sound_arcs(c, 180, 162, MARKS_MEDIUM, 25, 155)
    _label(c, "high", 180, 90)
    _img(c, "drum-plain-v2.jpg", cx=430, cy=130, w=65)
    _sound_arcs(c, 430, 168, MARKS_MEDIUM, 25, 155)
    _label(c, "low", 430, 75)
    _footer(c, 6)
    c.showPage()


def _page7(c):
    _heading(c, "Remember These Facts")
    _body(c, P7_FACTS, 664, space_after=24)
    # A centered drum with sound waves extending outward on both
    # sides, symmetric: curved sound marks leave the drum, then a
    # wavefront on each side. No child, no face, no ear.
    _img(c, "drum-plain-v2.jpg", cx=306, cy=220, w=63)
    _sound_arcs(c, 306, 220, [48, 62], -45, 45)
    _sound_arcs(c, 306, 220, [48, 62], 135, 225)
    _wavefront(c, 395, 220, h=64, bulge=15)
    _wavefront(c, 465, 220, h=64, bulge=15)
    _wavefront(c, 217, 220, h=64, bulge=-15)
    _wavefront(c, 147, 220, h=64, bulge=-15)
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
                 + P5_SENTENCES + P6A_SENTENCES + P6B_SENTENCES + P7_FACTS
                 + ["Loud and Soft Sounds", "High and Low Sounds"])


def build():
    os.makedirs(OUT_DIR, exist_ok=True)
    render = os.path.join(OUT_DIR, ".sound-and-vibrations-refresh-v3-render.pdf")
    c = canvas.Canvas(render, pagesize=LETTER)
    _page_cover(c)
    _page2(c)
    _page3(c)
    _page4(c)
    _page5(c)
    _page6(c)
    _page7(c)
    c.save()

    rendered = PdfReader(render)
    assert len(rendered.pages) == 7, "render must have 7 pages"
    # Pages 1, 2, 6, 7 approved unchanged: reuse the v2 per-page PDFs
    # byte-identically (copied as the v3 singles, and used as the
    # bundle pages). Pages 3, 4, 5 come from the new render.
    unchanged = {0, 1, 5, 6}
    writer = PdfWriter()
    for i, name in enumerate(PAGE_NAMES):
        single = os.path.join(
            OUT_DIR, "sound-and-vibrations-%s-refresh-v3.pdf" % name)
        if i in unchanged:
            v2_single = os.path.join(
                OUT_DIR, "sound-and-vibrations-%s-refresh-v2.pdf" % name)
            shutil.copyfile(v2_single, single)
            writer.add_page(PdfReader(v2_single).pages[0])
        else:
            w = PdfWriter()
            w.add_page(rendered.pages[i])
            with open(single, "wb") as f:
                w.write(f)
            writer.add_page(rendered.pages[i])
    with open(BUNDLE, "wb") as f:
        writer.write(f)
    os.remove(render)

    reader = PdfReader(BUNDLE)
    assert len(reader.pages) == 7, "bundle must have 7 pages"

    subprocess.run(["pdftoppm", "-png", "-r", "300", BUNDLE,
                    os.path.join(OUT_DIR, "book3-refresh-v3-page")], check=True)

    # Verbatim text checks: every approved sentence present, no dash.
    text = "\n".join((p.extract_text() or "") for p in reader.pages)
    norm = " ".join(text.split())
    for s in ALL_SENTENCES:
        ps = _plain(s)
        assert ps in norm, "missing approved sentence: %s" % ps
    assert "\u2014" not in text, "em dash found"
    assert "\u2013" not in text, "en dash found"
    # Page 5 refinement: the air vibrates too.
    assert "makes the air around it vibrate too" in norm, \
        "Page 5 air-vibrates wording missing"
    # Page 6 refinement: two clearly separated sections, no pitch.
    assert "Loud and Soft Sounds" in norm
    assert "High and Low Sounds" in norm
    assert "pitch" not in norm, "'pitch' must not appear"
    # No child, face, or ear is drawn anywhere: the "child" label is gone.
    assert "child" not in norm, "'child' must not appear"
    # The only question mark is the Page 2 heading.
    assert text.count("?") == 1, "unexpected question mark count: %d" % (
        text.count("?"))
    # No Book 1/2 content re-taught here.
    for word in ("light", "transparent", "translucent", "opaque", "shadow",
                 "material"):
        assert word not in norm, "Book 1/2 word re-taught: %s" % word
    for p in reader.pages:
        assert float(p.mediabox.width) == 612
        assert float(p.mediabox.height) == 792

    print("built %s %s" % (BUNDLE, _sha8(BUNDLE)))
    for name in PAGE_NAMES:
        path = os.path.join(
            OUT_DIR, "sound-and-vibrations-%s-refresh-v3.pdf" % name)
        print("  %s %s" % (name, _sha8(path)))


if __name__ == "__main__":
    build()
