"""Focused integration checks for Patterns in the Sky Practice."""

from __future__ import annotations

import hashlib
import json
import unittest
from pathlib import Path

import pymupdf
from PIL import Image


REPOSITORY_ROOT = Path(__file__).resolve().parents[2]
SOURCE_ROOT = REPOSITORY_ROOT / "worksheets/grade-1/science/patterns-in-the-sky-practice"
PAGE_ROOT = SOURCE_ROOT / "patterns-in-the-sky-practice-update-20261215"
PREVIEW_ROOT = REPOSITORY_ROOT / "thumbnails/grade-1/science/earth-and-space-science/patterns-in-the-sky-practice-update-20261215"
CATALOG_PATH = REPOSITORY_ROOT / "catalog/resources/grade-1/science-discovery/earth-and-space/patterns-in-the-sky-practice.json"
BOOK_CATALOG_PATH = REPOSITORY_ROOT / "catalog/resources/grade-1/science-discovery/earth-and-space/patterns-in-the-sky.json"

APPROVED_HASHES = {
    "patterns-in-the-sky-practice-v2.pdf": "7ae2ba9c05b598aacd2ebb052b6e3f6262ac63213fcd50081b95ded79ffd64ce",
    "patterns-in-the-sky-practice-p1-where-is-the-sun-v1.pdf": "cab2e765a65d9c88666fede4d13a0094f03dc5f62b0f574551ba998608eeba8c",
    "patterns-in-the-sky-practice-p2-the-moon-looks-different-v1.pdf": "c729d0ef04bb7717a018254a5ec6a18b8459efeefb0d0690a6e1e6474ea13dc3",
    "patterns-in-the-sky-practice-p3-day-or-night-v1.pdf": "176c0ce0df4f8227c91d91a993f0c3176f7af50c65197de89093053faaf3d302",
    "patterns-in-the-sky-practice-p4-more-daylight-or-less-daylight-v1.pdf": "529313995590acb35cd41037d30b597c9a5c736c07604998657069ff61711fa2",
    "patterns-in-the-sky-practice-p5-show-what-you-know-v2.pdf": "c7d9c460aa07df225ee2b8b0a5f76325acba00d38752c934df0de4964817959a",
    "patterns-in-the-sky-practice-parent-guide-v1.pdf": "17c56335fbc812178ecdd05687fe6174697cd2b0211c2656a2ee62a13b3a6fe6",
    "preview-1-v1.png": "a0c7eb22e4eb40c8be43e645dc7f54b0e53c3eed28c8dfe2783fefa677df0d38",
    "preview-2-v1.png": "d280350db880648b2caec91c12bb3461361c7b9615ee8162b0b269499784c3e9",
    "preview-3-v1.png": "211c5d91ed59056eeb3ef6e6de42aa4335e9fc4a7977f99d4335732dab0428c2",
    "preview-4-v1.png": "4d4c4235c626e198f8e0e0950a7ceda8e23fd0223016e8a5a465e181c42ea8d6",
    "preview-5-v2.png": "5ab92e7996f824c6bd6e66b45e475c97399506dfb9ef7e50435fa83b277b2d59",
    "patterns-in-the-sky-practice-update-20261215.pdf": "77873eb06da779e74a44cf8bbc5d7424837b67a4808c8e48fe5d121d94f93aaa",
    "patterns-in-the-sky-practice-p2-update-20261215.pdf": "fd87ee6c236d3bd855665ba69ab5a11cc4beef9a4858f4ced382f05d11885853",
    "patterns-in-the-sky-practice-parent-guide-update-20261215-v3.pdf": "9f144a4f03f1bbd578bc2be46a261d61a0e892a63547d643734dc047d01eaea1",
}


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


