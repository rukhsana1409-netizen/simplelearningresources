#!/usr/bin/env python3
"""Grade 1 Communication and Life Skills - Ask and Speak Up at
School (Resource 24).

Plan approved by her 2026-11-28 with her refinements. Five student
pages plus a separate 1-page Parent Guide. Standards supported:
SL.1.3 and SL.1.1(c) where genuinely supported. No standards codes
on student pages or the Parent Guide. No printable answer key.

P1 Ask a Question to Learn (SL.1.3): a guest speaker talks about
plants and says "A sprout grows from a seed." without defining
sprout. The child circles the question that asks about the word.
Choices: "What does sprout mean?" (correct), "I like plants."
(a statement, not a question), "Can I go outside?" (a question,
but not about sprout). "Can you say that again, please?" and every
other valid clarification question are NOT choices: the user
explicitly said not to present other valid clarification questions
as inherently wrong.
P2 Say It Is Hard and Ask for Help (SL.1.1(c)): two schoolwork
situations, each with its sentence model printed and a LARGE empty
speech bubble as the response space. The child uses the sentence by
pointing, saying it, using AAC, or writing it with adult support.
Independent handwriting is never required.
P3 Ask for a Break (SL.1.1(c)): a three-step break
sequence (notice, ask, take a short break) shown OUT OF ORDER; the child
numbers the panels 1, 2, 3. The three-step routine is what
differentiates this page from Kindergarten Pack 1's single-scene
break ("I need a break" in the loud-music scene). No K Pack 1
scene appears anywhere: no loud music, no more time, no food
allergy, no tickling/toy/line, no peer stop, no interruption
repair. No WH Pack 2 scene either (no missing book, thirsty
child, sad child on playground).
P4 Tell the Right Adult About a Problem (SL.1.1(c)): two problems
(bus jacket, lunchroom fall) and three helper portraits (bus
driver, lunch aide, librarian). The librarian is not matched here;
she helps in the library on Page 5. The child draws a line from
each problem to the adult who can help in that place.
P5 Now I Can Say It: independent application in the library, a
child cannot find a dinosaur book, one LARGE empty speech bubble,
no word bank, self-check.

Parent Guide: how-to-help one line per page, what your child
learns, answers for all five pages, support for different
communication methods (pointing, gestures, drawing, AAC, and
supported writing all count; full sentences are modeled, not
required), the P1 nuance, and an extension with a real question
after a story read aloud at home plus practicing the break ask
at homework time and asking the teacher at school.

"For adults" guidance (56 words, website metadata only, never
printed in the guide):
"Speaking up helps your child get help and learn more. Help your
child use the whole sentence, in speech, gestures, pictures, or
AAC, not just one word. Point to the picture and ask who can help.
Let your child practice the words first. Then let your child try
the words at school when they need help."

Shared design code (logo, header, footer) is imported verbatim
from build_phonics_az.py. Do not fork it here. Do not merge this
builder to main or deploy. The review PDF is for her one visual
review only.

PROCESS CATCH from Resource 20 (do not repeat it): the R20
builder did NOT regenerate preview PNGs, so a preview was stale
after a guide-only rebuild. This builder regenerates all six
preview PNGs from the final bundle and guide with pdftoppm at
300 dpi, and main() asserts every preview file exists before
reporting.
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

TITLE = "Ask and Speak Up at School"
SUBTITLE = "Grade 1 Communication and Life Skills"

ADULT_GREY = HexColor("#37474F")
PANEL_FILL = HexColor("#F4F9F9")
PANEL_STROKE = HexColor("#D9E7E7")
BOX_STROKE = HexColor("#7FA3B5")
LIGHT_TEAL = HexColor("#E3F2F2")
GOLD = HexColor("#F4B63E")
CORAL = HexColor("#E86A6A")

OUT_DIR = os.path.join(os.path.expanduser("~"), "workspace", "your_files",
                       "ask-and-speak-up-at-school")
IMG_DIR = OUT_DIR  # watercolor illustration JPEGs live beside the PDFs

P1_SPEAKER_LINE = "A sprout grows from a seed."
P1_CHOICES = [
    "What does sprout mean?",
    "I like plants.",
    "Can I go outside?",
]
P1_ANSWER = "What does sprout mean?"

P2_SENTENCES = [
    "I do not understand this question.",
    "This is hard for me. Can you show me again?",
]

P3_ASK_LINE = "May I take a break, please?"
# Panels left to right: TAKE A BREAK, NOTICE, ASK. Correct numbers: 3, 1, 2.
P3_CAPTIONS = [
    "I take a short break.",
    "I feel tired.",
    None,  # the ASK panel carries the speech bubble instead
]

P4_PROBLEMS = [
    "I left my jacket on the bus.",
    "My friend fell down. He needs help.",
]

P5_SELF_CHECK = [
    "Did I ask the right helper?",
    "Did I share what I needed?",
]

ADULT_GUIDANCE = ("Speaking up helps your child get help and learn "
                  "more. Help your child use the whole sentence, in "
                  "speech, gestures, pictures, or AAC, not just one "
                  "word. Point to the picture and ask who can help. "
                  "Let your child practice the words first. Then let "
                  "your child try the words at school when they need "
                  "help.")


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


def _speech_bubble(pdf, x, y, w, h, lines, size=14,
                   tail="left"):
    """An empty or filled speech bubble: a white rounded
    panel with a small tail. (x, y) is the bottom-left
    corner. tail is "left" (tail on the left edge, pointing
    left), "up" (tail on the top edge, pointing up), or
    None (no tail). lines are centred, size pt bold navy.
    The bubble is left empty when lines is []."""
    pdf.setFillColor(HexColor("#FFFFFF"))
    pdf.setStrokeColor(BOX_STROKE)
    pdf.setLineWidth(1.2)
    pdf.roundRect(x, y, w, h, 12, stroke=1, fill=1)
    if tail == "left":
        tx = x
        ty = y + h / 2
        p = pdf.beginPath()
        p.moveTo(tx, ty + 10)
        p.lineTo(tx - 14, ty)
        p.lineTo(tx, ty - 10)
        p.close()
        pdf.setFillColor(HexColor("#FFFFFF"))
        pdf.setStrokeColor(BOX_STROKE)
        pdf.setLineWidth(1.2)
        pdf.drawPath(p, stroke=1, fill=1)
        # Hide the seam where the tail meets the bubble.
        pdf.setStrokeColor(HexColor("#FFFFFF"))
        pdf.setLineWidth(1.4)
        pdf.line(tx, ty + 9, tx, ty - 9)
    elif tail == "up":
        tx = x + w / 2
        ty = y + h
        p = pdf.beginPath()
        p.moveTo(tx - 10, ty)
        p.lineTo(tx, ty + 14)
        p.lineTo(tx + 10, ty)
        p.close()
        pdf.setFillColor(HexColor("#FFFFFF"))
        pdf.setStrokeColor(BOX_STROKE)
        pdf.setLineWidth(1.2)
        pdf.drawPath(p, stroke=1, fill=1)
        pdf.setStrokeColor(HexColor("#FFFFFF"))
        pdf.setLineWidth(1.4)
        pdf.line(tx - 9, ty, tx + 9, ty)
    if lines:
        pdf.setFillColor(NAVY)
        pdf.setFont("Helvetica-Bold", size)
        total = len(lines) * (size + 4) - 4
        ly = y + (h + total) / 2 - size + 2
        for line in lines:
            _fit(line, "Helvetica-Bold", size, w - 20,
                 "bubble line")
            pdf.drawCentredString(x + w / 2, ly, line)
            ly -= size + 4


def _number_box(pdf, cx, y, size=40):
    """An empty dashed box for the child to write a number
    in. cx is the centre, y is the bottom."""
    pdf.setFillColor(HexColor("#FFFFFF"))
    pdf.setStrokeColor(BOX_STROKE)
    pdf.setLineWidth(1.2)
    pdf.setDash(4, 3)
    pdf.roundRect(cx - size / 2, y, size, size, 8,
                  stroke=1, fill=1)
    pdf.setDash()


def _self_check(pdf, y, h, lines):
    """The self-check panel: lines, each with an empty
    checkbox the child ticks. Title 15 below the top
    edge, first line 31 below it, 14pt leading. For two
    lines, h=64 leaves the checkboxes clear of the
    panel's bottom edge. y is the bottom of the panel."""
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


