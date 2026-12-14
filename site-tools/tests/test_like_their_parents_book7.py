"""Focused checks for the locked Book 7 learn-and-practice pair."""

from __future__ import annotations

import hashlib
import json
import re
import unittest
from pathlib import Path

import pymupdf
from PIL import Image


ROOT = Path(__file__).resolve().parents[2]
HANDOFF_BOOK = ROOT / "worksheets/grade-1/science/like-their-parents"
BOOK = ROOT / "textbooks/grade-1/science/like-their-parents"
HANDOFF_PRACTICE = ROOT / "worksheets/grade-1/science/like-their-parents-practice"
BOOK_THUMBS = ROOT / "thumbnails/grade-1/science/plants-and-animals/like-their-parents"
PRACTICE_THUMBS = ROOT / "thumbnails/grade-1/science/plants-and-animals/like-their-parents-practice"

BOOK_FILES = {
    "like-their-parents-v4.pdf": "6acf170174060bf2075b186db1de03879e93707f9cd25b0b9d69646b8781e164",
    "like-their-parents-p1-cover-v4.pdf": "7aa91bd546bb9d5c02f2c24359df7fdd3e9cabb982456ba1ac1ad1e8c6b8409f",
    "like-their-parents-p2-young-animals-look-like-their-parents-v4.pdf": "c0fcdbfc2b7f69c4700c6cd123051a68819ec81ac76b8353629333d7d23c0e5d",
    "like-their-parents-p3-young-plants-look-like-their-parents-v4.pdf": "5f9883ea0b89dddfe955a43d9deeaea385e68c30f9ddb22510577d3ad2bb396c",
    "like-their-parents-p4-alike-in-some-ways-v4.pdf": "5491754d71f2c313849de173727f6bcbbafd370824e8370d9831a18ccdc57a3f",
    "like-their-parents-p5-different-in-other-ways-v4.pdf": "286a3be50f9924a140b93d855e853b2b687822f5e4b7893b45fcd5a5ed834733",
    "like-their-parents-p6-look-carefully-v4.pdf": "6a70833c8acb0a571a533d74b351a3bec51fcad097bbe5cc387d1233f6cc3dd1",
    "like-their-parents-p7-remember-these-facts-v4.pdf": "6bd7aaf6a6d0d1edb2c46fb6d557e772636e5a612470abd15b22d0e5c88b3a2a",
}
PRACTICE_FILES = {
    "like-their-parents-practice-v3.pdf": "c601b0114639b35dfa496bdf40e5ce5fcb1e7101fc8f5161a946d0f0a12bba2a",
    "like-their-parents-practice-p1-match-the-young-animal-v3.pdf": "c2bd13c871193c17c34d323e4ab4f6532b2fc3cc9ceb38768cb7790b77e08e26",
    "like-their-parents-practice-p2-what-is-the-same-what-is-different-v3.pdf": "da97b3007d5942dcd5e8d2c77b69440ec98a971be58058b7ac5726daa9b29312",
    "like-their-parents-practice-p3-match-the-young-plant-v3.pdf": "11ebd617809137cc86e2ea2dedba1d446f81720595bd610a2c6e4931c52193e6",
    "like-their-parents-practice-p4-tell-what-you-see-v3.pdf": "34b4ec3db12ba0bfffe29226f06abcac91cb27b2e14d6eaaad8a0753b0200adf",
    "like-their-parents-practice-p5-show-what-you-know-v3.pdf": "2f09c4042157dfce68f8f28d4be570c3ef2243ef64102105c70e71b84e1cf764",
    "like-their-parents-practice-parent-guide-v3.pdf": "cd65c479cb21859d659eeaf9645a1bad03d852910a944608a6e02c9a180449b3",
}


