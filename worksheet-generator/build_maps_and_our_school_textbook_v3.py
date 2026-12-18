#!/usr/bin/env python3
"""Maps and Our School - Grade 1 Social Studies textbook, review v3.
Science teach-first format. No Think and Talk, no questions/exercises (user clarification 2026-12-16).
Vector diagrams for maps/symbols/keys/routes; watercolor scenes in illustrations/.
"""
import os, re
from reportlab.lib.pagesizes import letter
from reportlab.lib.colors import HexColor, white
from reportlab.pdfgen import canvas
from reportlab.lib.utils import ImageReader
from reportlab.pdfbase.pdfmetrics import stringWidth

BASE = os.path.dirname(os.path.abspath(__file__))
ILL = os.path.join(BASE, "illustrations")
OUT = os.path.join(BASE, "review-v3")
os.makedirs(OUT, exist_ok=True)
W, H = letter
NAVY = HexColor("#14365E"); INK = HexColor("#202A33"); TEAL = HexColor("#007C70")
GOLD = HexColor("#F4B63E"); LIGHT = HexColor("#EEF5F3"); GREY = HexColor("#6B7680")
RED = HexColor("#C0392B"); GREEN = HexColor("#4E9B47"); BLUE = HexColor("#3E7CB1")
CREAM = HexColor("#FFF6E3"); BROWN = HexColor("#8B5A2B"); PINK = HexColor("#E88CA0")

def img(name): return os.path.join(ILL, name)

def draw_image(c, path, x, y, w, h, radius=14):
    """Cover-crop image into rounded rect (y = bottom)."""
    from PIL import Image
    im = Image.open(path); iw, ih = im.size
    scale = max(w/iw, h/ih); dw, dh = iw*scale, ih*scale
    c.saveState()
    p = c.beginPath(); p.roundRect(x, y, w, h, radius); c.clipPath(p, stroke=0, fill=0)
    c.drawImage(ImageReader(path), x+(w-dw)/2, y+(h-dh)/2, dw, dh, mask='auto')
    c.restoreState()
    c.saveState(); c.setStrokeColor(HexColor("#D8E2DE")); c.setLineWidth(1.2)
    c.roundRect(x, y, w, h, radius, stroke=1, fill=0); c.restoreState()

def wrap_markup(text, font, size, maxw):
    """Wrap text with **bold** segments. Returns list of lines [(txt,bold),...]."""
    tokens = []
    for part in re.split(r'(\*\*.+?\*\*)', text):
        if not part: continue
        bold = part.startswith('**')
        txt = part[2:-2] if bold else part
        for word in txt.split(' '):
            if word: tokens.append((word, bold))
    lines, cur, curw = [], [], 0
    for word, bold in tokens:
        f = 'Helvetica-Bold' if bold else font
        ww = stringWidth(word, f, size)
        space = stringWidth(' ', font, size) if cur else 0
        if cur and curw + space + ww > maxw:
            lines.append(cur); cur, curw = [(word, bold)], ww
        else:
            cur.append((word, bold)); curw += space + ww
    if cur: lines.append(cur)
    return lines

def body(c, text, x, ytop, maxw=504, size=18, leading=27):
    y = ytop
    for line in wrap_markup(text, 'Helvetica', size, maxw):
        cx = x
        for i, (word, bold) in enumerate(line):
            f = 'Helvetica-Bold' if bold else 'Helvetica'
            c.setFont(f, size); c.setFillColor(INK)
            c.drawString(cx, y, word)
            cx += stringWidth(word, f, size)
            if i < len(line)-1 and line[i+1][0] not in '.,!?':
                cx += stringWidth(' ', 'Helvetica', size)
        y -= leading
    return y

def heading(c, text, y=726):
    c.setFillColor(NAVY); c.setFont('Helvetica-Bold', 30)
    c.drawString(54, y, text)
    c.setStrokeColor(GOLD); c.setLineWidth(4); c.line(54, y-14, 150, y-14)

