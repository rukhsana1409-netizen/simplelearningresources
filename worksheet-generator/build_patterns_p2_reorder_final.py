#!/usr/bin/env python3
"""Patterns in the Sky Practice (catalog 174) Page 2 reorder, FINAL.

Approved 2026-12-15: label order deranged so no correct label sits
in its picture's row, and "not there" changed to "not visible" on
the worksheet and in the Parent Guide answer key. Pictures top to
bottom: thin curve, round circle, not visible, half circle.
Labels top to bottom: not visible, half circle, thin curve,
round circle. Pages 1, 3, 4, 5 copied losslessly from the
published bundle; guide Page 2 (Seven-Day Moon Log) copied
losslessly from the approved guide final v2. This guide
supersedes the Patterns guide in commit 8534e130.
FINALIZED and LOCKED. Publishing requires separate approval.
"""
import hashlib
import os
import subprocess
import sys

for cand in (os.path.dirname(os.path.abspath(__file__)),
             os.path.expanduser(
                 "~/workspace/simplelearningresources/"
                 "worksheet-generator")):
    if os.path.exists(os.path.join(
            cand, "build_patterns_in_the_sky_practice_v2.py")):
        sys.path.insert(0, cand)
        break
import build_patterns_in_the_sky_practice_v2 as b

b.P2_PILLS = ["not visible", "half circle", "thin curve",
              "round circle"]
# Answer key wording change only.
sections = []
for heading, items in b.GUIDE_SECTIONS:
    if heading == "Answers":
        items = [(label, text.replace("not there to not there",
                                       "not visible to not visible"))
                 for label, text in items]
    sections.append((heading, items))
b.GUIDE_SECTIONS = sections
assert "not there" not in str(b.GUIDE_SECTIONS)
assert "not there" not in str(b.P2_PILLS)

YF = os.path.expanduser("~/workspace/your_files")
OUT = os.path.join(YF, "patterns-in-the-sky-p2-reorder-review/final")
SRC = os.path.join(YF, "patterns-in-the-sky/"
                   "patterns-in-the-sky-practice-v2.pdf")
GUIDE_SRC = os.path.join(
    YF, "grade-1-science-guide-updates/final/"
    "patterns-in-the-sky-parent-guide-final-v2.pdf")


def main():
    from pypdf import PdfReader, PdfWriter
    os.makedirs(OUT, exist_ok=True)
    tmp_p2 = os.path.join(OUT, "_tmp_p2.pdf")
    b.build_p2_page(tmp_p2)
    src = PdfReader(SRC).pages
    assert len(src) == 5
    new2 = PdfReader(tmp_p2).pages[0]
    bundle = os.path.join(OUT, "patterns-in-the-sky-practice-v3-final.pdf")
    w = PdfWriter()
    for i in range(5):
        w.add_page(new2 if i == 1 else src[i])
    with open(bundle, "wb") as f:
        w.write(f)
    os.remove(tmp_p2)
    # Per-page singles losslessly split from final bundle.
    names = ["p1-where-is-the-sun", "p2-the-moon-looks-different",
             "p3-day-or-night", "p4-more-daylight-or-less-daylight",
             "p5-show-what-you-know"]
    pages = PdfReader(bundle).pages
    singles = []
    for i, name in enumerate(names):
        single = os.path.join(
            OUT, "patterns-in-the-sky-practice-%s-v3-final.pdf" % name)
        w2 = PdfWriter()
        w2.add_page(pages[i])
        with open(single, "wb") as f:
            w2.write(f)
        singles.append(single)
    # Guide: rebuilt Page 1 with key wording change plus approved
    # Moon Log Page 2 copied losslessly.
    tmp_g1 = os.path.join(OUT, "_tmp_guide_p1.pdf")
    b.build_parent_guide(tmp_g1)
    guide = os.path.join(
        OUT, "patterns-in-the-sky-parent-guide-final-v3.pdf")
    gw = PdfWriter()
    gw.add_page(PdfReader(tmp_g1).pages[0])
    gw.add_page(PdfReader(GUIDE_SRC).pages[1])
    with open(guide, "wb") as f:
        gw.write(f)
    os.remove(tmp_g1)
    subprocess.run(["pdftoppm", "-png", "-r", "300", "-f", "2",
                    "-l", "2", "-singlefile", bundle,
                    os.path.join(OUT, "preview-2-v3-final")],
                   check=True)
    subprocess.run(["pdftoppm", "-png", "-r", "300", "-f", "1",
                    "-l", "1", "-singlefile", guide,
                    os.path.join(OUT, "preview-guide-v3-final-p1")],
                   check=True)
    for p in [bundle] + singles + [guide]:
        print(p, hashlib.sha256(open(p, "rb").read()).hexdigest())


if __name__ == "__main__":
    main()