def _guide_text(pdf, x, y, text, font="Helvetica", size=11.5,
                max_w=500, leading=12.5):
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


# ---------------------------------------------------------------------------
# Page 1 -- Ask a Question to Learn (SL.1.3)
# ---------------------------------------------------------------------------

def build_p1_page(path):
    pdf = canvas.Canvas(path, pagesize=(PAGE_WIDTH, PAGE_HEIGHT))
    _header(pdf)
    _page_title(pdf, "Ask a Question to Learn",
                "A speaker talks about plants.",
                "The speaker used a new word: sprout. Circle "
                "the question that asks about it.")
    img = lambda name: os.path.join(IMG_DIR, name)
    # The guest speaker picture on the left, her speech
    # bubble on the right. The bubble carries her exact
    # words; she uses "sprout" without defining it.
    _draw_image(pdf, img("asu-speaker.jpg"), 155, 485, 220, 160)
    _speech_bubble(pdf, 290, 415, 282, 130,
                   ["The speaker says:", P1_SPEAKER_LINE],
                   size=14, tail="left")
    # Three choice bubbles, full width. Only the first is
    # a question about sprout. The second is a statement,
    # the third is a question about something else. No
    # valid clarification question is offered as a choice.
    ys = [320, 248, 176]
    for i, choice in enumerate(P1_CHOICES):
        _speech_bubble(pdf, 40, ys[i], 532, 56, [choice],
                       size=14, tail=None)
    _adult_line(pdf, "For grown-ups: Read the speaker's words "
                     "aloud. Ask: What question asks about "
                     "sprout?")
    draw_footer(pdf)
    pdf.showPage()
    pdf.save()


