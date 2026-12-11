#!/usr/bin/env python3
"""Build TEXTBOOK v4 of Grade 1 Science Book 7:
Like Their Parents, But Not Exactly (1-LS3-1). All 7 pages.

v4 is the FINAL, APPROVED, LOCKED textbook. She approved revised
Pages 4, 6, and 7 of v3 on 2026-12-11 with one final consistency
correction on Page 4 only: panel caption "same fur" ->
"both have fur" and "same feathers" -> "both have feathers".
"same ears" and "same shape leaves" stay exactly as approved.
No other wording, illustration, or layout change anywhere in
the book; the cover stands exactly as approved. Pages 1, 2, 3,
5, 6, 7 are byte-identical to v3.

v3 was a narrow wording revision of v2, requested 2026-12-11
after she approved the new illustrations across all seven pages.
Only these corrections, everything else (illustrations, layouts,
other approved content) unchanged:
  P4: "A puppy and its mother have the same fur." ->
      "A puppy and its mother both have fur."
      "A chick and a hen have the same feathers." ->
      "A chick and a hen both have feathers."
  P6: callout label "same fur" -> "both have fur".
  P7: "They have the same shape, fur, feathers, or leaves." ->
      "They may have similar shapes, fur, feathers, or leaves."
Pages 1, 2, 3, 5 were byte-identical to v2. The Page 4 panel
labels were flagged for her decision in v3 and settled in v4
(see above).

v2 background: the v1 layout, text, and page geometry were
reused verbatim from build_like_their_parents.py; ONLY the
illustrations were replaced with the generated watercolor
storybook pictures (JPEG, pure-white backgrounds). The cover
and Page 2 were copied VERBATIM from
build_like_their_parents_sample.py (same functions, assets, and
coordinates), so the cover and Page 2 are pixel-identical to
the approved sample pages
(like-their-parents-sample-cover-p2-v1.pdf, SHA-256 053ad7d0).

The v1 vector ground line is omitted: the pictures have opaque
white backgrounds, so a drawn ground line would be hidden in
patches behind the picture frames. Picture frames must NOT
overlap (a later picture would cover the earlier one's subject).
Panels on Pages 4 and 5 are white-filled with a navy outline, so
the pictures' white backgrounds blend with no visible seam.

Illustrations used here (10 of the 14 in illustrations/): the 8
approved sample characters plus young-tomato-plant and
big-tomato-plant. The lamb, sheep, bean-leaf, and young-bean-plant
pictures belong to the practice pack only and are NOT used here.

Approved text is verbatim from
~/workspace/your_files/like-their-parents/like-their-parents-PLAN.md
(2026-12-10), with her three wording corrections of 2026-12-11
applied. Only "like" and "different" are bolded, both on P2.

The v4 textbook contains raster illustrations: the zero-raster
rule is lifted for this redesign by her instruction to use the
same pictures as the other packs.
"""

import hashlib
import os
import subprocess

from pypdf import PdfReader, PdfWriter
from reportlab.lib.colors import HexColor
from reportlab.lib.pagesizes import LETTER
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.utils import ImageReader
from reportlab.pdfbase.pdfmetrics import stringWidth
from reportlab.pdfgen import canvas
from reportlab.platypus import Paragraph

OUT_DIR = os.path.expanduser(
    "~/workspace/your_files/like-their-parents")
IMG_DIR = os.path.join(OUT_DIR, "illustrations")
BUNDLE = os.path.join(OUT_DIR, "like-their-parents-v4.pdf")

PAGE_W, PAGE_H = LETTER  # 612 x 792
MARGIN = 54
CONTENT_W = PAGE_W - 2 * MARGIN  # 504

NAVY = HexColor("#1F3A5F")
INK = HexColor("#202A33")
GRAY = HexColor("#5A6B7A")
LIGHT_GRAY = HexColor("#C9D2D9")
WHITE = HexColor("#FFFFFF")

TITLE_FONT = "Helvetica-Bold"
BODY_FONT = "Helvetica"

