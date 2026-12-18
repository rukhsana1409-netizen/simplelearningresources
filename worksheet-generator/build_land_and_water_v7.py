#!/usr/bin/env python3
"""Land and Water on Maps and Globes, Grade 1, review v7 (picture wording on Practice Page 4).
Real coastlines from Natural Earth (public domain) 1:50m land, lakes, rivers.
Classroom globe = orthographic projection of real coastlines, no decorative
graticule or wave marks. Flat maps = equirectangular regional maps, zoomed
where rivers/lakes are too small for a whole globe. Rivers end at the coast.
Grayscale: land pale, water darker, shoreline thick dark line, labels direct.
8-page teaching book + 5 practice + 2 Parent Guide. Review only."""
import os, math, json
from reportlab.lib.pagesizes import letter
from reportlab.lib.colors import HexColor, white
from reportlab.pdfgen import canvas
from reportlab.pdfbase.pdfmetrics import stringWidth

BASE = os.path.dirname(os.path.abspath(__file__))
GEO = os.path.join(BASE, "geo-data")
OUT = os.path.join(BASE, "review-v7"); os.makedirs(OUT, exist_ok=True)
W, H = letter
TEAL = HexColor("#007C70"); TEAL_DARK = HexColor("#005F57"); INK = HexColor("#202A33")
MUTED = HexColor("#55606C"); BORDER = HexColor("#B9D7D2"); PALE = HexColor("#F2FAF8")
GOLD = HexColor("#F4B63E"); NAVY = HexColor("#14365E"); GREY = HexColor("#6B7680")
LAND = HexColor("#CDE6B0"); LAND_D = HexColor("#3E6B2F")
WATER = HexColor("#6FA8CF"); WATER_D = HexColor("#1F5C8B")
SHORE = HexColor("#2F4A3C"); RIVER = HexColor("#2E6FA3")
CREAM = HexColor("#FFF8EA"); RED = HexColor("#C0392B")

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
def footer(c, label):
    c.setFillColor(GREY); c.setFont('Helvetica', 10)
    c.drawString(40, 36, FOOTER_TEXT)
    pw = stringWidth("Learning Made Simple | ", 'Helvetica', 10)
    dw = stringWidth("simplelearningresources.com", 'Helvetica', 10)
    c.linkURL("https://simplelearningresources.com", (40+pw, 33, 40+pw+dw, 48), relative=0)
    c.drawRightString(W-40, 36, label)

def wrap(c, text, x, y, width, font="Helvetica", size=14, leading=19, color=INK, align="left"):
    c.setFont(font, size); c.setFillColor(color)
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur+" "+w).strip()
        if stringWidth(t, font, size) <= width: cur = t
        else: lines.append(cur); cur = w
    if cur: lines.append(cur)
    for ln in lines:
        if align == "center": c.drawCentredString(x+width/2, y, ln)
        else: c.drawString(x, y, ln)
        y -= leading
    return y

def chip(c, text, cx, y, fill=NAVY, size=13):
    c.setFont('Helvetica-Bold', size)
    w = stringWidth(text, 'Helvetica-Bold', size) + 26
    c.setFillColor(fill); c.roundRect(cx-w/2, y-11, w, 26, 13, stroke=0, fill=1)
    c.setFillColor(white); c.drawCentredString(cx, y-4, text)

def halo_text(c, text, x, y, font="Helvetica-Bold", size=15, color=INK, align="center"):
    c.setFont(font, size)
    for dx, dy in [(-1.4,0),(1.4,0),(0,-1.4),(0,1.4),(-1,-1),(1,1),(-1,1),(1,-1)]:
        c.setFillColor(white)
        if align == "center": c.drawCentredString(x+dx, y+dy, text)
        elif align == "left": c.drawString(x+dx, y+dy, text)
        else: c.drawRightString(x+dx, y+dy, text)
    c.setFillColor(color)
    if align == "center": c.drawCentredString(x, y, text)
    elif align == "left": c.drawString(x, y, text)
    else: c.drawRightString(x, y, text)

def label(c, text, px, py, tx, ty, color=INK, size=15, align="center", dot=True):
    """Direct label with leader line to the feature point (px,py)."""
    if dot:
        c.setStrokeColor(color); c.setLineWidth(1.8)
        c.line(px, py, tx, ty+4)
        c.setFillColor(color); c.circle(px, py, 3.4, stroke=0, fill=1)
    halo_text(c, text, tx, ty, size=size, color=color, align=align)

# ---------- geographic data ----------
def _polys(geom):
    if geom["type"] == "Polygon": return [geom["coordinates"]]
    if geom["type"] == "MultiPolygon": return geom["coordinates"]
    return []
def _lines(geom):
    if geom["type"] == "LineString": return [geom["coordinates"]]
    if geom["type"] == "MultiLineString": return geom["coordinates"]
    return []

def _load(fn):
    with open(os.path.join(GEO, fn)) as f: return json.load(f)["features"]

LAND_RINGS = []   # (ring, bbox)
for f in _load("ne_50m_land.geojson"):
    for poly in _polys(f["geometry"]):
        for ring in poly:
            xs = [p[0] for p in ring]; ys = [p[1] for p in ring]
            LAND_RINGS.append((ring, (min(xs), min(ys), max(xs), max(ys))))
LAKE_RINGS = []
for f in _load("ne_50m_lakes.geojson"):
    for poly in _polys(f["geometry"]):
        for ring in poly:
            xs = [p[0] for p in ring]; ys = [p[1] for p in ring]
            LAKE_RINGS.append((ring, (min(xs), min(ys), max(xs), max(ys))))
RIVERS = {}
for f in _load("ne_50m_rivers_lake_centerlines.geojson"):
    name = f["properties"].get("name")
    if name: RIVERS.setdefault(name, []).extend(_lines(f["geometry"]))

def coast_segment(start, end):
    """Contiguous land-ring sequence between two shoreline points, in ring
    order: the real coastline, with no hand-drawn inland bends."""
    best = None
    for ring, bb in LAND_RINGS:
        def nearest(pt):
            return min(range(len(ring)),
                       key=lambda i: (ring[i][0]-pt[0])**2 + (ring[i][1]-pt[1])**2)
        i, j = nearest(start), nearest(end)
        if abs(ring[i][0]-start[0]) > 0.05 or abs(ring[j][0]-end[0]) > 0.05:
            continue
        seg = ring[i:j+1] if i <= j else ring[j:i+1][::-1]
        if best is None or len(seg) < len(best): best = seg
    return [(lon, lat) for lon, lat in best]

