#!/usr/bin/env python3
"""Maps and Our School - Grade 1 practice pack + Parent Guide, review v2.
Review only. Companion to textbook v3 (approved, handed off).
Practice map arrangement differs from textbook (textbook top Classroom|Office|Library,
bottom Gym|Cafeteria|Playground). Practice: playground behind the school (top strip),
top row Library|Classroom|Gym, hall, bottom row Cafeteria|Office|Front door.
P5 route Classroom -> Library -> Playground differs from textbook worked route
(Classroom past Office, next to Library, to Playground).
P4 items are new: tree, clouds, puddle, rock / building, sidewalk, slide, fence.
Textbook Page 8 labeled examples were sun, flowers, dirt / bench, swing, path: no overlap.
Illustrations reused from textbook (classroom, cover); maps and symbols are vector.
"""
import os
from PIL import Image
from reportlab.lib.pagesizes import letter
from reportlab.lib.colors import HexColor, white
from reportlab.pdfgen import canvas
from reportlab.lib.utils import ImageReader
from reportlab.pdfbase.pdfmetrics import stringWidth

BASE = os.path.dirname(os.path.abspath(__file__))
ILL = os.path.join(os.path.dirname(BASE), "maps-and-our-school-textbook", "illustrations")
OUT = os.path.join(BASE, "review-v2")
os.makedirs(OUT, exist_ok=True)
W, H = letter
TEAL = HexColor("#007C70"); TEAL_DARK = HexColor("#005F57"); INK = HexColor("#202A33")
MUTED = HexColor("#55606C"); BORDER = HexColor("#B9D7D2"); PALE = HexColor("#F2FAF8")
GOLD = HexColor("#F4B63E"); CREAM = HexColor("#FFF8EA"); NAVY = HexColor("#14365E")
GREY = HexColor("#6B7680"); RED = HexColor("#C0392B"); GREEN = HexColor("#4E9B47")
BLUE = HexColor("#3E7CB1"); BROWN = HexColor("#8B5A2B"); PINK = HexColor("#E88CA0")

def draw_logo(pdf, x, y):
    # Canonical logo copied verbatim from generate_worksheet.py::draw_logo
    pdf.setFillColor(TEAL)
    pdf.circle(x + 18, y + 26, 7, fill=1, stroke=0)
    pdf.setStrokeColor(TEAL)
    pdf.setLineWidth(2)
    pdf.line(x + 18, y + 18, x + 18, y + 4)
    pdf.line(x + 18, y + 14, x + 6, y + 5)
    pdf.line(x + 18, y + 14, x + 30, y + 5)
    pdf.setLineWidth(1.3)
    pdf.line(x + 2, y + 4, x + 18, y)
    pdf.line(x + 18, y, x + 34, y + 4)
    pdf.setFillColor(GOLD)
    pdf.circle(x + 18, y + 39, 3.5, fill=1, stroke=0)
    pdf.setFillColor(TEAL)
    pdf.setFont("Helvetica-Bold", 15)
    pdf.drawString(x + 43, y + 24, "LEARNING")
    pdf.setFillColor(INK)
    pdf.setFont("Helvetica-Bold", 9.5)
    pdf.drawString(x + 43, y + 10, "MADE SIMPLE")

FOOTER_TEXT = "Learning Made Simple | simplelearningresources.com"
FOOTER_DOMAIN = "simplelearningresources.com"
FOOTER_URL = "https://simplelearningresources.com"

def footer(c, label):
    c.setFillColor(GREY); c.setFont('Helvetica', 10)
    c.drawString(40, 36, FOOTER_TEXT)
    prefix_w = stringWidth("Learning Made Simple | ", 'Helvetica', 10)
    domain_w = stringWidth(FOOTER_DOMAIN, 'Helvetica', 10)
    c.linkURL(FOOTER_URL, (40 + prefix_w, 33, 40 + prefix_w + domain_w, 48), relative=0)
    c.drawRightString(W - 40, 36, label)

def header(c, focus, subtitle, page_label, fields=True):
    c.setFillColor(TEAL); c.rect(0, H - 14, W, 14, fill=1, stroke=0)
    draw_logo(c, 40, H - 86)
    c.setStrokeColor(TEAL_DARK); c.setLineWidth(1)
    c.line(210, H - 46, 210, H - 106)
    c.setFillColor(TEAL); c.setFont("Helvetica-Bold", 22)
    c.drawString(229, H - 63, "Maps and Our School:")
    size = 30
    while stringWidth(focus, "Helvetica-Bold", size) > 343 and size > 18:
        size -= 0.5
    c.setFont("Helvetica-Bold", size)
    c.drawString(229, H - 98, focus)
    c.setFillColor(INK); c.setFont("Helvetica", 11.5)
    c.drawString(229, H - 116, subtitle)
    c.setStrokeColor(TEAL); c.setLineWidth(1.4); c.line(40, H - 131, W - 40, H - 131)
    if fields:
        c.setFillColor(INK); c.setFont("Helvetica-Bold", 11)
        c.drawString(40, H - 160, "Name:")
        c.setStrokeColor(BORDER); c.setLineWidth(0.9); c.line(77, H - 163, 315, H - 163)
        c.drawString(430, H - 160, "Date:")
        c.line(463, H - 163, W - 40, H - 163)
    footer(c, page_label)

