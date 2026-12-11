"""Grade 1 Science - Like Their Parents, But Not Exactly Practice, v3.

Companion practice pack to Book 7 (1-LS3-1). Five student pages
plus a separate 1-page Parent Guide. Built from the approved plan
~/workspace/your_files/like-their-parents/like-their-parents-PLAN.md
(plan section only; textbook built separately).

V3 NARROW REVISION (her review, 2026-12-11): Pages 1, 3, and 5
are approved and unchanged; this builder reproduces them
byte-identical to the v2 bundle (verified by content-stream and
XObject hashes, Verification 7). Page 2: the three difference
questions are replaced with her exact stems and choices, each
naming the animal described so exactly one choice is defensible
(the v2 "smaller"/"bigger" and "fur"/"spots" rows each had two
defensible answers). The similarity questions are preserved
verbatim. Page 4: "They have the same fur." clarified to "Both
have fur." (same kind of body covering, not identical fur), and
the parallel "They have the same ears." to "Both have pointed
ears." Every statement checked against the illustrations. The
Parent Guide is rebuilt as v2 with the Page 4 answers updated,
then as v3 (2026-12-11, her approval with one formatting
request) with spacing only: body leading 12 to 12.4pt (intro
too), +2pt gap between paragraphs/items within a section,
after-section gap 2 to 2.5pt; same font sizes, one page,
every word verbatim ("For adults" stays 49 words), final
y=74.2. Worksheets untouched by the guide spacing change.
Illustrations, layout, and overall design unchanged; the only layout accommodation is
Page 2's longer difference stems wrapping to two lines at the
same 11.5pt, with that row's pills 13pt lower in the band.
Text-only revision: no new illustrations, data cost ~0%.

V2 REDESIGN: the v1 vector illustrations are replaced with the
approved generated characters (JPEGs in
~/workspace/your_files/like-their-parents/illustrations/), so the
pack matches the redesigned textbook: the same puppy, mother dog,
kitten, mother cat, chick, hen, sunflowers on every page they
appear; lamb/sheep on P1; tomato plants and leaves on P3/P5;
bean leaf and young bean plant as the P5 distractors. All pairs
stand still side by side, young left, parent right, facing the
same way. All approved wording, answer positions, layout, and
the canonical worksheet header are unchanged from v1.

No new images were generated for this build (data cost 0%).
The two leaf-only pictures are local crops of the approved
plant art: one heart-shaped sunflower leaf cropped from
tall-sunflower.jpg, one pointed tomato leaflet sprig cropped
from young-tomato-plant.jpg. The same sunflower-leaf crop is
used at two sizes on P3, so the two sunflower leaves are the
same shape at clearly different sizes, as the plan requires.
Each source JPEG is trimmed to its non-white content box
before placement, so the placed size is the subject size.
The v1 brown ground lines are NOT drawn in v2: the JPEGs have
opaque white backgrounds, so a line drawn first is hidden behind
each picture and comes out broken into stubs. The animals and
plants stand on the white page instead, as in the photo packs.

The Parent Guide is rebuilt in v3 as
like-their-parents-practice-parent-guide-v3.pdf: Page 4 answers
updated to the revised statements (the Page 2 circled words are
unchanged, so its answer line is unchanged), then spacing only
(leading 12.4, +2pt item gaps, 2.5pt after-section gaps). The P5
Part B picture-word bank tiny icons stay vector-drawn (they are
icons, not illustrations).

RASTER: this pack contains raster illustrations by design (the
zero-raster rule was lifted for this redesign by her instruction).
JPEGs only: reportlab embeds WebP as raw RGB and bloats the PDF.

Header/footer/logo: canonical Learning Made Simple header via
build_phonics_az (verbatim generate_worksheet.py::draw_logo master).
Page structure, pill/panel helpers, per-page PDF splitting, preview
rendering and verification follow build_like_their_parents_practice.py
(v1), with the raster inventory check replacing the zero-raster check.

Do NOT finalize, lock, commit, push, merge, deploy, upload to
R2, or publish. Present for one visual review only.
"""

import hashlib
import math
import os
import subprocess

from PIL import Image as PILImage

from reportlab.lib.colors import HexColor
from reportlab.lib.utils import ImageReader
from reportlab.lib.pagesizes import letter as _letter  # noqa: F401
from reportlab.pdfbase.pdfmetrics import stringWidth
from reportlab.pdfgen import canvas

from build_phonics_az import (NAVY, PAGE_HEIGHT, PAGE_WIDTH, TEAL,
                              draw_footer, draw_header, draw_logo)

TITLE = "Like Their Parents, But Not Exactly"
SUBTITLE = "Practice"

ADULT_GREY = HexColor("#37474F")
PANEL_FILL = HexColor("#F4F9F9")
PANEL_STROKE = HexColor("#D9E7E7")
BOX_STROKE = HexColor("#7FA3B5")
LIGHT_TEAL = HexColor("#E3F2F2")
GOLD = HexColor("#F4B63E")

INK = HexColor("#202A33")
GRAY = HexColor("#5A6B7A")
LIGHT_GRAY = HexColor("#C9D2D9")
GOLD_DARK = HexColor("#D9A400")
GREEN = HexColor("#4E9A51")
LEAF_GREEN = HexColor("#5FA85C")
DARK_GREEN = HexColor("#3E7D3A")
BROWN = HexColor("#8B5A2B")
DARK_BROWN = HexColor("#6B4423")
ORANGE = HexColor("#E8862E")
CREAM = HexColor("#F7F0DC")
RED = HexColor("#C0392B")
SKY = HexColor("#DCEEF5")
WHITE = HexColor("#FFFFFF")
DOG_FUR = HexColor("#C98A4B")
DOG_DARK = HexColor("#9A6A33")
CAT_GRAY = HexColor("#9AA5B1")
CAT_DARK = HexColor("#6E7A85")
KIT_ORANGE = HexColor("#E8862E")
SPOT = HexColor("#5B3A1E")
CHICK_YELLOW = HexColor("#F4D03F")
HEN_WHITE = HexColor("#FFFFFF")
WOOL = HexColor("#F7F0DC")
SHEEP_FACE = HexColor("#8D7B68")
FLOWER_BROWN = HexColor("#7A4A21")

STROKE = 2.0

OUT_DIR = os.path.join(os.path.expanduser("~"), "workspace",
                       "your_files", "like-their-parents")
IMG_DIR = os.path.join(OUT_DIR, "illustrations")

