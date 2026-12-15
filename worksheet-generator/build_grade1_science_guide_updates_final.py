#!/usr/bin/env python3
"""Final Parent Guide updates, Grade 1 Science, approved 2026-12-15.

Each published 1-page guide gains a second page with the new
investigation (Patterns: seven-day Moon log). Page 1 of each
guide is copied losslessly and unchanged; student pages and
textbooks are not touched. Moon log and mirror guide approved
as drafted (copied byte-identical); Dancing Rice carries the
two approved wording edits (conditional Step 4 observation and
conditional Talk about it explanation). FINALIZED and LOCKED.
Publishing requires separate approval.
"""
import os
import sys

sys.path.insert(0, os.path.expanduser(
    "~/workspace/simplelearningresources/worksheet-generator"))
from build_phonics_az import (NAVY, PAGE_HEIGHT, PAGE_WIDTH, TEAL,
                              draw_footer, draw_logo)
from reportlab.lib.colors import HexColor
from reportlab.pdfbase.pdfmetrics import stringWidth
from reportlab.pdfgen import canvas

ADULT_GREY = HexColor("#37474F")
PANEL_FILL = HexColor("#F4F9F9")
PANEL_STROKE = HexColor("#D9E7E7")
BOX_STROKE = HexColor("#7FA3B5")
LIGHT_GOLD = HexColor("#FFF8E1")
GOLD_STROKE = HexColor("#E3C878")

OUT = os.path.expanduser(
    "~/workspace/your_files/grade-1-science-guide-updates")
YF = os.path.expanduser("~/workspace/your_files")


def wrap(text, font, size, max_w):
    lines, cur = [], ""
    for w in text.split(" "):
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


def para(pdf, x, y, text, size=12, max_w=492, leading=16,
         font="Helvetica"):
    pdf.setFillColor(NAVY)
    pdf.setFont(font, size)
    for line in wrap(text, font, size, max_w):
        pdf.drawString(x, y, line)
        y -= leading
    return y


def heading(pdf, y, text):
    pdf.setFillColor(TEAL)
    pdf.setFont("Helvetica-Bold", 14)
    pdf.drawString(40, y, text)
    return y - 22


def header(pdf, title):
    pdf.setFillColor(TEAL)
    pdf.rect(0, PAGE_HEIGHT - 14, PAGE_WIDTH, 14, stroke=0, fill=1)
    draw_logo(pdf, 60, PAGE_HEIGHT - 86)
    pdf.setStrokeColor(TEAL)
    pdf.setLineWidth(1)
    pdf.line(218, PAGE_HEIGHT - 88, 218, PAGE_HEIGHT - 48)
    pdf.setFillColor(TEAL)
    pdf.setFont("Helvetica-Bold", 18)
    pdf.drawString(234, PAGE_HEIGHT - 68, title)
    pdf.setFillColor(NAVY)
    pdf.setFont("Helvetica-Bold", 15)
    pdf.drawString(234, PAGE_HEIGHT - 90, "Parent Guide")
    pdf.setStrokeColor(TEAL)
    pdf.setLineWidth(1.6)
    pdf.line(60, PAGE_HEIGHT - 104, PAGE_WIDTH - 60,
             PAGE_HEIGHT - 104)


def footer_note(pdf, pack):
    pdf.setFillColor(ADULT_GREY)
    pdf.setFont("Helvetica", 10)
    pdf.drawCentredString(
        PAGE_WIDTH / 2, 58,
        "Grade 1 Science: %s Practice. For parents, not for "
        "the child." % pack)
    draw_footer(pdf)


def title_block(pdf, text):
    pdf.setFillColor(NAVY)
    pdf.setFont("Helvetica-Bold", 17)
    pdf.drawCentredString(PAGE_WIDTH / 2, 656, text)
    return 622


def steps(pdf, y, items):
    for i, text in enumerate(items, 1):
        pdf.setFillColor(TEAL)
        pdf.circle(52, y + 4, 11, stroke=0, fill=1)
        pdf.setFillColor(HexColor("#FFFFFF"))
        pdf.setFont("Helvetica-Bold", 12)
        pdf.drawCentredString(52, y, str(i))
        y = para(pdf, 76, y, text, max_w=456)
        y -= 6
    return y