def wrap(c, text, x, y, width, font="Helvetica", size=14, leading=19, color=INK, align="left"):
    c.setFont(font, size); c.setFillColor(color)
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if stringWidth(t, font, size) <= width:
            cur = t
        else:
            lines.append(cur); cur = w
    if cur:
        lines.append(cur)
    for ln in lines:
        if align == "center":
            c.drawCentredString(x + width / 2, y, ln)
        else:
            c.drawString(x, y, ln)
        y -= leading
    return y

def prompt(c, text, y=612, size=16.5):
    return wrap(c, text, 40, y, 532, "Helvetica-Bold", size, 22, INK, "center")

def picture(c, name, x, y, w, h):
    path = os.path.join(ILL, name)
    im = Image.open(path); iw, ih = im.size
    scale = max(w / iw, h / ih); dw, dh = iw * scale, ih * scale
    c.saveState()
    p = c.beginPath(); p.roundRect(x, y, w, h, 12); c.clipPath(p, stroke=0, fill=0)
    c.drawImage(ImageReader(path), x - (dw - w) / 2, y - (dh - h) / 2, dw, dh, mask='auto')
    c.restoreState()
    c.setStrokeColor(BORDER); c.setLineWidth(1.4); c.roundRect(x, y, w, h, 12, fill=0, stroke=1)

def chip(c, text, cx, y, fill=NAVY, size=13):
    c.setFont('Helvetica-Bold', size)
    w = stringWidth(text, 'Helvetica-Bold', size) + 26
    c.setFillColor(fill); c.roundRect(cx - w / 2, y - 11, w, 26, 13, stroke=0, fill=1)
    c.setFillColor(white); c.drawCentredString(cx, y - 4, text)

# ---------- vector symbols (same as textbook v3) ----------
def icon_book(c, cx, cy, s=1.0):
    c.saveState(); c.translate(cx, cy); c.scale(s, s)
    c.setFillColor(BLUE); c.roundRect(-16, -12, 32, 24, 3, stroke=0, fill=1)
    c.setFillColor(white); c.roundRect(-12, -8, 10, 16, 2, stroke=0, fill=1)
    c.roundRect(2, -8, 10, 16, 2, stroke=0, fill=1)
    c.restoreState()

def icon_tray(c, cx, cy, s=1.0):
    c.saveState(); c.translate(cx, cy); c.scale(s, s)
    c.setFillColor(HexColor("#B9C6CC")); c.roundRect(-20, -10, 40, 20, 4, stroke=0, fill=1)
    c.setFillColor(RED); c.circle(-8, 0, 6, stroke=0, fill=1)
    c.setFillColor(GOLD); c.circle(8, 0, 6, stroke=0, fill=1)
    c.restoreState()

def icon_ball(c, cx, cy, s=1.0):
    c.saveState(); c.translate(cx, cy); c.scale(s, s)
    c.setFillColor(HexColor("#E67E22")); c.circle(0, 0, 14, stroke=0, fill=1)
    c.setStrokeColor(white); c.setLineWidth(2)
    c.line(-14, 0, 14, 0); c.line(0, -14, 0, 14)
    c.restoreState()

def icon_desk(c, cx, cy, s=1.0):
    c.saveState(); c.translate(cx, cy); c.scale(s, s)
    c.setFillColor(BROWN); c.roundRect(-18, 2, 36, 7, 2, stroke=0, fill=1)
    c.rect(-15, -13, 5, 15, stroke=0, fill=1); c.rect(10, -13, 5, 15, stroke=0, fill=1)
    c.setFillColor(RED); c.roundRect(-8, 9, 16, 6, 2, stroke=0, fill=1)
    c.restoreState()

def icon_bell(c, cx, cy, s=1.0):
    c.saveState(); c.translate(cx, cy); c.scale(s, s)
    c.setFillColor(GOLD)
    p = c.beginPath(); p.moveTo(-14, -8); p.curveTo(-14, 8, -6, 14, 0, 14)
    p.curveTo(6, 14, 14, 8, 14, -8); p.close(); c.drawPath(p, stroke=0, fill=1)
    c.setFillColor(BROWN); c.roundRect(-17, -12, 34, 5, 2, stroke=0, fill=1)
    c.circle(0, 16, 3.5, stroke=0, fill=1)
    c.restoreState()

