#!/usr/bin/env python3
"""Maps Around Our Town - practice (5 pp) + Parent Guide (2 pp), review v3.
Routes/arrows as approved in v2. Fixes vs v2: Page 3 START beside cafe start
star with CAFÉ label moved clear of star; Page 4 PARK label below dotted
route, sentence frame adds final straight leg, straight-card-twice note;
guide answer straight, right, left, straight. Other pages byte-identical v2.
Master vector town map in town_map.py; routes verified in master-map-route-verification.md.
Footer on every page: Learning Made Simple | simplelearningresources.com (clickable domain).
"""
import os, re, shutil
from pathlib import Path
from PIL import Image
from reportlab.lib.pagesizes import letter
from reportlab.lib.colors import HexColor, white
from reportlab.pdfgen import canvas
from reportlab.lib.utils import ImageReader
from reportlab.pdfbase.pdfmetrics import stringWidth
from town_map import draw_map, draw_key, ROUTES, ICONS, _star, _arrow, NAVY, INK, TEAL, GOLD, GREY, RED, GREEN, BLUE, BROWN, PINK

BASE = Path(__file__).parent
ILL = BASE / "illustrations"
OUT = BASE / "review-practice-v3"
V2 = BASE / "review-practice-v2"
OUT.mkdir(parents=True, exist_ok=True)
W, H = letter
TEAL_DARK = HexColor("#005F57"); MUTED = HexColor("#55606C")
BORDER = HexColor("#B9D7D2"); PALE = HexColor("#F2FAF8"); CREAM = HexColor("#FFF8EA")

FOOTER = "Learning Made Simple | simplelearningresources.com"

def footer(c, n=None, total=None):
    c.setFillColor(MUTED); c.setFont("Helvetica", 10.5)
    c.drawString(54, 34, FOOTER)
    # clickable domain
    x0 = 54 + stringWidth("Learning Made Simple | ", "Helvetica", 10.5)
    x1 = 54 + stringWidth(FOOTER, "Helvetica", 10.5)
    c.linkURL("https://simplelearningresources.com", (x0, 30, x1, 46), relative=0)
    if n:
        c.drawRightString(W-54, 34, f"Page {n} of {total}" if total else str(n))

def draw_image(c, path, x, y, w, h, radius=14):
    im = Image.open(path); iw, ih = im.size
    scale = max(w/iw, h/ih); dw, dh = iw*scale, ih*scale
    c.saveState()
    p = c.beginPath(); p.roundRect(x, y, w, h, radius); c.clipPath(p, stroke=0, fill=0)
    c.drawImage(ImageReader(str(path)), x+(w-dw)/2, y+(h-dh)/2, dw, dh, mask='auto')
    c.restoreState()
    c.saveState(); c.setStrokeColor(HexColor("#D8E2DE")); c.setLineWidth(1.2)
    c.roundRect(x, y, w, h, radius, stroke=1, fill=0); c.restoreState()

def wrap_markup(text, font, size, maxw):
    tokens = []
    for part in re.split(r'(\*\*.+?\*\*)', text):
        if not part: continue
        bold = part.startswith('**')
        txt = part[2:-2] if bold else part
        for word in txt.split(' '):
            if not word: continue
            if word[0] in '.,!?' and tokens:
                pw, pb = tokens[-1]; tokens[-1] = (pw + word, pb)
            else:
                tokens.append((word, bold))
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

def body(c, text, x=54, ytop=682, maxw=504, size=18, leading=27):
    y = ytop
    for line in wrap_markup(text, 'Helvetica', size, maxw):
        cx = x
        for i, (word, bold) in enumerate(line):
            f = 'Helvetica-Bold' if bold else 'Helvetica'
            c.setFont(f, size); c.setFillColor(INK)
            c.drawString(cx, y, word)
            cx += stringWidth(word, f, size)
            if i < len(line)-1:
                cx += stringWidth(' ', 'Helvetica', size)
        y -= leading
    return y

def heading(c, text, y=726):
    size = 30
    while stringWidth(text, 'Helvetica-Bold', size) > 504 and size > 20:
        size -= 1
    c.setFillColor(NAVY); c.setFont('Helvetica-Bold', size)
    c.drawString(54, y, text)
    c.setStrokeColor(GOLD); c.setLineWidth(4); c.line(54, y-14, 150, y-14)

