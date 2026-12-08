#!/usr/bin/env python3
"""Grade 1 Science - How Animals Care for Their Young Practice.

Plan approved by her 2026-12-08, with one improvement: on Page 3
the children classify the ACTION SHOWN, not the animal itself, so
each picture must show the action clearly (mother bird feeding
chicks, mother dog feeding puppies, emperor penguin keeping its
chick warm, mother bear protecting her cubs). Pages 1, 2, 4 and 5
follow the plan as approved 2026-12-05. The Parent Guide adds her
2026-12-08 note: animal calls can communicate different needs
depending on the situation, so encourage observation rather than
assuming a sound always means one particular need.

Visual revision (r2, 2026-12-08): she approved the activities but
not the v1 illustrations. Page 1 gains a fourth animal, a kitten
with "Meow", in four spacious rows. Pages 2, 3, 4 and 5 are
redrawn larger, with clearer actions and recognizable anatomy:
no stick legs, no floating animals, no merged blobs. All
wording, directions, questions and answers stay exactly as
approved, except the Page 1 kitten row and the Parent Guide
answer key. Outputs carry an -r2 suffix so nothing collides
with the cached v1 files.

Visual revision round 2 (r3, 2026-12-08): she approved the
content, text, layout and activity structure but not several
r2 illustrations. ONLY the drawings change. Page 1: the kitten
is redrawn with sturdy tapered legs and rounded paws, like the
puppy on the same page. Page 2: checked, every small animal
already clean, no drawing changed. Page 3: the mother dog and
puppies are redrawn as a lying mother with a rounder body, a
belly that sags, a head turned down toward the puppies, four
visible paws, and two bigger, clearly separate puppies with
heads pressed up to nurse. Page 4: row 1 (b) is replaced by a
new scene, the chick alone in its nest while the parent bird
flies away up and to the right, wings raised, motion lines
behind it; row 2 (a) reuses the new lying mother with the
puppies' heads resting down and eyes closed, keeping warm.
Page 5 and the Parent Guide are NOT rebuilt; their r2 files
stay current. The r3 bundle carries P1-P4 fresh and P5 copied
verbatim from the r2 bundle. Outputs carry an -r3 suffix.

Photo revision (r4, 2026-12-08): after three vector rounds
she asked whether the pack could use realistic pictures
instead, then approved a photo set: 10 free Pexels photos
plus 5 generated pictures (the nursing dog, the penguin
keeping its chick warm on its feet, the kitten, the mother
bear with cubs, and the mother dog with her puppy). This
builder is a COPY of the r3 builder with only the
illustration parts changed: every animal picture is now a
photograph, placed in the same slot the vector drawing
occupied. All wording, directions, questions, answers,
layout and activity structure stay exactly as in r3. The
vector builder is kept intact in case she wants to go back.
The two small prompt pictures on Page 4 (a chick chirping,
puppies huddling close) stay vector: no suitable photo
exists for huddling puppies and no new images were
generated. Outputs carry an -r4 suffix. All five pages are
rebuilt fresh; the Parent Guide is still the r2 file.

Targeted corrections (r5, 2026-12-08): she reviewed the r4
photo pack and asked for four changes. Page 1: remove all
curved sound-wave marks and standardize the four photos to
one size (90x120, one portrait aspect, centre-cropped, so
the chick, puppy, baby penguin and kitten all read at the
same size). Page 2: remove all sound-wave marks, keep the
activity and photos. Page 3: no changes, carried over
verbatim from the r4 bundle. Page 4: row 1 (b) is now a free
Pexels photo of a small brown songbird flying away from a
twig (the r4 osprey was a different species from the bulbul
in (a)); row 2 (a) is now a generated picture of a mother
dog curled around her sleeping puppies, keeping them warm
(the r4 nursing photo read as feeding). Page 5: option (c)
is now a generated picture of an emperor penguin sliding on
its belly across the snow (the r4 sleeping penguin was too
close to the warming answer). No wording changes anywhere.
Outputs carry an -r5 suffix; only Pages 1, 2, 4 and 5 are
rebuilt and previewed. The r4 builder is kept intact.

Targeted correction (r6, 2026-12-08): she reviewed the r5
pack and asked for one educational correction to Page 2
only. The photographs alone did not say what signal each
young animal was giving, so each left photo now carries its
sentence underneath it: "The chick chirps for food.", "The
puppy whines for help.", "The baby penguin calls its
parent." The right captions now name the parent and the
action: "Parent comes to its chick.", "Mother bird brings
food.", "Mother dog comes to help." The mother dog response
photo is KEPT: at full size it clearly shows the mother
bending down to nuzzle her sleeping puppy, attending to it,
so no new picture was needed and no data was used. Rows are
spread out so the page stays spacious with room to draw the
matching lines. No sound-wave marks return. Only Page 2 is
rebuilt; Pages 1, 3, 4 and 5 are carried over verbatim from
the r5 bundle. Outputs carry an -r6 suffix. The r5 builder
is kept intact.

Targeted correction (r7, 2026-12-08): she approved Page 2
with one small text correction only. The puppy sentence
under the left photo now reads "The puppy whines. It
needs help." instead of "The puppy whines for help.",
still on two centred lines. Nothing else changes: not the
other two left sentences, not the three right captions,
not the photographs, layout, spacing, or answer positions.
Only Page 2 is rebuilt; Pages 1, 3, 4 and 5 are carried
over verbatim from the r6 bundle. Outputs carry an -r7
suffix. The r6 builder is kept intact.

Five student pages plus a separate 1-page Parent Guide. Companion
to the mini-textbook "How Animals Care for Their Young" (Book 5,
finalized and locked 2026-12-05, muse/grade1-handoff commit
69f23692). In r4 the animal pictures are photographs (10 free
Pexels photos, 5 generated pictures), all converted to real
JPEG before building so reportlab embeds them as DCT, never
as raw RGB. The two small Page 4 prompt pictures stay vector.
No standards codes on student pages or the Parent Guide. The
approved "For adults" guidance lives in
for-adults-guidance.txt for the future website resource page,
never in the guide PDF.

Shared design code (logo, header, footer) is imported verbatim
from build_phonics_az.py, which carries the canonical
generate_worksheet.py::draw_logo. Do not fork it here. The
header title is the full pack title at 15pt because the title
is long; the subtitle is "Practice". The animal drawing
functions are copied verbatim from the Book 5 textbook
builder, so the animals stay recognizable. The previews are
for her one visual review only. Do not lock, commit, push,
upload, or publish.
"""

import hashlib
import math
import os
import subprocess
from io import BytesIO

from PIL import Image

from reportlab.lib.colors import HexColor
from reportlab.lib.pagesizes import letter as _letter  # noqa: F401
from reportlab.pdfgen import canvas
from reportlab.pdfbase.pdfmetrics import stringWidth
from reportlab.platypus import Paragraph
from reportlab.lib.styles import ParagraphStyle

from pypdf import PdfReader, PdfWriter

from build_phonics_az import (NAVY, PAGE_HEIGHT, PAGE_WIDTH, TEAL,
                              draw_footer, draw_header, draw_logo)

TITLE = "How Animals Care for Their Young"
SUBTITLE = "Practice"

ADULT_GREY = HexColor("#37474F")
PANEL_FILL = HexColor("#F4F9F9")
PANEL_STROKE = HexColor("#D9E7E7")
BOX_STROKE = HexColor("#7FA3B5")
LIGHT_TEAL = HexColor("#E3F2F2")
GOLD = HexColor("#F4B63E")
GOLD_DARK = HexColor("#D9A400")
BROWN = HexColor("#8B5A2B")
DOG_BROWN = HexColor("#B07A45")
WOOD_LIGHT = HexColor("#E9C46A")
ORANGE = HexColor("#E8862E")
KITTEN = HexColor("#E8A25C")
PINK = HexColor("#F2A0A0")
SOIL = HexColor("#A67C52")
CREAM = HexColor("#F7F0DC")
PENGUIN_GRAY = HexColor("#8A97A3")
INK = HexColor("#202A33")
GRAY = HexColor("#5A6B7A")

STROKE = 2.0  # one consistent outline weight for every illustration
TITLE_FONT = "Helvetica-Bold"
BODY_FONT = "Helvetica"

LABEL_STYLE = ParagraphStyle(
    "label", fontName=TITLE_FONT, fontSize=13.5, leading=18,
    textColor=NAVY, alignment=1, spaceAfter=0)
CAPTION_STYLE = ParagraphStyle(
    "caption", fontName=BODY_FONT, fontSize=13.5, leading=18,
    textColor=INK, alignment=0, spaceAfter=0)

OUT_DIR = os.path.join(os.path.expanduser("~"), "workspace", "your_files",
                       "how-animals-care-for-their-young-practice")
STOCK_DIR = os.path.join(OUT_DIR, "stock")
PREP_DIR = os.path.join(OUT_DIR, "photos_r7")

# ---------------------------------------------------------------------------
# Photographs (r4). Every photo is prepared as a REAL JPEG at exactly
# the slot aspect before building, so reportlab embeds it as DCT.
# Several stock downloads are WebP despite their .jpg names, so the
# format is never trusted from the filename: PIL opens, converts to
# RGB, and saves as JPEG. mode "cover": centre-crop to the slot
# aspect (only used where the subject is centred and the sides are
# empty). mode "contain": scale to fit inside the slot, padded with
# white, so nothing is ever cut. box: an optional (left, upper,
# right, lower) pixel crop applied first, e.g. to cut the partial
# chicks out of the chick photo. (tw, th) is the slot size in
# points; prepared files are rendered at 4x for print.
# ---------------------------------------------------------------------------