def icon_slide(c, cx, cy, s=1.0):
    c.saveState(); c.translate(cx, cy); c.scale(s, s)
    c.setStrokeColor(RED); c.setLineWidth(5); c.setLineCap(1)
    c.line(-14, 13, 13, -11)
    c.setStrokeColor(GREY); c.setLineWidth(3.5)
    c.line(-14, 13, -14, -13); c.line(-7, 6, -14, 6); c.line(-7, 6, -7, -13)
    c.restoreState()

def icon_tree(c, cx, cy, s=1.0):
    c.saveState(); c.translate(cx, cy); c.scale(s, s)
    c.setFillColor(BROWN); c.rect(-3, -15, 6, 13, stroke=0, fill=1)
    c.setFillColor(GREEN)
    c.circle(0, 7, 13, stroke=0, fill=1); c.circle(-10, 0, 9, stroke=0, fill=1); c.circle(10, 0, 9, stroke=0, fill=1)
    c.restoreState()

ICONS = {'Classroom': icon_desk, 'Office': icon_bell, 'Library': icon_book,
         'Gym': icon_ball, 'Cafeteria': icon_tray, 'Playground': icon_slide}
ROOM_FILL = {'Classroom': HexColor("#FDEBD0"), 'Office': HexColor("#E8DEF5"),
             'Library': HexColor("#DCEBF7"), 'Gym': HexColor("#FDE3D3"),
             'Cafeteria': HexColor("#FBE3E8"), 'Playground': HexColor("#DFF0DA"),
             'Front door': HexColor("#F2EFE6")}

def practice_map(c, x, y, w, h, label_size=15, markers=None, highlight_back_door=False):
    """Practice arrangement. Playground strip behind school at top.
    Top row Library|Classroom|Gym, hall, bottom Cafeteria|Office|Front door.
    markers: dict place -> number badge. Returns centers dict."""
    pg_h = h * 0.20
    build_h = h - pg_h
    hall_h = build_h * 0.16
    room_h = (build_h - hall_h) / 2
    room_w = w / 3
    centers = {}
    # playground strip
    c.setFillColor(ROOM_FILL['Playground']); c.setStrokeColor(NAVY); c.setLineWidth(2.5)
    c.rect(x, y + build_h, w, pg_h, stroke=1, fill=1)
    pcx, pcy = x + w / 2, y + build_h + pg_h / 2
    centers['Playground'] = (pcx, pcy)
    icon_slide(c, x + 58, pcy, 1.0)
    icon_tree(c, x + w - 52, pcy, 0.95)
    c.setFillColor(NAVY); c.setFont('Helvetica-Bold', label_size + 1)
    c.drawCentredString(pcx, pcy - 6, "Playground")
    # back door gap from library (top-left room) up to playground
    lib_cx = x + room_w / 2
    c.setFillColor(white); c.rect(lib_cx - 13, y + build_h - 3, 26, 6, stroke=0, fill=1)
    c.setStrokeColor(BROWN); c.setLineWidth(3); c.line(lib_cx - 13, y + build_h, lib_cx + 13, y + build_h)
    # hall
    c.setFillColor(HexColor("#F2EFE6")); c.setStrokeColor(NAVY); c.setLineWidth(2.5)
    c.rect(x, y + room_h, w, hall_h, stroke=1, fill=1)
    c.setFillColor(GREY); c.setFont('Helvetica-Bold', 11)
    c.drawCentredString(x + w / 2, y + room_h + hall_h / 2 - 4, "H A L L")
    top = [('Library', 0), ('Classroom', 1), ('Gym', 2)]
    bot = [('Cafeteria', 0), ('Office', 1), ('Front door', 2)]
    for name, col in top + bot:
        rx = x + col * room_w
        ry = y + room_h + hall_h if (name, col) in top else y
        c.setFillColor(ROOM_FILL[name]); c.setStrokeColor(NAVY); c.setLineWidth(2.5)
        c.rect(rx, ry, room_w, room_h, stroke=1, fill=1)
        cx, cy = rx + room_w / 2, ry + room_h / 2
        centers[name] = (cx, cy)
        if name == 'Front door':
            c.setFillColor(BROWN); c.roundRect(cx - 16, cy - 4, 32, 34, 3, stroke=0, fill=1)
            c.setFillColor(GOLD); c.circle(cx + 9, cy + 12, 3, stroke=0, fill=1)
            c.setFillColor(NAVY); c.setFont('Helvetica-Bold', label_size)
            c.drawCentredString(cx, cy - 26, name)
            # door gap on bottom wall
            c.setFillColor(white); c.rect(cx - 13, y - 3, 26, 6, stroke=0, fill=1)
            c.setStrokeColor(BROWN); c.setLineWidth(3); c.line(cx - 13, y, cx + 13, y)
        else:
            ICONS[name](c, cx, cy + 15, 1.0)
            c.setFillColor(NAVY); c.setFont('Helvetica-Bold', label_size)
            c.drawCentredString(cx, cy - 30, name)
            c.setFillColor(white)
            dy = ry if (name, col) in top else ry + room_h
            c.rect(cx - 13, dy - 3, 26, 6, stroke=0, fill=1)
            c.setStrokeColor(BROWN); c.setLineWidth(3); c.line(cx - 13, dy, cx + 13, dy)
    if highlight_back_door:
        # Make library-to-playground back door unmistakable: wide white opening,
        # gold frame, open door leaf, label, and a short arrow through it.
        by = y + build_h
        c.setFillColor(white); c.rect(lib_cx - 22, by - 5, 44, 10, stroke=0, fill=1)
        c.setStrokeColor(GOLD); c.setLineWidth(4)
        c.line(lib_cx - 22, by - 5, lib_cx - 22, by + 5)
        c.line(lib_cx + 22, by - 5, lib_cx + 22, by + 5)
        c.setStrokeColor(BROWN); c.setLineWidth(5); c.setLineCap(1)
        c.line(lib_cx - 22, by, lib_cx - 34, by + 18)  # open door leaf
        c.setStrokeColor(TEAL); c.setLineWidth(3.5)
        c.line(lib_cx, by - 8, lib_cx, by + 18)
        pth = c.beginPath(); pth.moveTo(lib_cx - 7, by + 11); pth.lineTo(lib_cx, by + 21); pth.lineTo(lib_cx + 7, by + 11); c.drawPath(pth, stroke=1, fill=0)
        c.setFillColor(NAVY); c.setFont('Helvetica-Bold', 11.5)
        c.drawCentredString(lib_cx + 58, by + 13, "back door")
    if markers:
        for name, num in markers.items():
            cx, cy = centers[name]
            bx, by = cx + room_w / 2 - 24, cy + room_h / 2 - 24 if name != 'Playground' else (cx + 118, cy)
            if name == 'Playground':
                bx, by = cx + 118, cy
            c.setFillColor(RED); c.setStrokeColor(white); c.setLineWidth(2)
            c.circle(bx, by, 15, stroke=1, fill=1)
            c.setFillColor(white); c.setFont('Helvetica-Bold', 15)
            c.drawCentredString(bx, by - 5, str(num))
    return centers

