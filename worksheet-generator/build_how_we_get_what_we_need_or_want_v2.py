"""Build Grade 1 Economics pack: How Do We Get What We Need or Want? Review v2."""
from pathlib import Path
from PIL import Image
from reportlab.lib.colors import HexColor, white
from reportlab.lib.pagesizes import letter
from reportlab.lib.utils import ImageReader
from reportlab.pdfbase.pdfmetrics import stringWidth
from reportlab.pdfgen import canvas

W, H = letter
ROOT = Path(__file__).parent
ILL = ROOT / "illustrations"
OUT = ROOT / "review-v2"
NW = Path.home() / "workspace/simplelearningresources/worksheet-generator/assets/needs-wants"

TEAL = HexColor("#007C70"); TEAL_DARK = HexColor("#005F57"); INK = HexColor("#202A33")
MUTED = HexColor("#55606C"); BORDER = HexColor("#B9D7D2"); PALE = HexColor("#F2FAF8")
GOLD = HexColor("#F4B63E"); CREAM = HexColor("#FFF8EA"); CORAL = HexColor("#E98779")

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
    pdf.setFillColor(TEAL); pdf.setFont("Helvetica-Bold", 17)
    pdf.drawString(229, H-60, "How Do We Get What We Need or Want?")
    pdf.setFont("Helvetica-Bold", 27)
    pdf.drawString(229, H-92, focus)
    pdf.setFillColor(INK); pdf.setFont("Helvetica", 12)
    pdf.drawString(229, H-112, subtitle)
    pdf.setStrokeColor(TEAL); pdf.setLineWidth(1.6); pdf.line(40, H-128, W-40, H-128)
    if not fields:
        return
    pdf.setFillColor(MUTED); pdf.setFont("Helvetica", 11)
    pdf.drawString(40, H-150, "Name:")
    pdf.setStrokeColor(BORDER); pdf.setLineWidth(1); pdf.line(82, H-152, 300, H-152)
    pdf.drawString(330, H-150, "Date:")
    pdf.line(368, H-152, W-40, H-152)
    if page_no:
        pdf.setFont("Helvetica", 9); pdf.setFillColor(MUTED)
        pdf.drawRightString(W-40, 26, f"Page {page_no} of 5")

def wrap(pdf, text, x, y, width, font="Helvetica", size=14, leading=19, color=INK, align="left"):
    pdf.setFont(font, size); pdf.setFillColor(color)
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if stringWidth(t, font, size) <= width: cur = t
        else: lines.append(cur); cur = w
    if cur: lines.append(cur)
    for ln in lines:
        if align == "center": pdf.drawCentredString(x + width/2, y, ln)
        else: pdf.drawString(x, y, ln)
        y -= leading
    return y

def teach_box(pdf, x, y_top, w, text, h=58):
    pdf.setFillColor(PALE); pdf.setStrokeColor(BORDER); pdf.setLineWidth(1.2)
    pdf.roundRect(x, y_top-h, w, h, 10, fill=1, stroke=1)
    wrap(pdf, text, x+16, y_top-24, w-32, "Helvetica-Bold", 14.5, 20, TEAL_DARK, "center")
    return y_top-h

def picture(pdf, path, x, y, w, h, fit="cover"):
    """Draw image into box with border."""
    im = Image.open(path); iw, ih = im.size
    scale = (min if fit=="contain" else max)(w/iw, h/ih); dw, dh = iw*scale, ih*scale
    if fit=="contain":
        pdf.setFillColor(HexColor("#FFFDF6")); pdf.roundRect(x,y,w,h,10,fill=1,stroke=0)
    pdf.saveState()
    p = pdf.beginPath(); p.roundRect(x, y, w, h, 10); pdf.clipPath(p, stroke=0, fill=0)
    pdf.drawImage(ImageReader(str(path)), x-(dw-w)/2, y-(dh-h)/2, dw, dh)
    pdf.restoreState()
    pdf.setStrokeColor(BORDER); pdf.setLineWidth(1.4)
    pdf.roundRect(x, y, w, h, 10, fill=0, stroke=1)