FOOTER_TEXT = "Learning Made Simple | simplelearningresources.com"
FOOTER_DOMAIN = "simplelearningresources.com"
FOOTER_URL = "https://simplelearningresources.com"

def footer(c, n):
    c.setFillColor(GREY); c.setFont('Helvetica', 10)
    c.drawString(54, 36, FOOTER_TEXT)
    prefix_w = stringWidth("Learning Made Simple | ", 'Helvetica', 10)
    domain_w = stringWidth(FOOTER_DOMAIN, 'Helvetica', 10)
    c.linkURL(FOOTER_URL, (54 + prefix_w, 33, 54 + prefix_w + domain_w, 48), relative=0)
    c.drawRightString(558, 36, str(n))

def label_chip(c, text, cx, y, fill=NAVY):
    c.setFont('Helvetica-Bold', 14)
    w = stringWidth(text, 'Helvetica-Bold', 14) + 26
    c.setFillColor(fill); c.roundRect(cx-w/2, y-11, w, 26, 13, stroke=0, fill=1)
    c.setFillColor(white); c.drawCentredString(cx, y-3, text)

# ---------- vector symbol icons ----------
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

def icon_bench(c, cx, cy, s=1.0):
    c.saveState(); c.translate(cx, cy); c.scale(s, s)
    c.setFillColor(BROWN)
    c.roundRect(-19, 4, 38, 6, 2, stroke=0, fill=1)
    c.roundRect(-19, -4, 38, 6, 2, stroke=0, fill=1)
    c.rect(-15, -14, 5, 10, stroke=0, fill=1); c.rect(10, -14, 5, 10, stroke=0, fill=1)
    c.restoreState()

ICONS = {'Classroom': icon_desk, 'Office': icon_bell, 'Library': icon_book,
         'Gym': icon_ball, 'Cafeteria': icon_tray, 'Playground': icon_slide}
ROOM_FILL = {'Classroom': HexColor("#FDEBD0"), 'Office': HexColor("#E8DEF5"),
             'Library': HexColor("#DCEBF7"), 'Gym': HexColor("#FDE3D3"),
             'Cafeteria': HexColor("#FBE3E8"), 'Playground': HexColor("#DFF0DA")}