# ---------------- Page 1 ----------------
def page1(c):
    header(c, "Our Classroom from Above", "Draw a map of the classroom. Say where things are.", "Page 1 of 5")
    prompt(c, "Look at the classroom. Now draw it from above.", 608)
    picture(c, "maps-classroom.jpg", 40, 444, 532, 130)
    chip(c, "Our classroom from the side", 306, 574, NAVY, 12.5)
    # above-view room
    x, y, w, h = 40, 158, 532, 258
    c.setFillColor(HexColor("#F3E9D2")); c.setStrokeColor(NAVY); c.setLineWidth(3)
    c.roundRect(x, y, w, h, 14, stroke=1, fill=1)
    chip(c, "Our classroom from above", 306, y + h - 4, TEAL, 12.5)
    # door on left wall, lower part
    c.setFillColor(white); c.rect(x - 3, y + 44, 8, 62, stroke=0, fill=1)
    c.setStrokeColor(BROWN); c.setLineWidth(5); c.line(x, y + 44, x, y + 106)
    c.setStrokeColor(BROWN); c.setLineWidth(2)
    p = c.beginPath(); p.arc(x - 62, y + 44 - 62, x + 62, y + 44 + 62, startAng=0, extent=90); c.drawPath(p, stroke=1, fill=0)
    c.setFillColor(NAVY); c.setFont('Helvetica-Bold', 14)
    c.saveState(); c.translate(x + 24, y + 75); c.rotate(90); c.drawCentredString(0, 0, "door"); c.restoreState()
    # teacher desk top right, given
    dx, dy = x + w - 176, y + h - 96
    c.setFillColor(HexColor("#F2C894")); c.setStrokeColor(BROWN); c.setLineWidth(2.5)
    c.roundRect(dx, dy, 140, 58, 8, stroke=1, fill=1)
    icon_book(c, dx + 34, dy + 29, 0.9)
    c.setFillColor(NAVY); c.setFont('Helvetica-Bold', 14)
    c.drawCentredString(dx + 92, dy + 22, "teacher")
    c.drawCentredString(dx + 92, dy + 5, "desk")
    # word bank + say frame
    c.setFillColor(CREAM); c.setStrokeColor(GOLD); c.setLineWidth(1.2)
    c.roundRect(40, 62, 532, 82, 10, stroke=1, fill=1)
    wrap(c, "Draw two more things. Choose from: rug, bookshelf, table, plant.",
         56, 122, 500, "Helvetica-Bold", 15, 20, INK, "center")
    wrap(c, "Say where each thing is. The ______ is next to the ______.",
         56, 92, 500, "Helvetica", 14.5, 19, INK, "center")
    c.showPage()