BODY_STYLE = ParagraphStyle(
    "body", fontName=BODY_FONT, fontSize=18, leading=27,
    textColor=INK, alignment=0, spaceAfter=0)


# ---------------------------------------------------------------------------
# Illustrations (JPEG, prepped, pure-white backgrounds). One ImageReader
# per picture, created once and reused, so reportlab embeds each
# picture once.
# ---------------------------------------------------------------------------

def _load(name):
    return ImageReader(os.path.join(IMG_DIR, name))

PUPPY = _load("puppy.jpg")            # 800x575, aspect 1.391
MOTHER_DOG = _load("mother-dog.jpg")  # 800x629, aspect 1.272
KITTEN = _load("kitten.jpg")          # 800x722, aspect 1.108
MOTHER_CAT = _load("mother-cat.jpg")  # 800x686, aspect 1.166
CHICK = _load("chick.jpg")            # 576x800, aspect 0.720
HEN = _load("hen.jpg")                # 772x800, aspect 0.965
YOUNG_SUN = _load("young-sunflower.jpg")  # 620x800, aspect 0.775
TALL_SUN = _load("tall-sunflower.jpg")    # 336x800, aspect 0.420
YOUNG_TOM = _load("young-tomato-plant.jpg")  # 400x800, aspect 0.500
BIG_TOM = _load("big-tomato-plant.jpg")      # 400x800, aspect 0.500


def _img(c, reader, cx, bottom, w):
    """Draw a picture centred on cx, standing on bottom, w points wide."""
    iw, ih = reader.getSize()
    h = w * ih / iw
    c.drawImage(reader, cx - w / 2, bottom, width=w, height=h,
                preserveAspectRatio=True, mask=None)
    return h


# ---------------------------------------------------------------------------
# Approved teaching text, verbatim from the plan.
# ---------------------------------------------------------------------------

P2_SENTENCES = [
    "Young animals look like their parents.",
    "A puppy looks like its mother dog.",
    "A kitten looks like its mother cat.",
    "A chick looks like a hen.",
    "<b>Like</b> means almost the same.",
    "<b>Different</b> means not the same.",
]

P3_SENTENCES = [
    "Young plants look like their parents too.",
    "A young sunflower looks like a tall sunflower.",
    "A young tomato plant looks like a big tomato plant.",
    "Young plants are like their parents, but not exactly like them.",
]

P4_SENTENCES = [
    "Young animals and plants are like their parents in some ways.",
    "A puppy and its mother both have fur.",
    "A kitten and its mother have the same ears.",
    "A chick and a hen both have feathers.",
    "A young sunflower and a tall sunflower have the same shape leaves.",
]

P5_SENTENCES = [
    "Young animals and plants are different from their parents "
    "in other ways.",
    "A puppy is smaller than its mother dog.",
    "A kitten has spots. Its mother cat does not have spots.",
    "A chick is smaller than a hen.",
    "A young sunflower is shorter than a tall sunflower.",
]

P6_SENTENCES = [
    "We can look carefully to find what is the same and what is "
    "different.",
    "Look at the shape.",
    "Look at the fur and the feathers.",
    "Look at the color and the size.",
    "Then we can tell what we see.",
    "I can say what is the same.",
    "I can say what is different.",
]

P7_FACTS = [
    "Young animals look like their parents.",
    "Young plants look like their parents.",
    "They are the same in some ways. They may have similar shapes, "
    "fur, feathers, or leaves.",
    "They are different in other ways. They can be a different size, "
    "color, or markings.",
    "Young animals and plants are like their parents, but not "
    "exactly like them.",
]

P2_LABELS = ["puppy and mother dog", "kitten and mother cat",
             "chick and hen"]
P3_LABELS = ["young sunflower", "tall sunflower",
             "young tomato plant", "big tomato plant"]
P4_LABELS = ["both have fur", "same ears", "both have feathers",
             "same shape leaves"]