def school_map(c, x, y, w, h, route=False, key=False, label_size=15, route_labels=True):
    """Textbook arrangement: top Classroom|Office|Library, hall, bottom Gym|Cafeteria|Playground.
    (x,y) bottom-left. Returns dict of room centers."""
    hall_h = h * 0.16; room_h = (h - hall_h) / 2; room_w = w / 3
    top = [('Classroom', 0), ('Office', 1), ('Library', 2)]
    bot = [('Gym', 0), ('Cafeteria', 1), ('Playground', 2)]
    centers = {}
    # hall
    c.setFillColor(HexColor("#F2EFE6")); c.setStrokeColor(NAVY); c.setLineWidth(2.5)
    c.rect(x, y+room_h, w, hall_h, stroke=1, fill=1)
    c.setFillColor(GREY); c.setFont('Helvetica-Bold', 11)
    c.drawCentredString(x+w/2, y+room_h+hall_h/2-4, "H A L L")
    for name, col in top + bot:
        rx = x + col*room_w
        ry = y+room_h+hall_h if (name, col) in top else y
        c.setFillColor(ROOM_FILL[name]); c.setStrokeColor(NAVY); c.setLineWidth(2.5)
        c.rect(rx, ry, room_w, room_h, stroke=1, fill=1)
        cx, cy = rx+room_w/2, ry+room_h/2
        centers[name] = (cx, cy)
        ICONS[name](c, cx, cy+14, 1.05)
        c.setFillColor(NAVY); c.setFont('Helvetica-Bold', label_size)
        c.drawCentredString(cx, cy-30, name)
        # door gap marker on hall side
        c.setFillColor(white)
        dy = ry if (name, col) in top else ry+room_h
        c.rect(cx-13, dy-3, 26, 6, stroke=0, fill=1)
        c.setStrokeColor(BROWN); c.setLineWidth(3); c.line(cx-13, dy, cx+13, dy)
    if route:
        sx, sy = centers['Classroom']; ex, ey = centers['Playground']
        hall_y = y + room_h + hall_h/2
        pts = [(sx, sy-38), (sx, hall_y), (centers['Library'][0], hall_y),
               (centers['Library'][0], y+room_h+6), (ex, y+room_h+6), (ex, ey+40)]
        # simplify: classroom -> hall -> right past office, next to library -> down to playground
        pts = [(sx, sy-40), (sx, hall_y), (ex, hall_y), (ex, ey+42)]
        c.saveState()
        c.setStrokeColor(RED); c.setLineWidth(5); c.setDash(1, 11); c.setLineCap(1)
        p = c.beginPath(); p.moveTo(*pts[0])
        for pt in pts[1:]: p.lineTo(*pt)
        c.drawPath(p, stroke=1, fill=0)
        c.setDash()
        # directional arrows along hall and down
        def arrow(ax, ay, ang):
            c.saveState(); c.translate(ax, ay); c.rotate(ang)
            c.setFillColor(RED)
            p = c.beginPath(); p.moveTo(13, 0); p.lineTo(-9, 8); p.lineTo(-4, 0); p.lineTo(-9, -8); p.close()
            c.drawPath(p, stroke=0, fill=1); c.restoreState()
        arrow(x+w*0.42, hall_y, 0); arrow(x+w*0.72, hall_y, 0); arrow(ex, y+room_h-14, -90)
        # start star + label
        def star(cx, cy, r, fill):
            import math
            p = c.beginPath()
            for i in range(10):
                ang = math.pi/2 + i*math.pi/5; rr = r if i % 2 == 0 else r*0.45
                px, py = cx+rr*math.cos(ang), cy+rr*math.sin(ang)
                p.moveTo(px, py) if i == 0 else p.lineTo(px, py)
            p.close(); c.setFillColor(fill); c.setStrokeColor(white); c.setLineWidth(1.5)
            c.drawPath(p, stroke=1, fill=1)
        star(sx, sy-40, 15, GOLD); star(ex, ey+42, 15, TEAL)
        if route_labels:
            c.setFont('Helvetica-Bold', 13)
            c.setFillColor(HexColor("#8A5A00")); c.drawString(sx+20, sy-46, "START")
            c.setFillColor(TEAL); c.drawRightString(ex-20, ey+36, "FINISH")
        c.restoreState()
    if key:
        kx, ky, kw = x, y-118, w
        c.setFillColor(white); c.setStrokeColor(NAVY); c.setLineWidth(2)
        c.roundRect(kx, ky, kw, 104, 12, stroke=1, fill=1)
        c.setFillColor(NAVY); c.setFont('Helvetica-Bold', 15)
        c.drawString(kx+16, ky+80, "Key")
        names = ['Classroom', 'Office', 'Library', 'Gym', 'Cafeteria', 'Playground']
        for i, name in enumerate(names):
            col, row = i % 3, i // 3
            ex = kx + 24 + col*(kw/3); ey = ky + 52 - row*34
            ICONS[name](c, ex+14, ey, 0.62)
            c.setFillColor(INK); c.setFont('Helvetica', 13.5)
            c.drawString(ex+36, ey-5, name)
    return centers