# ---------------- Page 2 ----------------
def page2(c):
    header(c, "Places in Our School", "Use the key. Match each place to what we do there.", "Page 2 of 5")
    prompt(c, "Point to each place on the map. Use the key to help. Draw a line to match.", 610)
    practice_map(c, 40, 364, 336, 212, label_size=13)
    # key box
    kx, ky, kw, kh = 392, 364, 180, 212
    c.setFillColor(white); c.setStrokeColor(NAVY); c.setLineWidth(2)
    c.roundRect(kx, ky, kw, kh, 12, stroke=1, fill=1)
    c.setFillColor(NAVY); c.setFont('Helvetica-Bold', 16)
    c.drawString(kx + 16, ky + kh - 28, "Key")
    names = ['Library', 'Classroom', 'Gym', 'Cafeteria', 'Office', 'Playground']
    for i, name in enumerate(names):
        ey = ky + kh - 62 - i * 27
        ICONS[name](c, kx + 30, ey, 0.62)
        c.setFillColor(INK); c.setFont('Helvetica', 14)
        c.drawString(kx + 56, ey - 5, name)
    # matching, shuffled: no correct activity on the same row as its place
    left = ['Library', 'Gym', 'Office', 'Playground', 'Classroom', 'Cafeteria']
    right = ['eat lunch', 'learn', 'play outside', 'read books', 'run and jump', 'get help']
    correct = {'Library': 'read books', 'Gym': 'run and jump', 'Office': 'get help',
               'Playground': 'play outside', 'Classroom': 'learn', 'Cafeteria': 'eat lunch'}
    assert all(correct[l] != r for l, r in zip(left, right)), "matching answer aligned by position"
    for i, (place, act) in enumerate(zip(left, right)):
        ry = 314 - i * 40
        ICONS[place](c, 74, ry, 0.85)
        c.setFillColor(INK); c.setFont('Helvetica-Bold', 16)
        c.drawString(104, ry - 6, place)
        c.setFillColor(TEAL); c.circle(252, ry, 5, stroke=0, fill=1)
        c.setFillColor(TEAL); c.circle(372, ry, 5, stroke=0, fill=1)
        c.setFillColor(INK); c.setFont('Helvetica', 16)
        c.drawString(390, ry - 6, act)
    c.showPage()

# ---------------- Page 3 ----------------
def page3(c):
    header(c, "Between, Next To, and Behind", "Circle the place each clue tells about.", "Page 3 of 5")
    clues = [
        "1. Circle the room between the library and the gym.",
        "2. Circle the room next to the cafeteria.",
        "3. Circle the place behind the school.",
    ]
    # Verified against practice_map geometry: top row Library|Classroom|Gym so only
    # Classroom is between Library and Gym. Bottom row Cafeteria|Office|Front door so
    # only Office shares a wall with Cafeteria (Library is across the hall). Playground
    # strip is behind the building, front door is at the bottom. Answers: Classroom,
    # Office, Playground. Each clue has exactly one defensible answer.
    y = 606
    for clue in clues:
        c.setFillColor(INK); c.setFont('Helvetica-Bold', 16.5)
        c.drawString(56, y, clue)
        y -= 30
    practice_map(c, 40, 190, 532, 306, label_size=15)
    wrap(c, "Say one sentence. The ____________ is next to the ____________.",
         40, 158, 532, "Helvetica-Bold", 16, 21, INK, "center")
    wrap(c, "Word help: classroom, library, gym, cafeteria, office, playground.",
         40, 122, 532, "Helvetica", 13.5, 18, MUTED, "center")
    wrap(c, "You may say it out loud instead of writing it.",
         40, 92, 532, "Helvetica-Oblique", 13, 17, MUTED, "center")
    c.showPage()

# ---------------- Page 4 ----------------
def icon_clouds(c, cx, cy, s=1.0):
    c.saveState(); c.translate(cx, cy); c.scale(s, s)
    c.setFillColor(HexColor("#DCEBF7")); c.roundRect(-30, -20, 60, 40, 10, stroke=0, fill=1)
    c.setFillColor(white)
    c.circle(-14, -2, 12, stroke=0, fill=1); c.circle(2, 5, 15, stroke=0, fill=1); c.circle(17, -3, 11, stroke=0, fill=1)
    c.rect(-14, -12, 31, 12, stroke=0, fill=1)
    c.restoreState()