PHOTO_SPECS = {
    # Page 1 rows (slot 90x120), reused for Page 2 signals.
    # r5: all four photos share one portrait aspect (0.75) and
    # one box size, centre-cropped, subjects whole. The chick
    # box keeps the partial chicks out; the puppy box keeps the
    # adult dog behind it out; the kitten box keeps the whole
    # kitten, tail to paws, inside.
    "chick": (os.path.join(STOCK_DIR, "chick-alt.jpg"),
              (128, 188, 412, 566), "cover", 90, 120),
    "puppy": (os.path.join(STOCK_DIR, "puppy.jpg"),
              (70, 120, 495, 687), "cover", 90, 120),
    "baby-penguin": (os.path.join(STOCK_DIR, "baby-penguin.jpg"),
                     None, "cover", 90, 120),
    "kitten": (os.path.join(OUT_DIR, "kitten-generated.jpg"),
               (470, 0, 1430, 1280), "cover", 90, 120),
    # Page 2 responses (slot 130x110).
    "penguin-parent-chick": (
        os.path.join(STOCK_DIR, "penguin-parent-chick.jpg"),
        (0, 0, 476, 715), "contain", 130, 110),
    "bird-feeding-branch-2": (
        os.path.join(STOCK_DIR, "bird-feeding-branch.jpg"),
        None, "cover", 130, 110),
    "mother-dog-puppy": (
        os.path.join(OUT_DIR, "mother-dog-puppy-generated.jpg"),
        None, "contain", 130, 110),
    # Page 3 panels (slot 152x101).
    "bird-feeding-nest": (
        os.path.join(STOCK_DIR, "bird-feeding-nest.jpg"),
        None, "contain", 152, 101),
    "penguin-feet-3": (
        os.path.join(OUT_DIR, "penguin-chick-on-feet.jpg"),
        None, "contain", 152, 101),
    "bear": (os.path.join(OUT_DIR, "mother-bear-cubs-generated.jpg"),
             None, "contain", 152, 101),
    "nursing": (os.path.join(OUT_DIR, "mother-dog-nursing-test.jpg"),
                None, "contain", 152, 101),
    # Page 4 choices.
    "bird-feeding-branch-4": (
        os.path.join(STOCK_DIR, "bird-feeding-branch.jpg"),
        None, "contain", 126, 84),
    # r5: a small brown songbird flying away from a twig, a
    # free Pexels photo, the same kind of small parent bird as
    # the bulbul in (a). Same 126x84 slot as (a).
    "songbird-flying": (
        os.path.join(STOCK_DIR, "songbird-flying.jpg"),
        None, "contain", 126, 84),
    # r5: a generated picture of a mother dog curled around
    # her sleeping puppies, keeping them warm. Same 126x84
    # slot the nursing photo occupied.
    "mother-dog-warming": (
        os.path.join(OUT_DIR, "mother-dog-warming.jpg"),
        None, "contain", 126, 84),
    "dog-running": (os.path.join(STOCK_DIR, "dog-running.jpg"),
                    None, "contain", 126, 84),
    # Page 5 choices.
    "penguin-feet-5": (
        os.path.join(OUT_DIR, "penguin-chick-on-feet.jpg"),
        None, "cover", 146, 139),
    "penguin-swimming": (
        os.path.join(STOCK_DIR, "penguin-swimming.jpg"),
        None, "contain", 93, 139),
    # r5: a generated picture of an emperor penguin sliding on
    # its belly across the snow, flippers out. Contain, so the
    # whole penguin stays visible: the bird is wide, so it
    # shows at 146x97 inside the 146x139 slot.
    "penguin-tobogganing": (
        os.path.join(OUT_DIR, "penguin-tobogganing.jpg"),
        None, "contain", 146, 139),
}

PREPARED = {}


