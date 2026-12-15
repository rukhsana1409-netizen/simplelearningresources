#!/usr/bin/env python3
"""Grade 1 Science mini-pack: Send a Message! Build, Test, Improve.

Revision v3 per her correction 2026-12-14: Page 2 "Point, draw, or tell why" box enlarged from 34pt to 54pt tall by reclaiming section-gap and finish-line slack only. No text shrunk, table rows and spacing kept comfortable, Page 1 and Parent Guide unchanged from v2. Two student
pages plus a separate Parent Guide. Targets 1-PS4-4 and
K-2-ETS1-3 (codes never printed). Page 1 Plan and Build:
partner across the room cannot hear a quiet message, child
says or draws the problem, sketches a cup phone, builds
version A with adult help, with visual steps showing the
string threaded through both holes and a knot tied inside
each cup. Page 2 Test, Compare and Improve: test A, circle
ONE fair change for version B (equal-length yarn versus
cotton string, or different cup sizes with the same
string), repeat the same test, picture-based chart labelled
"Heard it" and "Didn't hear it clearly", tie allowed.
Parent Guide matches: same speaker, listener, spots and
quiet voice, string taut and clear of objects, two short
unfamiliar messages per design, success counted when the
listener repeats the message correctly, flashlight
extension kept.

Illustrations reused from v1 (partner scene, cup phone,
flashlight); build steps are vector diagrams. Revised
draft for visual review only: not locked, handed off,
merged, or published.
"""

import hashlib
import os
import subprocess

from reportlab.lib.colors import HexColor, white
from reportlab.pdfgen import canvas
from reportlab.pdfbase.pdfmetrics import stringWidth

from build_phonics_az import (NAVY, PAGE_HEIGHT, PAGE_WIDTH, TEAL,
                              draw_footer, draw_header, draw_logo)

TITLE = "Send a Message!"
INK = HexColor("#2B3A4A")
TEAL_DARK = HexColor("#14707A")
PANEL_FILL = HexColor("#F4F9F9")
PANEL_STROKE = HexColor("#D9E7E7")
BOX_STROKE = HexColor("#7FA3B5")
LIGHT_TEAL = HexColor("#E3F2F2")
LIGHT_GOLD = HexColor("#FFF8E1")
GOLD = HexColor("#F4B63E")
ADULT_GREY = HexColor("#37474F")

OUT_DIR = os.path.join(os.path.expanduser("~"), "workspace",
                       "your_files", "send-a-message")
IMG_DIR = os.path.join(OUT_DIR, "illustrations")
SCENE = os.path.join(IMG_DIR, "partner-across-room.jpg")
CUP = os.path.join(IMG_DIR, "cup-phone.jpg")
FLASH = os.path.join(IMG_DIR, "flashlight.jpg")
CUP_TRIM = os.path.join(IMG_DIR, "cup-phone-trim.jpg")
FLASH_TRIM = os.path.join(IMG_DIR, "flashlight-trim.jpg")


def _whiten_trim(src, dst, pad=12):
    """Whiten near-white low-saturation pixels, trim to content."""
    from PIL import Image, ImageChops
    im = Image.open(src).convert("RGB")
    r, g, b = im.split()
    mx = ImageChops.lighter(ImageChops.lighter(r, g), b)
    mn = ImageChops.darker(ImageChops.darker(r, g), b)
    diff = ImageChops.subtract(mx, mn)
    low_sat = diff.point(lambda v: 255 if v < 55 else 0)
    bright = mn.point(lambda v: 255 if v > 170 else 0)
    mask = ImageChops.multiply(low_sat, bright)
    out = Image.composite(
        Image.new("RGB", im.size, (255, 255, 255)), im, mask)
    grey = out.convert("L").point(lambda v: 0 if v > 245 else 255)
    box = grey.getbbox()
    x0 = max(0, box[0] - pad)
    y0 = max(0, box[1] - pad)
    x1 = min(im.size[0], box[2] + pad)
    y1 = min(im.size[1], box[3] + pad)
    out.crop((x0, y0, x1, y1)).save(dst, quality=92)


def _fit(text, font, size, max_w):
    w = stringWidth(text, font, size)
    assert w <= max_w, "text too wide: %r %.1f > %.1f" % (text, w, max_w)