def _clip_half(poly, inside, intersect):
    if not poly: return poly
    out = []
    prev = poly[-1]; pin = inside(prev)
    for cur in poly:
        cin = inside(cur)
        if cin:
            if not pin: out.append(intersect(prev, cur))
            out.append(cur)
        elif pin:
            out.append(intersect(prev, cur))
        prev, pin = cur, cin
    return out

def _clip_bbox(ring, bbox):
    x0, y0, x1, y1 = bbox
    def inter(a, b, axis, val):
        t = (val - a[axis]) / (b[axis] - a[axis]) if b[axis] != a[axis] else 0
        return (a[0] + t*(b[0]-a[0]), a[1] + t*(b[1]-a[1]))
    poly = [(p[0], p[1]) for p in ring]
    poly = _clip_half(poly, lambda p: p[0] >= x0, lambda a, b: inter(a, b, 0, x0))
    poly = _clip_half(poly, lambda p: p[0] <= x1, lambda a, b: inter(a, b, 0, x1))
    poly = _clip_half(poly, lambda p: p[1] >= y0, lambda a, b: inter(a, b, 1, y0))
    poly = _clip_half(poly, lambda p: p[1] <= y1, lambda a, b: inter(a, b, 1, y1))
    return poly

def _path(c, pts, close=True, min_dist=0.65):
    p = c.beginPath(); last = None; started = False
    for x, y in pts:
        if last and abs(x-last[0]) < min_dist and abs(y-last[1]) < min_dist: continue
        if not started: p.moveTo(x, y); started = True
        else: p.lineTo(x, y)
        last = (x, y)
    if close and started: p.close()
    return p, started

def flat_projector(x, y, w, h, bbox, cover=False):
    lon0, lat0, lon1, lat1 = bbox
    kx = math.cos(math.radians((lat0+lat1)/2))
    scale = (max if cover else min)(w/((lon1-lon0)*kx), h/(lat1-lat0))
    ox = x + (w - (lon1-lon0)*kx*scale)/2
    oy = y + (h - (lat1-lat0)*scale)/2
    def proj(lon, lat):
        return (ox + (lon-lon0)*kx*scale, oy + (lat-lat0)*scale)
    proj.scale = scale; proj.bbox = bbox; proj.rect = (x, y, w, h)
    return proj

def draw_flat(c, x, y, w, h, bbox, lakes=True, rivers=(), colored=True,
              shore_lw=1.7, river_lw=3.2, round_r=14, border=True, cover=False,
              whole_rings_only=False):
    """Clean flat regional map of real coastlines. Returns projector."""
    proj = flat_projector(x, y, w, h, bbox, cover=cover)
    c.saveState()
    clip = c.beginPath(); clip.roundRect(x, y, w, h, round_r)
    c.clipPath(clip, stroke=0, fill=0)
    c.setFillColor(WATER if colored else HexColor("#E8E8E8"))
    c.rect(x, y, w, h, stroke=0, fill=1)
    land_fill = LAND if colored else white
    for ring, bb in LAND_RINGS:
        if bb[2] < bbox[0] or bb[0] > bbox[2] or bb[3] < bbox[1] or bb[1] > bbox[3]: continue
        if whole_rings_only and not (bb[0] >= bbox[0] and bb[2] <= bbox[2]
                                     and bb[1] >= bbox[1] and bb[3] <= bbox[3]): continue
        pts = [proj(px, py) for px, py in _clip_bbox(ring, bbox)]
        if len(pts) < 3: continue
        p, ok = _path(c, pts)
        if ok:
            c.setFillColor(land_fill); c.setStrokeColor(SHORE); c.setLineWidth(shore_lw)
            c.setLineJoin(1); c.drawPath(p, stroke=1, fill=1)
    if lakes:
        for ring, bb in LAKE_RINGS:
            if bb[2] < bbox[0] or bb[0] > bbox[2] or bb[3] < bbox[1] or bb[1] > bbox[3]: continue
            pts = [proj(px, py) for px, py in _clip_bbox(ring, bbox)]
            if len(pts) < 3: continue
            p, ok = _path(c, pts)
            if ok:
                c.setFillColor(WATER if colored else white)
                c.setStrokeColor(SHORE); c.setLineWidth(shore_lw*0.85)
                c.drawPath(p, stroke=1, fill=1)
    for name in rivers:
        for line in RIVERS.get(name, []):
            seg = []
            for lon, lat in line:
                if bbox[0]-2 <= lon <= bbox[2]+2 and bbox[1]-2 <= lat <= bbox[3]+2:
                    seg.append(proj(lon, lat))
                else:
                    if len(seg) > 1:
                        p, ok = _path(c, seg, close=False)
                        if ok:
                            c.setStrokeColor(RIVER if colored else SHORE)
                            c.setLineWidth(river_lw); c.setLineCap(1); c.setLineJoin(1)
                            c.drawPath(p, stroke=1, fill=0)
                    seg = []
            if len(seg) > 1:
                p, ok = _path(c, seg, close=False)
                if ok:
                    c.setStrokeColor(RIVER if colored else SHORE)
                    c.setLineWidth(river_lw); c.setLineCap(1); c.setLineJoin(1)
                    c.drawPath(p, stroke=1, fill=0)
    c.restoreState()
    if border:
        c.setStrokeColor(SHORE); c.setLineWidth(2.2)
        c.roundRect(x, y, w, h, round_r, stroke=1, fill=0)
    return proj

def globe_projector(cx, cy, r, center):
    lon0, lat0 = [math.radians(v) for v in center]
    def to3d(lon, lat):
        lo, la = math.radians(lon), math.radians(lat)
        # rotate so center faces viewer (+z)
        x = math.cos(la)*math.sin(lo-lon0)
        y = math.cos(lat0)*math.sin(la) - math.sin(lat0)*math.cos(la)*math.cos(lo-lon0)
        z = math.sin(lat0)*math.sin(la) + math.cos(lat0)*math.cos(la)*math.cos(lo-lon0)
        return (x, y, z)
    def proj(lon, lat):
        x, y, z = to3d(lon, lat)
        if z < 0: return None
        return (cx + x*r, cy + y*r)
    proj.to3d = to3d; proj.center = center; proj.circle = (cx, cy, r)
    return proj