# ---------------------------------------------------------------------------
# Page 2 -- Say It Is Hard and Ask for Help (SL.1.1(c))
# ---------------------------------------------------------------------------

def _p2_situation(pdf, img_path, top_y, sentence_lines):
    """One P2 situation: a scene picture on the left, the
    sentence model in a light panel and a LARGE empty
    speech bubble on the right. top_y is the top of the
    block (592 for the first, 380 for the second). The
    picture is 150 x 150. The model panel is 48 tall for
    one line, 52 for two. The bubble is the response
    space: the child points to the sentence, says it,
    uses AAC, or writes it with adult support."""
    pic_cy = top_y - 75
    _draw_image(pdf, img_path, 120, pic_cy, 150, 150)
    model_h = 48 if len(sentence_lines) == 1 else 52
    model_y = top_y - model_h
    _panel(pdf, 215, model_y, 357, model_h)
    pdf.setFillColor(NAVY)
    pdf.setFont("Helvetica-Bold", 14)
    ly = model_y + model_h / 2 + 7 - (len(sentence_lines) - 1) * 9
    for line in sentence_lines:
        _fit(line, "Helvetica-Bold", 14, 325, "P2 model")
        pdf.drawCentredString(215 + 357 / 2, ly, line)
        ly -= 18
    bubble_y = model_y - 102
    _speech_bubble(pdf, 215, bubble_y, 320, 90, [],
                   tail="left")
    return bubble_y