def wrap_plain(c, text, x, y, width, font="Helvetica", size=14, leading=20, color=INK, align="left"):
    c.setFont(font, size); c.setFillColor(color)
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if stringWidth(t, font, size) <= width: cur = t
        else: lines.append(cur); cur = w
    if cur: lines.append(cur)
    for ln in lines:
        if align == "center": c.drawCentredString(x + width/2, y, ln)
        else: c.drawString(x, y, ln)
        y -= leading
    return y

# ---------------- storybook ----------------
def story_page(c, n, title, text, draw_fn):
    heading(c, title)
    y = body(c, text)
    draw_fn(c, y)
    footer(c, n, 12)
    c.showPage()

def build_storybook():
    path = OUT / "maps-around-our-town-storybook-review-v1.pdf"
    c = canvas.Canvas(str(path), pagesize=letter)
    c.setTitle("Maps Around Our Town - Nina Shows Theo the Way (Review v1)")
    # cover: footer brand line is the only brand line, not duplicated
    c.setFillColor(NAVY); c.setFont('Helvetica-Bold', 43)
    c.drawCentredString(W/2, 702, "Maps Around Our Town")
    c.setFillColor(TEAL); c.setFont('Helvetica-Bold', 24)
    c.drawCentredString(W/2, 664, "Nina Shows Theo the Way")
    draw_image(c, ILL/"town-cover.jpg", 54, 216, 504, 396)
    c.setFillColor(GREY); c.setFont('Helvetica-Bold', 16)
    c.drawCentredString(W/2, 166, "Grade 1 Social Studies")
    c.setStrokeColor(GOLD); c.setLineWidth(4); c.line(216, 146, 396, 146)
    footer(c, 1, 12); c.showPage()

    story_page(c, 2, "Theo Comes to Visit",
        "Theo is visiting Nina. Theo does not know Nina's **town**. A town is a place where people live. Nina has a map of the town. Our school is on the map. The library, the park, and the café are near it. A grown-up will walk with them.",
        lambda c, y: draw_image(c, ILL/"town-visit.jpg", 54, 96, 504, 372))
    story_page(c, 3, "The Town from Above",
        "Nina opens the map. The map shows the town from above. The dark lines are streets. The light paths are **sidewalks**. A sidewalk is made for walking. Here is the school. Here is the library, the park, and the café.",
        lambda c, y: (draw_map(c, 54, 258, 504, 292), draw_key(c, 54, 56, 250)))
    story_page(c, 4, "Reading the Key",
        "The **key** tells what each **symbol** means. Look at the key first. A book symbol means the library. Now find the book on the map. There it is. The key helps us read the map.",
        lambda c, y: (draw_map(c, 54, 258, 504, 292, highlight="library"),
                      draw_key(c, 176, 56, 260, highlight="library")))
    story_page(c, 5, "Finding the Four Places",
        "Theo points to the school. The school is **next to** the bus stop. The library is **near** the big tree. The fountain is in the park. The café is near the empty lot. Now Theo can find every place.",
        lambda c, y: (draw_map(c, 54, 258, 504, 292), draw_key(c, 54, 56, 250)))
    story_page(c, 6, "Planning the First Walk",
        "First, the library. Nina shows the **route** on the map. A route is the way we go. We walk **straight** on the sidewalk. Straight means we do not turn. At the **corner**, we cross Oak Street at the **crosswalk**. Then we walk straight to the library.",
        lambda c, y: draw_map(c, 54, 110, 504, 400, route=ROUTES["story_school_library"]))
    story_page(c, 7, "Walking to the Library",
        "They walk on the sidewalk. They walk past the bus stop. They walk past the big tree. The big tree is a **landmark**. A landmark helps us know where we are. There is the library.",
        lambda c, y: (draw_image(c, ILL/"town-walk-library.jpg", 54, 300, 504, 226),
                      draw_map(c, 104, 66, 404, 210, route=ROUTES["story_school_library"], label_size=11)))
    def p8_draw(c, y):
        draw_map(c, 54, 210, 504, 320, route=ROUTES["story_library_park"])
        # left / right hand cue
        for i, (word, col) in enumerate([("left", TEAL), ("right", RED)]):
            cx = 186 + i*240
            c.setFillColor(HexColor("#FBE3D3")); c.setStrokeColor(BROWN); c.setLineWidth(1.6)
            c.roundRect(cx-34, 92, 68, 76, 16, stroke=1, fill=1)
            for f in range(4):
                fx = cx-24+f*16
                c.setFillColor(HexColor("#FBE3D3"))
                c.roundRect(fx, 150, 12, 34-(abs(f-1.5)*5), 6, stroke=1, fill=1)
            thumb_x = cx+34 if word == "left" else cx-46
            c.roundRect(thumb_x, 112, 12, 30, 6, stroke=1, fill=1)
            c.setFillColor(col); c.setFont('Helvetica-Bold', 19)
            c.drawCentredString(cx, 66, word)
    story_page(c, 8, "Turning at the Corner",
        "Next, the park. First we walk straight. Then we **turn left** at the corner. Turn means we change the way we go. Left is this side. Then we cross Pine Street at the crosswalk. We walk straight to the park.",
        p8_draw)
    story_page(c, 9, "In the Park",
        "In the park, they read the book. Then they play on the slide. Theo looks at the map. The café is near the park. It is across Oak Street. Time for a snack.",
        lambda c, y: draw_image(c, ILL/"town-park.jpg", 54, 96, 504, 400))
    story_page(c, 10, "The Last Walk, to the Café",
        "Theo tells the way. First we walk straight. Then we **turn right** at the corner. Right is the other side. Then we cross Oak Street at the crosswalk. We walk straight to the café. Nina looks at the map. Theo is right.",
        lambda c, y: draw_map(c, 54, 110, 504, 386, route=ROUTES["story_park_cafe"]))
    story_page(c, 11, "Snack at the Café",
        "They have a snack at the café. Theo traces the way on the map. School, library, park, café. Next to the café is an empty lot. Something new could go there one day.",
        lambda c, y: draw_image(c, ILL/"town-cafe.jpg", 54, 96, 504, 400))
    story_page(c, 12, "Now Theo Knows the Way",
        "Theo can read the key. He can find the library, the park, the café, and the school. He can trace a route on the sidewalk. He can tell the turns: straight, left, and right. Now it is your turn to practice.",
        lambda c, y: draw_image(c, ILL/"town-home.jpg", 54, 96, 504, 372))
    c.save()
    return path