def _img(pdf, path, cx, cy, w, h):
    """Draw image fitted inside w x h box centred at (cx, cy)."""
    from PIL import Image
    iw, ih = Image.open(path).size
    scale = min(w / iw, h / ih)
    dw, dh = iw * scale, ih * scale
    pdf.drawImage(path, cx - dw / 2, cy - dh / 2, dw, dh,
                  preserveAspectRatio=True, mask="auto")


def _img_fill(pdf, path, x, y, w, h, y_bias=0):
    """Draw image covering x,y,w,h (centre crop via clip)."""
    from PIL import Image
    iw, ih = Image.open(path).size
    scale = max(w / iw, h / ih)
    dw, dh = iw * scale, ih * scale
    pdf.saveState()
    p = pdf.beginPath()
    p.roundRect(x, y, w, h, 12)
    pdf.clipPath(p, stroke=0, fill=0)
    pdf.drawImage(path, x + (w - dw) / 2, y + (h - dh) / 2 + y_bias,
                  dw, dh, preserveAspectRatio=True, mask="auto")
    pdf.restoreState()
    pdf.setStrokeColor(PANEL_STROKE)
    pdf.setLineWidth(1.2)
    pdf.roundRect(x, y, w, h, 12, stroke=1, fill=0)


def _step(pdf, n, text, y):
    pdf.setFillColor(TEAL)
    pdf.circle(74, y + 5, 14, stroke=0, fill=1)
    pdf.setFillColor(white)
    pdf.setFont("Helvetica-Bold", 15)
    pdf.drawCentredString(74, y, str(n))
    pdf.setFillColor(NAVY)
    pdf.setFont("Helvetica-Bold", 17)
    _fit(text, "Helvetica-Bold", 17, 440)
    pdf.drawString(98, y, text)


def _body(pdf, segments, x, y, size=14.5):
    """segments: list of (text, bold)."""
    cx = x
    pdf.setFillColor(INK)
    for text, bold in segments:
        font = "Helvetica-Bold" if bold else "Helvetica"
        pdf.setFont(font, size)
        pdf.drawString(cx, y, text)
        cx += stringWidth(text, font, size)
    assert cx <= 552, "body line too wide: %.1f" % cx


def _draw_box(pdf, x, y, w, h):
    pdf.setFillColor(white)
    pdf.setStrokeColor(BOX_STROKE)
    pdf.setLineWidth(1.6)
    pdf.roundRect(x, y, w, h, 12, stroke=1, fill=1)


def _pill(pdf, text, cx, cy, w, h=42, size=14):
    pdf.setFillColor(PANEL_FILL)
    pdf.setStrokeColor(BOX_STROKE)
    pdf.setLineWidth(1.6)
    pdf.roundRect(cx - w / 2, cy - h / 2, w, h, 14, stroke=1, fill=1)
    pdf.setFillColor(NAVY)
    pdf.setFont("Helvetica-Bold", size)
    _fit(text, "Helvetica-Bold", size, w - 14)
    pdf.drawCentredString(cx, cy - size / 2 + 2, text)


STRING_COL = HexColor("#B5651D")
CUP_FILL = HexColor("#F7ECD7")


def _cup_side(pdf, cx, cy, flip):
    """Side-view cup, opening facing outward. flip=-1 left cup
    (opening left), flip=+1 right cup (opening right). Returns
    the x of the closed bottom (hole) at height cy."""
    ox = cx + flip * 17          # opening centre x
    bx = cx - flip * 11          # closed bottom x
    p = pdf.beginPath()
    p.moveTo(ox, cy + 13)
    p.lineTo(bx, cy + 9)
    p.lineTo(bx, cy - 9)
    p.lineTo(ox, cy - 13)
    p.close()
    pdf.setFillColor(CUP_FILL)
    pdf.setStrokeColor(NAVY)
    pdf.setLineWidth(1.8)
    pdf.drawPath(p, stroke=1, fill=1)
    pdf.setFillColor(white)
    pdf.ellipse(ox - 5, cy - 13, ox + 5, cy + 13, stroke=1, fill=1)
    pdf.setFillColor(NAVY)
    pdf.circle(bx, cy, 2.4, stroke=0, fill=1)
    return bx