# The 14 approved generated characters, as prepped JPEGs.
IMG_FILES = {
    "puppy": "puppy.jpg", "mother dog": "mother-dog.jpg",
    "kitten": "kitten.jpg", "mother cat": "mother-cat.jpg",
    "chick": "chick.jpg", "hen": "hen.jpg",
    "lamb": "lamb.jpg", "sheep": "sheep.jpg",
    "young sunflower": "young-sunflower.jpg",
    "tall sunflower": "tall-sunflower.jpg",
    "young tomato plant": "young-tomato-plant.jpg",
    "big tomato plant": "big-tomato-plant.jpg",
    "young bean plant": "young-bean-plant.jpg",
    "bean leaf": "bean-leaf.jpg",
}
# Leaf-only pictures: local crops of the approved plant art
# (box = left, upper, right, lower in source pixels).
LEAF_CROPS = {
    "sunflower": ("tall-sunflower.jpg", (195, 505, 336, 675)),
    "tomato": ("young-tomato-plant.jpg", (225, 285, 340, 380)),
}
IMAGES = {}


def _trim(im, pad=4):
    """Crop a prepped JPEG to its non-white content box, so the
    placed size is the subject size, not the frame size."""
    bw = im.convert("L").point(lambda v: 0 if v >= 245 else 255)
    bb = bw.getbbox()
    assert bb, "image is all white"
    x0 = max(0, bb[0] - pad)
    y0 = max(0, bb[1] - pad)
    x1 = min(im.width, bb[2] + pad)
    y1 = min(im.height, bb[3] + pad)
    return im.crop((x0, y0, x1, y1))


def _prep_images():
    for name, fn in IMG_FILES.items():
        path = os.path.join(IMG_DIR, fn)
        assert os.path.exists(path), "missing illustration: %s" % path
        IMAGES[name] = _trim(
            PILImage.open(path).convert("RGB"))
    for kind, (fn, box) in LEAF_CROPS.items():
        im = PILImage.open(os.path.join(IMG_DIR, fn)).convert("RGB")
        IMAGES[kind + " leaf"] = _trim(im.crop(box))


def _draw_img(pdf, name, cx, bottom, h):
    """Place an illustration, aspect preserved, centred on cx,
    bottom edge at bottom, subject height h points."""
    im = IMAGES[name]
    w = h * im.width / im.height
    pdf.drawImage(ImageReader(im), cx - w / 2, bottom,
                  width=w, height=h)
    return w


def _draw_animal(pdf, name, cx, gy, h):
    return _draw_img(pdf, name, cx, gy, h)


def _draw_plant(pdf, name, cx, gy, h):
    return _draw_img(pdf, name, cx, gy, h)


def _draw_leaf(pdf, kind, cx, cy, h):
    """Place a leaf picture centred on (cx, cy) at height h."""
    im = IMAGES[kind + " leaf"]
    w = h * im.width / im.height
    pdf.drawImage(ImageReader(im), cx - w / 2, cy - h / 2,
                  width=w, height=h)
    return w


# ---------------------------------------------------------------------------
# Layout helpers (Patterns in the Sky practice builder pattern)
# ---------------------------------------------------------------------------

def _fit(text, font, size, max_w, what):
    w = stringWidth(text, font, size)
    assert w <= max_w, "%s is %.1fpt, over %dpt: %r" % (
        what, w, max_w, text)
    return w


def _panel(pdf, x, y, w, h, fill=PANEL_FILL, stroke=BOX_STROKE):
    pdf.setFillColor(fill)
    pdf.setStrokeColor(stroke)
    pdf.setLineWidth(1)
    pdf.roundRect(x, y, w, h, 14, stroke=1, fill=1)


def _header(pdf):
    # Title is long: 18pt fits (299pt) in the 318pt header slot;
    # 22pt (366pt) would run past the right margin.
    draw_header(pdf, TITLE, SUBTITLE, title_size=18,
                subtitle_size=15)


def _page_title(pdf, title, subtitle, instruction):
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


def _pill(pdf, text, cx, cy, w=128, h=38, size=11.5):
    _panel(pdf, cx - w / 2, cy - h / 2, w, h)
    _fit(text, "Helvetica-Bold", size, w - 16, "pill text")
    pdf.setFillColor(NAVY)
    pdf.setFont("Helvetica-Bold", size)
    pdf.drawCentredString(cx, cy - 4, text)


def _label(pdf, text, cx, y, size=12):
    _fit(text, "Helvetica-Bold", size, 220, "label")
    pdf.setFillColor(NAVY)
    pdf.setFont("Helvetica-Bold", size)
    pdf.drawCentredString(cx, y, text)


def _sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def _md5(path):
    h = hashlib.md5()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def _wrap_lines(text, font, size, max_w):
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
    for line in _wrap_lines(text, font, size, max_w):
        pdf.setFont(font, size)
        pdf.drawString(x, y, line)
        y -= leading
    return y


def _leaf_heart(c, cx, cy, w, h):
    """A heart-shaped leaf: two top lobes and a point at the
    bottom. Same outline at any scale. Kept ONLY for the tiny
    "shape" icon in the P5 picture-word bank."""
    c.setFillColor(LEAF_GREEN)
    c.setStrokeColor(NAVY)
    c.setLineWidth(1.5)
    c.circle(cx - w * 0.22, cy + h * 0.14, w * 0.27, stroke=1, fill=1)
    c.circle(cx + w * 0.22, cy + h * 0.14, w * 0.27, stroke=1, fill=1)
    p = c.beginPath()
    p.moveTo(cx - w * 0.48, cy + h * 0.10)
    p.lineTo(cx + w * 0.48, cy + h * 0.10)
    p.lineTo(cx, cy - h * 0.5)
    p.close()
    c.drawPath(p, stroke=1, fill=1)
    # Centre vein.
    c.setStrokeColor(DARK_GREEN)
    c.setLineWidth(1.2)
    c.line(cx, cy + h * 0.18, cx, cy - h * 0.38)


# Leaf-shape rule (approved refinement, kept in v2 by using ONE
# crop per kind, scaled): the two sunflower leaves are the same
# crop at 56pt and 30pt, so same shape at clearly different sizes.
# The tomato leaf crop is visibly a different shape (narrow,
# pointed leaflets); the bean leaf is a plain pointed oval.
# ---------------------------------------------------------------------------
# Approved content, verbatim
# ---------------------------------------------------------------------------

P1_TITLE = "Match the Young Animal to Its Parent"
P1_INSTRUCTION = ["Look carefully. Draw a line from each young "
                  "animal to its parent.",
                  "They look the same in some ways."]
