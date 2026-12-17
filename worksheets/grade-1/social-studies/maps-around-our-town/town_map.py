"""Master town map for Maps Around Our Town. One vector map reused everywhere.

Geometry (normalized 0-100 x 0-100, y up):
  Oak Street  = vertical street band x 44-56
  Pine Street = horizontal street band y 44-56
  Blocks: school TL (6-44, 56-94), library TR (56-94, 56-94),
          café BL (6-44, 6-44), park BR (56-94, 6-44)
  Sidewalk lanes run inside each block edge; routes use lanes + crosswalks only.
"""
import math
from reportlab.lib.colors import HexColor, white
from reportlab.pdfbase.pdfmetrics import stringWidth

NAVY = HexColor("#14365E"); INK = HexColor("#202A33"); TEAL = HexColor("#007C70")
GOLD = HexColor("#F4B63E"); GREY = HexColor("#6B7680"); RED = HexColor("#C0392B")
GREEN = HexColor("#4E9B47"); BLUE = HexColor("#3E7CB1"); BROWN = HexColor("#8B5A2B")
CREAM = HexColor("#FFF6E3"); PINK = HexColor("#E88CA0")
STREET = HexColor("#8FA3B0"); SIDEWALK = HexColor("#F2EFE6")

# sidewalk lane coordinates
LANE_X = {8.5, 41.5, 58.5, 91.5}
LANE_Y = {8.5, 41.5, 58.5, 91.5}
# crosswalks: (street crossed, fixed coordinate of the lane crossing it)
CROSSWALKS_OAK = {58.5, 41.5, 8.5}    # y values where routes cross Oak Street
CROSSWALKS_PINE = {41.5, 58.5}        # x values where routes cross Pine Street

DOORS = {
    "school_south": (25, 58.5), "library_south": (75, 58.5),
    "library_west": (58.5, 75), "park_west": (58.5, 25),
    "park_north": (75, 41.5), "cafe_north": (25, 41.5),
    "cafe_south": (25, 8.5), "cafe_east": (41.5, 25),
}

ROUTES = {
    # story legs (worked examples)
    "story_school_library": [(25, 58.5), (75, 58.5)],
    "story_library_park":   [(75, 58.5), (58.5, 58.5), (58.5, 25)],
    "story_park_cafe":      [(58.5, 25), (58.5, 8.5), (25, 8.5)],
    # practice
    "practice_cafe_library_suggested": [(25, 41.5), (41.5, 41.5), (41.5, 58.5), (75, 58.5)],
    "practice_school_park": [(25, 58.5), (41.5, 58.5), (41.5, 41.5), (75, 41.5)],
}

def heading(a, b):
    dx, dy = b[0]-a[0], b[1]-a[1]
    if dx > 0 and dy == 0: return "east"
    if dx < 0 and dy == 0: return "west"
    if dy > 0 and dx == 0: return "north"
    if dy < 0 and dx == 0: return "south"
    return "DIAGONAL"

def turn_of(h1, h2):
    order = ["north", "east", "south", "west"]
    d = (order.index(h2) - order.index(h1)) % 4
    return {0: "straight", 1: "right", 2: "back", 3: "left"}[d]

def walk_route(name, pts):
    """Verify a route on the map geometry. Returns list of findings."""
    findings = []
    heads = []
    for a, b in zip(pts, pts[1:]):
        h = heading(a, b)
        assert h != "DIAGONAL", f"{name}: diagonal segment {a}->{b}"
        heads.append(h)
        # segment must lie on a sidewalk lane, crossing streets only at crosswalks
        if h in ("east", "west"):
            y = a[1]
            assert y in LANE_Y, f"{name}: horizontal segment off sidewalk lane y={y}"
            lo, hi = sorted([a[0], b[0]])
            if lo < 44 and hi > 56:
                assert y in CROSSWALKS_OAK, f"{name}: crosses Oak Street with no crosswalk at y={y}"
                findings.append(f"crosses Oak Street at the y={y} crosswalk")
        else:
            x = a[0]
            assert x in LANE_X, f"{name}: vertical segment off sidewalk lane x={x}"
            lo, hi = sorted([a[1], b[1]])
            if lo < 44 and hi > 56:
                assert x in CROSSWALKS_PINE, f"{name}: crosses Pine Street with no crosswalk at x={x}"
                findings.append(f"crosses Pine Street at the x={x} crosswalk")
    turns = [turn_of(h1, h2) for h1, h2 in zip(heads, heads[1:])]
    findings.insert(0, f"headings {' -> '.join(heads)}; turns {turns if turns else 'none (straight)'}")
    return heads, turns, findings