# ---------------- practice ----------------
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

def header(pdf, focus, subtitle, page_no=None, fields=True):
    pdf.setFillColor(TEAL); pdf.rect(0, H-14, W, 14, fill=1, stroke=0)
    draw_logo(pdf, 40, H-86)
    pdf.setStrokeColor(TEAL_DARK); pdf.setLineWidth(1)
    pdf.line(210, H-46, 210, H-106)
    pdf.setFillColor(TEAL); pdf.setFont("Helvetica-Bold", 19)
    pdf.drawString(229, H-58, "Maps Around Our Town")
    size = 27
    while stringWidth(focus, "Helvetica-Bold", size) > W-40-229 and size > 18:
        size -= 1
    pdf.setFont("Helvetica-Bold", size)
    pdf.drawString(229, H-90, focus)
    pdf.setFillColor(INK)
    s2 = 12
    while stringWidth(subtitle, "Helvetica", s2) > W-40-229 and s2 > 9:
        s2 -= 0.5
    pdf.setFont("Helvetica", s2)
    pdf.drawString(229, H-110, subtitle)
    pdf.setStrokeColor(TEAL); pdf.setLineWidth(1.6); pdf.line(40, H-126, W-40, H-126)
    if fields:
        pdf.setFillColor(MUTED); pdf.setFont("Helvetica", 11)
        pdf.drawString(40, H-148, "Name:")
        pdf.setStrokeColor(BORDER); pdf.setLineWidth(1); pdf.line(82, H-150, 300, H-150)
        pdf.drawString(330, H-148, "Date:")
        pdf.line(368, H-150, W-40, H-150)
    if page_no:
        footer(pdf, page_no, 5)

def teach_box(pdf, y_top, text, h=52):
    pdf.setFillColor(PALE); pdf.setStrokeColor(BORDER); pdf.setLineWidth(1.2)
    pdf.roundRect(40, y_top-h, 532, h, 10, fill=1, stroke=1)
    wrap_plain(pdf, text, 56, y_top-24, 500, "Helvetica-Bold", 14.5, 20, TEAL_DARK, "center")
    return y_top-h

