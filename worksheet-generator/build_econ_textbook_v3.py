#!/usr/bin/env python3
"""Grade 1 Economics textbook review v3. Final-review edits 2026-12-16: Page 7/8
deletions, Page 10 farmer sentence, standing footer with clickable domain."""
import os
from reportlab.lib.pagesizes import LETTER
from reportlab.lib.colors import HexColor, white
from reportlab.lib.utils import ImageReader
from reportlab.pdfgen import canvas
from reportlab.lib.styles import ParagraphStyle
from reportlab.platypus import Paragraph
from PIL import Image

BASE = os.path.dirname(os.path.abspath(__file__))
ILL = os.path.join(BASE, "illustrations")
OUT = os.path.join(BASE, "review-v3")
os.makedirs(OUT, exist_ok=True)
W, H = LETTER
NAVY = HexColor("#16365C")
TEAL = HexColor("#007C70")
BODY = HexColor("#202A33")
MUTED = HexColor("#6B7A88")
GOLD = HexColor("#F4B63E")

body_style = ParagraphStyle("body", fontName="Helvetica", fontSize=18, leading=27,
                            textColor=BODY, alignment=0, spaceAfter=6)

PAGES = [
    # (heading, image stem, body markup)
    ("Things We Need, Things We Want", "econ-book-needs-wants",
     "We all need food. We all need a home. We all need clothes. "
     "A toy is a want. A want is nice to have. We do not need it to live."),
    ("Makers and Helpers", "econ-book-makers-helpers",
     "Mr. Chen makes wooden toys. Toys are <b>goods</b>. Goods are things people make or grow. "
     "Dr. Patel checks teeth. Checking teeth is a <b>service</b>. A service is work that helps people. "
     "Mr. Chen and Dr. Patel are <b>producers</b>. A producer makes goods or gives services."),
    ("People Who Use Things", "econ-book-consumer",
     "A girl plays with a wooden toy. She is a <b>consumer</b>. A consumer uses goods or services. "
     "The boy in the chair is a consumer too. Mr. Chen rides the bus home. "
     "Now Mr. Chen is a consumer. One person can be a producer and a consumer."),
    ("This Family Uses Goods", "econ-book-family-goods",
     "This family eats cereal for breakfast. The children put on shoes. "
     "Dad packs apples for lunch. Cereal, shoes, and apples are goods. "
     "This family uses goods every day."),
    ("This Family Uses Services", "econ-book-family-services",
     "The bus takes the children to school. A plumber fixes the sink at home. "
     "The librarian helps Mom find a book. These are services. "
     "This family uses services every day too."),
    ("Not Enough for Everything", "econ-book-not-enough",
     "It is Saturday. This family wants to go to the park. They want to go to the library too. "
     "The family has time for one trip. "
     "When we don't have enough of something for everything we want to do, that's called <b>scarcity</b>."),
    ("We Make a Choice", "econ-book-choice-park",
     "This family makes a <b>choice</b>. A choice is picking one thing. "
     "They pick the park today. The library can wait for next week. "
     "<br/>What did they decide to save for another day?"
     "<br/>Which place would you choose, and why?"),
    ("Let's Trade!", "econ-book-trade-crayons",
     "Sam has blue crayons. Jo has red crayons. Sam wants a red crayon. "
     "Jo wants a blue crayon. They <b>trade</b>. To trade is to give one thing and get another. "
     "Both children say yes. Both children are happy."),
    ("Money Helps Us Trade", "econ-book-money-helps",
     "A farmer has eggs. She wants new shoes. The shoe seller does not want eggs. "
     "Trading is hard. The farmer sells her eggs to another shopper for <b>money</b>. "
     "Money is coins and bills people use to buy things. Now she can buy the shoes. "
     "Money makes trading easier."),
    ("Work Helps Us Earn", "econ-book-earn",
     "Ms. Lee fixes bikes. Fixing bikes is a service. People pay Ms. Lee for her work. "
     "Ms. Lee <b>earns</b> money. To <b>earn</b> is to get money for work you do. "
     "She uses the money to buy food for her family."),
    ("Now You Know", "econ-book-recap",
     "Producers make goods and give services. Consumers use them. "
     "Families use goods and services every day. We cannot have everything, so we make choices. "
     "People trade when both say yes. Money makes trading easier. "
     "People earn money by working. Now you are ready to practice."),
]