P5_LABELS = ["smaller", "spots", "smaller", "shorter"]
P6_LABELS = ["both have fur", "smaller"]

PAGE_NAMES = [
    "p1-cover",
    "p2-young-animals-look-like-their-parents",
    "p3-young-plants-look-like-their-parents",
    "p4-alike-in-some-ways",
    "p5-different-in-other-ways",
    "p6-look-carefully",
    "p7-remember-these-facts",
]


# ---------------------------------------------------------------------------
# Drawing helpers (layout, from Book 6 via the v1 builder; the cover
# and Page 2 helpers are verbatim from the sample builder).
# ---------------------------------------------------------------------------

def _panel(c, x, y, w, h, fill):
    """A rounded panel with a navy outline. White fill, so the
    pictures' white backgrounds blend with no visible seam."""
    c.setFillColor(fill)
    c.setStrokeColor(NAVY)
    c.setLineWidth(2.0)
    c.roundRect(x, y, w, h, 8, stroke=1, fill=1)


def _label(c, text, cx, y, size=13.5):
    c.setFillColor(NAVY)
    c.setFont(TITLE_FONT, size)
    c.drawCentredString(cx, y, text)


def _heading(c, text, size=24):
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
        "Learning Made Simple | Like Their Parents, But Not Exactly "
        "| Page %d" % page_no)


def _body(c, sentences, top_y, space_after=10):
    """Draw each sentence as its own paragraph. Returns the bottom y."""
    y = top_y
    for s in sentences:
        p = Paragraph(s, BODY_STYLE)
        w, h = p.wrap(CONTENT_W, 1000)
        y -= h
        p.drawOn(c, MARGIN, y)
        y -= space_after
    return y


def _callout(c, text, cx, label_y, tip_y):
    """A label above a picture with a leader line and arrowhead
    pointing down at tip_y (just above the picture's top)."""
    _label(c, text, cx, label_y)
    c.setStrokeColor(NAVY)
    c.setLineWidth(1.5)
    c.line(cx, label_y - 8, cx, tip_y + 6)
    p = c.beginPath()
    p.moveTo(cx, tip_y)
    p.lineTo(cx - 5, tip_y + 10)
    p.lineTo(cx + 5, tip_y + 10)
    p.close()
    c.setFillColor(NAVY)
    c.drawPath(p, stroke=0, fill=1)


# ---------------------------------------------------------------------------
# Pages
# ---------------------------------------------------------------------------

def _page_cover(c):
    # VERBATIM from build_like_their_parents_sample.py.
    c.setFillColor(NAVY)
    c.setFont(TITLE_FONT, 36)
    c.drawCentredString(PAGE_W / 2, 650, "Like Their Parents,")
    c.drawCentredString(PAGE_W / 2, 600, "But Not Exactly")
    c.setFillColor(INK)
    c.setFont(BODY_FONT, 18)
    c.drawCentredString(PAGE_W / 2, 540, "A Grade 1 Science Book")
    c.setStrokeColor(NAVY)
    c.setLineWidth(1.2)
    c.line(PAGE_W / 2 - 60, 516, PAGE_W / 2 + 60, 516)
    # Puppy beside its mother dog on the left; young sunflower
    # beside a tall sunflower on the right. Same characters as
    # Page 2. Pictures stand on the same line (y=230). Frames
    # must NOT overlap: the pictures have opaque white
    # backgrounds, so a later picture would cover the earlier
    # one's subject (v1 of this sample cut the puppy's nose).
    _img(c, PUPPY, 107.5, 230, 95)
    _img(c, MOTHER_DOG, 230.5, 230, 135)
    _img(c, YOUNG_SUN, 372, 230, 116)
    _img(c, TALL_SUN, 488.5, 230, 101)
    c.setFillColor(GRAY)
    c.setFont(BODY_FONT, 14)
    c.drawCentredString(PAGE_W / 2, 100, "Learning Made Simple")
    c.showPage()