def _clip_front(poly3):
    def inter(a, b):
        t = a[2]/(a[2]-b[2]) if a[2] != b[2] else 0
        return (a[0]+t*(b[0]-a[0]), a[1]+t*(b[1]-a[1]), 0.0)
    clipped = _clip_half(poly3, lambda p: p[2] >= 0, inter)
    if len(clipped) < 3: return clipped
    # Closing edges between limb points must follow the limb arc, not a chord.
    out = []
    for i, a in enumerate(clipped):
        out.append(a)
        b = clipped[(i+1) % len(clipped)]
        if abs(a[2]) < 1e-9 and abs(b[2]) < 1e-9:
            a1 = math.atan2(a[1], a[0]); a2 = math.atan2(b[1], b[0])
            d = (a2 - a1 + math.pi) % (2*math.pi) - math.pi  # shorter limb arc
            if abs(d) > 0.08:
                steps = max(2, int(abs(d) / 0.08))
                for k in range(1, steps):
                    ang = a1 + d*k/steps
                    out.append((math.cos(ang), math.sin(ang), 0.0))
    return out

def draw_globe(c, cx, cy, r, center, stand=False, lakes=True, shore_lw=1.5):
    """Realistic classroom globe: orthographic real coastlines, subtle stand,
    no decorative graticule or wave marks. Returns projector."""
    proj = globe_projector(cx, cy, r, center)
    if stand:
        c.setStrokeColor(HexColor("#8A94A0")); c.setLineWidth(3)
        p = c.beginPath()
        p.arc(cx-r-9, cy-r-9, cx+r+9, cy+r+9, startAng=115, extent=310)
        c.drawPath(p, stroke=1, fill=0)
        c.setFillColor(HexColor("#8A94A0"))
        c.roundRect(cx-42, cy-r-30, 84, 9, 4, stroke=0, fill=1)
        c.rect(cx-4, cy-r-22, 8, 14, stroke=0, fill=1)
    c.saveState()
    clip = c.beginPath(); clip.circle(cx, cy, r)
    c.clipPath(clip, stroke=0, fill=0)
    c.setFillColor(WATER); c.circle(cx, cy, r, stroke=0, fill=1)
    lon0, lat0 = center
    for rings in [LAND_RINGS] + ([LAKE_RINGS] if lakes else []):
        is_lake = rings is LAKE_RINGS
        for ring, bb in rings:
            # quick reject: ring center too far from view center
            clon, clat = (bb[0]+bb[2])/2, (bb[1]+bb[3])/2
            if proj.to3d(clon, clat)[2] < -0.55 and (bb[2]-bb[0]) < 60: continue
            # densify edges so long polygon chords (antimeridian) follow the sphere
            dense = []
            for (ax, ay), (bx, by) in zip(ring, ring[1:] + ring[:1]):
                dlon = bx - ax
                if dlon > 180: bx -= 360
                elif dlon < -180: bx += 360
                steps = max(1, int(max(abs(bx-ax), abs(by-ay)) / 2.0))
                for k in range(steps):
                    dense.append((ax + (bx-ax)*k/steps, ay + (by-ay)*k/steps))
            poly3 = _clip_front([proj.to3d(px, py) for px, py in dense])
            if len(poly3) < 3: continue
            pts = [(cx+px*r, cy+py*r) for px, py, pz in poly3]
            p, ok = _path(c, pts, min_dist=0.6)
            if ok:
                c.setFillColor(WATER if is_lake else LAND)
                c.setStrokeColor(SHORE); c.setLineWidth(shore_lw if not is_lake else shore_lw*0.8)
                c.setLineJoin(1); c.drawPath(p, stroke=1, fill=1)
    c.restoreState()
    c.setStrokeColor(SHORE); c.setLineWidth(2.2); c.circle(cx, cy, r, stroke=1, fill=0)
    return proj

def arrow(c, x1, y1, x2, y2, color=NAVY, lw=3, head=11):
    c.setStrokeColor(color); c.setFillColor(color); c.setLineWidth(lw); c.setLineCap(1)
    c.line(x1, y1, x2, y2)
    ang = math.atan2(y2-y1, x2-x1)
    p = c.beginPath(); p.moveTo(x2, y2)
    p.lineTo(x2-head*math.cos(ang-0.42), y2-head*math.sin(ang-0.42))
    p.lineTo(x2-head*math.cos(ang+0.42), y2-head*math.sin(ang+0.42))
    p.close(); c.drawPath(p, stroke=0, fill=1)

def star(c, cx, cy, r=11, fill=GOLD):
    p = c.beginPath()
    for i in range(10):
        ang = math.pi/2 + i*math.pi/5
        rr = r if i % 2 == 0 else r*0.45
        x, y = cx+rr*math.cos(ang), cy+rr*math.sin(ang)
        p.moveTo(x, y) if i == 0 else p.lineTo(x, y)
    p.close()
    c.setFillColor(fill); c.setStrokeColor(HexColor("#9A7414")); c.setLineWidth(1.4)
    c.drawPath(p, stroke=1, fill=1)


def target_dot(c, x, y, r=7.5, ring=2.6, lw=2.2):
    """High-contrast dot: white ring, dark outline, red center (grayscale-safe)."""
    c.setFillColor(white); c.setStrokeColor(INK); c.setLineWidth(lw)
    c.circle(x, y, r+ring, stroke=1, fill=1)
    c.setFillColor(RED); c.circle(x, y, r, stroke=0, fill=1)
    c.setFillColor(white); c.circle(x, y, 2.2, stroke=0, fill=1)

def africa_ring():
    """Full outline of Africa from the Afro-Eurasia land ring: the contiguous
    coastline from Suez around the continent to the Mediterranean, closed
    across the Sinai. Madagascar is a separate ring and stays unhighlighted."""
    ring = max((r for r, bb in LAND_RINGS), key=len)
    def nearest(pt):
        return min(range(len(ring)),
                   key=lambda i: (ring[i][0]-pt[0])**2 + (ring[i][1]-pt[1])**2)
    i = nearest((32.47, 29.93))   # Suez
    j = nearest((32.53, 31.10))   # Mediterranean coast at Sinai
    return ring[i:j+1]