def build_p2_page(path):
    pdf = canvas.Canvas(path, pagesize=(PAGE_WIDTH, PAGE_HEIGHT))
    _header(pdf)
    _page_title(pdf, "Say It Is Hard and Ask for Help",
                "Use the words to ask for help.",
                "Look at each picture. Say the sentence, point "
                "to it, or write it in the bubble.")
    img = lambda name: os.path.join(IMG_DIR, name)
    _p2_situation(pdf, img("asu-p2-confused.jpg"), 592,
                  [P2_SENTENCES[0]])
    _p2_situation(pdf, img("asu-p2-hard.jpg"), 380,
                  ["This is hard for me.",
                   "Can you show me again?"])
    _adult_line(pdf, "Let your child point to the sentence, say "
                     "it, use AAC, or write it with your help.")
    draw_footer(pdf)
    pdf.showPage()
    pdf.save()


# ---------------------------------------------------------------------------
# Page 3 -- Ask for a Break (SL.1.1(c))
# ---------------------------------------------------------------------------

def _p3_panel(pdf, x, image, caption_lines, ask_bubble=False):
    """One P3 panel: 170 x 360, picture at the top, a
    caption or the asking speech bubble below it, and an
    empty dashed number box at the bottom. (x, y) is the
    bottom-left of the panel, y is always 170."""
    _panel(pdf, x, 170, 170, 360)
    _draw_image(pdf, image, x + 85, 450, 150, 150)
    if ask_bubble:
        # The asking sentence, in a speech bubble with a
        # tail pointing down to the boy who is asking.
        _speech_bubble(pdf, x + 12, 300, 146, 58,
                       ["May I take",
                        "a break, please?"], size=12, tail=None)
    else:
        for i, line in enumerate(caption_lines):
            _fit(line, "Helvetica-Bold", 12.5, 154,
                 "P3 caption")
            pdf.setFillColor(NAVY)
            pdf.setFont("Helvetica-Bold", 12.5)
            pdf.drawCentredString(x + 85, 335 - i * 17, line)
    _number_box(pdf, x + 85, 215)


def build_p3_page(path):
    pdf = canvas.Canvas(path, pagesize=(PAGE_WIDTH, PAGE_HEIGHT))
    _header(pdf)
    _page_title(pdf, "Ask for a Break",
                "A break has three steps.",
                "What happens first? Number the pictures "
                "1, 2, 3.")
    img = lambda name: os.path.join(IMG_DIR, name)
    # Panels left to right: TAKE A BREAK, NOTICE, ASK. The
    # correct numbers are 3, 1, 2. The child must read
    # the pictures, not the positions.
    _p3_panel(pdf, 40, img("asu-p3-break.jpg"),
              ["I take a short break."])
    _p3_panel(pdf, 221, img("asu-p3-notice.jpg"),
              ["I feel tired."])
    _p3_panel(pdf, 402, img("asu-p3-ask.jpg"), [], ask_bubble=True)
    pdf.setFillColor(ADULT_GREY)
    pdf.setFont("Helvetica", 11.5)
    pdf.drawCentredString(PAGE_WIDTH / 2, 150,
                          "1 is first. 2 is next. 3 is last.")
    _adult_line(pdf, "Talk through the three pictures first. "
                     "Then let your child number them.")
    draw_footer(pdf)
    pdf.showPage()
    pdf.save()


# ---------------------------------------------------------------------------
# Page 4 -- Tell the Right Adult About a Problem (SL.1.1(c))
# ---------------------------------------------------------------------------

def _p4_helper(pdf, x, y, image, name):
    """One helper panel: 252 x 120, portrait on the left,
    name on the right. (x, y) is the bottom-left."""
    _panel(pdf, x, y, 252, 120)
    _draw_image(pdf, image, x + 60, y + 60, 90, 90)
    _fit(name, "Helvetica-Bold", 13, 140, "helper name")
    pdf.setFillColor(NAVY)
    pdf.setFont("Helvetica-Bold", 13)
    pdf.drawCentredString(x + 170, y + 56, name)