def classroom_panels(c, x, y, w, h):
    """Page 3: side view | above view of same corner. (x,y) bottom-left."""
    pw = (w-24)/2
    for i, title in enumerate(["From the side", "From above"]):
        px = x + i*(pw+24)
        c.setFillColor(HexColor("#FBF7EE")); c.setStrokeColor(NAVY); c.setLineWidth(2.5)
        c.roundRect(px, y, pw, h, 14, stroke=1, fill=1)
        label_chip(c, title, px+pw/2, y+h-30)
    # side view
    px = x
    c.setFillColor(HexColor("#EAD9BE")); c.rect(px+14, y+16, pw-28, 34, stroke=0, fill=1)  # floor
    # window
    c.setFillColor(HexColor("#BFE0F2")); c.setStrokeColor(NAVY); c.setLineWidth(2)
    c.rect(px+pw-92, y+h-170, 66, 84, stroke=1, fill=1)
    c.line(px+pw-59, y+h-170, px+pw-59, y+h-86); c.line(px+pw-92, y+h-128, px+pw-26, y+h-128)
    # bookshelf
    c.setFillColor(BROWN); c.roundRect(px+22, y+50, 74, 150, 4, stroke=0, fill=1)
    for r in range(3):
        for b in range(4):
            c.setFillColor([RED, BLUE, GOLD, GREEN][(r+b) % 4])
            c.rect(px+30+b*16, y+66+r*46, 12, 34, stroke=0, fill=1)
    # rug
    c.setFillColor(PINK); c.ellipse(px+96, y+22, px+pw-30, y+62, stroke=0, fill=1)
    c.setStrokeColor(white); c.setLineWidth(3); c.ellipse(px+112, y+30, px+pw-46, y+54, stroke=1, fill=0)
    # plant
    c.setFillColor(HexColor("#C96F4A")); p = c.beginPath()
    p.moveTo(px+pw-66, y+50); p.lineTo(px+pw-34, y+50); p.lineTo(px+pw-40, y+84); p.lineTo(px+pw-60, y+84); p.close()
    c.drawPath(p, stroke=0, fill=1)
    c.setFillColor(GREEN)
    for dx, dy, r in [(-14, 26, 13), (0, 40, 15), (14, 26, 13)]:
        c.circle(px+pw-50+dx, y+84+dy, r, stroke=0, fill=1)
    # above view
    px = x + pw + 24
    c.setFillColor(HexColor("#F3E9D2")); c.roundRect(px+16, y+16, pw-32, h-84, 8, stroke=0, fill=1)
    # window line on right wall
    c.setStrokeColor(BLUE); c.setLineWidth(9); c.line(px+pw-24, y+h-190, px+pw-24, y+h-104)
    # bookshelf strip top-left
    c.setFillColor(BROWN); c.roundRect(px+26, y+h-104, 92, 26, 4, stroke=0, fill=1)
    for b in range(5):
        c.setFillColor([RED, BLUE, GOLD, GREEN, PINK][b])
        c.rect(px+32+b*17, y+h-99, 13, 16, stroke=0, fill=1)
    # rug rectangle
    c.setFillColor(PINK); c.roundRect(px+34, y+34, 128, 92, 10, stroke=0, fill=1)
    c.setStrokeColor(white); c.setLineWidth(3); c.roundRect(px+48, y+48, 100, 64, 8, stroke=1, fill=0)
    # plant circle
    c.setFillColor(GREEN); c.circle(px+pw-58, y+66, 24, stroke=0, fill=1)
    c.setFillColor(HexColor("#C96F4A")); c.circle(px+pw-58, y+66, 10, stroke=0, fill=1)
    # labels with leader dots
    c.setFillColor(NAVY); c.setFont('Helvetica-Bold', 13)
    c.drawCentredString(x+59, y+214, "bookshelf")
    c.drawCentredString(x+pw-59, y+h-196, "window")
    c.drawCentredString(x+pw+24+98, y+140, "rug")
    c.drawCentredString(x+pw+24+72, y+h-122, "bookshelf")
    c.drawCentredString(x+pw+24+pw-58, y+28, "plant")