def _page2(c):
    # VERBATIM from build_like_their_parents_sample.py.
    _heading(c, "Young Animals Look Like Their Parents")
    bottom = _body(c, P2_SENTENCES, 664, space_after=10)
    print("page2 text bottom: %.0f" % bottom)
    # Three pairs in a row, each pair side by side, young on the
    # left and parent on the right, standing on the same line.
    # Frames must NOT overlap (opaque white backgrounds; the
    # first build of this sample cut the puppy's and kitten's
    # faces where frames overlapped).
    _img(c, PUPPY, 90, 265, 70)
    _img(c, MOTHER_DOG, 176, 265, 90)
    _img(c, KITTEN, 259, 265, 66)
    _img(c, MOTHER_CAT, 342, 265, 88)
    _img(c, CHICK, 429, 265, 58)
    _img(c, HEN, 506, 265, 84)
    _label(c, "puppy and mother dog", 138, 240)
    _label(c, "kitten and mother cat", 306, 240)
    _label(c, "chick and hen", 474, 240)
    _footer(c, 2)
    c.showPage()


def _page3(c):
    _heading(c, "Young Plants Look Like Their Parents")
    bottom = _body(c, P3_SENTENCES, 664, space_after=10)
    print("page3 text bottom: %.0f" % bottom)
    # Two pairs side by side: sunflowers on the left, tomato
    # plants on the right. Same-shape leaves at plainly different
    # sizes, with the parent plant's leaves the bigger ones: the
    # young sunflower's leaves fill a bigger fraction of its
    # frame than the tall sunflower's do, so the young plant is
    # drawn narrower (w70, leaves ~23pt) than the tall plant
    # (w95, leaves ~32pt). Sunflower leaves are broad and
    # heart-shaped; tomato leaves are narrower and pointed, so
    # the two kinds are told apart at a glance. All four stand
    # on the same line (y=250); labels at y=225 in 12pt so the
    # two long tomato labels cannot run together. Frames must
    # NOT overlap.
    #   young sun: w70  h90,  frame [95, 165],    top 340
    #   tall sun:  w95  h226, frame [177.5, 272.5], top 476
    #   young tom: w95  h190, frame [327.5, 422.5], top 440
    #   big tom:   w100 h200, frame [455, 555],   top 450
    # The young tomato seedling fills only 46% of its frame
    # height, so at w95 it stands ~87pt tall against the big
    # plant's ~170pt: a believable young stage, not a speck.
    _img(c, YOUNG_SUN, 130, 250, 70)
    _img(c, TALL_SUN, 225, 250, 95)
    _img(c, YOUNG_TOM, 375, 250, 95)
    _img(c, BIG_TOM, 505, 250, 100)
    _label(c, "young sunflower", 130, 225, size=12)
    _label(c, "tall sunflower", 225, 225, size=12)
    _label(c, "young tomato plant", 375, 225, size=12)
    _label(c, "big tomato plant", 505, 225, size=12)
    _footer(c, 3)
    c.showPage()


def _dog_pair(c, cx, gy):
    _img(c, PUPPY, cx - 53, gy, 95)
    _img(c, MOTHER_DOG, cx + 53, gy, 105)


def _cat_pair(c, cx, gy):
    _img(c, KITTEN, cx - 50, gy, 90)
    _img(c, MOTHER_CAT, cx + 50, gy, 100)


def _chick_pair(c, cx, gy):
    _img(c, CHICK, cx - 48, gy, 58)
    _img(c, HEN, cx + 48, gy, 92)


def _sunflower_pair(c, cx, gy):
    # Same ordering as Page 3: the tall plant's leaves render
    # bigger than the young plant's (tall w50, leaves ~17pt;
    # young w40, leaves ~13pt). The height difference is the
    # dominant visible difference in the small panel.
    _img(c, YOUNG_SUN, cx - 45, gy, 40)
    _img(c, TALL_SUN, cx + 45, gy, 50)