def _string(pdf, x1, x2, cy):
    pdf.setStrokeColor(STRING_COL)
    pdf.setLineWidth(2.4)
    pdf.line(x1, cy, x2, cy)


def _arrow(pdf, x, cy, direction):
    """Small filled arrowhead at x pointing left (-1) or right."""
    p = pdf.beginPath()
    p.moveTo(x + direction * 7, cy)
    p.lineTo(x - direction * 3, cy + 5)
    p.lineTo(x - direction * 3, cy - 5)
    p.close()
    pdf.setFillColor(TEAL_DARK)
    pdf.drawPath(p, stroke=0, fill=1)


def _build_diagram(pdf, kind, cx, cy):
    """Vector step diagram centred at (cx, cy) for Page 1."""
    if kind == 0:  # grown-up makes the holes
        bx1 = _cup_side(pdf, cx - 25, cy, -1)
        bx2 = _cup_side(pdf, cx + 25, cy, 1)
        # skewer pointing at the left hole, sparkle at both holes
        pdf.setStrokeColor(TEAL_DARK)
        pdf.setLineWidth(2.6)
        pdf.line(bx1 + 11, cy + 15, bx1 + 2, cy + 3)
        pdf.setFillColor(GOLD)
        pdf.circle(bx1 + 13, cy + 17, 3.5, stroke=0, fill=1)
        for bx in (bx1, bx2):
            pdf.setStrokeColor(GOLD)
            pdf.setLineWidth(1.8)
            for dx, dy in ((0, 7), (5, 4), (-5, 4)):
                pdf.line(bx + dx * 0.4, cy + dy * 0.4,
                         bx + dx, cy + dy)
    elif kind == 1:  # thread string through both holes
        bx1 = _cup_side(pdf, cx - 26, cy, -1)
        bx2 = _cup_side(pdf, cx + 26, cy, 1)
        _string(pdf, cx - 36, cx + 36, cy)
        _arrow(pdf, bx1 + 9, cy, -1)
        _arrow(pdf, bx2 - 9, cy, 1)
    elif kind == 2:  # knot inside each cup
        bx1 = _cup_side(pdf, cx - 26, cy, -1)
        bx2 = _cup_side(pdf, cx + 26, cy, 1)
        _string(pdf, cx - 38, cx + 38, cy)
        for kx in (bx1 - 7, bx2 + 7):
            pdf.setFillColor(GOLD)
            pdf.setStrokeColor(NAVY)
            pdf.setLineWidth(1.6)
            pdf.circle(kx, cy, 5.5, stroke=1, fill=1)
            pdf.setStrokeColor(NAVY)
            pdf.setLineWidth(1.2)
            pdf.line(kx - 3.5, cy - 3.5, kx + 3.5, cy + 3.5)
    else:  # pull the string tight
        bx1 = _cup_side(pdf, cx - 29, cy, -1)
        bx2 = _cup_side(pdf, cx + 29, cy, 1)
        _string(pdf, bx1, bx2, cy)
        pdf.setStrokeColor(TEAL_DARK)
        pdf.setLineWidth(1.8)
        for dy in (8, -8):
            p = pdf.beginPath()
            p.moveTo(cx - 12, cy + dy)
            p.curveTo(cx - 4, cy + dy + (4 if dy > 0 else -4),
                      cx + 4, cy + dy + (4 if dy > 0 else -4),
                      cx + 12, cy + dy)
            pdf.drawPath(p, stroke=1, fill=0)
        _arrow(pdf, cx - 42, cy + 19, -1)
        _arrow(pdf, cx + 42, cy + 19, 1)


# ---------------------------------------------------------------------------
# Page 1: Plan and Build
# ---------------------------------------------------------------------------