def draw_africa_globe(c, x, y, w, h):
    """Small globe showing the full outline of Africa, highlighted in gold."""
    c.saveState()
    clip = c.beginPath(); clip.roundRect(x, y, w, h, 14)
    c.clipPath(clip, stroke=0, fill=0)
    c.setFillColor(HexColor("#EAF3FA")); c.rect(x, y, w, h, stroke=0, fill=1)
    c.restoreState()
    cx, cy, r = x + w/2, y + h/2, h/2 - 4
    proj = draw_globe(c, cx, cy, r, (20, 8), stand=False, shore_lw=1.1)
    pts = [proj(lon, lat) for lon, lat in africa_ring()]
    pts = [pt for pt in pts if pt]
    c.saveState()
    clip = c.beginPath(); clip.circle(cx, cy, r)
    c.clipPath(clip, stroke=0, fill=0)
    path, ok = _path(c, pts, min_dist=0.35)
    if ok:
        c.setFillColor(GOLD); c.setStrokeColor(HexColor("#8A5A00")); c.setLineWidth(2.0)
        c.setLineJoin(1); c.drawPath(path, stroke=1, fill=1)
    c.restoreState()
    c.setStrokeColor(SHORE); c.setLineWidth(2.2); c.circle(cx, cy, r, stroke=1, fill=0)
    c.roundRect(x, y, w, h, 14, stroke=1, fill=0)
    return proj

def river_points(proj, name, bbox):
    segs=[]
    for line in RIVERS.get(name, []):
        seg=[proj(lon,lat) for lon,lat in line if bbox[0]-1<=lon<=bbox[2]+1 and bbox[1]-1<=lat<=bbox[3]+1]
        if len(seg)>1: segs.append(seg)
    return segs

def draw_river_channel(c, proj, name, bbox, rect):
    """Wide white river channel with dark banks, easy to color blue.
    Ends at the coast because the centerline ends at the mouth."""
    x,y,w,h=rect
    c.saveState(); clip=c.beginPath(); clip.roundRect(x,y,w,h,14); c.clipPath(clip,stroke=0,fill=0)
    for seg in river_points(proj,name,bbox):
        for lw,col in [(12,SHORE),(8,white)]:
            path,ok=_path(c,seg,close=False,min_dist=0.5)
            if ok:
                c.setStrokeColor(col); c.setLineWidth(lw); c.setLineCap(1); c.setLineJoin(1)
                c.drawPath(path,stroke=1,fill=0)
    c.restoreState()
    c.setStrokeColor(SHORE); c.setLineWidth(2.2); c.roundRect(x,y,w,h,14,stroke=1,fill=0)

# ---------- teaching book ----------
def t_head(c, title, page):
    c.setFillColor(TEAL); c.rect(0, H-14, W, 14, stroke=0, fill=1)
    c.setFillColor(NAVY)
    size = 28
    while stringWidth(title, "Helvetica-Bold", size) > 520 and size > 20: size -= 1
    c.setFont("Helvetica-Bold", size)
    c.drawCentredString(W/2, H-64, title)
    footer(c, str(page))

def t_body(c, lines, y=170):
    for text, bold in lines:
        y = wrap(c, text, 56, y, 500, "Helvetica-Bold" if bold else "Helvetica",
                 17, 23, INK, "center")
        y -= 12
    return y