def _pair_panels(c, captions, draw_pairs):
    """Four small panels in a 2x2 grid, same layout and order on
    P4 and P5. Each panel holds one pair and its caption. Pictures
    stand on gy = y0+40; the tallest picture (tall sunflower,
    h119) tops at y0+159, 9pt below the panel top. Frames stay
    clear of the panel borders and of each other."""
    xs = [54, 314]
    ys = [268, 85]
    w, h = 244, 168
    idx = 0
    for y0 in ys:
        for x0 in xs:
            _panel(c, x0, y0, w, h, WHITE)
            draw_pairs[idx](c, x0 + w / 2, y0 + 40)
            _label(c, captions[idx], x0 + w / 2, y0 + 12)
            idx += 1


def _page4(c):
    _heading(c, "Alike in Some Ways")
    bottom = _body(c, P4_SENTENCES, 664, space_after=6)
    print("page4 text bottom: %.0f" % bottom)
    _pair_panels(c, P4_LABELS, [
        _dog_pair,
        _cat_pair,
        _chick_pair,
        _sunflower_pair,
    ])
    _footer(c, 4)
    c.showPage()


def _page5(c):
    _heading(c, "Different in Other Ways")
    bottom = _body(c, P5_SENTENCES, 664, space_after=6)
    print("page5 text bottom: %.0f" % bottom)
    # Same four pairs, same layout and order as Page 4.
    _pair_panels(c, P5_LABELS, [
        _dog_pair,
        _cat_pair,
        _chick_pair,
        _sunflower_pair,
    ])
    _footer(c, 5)
    c.showPage()


def _page6(c):
    _heading(c, "Look Carefully")
    # The first five sentences sit above the pictures; the two
    # "I can say" lines sit below them, so the page does not read
    # as a wall of text. The pair and callouts dominate the page.
    bottom = _body(c, P6_SENTENCES[:5], 664, space_after=12)
    print("page6 text bottom (top block): %.0f" % bottom)
    # One large pair, puppy and mother dog, standing on y=215.
    #   puppy: w150 h108, frame [120, 270], top 323
    #   mother: w185 h145, frame [312.5, 497.5], top 360
    _img(c, PUPPY, 195, 215, 150)
    _img(c, MOTHER_DOG, 405, 215, 185)
    # "both have fur" points at the mother dog's fur; "smaller"
    # points at the puppy beside its mother.
    _callout(c, "both have fur", 405, 395, 364)
    _callout(c, "smaller", 195, 360, 327)
    bottom2 = _body(c, P6_SENTENCES[5:], 185, space_after=12)
    print("page6 text bottom (I can say): %.0f" % bottom2)
    _footer(c, 6)
    c.showPage()


def _page7(c):
    _heading(c, "Remember These Facts")
    bottom = _body(c, P7_FACTS, 664, space_after=24)
    print("page7 text bottom: %.0f" % bottom)
    # Puppy with its mother dog and a young sunflower with a tall
    # sunflower together, echoing the cover. No labels. All stand
    # on y=150; frames must NOT overlap.
    #   puppy: w90 h65, frame [80, 170], top 215
    #   mother: w120 h94, frame [175, 295], top 244
    #   young sun: w55 h71, frame [352.5, 407.5], top 221
    #   tall sun: w68 h162, frame [456, 524], top 312
    # (Body text ends at y=328, so the tall sunflower's top at
    # 312 clears it. The tall plant's leaves render bigger than
    # the young plant's, as on Page 3.)
    _img(c, PUPPY, 125, 150, 90)
    _img(c, MOTHER_DOG, 235, 150, 120)
    _img(c, YOUNG_SUN, 380, 150, 55)
    _img(c, TALL_SUN, 490, 150, 68)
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


def _sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        h.update(f.read())
    return h.hexdigest()


def _plain(text):
    return text.replace("<b>", "").replace("</b>", "")


ALL_SENTENCES = (P2_SENTENCES + P3_SENTENCES + P4_SENTENCES
                 + P5_SENTENCES + P6_SENTENCES + P7_FACTS)