class PatternsInTheSkyPracticeTests(unittest.TestCase):
    def test_approved_and_canonical_assets_are_exact(self):
        for filename, expected_hash in APPROVED_HASHES.items():
            with self.subTest(filename=filename):
                self.assertEqual(sha256(SOURCE_ROOT / filename), expected_hash)

        source_pages = [
            "patterns-in-the-sky-practice-p1-where-is-the-sun-v1.pdf",
            "patterns-in-the-sky-practice-p2-update-20261215.pdf",
            "patterns-in-the-sky-practice-p3-day-or-night-v1.pdf",
            "patterns-in-the-sky-practice-p4-more-daylight-or-less-daylight-v1.pdf",
            "patterns-in-the-sky-practice-p5-show-what-you-know-v2.pdf",
        ]
        source_previews = ["preview-1-v1.png", "preview-2-update-20261215.png", "preview-3-v1.png", "preview-4-v1.png", "preview-5-v2.png"]
        bundle = pymupdf.open(SOURCE_ROOT / "patterns-in-the-sky-practice-update-20261215.pdf")
        self.assertEqual(len(bundle), 5)
        for index, (page_name, preview_name) in enumerate(zip(source_pages, source_previews), start=1):
            canonical_page = PAGE_ROOT / f"page-{index:02}.pdf"
            canonical_preview = PREVIEW_ROOT / f"page-{index:02}.png"
            self.assertEqual(canonical_page.read_bytes(), (SOURCE_ROOT / page_name).read_bytes())
            self.assertEqual(canonical_preview.read_bytes(), (SOURCE_ROOT / preview_name).read_bytes())
            with Image.open(canonical_preview) as image:
                self.assertEqual(image.size, (2550, 3300))
            single = pymupdf.open(canonical_page)
            self.assertEqual(len(single), 1)
            self.assertEqual(tuple(single[0].rect), tuple(bundle[index - 1].rect))
            matrix = pymupdf.Matrix(2, 2)
            self.assertEqual(single[0].get_pixmap(matrix=matrix).samples, bundle[index - 1].get_pixmap(matrix=matrix).samples)

    def test_catalog_cross_links_and_documentation(self):
        resource = json.loads(CATALOG_PATH.read_text(encoding="utf-8"))
        book = json.loads(BOOK_CATALOG_PATH.read_text(encoding="utf-8"))
        self.assertEqual(resource["ordering"]["catalog"], 174)
        self.assertEqual(resource["taxonomy"]["topic"], "earth-and-space")
        self.assertEqual(resource["relatedResources"], ["patterns-in-the-sky"])
        self.assertEqual(resource["assets"]["bundlePdf"], "worksheets/grade-1/science/patterns-in-the-sky-practice/patterns-in-the-sky-practice-update-20261215.pdf")
        self.assertEqual(resource["assets"]["answerKeyPdf"], "worksheets/grade-1/science/patterns-in-the-sky-practice/patterns-in-the-sky-practice-parent-guide-update-20261215-v3.pdf")
        self.assertEqual(resource["assets"]["pagePdfDirectory"], "worksheets/grade-1/science/patterns-in-the-sky-practice/patterns-in-the-sky-practice-update-20261215")
        self.assertEqual(resource["assets"]["previewDirectory"], "thumbnails/grade-1/science/earth-and-space-science/patterns-in-the-sky-practice-update-20261215")
        self.assertEqual(len(resource["pages"]), 5)
        self.assertEqual(book["relatedResources"], ["patterns-in-the-sky-practice"])

        handoff = (REPOSITORY_ROOT / "tmp/handoffs/how-animals-care-for-their-young.md").read_text(encoding="utf-8")
        self.assertNotIn("1-LS1-3", handoff)
        self.assertIn("1-LS3-1", handoff)
        curriculum = (REPOSITORY_ROOT / "curriculum-map.md").read_text(encoding="utf-8")
        self.assertIn("The current collection provides focused learn-and-practice pairs", curriculum)
        self.assertIn("Communicating with Light or Sound", curriculum)
        self.assertIn("Parents and Offspring", curriculum)


if __name__ == "__main__":
    unittest.main()