def digest(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


class LikeTheirParentsBook7Tests(unittest.TestCase):
    def test_locked_handoff_hashes_and_canonical_assets(self):
        for name, expected in BOOK_FILES.items():
            self.assertEqual(digest(HANDOFF_BOOK / name), expected)
        for name, expected in PRACTICE_FILES.items():
            self.assertEqual(digest(HANDOFF_PRACTICE / name), expected)
        self.assertEqual((BOOK / "like-their-parents.pdf").read_bytes(), (HANDOFF_BOOK / "like-their-parents-v4.pdf").read_bytes())
        self.assertEqual((HANDOFF_PRACTICE / "like-their-parents-practice.pdf").read_bytes(), (HANDOFF_PRACTICE / "like-their-parents-practice-v3.pdf").read_bytes())
        self.assertEqual((HANDOFF_PRACTICE / "like-their-parents-practice-parent-guide.pdf").read_bytes(), (HANDOFF_PRACTICE / "like-their-parents-practice-parent-guide-v3.pdf").read_bytes())

    def test_page_pdfs_previews_and_dimensions(self):
        book_sources = [name for name in BOOK_FILES if re.search(r"-p\d-", name)]
        practice_sources = [name for name in PRACTICE_FILES if re.search(r"-p\d-", name)]
        self.assertEqual(len(pymupdf.open(BOOK / "like-their-parents.pdf")), 7)
        self.assertEqual(len(pymupdf.open(HANDOFF_PRACTICE / "like-their-parents-practice.pdf")), 5)
        for number, name in enumerate(book_sources, 1):
            self.assertEqual((BOOK / "like-their-parents" / f"page-{number:02}.pdf").read_bytes(), (HANDOFF_BOOK / name).read_bytes())
            with Image.open(BOOK_THUMBS / f"page-{number:02}.png") as image:
                self.assertEqual(image.size, (2550, 3300))
        for number, name in enumerate(practice_sources, 1):
            self.assertEqual((HANDOFF_PRACTICE / "like-their-parents-practice" / f"page-{number:02}.pdf").read_bytes(), (HANDOFF_PRACTICE / name).read_bytes())
            with Image.open(PRACTICE_THUMBS / f"page-{number:02}.png") as image:
                self.assertEqual(image.size, (2550, 3300))

    def test_catalog_contract_and_reciprocal_links(self):
        root = ROOT / "catalog/resources/grade-1/science-discovery/animals-grade-1"
        book = json.loads((root / "like-their-parents.json").read_text(encoding="utf-8"))
        practice = json.loads((root / "like-their-parents-practice.json").read_text(encoding="utf-8"))
        self.assertEqual((book["ordering"]["catalog"], practice["ordering"]["catalog"]), (175, 176))
        self.assertEqual(book["resourceType"], "mini-textbook")
        self.assertEqual(practice["resourceType"], "worksheet-pack")
        self.assertEqual(book["relatedResources"], ["like-their-parents-practice"])
        self.assertEqual(practice["relatedResources"], ["like-their-parents"])
        self.assertEqual(book["taxonomy"]["topic"], "animals-grade-1")
        self.assertEqual(book["taxonomy"]["additionalTopics"], ["plants-grade-1"])
        self.assertEqual(practice["assets"]["answerKeyPdf"], "worksheets/grade-1/science/like-their-parents-practice/like-their-parents-practice-parent-guide.pdf")

    def test_generated_pages_are_ready(self):
        for resource_id in ("like-their-parents", "like-their-parents-practice"):
            page = ROOT / "resources" / resource_id / "index.html"
            self.assertTrue(page.is_file())
            source = page.read_text(encoding="utf-8")
            self.assertIn(f'https://simplelearningresources.com/resources/{resource_id}/', source)
            self.assertIn("1-LS3-1", source)
        book = (ROOT / "resources/like-their-parents/index.html").read_text(encoding="utf-8")
        practice = (ROOT / "resources/like-their-parents-practice/index.html").read_text(encoding="utf-8")
        self.assertIn('href="/resources/like-their-parents-practice/"', book)
        self.assertIn('href="/resources/like-their-parents/"', practice)


if __name__ == "__main__":
    unittest.main()