ALL_LABELS = (P2_LABELS + P3_LABELS + P4_LABELS + P5_LABELS
              + P6_LABELS)

FORBIDDEN = ("gene", "genes", "dna", "inherit", "inherited",
             "inheritance", "trait", "adaptation", "species", "breed",
             "hybrid", "clone", "metamorphosis", "copy")


def build():
    os.makedirs(OUT_DIR, exist_ok=True)
    c = canvas.Canvas(BUNDLE, pagesize=LETTER)
    _page_cover(c)
    _page2(c)
    _page3(c)
    _page4(c)
    _page5(c)
    _page6(c)
    _page7(c)
    c.save()

    reader = PdfReader(BUNDLE)
    assert len(reader.pages) == 7, "bundle must have 7 pages"
    # Split every page into its own per-page PDF, losslessly.
    for i, name in enumerate(PAGE_NAMES):
        w = PdfWriter()
        w.add_page(reader.pages[i])
        with open(os.path.join(
                OUT_DIR, "like-their-parents-%s-v4.pdf" % name),
                "wb") as f:
            w.write(f)

    # Preview for the one revised page (4), 300 dpi. Final
    # previews for the other pages are the approved v2/v3 renders.
    for page_no in (4,):
        subprocess.run(["pdftoppm", "-png", "-r", "300", "-singlefile",
                        "-f", str(page_no), "-l", str(page_no),
                        BUNDLE,
                        os.path.join(OUT_DIR,
                                     "tb-preview-%d-v4" % page_no)],
                       check=True)

    # Verbatim text checks: every approved sentence present, no dash.
    text = "\n".join((p.extract_text() or "") for p in reader.pages)
    norm = " ".join(text.split())
    for s in ALL_SENTENCES:
        ps = _plain(s)
        assert ps in norm, "missing approved sentence: %s" % ps
    for lab in ALL_LABELS:
        assert lab in norm, "missing label: %s" % lab
    assert "Like Their Parents," in norm, "missing cover title"
    assert "But Not Exactly" in norm, "missing cover title line 2"
    assert "A Grade 1 Science Book" in norm, "missing cover subtitle"
    assert "Learning Made Simple" in norm, "missing cover brand"
    assert "\u2014" not in text, "em dash found"
    assert "\u2013" not in text, "en dash found"
    # Scope guardrails: no forbidden words, no "learn from", no
    # "child", no questions, no standards codes.
    low = norm.lower()
    for word in FORBIDDEN:
        assert word not in low, "forbidden word present: %s" % word
    assert "learn from" not in low, "'learn from' must not appear"
    assert "child" not in low, "'child' must not appear"
    assert text.count("?") == 0, "unexpected question mark count: %d" % (
        text.count("?"))
    for code in ("1-LS3-1", "1-LS1", "NGSS"):
        assert code not in norm, "standards code present: %s" % code
    # Vocabulary bold only where first introduced: "like" and
    # "different", both on P2.
    bold_src = " ".join(P2_SENTENCES)
    assert "<b>Like</b>" in bold_src, "'Like' not bolded on P2"
    assert "<b>Different</b>" in bold_src, "'Different' not bolded on P2"
    assert bold_src.count("<b>") == 2, "only two bold words allowed"
    for s in (P3_SENTENCES + P4_SENTENCES + P5_SENTENCES
              + P6_SENTENCES + P7_FACTS):
        assert "<b>" not in s, "bold outside P2: %s" % s
    # Page size: every page US Letter 612x792.
    for p in reader.pages:
        assert float(p.mediabox.width) == 612
        assert float(p.mediabox.height) == 792

    print("built %s %s" % (BUNDLE, _sha8(BUNDLE)))
    for name in PAGE_NAMES:
        path = os.path.join(
            OUT_DIR, "like-their-parents-%s-v4.pdf" % name)
        print("  %s %s" % (name, _sha8(path)))


if __name__ == "__main__":
    build()
