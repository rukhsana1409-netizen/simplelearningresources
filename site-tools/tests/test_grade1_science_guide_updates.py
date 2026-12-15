"""Focused checks for the approved Grade 1 Science Parent Guide updates."""

from __future__ import annotations

import hashlib
import json
import unittest
from pathlib import Path

import pymupdf


ROOT = Path(__file__).resolve().parents[2]


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


class Grade1ScienceGuideUpdateTests(unittest.TestCase):
    def test_locked_guide_assets_match_handoffs(self):
        expected = {
            "worksheets/grade-1/science/light-and-materials-practice/light-and-materials-practice-parent-guide-update-20261215.pdf": "61597cb42df5ab58d9698f0eb3bc0602d26637c1792e18547862aeb261f7b019",
            "worksheets/grade-1/science/light-and-materials-practice/preview-guide-update-20261215-p2.png": "79992e5b87b195f1ad46c9938baf2a3cff1fbb8855d53fff2a580b98bfae4405",
            "worksheets/grade-1/science/sound-and-vibrations-practice/sound-and-vibrations-practice-parent-guide-update-20261215.pdf": "9cf214976c24c0bb8aa910dba6ac3af8c08ae3e62e11c5e958b9ff09c8137278",
            "worksheets/grade-1/science/sound-and-vibrations-practice/preview-guide-update-20261215-p2.png": "3b0ff5bf2abd9b3bac6faeab0296bd57138993805a3b3d01192e944bf4269e4e",
        }
        for relative_path, expected_hash in expected.items():
            with self.subTest(path=relative_path):
                self.assertEqual(sha256(ROOT / relative_path), expected_hash)

    def test_updated_guides_are_two_page_us_letter_documents(self):
        guide_paths = (
            (
                ROOT / "worksheets/grade-1/science/light-and-materials-practice/light-and-materials-practice-parent-guide-update-20261215.pdf",
                ROOT / "worksheets/grade-1/science/light-and-materials-practice/light-and-materials-practice-parent-guide-refresh-v1.pdf",
            ),
            (
                ROOT / "worksheets/grade-1/science/sound-and-vibrations-practice/sound-and-vibrations-practice-parent-guide-update-20261215.pdf",
                ROOT / "worksheets/grade-1/science/sound-and-vibrations-practice/sound-and-vibrations-practice-refresh-v2-parent-guide.pdf",
            ),
            (
                ROOT / "worksheets/grade-1/science/patterns-in-the-sky-practice/patterns-in-the-sky-practice-parent-guide-update-20261215-v3.pdf",
                None,
            ),
        )
        for guide_path, published_guide_path in guide_paths:
            with self.subTest(path=guide_path.name), pymupdf.open(guide_path) as document:
                self.assertEqual(document.page_count, 2)
                self.assertEqual(tuple(document[0].rect), (0.0, 0.0, 612.0, 792.0))
                self.assertEqual(tuple(document[1].rect), (0.0, 0.0, 612.0, 792.0))
                if published_guide_path is not None:
                    with pymupdf.open(published_guide_path) as published:
                        matrix = pymupdf.Matrix(2, 2)
                        self.assertEqual(
                            document[0].get_pixmap(matrix=matrix).samples,
                            published[0].get_pixmap(matrix=matrix).samples,
                        )

    def test_catalog_identity_is_preserved_and_only_guide_paths_change(self):
        cases = (
            (
                "catalog/resources/grade-1/science-discovery/light/light-and-materials-practice.json",
                165,
                "worksheets/grade-1/science/light-and-materials-practice/light-and-materials-practice-parent-guide-update-20261215.pdf",
            ),
            (
                "catalog/resources/grade-1/science-discovery/sound/sound-and-vibrations-practice.json",
                167,
                "worksheets/grade-1/science/sound-and-vibrations-practice/sound-and-vibrations-practice-parent-guide-update-20261215.pdf",
            ),
        )
        for catalog_path, number, guide_path in cases:
            resource = json.loads((ROOT / catalog_path).read_text(encoding="utf-8"))
            with self.subTest(resource=resource["id"]):
                self.assertEqual(resource["ordering"]["catalog"], number)
                self.assertEqual(resource["routing"]["slug"], resource["id"])
                self.assertEqual(resource["assets"]["answerKeyPdf"], guide_path)


if __name__ == "__main__":
    unittest.main()