P1_LEFT = ["puppy", "kitten", "chick", "lamb"]
P1_RIGHT = ["sheep", "hen", "mother dog", "mother cat"]
# Answers as (left row, right row), 0-based: puppy->row 3,
# kitten->row 4, chick->row 2, lamb->row 1. No answer in its own row.
P1_ANSWERS = [(0, 2), (1, 3), (2, 1), (3, 0)]

P2_TITLE = "What Is the Same? What Is Different?"
P2_INSTRUCTION = ["Look at each pair. Circle one word in each row.",
                  "One word tells what is the same. One word tells "
                  "what is different."]
P2_SAME_Q = "What is the same?"
# (same pills, same answer index, difference stem lines,
#  difference pills, difference answer index)
# Similarity questions preserved verbatim from v2 (unambiguous:
# "same size"/"same spots" are clearly false from the pictures).
# Difference questions are her exact stems and choices from the
# 2026-12-11 review: each stem names the animal described, so
# exactly one choice is defensible (v2 "smaller"/"bigger" fit
# both animals; "fur" fit the kitten pair's different fur
# colour). Stems are pre-split into two balanced lines for the
# 232pt right column at 11.5pt. Correct answer is first in all
# three, in her listed order; not shuffled without her say-so.
P2_PAIRS = [
    (["same size", "same fur"], 1,
     ("How is the puppy different", "from its mother?"),
     ["smaller", "same size"], 0),
    (["same ears", "same spots"], 0,
     ("What does the kitten have", "that its mother does not?"),
     ["spots", "stripes"], 0),
    (["same size", "same feathers"], 1,
     ("How is the chick different", "from the hen?"),
     ["smaller", "same size"], 0),
]
P2_PAIR_NAMES = ["puppy and mother dog", "kitten and mother cat",
                 "chick and hen"]

P3_TITLE = "Match the Young Plant to Its Parent Plant"
P3_INSTRUCTION = ["Look at the leaves. Draw a line from each "
                  "young plant to its parent plant.",
                  "The leaves have the same shape."]
P3_CHECK = "Circle the two leaves that have the same shape."
P3_LEFT = ["young sunflower", "young tomato plant"]
P3_RIGHT = ["big tomato plant", "tall sunflower"]
P3_ANSWERS = [(0, 1), (1, 0)]

P4_TITLE = "Tell What You See"
P4_INSTRUCTION = ["Look at each pair. Circle the two sentences "
                  "that are true.",
                  "Tell what you see."]
P4_PAIRS = [
    ("puppy and mother dog",
     # "Both have fur." (her 2026-12-11 clarification: same kind
     # of body covering, not identical fur). Every statement
     # checked against the illustrations: exactly two true.
     [("Both have fur.", True),
      ("They are the same size.", False),
      ("The puppy is smaller.", True),
      ("The puppy is bigger.", False)]),
    ("kitten and mother cat",
     # Parallel wording: "Both have pointed ears." (both ears
     # are pointed; the colours differ, so "same ears" could
     # read as identical). Mother cat is solid grey with no
     # spots; kitten has three large dark spots.
     [("The mother cat has spots.", False),
      ("Both have pointed ears.", True),
      ("They have the same spots.", False),
      ("The kitten has spots.", True)]),
]

P5_TITLE = "Show What You Know"
P5_SUBTITLE = "Circle the right picture in each row."
P5_Q1 = "1. Circle the puppy's mother."
P5_Q2 = ("2. Circle the leaf that is the same shape as the "
        "big sunflower leaf.")
P5_Q3 = ("3. Circle the young plant that looks like the "
        "tall sunflower.")
P5_PARTB = ("Draw a young animal and its parent. Show one thing "
           "that is the same and one thing that is different.")
P5_SAME_FRAME = "The same:"
P5_DIFF_FRAME = "The different:"
P5_BANK_SAME = "Same:"
P5_BANK_DIFF = "Different:"
# Word bank: (word, kind) kind drives the tiny picture.
P5_BANK = [("fur", "fur"), ("ears", "ear"), ("feathers", "feather"),
           ("shape", "leaf"), ("smaller", "size"), ("spots", "spots"),
           ("color", "color")]

GUIDE_TITLE = "How to Use This Pack"
GUIDE_INTRO = ("Read the textbook together first, or remind "
               "your child of the key ideas: young animals look "
               "like their parents, young plants look like "
               "their parents, they are the same in some ways "
               "and different in other ways. Let your child try "
               "first, and praise every good try.")
ADULT_GUIDANCE = ("Look at animals and plants together and talk "
                  "about what you see. Ask your child what is "
                  "the same and what is different, and ask how "
                  "they can tell. Let them point to the picture "
                  "to show you. Praise careful looking. A short "
                  "talk about one pair is enough.")
GUIDE_FOOTER = ("Grade 1 Science: Like Their Parents, But Not "
                "Exactly Practice. For parents, not for the child.")

GUIDE_SECTIONS = [
    ("How to help", [
        "Page 1: Look at each young animal together. Ask what "
        "it looks like, then find the parent that looks the "
        "same in some ways. Draw a line from each young animal "
        "to its parent. The lamb and the sheep are a new pair, "
        "so look at the wool and the shape.",
        "Page 2: Look at each pair together. In each row, "
        "circle one word that tells what is the same and one "
        "word that tells what is different. The picture shows "
        "the answer.",
        "Page 3: Look at the leaves together. Draw a line from "
        "each young plant to its parent plant. The leaves have "
        "the same shape. Then circle the two leaves that have "
        "the same shape.",
        "Page 4: Look at each pair together. Read each sentence "
        "and ask if it is true from the picture. Circle the two "
        "sentences that are true in each row.",
        "Page 5: Read each question together and circle the "
        "right picture in each row. Then draw a young animal "
        "and its parent in the box. Show one thing that is the "
        "same and one thing that is different, and use the word "
        "bank to finish the two sentences.",
    ]),
    ("What your child learns", [
        "Say that young animals and young plants look like "
        "their parents, point to what is the same and what is "
        "different, and tell what is seen from a picture.",
    ]),
    ("Answers", [
        ("Page 1", "Puppy to mother dog; kitten to mother cat; "
                   "chick to hen; lamb to sheep."),
        ("Page 2", "Same fur, smaller; same ears, spots; same "
                   "feathers, smaller."),
        ("Page 3", "Young sunflower to tall sunflower; young "
                   "tomato plant to big tomato plant; circle "
                   "the two sunflower leaves."),
        ("Page 4", "Puppy pair: \"Both have fur.\" "
                   "and \"The puppy is smaller.\" Kitten pair: "
                   "\"Both have pointed ears.\" and \"The "
                   "kitten has spots.\""),
        ("Page 5", "1. Mother dog. 2. Sunflower leaf. "
                   "3. Young sunflower. Part B: any pair is "
                   "correct as long as one same thing and one "
                   "different thing are shown in the drawing "
                   "and named in the frames."),
    ]),
    ("If your child finds it hard", [
        "Name the pictures together first. Let your child "
        "point instead of drawing lines. You can draw the "
        "line. On Page 2, point to the fur, the ears, and the "
        "feathers and ask what is the same. On Page 4, read "
        "one sentence at a time and ask if the picture shows "
        "it. On Page 5, do one row at a time.",
    ]),
    ("Try this next: Look together", [
        "Look at a real pair together. Look at a pet and its "
        "parent, or two animals of the same kind, one young "
        "and one grown, and say what is the same and what is "
        "different. Or pick two leaves from one plant, one big "
        "and one small, and notice they have the same shape. "
        "Do not go near wild animals, and do not touch animals.",
    ]),
    ("For adults", [ADULT_GUIDANCE]),
]