def _place_scene(pdf, name, cx, cy):
    """Small place picture (not the map symbol) for Practice Page 1 cards."""
    if name == "school":
        pdf.setFillColor(HexColor("#D98E6A")); pdf.setStrokeColor(BROWN); pdf.setLineWidth(1.6)
        pdf.roundRect(cx-34, cy-24, 68, 40, 3, stroke=1, fill=1)
        pdf.setFillColor(HexColor("#A8542F")); p = pdf.beginPath()
        p.moveTo(cx-38, cy+16); p.lineTo(cx, cy+32); p.lineTo(cx+38, cy+16); p.close()
        pdf.drawPath(p, stroke=0, fill=1)
        pdf.setFillColor(white); pdf.circle(cx, cy+6, 8, stroke=0, fill=1)
        pdf.setFillColor(HexColor("#C96F4A")); pdf.rect(cx-6, cy-24, 12, 18, stroke=0, fill=1)
    elif name == "library":
        pdf.setFillColor(HexColor("#F3E9D2")); pdf.setStrokeColor(BROWN); pdf.setLineWidth(1.6)
        pdf.roundRect(cx-36, cy-24, 72, 38, 3, stroke=1, fill=1)
        pdf.setFillColor(HexColor("#8FA3B0")); p = pdf.beginPath()
        p.moveTo(cx-40, cy+14); p.lineTo(cx, cy+30); p.lineTo(cx+40, cy+14); p.close()
        pdf.drawPath(p, stroke=0, fill=1)
        pdf.setFillColor(white)
        for dx in (-26, -10, 10, 26):
            pdf.rect(cx+dx-4, cy-18, 8, 28, stroke=0, fill=1)
        pdf.setFillColor(HexColor("#6B4A2B")); pdf.rect(cx-6, cy-24, 12, 20, stroke=0, fill=1)
    elif name == "café":
        pdf.setFillColor(HexColor("#FFF3E0")); pdf.setStrokeColor(BROWN); pdf.setLineWidth(1.6)
        pdf.roundRect(cx-32, cy-24, 64, 40, 3, stroke=1, fill=1)
        for i in range(6):
            pdf.setFillColor(RED if i % 2 == 0 else white)
            pdf.rect(cx-34+i*11.4, cy+8, 11.4, 10, stroke=0, fill=1)
        pdf.setFillColor(HexColor("#6B4A2B")); pdf.rect(cx-6, cy-24, 12, 20, stroke=0, fill=1)
        pdf.setFillColor(PINK); p = pdf.beginPath()
        p.moveTo(cx+18, cy-12); p.lineTo(cx+30, cy+2); p.lineTo(cx+42, cy-12); p.close()
        pdf.drawPath(p, stroke=0, fill=1)
    else:  # park: slide and fountain, not the tree symbol
        pdf.setStrokeColor(RED); pdf.setLineWidth(7); pdf.setLineCap(1)
        pdf.line(cx-34, cy+22, cx-6, cy-18)
        pdf.setStrokeColor(GREY); pdf.setLineWidth(4); pdf.line(cx-34, cy+22, cx-34, cy-18)
        pdf.setFillColor(HexColor("#BFE0F2")); pdf.setStrokeColor(BLUE); pdf.setLineWidth(2)
        pdf.circle(cx+24, cy-8, 17, stroke=1, fill=1)
        pdf.setFillColor(white); pdf.circle(cx+24, cy-8, 7, stroke=0, fill=1)
        pdf.setStrokeColor(BLUE); pdf.setLineWidth(2)
        for dx in (-8, 0, 8):
            p = pdf.beginPath(); p.moveTo(cx+24, cy-4)
            p.curveTo(cx+24+dx*0.5, cy+12, cx+24+dx, cy+10, cx+24+dx, cy+2)
            pdf.drawPath(p, stroke=1, fill=0)

def practice_p1(pdf):
    header(pdf, "Read the Key, Find the Places",
           "Use the key. Draw each symbol, or point and say.", 1)
    draw_map(pdf, 40, 292, 372, 300, labels=False)
    draw_key(pdf, 428, 292, 144)
    pdf.setFillColor(INK); pdf.setFont("Helvetica-Bold", 15)
    pdf.drawString(40, 262, "Draw the symbol for each place. Say its name.")
    # deranged vs key order park, café, school, library: no card sits in its key row position
    for i, name in enumerate(["café", "school", "library", "park"]):
        x = 40 + i*136
        pdf.setFillColor(white); pdf.setStrokeColor(BORDER); pdf.setLineWidth(1.4)
        pdf.roundRect(x, 92, 124, 150, 12, stroke=1, fill=1)
        _place_scene(pdf, name, x+62, 198)
        pdf.setFillColor(INK); pdf.setFont("Helvetica-Bold", 16)
        pdf.drawCentredString(x+62, 156, name)
        pdf.setStrokeColor(TEAL); pdf.setLineWidth(2); pdf.setDash(5, 4)
        pdf.circle(x+62, 118, 20, stroke=1, fill=0); pdf.setDash()
    wrap_plain(pdf, "Point to each place on the map as a grown-up names it.",
               40, 66, 532, "Helvetica-Oblique", 12.5, 16, MUTED, "center")
    pdf.showPage()