def teach_pages():
    pages = []
    def p1(c):  # Cover: recognizable globe + flat map (the Americas)
        c.setFillColor(TEAL); c.rect(0, H-14, W, 14, stroke=0, fill=1)
        draw_logo(c, 40, H-86)
        wrap(c, "Land and Water on Maps and Globes", 46, H-146, 520,
             "Helvetica-Bold", 34, 40, NAVY, "center")
        c.setFillColor(TEAL_DARK); c.setFont("Helvetica-Bold", 17)
        c.drawCentredString(W/2, H-236, "Finding Islands, Lakes, and Oceans")
        draw_globe(c, 168, 352, 112, (-92, 24), stand=True)
        draw_flat(c, 300, 252, 262, 212, (-168, -38, -52, 70), shore_lw=1.4, cover=True)
        chip(c, "globe", 168, 196, fill=TEAL_DARK, size=14)
        chip(c, "map", 431, 216, fill=TEAL_DARK, size=14)
        wrap(c, "The same land and water, shown two ways.", 56, 140, 500,
             "Helvetica-Bold", 17, 23, INK, "center")
        footer(c, "1")
    pages.append(p1)

    def p2(c):  # Where Land Meets Water: real Florida coastline
        t_head(c, "Where Land Meets Water", 2)
        proj = draw_flat(c, 56, 300, 500, 372, (-89.8, 22.5, -74.7, 32.5), shore_lw=2.2, cover=True)
        lx, ly = proj(-81.7, 28.6)
        halo_text(c, "land", lx, ly, size=19, color=LAND_D)
        wx, wy = proj(-77.6, 25.6)
        halo_text(c, "ocean water", wx, wy, size=17, color=WATER_D)
        gx, gy = proj(-86.6, 25.2)
        halo_text(c, "ocean water", gx, gy, size=17, color=WATER_D)
        sx, sy = proj(-80.05, 26.75)   # Florida east coast shoreline
        label(c, "shoreline", sx, sy, sx+86, sy+58, color=RED, size=18)
        # trace a short piece of coast in red
        # Red highlight is the actual Natural Earth coastline polyline for
        # Florida's east coast, so it follows the shoreline exactly.
        coast = [proj(lon, lat) for lon, lat in
                 coast_segment((-80.650098, 28.180908), (-80.126367, 25.833496))]
        c.setStrokeColor(RED); c.setLineWidth(4); c.setLineCap(1); c.setLineJoin(1)
        p, ok = _path(c, coast, close=False, min_dist=0.5)
        if ok: c.drawPath(p, stroke=1, fill=0)
        t_body(c, [("The shoreline is where the land and the water meet.", True),
                   ("Follow the shoreline. Land is on one side. Water is on the other.", False)], y=238)
    pages.append(p2)

    def p3(c):  # Looking at a Globe: two views
        t_head(c, "Looking at a Globe", 3)
        draw_globe(c, 165, 452, 118, (-92, 22), stand=True)
        draw_globe(c, 447, 452, 118, (112, 16), stand=True)
        # curved turn arrow between the globes
        c.setStrokeColor(TEAL_DARK); c.setLineWidth(3.4); c.setLineCap(1)
        p = c.beginPath(); p.arc(246, 520, 366, 640, startAng=160, extent=-140)
        c.drawPath(p, stroke=1, fill=0)
        arrow(c, 356, 566, 372, 548, color=TEAL_DARK, lw=3.4, head=13)
        halo_text(c, "turn the globe", W/2, 648, size=16, color=TEAL_DARK)
        chip(c, "this side", 165, 286, fill=TEAL_DARK)
        chip(c, "the other side", 447, 286, fill=TEAL_DARK)
        t_body(c, [("A globe is a round model of Earth.", True),
                   ("We see one side at a time. Turn the globe to see the other side.", False)], y=226)
    pages.append(p3)

    def p4(c):  # Reading a Flat Map: key, shoreline, zoom
        t_head(c, "Reading a Flat Map", 4)
        proj = draw_flat(c, 56, 404, 500, 268, (-126, 20, -58, 50), shore_lw=1.6, cover=True)
        # key
        kx, ky = 74, 618
        c.setFillColor(white); c.setStrokeColor(SHORE); c.setLineWidth(1.6)
        c.roundRect(kx, ky-58, 132, 76, 10, stroke=1, fill=1)
        c.setFillColor(INK); c.setFont("Helvetica-Bold", 14); c.drawString(kx+12, ky+2, "Key")
        c.setFillColor(LAND); c.setStrokeColor(SHORE)
        c.roundRect(kx+12, ky-26, 30, 18, 4, stroke=1, fill=1)
        c.setFillColor(INK); c.setFont("Helvetica-Bold", 14); c.drawString(kx+50, ky-21, "land")
        c.setFillColor(WATER)
        c.roundRect(kx+12, ky-50, 30, 18, 4, stroke=1, fill=1)
        c.setFillColor(INK); c.drawString(kx+50, ky-45, "water")
        # zoom box around the Great Lakes
        zx0, zy0 = proj(-93, 40.5); zx1, zy1 = proj(-75, 49.5)
        c.setStrokeColor(RED); c.setLineWidth(3); c.setDash(7, 5)
        c.roundRect(zx0, zy0, zx1-zx0, zy1-zy0, 8, stroke=1, fill=0)
        c.setDash()
        # zoomed inset
        draw_flat(c, 56, 196, 268, 168, (-94.2, 40.5, -73.8, 49.5), shore_lw=1.9, cover=True)
        c.setStrokeColor(RED); c.setLineWidth(3)
        c.roundRect(56, 196, 268, 168, 14, stroke=1, fill=0)
        c.setStrokeColor(RED); c.setLineWidth(2); c.setDash(5, 4)
        c.line(zx0, zy0, 90, 364); c.line(zx1, zy0, 300, 364)
        c.setDash()
        halo_text(c, "zoomed in", 190, 172, size=15, color=RED)
        wrap(c, "Use the key. On this map, land is pale and water is darker. "
                "Follow the shoreline to tell them apart. "
                "A map can zoom in on one area to show it bigger.",
             348, 330, 212, "Helvetica", 16, 22, INK, "left")
        t_body(c, [("Point to land. Point to water. Point to a lake in the zoomed map.", False)], y=118)
    pages.append(p4)

    def p5(c):  # Island and Continent: Madagascar beside Africa
        t_head(c, "Island and Continent", 5)
        proj = draw_flat(c, 56, 262, 500, 410, (8.1, -36, 58.9, 4), shore_lw=2.0, cover=True)
        ax, ay = proj(24, -8)
        halo_text(c, "continent", ax, ay, size=19, color=LAND_D)
        halo_text(c, "Africa", ax, ay-26, size=15, color=LAND_D)
        ix, iy = proj(46.8, -19.2)
        label(c, "island", ix, iy, ix-78, iy+84, color=HexColor("#9A7414"), size=19)
        halo_text(c, "Madagascar", ix-78, iy+58, size=15, color=HexColor("#9A7414"))
        ox, oy = proj(40.5, -31)
        halo_text(c, "ocean water", ox, oy, size=16, color=WATER_D)
        # dashed ring in the water around Madagascar
        cx, cy = proj(46.9, -19.0)
        c.setStrokeColor(WATER_D); c.setLineWidth(2.6); c.setDash(8, 6)
        c.ellipse(cx-52, cy-118, cx+52, cy+118, stroke=1, fill=0)
        c.setDash()
        t_body(c, [("An island is land with water all around it.", True),
                   ("A continent is a very large land area. "
                    "Madagascar is an island near the continent of Africa.", False)], y=206)
    pages.append(p5)

    def p6(c):  # River, Lake, and Ocean: Mississippi, Lake Superior, Atlantic
        t_head(c, "River, Lake, and Ocean", 6)
        proj = draw_flat(c, 56, 252, 500, 420, (-103.5, 23, -62.5, 50.5),
                         rivers=("Mississippi",), shore_lw=1.9, river_lw=4.2, cover=True)
        # flow arrow along the lower Mississippi, pointing to the coast
        fx1, fy1 = proj(-91.21, 33.58); fx2, fy2 = proj(-91.0, 30.9)
        arrow(c, fx1-16, fy1, fx2-16, fy2, color=WATER_D, lw=3.6, head=14)
        rx, ry = proj(-89.78, 35.81)  # on the Mississippi centerline
        label(c, "river", rx, ry, rx-88, ry+6, color=WATER_D, size=19)
        halo_text(c, "Mississippi River", rx-88, ry-20, size=14, color=WATER_D)
        lx, ly = proj(-88.2, 47.3)
        halo_text(c, "lake", lx, ly+8, size=19, color=WATER_D)
        halo_text(c, "Lake Superior", lx, ly-18, size=14, color=WATER_D)
        ox, oy = proj(-71.5, 33.5)
        halo_text(c, "ocean", ox, oy, size=19, color=WATER_D)
        halo_text(c, "Atlantic Ocean", ox, oy-26, size=14, color=WATER_D)
        gx, gy = proj(-87.5, 25.6)
        halo_text(c, "Gulf of Mexico", gx, gy, size=14, color=WATER_D)
        t_body(c, [("A river flows across the land. The Mississippi River flows into the Gulf of Mexico.", True),
                   ("A lake is water with land around it. "
                    "An ocean is a very large body of water.", False)], y=196)
    pages.append(p6)

    def p7(c):  # The Same Place, Two Ways: Cuba on globe and map
        t_head(c, "The Same Place, Two Ways", 7)
        gproj = draw_globe(c, 168, 478, 112, (-79, 21), stand=True)
        mproj = draw_flat(c, 316, 404, 252, 168, (-90.6, 13.5, -66.4, 28.5), shore_lw=1.9, cover=True)
        # Small star offshore with a short pointer to Cuba on both views,
        # so the long, thin shape stays fully visible and easy to locate.
        for proj, cuba, off in [(gproj, (-77.8, 21.7), (14, 17)),
                                (mproj, (-78.8, 22.1), (15, 21))]:
            cx, cy = proj(*cuba)
            sx, sy = cx + off[0], cy + off[1]
            arrow(c, sx, sy - 5, cx + 2, cy + 2,
                  color=HexColor("#7A5A00"), lw=2.6, head=7)
            star(c, sx, sy, 6.5)
        chip(c, "round globe", 168, 318, fill=TEAL_DARK)
        chip(c, "flat map", 442, 368, fill=TEAL_DARK)
        halo_text(c, "island: Cuba", 442, 330, size=16, color=HexColor("#9A7414"))
        wrap(c, "Follow the pointer from the small star to the island of Cuba on both. "
                "Find Cuba on the globe. It is the long, thin island. "
                "Now find the same long, thin shape on the flat map. "
                "The ocean is next to it on both.",
             56, 272, 500, "Helvetica", 16.5, 23, INK, "center")
        t_body(c, [("Point to the island on both. Point to the ocean on both.", False)], y=176)
    pages.append(p7)

    def p8(c):  # Use Your Map Clues: island vs lake by following shoreline
        t_head(c, "Use Your Map Clues", 8)
        # Panel A: Borneo, land with water all around
        # Zoomed out so all of Borneo shows with a visible band of water
        # around it; bbox aspect matches the panel so cover does not crop.
        pa = draw_flat(c, 46, 372, 252, 285, (107.7, -5.6, 119.9, 8.2),
                       shore_lw=2.0, cover=True, whole_rings_only=True)
        ix, iy = pa(114.0, 1.2)
        label(c, "island", ix, iy, ix-84, iy-92, color=HexColor("#9A7414"), size=18)
        halo_text(c, "Borneo", ix-84, iy-118, size=13.5, color=HexColor("#9A7414"))
        # Panel B: Lake Titicaca, one closed shoreline to trace all the way around
        pb = draw_flat(c, 314, 372, 252, 285, (-70.6, -16.9, -68.2, -14.8),
                       shore_lw=2.0, cover=True)
        lx, ly = pb(-69.4, -15.85)
        label(c, "lake", lx, ly, lx+64, ly-92, color=WATER_D, size=18)
        halo_text(c, "Lake Titicaca", lx+64, ly-118, size=13.5, color=WATER_D)
        chip(c, "land in the water", 172, 338, fill=HexColor("#9A7414"))
        chip(c, "water in the land", 440, 338, fill=WATER_D)
        wrap(c, "Follow the shoreline all the way around. "
                "If water is all around the land, it is an island. "
                "If land is all around the water, it is a lake.",
             56, 288, 500, "Helvetica-Bold", 16.5, 23, INK, "center")
        t_body(c, [("Now find land and water in the practice pages.", False)], y=194)
    pages.append(p8)
    return pages