def build_p1(path):
    pdf = canvas.Canvas(path, pagesize=(PAGE_WIDTH, PAGE_HEIGHT))
    draw_header(pdf, TITLE, "Plan and Build",
                title_size=20, subtitle_size=14)
    _step(pdf, 1, "The problem", 636)
    _body(pdf, [("Your partner is across the room.", False)], 60, 612)
    _body(pdf, [("Your quiet ", False), ("message", True),
                (" is hard to hear.", False)], 60, 590)
    _img_fill(pdf, SCENE, 60, 424, 492, 152, y_bias=14)
    _body(pdf, [("Say or draw the problem.", True)], 60, 404)
    _draw_box(pdf, 60, 340, 492, 54)
    _step(pdf, 2, "Sketch your cup phone.", 316)
    _draw_box(pdf, 60, 188, 322, 112)
    _img(pdf, CUP_TRIM, 470, 252, 164, 96)
    pdf.setFillColor(NAVY)
    pdf.setFont("Helvetica-Bold", 13)
    pdf.drawCentredString(470, 196, "cup phone")
    _step(pdf, 3, "Build version A with a grown-up.", 164)
    steps = ["Grown-up makes\nthe holes.",
             "Thread the string\nthrough both holes.",
             "Tie a knot inside\neach cup.",
             "Pull the string\ntight."]
    for i, text in enumerate(steps):
        cx = 60 + 61.5 + i * 123
        pdf.setFillColor(LIGHT_GOLD if i % 2 else LIGHT_TEAL)
        pdf.setStrokeColor(PANEL_STROKE)
        pdf.setLineWidth(1.2)
        pdf.roundRect(cx - 57, 58, 114, 92, 12, stroke=1, fill=1)
        pdf.setFillColor(TEAL_DARK)
        pdf.setFont("Helvetica-Bold", 13)
        pdf.drawCentredString(cx, 136, str(i + 1))
        pdf.setFillColor(NAVY)
        pdf.setFont("Helvetica-Bold", 10.5)
        for j, line in enumerate(text.split("\n")):
            _fit(line, "Helvetica-Bold", 10.5, 106)
            pdf.drawCentredString(cx, 120 - j * 14, line)
        _build_diagram(pdf, i, cx, 82)
    draw_footer(pdf)
    pdf.showPage()
    pdf.save()


# ---------------------------------------------------------------------------
# Page 2: Test, Compare and Improve
# ---------------------------------------------------------------------------

def _chart(pdf, top, label):
    """Picture-based chart: 2 messages, Heard it / Didn't hear
    it clearly marks. top is the y of the header row top.
    Returns bottom y."""
    x, w = 60, 492
    col1, col2 = 184, 154  # message col, each mark col
    pdf.setFillColor(TEAL)
    pdf.roundRect(x, top - 32, w, 32, 10, stroke=0, fill=1)
    pdf.rect(x, top - 32, w, 12, stroke=0, fill=1)
    pdf.setFillColor(white)
    pdf.setFont("Helvetica-Bold", 14)
    pdf.drawCentredString(x + col1 / 2, top - 21, label)
    pdf.drawCentredString(x + col1 + col2 / 2, top - 21, "Heard it")
    pdf.setFont("Helvetica-Bold", 13)
    _fit("Didn't hear it clearly", "Helvetica-Bold", 13, col2 - 10)
    pdf.drawCentredString(x + col1 + col2 + col2 / 2, top - 21,
                          "Didn't hear it clearly")
    y = top - 32
    for i in (1, 2):
        y -= 40
        pdf.setFillColor(PANEL_FILL if i == 1 else white)
        pdf.setStrokeColor(PANEL_STROKE)
        pdf.setLineWidth(1.2)
        pdf.rect(x, y, w, 40, stroke=1, fill=1)
        pdf.line(x + col1, y, x + col1, y + 40)
        pdf.line(x + col1 + col2, y, x + col1 + col2, y + 40)
        # speech bubble picture
        bx, by = x + 44, y + 20
        pdf.setFillColor(white)
        pdf.setStrokeColor(TEAL_DARK)
        pdf.setLineWidth(1.8)
        pdf.roundRect(bx - 24, by - 13, 48, 26, 10, stroke=1, fill=1)
        p = pdf.beginPath()
        p.moveTo(bx - 12, by - 13)
        p.lineTo(bx - 18, by - 24)
        p.lineTo(bx + 2, by - 13)
        pdf.setFillColor(white)
        pdf.drawPath(p, stroke=1, fill=1)
        pdf.setFillColor(TEAL_DARK)
        for dx in (-12, 0, 12):
            pdf.circle(bx + dx, by, 3, stroke=0, fill=1)
        pdf.setFillColor(NAVY)
        pdf.setFont("Helvetica-Bold", 15)
        pdf.drawString(x + 84, y + 14, "Message %d" % i)
        for c in range(2):
            mx = x + col1 + c * col2 + col2 / 2
            pdf.setFillColor(white)
            pdf.setStrokeColor(BOX_STROKE)
            pdf.setLineWidth(2)
            pdf.roundRect(mx - 15, y + 5, 30, 30, 8, stroke=1, fill=1)
    return y