def playground_symbol_map(c, x, y, w, h):
    """Page 4: simple playground map + key."""
    mw = w * 0.62
    c.setFillColor(HexColor("#DFF0DA")); c.setStrokeColor(NAVY); c.setLineWidth(2.5)
    c.roundRect(x, y, mw, h, 16, stroke=1, fill=1)
    icon_tree(c, x+70, y+h-80, 1.7); icon_tree(c, x+mw-64, y+74, 1.4)
    icon_slide(c, x+mw/2+30, y+h/2+10, 2.0)
    icon_bench(c, x+84, y+70, 1.6)
    c.setFillColor(NAVY); c.setFont('Helvetica-Bold', 14)
    c.drawCentredString(x+mw/2, y+h-30, "Playground map")
    kx = x + mw + 22; kw = w - mw - 22
    c.setFillColor(white); c.setStrokeColor(NAVY); c.setLineWidth(2)
    c.roundRect(kx, y+h-212, kw, 212, 14, stroke=1, fill=1)
    c.setFillColor(NAVY); c.setFont('Helvetica-Bold', 17)
    c.drawString(kx+18, y+h-40, "Key")
    for i, (name, fn) in enumerate([("tree", icon_tree), ("slide", icon_slide), ("bench", icon_bench)]):
        ey = y+h-82-i*52
        fn(c, kx+36, ey, 1.0)
        c.setFillColor(INK); c.setFont('Helvetica', 16)
        c.drawString(kx+68, ey-6, name)

def location_diagram(c, x, y, w, h):
    """Page 7 above-view classroom with location relations as written."""
    c.setFillColor(HexColor("#F3E9D2")); c.setStrokeColor(NAVY); c.setLineWidth(3)
    c.roundRect(x, y, w, h, 16, stroke=1, fill=1)
    # bookshelf top-left, rug below it (next to), books near rug
    c.setFillColor(BROWN); c.roundRect(x+30, y+h-66, 150, 36, 5, stroke=0, fill=1)
    for b in range(7):
        c.setFillColor([RED, BLUE, GOLD, GREEN, PINK, BLUE, RED][b])
        c.rect(x+38+b*20, y+h-59, 15, 22, stroke=0, fill=1)
    c.setFillColor(PINK); c.roundRect(x+30, y+h-196, 150, 104, 12, stroke=0, fill=1)
    c.setStrokeColor(white); c.setLineWidth(3); c.roundRect(x+46, y+h-180, 118, 72, 9, stroke=1, fill=0)
    icon_book(c, x+202, y+h-150, 1.05)
    # door left wall lower, window right wall lower, table between, chair behind (above) table
    c.setStrokeColor(BROWN); c.setLineWidth(10); c.line(x+4, y+92, x+4, y+168)
    c.setStrokeColor(BLUE); c.setLineWidth(10); c.line(x+w-4, y+92, x+w-4, y+168)
    # plant in front of window
    c.setFillColor(GREEN); c.circle(x+w-52, y+130, 26, stroke=0, fill=1)
    c.setFillColor(HexColor("#C96F4A")); c.circle(x+w-52, y+130, 11, stroke=0, fill=1)
    # table center lower
    c.setFillColor(HexColor("#F2C894")); c.setStrokeColor(BROWN); c.setLineWidth(2.5)
    c.roundRect(x+w/2-86, y+84, 172, 92, 12, stroke=1, fill=1)
    # chair behind table (far side)
    c.setFillColor(BLUE); c.roundRect(x+w/2-30, y+190, 60, 34, 8, stroke=0, fill=1)
    c.setFillColor(HexColor("#2E5F86")); c.roundRect(x+w/2-30, y+216, 60, 12, 5, stroke=0, fill=1)
    # labels
    c.setFillColor(NAVY); c.setFont('Helvetica-Bold', 14)
    c.drawCentredString(x+105, y+h-88, "bookshelf")
    c.drawCentredString(x+105, y+h-152, "rug")
    c.drawCentredString(x+196, y+h-184, "books")
    c.saveState(); c.translate(x+26, y+130); c.rotate(90); c.drawCentredString(0, 0, "door"); c.restoreState()
    c.saveState(); c.translate(x+w-26, y+214); c.rotate(-90); c.drawCentredString(0, 0, "window"); c.restoreState()
    c.drawCentredString(x+w-52, y+84, "plant")
    c.drawCentredString(x+w/2, y+58, "table")
    c.drawCentredString(x+w/2, y+238, "chair")
    # Stand here marker at bottom center, aligned with table/chair axis:
    # viewer stands at bottom, so chair beyond table is behind it.
    mx = x + w/2
    c.setFillColor(TEAL)
    c.ellipse(mx-16, y+12, mx-4, y+30, stroke=0, fill=1)   # left footprint
    c.ellipse(mx+4, y+12, mx+16, y+30, stroke=0, fill=1)   # right footprint
    c.setStrokeColor(TEAL); c.setLineWidth(4); c.setLineCap(1)
    c.line(mx, y+34, mx, y+48)
    pth = c.beginPath(); pth.moveTo(mx, y+58); pth.lineTo(mx-8, y+44); pth.lineTo(mx+8, y+44); pth.close()
    c.setFillColor(TEAL); c.drawPath(pth, stroke=0, fill=1)
    c.setFillColor(NAVY); c.setFont('Helvetica-Bold', 14)
    c.drawString(mx+24, y+16, "Stand here")