def practice_p2(pdf):
    header(pdf, "Near, Next To, Across From",
           "Read each clue. The street name tells you where to look.", 2)
    draw_map(pdf, 40, 300, 532, 292)
    clues = [
        "1. Circle the place across Oak Street from the school.",
        "2. Circle the place across Pine Street from the school.",
        "3. Circle the place across Pine Street from the library.",
    ]
    y = 262
    for clue in clues:
        pdf.setFillColor(INK); pdf.setFont("Helvetica-Bold", 16)
        pdf.drawString(40, y, clue)
        y -= 34
    pdf.setFillColor(CREAM); pdf.setStrokeColor(GOLD); pdf.setLineWidth(1.2)
    pdf.roundRect(40, 62, 532, 84, 10, fill=1, stroke=1)
    wrap_plain(pdf, "Say it: The ______ is next to the ______.",
               56, 122, 500, "Helvetica-Bold", 16, 21, INK, "center")
    wrap_plain(pdf, "Word help: school, library, café, park, bus stop, big tree, fountain.",
               56, 88, 500, "Helvetica", 13, 17, MUTED, "center")
    pdf.showPage()

def practice_p3(pdf):
    header(pdf, "Trace the Sidewalk Route",
           "Draw the way from the café to the library.", 3)
    y = teach_box(pdf, 612, "Stay on the sidewalks. Cross streets only at crosswalks.")
    draw_map(pdf, 40, 120, 532, 420,
             start_finish_only=((25, 41.5), (75, 58.5), "east"))
    # v3: cover the map's own START/CAFÉ pills, redraw badge + start star fully
    # visible, CAFÉ label centered below the awning clear of the star, START
    # pill clearly beside the star (right of its facing arrow).
    pdf.setFillColor(HexColor("#FBE9DC")); pdf.rect(96, 264, 114, 40, stroke=0, fill=1)
    pdf.setStrokeColor(HexColor("#C9C2AE")); pdf.setLineWidth(1.2)
    pdf.line(98, 284, 247, 284)  # restore inner block top border
    pdf.setFillColor(white); pdf.setStrokeColor(NAVY); pdf.setLineWidth(1.8)
    pdf.circle(109, 286, 17, stroke=1, fill=1); ICONS["café"](pdf, 109, 286, 0.85)
    pdf.setFillColor(TEAL); pdf.setStrokeColor(white); pdf.setLineWidth(2)
    pdf.circle(173, 294, 15, stroke=1, fill=1); _star(pdf, 173, 294, 9, GOLD)
    _arrow(pdf, 197, 294, "east", 11, TEAL)
    pdf.setFillColor(white); pdf.roundRect(116, 230, 62, 22, 7, stroke=0, fill=1)
    pdf.setFillColor(NAVY); pdf.setFont("Helvetica-Bold", 13)
    pdf.drawCentredString(147, 237, "CAFÉ")
    pdf.setFillColor(white); pdf.roundRect(210, 285, 58, 19, 6, stroke=0, fill=1)
    pdf.setFillColor(TEAL); pdf.setFont("Helvetica-Bold", 12.5)
    pdf.drawCentredString(239, 291, "START")
    wrap_plain(pdf, "Trace with your finger first. Then draw your route. "
                    "Any route on sidewalks and crosswalks is correct.",
               40, 92, 532, "Helvetica", 14, 19, INK, "center")
    pdf.showPage()