def build_p2(path):
    pdf = canvas.Canvas(path, pagesize=(PAGE_WIDTH, PAGE_HEIGHT))
    draw_header(pdf, TITLE, "Test, Compare and Improve",
                title_size=20, subtitle_size=14)
    _step(pdf, 1, "Test version A.", 640)
    _body(pdf, [("Send 2 short messages. Mark what your partner heard.",
                 False)], 60, 616, size=14)
    bottom = _chart(pdf, 602, "Version A")
    _step(pdf, 2, "Circle one change. Build version B.", bottom - 28)
    choices = [("Change the string", "yarn or cotton, same length"),
               ("Change the cups", "different sizes, same string")]
    for i, (line1, line2) in enumerate(choices):
        cx = 60 + 123 + i * 246
        cy = bottom - 68
        pdf.setFillColor(PANEL_FILL)
        pdf.setStrokeColor(BOX_STROKE)
        pdf.setLineWidth(1.6)
        pdf.roundRect(cx - 119, cy - 22, 238, 44, 14,
                      stroke=1, fill=1)
        pdf.setFillColor(NAVY)
        pdf.setFont("Helvetica-Bold", 13.5)
        _fit(line1, "Helvetica-Bold", 13.5, 224)
        pdf.drawCentredString(cx, cy + 4, line1)
        pdf.setFont("Helvetica", 12)
        _fit(line2, "Helvetica", 12, 224)
        pdf.drawCentredString(cx, cy - 13, line2)
    _step(pdf, 3, "Test version B the same way.", bottom - 117)
    bottom2 = _chart(pdf, bottom - 129, "Version B")
    _step(pdf, 4, "Which design will you use?", bottom2 - 28)
    for i, text in enumerate(["Version A", "Version B",
                              "Both the same"]):
        _pill(pdf, text, 60 + 82 + i * 164, bottom2 - 72,
              152, h=42, size=14.5)
    _body(pdf, [("Point, draw, or tell why.", True)], 60,
          bottom2 - 112)
    _draw_box(pdf, 60, 74, 492, bottom2 - 121 - 74)
    pdf.setFillColor(TEAL_DARK)
    pdf.setFont("Helvetica-Bold", 13.5)
    pdf.drawCentredString(PAGE_WIDTH / 2, 57,
                          "Sound can send a message. "
                          "The string vibrates.")
    draw_footer(pdf)
    pdf.showPage()
    pdf.save()


# ---------------------------------------------------------------------------
# Parent Guide
# ---------------------------------------------------------------------------

FOR_ADULTS = (
    "Let your child lead. Ask what they notice, then wait. "
    "Keep messages short and voices quiet, and praise careful "
    "testing, not just success. If a design does not work, "
    "that is useful science too. Change one thing, test again, "
    "and let your child decide which design to use.")

GUIDE_SECTIONS = [
    ("You need", [
        "2 paper cups for version A. For version B, either "
        "yarn and cotton string cut to the same length, or 2 "
        "more cups in a different size. You also need "
        "scissors, a pencil or skewer for the holes, and a "
        "flashlight for the extension activity."]),
    ("Grown-up prep", [
        "Make one small hole in the center of each cup bottom. "
        "Thread one end of the string through each hole, from "
        "the outside into the cup. Tie a big knot inside each "
        "cup so the string cannot pull out. That is version A."]),
    ("A fair test", [
        "Keep the same speaker, the same listener, and the "
        "same two spots for both designs. Speak in the same "
        "quiet voice into the cup. Keep the string taut and "
        "clear of objects, touching nothing.",
        "Use two short, unfamiliar messages for each design, "
        "about the same length, so the listener cannot guess "
        "from memory. For example, \"I see a cat\" and \"Time "
        "to eat\" for version A, then two new messages for "
        "version B. Count a success only when the listener "
        "repeats the message correctly, and mark \"Heard it.\" "
        "If not, mark \"Didn't hear it clearly.\"",
        "Change one thing only for version B: either yarn "
        "versus cotton string of equal length, or different "
        "cup sizes with the same string. Then repeat the test "
        "the same way."]),
    ("Stay safe", [
        "String stays in hands, never around the neck. Walk, "
        "do not run, while holding the string. Never shine a "
        "flashlight in anyone's eyes."]),
    ("Try this next: flashlight signals", [
        "Agree on a simple code together: 1 flash means yes, "
        "2 flashes mean no, 3 flashes mean come here. Send "
        "messages across a dim room. Light can send a "
        "message too."]),
]