def icon_puddle(c, cx, cy, s=1.0):
    c.saveState(); c.translate(cx, cy); c.scale(s, s)
    c.setFillColor(HexColor("#8FC3E8")); c.ellipse(-30, -13, 30, 13, stroke=0, fill=1)
    c.setStrokeColor(white); c.setLineWidth(2)
    c.ellipse(-18, -7, 4, 6, stroke=1, fill=0); c.ellipse(2, -9, 20, 3, stroke=1, fill=0)
    c.restoreState()

def icon_rock(c, cx, cy, s=1.0):
    c.saveState(); c.translate(cx, cy); c.scale(s, s)
    c.setFillColor(HexColor("#9AA3AB"))
    p = c.beginPath(); p.moveTo(-28, -14); p.lineTo(-18, 8); p.lineTo(-2, 17); p.lineTo(18, 10); p.lineTo(29, -14); p.close()
    c.drawPath(p, stroke=0, fill=1)
    c.setStrokeColor(HexColor("#6B7680")); c.setLineWidth(2)
    c.line(-2, 17, -6, -14); c.line(18, 10, 10, -14)
    c.restoreState()

def icon_building(c, cx, cy, s=1.0):
    c.saveState(); c.translate(cx, cy); c.scale(s, s)
    c.setFillColor(HexColor("#F2C894")); c.roundRect(-24, -20, 48, 36, 3, stroke=0, fill=1)
    c.setFillColor(RED)
    p = c.beginPath(); p.moveTo(-29, 16); p.lineTo(0, 30); p.lineTo(29, 16); p.close(); c.drawPath(p, stroke=0, fill=1)
    c.setFillColor(BROWN); c.rect(-6, -20, 12, 18, stroke=0, fill=1)
    c.setFillColor(HexColor("#BFE0F2")); c.rect(-19, 0, 10, 10, stroke=0, fill=1); c.rect(9, 0, 10, 10, stroke=0, fill=1)
    c.restoreState()

def icon_sidewalk(c, cx, cy, s=1.0):
    c.saveState(); c.translate(cx, cy); c.scale(s, s)
    c.setFillColor(HexColor("#C9CED4"))
    p = c.beginPath(); p.moveTo(-30, -18); p.lineTo(-12, 20); p.lineTo(12, 20); p.lineTo(30, -18); p.close()
    c.drawPath(p, stroke=0, fill=1)
    c.setStrokeColor(GREY); c.setLineWidth(2)
    c.line(-23, -4, 23, -4); c.line(-17, 9, 17, 9)
    c.restoreState()

def icon_fence(c, cx, cy, s=1.0):
    c.saveState(); c.translate(cx, cy); c.scale(s, s)
    c.setFillColor(HexColor("#D9A05B"))
    for i in range(5):
        px = -28 + i * 14
        p = c.beginPath(); p.moveTo(px, -18); p.lineTo(px, 12); p.lineTo(px + 5, 20); p.lineTo(px + 10, 12); p.lineTo(px + 10, -18); p.close()
        c.drawPath(p, stroke=0, fill=1)
    c.setFillColor(BROWN); c.rect(-30, 2, 62, 5, stroke=0, fill=1); c.rect(-30, -12, 62, 5, stroke=0, fill=1)
    c.restoreState()

def page4(c):
    header(c, "Natural or Made by People?", "Sort each picture. Circle one answer.", "Page 4 of 5")
    c.setFillColor(PALE); c.setStrokeColor(BORDER); c.setLineWidth(1.2)
    c.roundRect(40, 556, 532, 58, 10, stroke=1, fill=1)
    wrap(c, "Natural means made by nature. Some things are made by people.",
         56, 592, 500, "Helvetica-Bold", 15.5, 21, TEAL_DARK, "center")
    wrap(c, "Circle Natural or Made by people for each picture.",
         56, 570, 500, "Helvetica", 14, 19, INK, "center")
    items = [("tree", icon_tree), ("slide", icon_slide), ("building", icon_building), ("puddle", icon_puddle),
             ("fence", icon_fence), ("clouds", icon_clouds), ("sidewalk", icon_sidewalk), ("rock", icon_rock)]
    # Answers: natural tree, puddle, clouds, rock. Made by people slide, building, fence, sidewalk.
    for i, (label, fn) in enumerate(items):
        col, row = i % 4, i // 4
        x = 40 + col * 136; ytop = 540 - row * 224
        c.setFillColor(white); c.setStrokeColor(BORDER); c.setLineWidth(1.4)
        c.roundRect(x, ytop - 208, 124, 208, 12, stroke=1, fill=1)
        fn(c, x + 62, ytop - 52, 1.45)
        c.setFillColor(INK); c.setFont('Helvetica-Bold', 16)
        c.drawCentredString(x + 62, ytop - 102, label)
        for j, choice in enumerate(["Natural", "Made by people"]):
            cy = ytop - 138 - j * 42
            c.setStrokeColor(TEAL); c.setLineWidth(1.4); c.setFillColor(white)
            c.roundRect(x + 10, cy - 15, 104, 32, 16, stroke=1, fill=1)
            c.setFillColor(INK); c.setFont('Helvetica-Bold', 12 if j else 13.5)
            c.drawCentredString(x + 62, cy - 4, choice)
    c.showPage()