def practice_p4(pdf):
    header(pdf, "Tell the Turns",
           "Follow the dotted route from the school to the park.", 4)
    draw_map(pdf, 40, 268, 532, 324, route=ROUTES["practice_school_park"],
             curved_turns=True)
    # v3: PARK label sat on the dotted route. Cover its pill, restore the
    # sidewalk band, park green edge and route dots, label below the route.
    pdf.setFillColor(HexColor("#E9E1C9")); pdf.rect(362, 389, 48, 24, stroke=0, fill=1)
    pdf.setFillColor(HexColor("#D8EFD2")); pdf.rect(364, 389, 46, 5, stroke=0, fill=1)
    pdf.setStrokeColor(HexColor("#C9C2AE")); pdf.setLineWidth(1.2)
    pdf.line(364, 394.4, 410, 394.4)  # restore park inner top border
    ICONS["park"](pdf, 380, 381, 0.9)  # tree canopy clipped by patch
    pdf.setFillColor(RED)
    for dx in (368, 379, 390, 401):
        pdf.circle(dx, 402.5, 2.75, stroke=0, fill=1)
    pdf.setFillColor(white); pdf.roundRect(405, 364, 60, 21, 7, stroke=0, fill=1)
    pdf.setFillColor(NAVY); pdf.setFont("Helvetica-Bold", 13)
    pdf.drawCentredString(435, 371, "PARK")
    pdf.setFillColor(INK); pdf.setFont("Helvetica-Bold", 15.5)
    pdf.drawString(40, 238, "Point to the turn cards in order. Then say the way.")
    # shuffled cards: left, straight, right
    for i, word in enumerate(["left", "straight", "right"]):
        x = 76 + i*164
        pdf.setFillColor(white); pdf.setStrokeColor(TEAL); pdf.setLineWidth(1.6)
        pdf.roundRect(x, 168, 140, 52, 14, stroke=1, fill=1)
        # arrow glyph
        cx, cy = x+34, 194
        pdf.setStrokeColor(RED); pdf.setLineWidth(4); pdf.setLineCap(1)
        if word == "straight":
            pdf.line(cx-14, cy, cx+12, cy)
            pdf.setFillColor(RED); p = pdf.beginPath()
            p.moveTo(cx+20, cy); p.lineTo(cx+8, cy+7); p.lineTo(cx+8, cy-7); p.close()
            pdf.drawPath(p, stroke=0, fill=1)
        else:
            d = 1 if word == "right" else -1
            pdf.line(cx, cy-14, cx, cy+4)
            pdf.line(cx, cy+4, cx+d*12, cy+4)
            pdf.setFillColor(RED); p = pdf.beginPath()
            p.moveTo(cx+d*20, cy+4); p.lineTo(cx+d*8, cy+11); p.lineTo(cx+d*8, cy-3); p.close()
            pdf.drawPath(p, stroke=0, fill=1)
        pdf.setFillColor(INK); pdf.setFont("Helvetica-Bold", 17)
        pdf.drawString(x+62, cy-6, word)
    pdf.setFillColor(CREAM); pdf.setStrokeColor(GOLD); pdf.setLineWidth(1.2)
    pdf.roundRect(40, 62, 532, 84, 10, fill=1, stroke=1)
    wrap_plain(pdf, "First go _______. Then turn _______. Then turn _______. "
                    "Go _______ to the park.",
               56, 124, 500, "Helvetica-Bold", 17, 23, INK, "center")
    wrap_plain(pdf, "Say it aloud. Pointing counts too. "
                    "You can point to the straight card twice.",
               56, 76, 500, "Helvetica", 13, 17, MUTED, "center")
    pdf.showPage()

def _choice_icon(pdf, name, cx, cy):
    if name == "bakery":
        pdf.setFillColor(HexColor("#E8A15C"))
        pdf.ellipse(cx-26, cy-14, cx+26, cy+16, stroke=0, fill=1)
        pdf.setStrokeColor(BROWN); pdf.setLineWidth(2.4)
        for dx in (-13, 0, 13):
            pdf.line(cx+dx-5, cy+8, cx+dx+3, cy-4)
    elif name == "flower shop":
        pdf.setStrokeColor(GREEN); pdf.setLineWidth(3.4); pdf.line(cx, cy-20, cx, cy+2)
        pdf.setFillColor(PINK)
        for dx, dy in [(0, 16), (-13, 7), (13, 7), (-8, -3), (8, -3)]:
            pdf.circle(cx+dx, cy+dy, 9, stroke=0, fill=1)
        pdf.setFillColor(GOLD); pdf.circle(cx, cy+7, 7, stroke=0, fill=1)
    else:  # post office envelope
        pdf.setFillColor(white); pdf.setStrokeColor(BLUE); pdf.setLineWidth(2.6)
        pdf.roundRect(cx-28, cy-17, 56, 34, 4, stroke=1, fill=1)
        pdf.line(cx-28, cy+17, cx, cy-2); pdf.line(cx+28, cy+17, cx, cy-2)