def img_path(stem):
    for ext in (".jpg", ".jpeg", ".png", ".webp"):
        p = os.path.join(ILL, stem + ext)
        if os.path.exists(p):
            return p
    raise FileNotFoundError(stem)

def draw_image_cover(c, path, x, y, w, h, radius=14):
    """Draw image filling box (crop to fill), rounded corners."""
    im = Image.open(path)
    iw, ih = im.size
    scale = max(w / iw, h / ih)
    dw, dh = iw * scale, ih * scale
    c.saveState()
    p = c.beginPath()
    p.roundRect(x, y, w, h, radius)
    c.clipPath(p, stroke=0, fill=0)
    c.drawImage(ImageReader(path), x + (w - dw) / 2, y + (h - dh) / 2, dw, dh,
                preserveAspectRatio=False, mask="auto")
    c.restoreState()

FOOTER_TEXT = "Learning Made Simple | simplelearningresources.com"
FOOTER_DOMAIN = "simplelearningresources.com"
FOOTER_URL = "https://simplelearningresources.com"

def footer(c, num):
    from reportlab.pdfbase.pdfmetrics import stringWidth
    c.setFont("Helvetica", 10)
    c.setFillColor(MUTED)
    c.drawString(54, 36, FOOTER_TEXT)
    prefix_w = stringWidth("Learning Made Simple | ", "Helvetica", 10)
    domain_w = stringWidth(FOOTER_DOMAIN, "Helvetica", 10)
    c.linkURL(FOOTER_URL, (54 + prefix_w, 33, 54 + prefix_w + domain_w, 48), relative=0)
    c.drawRightString(W - 54, 36, str(num))

def cover(c):
    c.setFillColor(NAVY)
    c.setFont("Helvetica-Bold", 13)
    c.drawCentredString(W / 2, H - 62, "GRADE 1  SOCIAL STUDIES")
    c.setFillColor(GOLD)
    c.roundRect(W / 2 - 40, H - 78, 80, 5, 2, stroke=0, fill=1)
    c.setFillColor(NAVY)
    c.setFont("Helvetica-Bold", 34)
    c.drawCentredString(W / 2, H - 128, "How Do We Get What")
    c.drawCentredString(W / 2, H - 168, "We Need or Want?")
    c.setFillColor(TEAL)
    c.setFont("Helvetica-Bold", 19)
    c.drawCentredString(W / 2, H - 202, "Makers, Helpers, Choices, and Trade")
    draw_image_cover(c, img_path("econ-book-cover"), 54, 96, W - 108, 430)
    from reportlab.pdfbase.pdfmetrics import stringWidth
    c.setFillColor(MUTED)
    c.setFont("Helvetica", 11)
    c.drawCentredString(W / 2, 72, FOOTER_TEXT)
    total_w = stringWidth(FOOTER_TEXT, "Helvetica", 11)
    prefix_w = stringWidth("Learning Made Simple | ", "Helvetica", 11)
    domain_w = stringWidth(FOOTER_DOMAIN, "Helvetica", 11)
    x0 = W / 2 - total_w / 2 + prefix_w
    c.linkURL(FOOTER_URL, (x0, 69, x0 + domain_w, 85), relative=0)
    c.showPage()

def page(c, num, heading, stem, text):
    c.setFillColor(NAVY)
    c.setFont("Helvetica-Bold", 27)
    c.drawString(54, H - 72, heading)
    c.setFillColor(GOLD)
    c.roundRect(54, H - 88, 64, 5, 2, stroke=0, fill=1)
    draw_image_cover(c, img_path(stem), 54, 300, W - 108, 380)
    para = Paragraph(text, body_style)
    pw, ph = para.wrap(W - 108, 260)
    para.drawOn(c, 54, 278 - ph)
    footer(c, num)
    c.showPage()

def main():
    out = os.path.join(OUT, "how-we-get-what-we-need-or-want-textbook-review-v3.pdf")
    c = canvas.Canvas(out, pagesize=LETTER)
    c.setTitle("How Do We Get What We Need or Want? Makers, Helpers, Choices, and Trade")
    cover(c)
    for i, (h, s, t) in enumerate(PAGES, start=2):
        page(c, i, h, s, t)
    c.save()
    print(out)

if __name__ == "__main__":
    main()