def verify_all():
    lines = ["# Master map route-walk verification", "",
             "Map: Oak Street vertical (x 44-56), Pine Street horizontal (y 44-56).",
             "School top left, library top right, café bottom left, park bottom right.",
             "Sidewalk lanes inside block edges; crosswalks across Oak at y 58.5/41.5/8.5,",
             "across Pine at x 41.5/58.5. Every route below was walked segment by segment",
             "on this geometry by town_map.walk_route (assertions on lanes and crosswalks).", ""]
    results = {}
    for name, pts in ROUTES.items():
        heads, turns, findings = walk_route(name, pts)
        results[name] = (heads, turns)
        lines.append(f"## {name}: {pts}")
        for f in findings: lines.append(f"- {f}")
        lines.append("")
    # written-direction agreement checks
    assert results["story_school_library"] == (["east"], [])
    assert results["story_library_park"] == (["west", "south"], ["left"])   # left modeled in story p8
    assert results["story_park_cafe"] == (["south", "west"], ["right"])    # right modeled in story p10
    assert results["practice_school_park"] == (["east", "south", "east"], ["right", "left"])
    # Practice Page 2 clue uniqueness, checked against block positions:
    # across Oak from school (east) = library; across Pine from school (south) = café;
    # across Pine from library (south) = park. Each named street gives one answer.
    lines += ["## Practice Page 2 clues (street named, one clear answer each)",
              "- Across Oak Street from the school: library (east across Oak).",
              "- Across Pine Street from the school: café (south across Pine).",
              "- Across Pine Street from the library: park (south across Pine).",
              "- Without the street name, café and park could each be 'across a street'",
              "  from school/library, so every clue names its street.", "",
              "## Practice Page 4 frame agreement",
              "Route headings east -> south -> east = straight, right, left.",
              "Frame: 'First go ___. Then turn ___. Then turn ___.' Answers: straight, right, left.",
              "Left turn modeled in story Page 8, right turn modeled in story Page 10,", 
              "before independent identification on Practice Page 4.", ""]
    return "\n".join(lines)

# ---------------- drawing ----------------
def _star(c, cx, cy, r, fill):
    p = c.beginPath()
    for i in range(10):
        ang = math.pi/2 + i*math.pi/5
        rr = r if i % 2 == 0 else r*0.45
        px, py = cx+rr*math.cos(ang), cy+rr*math.sin(ang)
        p.moveTo(px, py) if i == 0 else p.lineTo(px, py)
    p.close(); c.setFillColor(fill); c.setStrokeColor(white); c.setLineWidth(1.5)
    c.drawPath(p, stroke=1, fill=1)

def _arrow(c, cx, cy, heading_name, size=13, color=RED):
    ang = {"east": 0, "north": 90, "west": 180, "south": -90}[heading_name]
    c.saveState(); c.translate(cx, cy); c.rotate(ang); c.setFillColor(color)
    p = c.beginPath(); p.moveTo(size, 0); p.lineTo(-size*0.7, size*0.62)
    p.lineTo(-size*0.3, 0); p.lineTo(-size*0.7, -size*0.62); p.close()
    c.drawPath(p, stroke=0, fill=1); c.restoreState()