# ---------------- Page 5 ----------------
def page5(c):
    header(c, "Show the Way", "Draw the route. Then tell the way.", "Page 5 of 5")
    prompt(c, "Draw your route: 1 classroom, 2 library, 3 playground.", 608)
    practice_map(c, 40, 342, 532, 232, label_size=14.5,
                 markers={'Classroom': 1, 'Library': 2, 'Playground': 3}, highlight_back_door=True)
    wrap(c, "Start at the classroom. Go to the library. Then tell how to get to the playground.",
         40, 318, 532, "Helvetica-Bold", 15.5, 21, INK, "center")
    wrap(c, "You may tell it out loud.",
         40, 278, 532, "Helvetica", 14, 19, MUTED, "center")
    # bridge panel
    c.setFillColor(CREAM); c.setStrokeColor(GOLD); c.setLineWidth(1.4)
    c.roundRect(40, 62, 532, 204, 12, stroke=1, fill=1)
    # tiny town map, only the school marked, other places blank
    tx, ty, tw, th = 64, 92, 176, 140
    c.setFillColor(HexColor("#EEF5F3")); c.setStrokeColor(NAVY); c.setLineWidth(2)
    c.roundRect(tx, ty, tw, th, 10, stroke=1, fill=1)
    c.setStrokeColor(HexColor("#C9CED4")); c.setLineWidth(9)
    c.line(tx + 8, ty + 52, tx + tw - 8, ty + 52)
    c.line(tx + 118, ty + 8, tx + 118, ty + th - 8)
    for bx, by, bw, bh in [(tx + 16, ty + 92, 40, 30), (tx + 132, ty + 92, 34, 30),
                           (tx + 16, ty + 12, 40, 28), (tx + 132, ty + 12, 34, 28)]:
        c.setFillColor(white); c.setStrokeColor(BORDER); c.setLineWidth(1.2)
        c.roundRect(bx, by, bw, bh, 5, stroke=1, fill=1)
    # school block marked
    sx, sy = tx + 66, ty + 88
    c.setFillColor(HexColor("#FDEBD0")); c.setStrokeColor(NAVY); c.setLineWidth(1.6)
    c.roundRect(sx, sy, 44, 34, 5, stroke=1, fill=1)
    c.setFillColor(RED); c.circle(sx + 22, sy + 22, 6, stroke=0, fill=1)
    c.setFillColor(NAVY); c.setFont('Helvetica-Bold', 10.5)
    c.drawCentredString(sx + 22, sy + 5, "school")
    wrap(c, "Our school is on a town map, too. What else might we find near it?",
         264, 216, 288, "Helvetica-Bold", 17, 24, INK, "left")
    wrap(c, "Tell your ideas out loud.",
         264, 132, 288, "Helvetica", 14.5, 20, MUTED, "left")
    c.showPage()

# ---------------- Parent Guide ----------------
def guide_heading(c, text, y):
    return wrap(c, text, 40, y, 532, "Helvetica-Bold", 17, 22, TEAL)