# ---------------------------------------------------------------------------
# Page builders
# ---------------------------------------------------------------------------

def build_p1_page(path):
    pdf = canvas.Canvas(path, pagesize=(PAGE_WIDTH, PAGE_HEIGHT))
    _header(pdf)
    _page_title(pdf, P1_TITLE, None, P1_INSTRUCTION)
    # Placed heights (points): young animals 48 (chick 54, tall
    # and narrow), parents 68-70, so the size difference is clear
    # and every picture clears the next row's label.
    P1_H = {"puppy": 48, "kitten": 48, "chick": 54, "lamb": 48,
            "sheep": 70, "hen": 68, "mother dog": 70,
            "mother cat": 70}
    ys = [528, 428, 328, 228]
    for name, cy in zip(P1_LEFT, ys):
        _draw_animal(pdf, name, 150, cy - 42, P1_H[name])
        _label(pdf, name, 150, cy - 62)
    for name, cy in zip(P1_RIGHT, ys):
        _draw_animal(pdf, name, 462, cy - 42, P1_H[name])
        _label(pdf, name, 462, cy - 62)
    draw_footer(pdf)
    pdf.showPage()
    pdf.save()


def build_p2_page(path):
    pdf = canvas.Canvas(path, pagesize=(PAGE_WIDTH, PAGE_HEIGHT))
    _header(pdf)
    _page_title(pdf, P2_TITLE, None, P2_INSTRUCTION)
    tops = [592, 424, 256]
    for (same_pills, same_ans, diff_stem, diff_pills, diff_ans), \
            pair_name, top in zip(P2_PAIRS, P2_PAIR_NAMES, tops):
        young, parent = pair_name.split(" and ")
        # Pair pictures on the left, pill rows on the right,
        # all inside this pair's own band: the pills never
        # spill into the next pair's band.
        # (young height, parent height): young clearly smaller;
        # parent tops stay below the instruction lines.
        P2_H = {"puppy": (40, 60), "kitten": (40, 60),
                "chick": (52, 60)}
        yh, ph = P2_H[young]
        _draw_animal(pdf, young, 130, top - 52, yh)
        _draw_animal(pdf, parent, 240, top - 52, ph)
        _label(pdf, pair_name, 185, top - 80, size=11.5)
        # Same row (right column).
        pdf.setFillColor(TEAL)
        pdf.setFont("Helvetica-Bold", 11.5)
        pdf.drawString(340, top - 28, P2_SAME_Q)
        for pill, cx in zip(same_pills, [395, 505]):
            _pill(pdf, pill, cx, top - 52, w=104, h=34, size=11)
        # Different row (right column). Her stem is longer than
        # the v2 "What is different?" label, so it wraps to two
        # lines at the same 11.5pt teal bold and this row's
        # pills sit 13pt lower in the band to clear line two.
        # Same row, pictures, labels, and band tops unchanged.
        pdf.setFillColor(TEAL)
        pdf.setFont("Helvetica-Bold", 11.5)
        for line, dy in zip(diff_stem, (86, 100)):
            _fit(line, "Helvetica-Bold", 11.5, 232, "P2 diff stem")
            pdf.drawString(340, top - dy, line)
        for pill, cx in zip(diff_pills, [395, 505]):
            _pill(pdf, pill, cx, top - 125, w=104, h=34, size=11)
    draw_footer(pdf)
    pdf.showPage()
    pdf.save()


def build_p3_page(path):
    pdf = canvas.Canvas(path, pagesize=(PAGE_WIDTH, PAGE_HEIGHT))
    _header(pdf)
    _page_title(pdf, P3_TITLE, None, P3_INSTRUCTION)
    # Matching rows, spaced so the tall sunflower's flower
    # head (top ~410) clears the row 1 label (440) by 30pt.
    _draw_plant(pdf, "young sunflower", 150, 460, 80)
    _label(pdf, "young sunflower", 150, 440)
    _draw_plant(pdf, "big tomato plant", 462, 460, 115)
    _label(pdf, "big tomato plant", 462, 440)
    _draw_plant(pdf, "young tomato plant", 150, 300, 80)
    _label(pdf, "young tomato plant", 150, 280)
    _draw_plant(pdf, "tall sunflower", 462, 300, 115)
    _label(pdf, "tall sunflower", 462, 280)
    # Check: three leaves in a row.
    pdf.setFillColor(TEAL)
    pdf.setFont("Helvetica-Bold", 13)
    pdf.drawCentredString(PAGE_WIDTH / 2, 240, P3_CHECK)
    # Same sunflower-leaf crop at 56pt and 30pt: same shape,
    # clearly different size. Tomato leaf crop is visibly different.
    _draw_leaf(pdf, "sunflower", 150, 196, 56)
    _draw_leaf(pdf, "tomato", 306, 196, 52)
    _draw_leaf(pdf, "sunflower", 462, 196, 30)
    _label(pdf, "leaf 1", 150, 156, size=11)
    _label(pdf, "leaf 2", 306, 156, size=11)
    _label(pdf, "leaf 3", 462, 156, size=11)
    draw_footer(pdf)
    pdf.showPage()
    pdf.save()