def choice_pill(pdf, cx, y, label):
    w = stringWidth(label, "Helvetica-Bold", 15) + 34
    pdf.setStrokeColor(TEAL); pdf.setLineWidth(1.4); pdf.setFillColor(white)
    pdf.roundRect(cx-w/2, y-13, w, 34, 17, fill=1, stroke=1)
    pdf.setFillColor(INK); pdf.setFont("Helvetica-Bold", 15)
    pdf.drawCentredString(cx, y, label)

def write_line(pdf, x, y, w):
    pdf.setStrokeColor(BORDER); pdf.setLineWidth(1.1); pdf.line(x, y, x+w, y)

# ---------------- Page 1 ----------------
def page1(pdf):
    header(pdf, "Who Makes It? Who Uses It?", "Circle the producer. Then circle the consumer.", 1)
    y = teach_box(pdf, 40, 612, 532,
        "A producer makes or provides something. A consumer buys or uses it.", 52)
    # two scene cards
    # Choice order left to right; barber scene flipped vs baker so no positional pattern
    for i, (img, cap, prod, cons) in enumerate([
        ("econ-baker-customer.jpg", "The baker makes bread to sell.", "baker", "customer"),
        ("econ-barber-customer.jpg", "The barber cuts hair for people.", "customer", "barber"),
    ]):
        x = 40 + i*272
        picture(pdf, ILL/img, x, 330, 260, 205)
        wrap(pdf, cap, x, 312, 260, "Helvetica", 13.5, 17, INK, "center")
        pdf.setFillColor(INK); pdf.setFont("Helvetica-Bold", 14.5)
        pdf.drawCentredString(x+130, 282, "Who is the producer?")
        choice_pill(pdf, x+68, 248, prod); choice_pill(pdf, x+192, 248, cons)
        pdf.setFont("Helvetica-Bold", 14.5)
        pdf.drawCentredString(x+130, 212, "Who is the consumer?")
        choice_pill(pdf, x+68, 178, prod); choice_pill(pdf, x+192, 178, cons)
    pdf.setFillColor(CREAM); pdf.setStrokeColor(GOLD); pdf.setLineWidth(1.2)
    pdf.roundRect(40, 58, 532, 84, 10, fill=1, stroke=1)
    wrap(pdf, "You can be both! You are a consumer when you eat bread. "
              "You are a producer when you make a card for someone.",
         60, 118, 492, "Helvetica-Bold", 15, 21, INK, "center")
    pdf.showPage()

# ---------------- Page 2 ----------------
def page2(pdf):
    header(pdf, "What Does This Family Use?", "Goods are things. Services are help from people.", 2)
    picture(pdf, ILL/"econ-family-groceries.jpg", 40, 458, 260, 154)
    wrap(pdf, "This family uses goods and services every week. "
              "Look at each picture. Circle G for a good or S for a service.",
         320, 590, 252, "Helvetica", 15, 21)
    items = [("nw-needs-food.jpg","food"), ("nw-s-bus.jpg","bus ride"),
             ("nw-needs-clothes.jpg","clothes"), ("nw-s-doctor.jpg","doctor visit"),
             ("nw-c-book.jpg","book"), ("nw-s-mail.jpg","mail delivery")]
    for i, (img, label) in enumerate(items):
        col, row = i % 3, i // 3
        x = 40 + col*180; y = 368 - row*124
        picture(pdf, NW/img, x, y, 160, 62, fit='contain')
        pdf.setFillColor(INK); pdf.setFont("Helvetica-Bold", 13.5)
        pdf.drawCentredString(x+80, y-18, label)
        for j, letter in enumerate("GS"):
            cx = x+58+j*44
            pdf.setStrokeColor(TEAL); pdf.setLineWidth(1.3); pdf.setFillColor(white)
            pdf.circle(cx, y-42, 13, fill=1, stroke=1)
            pdf.setFillColor(INK); pdf.setFont("Helvetica-Bold", 13)
            pdf.drawCentredString(cx, y-46.5, letter)
    pdf.setFillColor(INK); pdf.setFont("Helvetica-Bold", 15)
    pdf.drawString(40, 162, "Tell how this family uses one good and one service.")
    pdf.setFont("Helvetica", 14.5)
    pdf.drawString(40, 130, "This family uses")
    write_line(pdf, 158, 128, 130)
    pdf.drawString(296, 130, "(a good) to")
    write_line(pdf, 382, 128, 190)
    pdf.drawString(40, 94, "This family uses")
    write_line(pdf, 158, 92, 130)
    pdf.drawString(296, 94, "(a service) to")
    write_line(pdf, 398, 92, 174)
    wrap(pdf, "Word help: eat, wear, read, ride, feel better, get letters.",
         40, 58, 532, "Helvetica-Oblique", 12.5, 16, MUTED, "center")
    pdf.showPage()