# ---------- practice ----------
def header(c, focus, subtitle, page_label, fields=True):
    c.setFillColor(TEAL); c.rect(0, H-14, W, 14, stroke=0, fill=1)
    draw_logo(c, 40, H-86)
    c.setStrokeColor(TEAL_DARK); c.setLineWidth(1); c.line(210, H-46, 210, H-106)
    c.setFillColor(TEAL); c.setFont("Helvetica-Bold", 22); c.drawString(229, H-63, "Land and Water:")
    size = 30
    while stringWidth(focus, "Helvetica-Bold", size) > 343 and size > 18: size -= 0.5
    c.setFont("Helvetica-Bold", size); c.drawString(229, H-98, focus)
    c.setFillColor(INK); c.setFont("Helvetica", 11.5); c.drawString(229, H-116, subtitle)
    c.setStrokeColor(TEAL); c.setLineWidth(1.4); c.line(40, H-131, W-40, H-131)
    if fields:
        c.setFillColor(INK); c.setFont("Helvetica-Bold", 11); c.drawString(40, H-160, "Name:")
        c.setStrokeColor(BORDER); c.setLineWidth(0.9); c.line(77, H-163, 315, H-163)
        c.drawString(430, H-160, "Date:"); c.line(463, H-163, W-40, H-163)
    footer(c, page_label)

def prompt(c, text, y=600, size=16.5):
    return wrap(c, text, 40, y, 532, "Helvetica-Bold", size, 22, INK, "center")

# Fresh real examples for practice (different from teaching pages)
CARDS = [  # (bbox, rivers, answer, cover, dot lon/lat)  P1 order
    ((42, -26.5, 51.5, -11), (), "land", False, (46.8, -19.0)),        # Madagascar island
    ((30.3, -3.6, 35.7, 1.1), (), "water", True, (33.0, -1.0)),        # Lake Victoria
    ((-92.5, 30, -88, 35), ("Mississippi",), "water", True, (-91.05, 32.35)),  # river (zoomed)
    ((112, -39.5, 154, -10), (), "land", False, (134.0, -25.0)),       # Australia continent
    ((-42, -12, -8, 14), (), "water", True, (-25.0, 0.0)),             # Atlantic Ocean
    ((-85.5, 19.5, -73.5, 23.8), (), "land", False, (-76.4, 20.6)),    # Cuba island, dot well inside widest part
]