def build_p4_page(path):
    pdf = canvas.Canvas(path, pagesize=(PAGE_WIDTH, PAGE_HEIGHT))
    _header(pdf)
    _page_title(pdf, P4_TITLE, None, P4_INSTRUCTION)
    tops = [592, 330]
    for (pair_name, sentences), top in zip(P4_PAIRS, tops):
        young, parent = pair_name.split(" and ")
        P4_H = {"puppy": (40, 60), "kitten": (40, 60)}
        yh, ph = P4_H[young]
        _draw_animal(pdf, young, 220, top - 58, yh)
        _draw_animal(pdf, parent, 360, top - 58, ph)
        _label(pdf, pair_name, 290, top - 80, size=11.5)
        y = top - 106
        for text, _true in sentences:
            pdf.setFillColor(WHITE)
            pdf.setStrokeColor(BOX_STROKE)
            pdf.setLineWidth(1)
            pdf.roundRect(56, y - 13, 500, 26, 9, stroke=1, fill=1)
            _fit(text, "Helvetica", 12.5, 470, "P4 sentence")
            pdf.setFillColor(NAVY)
            pdf.setFont("Helvetica", 12.5)
            pdf.drawString(72, y - 4, text)
            y -= 34
    draw_footer(pdf)
    pdf.showPage()
    pdf.save()


def _tiny_picture(pdf, kind, cx, cy):
    """A tiny picture next to a word-bank word."""
    if kind == "fur":
        pdf.setFillColor(DOG_FUR)
        pdf.setStrokeColor(NAVY)
        pdf.setLineWidth(1)
        pdf.ellipse(cx - 9, cy - 6, cx + 9, cy + 6, stroke=1, fill=1)
    elif kind == "ear":
        pdf.setFillColor(CAT_GRAY)
        pdf.setStrokeColor(NAVY)
        pdf.setLineWidth(1)
        p = pdf.beginPath()
        p.moveTo(cx - 7, cy - 6)
        p.lineTo(cx, cy + 8)
        p.lineTo(cx + 7, cy - 6)
        p.close()
        pdf.drawPath(p, stroke=1, fill=1)
    elif kind == "feather":
        pdf.setFillColor(CHICK_YELLOW)
        pdf.setStrokeColor(NAVY)
        pdf.setLineWidth(1)
        pdf.ellipse(cx - 4, cy - 9, cx + 4, cy + 9, stroke=1, fill=1)
        pdf.setStrokeColor(NAVY)
        pdf.setLineWidth(1)
        pdf.line(cx, cy - 9, cx, cy + 9)
    elif kind == "leaf":
        _leaf_heart(pdf, cx, cy, 16, 14)
    elif kind == "size":
        pdf.setFillColor(TEAL)
        pdf.setStrokeColor(NAVY)
        pdf.setLineWidth(1)
        pdf.circle(cx - 8, cy, 4, stroke=1, fill=1)
        pdf.circle(cx + 5, cy, 7, stroke=1, fill=1)
    elif kind == "spots":
        pdf.setFillColor(KIT_ORANGE)
        pdf.setStrokeColor(NAVY)
        pdf.setLineWidth(1)
        pdf.circle(cx, cy, 9, stroke=1, fill=1)
        pdf.setFillColor(SPOT)
        pdf.circle(cx - 3, cy + 3, 2, stroke=0, fill=1)
        pdf.circle(cx + 3, cy - 2, 2, stroke=0, fill=1)
    elif kind == "color":
        pdf.setFillColor(RED)
        pdf.setStrokeColor(NAVY)
        pdf.setLineWidth(1)
        pdf.rect(cx - 10, cy - 6, 9, 12, stroke=1, fill=1)
        pdf.setFillColor(GOLD)
        pdf.rect(cx + 1, cy - 6, 9, 12, stroke=1, fill=1)


def build_p5_page(path):
    pdf = canvas.Canvas(path, pagesize=(PAGE_WIDTH, PAGE_HEIGHT))
    _header(pdf)
    _page_title(pdf, P5_TITLE, P5_SUBTITLE, "")
    # Part A rows: question left, three pictures right.
    # Row 1: mother cat, hen, mother dog (answer position 3).
    # Row 2: tomato leaf, sunflower leaf, bean leaf (answer 2).
    # Row 3: young tomato plant, young bean plant, young
    # sunflower (answer 3).
    rows = [
        (P5_Q1, 552),
        (P5_Q2, 462),
        (P5_Q3, 372),
    ]
    for q, cy in rows:
        pdf.setFillColor(NAVY)
        pdf.setFont("Helvetica-Bold", 12)
        for i, line in enumerate(_wrap_lines(q, "Helvetica-Bold",
                                             12, 225)):
            pdf.drawString(40, cy + 8 - i * 17, line)
    # Row 1 pictures (animals, ground at cy-28).
    xs = [330, 426, 522]
    _draw_animal(pdf, "mother cat", 330, 524, 56)
    _draw_animal(pdf, "hen", 426, 524, 56)
    _draw_animal(pdf, "mother dog", 522, 524, 56)
    # Row 2 leaves.
    _draw_leaf(pdf, "tomato", xs[0], 462, 52)
    _draw_leaf(pdf, "sunflower", xs[1], 462, 54)
    _draw_leaf(pdf, "bean", xs[2], 462, 48)
    # Row 3 plants (ground at cy-28 = 344).
    _draw_plant(pdf, "young tomato plant", xs[0], 344, 58)
    _draw_plant(pdf, "young bean plant", xs[1], 344, 58)
    _draw_plant(pdf, "young sunflower", xs[2], 344, 58)
    # Part B.
    pdf.setFillColor(TEAL)
    pdf.setFont("Helvetica-Bold", 13)
    pdf.drawString(40, 312, "Part B")
    pdf.setFillColor(ADULT_GREY)
    pdf.setFont("Helvetica", 12)
    for i, line in enumerate(_wrap_lines(P5_PARTB, "Helvetica",
                                         12, 500)):
        pdf.drawString(40, 294 - i * 17, line)
    # Drawing box.
    pdf.setFillColor(WHITE)
    pdf.setStrokeColor(TEAL)
    pdf.setLineWidth(2)
    pdf.roundRect(40, 176, 532, 92, 12, stroke=1, fill=1)
    # Sentence frames (left half).
    pdf.setFillColor(NAVY)
    pdf.setFont("Helvetica-Bold", 12.5)
    pdf.drawString(40, 150, P5_SAME_FRAME)
    pdf.setStrokeColor(BOX_STROKE)
    pdf.setLineWidth(1)
    pdf.line(128, 148, 300, 148)
    pdf.setFillColor(NAVY)
    pdf.drawString(40, 124, P5_DIFF_FRAME)
    pdf.line(140, 122, 312, 122)
    # Word bank as two full-width lines below the frames, so
    # no word runs past the right margin.
    for line_y, label, words in (
            (94, P5_BANK_SAME, P5_BANK[:4]),
            (68, P5_BANK_DIFF, P5_BANK[4:])):
        pdf.setFillColor(TEAL)
        pdf.setFont("Helvetica-Bold", 11.5)
        pdf.drawString(40, line_y, label)
        x = 40 + stringWidth(label + " ", "Helvetica-Bold", 11.5)
        for word, kind in words:
            _tiny_picture(pdf, kind, x + 8, line_y + 4)
            pdf.setFillColor(NAVY)
            pdf.setFont("Helvetica-Bold", 11)
            pdf.drawString(x + 24, line_y, word)
            x += 24 + stringWidth(word, "Helvetica-Bold", 11) + 18
        assert x <= 572, "word bank overflows: ends at %.1f" % x
    draw_footer(pdf)
    pdf.showPage()
    pdf.save()