def safety(pdf, y, text):
    lines = wrap(text, "Helvetica", 11.5, 464)
    h = 14 + len(lines) * 15 + 8
    pdf.setFillColor(LIGHT_GOLD)
    pdf.setStrokeColor(GOLD_STROKE)
    pdf.setLineWidth(1)
    pdf.roundRect(40, y - h + 16, 532, h, 12, stroke=1, fill=1)
    pdf.setFillColor(NAVY)
    pdf.setFont("Helvetica-Bold", 11.5)
    pdf.drawString(56, y, "Stay safe:")
    yy = y - 16
    pdf.setFont("Helvetica", 11.5)
    for line in lines:
        pdf.drawString(56, yy, line)
        yy -= 15
    return y - h - 6


def record_boxes(pdf, y, labels, prompt):
    y = heading(pdf, y, "Draw what you saw")
    y = para(pdf, 56, y, prompt)
    y -= 6
    bw = 256
    for i, label in enumerate(labels):
        x = 40 + i * (bw + 20)
        pdf.setFillColor(NAVY)
        pdf.setFont("Helvetica-Bold", 12)
        pdf.drawCentredString(x + bw / 2, y, label)
        pdf.setStrokeColor(BOX_STROKE)
        pdf.setLineWidth(1.2)
        pdf.roundRect(x, y - 98, bw, 84, 10, stroke=1, fill=0)
    return y - 112


def sound_page(pdf):
    header(pdf, "Sound and Vibrations")
    y = title_block(pdf, "Try This Next: Dancing Rice")
    y = para(pdf, 40, y,
             "Can a sound make something move without touching "
             "it? Sprinkle rice on a drum and find out together.",
             max_w=532)
    y -= 10
    y = heading(pdf, y, "You need")
    y = para(pdf, 56, y,
             "A drum (or a bowl covered tightly with plastic "
             "wrap), a spoonful of uncooked rice, a tray, and a "
             "second drum or metal pot.")
    y -= 10
    y = heading(pdf, y, "What to do")
    y = steps(pdf, y, [
        "Put the drum on the tray. Sprinkle a few grains of "
        "rice on top of the drum.",
        "Be quiet and watch the rice together. Notice how "
        "still it sits.",
        "Hold the second drum or pot in the air beside the "
        "first drum. Keep it off the table and tray, and do "
        "not let it touch the first drum. Then hit it.",
        "Watch the rice closely. Does it jiggle, jump, or "
        "stay still?",
        "Be quiet again and watch the rice settle. Try a "
        "soft sound, then a loud sound. What changes?",
    ])
    y = heading(pdf, y, "Talk about it")
    y = para(pdf, 56, y,
             "If the rice moved, sound made the top of the drum "
             "vibrate, and that movement made the rice move. "
             "Ask: What made the rice dance? When did the rice "
             "stay still?")
    y -= 10
    y = safety(pdf, y,
               "Keep rice on the tray for easy cleanup. Rice is "
               "for watching, not for mouths. Keep loud sounds "
               "away from ears.")
    y -= 4
    y = record_boxes(pdf, y, ["Quiet", "Sound nearby"],
                     "Draw the rice in each box.")
    assert y >= 70, y
    footer_note(pdf, "Sound and Vibrations")
    pdf.showPage()


def light_page(pdf):
    header(pdf, "Light and Materials")
    y = title_block(pdf, "Try This Next: Mirror and Flashlight")
    y = para(pdf, 40, y,
             "A mirror can bounce light to a new place. Predict "
             "where the light will land, then test your idea.",
             max_w=532)
    y -= 10
    y = heading(pdf, y, "You need")
    y = para(pdf, 56, y,
             "A flashlight, an unbreakable mirror if you have "
             "one, and a dim room with a plain wall.")
    y -= 10
    y = heading(pdf, y, "What to do")
    y = steps(pdf, y, [
        "Dim the lights. Hold the mirror still, facing the "
        "wall at a slight angle.",
        "Ask your child to point to where they think the "
        "bright spot will land on the wall. That is their "
        "prediction.",
        "Shine the flashlight at the mirror, not at the wall. "
        "Look for the bright spot on the wall. Was the "
        "prediction close?",
        "Tilt the mirror slowly, a little at a time. Watch "
        "where the spot moves on the wall.",
        "Tilt the mirror the other way. Can your child move "
        "the spot to a place you point to?",
    ])
    y = heading(pdf, y, "Talk about it")
    y = para(pdf, 56, y,
             "The light bounced off the mirror to the wall. "
             "When the mirror tilts, the spot moves. Ask: Where "
             "will the spot go if we tilt the mirror this way?")
    y -= 10
    y = safety(pdf, y,
               "Never shine a flashlight in eyes. Never look at "
               "the Sun. A grown-up holds a glass mirror, or use "
               "an unbreakable mirror.")
    y -= 4
    y = record_boxes(
        pdf, y, ["First spot", "After tilting"],
        "Draw the wall. Mark where the bright spot landed.")
    assert y >= 70, y
    footer_note(pdf, "Light and Materials")
    pdf.showPage()