# ---------------- Page 3 ----------------
def page3(pdf):
    header(pdf, "I Cannot Have Both", "When there is not enough for everything, we must choose.", 3)
    picture(pdf, ILL/"econ-choose-one.jpg", 40, 408, 300, 204)
    wrap(pdf, "Mia has enough tokens for only one toy. "
              "She wants the kite and the ball. She cannot have both.",
         360, 588, 212, "Helvetica", 15.5, 22)
    pdf.setFillColor(CREAM); pdf.setStrokeColor(GOLD); pdf.setLineWidth(1.2)
    pdf.roundRect(360, 452, 212, 52, 10, fill=1, stroke=1)
    wrap(pdf, "Enough tokens for one toy", 372, 484, 188, "Helvetica-Bold", 13.5, 17, INK, "center")
    pdf.setFillColor(INK); pdf.setFont("Helvetica-Bold", 16)
    pdf.drawString(40, 372, "Circle what Mia should choose. Either choice can be right!")
    choice_pill(pdf, 150, 330, "the kite"); choice_pill(pdf, 330, 330, "the ball")
    pdf.setFont("Helvetica", 15)
    pdf.drawString(40, 282, "I choose")
    write_line(pdf, 108, 280, 170)
    pdf.drawString(286, 282, "because")
    write_line(pdf, 352, 280, 220)
    write_line(pdf, 40, 240, 532)
    pdf.setFillColor(PALE); pdf.setStrokeColor(BORDER)
    pdf.roundRect(40, 66, 532, 128, 10, fill=1, stroke=1)
    wrap(pdf, "Time can be scarce too. After school, there is time for only one. "
              "Circle your choice.", 60, 168, 492, "Helvetica-Bold", 14.5, 20, TEAL_DARK, "center")
    choice_pill(pdf, 170, 112, "draw a picture"); choice_pill(pdf, 420, 112, "ride a bike")
    pdf.showPage()

# ---------------- Page 4 ----------------
def page4(pdf):
    header(pdf, "Let's Trade", "Trading is swapping. Both people agree to the swap.", 4)
    # Panel A
    pdf.setFillColor(TEAL); pdf.setFont("Helvetica-Bold", 16)
    pdf.drawString(40, 600, "A swap that works")
    picture(pdf, ILL/"econ-swap-works.jpg", 40, 438, 250, 148)
    wrap(pdf, "Maya wants the teddy. Leo wants the toy car. They swap. Both are happy!",
         306, 566, 266, "Helvetica", 15, 21)
    pdf.setFont("Helvetica-Bold", 14.5); pdf.setFillColor(INK)
    pdf.drawString(306, 486, "Why did this swap work?")
    pdf.setFont("Helvetica", 14)
    pdf.drawString(306, 456, "It worked because")
    write_line(pdf, 306, 424, 266)
    # Panel B
    pdf.setFillColor(TEAL); pdf.setFont("Helvetica-Bold", 16)
    pdf.drawString(40, 388, "A swap that stops, and money helps")
    picture(pdf, ILL/"econ-play-money-helps.jpg", 40, 224, 250, 148)
    wrap(pdf, "Ben wants Ana's ball. Ana does not want Ben's sticker, so the swap stops. "
              "Ana agrees to trade her ball for Ben's play money. Ana can use the money to get something she wants.",
         306, 352, 266, "Helvetica", 14.5, 20)
    pdf.setFont("Helvetica-Bold", 14.5); pdf.setFillColor(INK)
    pdf.drawString(40, 196, "How did the play money help?")
    pdf.setFont("Helvetica", 14)
    pdf.drawString(40, 166, "The money helped because")
    write_line(pdf, 232, 164, 340)
    write_line(pdf, 40, 126, 532)
    wrap(pdf, "Money makes trading easier. People can trade even when they do not want the same things.",
         40, 92, 532, "Helvetica-Bold", 14, 19, TEAL_DARK, "center")
    pdf.showPage()