PAGES = []

def page_cover(c):
    c.setFillColor(NAVY); c.setFont('Helvetica-Bold', 44)
    c.drawCentredString(W/2, 700, "Maps and Our School")
    c.setFillColor(TEAL); c.setFont('Helvetica-Bold', 23)
    c.drawCentredString(W/2, 662, "Looking from Above, Finding Our Way")
    draw_image(c, img("maps-cover-school.jpg"), 54, 210, 504, 400)
    c.setFillColor(GREY); c.setFont('Helvetica-Bold', 16)
    c.drawCentredString(W/2, 160, "Grade 1 Social Studies")
    c.setStrokeColor(GOLD); c.setLineWidth(4); c.line(216, 140, 396, 140)
    footer(c, 1)

def std_page(c, n, title, text, draw_fn):
    heading(c, title)
    y = body(c, text, 54, 682)
    draw_fn(c, y)
    footer(c, n)

def build():
    path = os.path.join(OUT, "maps-and-our-school-textbook-review-v3.pdf")
    c = canvas.Canvas(path, pagesize=letter)
    c.setTitle("Maps and Our School - Grade 1 Social Studies Textbook (Review v3)")

    page_cover(c); c.showPage()

    # P2 What Is a Map?
    heading(c, "What Is a Map?")
    body(c, "A **map** is a drawing of a place. A map shows the place from above. The real school is big. The map of the school is small. A map helps us find places.", 54, 682)
    draw_image(c, img("maps-cover-school.jpg"), 54, 330, 504, 218)
    label_chip(c, "The real school", 306, 566)
    school_map(c, 104, 84, 404, 196, label_size=12.5)
    label_chip(c, "A map of the school", 306, 302, fill=TEAL)
    footer(c, 2); c.showPage()

    # P3 Looking from Above
    heading(c, "Looking from Above")
    body(c, "Here is a classroom. We see it from the side. Now we look from **above**. Above means looking down. From above, we see the tops of things. We can see where each thing is. This is how a map looks.", 54, 682)
    classroom_panels(c, 54, 120, 504, 380)
    footer(c, 3); c.showPage()

    # P4 Symbols and a Key
    heading(c, "Symbols and a Key")
    body(c, "Maps use **symbols**. A symbol is a small picture. It stands for a real thing. A tree symbol means a real tree. A **key** tells what each symbol means. Look at the key. Then look at the map.", 54, 682)
    playground_symbol_map(c, 54, 150, 504, 330)
    footer(c, 4); c.showPage()

    # P5 Regions learn/eat
    heading(c, "Places Where We Learn and Eat")
    body(c, "Our school has many parts. Each part is a **region**. A region is one part of a place. We learn in the classroom. We read books in the library. We eat lunch in the cafeteria. Walls and doors show where each region ends.", 54, 682)
    for i, (name, fn) in enumerate([("Classroom", "maps-classroom.jpg"), ("Library", "maps-library.jpg"), ("Cafeteria", "maps-cafeteria.jpg")]):
        yy = 402 - i*148
        draw_image(c, img(fn), 54, yy, 330, 132)
        label_chip(c, name, 472, yy+66)
    footer(c, 5); c.showPage()

    # P6 Regions play/help
    heading(c, "Places Where We Play and Get Help")
    body(c, "We run and jump in the gym. We play outside on the playground. The office is where we get help. Each region has its own use. Together, the regions make our school.", 54, 682)
    for i, (name, fn) in enumerate([("Gym", "maps-gym.jpg"), ("Playground", "maps-playground.jpg"), ("Office", "maps-office.jpg")]):
        yy = 402 - i*148
        draw_image(c, img(fn), 54, yy, 330, 132)
        label_chip(c, name, 472, yy+66)
    footer(c, 6); c.showPage()

    # P7 Where Is It?
    heading(c, "Where Is It?")
    body(c, "Maps help us say where things are. The rug is **next to** the bookshelf. The table is **between** the door and the window. The chair is **behind** the table. The plant is **in front of** the window. The books are **near** the rug.", 54, 682)
    location_diagram(c, 54, 92, 504, 400)
    footer(c, 7); c.showPage()

    # P8 Natural or Made by People
    heading(c, "Natural or Made by People?")
    body(c, "Some things are **natural**. Natural means made by nature. The sun is natural. Flowers and dirt are natural too. Some things are made by people. A bench is made by people. A swing and a path are made by people too.", 54, 682)
    draw_image(c, img("maps-schoolyard-natural.jpg"), 54, 196, 504, 318)
    label_chip(c, "Natural: sun, flowers, dirt", 188, 150, fill=GREEN)
    label_chip(c, "Made by people: bench, swing, path", 424, 150, fill=HexColor("#8B5A2B"))
    footer(c, 8); c.showPage()

    # P9 Reading Our School Map
    heading(c, "Reading Our School Map")
    body(c, "Here is a map of our school. The key tells what each symbol means. Find the library. Find the gym. The office is next to the classroom. The cafeteria is near the gym. Now we can use the map.", 54, 682)
    school_map(c, 54, 238, 504, 280, key=True)
    footer(c, 9); c.showPage()

    # P10 Follow the Route
    heading(c, "Follow the Route")
    body(c, "A **route** is the way we go. Watch the route on the map. We start at the classroom. We walk past the office. We go next to the library. We stop at the playground. The dotted line shows our route.", 54, 682)
    school_map(c, 54, 130, 504, 380, route=True)
    footer(c, 10); c.showPage()

    # P11 Tell the Way
    heading(c, "Tell the Way")
    body(c, "We can tell the way with words. Start at the classroom. Walk past the office. The library is next to the hall. The playground is at the end of the hall. Now we are there. Telling the way helps a friend find it too.", 54, 682)
    draw_image(c, img("maps-hallway-route.jpg"), 54, 300, 504, 226)
    school_map(c, 104, 66, 404, 204, route=True, label_size=11.5, route_labels=False)
    footer(c, 11); c.showPage()

    # P12 Now You Know
    heading(c, "Now You Know")
    body(c, "A map shows a place from above. Symbols stand for real things. A key tells what symbols mean. Our school has regions for learning, eating, playing, and help. We can say where things are. Some things are natural. Some are made by people. A route shows the way. Now you are ready to practice.", 54, 682)
    draw_image(c, img("maps-cover-school.jpg"), 54, 120, 504, 300)
    footer(c, 12); c.showPage()

    c.save()
    print(path)

if __name__ == "__main__":
    build()