def build_p4_page(path):
    pdf = canvas.Canvas(path, pagesize=(PAGE_WIDTH, PAGE_HEIGHT))
    _header(pdf)
    _page_title(pdf, "Tell the Right Adult",
                "The right helper for the place.",
                "Draw a line to the adult who can help in "
                "that place.")
    img = lambda name: os.path.join(IMG_DIR, name)
    # Problem 1: the jacket on the bus. Picture above,
    # the sentence to say below it.
    _draw_image(pdf, img("asu-p4-bus.jpg"), 170, 505, 170, 128)
    _fit(P4_PROBLEMS[0], "Helvetica-Bold", 12.5, 260,
         "P4 problem 1")
    pdf.setFillColor(NAVY)
    pdf.setFont("Helvetica-Bold", 12.5)
    pdf.drawCentredString(170, 410, P4_PROBLEMS[0])
    # Problem 2: the friend who fell in the lunchroom.
    _draw_image(pdf, img("asu-p4-lunchroom.jpg"), 170, 285,
                170, 128)
    pdf.setFillColor(NAVY)
    pdf.setFont("Helvetica-Bold", 12.5)
    pdf.drawCentredString(170, 195, "My friend fell down.")
    pdf.drawCentredString(170, 178, "He needs help.")
    # Helpers, top to bottom: Librarian, Bus Driver,
    # Lunch Aide. The order does not match the problems,
    # so the child must choose by place. The librarian
    # is not matched on this page; she helps in the
    # library on Page 5.
    _p4_helper(pdf, 320, 460, img("asu-librarian.jpg"),
               "Librarian")
    _p4_helper(pdf, 320, 330, img("asu-bus-driver.jpg"),
               "Bus Driver")
    _p4_helper(pdf, 320, 200, img("asu-lunch-aide.jpg"),
               "Lunch Aide")
    _adult_line(pdf, "Ask: Who helps on the bus? Who helps "
                     "in the lunchroom?")
    draw_footer(pdf)
    pdf.showPage()
    pdf.save()


# ---------------------------------------------------------------------------
# Page 5 -- Now I Can Say It (independent application)
# ---------------------------------------------------------------------------

def build_p5_page(path):
    pdf = canvas.Canvas(path, pagesize=(PAGE_WIDTH, PAGE_HEIGHT))
    _header(pdf)
    _page_title(pdf, "Now I Can Say It",
                "You can do it.",
                "A child cannot find a dinosaur book. What "
                "can the child say?")
    img = lambda name: os.path.join(IMG_DIR, name)
    # The library scene on the left, the librarian on the
    # right. The child asks the librarian for help.
    _draw_image(pdf, img("asu-library.jpg"), 180, 500, 260, 173)
    _draw_image(pdf, img("asu-librarian.jpg"), 430, 500, 120, 120)
    _fit("Librarian", "Helvetica-Bold", 13, 140,
         "P5 librarian label")
    pdf.setFillColor(NAVY)
    pdf.setFont("Helvetica-Bold", 13)
    pdf.drawCentredString(430, 425, "Librarian")
    # One LARGE empty speech bubble, no word bank. The
    # tail points up toward the child in the library.
    _speech_bubble(pdf, 40, 200, 532, 195, [], tail="up")
    _self_check(pdf, 108, 64, P5_SELF_CHECK)
    _adult_line(pdf, "Let your child try first. Help only if "
                     "needed: point, speak, or write what your "
                     "child says.")
    draw_footer(pdf)
    pdf.showPage()
    pdf.save()


# ---------------------------------------------------------------------------
# Parent Guide
# ---------------------------------------------------------------------------

GUIDE_TITLE = "How to Use This Pack"
GUIDE_INTRO = ("Read each page with your child. Point to the "
               "pictures and talk about them. Let your child "
               "try first, and give a hint only when stuck. "
               "Praise every good try.")