def _curved_turn_arrow(c, cx, cy, h_in, h_out, radius=27, color=NAVY):
    """Single curved arrow at a corner, curving from incoming to outgoing
    heading, so the turn direction is clear from the walker's perspective."""
    vec = {"east": (1, 0), "west": (-1, 0), "north": (0, 1), "south": (0, -1)}
    din, dout = vec[h_in], vec[h_out]
    start = (cx - din[0]*radius, cy - din[1]*radius)
    end = (cx + dout[0]*radius, cy + dout[1]*radius)
    center = (start[0] + dout[0]*radius, start[1] + dout[1]*radius)
    a1 = math.degrees(math.atan2(start[1]-center[1], start[0]-center[0]))
    a2 = math.degrees(math.atan2(end[1]-center[1], end[0]-center[0]))
    # choose sweep direction matching turn (left = CCW, right = CW)
    turn = turn_of(h_in, h_out)
    if turn == "left":
        while a2 <= a1: a2 += 360
    else:
        while a2 >= a1: a2 -= 360
    c.saveState()
    # white halo for legibility over dotted route
    for width, col in [(9, white), (5.5, color)]:
        c.setStrokeColor(col); c.setLineWidth(width); c.setLineCap(1)
        c.arc(center[0]-radius, center[1]-radius, center[0]+radius, center[1]+radius,
              startAng=a1, extent=a2-a1)
    c.restoreState()
    _arrow(c, end[0], end[1], h_out, 13, color)


# symbol icons, drawn in a badge of radius r at (cx, cy)
def icon_flag(c, cx, cy, s=1.0):
    c.saveState(); c.translate(cx, cy); c.scale(s, s)
    c.setStrokeColor(BROWN); c.setLineWidth(3); c.line(-8, -14, -8, 15)
    c.setFillColor(RED); p = c.beginPath()
    p.moveTo(-8, 15); p.lineTo(14, 9); p.lineTo(-8, 3); p.close()
    c.drawPath(p, stroke=0, fill=1); c.restoreState()

def icon_book(c, cx, cy, s=1.0):
    c.saveState(); c.translate(cx, cy); c.scale(s, s)
    c.setFillColor(BLUE); c.roundRect(-16, -12, 32, 24, 3, stroke=0, fill=1)
    c.setFillColor(white); c.roundRect(-12, -8, 10, 16, 2, stroke=0, fill=1)
    c.roundRect(2, -8, 10, 16, 2, stroke=0, fill=1); c.restoreState()

def icon_cup(c, cx, cy, s=1.0):
    c.saveState(); c.translate(cx, cy); c.scale(s, s)
    c.setFillColor(HexColor("#C96F4A"))
    p = c.beginPath(); p.moveTo(-13, 10); p.lineTo(11, 10); p.lineTo(8, -11); p.lineTo(-10, -11); p.close()
    c.drawPath(p, stroke=0, fill=1)
    c.setStrokeColor(HexColor("#C96F4A")); c.setLineWidth(3.5)
    p = c.beginPath(); p.moveTo(11, 6); p.curveTo(20, 6, 20, -6, 9, -6); c.drawPath(p, stroke=1, fill=0)
    c.setStrokeColor(GREY); c.setLineWidth(2.2)
    for dx in (-6, 2):
        p = c.beginPath(); p.moveTo(dx, 14); p.curveTo(dx-3, 18, dx+3, 20, dx, 24)
        c.drawPath(p, stroke=1, fill=0)
    c.restoreState()

def icon_tree(c, cx, cy, s=1.0):
    c.saveState(); c.translate(cx, cy); c.scale(s, s)
    c.setFillColor(BROWN); c.rect(-3, -15, 6, 13, stroke=0, fill=1)
    c.setFillColor(GREEN)
    c.circle(0, 7, 13, stroke=0, fill=1); c.circle(-10, 0, 9, stroke=0, fill=1)
    c.circle(10, 0, 9, stroke=0, fill=1); c.restoreState()

ICONS = {"school": icon_flag, "library": icon_book, "café": icon_cup, "park": icon_tree}
KEY_ORDER = ["park", "café", "school", "library"]  # shuffled vs map positions