def practice_p5(pdf):
    header(pdf, "Add a Place to Our Town Map",
           "Choose a place for the empty lot next to the café.", 5)
    draw_map(pdf, 40, 300, 380, 292, empty_lot=True, label_size=11.5)
    # SCHOOL label partly covered the BUS sign at this map size: redraw sign on top
    pdf.setFillColor(BLUE); pdf.roundRect(82, 487, 15, 11, 2, stroke=0, fill=1)
    pdf.setFillColor(white); pdf.setFont("Helvetica-Bold", 6.5)
    pdf.drawCentredString(89.5, 490.5, "BUS")
    draw_key(pdf, 436, 300, 136, blank_row=True)
    pdf.setFillColor(INK); pdf.setFont("Helvetica-Bold", 15)
    pdf.drawString(40, 272, "Circle one place to add:")
    for i, name in enumerate(["flower shop", "post office", "bakery"]):
        x = 40 + i*180
        pdf.setFillColor(white); pdf.setStrokeColor(BORDER); pdf.setLineWidth(1.4)
        pdf.roundRect(x, 176, 164, 82, 12, stroke=1, fill=1)
        _choice_icon(pdf, name, x+82, 226)
        pdf.setFillColor(INK); pdf.setFont("Helvetica-Bold", 15.5)
        pdf.drawCentredString(x+82, 190, name)
    pdf.setFillColor(PALE); pdf.setStrokeColor(BORDER); pdf.setLineWidth(1.2)
    pdf.roundRect(40, 56, 532, 104, 10, fill=1, stroke=1)
    wrap_plain(pdf, "Draw your new place in the empty lot. Invent a symbol for it. "
                    "Draw the same symbol on your place and in the key, so someone "
                    "else can use the key to find your new place.",
               58, 136, 496, "Helvetica-Bold", 14.5, 20, TEAL_DARK, "center")
    wrap_plain(pdf, "Tell where it is: The ______ is next to the café.",
               58, 74, 496, "Helvetica", 14, 18, INK, "center")
    pdf.showPage()

def build_practice():
    from pypdf import PdfReader, PdfWriter
    pages = [(practice_p1, "p1-read-the-key"), (practice_p2, "p2-near-next-to-across-from"),
             (practice_p3, "p3-trace-the-route"), (practice_p4, "p4-tell-the-turns"),
             (practice_p5, "p5-add-a-place")]
    singles = []
    for fn, name in pages:
        out = OUT / f"maps-around-our-town-{name}-v3.pdf"
        if name not in ("p3-trace-the-route", "p4-tell-the-turns"):
            # unchanged in v3: reuse v2 page byte-for-byte
            shutil.copyfile(V2 / f"maps-around-our-town-{name}-v2.pdf", out)
            singles.append(out); continue
        pdf = canvas.Canvas(str(out), pagesize=letter)
        pdf.setTitle("Maps Around Our Town - Practice (Review v3)")
        fn(pdf); pdf.save(); singles.append(out)
    bundle = OUT / "maps-around-our-town-practice-review-v3.pdf"
    wtr = PdfWriter()
    for out in singles:
        wtr.add_page(PdfReader(str(out)).pages[0])
    with open(bundle, "wb") as f: wtr.write(f)
    return bundle, singles