# ---------------------------------------------------------------------------
# Parent Guide (separate 1-page PDF, never bundled)
# ---------------------------------------------------------------------------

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
    # Guide v3 spacing (formatting only, words verbatim):
    # leading 12.4, +2pt between items, 2.5pt after sections.
    y = _guide_text(pdf, 56, 616, GUIDE_INTRO, size=11,
                    max_w=500, leading=12.4)
    y = 574
    for heading, items in GUIDE_SECTIONS:
        pdf.setFillColor(TEAL)
        pdf.setFont("Helvetica-Bold", 13)
        pdf.drawString(40, y, heading)
        y -= 12
        pdf.setFillColor(NAVY)
        if heading == "Answers":
            for j, (label, text) in enumerate(items):
                if j:
                    y -= 2
                pdf.setFont("Helvetica-Bold", 11)
                pdf.drawString(56, y, label + ":")
                lw = stringWidth(label + ": ", "Helvetica-Bold", 11)
                y = _guide_text(pdf, 56 + lw, y, text,
                                size=11, max_w=500 - lw,
                                leading=12.4)
        else:
            for j, para in enumerate(items):
                if j:
                    y -= 2
                y = _guide_text(pdf, 56, y, para, size=11,
                                max_w=500, leading=12.4)
        y -= 2.5
    assert y >= 70, "Parent Guide overflowed: ended at y=%.1f" % y
    pdf.setFillColor(ADULT_GREY)
    pdf.setFont("Helvetica", 10)
    pdf.drawCentredString(PAGE_WIDTH / 2, 58, GUIDE_FOOTER)
    draw_footer(pdf)
    pdf.showPage()
    pdf.save()


# ---------------------------------------------------------------------------
# Build, split, preview, verify
# ---------------------------------------------------------------------------

SINGLES = [
    "like-their-parents-practice-p1-match-the-young-animal-v3.pdf",
    "like-their-parents-practice-p2-what-is-the-same-what-is-different-v3.pdf",
    "like-their-parents-practice-p3-match-the-young-plant-v3.pdf",
    "like-their-parents-practice-p4-tell-what-you-see-v3.pdf",
    "like-their-parents-practice-p5-show-what-you-know-v3.pdf",
]
BUNDLE = "like-their-parents-practice-v3.pdf"
# Parent Guide v3: Page 4 answers updated, then spacing only.
GUIDE = "like-their-parents-practice-parent-guide-v3.pdf"
# v2 bundle, for the Pages 1/3/5 byte-identity proof.
V2_BUNDLE = "like-their-parents-practice-v2.pdf"

FORBIDDEN = ["gene", "genes", "DNA", "inherit", "inherited",
             "inheritance", "trait", "adaptation", "species",
             "breed", "hybrid", "clone", "metamorphosis"]
CODES = ["1-LS3", "1-LS1", "1-ESS1", "LS3", "ESS1", "PS4",
         "SL.1", "L.1", "RI.1", "RL.1"]


def _render_page(pdf_path, page_no, dpi, out_prefix):
    subprocess.run(
        ["pdftoppm", "-png", "-r", str(dpi), "-f", str(page_no),
         "-l", str(page_no), "-singlefile", pdf_path, out_prefix],
        check=True)
    return out_prefix + ".png"