def patterns_page(pdf):
    header(pdf, "Patterns in the Sky")
    y = title_block(pdf, "Seven-Day Moon Log")
    y = para(pdf, 40, y,
             "You can use this seven-day log to extend the "
             "three-night activity on Page 1. Look at the Moon "
             "together each evening for seven "
             "days, at about the same time if you can. Your "
             "child draws a quick sketch of the Moon, or circles "
             "what the sky was like. Not visible and cloudy are "
             "real observations too.",
             max_w=532)
    y -= 18
    # Table header
    cols = [(40, 118, "Day"), (158, 250, "Draw the Moon"),
            (408, 164, "Or circle")]
    pdf.setFillColor(TEAL)
    pdf.roundRect(40, y - 6, 532, 26, 6, stroke=0, fill=1)
    pdf.setFillColor(HexColor("#FFFFFF"))
    pdf.setFont("Helvetica-Bold", 12)
    for x, w, label in cols:
        pdf.drawCentredString(x + w / 2, y + 2, label)
    y -= 6
    row_h = 56
    for d in range(1, 8):
        top = y
        pdf.setStrokeColor(BOX_STROKE)
        pdf.setLineWidth(1)
        pdf.rect(40, top - row_h, 532, row_h, stroke=1, fill=0)
        pdf.line(158, top - row_h, 158, top)
        pdf.line(408, top - row_h, 408, top)
        pdf.setFillColor(NAVY)
        pdf.setFont("Helvetica-Bold", 12)
        pdf.drawString(52, top - 24, "Day %d" % d)
        pdf.setFont("Helvetica", 10.5)
        pdf.setFillColor(ADULT_GREY)
        pdf.drawString(52, top - 42, "Date: ______")
        pdf.setFillColor(NAVY)
        pdf.setFont("Helvetica", 12)
        pdf.drawCentredString(490, top - 24, "not visible")
        pdf.drawCentredString(490, top - 44, "cloudy")
        y -= row_h
    y -= 20
    y = para(pdf, 40, y,
             "After seven days, look at the sketches together. "
             "Ask: How did the Moon look different on different "
             "nights? Go outside with a grown-up, and never look "
             "at the Sun.",
             max_w=532)
    assert y >= 70, y
    footer_note(pdf, "Patterns in the Sky")
    pdf.showPage()


FINAL = os.path.join(OUT, "final")

# Approved drafts copied byte-identical (mirror guide approved as
# drafted 2026-12-14; Moon log approved 2026-12-15).
COPIES = [
    ("light-and-materials-parent-guide-draft-v1.pdf",
     "light-and-materials-parent-guide-final.pdf"),
    ("patterns-in-the-sky-parent-guide-draft-v2.pdf",
     "patterns-in-the-sky-parent-guide-final-v2.pdf"),
]


def main():
    import shutil
    from pypdf import PdfReader, PdfWriter
    os.makedirs(FINAL, exist_ok=True)
    # Sound guide rebuilt with the two approved wording edits;
    # Page 1 copied losslessly from the published guide.
    src = os.path.join(
        YF, "sound-and-vibrations-practice/"
        "sound-and-vibrations-practice-refresh-v2-parent-guide.pdf")
    tmp = os.path.join(FINAL, "tmp-sound-page2.pdf")
    pdf = canvas.Canvas(tmp, pagesize=(PAGE_WIDTH, PAGE_HEIGHT))
    sound_page(pdf)
    pdf.save()
    writer = PdfWriter()
    for page in PdfReader(src).pages:
        writer.add_page(page)
    for page in PdfReader(tmp).pages:
        writer.add_page(page)
    out = os.path.join(
        FINAL, "sound-and-vibrations-parent-guide-final-v3.pdf")
    with open(out, "wb") as f:
        writer.write(f)
    os.remove(tmp)
    print(out)
    for src_name, out_name in COPIES:
        dst = os.path.join(FINAL, out_name)
        shutil.copyfile(os.path.join(OUT, src_name), dst)
        print(dst)


if __name__ == "__main__":
    main()