def guide(c):
    header(c, "Parent Guide", "Grade 1 Social Studies. Talk and map together.", "Page 1 of 2", fields=False)
    y = 604
    y = guide_heading(c, "Read the book first", y)
    y = wrap(c, "Read Maps and Our School: Looking from Above, Finding Our Way together first. "
                "Then do these five practice pages. The practice map is arranged in a new way, "
                "and the route is new too, so your child uses the ideas instead of copying the book.",
             40, y - 4, 532, "Helvetica", 14, 20)
    y -= 14
    y = guide_heading(c, "How to use this pack", y)
    y = wrap(c, "Talk through each page together. Reading the words aloud is fine. "
                "Oral responses are welcome on every page. Your child may say, tell, point, or draw "
                "instead of writing. Drawing and telling are the learning on Pages 1 and 5, "
                "and there is no single correct classroom layout or route.",
             40, y - 4, 532, "Helvetica", 14, 20)
    y -= 14
    y = guide_heading(c, "Map talk in plain words", y)
    for term, defn in [
        ("Map:", "a drawing of a place, as if looking down from above."),
        ("Symbol:", "a small picture that stands for a real thing."),
        ("Key:", "the part of a map that tells what each symbol means."),
        ("Region:", "one part of a place, with its own use."),
        ("Natural:", "made by nature, not by people."),
        ("Route:", "the way you go to get from one place to another."),
        ("Location words:", "near, next to, between, behind, in front of."),
    ]:
        c.setFont("Helvetica-Bold", 14); c.setFillColor(INK)
        c.drawString(56, y, term)
        y = wrap(c, defn, 176, y, 396, "Helvetica", 14, 19)
        y -= 5
    y -= 10
    c.setFillColor(CREAM); c.setStrokeColor(GOLD); c.setLineWidth(1.2)
    c.roundRect(40, y - 86, 532, 86, 10, stroke=1, fill=1)
    wrap(c, "Safety note: practice saying a home address at home only, with a trusted adult. "
            "A home address is never a worksheet item and is never written on these pages.",
         58, y - 28, 496, "Helvetica-Bold", 14, 20, INK, "center")
    c.showPage()

    header(c, "Parent Guide", "Answer key and page by page talk prompts", "Page 2 of 2", fields=False)
    y = 604
    y = guide_heading(c, "Answer key", y)
    rows = [
        ("Page 1. Our Classroom from Above",
         "Open page. The door and teacher desk are given. Your child draws any two more things "
         "(rug, bookshelf, table, or plant) and says where each one is. Accept any sensible layout."),
        ("Page 2. Places in Our School",
         "Library: read books. Gym: run and jump. Office: get help. Playground: play outside. "
         "Classroom: learn. Cafeteria: eat lunch. Ask your child to point to each place on the map."),
        ("Page 3. Between, Next To, and Behind",
         "1. Classroom, between the library and the gym. 2. Office, next to the cafeteria. "
         "3. Playground, behind the school. Accept any true sentence, said or written."),
        ("Page 4. Natural or Made by People?",
         "Natural: tree, puddle, clouds, rock. Made by people: slide, building, fence, sidewalk. "
         "Ask your child to say one of each and tell why."),
        ("Page 5. Show the Way",
         "Accept any route that visits the stops in order, 1 classroom, 2 library, 3 playground, "
         "and goes through the marked doorways. Worked example: out of the classroom to the hall, "
         "into the library, then out the library's back door to the playground behind the school."),
    ]
    for title, body in rows:
        y = wrap(c, title, 40, y - 2, 532, "Helvetica-Bold", 15, 20, TEAL_DARK)
        y = wrap(c, body, 40, y - 1, 532, "Helvetica", 13.5, 18.5)
        y -= 12
    y = guide_heading(c, "Walk and find", y)
    y = wrap(c, "Walk a familiar route together, at school or at home. Name what is next to what "
                "along the way. Then let your child draw a simple map of one room from above.",
             40, y - 4, 532, "Helvetica", 13.5, 18.5)
    y -= 12
    y = guide_heading(c, "Closing question", y)
    y = wrap(c, "Ask: Our school is on a town map, too. What else might we find near it? "
                "Accept any guesses. Say the next pack will show one town map.",
             40, y - 4, 532, "Helvetica", 13.5, 18.5)
    c.showPage()

def build():
    bundle = os.path.join(OUT, "maps-and-our-school-practice-review-v2.pdf")
    c = canvas.Canvas(bundle, pagesize=letter)
    c.setTitle("Maps and Our School - Grade 1 Practice (Review v2)")
    for fn in (page1, page2, page3, page4, page5):
        fn(c)
    c.save()
    # lossless per-page split from the bundle
    from pypdf import PdfReader, PdfWriter
    reader = PdfReader(bundle)
    names = ["p1-our-classroom-from-above", "p2-places-in-our-school",
             "p3-between-next-to-and-behind", "p4-natural-or-made-by-people", "p5-show-the-way"]
    for i, name in enumerate(names):
        wtr = PdfWriter(); wtr.add_page(reader.pages[i])
        with open(os.path.join(OUT, f"maps-and-our-school-practice-{name}-v2.pdf"), "wb") as f:
            wtr.write(f)
    gpath = os.path.join(OUT, "maps-and-our-school-parent-guide-review-v2.pdf")
    c = canvas.Canvas(gpath, pagesize=letter)
    c.setTitle("Parent Guide: Maps and Our School (Review v2)")
    guide(c); c.save()
    reader = PdfReader(gpath)
    for i in range(2):
        wtr = PdfWriter(); wtr.add_page(reader.pages[i])
        with open(os.path.join(OUT, f"maps-and-our-school-parent-guide-p{i+1}-v2.pdf"), "wb") as f:
            wtr.write(f)
    print("built", bundle)
    print("built", gpath)

if __name__ == "__main__":
    build()