def _wrap(pdf, x, y, text, size=11.5, max_w=500, leading=15):
    pdf.setFont("Helvetica", size)
    words, line = text.split(), ""
    for word in words:
        trial = (line + " " + word).strip()
        if stringWidth(trial, "Helvetica", size) <= max_w:
            line = trial
        else:
            pdf.drawString(x, y, line)
            y -= leading
            line = word
    if line:
        pdf.drawString(x, y, line)
        y -= leading
    return y


def build_guide(path):
    words = len(FOR_ADULTS.split())
    assert 40 <= words <= 60, "For adults %d words" % words
    pdf = canvas.Canvas(path, pagesize=(PAGE_WIDTH, PAGE_HEIGHT))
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
    pdf.setFillColor(NAVY)
    pdf.setFont("Helvetica-Bold", 15)
    pdf.drawCentredString(PAGE_WIDTH / 2, 656,
                          "Build, Test, Improve: Parent Guide")
    y = 630
    for heading, paras in GUIDE_SECTIONS:
        pdf.setFillColor(TEAL)
        pdf.setFont("Helvetica-Bold", 13.5)
        pdf.drawString(56, y, heading)
        y -= 18
        pdf.setFillColor(INK)
        if heading.startswith("Try this next"):
            _img(pdf, FLASH_TRIM, 472, y - 12, 132, 48)
            for para in paras:
                y = _wrap(pdf, 56, y, para, max_w=330)
        else:
            for para in paras:
                y = _wrap(pdf, 56, y, para, max_w=500)
        y -= 10
    pdf.setFillColor(LIGHT_TEAL)
    pdf.setStrokeColor(PANEL_STROKE)
    pdf.setLineWidth(1.2)
    pdf.roundRect(40, y - 78, 532, 88, 14, stroke=1, fill=1)
    pdf.setFillColor(TEAL_DARK)
    pdf.setFont("Helvetica-Bold", 13.5)
    pdf.drawString(56, y - 6, "For adults")
    pdf.setFillColor(INK)
    _wrap(pdf, 56, y - 26, FOR_ADULTS, max_w=500)
    assert y - 78 >= 58, "guide overflow y=%.1f" % y
    pdf.setFillColor(ADULT_GREY)
    pdf.setFont("Helvetica", 10)
    pdf.drawCentredString(
        PAGE_WIDTH / 2, 58,
        "Grade 1 Science: Send a Message! "
        "For parents, not for the child.")
    draw_footer(pdf)
    pdf.showPage()
    pdf.save()


def main():
    from pypdf import PdfReader, PdfWriter
    os.makedirs(OUT_DIR, exist_ok=True)
    p1 = os.path.join(
        OUT_DIR, "send-a-message-p1-plan-and-build-v2.pdf")
    p2 = os.path.join(
        OUT_DIR, "send-a-message-p2-test-compare-and-improve-v3.pdf")
    guide = os.path.join(
        OUT_DIR, "send-a-message-parent-guide-v2.pdf")
    bundle = os.path.join(OUT_DIR, "send-a-message-v3.pdf")
    build_p2(p2)
    writer = PdfWriter()
    for path in (p1, p2):
        for page in PdfReader(path).pages:
            writer.add_page(page)
    with open(bundle, "wb") as fh:
        writer.write(fh)
    subprocess.run(
        ["pdftoppm", "-png", "-r", "300", "-singlefile", p2,
         os.path.join(OUT_DIR, "send-a-message-v3-page-2")],
        check=True)
    for path in (bundle, p1, p2, guide):
        digest = hashlib.sha256(open(path, "rb").read()).hexdigest()
        print(os.path.basename(path), digest)


if __name__ == "__main__":
    main()