# ---------------- Page 5 ----------------
def page5(pdf):
    header(pdf, "Jobs Help Us All", "Draw a line from each job to what the worker provides.", 5)
    jobs = [("econ-farmer.jpg","farmer"), ("econ-bus-driver.jpg","bus driver"),
            ("econ-baker-customer.jpg","baker")]
    provides = [("ILL:econ-bread.jpg","bread to eat"), ("ILL:econ-vegetables.jpg","vegetables to eat"),
                ("nw-s-bus.jpg","a bus ride")]
    # provides order shuffled vs jobs: farmer->veg(2nd), driver->ride(3rd), baker->bread(1st)
    for i, (img, label) in enumerate(jobs):
        y = 492 - i*138
        picture(pdf, ILL/img, 40, y, 170, 104)
        pdf.setFillColor(INK); pdf.setFont("Helvetica-Bold", 15)
        pdf.drawString(224, y+44, label)
        pdf.setFillColor(TEAL); pdf.circle(316, y+52, 5, fill=1, stroke=0)
    for i, (img, label) in enumerate(provides):
        y = 492 - i*138
        pdf.setFillColor(TEAL); pdf.circle(356, y+52, 5, fill=1, stroke=0)
        picture(pdf, (ILL/img[4:]) if img.startswith('ILL:') else (NW/img), 372, y, 120, 104, fit='contain')
        pdf.setFillColor(INK); pdf.setFont("Helvetica-Bold", 14)
        wrap(pdf, label, 372, y-16, 120, "Helvetica-Bold", 13.5, 16, INK, "center")
    pdf.setFillColor(CREAM); pdf.setStrokeColor(GOLD)
    pdf.roundRect(40, 44, 532, 116, 10, fill=1, stroke=1)
    wrap(pdf, "People earn money for the goods and services they provide. "
              "The farmer provides vegetables. People pay money for the vegetables. "
              "That is how the farmer earns money.",
         58, 138, 496, "Helvetica-Bold", 14.5, 20, INK, "center")
    wrap(pdf, "Say it: How does the baker earn money?",
         58, 70, 496, "Helvetica-Bold", 15.5, 20, TEAL_DARK, "center")
    pdf.showPage()