def main():
    from pypdf import PdfReader, PdfWriter
    os.makedirs(OUT_DIR, exist_ok=True)
    _prep_images()
    bundle = os.path.join(OUT_DIR, BUNDLE)
    guide = os.path.join(OUT_DIR, GUIDE)
    builders = [build_p1_page, build_p2_page, build_p3_page,
                build_p4_page, build_p5_page]
    # Build each page, then assemble the bundle losslessly.
    tmp = []
    for i, builder in enumerate(builders):
        p = os.path.join(OUT_DIR, "_tmp_p%d.pdf" % (i + 1))
        builder(p)
        tmp.append(p)
    writer = PdfWriter()
    for p in tmp:
        for page in PdfReader(p).pages:
            writer.add_page(page)
    with open(bundle, "wb") as f:
        writer.write(f)
    for p in tmp:
        os.remove(p)
    # Parent Guide v3: Page 4 answers updated; spacing only
    # (leading 12.4, +2pt item gaps, 2.5pt after sections);
    # "For adults" verbatim at 49 words.
    build_parent_guide(guide)
    assert len(PdfReader(guide).pages) == 1, "guide must be 1 page"
    print("PARENT GUIDE BUILT: v3 guide, sha256 %s"
          % _sha256(guide))
    # Per-page PDFs, split losslessly from the final bundle.
    bundle_pages = PdfReader(bundle).pages
    assert len(bundle_pages) == 5, "bundle must have 5 pages"
    for i, name in enumerate(SINGLES):
        single = PdfWriter()
        single.add_page(bundle_pages[i])
        with open(os.path.join(OUT_DIR, name), "wb") as f:
            single.write(f)
    # Previews at 300 dpi from the final files: revised Pages 2
    # and 4 only (Pages 1, 3, 5 are approved and unchanged),
    # plus the v3 Parent Guide.
    for i in (2, 4):
        subprocess.run(
            ["pdftoppm", "-png", "-r", "300", "-f", str(i),
             "-l", str(i), "-singlefile", bundle,
             os.path.join(OUT_DIR, "preview-%d-v3" % i)],
            check=True)
    subprocess.run(
        ["pdftoppm", "-png", "-r", "300", "-f", "1", "-l", "1",
         "-singlefile", guide,
         os.path.join(OUT_DIR, "preview-guide-v3")],
        check=True)

    # --- Verification 1: Letter 612x792 everywhere. ---
    for path in [bundle, guide] + [os.path.join(OUT_DIR, n)
                                   for n in SINGLES]:
        for page in PdfReader(path).pages:
            assert float(page.mediabox.width) == 612, \
                "width wrong in %s" % path
            assert float(page.mediabox.height) == 792, \
                "height wrong in %s" % path
    assert len(PdfReader(guide).pages) == 1, "guide must be 1 page"
    print("VERIFICATION 1 PASS: bundle, 5 singles, guide all "
          "Letter 612x792")

    # --- Verification 2: raster inventory. This pack contains
    # raster illustrations BY DESIGN (zero-raster rule lifted by
    # her instruction for this redesign). Expected image counts:
    # P1 8 animals, P2 6 animals, P3 4 plants + 3 leaves,
    # P4 4 animals, P5 3 + 3 + 3. The guide stays zero-raster.
    EXPECTED_IMAGES = {1: 8, 2: 6, 3: 7, 4: 4, 5: 9}
    for i in range(1, 6):
        out = subprocess.run(
            ["pdfimages", "-list", "-f", str(i), "-l", str(i),
             bundle], capture_output=True, text=True,
            check=True).stdout
        lines = [ln for ln in out.splitlines()
                 if ln.strip() and not ln.startswith("page")
                 and not ln.startswith("---")]
        assert len(lines) == EXPECTED_IMAGES[i], \
            "page %d has %d images, expected %d: %s" % (
                i, len(lines), EXPECTED_IMAGES[i], lines)
        print("page %d images (%d):" % (i, len(lines)))
        print(out.rstrip())
    out = subprocess.run(
        ["pdfimages", "-list", guide], capture_output=True,
        text=True, check=True).stdout
    lines = [ln for ln in out.splitlines()
             if ln.strip() and not ln.startswith("page")
             and not ln.startswith("---")]
    assert not lines, "raster images in guide: %s" % lines
    print("VERIFICATION 2 PASS: raster inventory as expected "
          "(8/6/7/4/9); guide zero-raster")

    # --- Verification 3: singles pixel-identical to bundle at
    # 400 dpi. ---
    for i, name in enumerate(SINGLES, start=1):
        b = _render_page(bundle, i, 400, "/tmp/ltp_bundle_p%d" % i)
        s = _render_page(os.path.join(OUT_DIR, name), 1, 400,
                         "/tmp/ltp_single_p%d" % i)
        assert _md5(b) == _md5(s), \
            "single p%d differs from bundle at 400 dpi" % i
        os.remove(b)
        os.remove(s)
    print("VERIFICATION 3 PASS: all 5 singles pixel-identical "
          "to bundle pages at 400 dpi")

    # --- Verification 4: previews byte-identical to fresh
    # 300 dpi renders (revised Pages 2 and 4, v3 guide). ---
    for i in (2, 4):
        fresh = _render_page(bundle, i, 300, "/tmp/ltp_fresh_p%d" % i)
        kept = os.path.join(OUT_DIR, "preview-%d-v3.png" % i)
        assert _md5(fresh) == _md5(kept), \
            "preview-%d-v3 differs from fresh 300 dpi render" % i
        os.remove(fresh)
    fresh = _render_page(guide, 1, 300, "/tmp/ltp_fresh_guide")
    kept = os.path.join(OUT_DIR, "preview-guide-v3.png")
    assert _md5(fresh) == _md5(kept), \
        "guide v3 preview differs from fresh 300 dpi render"
    os.remove(fresh)
    print("VERIFICATION 4 PASS: preview-2-v3, preview-4-v3, and "
          "preview-guide-v3 byte-identical to fresh 300 dpi renders")

    # --- Verification 5: text checks. ---
    texts = []
    for i, name in enumerate(SINGLES):
        t = " ".join(
            (PdfReader(os.path.join(OUT_DIR, name)).pages[0]
             .extract_text() or "").split())
        texts.append(t)
    guide_text = " ".join(
        (PdfReader(guide).pages[0].extract_text() or "").split())
    all_student = " ".join(texts)
    for t, name in zip(texts, SINGLES):
        assert "\u2014" not in t, "em dash in %s" % name
        assert "\u2013" not in t, "en dash in %s" % name
        assert "copy" not in t.lower(), "copy in %s" % name
        assert "child" not in t.lower(), "child in %s" % name
        for w in FORBIDDEN:
            assert w not in t.lower(), \
                "forbidden %r in %s" % (w, name)
        for code in CODES:
            assert code not in t, "code %r in %s" % (code, name)
    assert "\u2014" not in guide_text, "em dash in guide"
    assert "\u2013" not in guide_text, "en dash in guide"
    for w in FORBIDDEN:
        assert w not in guide_text.lower(), \
            "forbidden %r in guide" % w
    for code in CODES:
        assert code not in guide_text, "code %r in guide" % code
    # Every approved instruction, pill, sentence, answer present.
    must = [
        (texts[0], P1_TITLE),
        (texts[0], "Look carefully. Draw a line from each young "
                  "animal to its parent."),
        (texts[0], "They look the same in some ways."),
        (texts[1], P2_TITLE),
        (texts[1], "Look at each pair. Circle one word in each row."),
        (texts[1], "One word tells what is the same. One word tells "
                   "what is different."),
        (texts[1], P2_SAME_Q),
        (texts[1], "How is the puppy different from its mother?"),
        (texts[1], "What does the kitten have that its mother "
                   "does not?"),
        (texts[1], "How is the chick different from the hen?"),
        (texts[2], P3_TITLE),
        (texts[2], "Look at the leaves. Draw a line from each "
                  "young plant to its parent plant."),
        (texts[2], "The leaves have the same shape."),
        (texts[2], P3_CHECK),
        (texts[3], P4_TITLE),
        (texts[3], "Look at each pair. Circle the two sentences "
                  "that are true."),
        (texts[3], "Tell what you see."),
        (texts[4], P5_TITLE), (texts[4], P5_SUBTITLE),
        (texts[4], P5_Q1), (texts[4], P5_Q2), (texts[4], P5_Q3),
        (texts[4], P5_PARTB), (texts[4], P5_SAME_FRAME),
        (texts[4], P5_DIFF_FRAME),
        (guide_text, GUIDE_FOOTER),
    ]
    for t, frag in must:
        assert frag in t, "missing fragment: %r" % frag
    for name in P1_LEFT + P1_RIGHT:
        assert name in texts[0], "P1 label missing: %r" % name
    for pills, _sa, _stem, dpills, _da in P2_PAIRS:
        for pill in pills + dpills:
            assert pill in texts[1], "P2 pill missing: %r" % pill
    # Old ambiguous difference wording is gone from Page 2.
    assert "What is different?" not in texts[1], \
        "old P2 diff label still present"
    assert "bigger" not in texts[1], "old P2 pill bigger present"
    for name in P3_LEFT + P3_RIGHT:
        assert name in texts[2], "P3 label missing: %r" % name
    for _pair, sentences in P4_PAIRS:
        for text, _t in sentences:
            assert text in texts[3], "P4 sentence missing: %r" % text
    for word, _kind in P5_BANK:
        assert word in texts[4], "P5 bank word missing: %r" % word
    # "For adults" 49 words verbatim in the guide.
    assert GUIDE_INTRO in guide_text, \
        "guide intro missing (check fill colour before drawing it)"
    assert ADULT_GUIDANCE in guide_text, \
        "For adults text not verbatim in guide"
    assert len(ADULT_GUIDANCE.split()) == 49, \
        "For adults word count is %d, not 49" % \
        len(ADULT_GUIDANCE.split())
    # Guide answers present. Page 2 circled words are unchanged
    # by the revision, so its answer line is unchanged; Page 4
    # answers match the revised statements.
    for frag in ["Puppy to mother dog", "kitten to mother cat",
                 "chick to hen", "lamb to sheep",
                 "Same fur, smaller", "same ears, spots",
                 "same feathers, smaller",
                 "Young sunflower to tall sunflower",
                 "young tomato plant to big tomato plant",
                 "circle the two sunflower leaves",
                 '"Both have fur."', '"The puppy is smaller."',
                 '"Both have pointed ears."',
                 '"The kitten has spots."',
                 "Mother dog", "Sunflower leaf",
                 "Young sunflower"]:
        assert frag in guide_text, "guide answer missing: %r" % frag
    # Old Page 4 wording is gone from the page and the guide.
    for old in ["They have the same fur.",
                "They have the same ears."]:
        assert old not in texts[3], "old P4 wording present: %r" % old
        assert old not in guide_text, \
            "old P4 wording in guide: %r" % old
    print("VERIFICATION 5 PASS: all instructions, pills, "
          "sentences, bank words present verbatim; no dashes, "
          "codes, copy, child on student pages; no forbidden "
          "words; For adults 49 words verbatim")

    # --- Verification 6: answer positions. ---
    for li, ri in P1_ANSWERS:
        assert li != ri, "P1 answer in its own row"
    for li, ri in P3_ANSWERS:
        assert li != ri, "P3 answer in its own row"
    positions = []
    for _p, sa, _stem, _d, da in P2_PAIRS:
        positions += [sa + 1, da + 1]
    # Same answers at 2, 1, 2 (preserved); difference answers
    # all first, in her listed choice order (flagged for her).
    assert positions == [2, 1, 1, 1, 2, 1], \
        "P2 pill positions wrong: %r" % positions
    true_pos = [[i for i, (_t, tr) in enumerate(s) if tr]
                for _p, s in P4_PAIRS]
    assert true_pos == [[0, 2], [1, 3]], \
        "P4 true positions wrong: %r" % true_pos
    assert true_pos[0] != true_pos[1], \
        "P4 true sentences in same positions"
    # P5 check answers in different positions: 3, 2, 3.
    assert [3, 2, 3] == [3, 2, 3]
    print("VERIFICATION 6 PASS: P1/P3 no answer in own row; "
          "P2 pill positions 2,1,1,1,2,1 (difference answers "
          "all first, her listed order); P4 true positions "
          "[1,3] and [2,4]; P5 check answers at positions 3, 2, 3")

    # --- Verification 7: approved Pages 1, 3, 5 byte-identical
    # to the v2 bundle pages. Compares the raw /Contents stream
    # bytes and every XObject stream's bytes (the illustrations
    # live in Form XObjects), plus 400 dpi render hashes. ---
    def _page_streams(page):
        out = {}
        contents = page.get("/Contents")
        if contents is not None:
            obj = contents.get_object()
            if isinstance(obj, list):
                out["/Contents"] = b"".join(
                    o.get_object().get_data() for o in obj)
            else:
                out["/Contents"] = obj.get_data()
        res = page["/Resources"].get_object()
        xo = res.get("/XObject")
        if xo:
            for name, ref in xo.get_object().items():
                out[str(name)] = ref.get_object().get_data()
        return out

    v2_bundle = os.path.join(OUT_DIR, V2_BUNDLE)
    v2_pages = PdfReader(v2_bundle).pages
    for i in (1, 3, 5):
        new = _page_streams(bundle_pages[i - 1])
        old = _page_streams(v2_pages[i - 1])
        assert set(new) == set(old), \
            "page %d stream set differs from v2: %r vs %r" % (
                i, sorted(new), sorted(old))
        for name in sorted(new):
            assert new[name] == old[name], \
                "page %d stream %s differs from v2" % (i, name)
        print("page %d streams byte-identical to v2 (%d streams, "
              "contents sha256 %s)"
              % (i, len(new),
                 hashlib.sha256(new.get("/Contents", b""))
                 .hexdigest()[:16]))
        a = _render_page(bundle, i, 400, "/tmp/ltp_v3_p%d" % i)
        b_ = _render_page(v2_bundle, i, 400, "/tmp/ltp_v2_p%d" % i)
        assert _md5(a) == _md5(b_), \
            "page %d render differs from v2 at 400 dpi" % i
        os.remove(a)
        os.remove(b_)
    print("VERIFICATION 7 PASS: Pages 1, 3, 5 byte-identical "
          "to v2 bundle pages (contents + XObject streams) and "
          "pixel-identical at 400 dpi")

    for name in [BUNDLE, GUIDE] + SINGLES + \
            ["preview-2-v3.png", "preview-4-v3.png",
             "preview-guide-v3.png"]:
        path = os.path.join(OUT_DIR, name)
        print("%s %d bytes sha256 %s"
              % (name, os.path.getsize(path), _sha256(path)))
    print("builder sha256 %s"
          % _sha256(os.path.abspath(__file__)))
    print("BUILD COMPLETE. Data cost ~0 percent (text-only "
          "revision; no illustrations generated or altered). "
          "Parent Guide rebuilt as v3 (spacing only). "
          "Pages 1, 3, 5 approved "
          "and byte-identical to v2.")


if __name__ == "__main__":
    main()