def practice_pages():
    pages = []
    def p1(c):
        header(c, "Land or Water?", "Look at the dot on each map.", "Practice Page 1")
        prompt(c, "Look at the dot. Is it on land or water? Circle your answer.", y=598, size=15.5)
        for i, (bbox, rivers, ans, cover, dot) in enumerate(CARDS):
            col, row = i % 3, i // 3
            x = 46 + col*178; y = 356 - row*238
            proj = draw_flat(c, x, y, 162, 158, bbox, rivers=rivers, shore_lw=1.7, river_lw=3.4, cover=cover)
            if rivers:
                # Widen the river locally around the dot so the target is clear.
                near = []
                for line in RIVERS.get(rivers[0], []):
                    near += [proj(lon, lat) for lon, lat in line
                             if abs(lon-dot[0]) < 0.55 and abs(lat-dot[1]) < 0.6]
                if len(near) > 1:
                    c.saveState(); clip = c.beginPath(); clip.roundRect(x, y, 162, 158, 14)
                    c.clipPath(clip, stroke=0, fill=0)
                    path, ok = _path(c, near, close=False, min_dist=0.4)
                    if ok:
                        c.setStrokeColor(RIVER); c.setLineWidth(10); c.setLineCap(1); c.setLineJoin(1)
                        c.drawPath(path, stroke=1, fill=0)
                    c.restoreState()
                    c.setStrokeColor(SHORE); c.setLineWidth(2.2)
                    c.roundRect(x, y, 162, 158, 14, stroke=1, fill=0)
            dx, dy = proj(*dot)
            # Cuba is narrow: a slightly smaller dot stays clear of both shorelines.
            target_dot(c, dx, dy, r=5.2, ring=1.4, lw=1.6) if i == 5 else target_dot(c, dx, dy)
            for j, word in enumerate(["land", "water"]):
                cx = x + 40 + j*82
                c.setStrokeColor(NAVY); c.setLineWidth(1.6)
                c.roundRect(cx-36, y-46, 72, 34, 17, fill=0, stroke=1)
                c.setFillColor(INK); c.setFont("Helvetica-Bold", 15)
                c.drawCentredString(cx, y-35, word)
    pages.append(p1)

    def p2(c):  # Color South America (fresh), Amazon river ends at coast
        header(c, "Land and Water on a Map", "Color the land and the water.", "Practice Page 2")
        prompt(c, "Color the land green. Color the water blue. Color the river blue too.", y=600, size=15.5)
        c.setFillColor(LAND); c.roundRect(150, 540, 34, 24, 6, stroke=0, fill=1)
        c.setStrokeColor(SHORE); c.roundRect(150, 540, 34, 24, 6, fill=0, stroke=1)
        c.setFillColor(INK); c.setFont("Helvetica-Bold", 16); c.drawString(192, 546, "land")
        c.setFillColor(WATER); c.roundRect(300, 540, 34, 24, 6, stroke=0, fill=1)
        c.setStrokeColor(SHORE); c.roundRect(300, 540, 34, 24, 6, fill=0, stroke=1)
        c.setFillColor(INK); c.drawString(342, 546, "water")
        bbox2 = (-82, -56, -33, 13)
        proj2 = draw_flat(c, 116, 118, 380, 404, bbox2,
                          colored=False, shore_lw=2.0)
        draw_river_channel(c, proj2, "Amazonas", bbox2, (116, 118, 380, 404))
        rx, ry = proj2(-62, -3.2)
        halo_text(c, "river", rx, ry+18, size=15, color=WATER_D)
        wrap(c, "Say it: This is land. This is water.", 40, 88, 532,
             "Helvetica-Bold", 16, 21, TEAL_DARK, "center")
    pages.append(p2)

    def p3(c):  # Globe: Africa and Europe view, Madagascar island
        header(c, "Land and Water on a Globe", "Point to land, water, and an island.", "Practice Page 3")
        prompt(c, "Point to each one on the globe.", y=600)
        draw_globe(c, W/2, 372, 162, (18, 16), stand=True)
        items = ["1. Point to the land.", "2. Point to the water.", "3. Point to an island."]
        y = 126
        for it in items:
            c.setFillColor(INK); c.setFont("Helvetica-Bold", 17); c.drawString(150, y, it); y -= 34
    pages.append(p3)

    def p4(c):  # Match real examples, shuffled words
        header(c, "Match the Words", "Draw a line from each picture to its word.", "Practice Page 4")
        prompt(c, "Match each picture to its word.", y=600)
        pics = [((27.9, -4.0, 38.1, 1.17), (), True),          # lake Victoria, full shoreline
                (None, (), True),                                # continent: small globe, full Africa highlighted
                ((-42, -12, -8, 14), (), True),                # ocean Atlantic
                ((-26, 62.8, -11, 67.2), (), False),           # island Iceland, one island
                ((-72, -8, -48, 3), ("Amazonas",), True)]      # river Amazon
        words = ["river", "island", "lake", "continent", "ocean"]
        for i, (bbox, rivers, cover) in enumerate(pics):
            y = 452 - i*88
            if bbox is None:
                draw_africa_globe(c, 70, y, 150, 76)
            else:
                draw_flat(c, 70, y, 150, 76, bbox, rivers=rivers, shore_lw=1.5, river_lw=3.0, cover=cover)
            c.setFillColor(NAVY); c.circle(248, y+38, 6, stroke=0, fill=1)
        for i, word in enumerate(words):
            y = 452 - i*88
            c.setFillColor(NAVY); c.circle(364, y+38, 6, stroke=0, fill=1)
            c.setFillColor(CREAM); c.setStrokeColor(BORDER); c.setLineWidth(1.6)
            c.roundRect(386, y+8, 156, 60, 14, fill=1, stroke=1)
            c.setFillColor(INK); c.setFont("Helvetica-Bold", 19)
            c.drawCentredString(464, y+30, word)
        wrap(c, "Say one land word and one water word.", 40, 76, 532,
             "Helvetica-Bold", 16, 21, TEAL_DARK, "center")
    pages.append(p4)

    def p5(c):  # Final: Australia new map + new globe, Tasmania island
        header(c, "A New Map and Globe", "Find land and water on both.", "Practice Page 5")
        prompt(c, "Point to the land on both. Point to the water on both.", y=602, size=16)
        draw_flat(c, 46, 384, 262, 190, (111, -44, 155, -9.5), shore_lw=1.8)
        draw_globe(c, 442, 479, 96, (134, -26), stand=True)
        chip(c, "new map", 177, 350, fill=TEAL_DARK)
        chip(c, "new globe", 442, 350, fill=TEAL_DARK)
        items = ["Point to the same island on both.", "Point to the ocean.",
                 "Say it: This is land. This is water."]
        y = 292
        for it in items:
            c.setFillColor(PALE); c.roundRect(96, y-14, 420, 46, 12, stroke=0, fill=1)
            c.setFillColor(INK); c.setFont("Helvetica-Bold", 17); c.drawCentredString(W/2, y+1, it)
            y -= 66
    pages.append(p5)
    return pages