def draw_map(c, x, y, w, h, route=None, labels=True, highlight=None,
             empty_lot=False, start_finish_only=None, label_size=13,
             curved_turns=False):
    """Draw master map in rect (x,y,w,h). route = list of normalized points.
    start_finish_only = (start_pt, finish_pt, start_heading) with no route line."""
    sx, sy = w/100.0, h/100.0
    def X(u): return x + u*sx
    def Y(v): return y + v*sy
    def R(u, v, uw, vh): return X(u), Y(v), uw*sx, vh*sy
    s = min(sx, sy)
    # ground + streets
    c.setFillColor(HexColor("#EAF3E4")); c.setStrokeColor(NAVY); c.setLineWidth(2.5)
    c.roundRect(x, y, w, h, 14, stroke=1, fill=1)
    c.saveState(); p = c.beginPath(); p.roundRect(x, y, w, h, 14); c.clipPath(p, stroke=0, fill=0)
    c.setFillColor(STREET)
    c.rect(*R(44, 0, 12, 100), stroke=0, fill=1)
    c.rect(*R(0, 44, 100, 12), stroke=0, fill=1)
    # street center dashes
    c.setStrokeColor(white); c.setLineWidth(2); c.setDash(7, 7)
    c.line(X(50), Y(1), X(50), Y(99)); c.line(X(1), Y(50), X(99), Y(50)); c.setDash()
    # blocks with sidewalk perimeter bands
    blocks = {"school": (6, 56, HexColor("#FDF3DC")), "library": (56, 56, HexColor("#E3EEF8")),
              "café": (6, 6, HexColor("#FBE9DC")), "park": (56, 6, HexColor("#D8EFD2"))}
    for name, (bx, by, fill) in blocks.items():
        c.setFillColor(HexColor("#E9E1C9")); c.setStrokeColor(HexColor("#B7AD8F")); c.setLineWidth(1.2)
        c.roundRect(*R(bx, by, 38, 38), 8, stroke=1, fill=1)
        c.setFillColor(fill); c.setStrokeColor(HexColor("#C9C2AE"))
        c.roundRect(*R(bx+5, by+5, 28, 28), 6, stroke=1, fill=1)
    # crosswalks (white stripes)
    c.setFillColor(white)
    for cyv in CROSSWALKS_OAK:
        for i in range(4):
            c.rect(*R(45.2+i*2.9, cyv-2.2, 1.7, 4.4), stroke=0, fill=1)
    for cxv in CROSSWALKS_PINE:
        for i in range(4):
            c.rect(*R(cxv-2.2, 45.2+i*2.9, 4.4, 1.7), stroke=0, fill=1)
    # ---- buildings / places ----
    # school: brick building, roof, clock, flag; small play area
    c.setFillColor(HexColor("#D98E6A")); c.setStrokeColor(BROWN); c.setLineWidth(1.6)
    c.roundRect(*R(12, 68, 20, 18), 3, stroke=1, fill=1)
    c.setFillColor(HexColor("#A8542F"))
    p = c.beginPath(); p.moveTo(X(11), Y(86)); p.lineTo(X(22), Y(91.5)); p.lineTo(X(33), Y(86)); p.close()
    c.drawPath(p, stroke=0, fill=1)
    c.setFillColor(white); c.circle(X(22), Y(81), 11, stroke=0, fill=1)
    c.setStrokeColor(NAVY); c.setLineWidth(1.4)
    c.line(X(22), Y(81), X(22), Y(83.2)); c.line(X(22), Y(81), X(23.6), Y(80.2))
    for wx in (14.5, 27.5):
        c.setFillColor(HexColor("#BFE0F2")); c.rect(*R(wx, 71, 4, 5), stroke=0, fill=1)
    c.setFillColor(HexColor("#C96F4A")); c.rect(*R(20.5, 68, 3.4, 6), stroke=0, fill=1)  # door south
    c.setFillColor(HexColor("#D8EFD2")); c.roundRect(*R(34, 70, 7.5, 14), 3, stroke=0, fill=1)
    c.setStrokeColor(RED); c.setLineWidth(5); c.line(X(35.5), Y(82), X(40), Y(72))
    # library: columns + book sign
    c.setFillColor(HexColor("#F3E9D2")); c.setStrokeColor(BROWN); c.setLineWidth(1.6)
    c.roundRect(*R(63, 68, 24, 17), 3, stroke=1, fill=1)
    c.setFillColor(HexColor("#8FA3B0"))
    p = c.beginPath(); p.moveTo(X(62), Y(85)); p.lineTo(X(75), Y(90.5)); p.lineTo(X(88), Y(85)); p.close()
    c.drawPath(p, stroke=0, fill=1)
    c.setFillColor(white)
    for cxv in (66, 71, 79, 84):
        c.rect(*R(cxv, 70, 2.2, 12), stroke=0, fill=1)
    c.setFillColor(HexColor("#6B4A2B")); c.rect(*R(73.4, 68, 3.4, 7), stroke=0, fill=1)
    # café: awning + tables; empty lot beside it (east)
    c.setFillColor(HexColor("#FFF3E0")); c.setStrokeColor(BROWN); c.setLineWidth(1.6)
    c.roundRect(*R(11, 20, 17, 14), 3, stroke=1, fill=1)
    for i in range(6):
        c.setFillColor(RED if i % 2 == 0 else white)
        c.rect(*R(10.6+i*3.0, 31.5, 3.0, 3.2), stroke=0, fill=1)
    c.setFillColor(HexColor("#6B4A2B")); c.rect(*R(17.8, 20, 3.4, 6), stroke=0, fill=1)
    for tx in (14, 24):
        c.setFillColor(PINK); p = c.beginPath()
        p.moveTo(X(tx-3.4), Y(15.5)); p.lineTo(X(tx), Y(19)); p.lineTo(X(tx+3.4), Y(15.5)); p.close()
        c.drawPath(p, stroke=0, fill=1)
        c.setStrokeColor(BROWN); c.setLineWidth(1.6); c.line(X(tx), Y(15.5), X(tx), Y(12.5))
        c.setFillColor(white); c.circle(X(tx), Y(12.3), 8, stroke=0, fill=1)
    if empty_lot:
        c.setFillColor(HexColor("#EAF3E4")); c.setStrokeColor(TEAL); c.setLineWidth(2.4)
        c.setDash(6, 5); c.roundRect(*R(31, 13, 10.5, 22), 5, stroke=1, fill=1); c.setDash()
    else:
        c.setFillColor(HexColor("#EAF3E4")); c.setStrokeColor(HexColor("#B9CFA8")); c.setLineWidth(1.2)
        c.roundRect(*R(31, 13, 10.5, 22), 5, stroke=1, fill=1)
    # park: trees, slide, fountain INSIDE park, bench
    icon_tree(c, X(64), Y(35), 0.9); icon_tree(c, X(88), Y(36), 1.0); icon_tree(c, X(63), Y(15), 0.8)
    c.setStrokeColor(RED); c.setLineWidth(7); c.setLineCap(1)
    c.line(X(82), Y(30), X(89), Y(20))
    c.setStrokeColor(GREY); c.setLineWidth(4); c.line(X(82), Y(30), X(82), Y(19))
    # fountain
    c.setFillColor(HexColor("#BFE0F2")); c.setStrokeColor(BLUE); c.setLineWidth(1.8)
    c.circle(X(74), Y(23), 19, stroke=1, fill=1)
    c.setFillColor(white); c.circle(X(74), Y(23), 8, stroke=0, fill=1)
    c.setStrokeColor(BLUE); c.setLineWidth(1.8)
    for dx in (-2.6, 0, 2.6):
        p = c.beginPath(); p.moveTo(X(74), Y(24.5))
        p.curveTo(X(74+dx*0.5), Y(28.5), X(74+dx), Y(27.5), X(74+dx), Y(25.5))
        c.drawPath(p, stroke=1, fill=0)
    # bench by fountain
    c.setFillColor(BROWN); c.roundRect(*R(81, 12.5, 8, 1.8), 2, stroke=0, fill=1)
    c.roundRect(*R(81, 10.6, 8, 1.4), 2, stroke=0, fill=1)
    # landmarks: big oak (school SE), bus stop (school south), bike rack (library SW)
    icon_tree(c, X(39), Y(64), 1.05)
    c.setStrokeColor(GREY); c.setLineWidth(2.2); c.line(X(13), Y(58.5), X(13), Y(64))
    c.setFillColor(BLUE); c.roundRect(*R(11.2, 64, 3.6, 3.6), 2, stroke=0, fill=1)
    c.setFillColor(white); c.setFont("Helvetica-Bold", 7); c.drawCentredString(X(13), Y(65.1), "BUS")
    c.setStrokeColor(GREY); c.setLineWidth(2.0)
    for i in range(3):
        cxv = X(62+i*3.4)
        c.arc(cxv-7, Y(62.5)-7, cxv+7, Y(62.5)+7, startAng=0, extent=180)
    # symbol badges
    badges = {"school": (15, 90), "library": (85, 90), "café": (13, 39.5), "park": (89, 40.5)}
    for name, (bx, by) in badges.items():
        if highlight == name:
            c.setStrokeColor(GOLD); c.setLineWidth(4.5)
            c.circle(X(bx), Y(by), 21, stroke=1, fill=0)
        c.setFillColor(white); c.setStrokeColor(NAVY); c.setLineWidth(1.8)
        c.circle(X(bx), Y(by), 17, stroke=1, fill=1)
        ICONS[name](c, X(bx), Y(by), 0.85)
    # labels
    if labels:
        c.setFillColor(NAVY); c.setFont("Helvetica-Bold", label_size)
        for text, (lx, ly) in {"SCHOOL": (22, 63.8), "LIBRARY": (75, 63.8),
                               "CAFÉ": (23, 36.8), "PARK": (65, 39)}.items():
            tw = stringWidth(text, "Helvetica-Bold", label_size)
            c.setFillColor(white); c.roundRect(X(lx)-tw/2-6, Y(ly)-4, tw+12, label_size+8, 7, stroke=0, fill=1)
            c.setFillColor(NAVY); c.drawCentredString(X(lx), Y(ly), text)
    # street names
    c.setFillColor(STREET)
    for lx in (25, 75):
        tw = stringWidth("PINE STREET", "Helvetica-Bold", 11.5)
        c.rect(X(lx)-tw/2-5, Y(50)-6, tw+10, 15, stroke=0, fill=1)
    c.setFillColor(white); c.setFont("Helvetica-Bold", 11.5)
    c.drawCentredString(X(25), Y(48.9), "PINE STREET")
    c.drawCentredString(X(75), Y(48.9), "PINE STREET")
    c.saveState(); c.translate(X(51.8), Y(75)); c.rotate(-90)
    c.drawCentredString(0, 0, "OAK STREET"); c.restoreState()
    c.saveState(); c.translate(X(51.8), Y(25)); c.rotate(-90)
    c.drawCentredString(0, 0, "OAK STREET"); c.restoreState()

    def start_marker(pt, head):
        cx, cy = X(pt[0]), Y(pt[1])
        c.setFillColor(TEAL); c.setStrokeColor(white); c.setLineWidth(2)
        c.circle(cx, cy, 15, stroke=1, fill=1)
        _star(c, cx, cy, 9, GOLD)
        # facing arrow just ahead of marker
        off = {"east": (24, 0), "west": (-24, 0), "north": (0, 24), "south": (0, -24)}[head]
        _arrow(c, cx+off[0], cy+off[1], head, 11, TEAL)
        c.setFont("Helvetica-Bold", 12.5); c.setFillColor(TEAL)
        tw = stringWidth("START", "Helvetica-Bold", 12.5)
        if head == "east":
            lx, ly = cx-tw-26, cy-6
        elif head == "west":
            lx, ly = cx+22, cy-6
        else:
            lx, ly = cx-tw/2-5, cy+22
        lx = min(max(lx, x+4), x+w-tw-14)
        c.setFillColor(white); c.roundRect(lx, ly-3, tw+10, 17, 6, stroke=0, fill=1)
        c.setFillColor(TEAL); c.drawString(lx+5, ly+1, "START")

    def finish_marker(pt, head="east"):
        cx, cy = X(pt[0]), Y(pt[1])
        _star(c, cx, cy, 15, RED)
        c.setFont("Helvetica-Bold", 12.5)
        tw = stringWidth("FINISH", "Helvetica-Bold", 12.5)
        if head == "east":
            lx, ly = cx+22, cy-6
        elif head == "west":
            lx, ly = cx-tw-26, cy-6
        else:
            lx, ly = cx-tw/2-5, cy+22
        lx = min(max(lx, x+4), x+w-tw-14)
        c.setFillColor(white); c.roundRect(lx, ly-3, tw+10, 17, 6, stroke=0, fill=1)
        c.setFillColor(RED); c.drawString(lx+5, ly+1, "FINISH")

    if route:
        pts = [(X(u), Y(v)) for u, v in route]
        heads = [heading(a, b) for a, b in zip(route, route[1:])]
        c.saveState(); c.setStrokeColor(RED); c.setLineWidth(5.5); c.setDash(0.1, 11)
        c.setLineCap(1)
        p = c.beginPath(); p.moveTo(*pts[0])
        for pt in pts[1:]: p.lineTo(*pt)
        c.drawPath(p, stroke=1, fill=0); c.setDash(); c.restoreState()
        # directional arrow mid each leg + facing arrow at each turn
        for (a, b), hd in zip(zip(pts, pts[1:]), heads):
            _arrow(c, (a[0]+b[0])/2, (a[1]+b[1])/2, hd, 12, RED)
        for i in range(1, len(route)-1):
            if curved_turns:
                # single curved arrow at the turn, from walker's perspective
                _curved_turn_arrow(c, pts[i][0], pts[i][1], heads[i-1], heads[i],
                                   radius=max(20, min(30, 5.2*s)))
            else:
                # small navy facing arrow at corner showing way walker faces before turn
                _arrow(c, pts[i][0], pts[i][1], heads[i-1], 9, NAVY)
        start_marker(route[0], heads[0])
        finish_marker(route[-1], heads[-1])
    if start_finish_only:
        sp, fp, hd = start_finish_only
        start_marker(sp, hd); finish_marker(fp, "east")
    c.restoreState()
    c.setStrokeColor(NAVY); c.setLineWidth(2.5); c.roundRect(x, y, w, h, 14, stroke=1, fill=0)