def _prep_photos():
    """Prepare every photo as a real JPEG at its slot aspect."""
    os.makedirs(PREP_DIR, exist_ok=True)
    for key, (src, box, mode, tw, th) in PHOTO_SPECS.items():
        assert os.path.exists(src), "photo missing: %s" % src
        im = Image.open(src).convert("RGB")
        if box:
            im = im.crop(box)
        scale = 4
        cw, ch = tw * scale, th * scale
        if mode == "cover":
            target = tw / th
            w, h = im.size
            if w / h > target:
                nw = int(h * target)
                x0 = (w - nw) // 2
                im = im.crop((x0, 0, x0 + nw, h))
            else:
                nh = int(w / target)
                y0 = (h - nh) // 2
                im = im.crop((0, y0, w, y0 + nh))
            im = im.resize((cw, ch), Image.LANCZOS)
        else:  # contain: fit inside, white padding, nothing cut
            im.thumbnail((cw, ch), Image.LANCZOS)
            canvas_im = Image.new("RGB", (cw, ch), (255, 255, 255))
            canvas_im.paste(im, ((cw - im.size[0]) // 2,
                                 (ch - im.size[1]) // 2))
            im = canvas_im
        out = os.path.join(PREP_DIR, key + ".jpg")
        im.save(out, "JPEG", quality=88)
        PREPARED[key] = out
        print("prepared %s -> %s (%s, %d bytes)"
              % (key, out, Image.open(out).format,
                 os.path.getsize(out)))


def _photo(c, key, x, y, w, h):
    """Draw a prepared photo into its slot. The file is already
    exactly w x h in aspect, so there is no stretch."""
    c.drawImage(PREPARED[key], x, y, width=w, height=h,
                preserveAspectRatio=False, mask=None)

# ---------------------------------------------------------------------------
# Approved content, verbatim
# ---------------------------------------------------------------------------

P1_TITLE = "How Do Young Animals Communicate?"
P1_INSTRUCTION = ("Draw a line from each young animal to the sound "
                  "it makes.")
# Animals top to bottom: chick, puppy, baby penguin, kitten.
# Sound pills top to bottom, shuffled: Whine, Call, Meow, Chirp.
# Answers: chick to Chirp, puppy to Whine, baby penguin to Call,
# kitten to Meow.
P1_PILLS = ["Whine", "Call", "Meow", "Chirp"]

P2_TITLE = "Match the Signal to the Response"
P2_INSTRUCTION = ("Draw a line from each young animal to what its "
                  "parent does.")
# Signals top to bottom, each with its sentence under the
# photo so the child can read what the young animal is
# saying: chick chirps for food, puppy whines and needs help,
# baby penguin calls its parent. Responses top to bottom,
# shuffled:
# parent comes to its chick, mother bird brings food, mother
# dog comes to help. Answers: chick chirps, mother bird
# brings food; puppy whines, mother comes to help; baby
# penguin calls, parent comes to it. Each response names its
# animal, so the match is one-to-one and unambiguous. Each
# sentence and caption is split into two centred lines.
P2_SIGNALS = [("The chick chirps", "for food."),
              ("The puppy whines.", "It needs help."),
              ("The baby penguin", "calls its parent.")]
P2_RESPONSES = [("Parent comes to", "its chick."),
                ("Mother bird", "brings food."),
                ("Mother dog", "comes to help.")]

P3_TITLE = "Feeding or Protecting?"
P3_INSTRUCTION = ("Draw a line from each picture to the box that "
                  "tells what the parent is doing.")
P3_BOX_FEEDING = "Feeding"
P3_BOX_PROTECTING = "Protecting"
# Pictures: top left mother bird feeding chicks (Feeding),
# top right emperor penguin keeping its chick warm
# (Protecting), bottom left mother bear protecting her cubs
# (Protecting), bottom right mother dog feeding puppies
# (Feeding). Neutral labels name the animals only; they do
# not state the action.
P3_LABELS = ["Mother bird and chicks",
             "Emperor penguin and chick",
             "Mother bear and cubs",
             "Mother dog and puppies"]

P4_TITLE = "What Happens Next?"
P4_INSTRUCTION = ("Look at the pattern. Circle what the parent "
                  "does next.")
P4_ROW1_CAPTION = "A chick chirps."
P4_ROW2_CAPTION = "Puppies huddle close."

P5_TITLE = "Show What You Know"
P5_INSTRUCTION = ("Part A: Answer each question. Write your "
                  "answer on the line.")
P5_Q1 = "A puppy whines. What does it need?"
P5_Q2 = "A baby penguin calls. What does its parent do?"
P5_Q3 = "A mother bear keeps her cubs close. What is she doing?"
P5_PARTB_HEADING = "Part B: A new situation"
P5_PARTB_TEXT = ("A baby penguin is cold. It calls for its "
                 "parent. What will its parent do? Circle the "
                 "picture.")

GUIDE_TITLE = "How to Help with This Pack"
GUIDE_INTRO = ("Your child just read Book 5, How Animals Care for "
               "Their Young. This pack lets them use those ideas, "
               "one page at a time.")

ADULT_GUIDANCE = ("Talk about how young animals tell their parents "
                  "what they need. Listen for sounds together, a "
                  "bird chirping or a dog whining, and ask what the "
                  "animal might need. When you read the pages, ask "
                  "your child what the parent will do next and why. "
                  "Let your child explain the pattern in their own "
                  "words.")

GUIDE_SECTIONS = [
    ("What your child learns",
     ["Your child learns that young animals communicate what they "
      "need, that parents respond by feeding, warming, and "
      "protecting, and that these are patterns that help young "
      "animals survive and grow."]),
    ("How to help",
     ["Page 1: Say each sound word together first, Chirp, Whine, "
      "Call, Meow, then let your child draw the lines.",
      "Page 2: Ask what each young animal is saying before your "
      "child matches it to the parent.",
      "Page 3: Ask what the parent is doing in each picture before "
      "your child chooses Feeding or Protecting.",
      "Page 4: Read the first picture aloud as a pattern, then ask "
      "what the parent does next and why.",
      "Page 5: Let your child answer in their own words first, "
      "then help them write the short answer."]),
    ("About animal calls",
     ["Animal calls can communicate different needs depending on "
      "the situation. A chirp might mean hunger at one time and "
      "cold at another. Encourage your child to look at what is "
      "happening around the animal, rather than assuming a sound "
      "always means one particular need."]),
    ("Answers",
     [("Page 1", "Chick to Chirp. Puppy to Whine. Baby penguin to "
       "Call. Kitten to Meow."),
      ("Page 2", "Chick chirps, mother bird brings food. Puppy "
       "whines, mother comes to help. Baby penguin calls, parent "
       "comes to it."),
      ("Page 3", "Feeding: mother bird feeding chicks, mother dog "
       "feeding puppies. Protecting: emperor penguin keeping its "
       "chick warm, mother bear protecting her cubs."),
      ("Page 4", "(a) in both rows. The mother bird brings food, "
       "and the mother dog keeps the puppies warm."),
      ("Page 5", "Part A: Help. Comes to it. Protecting them. "
       "Part B: (a) the parent penguin keeps its chick warm on "
       "its feet.")]),
    ("If your child finds it hard",
     ["Go back to Book 5 and look at the pictures together. Talk "
      "about what each young animal needs and what its parent "
      "does. Then try one page again."]),
    ("Try this next: Watch and Listen",
     ["Watch a pet or a bird outside together. Listen to the "
      "sound it makes. Ask what it might need, and look for clues "
      "in what it is doing. Watch quietly and do not touch wild "
      "animals."]),
]

GUIDE_FOOTER = ("Grade 1 Science: How Animals Care for Their Young "
                "Practice. For parents, not for the child.")


# ---------------------------------------------------------------------------
# Layout helpers (copied from the Book 4 practice builder)
# ---------------------------------------------------------------------------

def _fit(text, font, size, max_w, what):
    """Fail the build if a line would overflow its panel."""
    w = stringWidth(text, font, size)
    assert w <= max_w, "%s is %.1fpt, over %dpt: %r" % (
        what, w, max_w, text)
    return w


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


def _pill(pdf, text, cx, cy, w=150, h=46, size=13):
    """A sound or response word in a light rounded pill,
    centred at (cx, cy). The child draws a line to it."""
    _panel(pdf, cx - w / 2, cy - h / 2, w, h)
    _fit(text, "Helvetica-Bold", size, w - 16, "pill text")
    pdf.setFillColor(NAVY)
    pdf.setFont("Helvetica-Bold", size)
    pdf.drawCentredString(cx, cy - 4, text)


def _ground(pdf, x1, x2, y):
    """A short brown ground line under a scene."""
    pdf.setStrokeColor(BROWN)
    pdf.setLineWidth(2)
    pdf.line(x1, y, x2, y)


# ---------------------------------------------------------------------------
# Drawing helpers (copied verbatim from the Book 5 textbook builder)
# ---------------------------------------------------------------------------

def _arrow(c, x1, y1, x2, y2, color=NAVY, width=STROKE, head=10):
    """A straight line with a filled triangle arrowhead at the far end."""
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


def _label(c, text, cx, y, size=13.5):
    c.setFillColor(NAVY)
    c.setFont(TITLE_FONT, size)
    c.drawCentredString(cx, y, text)


def _wrap_label(c, text, cx, top_y, width=190):
    """A centred bold navy label, wrapped to width, drawn below top_y.
    Returns the bottom y."""
    p = Paragraph(text, LABEL_STYLE)
    w, h = p.wrap(width, 1000)
    p.drawOn(c, cx - w / 2, top_y - h)
    return top_y - h


def _wrap_caption(c, text, cx, top_y, width=240):
    """A centred caption, wrapped to width, drawn below top_y.
    Returns the bottom y."""
    p = Paragraph(text, CAPTION_STYLE)
    w, h = p.wrap(width, 1000)
    p.drawOn(c, cx - w / 2, top_y - h)
    return top_y - h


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
    # Tail: two lines at the back.
    c.setLineWidth(2)
    c.line(cx - 14 * s, cy + 2 * s, cx - 24 * s, cy + 8 * s)
    c.line(cx - 14 * s, cy - 2 * s, cx - 24 * s, cy - 4 * s)
    # Legs: two short lines with tiny feet.
    c.setLineWidth(2.5)
    c.line(cx - 4 * s, cy - 10 * s, cx - 4 * s, cy - 18 * s)
    c.line(cx + 4 * s, cy - 10 * s, cx + 4 * s, cy - 18 * s)
    c.setLineWidth(2)
    c.line(cx - 7 * s, cy - 18 * s, cx - 1 * s, cy - 18 * s)
    c.line(cx + 1 * s, cy - 18 * s, cx + 7 * s, cy - 18 * s)


def _dog_leg(c, cx, cy, lx_top, ly_top, lx_paw, ly_paw, s=1.0):
    """One dog leg: a sturdy tapered shape from the body down to a
    rounded paw. Wide enough to read as a real leg, nearly vertical
    so the dog stands squarely."""
    p = c.beginPath()
    p.moveTo(cx + (lx_top - 3.5) * s, cy + ly_top * s)
    p.lineTo(cx + (lx_top + 3.5) * s, cy + ly_top * s)
    p.lineTo(cx + (lx_paw + 3) * s, cy + ly_paw * s)
    p.lineTo(cx + (lx_paw - 3) * s, cy + ly_paw * s)
    p.close()
    c.setFillColor(DOG_BROWN)
    c.setStrokeColor(NAVY)
    c.setLineWidth(1.5)
    c.drawPath(p, stroke=1, fill=1)
    c.ellipse(cx + (lx_paw - 4.5) * s, cy + (ly_paw - 2) * s,
              cx + (lx_paw + 4.5) * s, cy + (ly_paw + 2.8) * s,
              stroke=1, fill=1)


def _dog(c, cx, cy, s=1.0):
    """A small dog in side view, facing right. Four sturdy tapered
    legs with rounded paws, a rounded body, a head with a floppy ear
    and snout, and a curved tail."""
    c.setFillColor(DOG_BROWN)
    c.setStrokeColor(NAVY)
    c.setLineWidth(STROKE)
    c.ellipse(cx - 24 * s, cy - 12 * s, cx + 14 * s, cy + 11 * s,
              stroke=1, fill=1)
    c.circle(cx + 18 * s, cy + 11 * s, 11 * s, stroke=1, fill=1)
    c.setFillColor(BROWN)
    c.ellipse(cx + 8 * s, cy + 9 * s, cx + 16 * s, cy + 23 * s,
              stroke=1, fill=1)
    c.setFillColor(DOG_BROWN)
    c.ellipse(cx + 24 * s, cy + 3 * s, cx + 34 * s, cy + 11 * s,
              stroke=1, fill=1)
    c.setFillColor(NAVY)
    c.circle(cx + 33 * s, cy + 9 * s, 2.5 * s, stroke=0, fill=1)
    c.circle(cx + 20 * s, cy + 14 * s, 2 * s, stroke=0, fill=1)
    c.setStrokeColor(NAVY)
    c.setLineWidth(3.5)
    c.setLineCap(1)
    p = c.beginPath()
    p.moveTo(cx - 22 * s, cy + 2 * s)
    p.curveTo(cx - 30 * s, cy + 8 * s, cx - 30 * s, cy + 16 * s,
              cx - 24 * s, cy + 20 * s)
    c.drawPath(p, stroke=1, fill=0)
    c.setLineCap(0)
    _dog_leg(c, cx, cy, -15, -8, -17, -22, s)
    _dog_leg(c, cx, cy, -6, -10, -7, -23, s)
    _dog_leg(c, cx, cy, 4, -10, 5, -23, s)
    _dog_leg(c, cx, cy, 12, -8, 13, -22, s)


def _kitten_leg(c, cx, cy, top_x, paw_x, s=1.0):
    """One kitten leg: a sturdy tapered column from the body down
    to a rounded paw. Same construction as _dog_leg, in ginger,
    so the kitten stands on real legs, not sticks: wide at the
    top, slightly narrower at the paw, with a rounded paw that
    is part of the leg, not a flat oval stuck on sideways."""
    p = c.beginPath()
    p.moveTo(cx + (top_x - 3.5) * s, cy + 14 * s)
    p.lineTo(cx + (top_x + 3.5) * s, cy + 14 * s)
    p.lineTo(cx + (paw_x + 3) * s, cy + 2 * s)
    p.lineTo(cx + (paw_x - 3) * s, cy + 2 * s)
    p.close()
    c.setFillColor(KITTEN)
    c.setStrokeColor(NAVY)
    c.setLineWidth(1.5)
    c.drawPath(p, stroke=1, fill=1)
    c.ellipse(cx + (paw_x - 4.5) * s, cy, cx + (paw_x + 4.5) * s,
              cy + 4.5 * s, stroke=1, fill=1)


def _kitten(c, cx, cy, s=1.0):
    """A small ginger kitten standing, facing right, meowing: a
    round body, a head with pointy ears, a tail curving up, and
    an open mouth with whiskers. Four sturdy tapered legs with
    rounded paws, evenly spaced, all feet on the ground line,
    so the kitten stands squarely like the puppy on the same
    page. cy is the ground (feet) line."""
    # Legs first, so the body covers their tops.
    for top_x, paw_x in ((-13, -13), (-4, -4), (5, 5), (13, 13)):
        _kitten_leg(c, cx, cy, top_x, paw_x, s)
    # Tail: a thick curve rising from the rear, so it reads as
    # a tail, not a thin line.
    c.setStrokeColor(NAVY)
    c.setLineWidth(5.5)
    c.setLineCap(1)
    p = c.beginPath()
    p.moveTo(cx - 20 * s, cy + 20 * s)
    p.curveTo(cx - 30 * s, cy + 26 * s, cx - 30 * s, cy + 40 * s,
              cx - 22 * s, cy + 46 * s)
    c.drawPath(p, stroke=1, fill=0)
    c.setLineCap(0)
    # Body: a round ginger ellipse.
    c.setFillColor(KITTEN)
    c.setStrokeColor(NAVY)
    c.setLineWidth(STROKE)
    c.ellipse(cx - 22 * s, cy + 10 * s, cx + 16 * s, cy + 32 * s,
              stroke=1, fill=1)
    # Belly patch: a cream oval on the front underside.
    c.setFillColor(CREAM)
    c.ellipse(cx - 2 * s, cy + 13 * s, cx + 14 * s, cy + 26 * s,
              stroke=0, fill=1)
    # Head: a circle at the front, slightly up.
    c.setFillColor(KITTEN)
    c.circle(cx + 20 * s, cy + 36 * s, 11 * s, stroke=1, fill=1)
    # Ears: two pointy triangles on top of the head, with pink
    # inner ears.
    for ex in (12, 24):
        p = c.beginPath()
        p.moveTo(cx + ex * s, cy + 44 * s)
        p.lineTo(cx + (ex + 4) * s, cy + 56 * s)
        p.lineTo(cx + (ex + 9) * s, cy + 44 * s)
        p.close()
        c.setFillColor(KITTEN)
        c.drawPath(p, stroke=1, fill=1)
        p = c.beginPath()
        p.moveTo(cx + (ex + 2) * s, cy + 45 * s)
        p.lineTo(cx + (ex + 4) * s, cy + 51 * s)
        p.lineTo(cx + (ex + 7) * s, cy + 45 * s)
        p.close()
        c.setFillColor(PINK)
        c.drawPath(p, stroke=0, fill=1)
    # Eye.
    c.setFillColor(NAVY)
    c.circle(cx + 22 * s, cy + 39 * s, 2 * s, stroke=0, fill=1)
    # Nose: a tiny pink triangle at the front of the face.
    p = c.beginPath()
    p.moveTo(cx + 29 * s, cy + 35 * s)
    p.lineTo(cx + 33 * s, cy + 35 * s)
    p.lineTo(cx + 31 * s, cy + 32 * s)
    p.close()
    c.setFillColor(PINK)
    c.drawPath(p, stroke=0, fill=1)
    # Open mouth: a small dark oval under the nose.
    c.setFillColor(NAVY)
    c.ellipse(cx + 28 * s, cy + 28 * s, cx + 34 * s, cy + 32 * s,
              stroke=0, fill=1)
    # Whiskers: two thin lines each side of the snout.
    c.setStrokeColor(NAVY)
    c.setLineWidth(1)
    c.line(cx + 30 * s, cy + 34 * s, cx + 40 * s, cy + 36 * s)
    c.line(cx + 30 * s, cy + 32 * s, cx + 40 * s, cy + 30 * s)


def _chick(c, cx, cy, s=1.0, beak_open=True):
    """A baby bird (chick): a round fluffy cream body, a small head,
    and an open orange beak pointing up and right. cy is the ground
    (feet) line."""
    # Legs.
    c.setStrokeColor(NAVY)
    c.setLineWidth(2)
    c.line(cx - 4 * s, cy + 6 * s, cx - 4 * s, cy)
    c.line(cx + 4 * s, cy + 6 * s, cx + 4 * s, cy)
    c.line(cx - 7 * s, cy, cx - 1 * s, cy)
    c.line(cx + 1 * s, cy, cx + 7 * s, cy)
    # Body: a round fluffy ball.
    c.setFillColor(CREAM)
    c.setStrokeColor(NAVY)
    c.setLineWidth(STROKE)
    c.ellipse(cx - 13 * s, cy + 4 * s, cx + 13 * s, cy + 26 * s,
              stroke=1, fill=1)
    # Head: a smaller ball on top, slightly forward.
    c.circle(cx + 4 * s, cy + 28 * s, 9 * s, stroke=1, fill=1)
    # Wing: a small gold oval on the body.
    c.setFillColor(GOLD)
    c.ellipse(cx - 10 * s, cy + 10 * s, cx + 2 * s, cy + 20 * s,
              stroke=1, fill=1)
    # Eye.
    c.setFillColor(NAVY)
    c.circle(cx + 6 * s, cy + 30 * s, 1.8 * s, stroke=0, fill=1)
    # Beak: open, two small orange triangles pointing up-right.
    p = c.beginPath()
    p.moveTo(cx + 12 * s, cy + 30 * s)
    p.lineTo(cx + 22 * s, cy + 34 * s)
    p.lineTo(cx + 12 * s, cy + 32 * s)
    p.close()
    c.setFillColor(ORANGE)
    c.drawPath(p, stroke=0, fill=1)
    if beak_open:
        p = c.beginPath()
        p.moveTo(cx + 12 * s, cy + 28 * s)
        p.lineTo(cx + 22 * s, cy + 26 * s)
        p.lineTo(cx + 12 * s, cy + 26 * s)
        p.close()
        c.drawPath(p, stroke=0, fill=1)


def _sound_marks(c, x, y, s=1.0):
    """Two small navy arcs to the right of (x, y), like sound
    travelling out from a beak or mouth."""
    c.setStrokeColor(NAVY)
    c.setLineWidth(1.8)
    c.arc(x, y - 8 * s, x + 16 * s, y + 8 * s,
          startAng=-55, extent=110)
    c.arc(x + 7 * s, y - 13 * s, x + 23 * s, y + 13 * s,
          startAng=-55, extent=110)


def _nest(c, cx, cy, w=130, s=1.0):
    """A nest: a brown bowl with a flat rim and a few twig lines.
    (cx, cy) is the centre of the rim; the bowl hangs below it."""
    hw = w * s / 2
    hh = 30 * s
    p = c.beginPath()
    p.moveTo(cx - hw, cy)
    p.curveTo(cx - hw, cy - hh, cx + hw, cy - hh, cx + hw, cy)
    p.close()
    c.setFillColor(BROWN)
    c.setStrokeColor(NAVY)
    c.setLineWidth(STROKE)
    c.drawPath(p, stroke=1, fill=1)
    # Rim: a slightly darker band across the top.
    c.setFillColor(SOIL)
    c.ellipse(cx - hw, cy - 5 * s, cx + hw, cy + 5 * s,
              stroke=1, fill=1)
    # Twig lines across the bowl.
    c.setStrokeColor(NAVY)
    c.setLineWidth(1.2)
    c.line(cx - hw * 0.7, cy - 12 * s, cx + hw * 0.7, cy - 12 * s)
    c.line(cx - hw * 0.55, cy - 21 * s, cx + hw * 0.55, cy - 21 * s)


def _penguin(c, cx, cy, s=1.0):
    """An emperor penguin standing, facing right. cy is the ground
    (feet) line. Black back and head, white belly, a gold patch on
    the neck, and orange feet."""
    # Feet: two flat orange ovals on the ground.
    c.setFillColor(ORANGE)
    c.setStrokeColor(NAVY)
    c.setLineWidth(STROKE)
    c.ellipse(cx - 14 * s, cy - 3 * s, cx - 2 * s, cy + 3 * s,
              stroke=1, fill=1)
    c.ellipse(cx + 2 * s, cy - 3 * s, cx + 14 * s, cy + 3 * s,
              stroke=1, fill=1)
    # Body: a tall black oval.
    c.setFillColor(NAVY)
    c.ellipse(cx - 20 * s, cy + 2 * s, cx + 20 * s, cy + 82 * s,
              stroke=1, fill=1)
    # Belly: a white oval on the front.
    c.setFillColor(CREAM)
    c.ellipse(cx - 13 * s, cy + 6 * s, cx + 13 * s, cy + 66 * s,
              stroke=0, fill=1)
    # Flippers: two thin black shapes on the sides.
    c.setFillColor(NAVY)
    c.ellipse(cx - 24 * s, cy + 22 * s, cx - 16 * s, cy + 62 * s,
              stroke=1, fill=1)
    c.ellipse(cx + 16 * s, cy + 22 * s, cx + 24 * s, cy + 62 * s,
              stroke=1, fill=1)
    # Head: a black circle on top of the body.
    c.circle(cx, cy + 86 * s, 13 * s, stroke=1, fill=1)
    # Gold patch on the neck, on the front side.
    c.setFillColor(GOLD)
    c.ellipse(cx + 2 * s, cy + 72 * s, cx + 14 * s, cy + 84 * s,
              stroke=0, fill=1)
    # White patch around the eye.
    c.setFillColor(CREAM)
    c.ellipse(cx + 2 * s, cy + 88 * s, cx + 12 * s, cy + 96 * s,
              stroke=0, fill=1)
    # Beak: an orange triangle pointing right.
    p = c.beginPath()
    p.moveTo(cx + 11 * s, cy + 88 * s)
    p.lineTo(cx + 23 * s, cy + 85 * s)
    p.lineTo(cx + 11 * s, cy + 82 * s)
    p.close()
    c.setFillColor(ORANGE)
    c.drawPath(p, stroke=0, fill=1)
    # Eye.
    c.setFillColor(NAVY)
    c.circle(cx + 7 * s, cy + 91 * s, 1.8 * s, stroke=0, fill=1)


def _penguin_chick(c, cx, cy, s=1.0):
    """A baby penguin: a round fluffy grey chick with a white face,
    standing on thin legs. cy is the ground (feet) line."""
    c.setStrokeColor(NAVY)
    c.setLineWidth(2)
    c.line(cx - 4 * s, cy + 4 * s, cx - 4 * s, cy)
    c.line(cx + 4 * s, cy + 4 * s, cx + 4 * s, cy)
    c.line(cx - 7 * s, cy, cx - 1 * s, cy)
    c.line(cx + 1 * s, cy, cx + 7 * s, cy)
    # Body: a round grey ball.
    c.setFillColor(PENGUIN_GRAY)
    c.setStrokeColor(NAVY)
    c.setLineWidth(STROKE)
    c.ellipse(cx - 13 * s, cy + 2 * s, cx + 13 * s, cy + 28 * s,
              stroke=1, fill=1)
    # Head: a grey circle with a white face patch.
    c.circle(cx, cy + 32 * s, 10 * s, stroke=1, fill=1)
    c.setFillColor(CREAM)
    c.ellipse(cx - 2 * s, cy + 30 * s, cx + 10 * s, cy + 40 * s,
              stroke=0, fill=1)
    # Beak: a small black triangle pointing right.
    p = c.beginPath()
    p.moveTo(cx + 9 * s, cy + 34 * s)
    p.lineTo(cx + 17 * s, cy + 32 * s)
    p.lineTo(cx + 9 * s, cy + 30 * s)
    p.close()
    c.setFillColor(NAVY)
    c.drawPath(p, stroke=0, fill=1)
    # Eye.
    c.circle(cx + 4 * s, cy + 36 * s, 1.8 * s, stroke=0, fill=1)
    # Tiny flipper.
    c.setFillColor(PENGUIN_GRAY)
    c.ellipse(cx - 15 * s, cy + 10 * s, cx - 9 * s, cy + 22 * s,
              stroke=1, fill=1)


def _bear_leg(c, cx, cy, top_x, paw_x, s=1.0):
    """One bear leg: a sturdy tapered column from under the body
    down to a rounded paw on the ground. Much wider than a stick
    leg, so the bear stands on real legs."""
    p = c.beginPath()
    p.moveTo(cx + (top_x - 5) * s, cy + 26 * s)
    p.lineTo(cx + (top_x + 5) * s, cy + 26 * s)
    p.lineTo(cx + (paw_x + 4) * s, cy + 2 * s)
    p.lineTo(cx + (paw_x - 4) * s, cy + 2 * s)
    p.close()
    c.setFillColor(BROWN)
    c.setStrokeColor(NAVY)
    c.setLineWidth(1.5)
    c.drawPath(p, stroke=1, fill=1)
    c.ellipse(cx + (paw_x - 5.5) * s, cy, cx + (paw_x + 5.5) * s,
              cy + 5 * s, stroke=1, fill=1)


def _bear(c, cx, cy, s=1.0):
    """A mother bear in side view, facing right, standing on four
    sturdy legs. cy is the ground line. The body is one full rounded
    shape with a clear shoulder hump and a gently sagging belly, the
    legs are thick tapered columns with rounded paws, and the head
    has a rounded snout and small round ears."""
    # Legs first, so the body covers their tops.
    for top_x, paw_x in ((-26, -28), (-13, -12), (10, 12), (23, 25)):
        _bear_leg(c, cx, cy, top_x, paw_x, s)
    # Body: one closed path, full and rounded, with a shoulder hump
    # rising over the front shoulders and a gently sagging belly.
    c.setFillColor(BROWN)
    c.setStrokeColor(NAVY)
    c.setLineWidth(STROKE)
    p = c.beginPath()
    p.moveTo(cx - 34 * s, cy + 24 * s)
    p.curveTo(cx - 36 * s, cy + 44 * s, cx - 24 * s, cy + 56 * s,
              cx - 8 * s, cy + 58 * s)
    p.curveTo(cx + 4 * s, cy + 64 * s, cx + 14 * s, cy + 64 * s,
              cx + 26 * s, cy + 56 * s)
    p.curveTo(cx + 34 * s, cy + 48 * s, cx + 34 * s, cy + 34 * s,
              cx + 26 * s, cy + 24 * s)
    p.curveTo(cx + 10 * s, cy + 20 * s, cx - 16 * s, cy + 20 * s,
              cx - 34 * s, cy + 24 * s)
    p.close()
    c.drawPath(p, stroke=1, fill=1)
    # Tiny tail at the rear.
    c.circle(cx - 34 * s, cy + 36 * s, 5 * s, stroke=1, fill=1)
    # Head: a big circle at the front, overlapping the body.
    c.circle(cx + 34 * s, cy + 60 * s, 15 * s, stroke=1, fill=1)
    # Ears: two small round ears on top of the head.
    c.circle(cx + 24 * s, cy + 72 * s, 5.5 * s, stroke=1, fill=1)
    c.circle(cx + 36 * s, cy + 74 * s, 5.5 * s, stroke=1, fill=1)
    # Snout: a lighter rounded muzzle at the front of the head.
    c.setFillColor(WOOD_LIGHT)
    c.ellipse(cx + 38 * s, cy + 52 * s, cx + 52 * s, cy + 62 * s,
              stroke=1, fill=1)
    # Nose and eye.
    c.setFillColor(NAVY)
    c.circle(cx + 49 * s, cy + 58 * s, 2.5 * s, stroke=0, fill=1)
    c.circle(cx + 36 * s, cy + 64 * s, 2 * s, stroke=0, fill=1)


def _cub(c, cx, cy, s=0.55):
    """A bear cub: the same shape as the mother bear, smaller."""
    _bear(c, cx, cy, s=s)


def _feeding_bird(c, cx, cy, s=1.0):
    """A parent bird perched and leaning down-left toward its chicks,
    drawn with the same clear parts as _bird: a teal body, a head with
    an eye and an orange beak, a wing, a tail and legs. (cx, cy) is
    the body centre."""
    # Body: a teal ellipse.
    c.setFillColor(TEAL)
    c.setStrokeColor(NAVY)
    c.setLineWidth(STROKE)
    c.ellipse(cx - 16 * s, cy - 10 * s, cx + 16 * s, cy + 10 * s,
              stroke=1, fill=1)
    # Head: a circle at the front, slightly lowered.
    c.circle(cx - 13 * s, cy + 7 * s, 8 * s, stroke=1, fill=1)
    # Beak: an orange triangle pointing down-left to the chick.
    p = c.beginPath()
    p.moveTo(cx - 19 * s, cy + 9 * s)
    p.lineTo(cx - 29 * s, cy + 0 * s)
    p.lineTo(cx - 18 * s, cy + 2 * s)
    p.close()
    c.setFillColor(ORANGE)
    c.drawPath(p, stroke=0, fill=1)
    # Eye.
    c.setFillColor(NAVY)
    c.circle(cx - 11 * s, cy + 9 * s, 1.8 * s, stroke=0, fill=1)
    # Wing: a small curved line on the body.
    c.setStrokeColor(NAVY)
    c.setLineWidth(1.5)
    q = c.beginPath()
    q.moveTo(cx - 8 * s, cy + 4 * s)
    q.curveTo(cx - 2 * s, cy - 2 * s, cx + 6 * s, cy - 2 * s,
              cx + 8 * s, cy + 4 * s)
    c.drawPath(q, stroke=1, fill=0)
    # Tail: two lines at the back.
    c.setLineWidth(2)
    c.line(cx + 14 * s, cy + 3 * s, cx + 24 * s, cy + 8 * s)
    c.line(cx + 14 * s, cy - 3 * s, cx + 24 * s, cy + 1 * s)
    # Legs: two short lines from the body down to the nest rim,
    # with tiny feet.
    c.setLineWidth(2.5)
    c.line(cx - 5 * s, cy - 10 * s, cx - 5 * s, cy - 19 * s)
    c.line(cx + 5 * s, cy - 10 * s, cx + 5 * s, cy - 19 * s)
    c.setLineWidth(2)
    c.line(cx - 8 * s, cy - 19 * s, cx - 2 * s, cy - 19 * s)
    c.line(cx + 2 * s, cy - 19 * s, cx + 8 * s, cy - 19 * s)


def _feeding_scene(c, cx, base_y, s=1.0):
    """A mother bird feeding two chicks in a nest. The nest sits on
    base_y; the two chicks sit inside it, nestled down so their
    feet are below the rim and their heads rise out of the nest.
    The parent bird is perched on a branch above the nest, and a
    fat wiggly worm dangles from its beak down to the nearer
    chick's open beak, so the feeding reads at a glance."""
    rim_y = base_y + 30 * s
    # Nest, centred a little left so the parent has room. The
    # bowl hangs to the ground line.
    _nest(c, cx - 9 * s, rim_y, w=110, s=s)
    # Two chicks nestled in the nest, beaks open upward. Their
    # feet sit below the rim, so they read as inside the nest.
    _chick(c, cx - 39 * s, rim_y - 10, s=0.95)
    _chick(c, cx + 11 * s, rim_y - 10, s=0.9)
    # Parent bird perched on a branch above the nest, feet on
    # the branch, beak pointing down-left to the chicks.
    branch_y = base_y + 84 * s
    c.setStrokeColor(BROWN)
    c.setLineWidth(2.5)
    c.line(cx + 24 * s, branch_y, cx + 68 * s, branch_y)
    bx = cx + 48 * s
    by = branch_y + 19
    _feeding_bird(c, bx, by, s=1.0)
    # A fat wiggly worm from the parent's beak tip down to the
    # nearer chick's open beak. The nearer chick's beak tip is
    # at (cx + 11*s + 22*0.9, rim_y - 10 + 34*0.9).
    c.setStrokeColor(BROWN)
    c.setLineWidth(4)
    p = c.beginPath()
    p.moveTo(bx - 29, by)
    p.curveTo(bx - 22, by - 15, bx - 32, by - 28, bx - 29, by - 40)
    p.curveTo(bx - 23, by - 48, bx - 26, by - 53,
              cx + 11 * s + 19.8, rim_y - 10 + 30.6)
    c.drawPath(p, stroke=1, fill=0)


# ---------------------------------------------------------------------------
# New drawings for this practice pack (same style, new compositions)
# ---------------------------------------------------------------------------

def _penguin_chick_open(c, cx, cy, s=1.0):
    """A baby penguin calling: the textbook chick with a small
    lower-beak wedge, so the beak reads as open, plus sound
    marks to the right of the beak."""
    _penguin_chick(c, cx, cy, s=s)
    # Lower beak: a small navy triangle just below the upper beak.
    p = c.beginPath()
    p.moveTo(cx + 9 * s, cy + 29 * s)
    p.lineTo(cx + 16 * s, cy + 25 * s)
    p.lineTo(cx + 9 * s, cy + 27 * s)
    p.close()
    c.setFillColor(NAVY)
    c.drawPath(p, stroke=0, fill=1)


def _lying_mother_dog(c, cx, cy, s=1.0):
    """A mother dog lying on her side: a full rounded body with
    a belly that sags down in the middle, a raised chest, a head
    held up and turned down toward her puppies, four short paws
    on the ground, and a tail curving at the rear. cy is the
    ground line. The puppies are drawn by the caller, after the
    mother, so they sit clearly in front of her belly. The paws
    are drawn first, so the body covers their tops and they read
    as part of the dog, not as loose shapes."""
    # Four paws on the ground first: two front paws stretched
    # forward under the chest, two hind paws at the rear.
    for paw_x, top_y in ((cx + 36 * s, cy + 22 * s),
                         (cx + 46 * s, cy + 22 * s),
                         (cx - 48 * s, cy + 26 * s),
                         (cx - 38 * s, cy + 26 * s)):
        p = c.beginPath()
        p.moveTo(paw_x - 3 * s, top_y)
        p.lineTo(paw_x + 3 * s, top_y)
        p.lineTo(paw_x + 2.5 * s, cy + 2 * s)
        p.lineTo(paw_x - 2.5 * s, cy + 2 * s)
        p.close()
        c.setFillColor(DOG_BROWN)
        c.setStrokeColor(NAVY)
        c.setLineWidth(1.5)
        c.drawPath(p, stroke=1, fill=1)
        c.ellipse(paw_x - 4 * s, cy, paw_x + 4 * s, cy + 4 * s,
                  stroke=1, fill=1)
    # Tail: a curve at the rear, up over the back.
    c.setStrokeColor(NAVY)
    c.setLineWidth(3)
    c.setLineCap(1)
    p = c.beginPath()
    p.moveTo(cx - 52 * s, cy + 22 * s)
    p.curveTo(cx - 62 * s, cy + 28 * s, cx - 62 * s, cy + 36 * s,
              cx - 54 * s, cy + 38 * s)
    c.drawPath(p, stroke=1, fill=0)
    c.setLineCap(0)
    # Body: one full rounded shape, lying down. The top rises
    # over the shoulders and the belly sags down in the middle,
    # so the body reads as a dog lying down, not a flat loaf.
    c.setFillColor(DOG_BROWN)
    c.setStrokeColor(NAVY)
    c.setLineWidth(STROKE)
    p = c.beginPath()
    p.moveTo(cx - 52 * s, cy + 24 * s)
    p.curveTo(cx - 52 * s, cy + 42 * s, cx - 24 * s, cy + 46 * s,
              cx + 8 * s, cy + 44 * s)
    p.curveTo(cx + 34 * s, cy + 42 * s, cx + 46 * s, cy + 34 * s,
              cx + 46 * s, cy + 24 * s)
    p.curveTo(cx + 44 * s, cy + 18 * s, cx + 20 * s, cy + 15 * s,
              cx, cy + 15 * s)
    p.curveTo(cx - 20 * s, cy + 15 * s, cx - 44 * s, cy + 17 * s,
              cx - 52 * s, cy + 24 * s)
    p.close()
    c.drawPath(p, stroke=1, fill=1)
    # Head: a circle at the front, held up and turned down
    # toward the puppies.
    c.circle(cx + 52 * s, cy + 42 * s, 12 * s, stroke=1, fill=1)
    # Floppy ear.
    c.setFillColor(BROWN)
    c.ellipse(cx + 43 * s, cy + 40 * s, cx + 51 * s, cy + 54 * s,
              stroke=1, fill=1)
    # Snout pointing down toward the puppies, and nose.
    c.setFillColor(DOG_BROWN)
    c.ellipse(cx + 54 * s, cy + 30 * s, cx + 66 * s, cy + 40 * s,
              stroke=1, fill=1)
    c.setFillColor(NAVY)
    c.circle(cx + 64 * s, cy + 35 * s, 2.5 * s, stroke=0, fill=1)
    c.circle(cx + 54 * s, cy + 45 * s, 2 * s, stroke=0, fill=1)


def _puppy_nursing(c, px, cy, s=1.0):
    """One puppy nursing: a clearly separate small animal in a
    lighter tan than the mother, lying on the ground with its
    head raised up so its nose touches her belly. (px, cy) is
    the centre of the puppy's body on the ground line."""
    # Body: a rounded shape lying on the ground.
    c.setFillColor(WOOD_LIGHT)
    c.setStrokeColor(NAVY)
    c.setLineWidth(1.5)
    c.ellipse(px - 15 * s, cy, px + 15 * s, cy + 16 * s,
              stroke=1, fill=1)
    # Head: a circle raised up at the front of the body, so its
    # top touches the mother's belly.
    c.circle(px + 9 * s, cy + 13 * s, 8 * s, stroke=1, fill=1)
    # Ear: a small brown flop on top of the head.
    c.setFillColor(BROWN)
    c.ellipse(px + 3 * s, cy + 17 * s, px + 9 * s, cy + 24 * s,
              stroke=1, fill=1)
    # Eye, and a nose at the very top of the head, touching
    # the mother's belly.
    c.setFillColor(NAVY)
    c.circle(px + 11 * s, cy + 16 * s, 1.8 * s, stroke=0, fill=1)
    c.circle(px + 10 * s, cy + 21 * s, 2 * s, stroke=0, fill=1)
    # Tiny tail at the rear of the body.
    c.setStrokeColor(NAVY)
    c.setLineWidth(1.5)
    c.line(px - 14 * s, cy + 9 * s, px - 19 * s, cy + 14 * s)


def _puppy_warming(c, px, cy, s=1.0):
    """One puppy keeping warm: a clearly separate small animal
    in a lighter tan than the mother, lying flat on the ground
    against her belly with its head resting down and its eyes
    closed. Unlike the nursing puppy, its head is down, not
    raised up to her belly. (px, cy) is the centre of the
    puppy's body on the ground line."""
    # Body: a rounded shape lying flat on the ground.
    c.setFillColor(WOOD_LIGHT)
    c.setStrokeColor(NAVY)
    c.setLineWidth(1.5)
    c.ellipse(px - 15 * s, cy, px + 15 * s, cy + 14 * s,
              stroke=1, fill=1)
    # Head: a circle resting on the ground at the front of the
    # body, with a closed eye (a short line) and a floppy ear.
    c.circle(px + 9 * s, cy + 7 * s, 7 * s, stroke=1, fill=1)
    c.setFillColor(BROWN)
    c.ellipse(px + 3 * s, cy + 9 * s, px + 9 * s, cy + 16 * s,
              stroke=1, fill=1)
    c.setStrokeColor(NAVY)
    c.setLineWidth(1.5)
    c.line(px + 10 * s, cy + 8 * s, px + 14 * s, cy + 8 * s)
    # Nose at the front of the head.
    c.setFillColor(NAVY)
    c.circle(px + 16 * s, cy + 8 * s, 1.8 * s, stroke=0, fill=1)
    # Tiny tail at the rear of the body.
    c.setStrokeColor(NAVY)
    c.line(px - 14 * s, cy + 8 * s, px - 19 * s, cy + 13 * s)


def _nursing_dog(c, cx, cy, s=1.0):
    """A mother dog lying on her side, feeding her puppies. Two
    puppies lie on the ground under her belly, clearly separate
    animals in a lighter tan, each with a head, ear, eye and
    nose pressed up against her belly, with a clear gap between
    them and a clear gap between them and her paws. cy is the
    ground line."""
    _lying_mother_dog(c, cx, cy, s=s)
    # Two puppies, heads raised up to nurse, with a clear gap
    # between them.
    _puppy_nursing(c, cx - 26 * s, cy, s=s)
    _puppy_nursing(c, cx + 18 * s, cy, s=s)


def _warming_dog(c, cx, cy, s=1.0):
    """A mother dog lying down, keeping two puppies warm. The
    puppies lie flat against her belly with their heads resting
    down on the ground and their eyes closed, tucked under her.
    Unlike the nursing scene, no puppy's head is raised up to
    her belly. cy is the ground line."""
    _lying_mother_dog(c, cx, cy, s=s)
    # Two puppies, heads resting down, eyes closed, with a
    # clear gap between them.
    _puppy_warming(c, cx - 26 * s, cy, s=s)
    _puppy_warming(c, cx + 18 * s, cy, s=s)


def _motion_lines(c, cx, cy, s=1.0):
    """Three short navy lines to the left of (cx, cy), showing
    something moving away to the right."""
    c.setStrokeColor(NAVY)
    c.setLineWidth(2)
    for dx, dy in ((-38, 6), (-44, 16), (-38, 26)):
        c.line(cx + dx * s, cy + dy * s, cx + (dx + 15) * s,
               cy + dy * s)


def _bird_flying_away_scene(c, cx, cy, s=1.0):
    """A parent bird flying AWAY from its chick: the chick sits
    alone in its nest below, looking up, while the parent flies
    up and away to the right, wings raised, motion lines
    trailing behind it. (cx, cy) is the centre of the nest rim.
    The chick in the nest is the point: without it, a flying
    bird alone does not say what the parent is doing wrong."""
    # Nest with the chick alone in it, looking up. The chick's
    # feet sit below the rim, so it reads as inside the nest.
    _nest(c, cx, cy, w=64, s=s)
    _chick(c, cx, cy - 8, s=0.75)
    # Ground line under the nest.
    _ground(c, cx - 42 * s, cx + 42 * s, cy - 34 * s)
    # The parent bird, flying up and away to the right, well
    # clear of the nest.
    bx, by = cx + 58 * s, cy + 62 * s
    c.saveState()
    c.translate(bx, by)
    c.rotate(25)
    # Body: a teal ellipse, tilted nose-up.
    c.setFillColor(TEAL)
    c.setStrokeColor(NAVY)
    c.setLineWidth(STROKE)
    c.ellipse(-17 * s, -9 * s, 17 * s, 9 * s, stroke=1, fill=1)
    # Head: a circle at the front (up-right).
    c.circle(14 * s, 7 * s, 8 * s, stroke=1, fill=1)
    # Beak: an orange triangle pointing up-right.
    p = c.beginPath()
    p.moveTo(20 * s, 10 * s)
    p.lineTo(30 * s, 12 * s)
    p.lineTo(20 * s, 4 * s)
    p.close()
    c.setFillColor(ORANGE)
    c.drawPath(p, stroke=0, fill=1)
    # Eye.
    c.setFillColor(NAVY)
    c.circle(15 * s, 9 * s, 1.8 * s, stroke=0, fill=1)
    # Wing raised above the body: a curved shape sweeping up.
    c.setFillColor(TEAL)
    c.setStrokeColor(NAVY)
    c.setLineWidth(1.5)
    p = c.beginPath()
    p.moveTo(-6 * s, 6 * s)
    p.curveTo(-2 * s, 22 * s, 8 * s, 26 * s, 12 * s, 16 * s)
    p.curveTo(6 * s, 14 * s, -2 * s, 12 * s, -6 * s, 6 * s)
    p.close()
    c.drawPath(p, stroke=1, fill=1)
    # Tail: two lines at the back.
    c.setLineWidth(2)
    c.line(-15 * s, 2 * s, -26 * s, 8 * s)
    c.line(-15 * s, -2 * s, -26 * s, -2 * s)
    c.restoreState()
    # Motion lines trailing behind the bird, to its left.
    c.setStrokeColor(NAVY)
    c.setLineWidth(2)
    for dx, dy in ((-58, 8), (-64, 18), (-58, 28)):
        c.line(bx + dx * s, by + dy * s, bx + (dx + 15) * s,
               by + dy * s)


def _dog_running_away(c, cx, cy, s=1.0):
    """A dog running away to the right, with motion lines behind
    it and no puppies nearby."""
    _dog(c, cx, cy, s=s)
    _motion_lines(c, cx, cy, s=s)


def _penguin_sleeping(c, cx, cy, s=1.0):
    """A penguin asleep: the textbook penguin with a closed eye
    (a short line instead of a dot) and two Z letters above its
    head."""
    _penguin(c, cx, cy, s=s)
    # Closed eye: cover the open-eye dot with a cream patch,
    # then draw a short closed line across it.
    c.setFillColor(CREAM)
    c.circle(cx + 7 * s, cy + 91 * s, 2.6 * s, stroke=0, fill=1)
    c.setStrokeColor(NAVY)
    c.setLineWidth(1.8)
    c.line(cx + 4 * s, cy + 91 * s, cx + 10 * s, cy + 91 * s)
    # Z letters above the head.
    c.setFillColor(NAVY)
    c.setFont(TITLE_FONT, 14 * s)
    c.drawString(cx + 16 * s, cy + 104 * s, "Z")
    c.setFont(TITLE_FONT, 10 * s)
    c.drawString(cx + 26 * s, cy + 112 * s, "Z")


def _penguin_swimming(c, cx, cy, s=1.0):
    """A penguin swimming away: the textbook penguin tilted
    forward, with wave lines under it and motion lines behind
    it."""
    c.saveState()
    c.translate(cx, cy)
    c.rotate(-18)
    _penguin(c, 0, 0, s=s)
    c.restoreState()
    # Wave lines under the penguin.
    c.setStrokeColor(TEAL)
    c.setLineWidth(2)
    for wy in (cy - 6 * s, cy - 14 * s):
        p = c.beginPath()
        p.moveTo(cx - 42 * s, wy)
        p.curveTo(cx - 28 * s, wy + 5 * s, cx - 14 * s, wy - 5 * s,
                  cx, wy)
        p.curveTo(cx + 14 * s, wy + 5 * s, cx + 28 * s, wy - 5 * s,
                  cx + 42 * s, wy)
        c.drawPath(p, stroke=1, fill=0)
    _motion_lines(c, cx, cy + 20 * s, s=s)


def _two_line_caption(c, lines, cx, top_y, size=12, max_w=170):
    """Two centred bold navy lines under a photo, at top_y and
    top_y - 15. The wording is fixed by the caller, so the
    split is exact and never auto-wrapped."""
    c.setFillColor(NAVY)
    c.setFont(TITLE_FONT, size)
    y = top_y
    for line in lines:
        _fit(line, TITLE_FONT, size, max_w, "caption line")
        c.drawCentredString(cx, y, line)
        y -= 15
    return y


# ---------------------------------------------------------------------------
# Pages
# ---------------------------------------------------------------------------

def build_p1_page(c):
    _header(c)
    _page_title(c, P1_TITLE, None, P1_INSTRUCTION)
    # Four spacious rows: photo on the left (x 100-190), sound
    # pill on the right (cx 452). Pills are shuffled so no answer
    # sits under its animal. r5: the sound-wave marks are gone,
    # and all four photos are the same size, 90x120, centred in
    # their rows, with the pills centred on their photos. The
    # middle of each row stays empty for the matching lines.
    # Ground lines are dropped: each photo carries its own ground.
    rows = [
        # (photo bottom y, photo key)
        (472, "chick"),
        (339, "puppy"),
        (206, "baby-penguin"),
        (73, "kitten"),
    ]
    for ground, key in rows:
        _photo(c, key, 100, ground, 90, 120)
    for pill, cy in zip(P1_PILLS, (532, 399, 266, 133)):
        _pill(c, pill, 452, cy)
    draw_footer(c)
    c.showPage()


def build_p2_page(c):
    _header(c)
    _page_title(c, P2_TITLE, None, P2_INSTRUCTION)
    # Three rows: signal photo on the left with its sentence
    # under it, parent response photo on the right with its
    # caption under it. Responses are shuffled so no answer
    # sits under its signal, and each response names its
    # animal, so the match is one-to-one: chick chirps for
    # food -> mother bird brings food; puppy whines, it needs help
    # -> mother dog comes to help; baby penguin calls its
    # parent -> parent comes to its chick. r6: the sentences
    # under the left photos say what each young animal is
    # signalling, because the photos alone did not say it.
    # The sound-wave marks stay gone. Rows are spread out
    # (pitch 168) so the page stays spacious and the middle
    # stays empty for the matching lines. The signal photos
    # reuse the Page 1 photos of the same young animals, so
    # the pack stays consistent. Ground lines are dropped:
    # each photo carries its own ground.
    # Row 1: chick chirps for food.
    _photo(c, "chick", 95, 470, 85, 113)
    _two_line_caption(c, P2_SIGNALS[0], 137.5, 452)
    # Row 2: puppy whines. It needs help.
    _photo(c, "puppy", 95, 302, 85, 113)
    _two_line_caption(c, P2_SIGNALS[1], 137.5, 284)
    # Row 3: baby penguin calls its parent.
    _photo(c, "baby-penguin", 95, 134, 85, 113)
    _two_line_caption(c, P2_SIGNALS[2], 137.5, 116)
    # Response 1 (top): parent comes to its chick. The parent
    # penguin bends down to its chick.
    _photo(c, "penguin-parent-chick", 385, 470, 130, 110)
    _two_line_caption(c, P2_RESPONSES[0], 450, 452, max_w=150)
    # Response 2 (middle): mother bird brings food.
    _photo(c, "bird-feeding-branch-2", 385, 302, 130, 110)
    _two_line_caption(c, P2_RESPONSES[1], 450, 284, max_w=150)
    # Response 3 (bottom): mother dog comes to help. The
    # mother dog bends down to nuzzle her puppy.
    _photo(c, "mother-dog-puppy", 385, 134, 130, 110)
    _two_line_caption(c, P2_RESPONSES[2], 450, 116, max_w=150)
    draw_footer(c)
    c.showPage()


def build_p3_page(c):
    # r5: NOT called. Page 3 is carried over verbatim from the
    # r4 bundle (see main); this function is kept only so the
    # r4 builder code stays complete.
    _header(c)
    _page_title(c, P3_TITLE, None, P3_INSTRUCTION)
    # Two by two grid of large picture panels on the left, two
    # boxes on the right. Each picture shows an action; the child
    # classifies the action, not the animal. Answers are mixed:
    # top left Feeding, top right Protecting, bottom left
    # Protecting, bottom right Feeding. Each photo is centred in
    # its panel above the label, at the same size the vector
    # scene occupied. Ground lines are dropped: each photo
    # carries its own ground.
    panels = [
        # (panel x, panel y, panel w, panel h, photo key, label)
        (60, 375, 168, 215, "bird-feeding-nest", P3_LABELS[0]),
        (236, 375, 168, 215, "penguin-feet-3", P3_LABELS[1]),
        (60, 140, 168, 215, "bear", P3_LABELS[2]),
        (236, 140, 168, 215, "nursing", P3_LABELS[3]),
    ]
    for px, py, pw, ph, key, label in panels:
        _panel(c, px, py, pw, ph, fill=HexColor("#FFFFFF"))
        _photo(c, key, px + 8, py + 68, 152, 101)
        _fit(label, "Helvetica-Bold", 10, 150, "P3 label")
        c.setFillColor(NAVY)
        c.setFont("Helvetica-Bold", 10)
        c.drawCentredString(px + pw / 2, py + 14, label)
    # The two boxes.
    _panel(c, 414, 450, 128, 130, fill=LIGHT_TEAL)
    _fit(P3_BOX_FEEDING, "Helvetica-Bold", 16, 112, "box label")
    c.setFillColor(TEAL)
    c.setFont("Helvetica-Bold", 16)
    c.drawCentredString(478, 511, P3_BOX_FEEDING)
    _panel(c, 414, 250, 128, 130, fill=LIGHT_TEAL)
    _fit(P3_BOX_PROTECTING, "Helvetica-Bold", 16, 112, "box label")
    c.setFillColor(TEAL)
    c.setFont("Helvetica-Bold", 16)
    c.drawCentredString(478, 311, P3_BOX_PROTECTING)
    draw_footer(c)
    c.showPage()


def build_p4_page(c):
    _header(c)
    _page_title(c, P4_TITLE, None, P4_INSTRUCTION)
    # Row 1: a chick chirps, then (a) mother bird brings food
    # or (b) mother bird flies away. Row 2: puppies huddle
    # close, then (a) mother dog keeps them warm or (b) mother
    # dog runs away. The two small prompt pictures on the left
    # stay vector, as in r3: no suitable photo exists for
    # puppies huddling close, and no new images were generated.
    # The four choice pictures are photos, centred in their
    # panels in the same slots the vector scenes occupied.
    _ground(c, 80, 165, 470)
    _chick(c, 120, 470, s=1.4)
    _sound_marks(c, 150, 515, s=1.0)
    _label(c, P4_ROW1_CAPTION, 120, 428, size=12.5)
    _arrow(c, 200, 485, 252, 485, width=3.0, head=14)
    _panel(c, 258, 405, 138, 175, fill=HexColor("#FFFFFF"))
    c.setFillColor(NAVY)
    c.setFont("Helvetica-Bold", 14)
    c.drawCentredString(327, 558, "(a)")
    _photo(c, "bird-feeding-branch-4", 264, 438, 126, 84)
    _panel(c, 408, 405, 138, 175, fill=HexColor("#FFFFFF"))
    c.setFillColor(NAVY)
    c.setFont("Helvetica-Bold", 14)
    c.drawCentredString(477, 558, "(b)")
    # r5: the parent bird flying away is now a small brown
    # songbird launching from a twig, the same kind of small
    # parent bird as the bulbul in (a), in the same 126x84
    # slot as (a). The r4 osprey was a different species.
    _photo(c, "songbird-flying", 414, 438, 126, 84)
    # Row 2: puppies huddle close, then (a) mother dog keeps
    # them warm or (b) mother dog runs away.
    _ground(c, 70, 175, 228)
    _dog(c, 90, 244, s=0.7)
    _dog(c, 145, 244, s=0.7)
    _wrap_label(c, P4_ROW2_CAPTION, 120, 205, width=150)
    _arrow(c, 200, 240, 252, 240, width=3.0, head=14)
    _panel(c, 258, 170, 138, 175, fill=HexColor("#FFFFFF"))
    c.setFillColor(NAVY)
    c.setFont("Helvetica-Bold", 14)
    c.drawCentredString(327, 323, "(a)")
    # r5: the warming dog is a new generated picture, a mother
    # dog curled around her sleeping puppies, keeping them
    # warm. The r4 nursing photo read as feeding.
    _photo(c, "mother-dog-warming", 264, 203, 126, 84)
    _panel(c, 408, 170, 138, 175, fill=HexColor("#FFFFFF"))
    c.setFillColor(NAVY)
    c.setFont("Helvetica-Bold", 14)
    c.drawCentredString(477, 323, "(b)")
    _photo(c, "dog-running", 414, 203, 126, 84)
    draw_footer(c)
    c.showPage()


def build_p5_page(c):
    _header(c)
    _page_title(c, P5_TITLE, None, P5_INSTRUCTION)
    # Part A: three questions, each with a ruled answer line.
    c.setFillColor(INK)
    c.setFont(BODY_FONT, 13)
    for q, qy, ly in ((P5_Q1, 560, 538),
                      (P5_Q2, 500, 478),
                      (P5_Q3, 440, 418)):
        _fit(q, BODY_FONT, 13, 492, "P5 question")
        c.drawString(60, qy, q)
        c.setStrokeColor(TEAL)
        c.setLineWidth(1.2)
        c.line(60, ly, 460, ly)
    # Part B: a new situation, three picture choices.
    c.setFillColor(TEAL)
    c.setFont("Helvetica-Bold", 13)
    c.drawString(60, 378, P5_PARTB_HEADING)
    y = 356
    for line in _wrap_lines(P5_PARTB_TEXT, BODY_FONT, 12.5, 492):
        c.setFillColor(INK)
        c.setFont(BODY_FONT, 12.5)
        c.drawString(60, y, line)
        y -= 18
    # Choice (a): parent keeps its chick warm on its feet.
    # The generated photo shows the chick tucked against the
    # parent's belly, standing on its feet.
    _panel(c, 60, 120, 158, 175, fill=HexColor("#FFFFFF"))
    c.setFillColor(NAVY)
    c.setFont("Helvetica-Bold", 14)
    c.drawCentredString(139, 277, "(a)")
    _photo(c, "penguin-feet-5", 66, 128, 146, 139)
    # Choice (b): parent swims away.
    _panel(c, 227, 120, 158, 175, fill=HexColor("#FFFFFF"))
    c.setFillColor(NAVY)
    c.setFont("Helvetica-Bold", 14)
    c.drawCentredString(306, 277, "(b)")
    _photo(c, "penguin-swimming", 259, 128, 93, 139)
    # Choice (c): parent slides on its belly across the snow.
    # r5: a new generated picture of an emperor penguin
    # tobogganing, clearly different from keeping the chick
    # warm (a) and from swimming (b).
    _panel(c, 394, 120, 158, 175, fill=HexColor("#FFFFFF"))
    c.setFillColor(NAVY)
    c.setFont("Helvetica-Bold", 14)
    c.drawCentredString(473, 277, "(c)")
    _photo(c, "penguin-tobogganing", 400, 128, 146, 139)
    draw_footer(c)
    c.showPage()


# ---------------------------------------------------------------------------
# Parent Guide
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
    y = _guide_text(pdf, 56, 616, GUIDE_INTRO, size=11,
                    max_w=500, leading=12)
    y = 574
    for heading, items in GUIDE_SECTIONS:
        pdf.setFillColor(TEAL)
        pdf.setFont("Helvetica-Bold", 13)
        pdf.drawString(40, y, heading)
        y -= 15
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
        y -= 3
    assert y >= 60, "Parent Guide overflowed: ended at y=%.1f" % y
    pdf.setFillColor(ADULT_GREY)
    pdf.setFont("Helvetica", 10)
    pdf.drawCentredString(PAGE_WIDTH / 2, 58, GUIDE_FOOTER)
    draw_footer(pdf)
    pdf.showPage()
    pdf.save()


# ---------------------------------------------------------------------------
# Build, split, preview, verify
# ---------------------------------------------------------------------------

BUNDLE = os.path.join(
    OUT_DIR, "how-animals-care-for-their-young-practice-r7.pdf")
# The Parent Guide is NOT rebuilt in r7; the r2 file stays
# current. Only Page 2 is rebuilt. Pages 1, 3, 4 and 5 are
# carried over verbatim from the r6 bundle (see main). Text
# is compared against the r6 bundle, except Page 2, whose
# wording changes by design.
R6_BUNDLE = os.path.join(
    OUT_DIR, "how-animals-care-for-their-young-practice-r6.pdf")
R2_GUIDE = os.path.join(
    OUT_DIR,
    "how-animals-care-for-their-young-practice-parent-guide-r2.pdf")
GUIDE = R2_GUIDE
R2_GUIDE_SHA256 = (
    "ca09d7ef82cee76112ff622e263effa6550699cc37638aca1b9a5a72"
    "0ba0d958")
PAGE_SLUGS = [
    "p1-how-do-young-animals-communicate",
    "p2-match-the-signal-to-the-response",
    "p3-feeding-or-protecting",
    "p4-what-happens-next",
    "p5-show-what-you-know",
]


def _sha8(path):
    return _sha256(path)[:8]


def _render_previews(bundle, pages=(1, 2, 3, 4, 5), suffix="r4"):
    """Previews for the given pages, at 300 dpi."""
    for page_no in pages:
        subprocess.run(["pdftoppm", "-png", "-r", "300", "-singlefile",
                        "-f", str(page_no), "-l", str(page_no),
                        bundle,
                        os.path.join(
                            OUT_DIR,
                            "preview-%d-%s" % (page_no, suffix))],
                       check=True)


def _pdfimages_rows(path):
    """The pdfimages -list data rows for path."""
    out = subprocess.run(["pdfimages", "-list", path],
                         capture_output=True, text=True, check=True)
    return [l for l in out.stdout.splitlines()
            if l.strip() and not l.startswith("page")
            and not l.startswith("-")]


def _assert_jpeg_only(path):
    """Every embedded image must be JPEG (DCT): no WebP or
    raw RGB slipped through. Returns the image rows."""
    rows = _pdfimages_rows(path)
    assert rows, "no images found in %s" % path
    for row in rows:
        fields = row.split()
        assert "jpeg" in fields, \
            "non-JPEG image in %s: %s" % (path, row)
        for bad in ("flate", "ccitt", "jbig2", "jp2", "jpx"):
            assert bad not in fields, \
                "non-JPEG encoding %s in %s: %s" % (bad, path, row)
    return rows


def main():
    os.makedirs(OUT_DIR, exist_ok=True)
    _prep_photos()
    # The header title and subtitle start at x=234 and must
    # end inside the right margin (552).
    _fit(TITLE, "Helvetica-Bold", 15, 318, "header title")
    _fit(SUBTITLE, "Helvetica-Bold", 12, 318, "header subtitle")
    # Only Page 2 is built fresh. Pages 1, 3, 4 and 5 are
    # NOT built: they are carried over verbatim from the r6
    # bundle, so their page objects are copied, not redrawn.
    buf = BytesIO()
    c = canvas.Canvas(buf, pagesize=(PAGE_WIDTH, PAGE_HEIGHT))
    build_p2_page(c)
    c.save()
    buf.seek(0)
    fresh = PdfReader(buf).pages
    assert len(fresh) == 1, "fresh build has %d pages" % len(fresh)
    r6 = PdfReader(R6_BUNDLE).pages
    assert len(r6) == 5, "r6 bundle has %d pages" % len(r6)
    writer = PdfWriter()
    writer.add_page(r6[0])      # Page 1, verbatim from r6
    writer.add_page(fresh[0])   # Page 2, rebuilt
    writer.add_page(r6[2])      # Page 3, verbatim from r6
    writer.add_page(r6[3])      # Page 4, verbatim from r6
    writer.add_page(r6[4])      # Page 5, verbatim from r6
    with open(BUNDLE, "wb") as f:
        writer.write(f)

    # Individual per-page PDF for the one revised page,
    # split losslessly from the final bundle. Never build it
    # from the raster preview PNG. Pages 1, 3, 4 and 5 keep
    # their r6 per-page PDFs; they are not rebuilt.
    bundle_pages = PdfReader(BUNDLE).pages
    assert len(bundle_pages) == 5, \
        "bundle has %d pages" % len(bundle_pages)
    revised = [(1, PAGE_SLUGS[1])]
    for i, slug in revised:
        single = PdfWriter()
        single.add_page(bundle_pages[i])
        with open(os.path.join(
                OUT_DIR,
                "how-animals-care-for-their-young-practice-%s-r7.pdf"
                % slug), "wb") as f:
            single.write(f)
    _render_previews(BUNDLE, pages=(2,), suffix="r7")

    # The "For adults" guidance lives in its own text file
    # for the future website resource page, never in the
    # Parent Guide.
    with open(os.path.join(OUT_DIR, "for-adults-guidance.txt"),
              "w") as f:
        f.write(ADULT_GUIDANCE + "\n")

    # Page counts and sizes: 5 Letter pages in the bundle,
    # 1 Letter page in the one revised per-page PDF.
    for i, page in enumerate(bundle_pages):
        w = float(page.mediabox.width)
        h = float(page.mediabox.height)
        assert (w, h) == (612.0, 792.0), \
            "bundle page %d is %sx%s" % (i + 1, w, h)
    for _, slug in revised:
        p = PdfReader(os.path.join(
            OUT_DIR,
            "how-animals-care-for-their-young-practice-%s-r7.pdf"
            % slug)).pages
        assert len(p) == 1, "%s has %d pages" % (slug, len(p))
        w = float(p[0].mediabox.width)
        h = float(p[0].mediabox.height)
        assert (w, h) == (612.0, 792.0), \
            "%s is %sx%s" % (slug, w, h)

    # Every embedded image must be JPEG (DCT): no WebP or raw
    # RGB slipped through from the stock downloads.
    for name in ["how-animals-care-for-their-young-practice-r7.pdf"] + [
            "how-animals-care-for-their-young-practice-%s-r7.pdf"
            % slug for _, slug in revised]:
        rows = _assert_jpeg_only(os.path.join(OUT_DIR, name))
        print("%s: %d JPEG images" % (name, len(rows)))

    # No text changed on Pages 1, 3, 4 and 5: their extracted
    # text must match the r6 page word for word. They match by
    # carry-over. Page 2 changes by design: its text must be
    # exactly the r6 Page 2 text with the one puppy sentence
    # replaced, in draw order.
    r6_text = [
        " ".join((PdfReader(R6_BUNDLE).pages[i].extract_text()
                  or "").split())
        for i in range(5)]
    bundle_pages_text = [
        " ".join((PdfReader(BUNDLE).pages[i].extract_text()
                  or "").split())
        for i in range(5)]
    for i in (0, 2, 3, 4):
        assert bundle_pages_text[i] == r6_text[i], \
            "page %d text differs from r6" % (i + 1)
    old_puppy = "The puppy whines for help."
    new_puppy = "The puppy whines. It needs help."
    assert r6_text[1].replace(old_puppy, new_puppy) == \
        bundle_pages_text[1], \
        "Page 2 text is not exactly r6 plus the new wording"

    # No em dash or en dash anywhere in the pack's text, no
    # standards codes, no "copy" anywhere, and no "child" on
    # the student pages.
    bundle_norm = " ".join(bundle_pages_text)
    assert "\u2014" not in bundle_norm, "em dash in bundle"
    assert "\u2013" not in bundle_norm, "en dash in bundle"
    assert "Learn My Letters" not in bundle_norm, "wrong brand"
    assert "copy" not in bundle_norm.lower(), "copy in bundle"
    for code in ("PS4", "SL.1", "L.1", "RI.1", "RL.1",
                 "1-LS1", "1-LS3"):
        assert code not in bundle_norm, \
            "standards code %r in bundle" % code
    assert "child" not in bundle_norm.lower(), \
        "child in student bundle"
    # Page fragments (same as r3).
    p1 = bundle_pages_text[0]
    for frag in [P1_TITLE, P1_INSTRUCTION] + P1_PILLS:
        assert frag in p1, "Page 1 fragment missing: %r" % frag
    p2 = bundle_pages_text[1]
    for frag in ([P2_TITLE, P2_INSTRUCTION]
                 + [" ".join(pair) for pair in P2_SIGNALS]
                 + [" ".join(pair) for pair in P2_RESPONSES]):
        assert frag in p2, "Page 2 fragment missing: %r" % frag
    # (The old label "comes to it" is not checked as a
    # substring: it occurs inside the new caption "Parent
    # comes to its chick." The replace-based equality check
    # above already proves the old labels are gone exactly.)
    p3 = bundle_pages_text[2]
    for frag in [P3_TITLE, P3_INSTRUCTION, P3_BOX_FEEDING,
                 P3_BOX_PROTECTING] + P3_LABELS:
        assert frag in p3, "Page 3 fragment missing: %r" % frag
    p4 = bundle_pages_text[3]
    for frag in [P4_TITLE, P4_INSTRUCTION, P4_ROW1_CAPTION,
                 P4_ROW2_CAPTION, "(a)", "(b)"]:
        assert frag in p4, "Page 4 fragment missing: %r" % frag
    p5 = bundle_pages_text[4]
    for frag in [P5_TITLE, P5_INSTRUCTION, P5_Q1, P5_Q2, P5_Q3,
                 P5_PARTB_HEADING, P5_PARTB_TEXT, "(a)", "(b)",
                 "(c)"]:
        assert frag in p5, "Page 5 fragment missing: %r" % frag
    # The r2 Parent Guide was not touched: its hash must still
    # be the r2 hash.
    assert _sha256(R2_GUIDE) == R2_GUIDE_SHA256, \
        "r2 Parent Guide changed!"
    # The "For adults" guidance is not in the student bundle.
    assert ADULT_GUIDANCE not in bundle_norm, \
        "For adults text leaked into bundle"
    guidance = open(os.path.join(
        OUT_DIR, "for-adults-guidance.txt")).read().strip()
    assert guidance == ADULT_GUIDANCE, "guidance file mismatch"
    print("guidance word count: %d (plan says 55)"
          % len(guidance.split()))

    for name in ["how-animals-care-for-their-young-practice-r7.pdf"] + [
            "how-animals-care-for-their-young-practice-%s-r7.pdf"
            % slug for _, slug in revised]:
        path = os.path.join(OUT_DIR, name)
        print("%s %d bytes sha256 %s"
              % (name, os.path.getsize(path), _sha256(path)))
    print("text checks: clean (pages 1, 3, 4, 5 identical to r6;"
          " page 2 is r6 plus the new wording)")
    print("previews:")
    for name in ["preview-%d-r7.png" % i for i in (2,)]:
        path = os.path.join(OUT_DIR, name)
        print("  %s %d bytes sha256 %s"
              % (name, os.path.getsize(path), _sha256(path)))


if __name__ == "__main__":
    main()