# ---------------- Parent Guide ----------------
def guide(pdf):
    header(pdf, "Parent Guide", "Grade 1 Economics. Talk, choose, and trade together.", fields=False)
    y = 600
    y = wrap(pdf, "How to use this pack", 40, y, 532, "Helvetica-Bold", 17, 22, TEAL)
    y = wrap(pdf, "Talk through each page together. Reading the words aloud is fine. "
                  "Oral responses are welcome on every page. Your child may say, tell, "
                  "point, or draw an answer instead of writing it. "
                  "No coin counting is needed anywhere in this pack.",
             40, y-4, 532, "Helvetica", 14, 20)
    y -= 14
    y = wrap(pdf, "Words to use", 40, y, 532, "Helvetica-Bold", 17, 22, TEAL)
    for term, defn in [
        ("Producer:", "a person who makes or provides something."),
        ("Consumer:", "a person who buys or uses something."),
        ("Goods:", "things we can touch and use, like food, clothes, and books."),
        ("Services:", "help from people, like a haircut, a bus ride, or a doctor visit."),
        ("Trade:", "swapping with someone when both people agree."),
    ]:
        pdf.setFont("Helvetica-Bold", 14); pdf.setFillColor(INK)
        pdf.drawString(56, y, term)
        y = wrap(pdf, defn, 150, y, 422, "Helvetica", 14, 19)
        y -= 6
    y -= 8
    y = wrap(pdf, "Try a real swap first (Page 4)", 40, y, 532, "Helvetica-Bold", 17, 22, TEAL)
    y = wrap(pdf, "Pick two small toys or stickers. Swap them and ask: did we both get "
                  "something we wanted? Then try a swap one of you does not want. "
                  "Offer a few play coins instead and talk about how the coins can be "
                  "used later for something else. That is how money makes trading easier.",
             40, y-4, 532, "Helvetica", 14, 20)
    y -= 26
    pdf.setFillColor(CREAM); pdf.setStrokeColor(GOLD); pdf.setLineWidth(1.2)
    pdf.roundRect(40, y-104, 532, 104, 10, fill=1, stroke=1)
    wrap(pdf, "You will need: a pencil, two small toys or stickers for swapping, "
              "and a few play coins or tokens. Real coins work too, "
              "but counting them is not part of this pack.",
         58, y-30, 496, "Helvetica-Bold", 14.5, 21, INK, "center")
    pdf.showPage()
    header(pdf, "Parent Guide", "Answer key and page by page talk prompts", fields=False)
    y = 600
    rows = [
        ("Page 1. Who Makes It? Who Uses It?",
         "Producer: baker, then barber. Consumer: the customer both times. "
         "Ask your child to name a time they were a producer and a consumer."),
        ("Page 2. What Does This Family Use?",
         "Goods: food, clothes, book. Services: bus ride, doctor visit, mail delivery. "
         "Accept any sensible sentence for how the family uses one good and one service."),
        ("Page 3. I Cannot Have Both",
         "Either choice is correct with a reason. There is no wrong pick. "
         "Talk about other times we cannot have everything, like time or space."),
        ("Page 4. Let's Trade",
         "First swap worked because each child wanted what the other had. "
         "Ana agrees to trade her ball for Ben's play money. Money helped because "
         "Ana could use it for something she wanted."),
        ("Page 5. Jobs Help Us All",
         "Farmer provides vegetables, bus driver provides a bus ride, baker provides bread. "
         "Each worker earns money because people pay for what they provide. "
         "Say it answer: the baker provides bread, people pay money for the bread, "
         "and that is how the baker earns money."),
    ]
    for title, body in rows:
        y = wrap(pdf, title, 40, y, 532, "Helvetica-Bold", 15.5, 20, TEAL_DARK)
        y = wrap(pdf, body, 40, y-2, 532, "Helvetica", 14, 20)
        y -= 16
    wrap(pdf, "Keep it light and conversational. Oral answers, short answers, and drawings all count.",
         40, y, 532, "Helvetica-Oblique", 13, 18, MUTED, "center")
    pdf.showPage()

def build():
    OUT.mkdir(parents=True, exist_ok=True)
    from pypdf import PdfReader, PdfWriter
    import shutil
    names = ["p1-who-makes-it-who-uses-it","p2-what-does-this-family-use",
             "p3-i-cannot-have-both","p4-lets-trade","p5-jobs-help-us-all"]
    singles=[]
    for fn, name in zip((page1,page2,page3,page4,page5), names):
        out = OUT / f"how-we-get-what-we-need-or-want-{name}-v2.pdf"
        if name.startswith("p3"):
            shutil.copyfile(ROOT/"review-v1"/f"how-we-get-what-we-need-or-want-{name}-v1.pdf", out)
        else:
            pdf = canvas.Canvas(str(out), pagesize=letter)
            pdf.setTitle("How Do We Get What We Need or Want?")
            fn(pdf); pdf.save()
        singles.append(out)
    bundle = OUT / "how-we-get-what-we-need-or-want-review-v2.pdf"
    wtr = PdfWriter()
    for out in singles:
        wtr.add_page(PdfReader(str(out)).pages[0])
    with open(bundle,"wb") as f: wtr.write(f)
    g = OUT / "how-we-get-what-we-need-or-want-parent-guide-review-v2.pdf"
    pdf = canvas.Canvas(str(g), pagesize=letter)
    pdf.setTitle("Parent Guide: How Do We Get What We Need or Want?")
    guide(pdf); pdf.save()
    print("built", bundle, g)

if __name__ == "__main__":
    build()