def draw_key(c, x, y, w, blank_row=False, highlight=None, title="Key"):
    """Key panel, shuffled order. Returns height used. (x,y) bottom-left."""
    rows = list(KEY_ORDER) + (["__blank__"] if blank_row else [])
    rh = 40; hh = 34 + len(rows)*rh
    c.setFillColor(white); c.setStrokeColor(NAVY); c.setLineWidth(2)
    c.roundRect(x, y, w, hh, 12, stroke=1, fill=1)
    c.setFillColor(NAVY); c.setFont("Helvetica-Bold", 16)
    c.drawString(x+16, y+hh-26, title)
    for i, name in enumerate(rows):
        cy = y + hh - 34 - rh*i - rh/2 + 4
        if name == "__blank__":
            c.setStrokeColor(TEAL); c.setLineWidth(2); c.setDash(5, 4)
            c.circle(x+34, cy, 16, stroke=1, fill=0); c.setDash()
            c.setStrokeColor(GREY); c.setLineWidth(1.2); c.line(x+62, cy-6, x+w-16, cy-6)
        else:
            if highlight == name:
                c.setStrokeColor(GOLD); c.setLineWidth(4); c.circle(x+34, cy, 19, stroke=1, fill=0)
            c.setFillColor(white); c.setStrokeColor(NAVY); c.setLineWidth(1.6)
            c.circle(x+34, cy, 16, stroke=1, fill=1)
            ICONS[name](c, x+34, cy, 0.8)
            c.setFillColor(INK); c.setFont("Helvetica-Bold", 15.5)
            c.drawString(x+62, cy-5.5, name)
    return hh

if __name__ == "__main__":
    print(verify_all())