# ---------------- Parent Guide ----------------
def build_guide():
    path = OUT / "maps-around-our-town-parent-guide-review-v3.pdf"
    pdf = canvas.Canvas(str(path), pagesize=letter)
    pdf.setTitle("Parent Guide: Maps Around Our Town (Review v3)")
    header(pdf, "Parent Guide", "Grade 1 Geography. Read the story, then practice together.",
           fields=False)
    footer(pdf, 1, 2)
    y = 600
    y = wrap_plain(pdf, "How to use this pack", 40, y, 532, "Helvetica-Bold", 17, 22, TEAL)
    y = wrap_plain(pdf, "Read the storybook first, then do the practice pages one at a time. "
                        "Point along on the map while you read. Oral responses are welcome "
                        "on every page. Your child may say, tell, point, trace, or draw an "
                        "answer instead of writing it. No writing is required.",
                   40, y-4, 532, "Helvetica", 14, 20)
    y -= 14
    y = wrap_plain(pdf, "Words to use", 40, y, 532, "Helvetica-Bold", 17, 22, TEAL)
    for term, defn in [
        ("Town:", "a place where people live, with streets and places to go."),
        ("Sidewalk:", "the path beside a street, made for walking."),
        ("Crosswalk:", "the striped part of a street where people cross."),
        ("Landmark:", "something easy to see that helps you know where you are."),
        ("Route:", "the way we go from one place to another."),
        ("Left and right:", "say them from the walker's side. The START marker's arrow "
                            "shows which way the walker is facing."),
    ]:
        pdf.setFont("Helvetica-Bold", 14); pdf.setFillColor(INK)
        pdf.drawString(56, y, term)
        y = wrap_plain(pdf, defn, 168, y, 404, "Helvetica", 14, 19)
        y -= 6
    y -= 8
    y = wrap_plain(pdf, "Stay safe on real walks", 40, y, 532, "Helvetica-Bold", 17, 22, TEAL)
    y = wrap_plain(pdf, "Walk with a grown-up. Stay on sidewalks. Cross at crosswalks and "
                        "corners, and look both ways. This town is made up. Never write a "
                        "home address on the map or the worksheets. A home address is "
                        "practiced by saying it at home only.",
                   40, y-4, 532, "Helvetica", 14, 20)
    draw_map(pdf, 146, 48, 320, 175, label_size=11)
    pdf.showPage()
    header(pdf, "Parent Guide", "Answer key and page by page talk prompts", fields=False)
    footer(pdf, 2, 2)
    y = 600
    rows = [
        ("Page 1. Read the Key, Find the Places",
         "Café: cup symbol. School: flag symbol. Library: book symbol. Park: tree symbol. "
         "Drawing the symbol, pointing to it in the key, or saying it all count."),
        ("Page 2. Near, Next To, Across From",
         "1. Across Oak Street from the school: the library. "
         "2. Across Pine Street from the school: the café. "
         "3. Across Pine Street from the library: the park. "
         "Each clue names its street, so each has one clear answer. "
         "Accept any true next to sentence for Say it."),
        ("Page 3. Trace the Sidewalk Route",
         "Any route from the café to the library that stays on sidewalks and crosses "
         "only at crosswalks is correct. One way: go past the empty lot, turn left "
         "and cross Pine Street, then turn right and cross Oak Street to the library."),
        ("Page 4. Tell the Turns",
         "First go straight. Then turn right. Then turn left. "
         "Go straight to the park. Answer: straight, right, left, straight. "
         "The story models a left turn on Page 8 and a right turn on Page 10 first. "
         "Pointing to the cards in order counts as a full answer. "
         "Your child can point to the straight card twice."),
        ("Page 5. Add a Place to Our Town Map",
         "Any of the three places is correct: flower shop, post office, or bakery. "
         "Check that the same new symbol is drawn on the place in the empty lot and "
         "in the blank key row, so someone else could use the key to find it. "
         "Copying the word label is invited, not required."),
    ]
    for title, text in rows:
        y = wrap_plain(pdf, title, 40, y, 532, "Helvetica-Bold", 15.5, 20, TEAL_DARK)
        y = wrap_plain(pdf, text, 40, y-2, 532, "Helvetica", 14, 20)
        y -= 14
    y = wrap_plain(pdf, "Try it on a walk", 40, y, 532, "Helvetica-Bold", 17, 22, TEAL)
    y = wrap_plain(pdf, "On a family walk, let your child name one landmark and say what "
                        "is next to it. Keep it light and conversational. Oral answers, "
                        "short answers, and drawings all count.",
                   40, y-4, 532, "Helvetica", 14, 20)
    pdf.showPage()
    pdf.save()
    return path

def split_pages(bundle, prefix):
    from pypdf import PdfReader, PdfWriter
    reader = PdfReader(str(bundle))
    outs = []
    for i, page in enumerate(reader.pages, 1):
        out = OUT / f"{prefix}-p{i:02d}-v3.pdf"
        wtr = PdfWriter(); wtr.add_page(page)
        with open(out, "wb") as f: wtr.write(f)
        outs.append(out)
    return outs

if __name__ == "__main__":
    bundle, singles = build_practice()
    guide = build_guide()
    gsingles = split_pages(guide, "maps-around-our-town-parent-guide")
    # Guide page 1 unchanged in v3: restore v2 page byte-for-byte and remerge
    shutil.copyfile(V2 / "maps-around-our-town-parent-guide-p01-v2.pdf", gsingles[0])
    from pypdf import PdfReader, PdfWriter
    wtr = PdfWriter()
    for out in gsingles:
        wtr.add_page(PdfReader(str(out)).pages[0])
    with open(guide, "wb") as f: wtr.write(f)
    print("built", bundle, guide)