GUIDE_SECTIONS = [
    ("How to help", [
        "Page 1: Read the speaker's words aloud. Ask: What "
        "question asks about sprout?",
        "Page 2: Let your child say it, point to it, or "
        "write it in the bubble.",
        "Page 3: Talk through the three pictures first. "
        "Then let your child number them.",
        "Page 4: Ask: Who helps on the bus? Who helps in "
        "the lunchroom?",
        "Page 5: Let your child try first. Help only if "
        "needed.",
    ]),
    ("What your child learns", [
        "Your child learns to ask for help and information "
        "at school, using whole sentences: to ask a "
        "question that gets new information, to say when "
        "work is hard, to ask for a break in three steps, "
        "notice, ask, and take a short break, and to tell "
        "the right trusted adult about a problem. Your "
        "child also learns that pointing, gestures, "
        "drawing, AAC, and supported writing all count as "
        "communicating.",
    ]),
    ("Answers", [
        ("Page 1", "What does sprout mean?"),
        ("Page 2", "1. I do not understand this question. "
                   "2. This is hard for me. Can you show me "
                   "again?"),
        ("Page 3", "1. The tired child (I feel tired). "
                   "2. The raised hand (May I take a break, "
                   "please?). 3. Taking a short break (I take "
                   "a short break)."),
        ("Page 4", "The bus driver helps with the jacket. "
                   "The lunch aide helps the friend who fell "
                   "down. The librarian is not matched on "
                   "this page."),
        ("Page 5", "Any clear request for help finding a "
                   "dinosaur book, in speech, pointing, AAC, "
                   "or supported writing, for example: Can "
                   "you help me find a dinosaur book? "
                   "Self-check: Did I ask the right helper? "
                   "Did I share what I needed?"),
    ]),
    ("If your child finds it hard", [
        "Page 1: The other two choices are fine to say at "
        "another time. They just do not ask about sprout.",
        "Page 2: Let your child point to the sentence or "
        "use AAC. Do not insist on handwriting.",
        "Page 3: Act out the three steps together first: "
        "notice, ask, take a break.",
        "Page 5: Offer two sentence starters to choose "
        "from, then let your child finish one.",
    ]),
    ("Try this next", [
        "After a story read aloud at home, ask your child "
        "to ask you one question about a new word in the "
        "story. At homework time, practice the break ask: "
        "May I take a break, please? Practice asking the "
        "teacher at school, and role-play the right adult "
        "for each place: the bus driver on the bus, the "
        "lunch aide in the lunchroom, the librarian in "
        "the library.",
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
    y = _guide_text(pdf, 56, 616, GUIDE_INTRO, size=11.5,
                    max_w=500, leading=12.5)
    y = 574
    for heading, items in GUIDE_SECTIONS:
        pdf.setFillColor(TEAL)
        pdf.setFont("Helvetica-Bold", 13)
        pdf.drawString(40, y, heading)
        y -= 16
        pdf.setFillColor(NAVY)
        if heading == "Answers":
            for label, text in items:
                pdf.setFont("Helvetica-Bold", 11.5)
                pdf.drawString(56, y, label + ":")
                lw = stringWidth(label + ": ", "Helvetica-Bold",
                                 11.5)
                y = _guide_text(pdf, 56 + lw, y, text,
                                size=11.5, max_w=500 - lw,
                                leading=12.5)
                y -= 1
        else:
            for para in items:
                y = _guide_text(pdf, 56, y, para, size=11.5,
                                max_w=500, leading=12.5)
                y -= 1
        y -= 4
    assert y >= 70, "Parent Guide overflowed: ended at y=%.1f" % y
    pdf.setFillColor(ADULT_GREY)
    pdf.setFont("Helvetica", 10)
    pdf.drawCentredString(
        PAGE_WIDTH / 2, 58,
        "Grade 1 Communication and Life Skills: Ask and "
        "Speak Up at School. For parents, not for the child.")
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
    """Regenerate all six preview PNGs at 300 dpi from the
    FINAL bundle and guide with pdftoppm. This is the
    Resource 20 process catch: previews must come from
    the final files, never from an earlier build."""
    for i in range(1, 6):
        subprocess.run(
            ["pdftoppm", "-png", "-r", "300", "-f", str(i),
             "-l", str(i), "-singlefile", bundle,
             os.path.join(OUT_DIR, "preview-%d" % i)],
            check=True)
    subprocess.run(
        ["pdftoppm", "-png", "-r", "300", "-singlefile", guide,
         os.path.join(OUT_DIR, "preview-6")],
        check=True)
    for i in range(1, 7):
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
        OUT_DIR, "ask-and-speak-up-at-school.pdf")
    guide = os.path.join(
        OUT_DIR,
        "ask-and-speak-up-at-school-parent-guide.pdf")
    review = os.path.join(
        OUT_DIR, "ask-and-speak-up-at-school-review.pdf")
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
    page_names = ["ask-a-question-to-learn",
                  "say-it-is-hard-and-ask-for-help",
                  "ask-for-a-break",
                  "tell-the-right-adult",
                  "now-i-can-say-it"]
    bundle_pages = PdfReader(bundle).pages
    for i, slug in enumerate(page_names):
        single = PdfWriter()
        single.add_page(bundle_pages[i])
        single_path = os.path.join(
            OUT_DIR,
            "ask-and-speak-up-at-school-p%d-%s.pdf"
            % (i + 1, slug))
        with open(single_path, "wb") as f:
            single.write(f)
    _render_previews(bundle, guide)
    for name in ["ask-and-speak-up-at-school.pdf",
                 "ask-and-speak-up-at-school-parent-guide.pdf",
                 "ask-and-speak-up-at-school-review.pdf",
                 "ask-and-speak-up-at-school-p1-"
                 "ask-a-question-to-learn.pdf",
                 "ask-and-speak-up-at-school-p2-"
                 "say-it-is-hard-and-ask-for-help.pdf",
                 "ask-and-speak-up-at-school-p3-"
                 "ask-for-a-break.pdf",
                 "ask-and-speak-up-at-school-p4-"
                 "tell-the-right-adult.pdf",
                 "ask-and-speak-up-at-school-p5-"
                 "now-i-can-say-it.pdf"]:
        path = os.path.join(OUT_DIR, name)
        print("%s %d bytes sha256 %s"
              % (name, os.path.getsize(path), _sha256(path)))
    # No em dash or en dash anywhere in the pack's text, no
    # standards codes on student pages or the Parent Guide.
    # No valid clarification question is presented as a
    # wrong choice: "Can you say that again, please?"
    # appears nowhere in the pack.
    for name in ["ask-and-speak-up-at-school.pdf",
                 "ask-and-speak-up-at-school-"
                 "parent-guide.pdf"]:
        text = " ".join(
            (p.extract_text() or "")
            for p in PdfReader(os.path.join(OUT_DIR, name)).pages)
        norm = " ".join(text.split())
        assert "\u2014" not in text, "em dash in %s" % name
        assert "\u2013" not in text, "en dash in %s" % name
        assert "SL.1" not in norm, \
            "standards code in %s" % name
        assert "L.1" not in norm, \
            "standards code in %s" % name
        assert "Can you say that again, please?" not in norm, \
            "clarification question as a choice in %s" % name
        # No Kindergarten Pack 1 scene is reused: no loud
        # music, no more time, no food allergy, no
        # tickling/toy/line, no peer stop, no interruption
        # repair. The break here is a three-step break
        # (notice, ask, take a short break) in a calm
        # corner, not the loud-music break.
        for bad in ("too loud", "more time", "allergy",
                    "tickling", "I wasn't finished",
                    "Stop. I don't like that"):
            assert bad not in norm, \
                "K Pack 1 wording %r in %s" % (bad, name)
        assert "I need a break" not in norm, \
            "K Pack 1 break wording in %s" % name
    bundle_pages_text = [
        " ".join((PdfReader(bundle).pages[i].extract_text()
                  or "").split())
        for i in range(5)]
    bundle_norm = " ".join(bundle_pages_text)
    # Page 1: the speaker's line and all three choices,
    # verbatim.
    p1 = bundle_pages_text[0]
    for frag in (P1_SPEAKER_LINE,) + tuple(P1_CHOICES) + (
            "The speaker used a new word: sprout.",
            "The speaker says:"):
        assert frag in p1, "Page 1 fragment missing: %r" % frag
    # Page 2: both sentence models, verbatim.
    p2 = bundle_pages_text[1]
    for frag in P2_SENTENCES:
        assert frag in p2, "Page 2 fragment missing: %r" % frag
    # Page 3: the asking sentence and the three captions.
    p3 = bundle_pages_text[2]
    assert "May I take" in p3 and "a break, please?" in p3, \
        "Page 3 asking sentence missing"
    for frag in ("I feel tired.", "I take a short break.",
                 "1 is first. 2 is next. 3 is last."):
        assert frag in p3, "Page 3 fragment missing: %r" % frag
    # Page 4: both problem sentences and the three helpers.
    p4 = bundle_pages_text[3]
    for frag in P4_PROBLEMS + ["Bus Driver", "Lunch Aide",
                               "Librarian"]:
        assert frag in p4, "Page 4 fragment missing: %r" % frag
    # Page 5: the self-check, verbatim.
    p5 = bundle_pages_text[4]
    for frag in P5_SELF_CHECK + ["Librarian"]:
        assert frag in p5, "Page 5 fragment missing: %r" % frag
    # In the Parent Guide: the modality support, the P1
    # nuance, the extension, and the exact answers.
    guide_text = " ".join(
        (p.extract_text() or "")
        for p in PdfReader(guide).pages)
    guide_norm = " ".join(guide_text.split())
    assert "pointing, gestures, drawing, AAC, and supported " \
        "writing all count as communicating" in guide_norm, \
        "modality support missing from the guide"
    assert "The other two choices are fine to say at " \
        "another time. They just do not ask about sprout." \
        in guide_norm, "P1 nuance missing from the guide"
    assert "After a story read aloud at home" in guide_norm, \
        "extension missing from the guide"
    assert "What does sprout mean?" in guide_norm, \
        "Page 1 answer missing from the guide"
    assert "I do not understand this question." in guide_norm, \
        "Page 2 answer 1 missing from the guide"
    assert "This is hard for me. Can you show me again?" \
        in guide_norm, "Page 2 answer 2 missing from the guide"
    assert "The bus driver helps with the jacket." \
        in guide_norm, "Page 4 answer missing from the guide"
    assert "The librarian is not matched on this page." \
        in guide_norm, "Page 4 librarian note missing"
    assert "Taking a short break (I take a short break)" \
        in guide_norm, "Page 3 answer missing from the guide"
    assert "Can you help me find a dinosaur book?" \
        in guide_norm, "Page 5 answer missing from the guide"
    assert "Any clear request for help finding a dinosaur " \
        "book, in speech, pointing, AAC, or supported " \
        "writing" in guide_norm, \
        "Page 5 modality wording missing from the guide"
    assert "Did I share what I needed?" \
        in guide_norm, "Page 5 self-check missing from the guide"
    assert "Practice asking the teacher at school" \
        in guide_norm, "school practice missing from the guide"
    # The "For adults" guidance lives on the website
    # resource page, not in the Parent Guide. Confirm the
    # guide carries its own "What your child learns"
    # paraphrase instead of the guidance text, and that
    # the guidance is exactly 56 words (revised from the
    # 52-word plan draft at her direction, 2026-11-28).
    assert "Speaking up helps your child get help and learn " \
        "more" not in guide_norm, \
        "For adults text leaked into guide"
    assert len(ADULT_GUIDANCE.split()) == 56, \
        "For adults guidance is %d words, not 56" % len(
            ADULT_GUIDANCE.split())
    print("text checks: clean; For adults guidance is 56 words")


if __name__ == "__main__":
    main()