# ---------- guide ----------
def guide_heading(c, text, y):
    c.setFillColor(NAVY); c.setFont("Helvetica-Bold", 16); c.drawString(40, y, text)
    return y - 24

def guide_pages():
    pages = []
    def g1(c):
        header(c, "Parent Guide", "Land and Water on Maps and Globes", "Parent Guide Page 1", fields=False)
        y = 596
        y = guide_heading(c, "Read the teaching book first", y)
        y = wrap(c, "Read Land and Water on Maps and Globes with your child before the practice pages. "
                    "The maps and globes show real places. Land is solid ground. Water fills rivers, "
                    "lakes, and oceans. The shoreline is where land and water meet. A globe is a round "
                    "model of Earth, and a map shows land and water flat on a page. Maps can zoom in "
                    "on one area so small rivers and lakes are easier to see.", 40, y, 532, "Helvetica", 14, 20)
        y -= 14
        y = guide_heading(c, "Pointing and oral answers are welcome", y)
        y = wrap(c, "Oral responses are welcome on every page. Your child may say, tell, point, color, "
                    "or draw an answer instead of writing it. Pointing to land and water counts as answering.",
                 40, y, 532, "Helvetica", 14, 20)
        y -= 14
        y = guide_heading(c, "Words to use together", y)
        y = wrap(c, "Shoreline: where land and water meet. Island: land with water all around it. "
                    "Continent: a very large land area. River: water that flows across the land. "
                    "Lake: water with land around it. Ocean: a very large body of water.",
                 40, y, 532, "Helvetica", 14, 20)
        y -= 14
        y = guide_heading(c, "If you print in black and white", y)
        y = wrap(c, "Land prints pale and water prints darker, with a thick dark shoreline between "
                    "them, so land and water stay clear without color.", 40, y, 532, "Helvetica", 14, 20)
        draw_flat(c, 66, 76, 220, 158, (-90, 13.5, -67, 28.5), shore_lw=1.6)
        draw_globe(c, 442, 155, 80, (-79, 21))
        wrap(c, "Coastlines: Natural Earth (public domain).", 40, 60, 532,
             "Helvetica", 9.5, 13, MUTED, "left")
    pages.append(g1)

    def g2(c):
        header(c, "Parent Guide", "Answer key and talk prompts", "Parent Guide Page 2", fields=False)
        y = 596
        y = guide_heading(c, "Answer key", y)
        answers = [
            "Page 1, look at the dot on each map, left to right, top row then bottom row: "
            "land (dot on the island of Madagascar), water (dot in Lake Victoria), "
            "water (dot on the Mississippi River), land (dot on Australia), "
            "water (dot in the Atlantic Ocean), land (dot on the island of Cuba).",
            "Page 2: South America is land, so it is colored green. The ocean around it is water, "
            "so it is colored blue. The wide white river channel across the land is the Amazon "
            "River. It is water too, so color inside the channel blue. The river ends where it "
            "meets the ocean at the coast.",
            "Page 3: land is Africa and Europe. Water is the ocean around them. For an island, "
            "accept any correctly identified island: land with water all around it. Examples on "
            "this globe are Madagascar (below and to the right of Africa), Great Britain, "
            "Ireland, and Iceland.",
            "Page 4: lake map (Lake Victoria, full shoreline with land all around) to lake, "
            "continent picture (small globe with Africa highlighted in gold on the globe, showing its full outline; "
            "Africa is a very large land area) "
            "to continent, ocean map (Atlantic Ocean) to ocean, island map (Iceland, one island "
            "with water all around it) to island, river map (Amazon River) to river. "
            "Land words: island, continent. Water words: river, lake, ocean.",
            "Page 5: on both the new map and the new globe, Australia is land and the ocean around "
            "it is water. For the same island on both, the example answer is Tasmania, the smaller "
            "land below Australia, with water all around it on the map and on the globe. Accept "
            "any island your child points to on both views, and any clear land and water areas.",
        ]
        for a in answers:
            y = wrap(c, a, 40, y, 532, "Helvetica", 12.8, 17); y -= 6
        y -= 6
        y = guide_heading(c, "Optional extension: Michigan and the Great Lakes", y)
        y = wrap(c, "If you have a globe, atlas, or phone map, find Michigan together. Michigan is land. "
                    "The Great Lakes around it are water. Ask your child to point to the land and then "
                    "to the lake water, and to follow a shoreline with a finger. "
                    "Names do not need to be memorized.", 40, y, 532, "Helvetica", 14, 20)
        y -= 14
        y = guide_heading(c, "Comes later, not needed here", y)
        y = wrap(c, "Continent and ocean names, compass directions, and map scale come later. "
                    "For now, land and water on a map and on a globe is the whole goal.",
                 40, y, 532, "Helvetica", 14, 20)
    pages.append(g2)
    return pages

def build_pdf(path, pages):
    c = canvas.Canvas(path, pagesize=letter)
    for fn in pages:
        fn(c); c.showPage()
    c.save()

if __name__ == "__main__":
    build_pdf(os.path.join(OUT, "land-and-water-teaching-book-review-v7.pdf"), teach_pages())
    build_pdf(os.path.join(OUT, "land-and-water-practice-review-v7.pdf"), practice_pages())
    build_pdf(os.path.join(OUT, "land-and-water-parent-guide-review-v7.pdf"), guide_pages())
    print("built v7")
