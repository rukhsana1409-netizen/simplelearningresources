import hashlib
import json
import unittest
from pathlib import Path

import pymupdf
from PIL import Image


ROOT = Path(__file__).resolve().parents[2]
SOURCE = ROOT / "worksheets/grade-1/social-studies/land-and-water-maps-and-globes"
CATALOG = ROOT / "catalog/resources/grade-1/social-studies/geography-grade-1"


def digest(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def load(name: str) -> dict:
    return json.loads((CATALOG / name).read_text(encoding="utf-8"))


class LandAndWaterMapsGlobesTests(unittest.TestCase):
    def test_locked_bundles_and_builder_match_the_handoff(self):
        expected = {
            SOURCE / "land-and-water-teaching-book.pdf": "f1df1532b48814effcf28f2d51e3d4946c564c86bfdaad85ae77e9c85343cc2b",
            SOURCE / "land-and-water-practice.pdf": "1be087920c7e942b34290e2945af9cebf341aa0254a022a9689d3d6a03eab309",
            SOURCE / "land-and-water-parent-guide.pdf": "4244a7b0db49299c1a8d7aaeffa76704b4ed9c3de9ec4b443082490d5bed9a75",
        }
        for path, expected_hash in expected.items():
            self.assertEqual(digest(path), expected_hash, path)

    def test_production_assets_are_byte_identical_to_approved_sources(self):
        pairs = [
            (
                SOURCE / "land-and-water-teaching-book.pdf",
                ROOT / "textbooks/grade-1/social-studies/land-and-water-maps-and-globes/land-and-water-maps-and-globes.pdf",
            ),
            (
                SOURCE / "land-and-water-practice.pdf",
                ROOT / "worksheets/grade-1/social-studies/land-and-water-maps-and-globes-practice/land-and-water-maps-and-globes-practice.pdf",
            ),
            (
                SOURCE / "land-and-water-parent-guide.pdf",
                ROOT / "worksheets/grade-1/social-studies/land-and-water-maps-and-globes-practice/land-and-water-maps-and-globes-parent-guide.pdf",
            ),
        ]
        for number in range(1, 9):
            pairs.extend((
                (
                    SOURCE / f"land-and-water-teaching-book-p{number}.pdf",
                    ROOT / f"textbooks/grade-1/social-studies/land-and-water-maps-and-globes/land-and-water-maps-and-globes/page-{number:02}.pdf",
                ),
                (
                    SOURCE / f"preview-teach-{number}.png",
                    ROOT / f"thumbnails/grade-1/social-studies/geography/land-and-water-maps-and-globes/page-{number:02}.png",
                ),
            ))
        for number in range(1, 6):
            pairs.extend((
                (
                    SOURCE / f"land-and-water-practice-p{number}.pdf",
                    ROOT / f"worksheets/grade-1/social-studies/land-and-water-maps-and-globes-practice/land-and-water-maps-and-globes-practice/page-{number:02}.pdf",
                ),
                (
                    SOURCE / f"preview-practice-{number}.png",
                    ROOT / f"thumbnails/grade-1/social-studies/geography/land-and-water-maps-and-globes-practice/page-{number:02}.png",
                ),
            ))
        for approved, production in pairs:
            self.assertEqual(digest(production), digest(approved), production)

    def test_pdf_pages_and_previews_keep_letter_proportions(self):
        for path, expected_pages in (
            (SOURCE / "land-and-water-teaching-book.pdf", 8),
            (SOURCE / "land-and-water-practice.pdf", 5),
            (SOURCE / "land-and-water-parent-guide.pdf", 2),
        ):
            with pymupdf.open(path) as document:
                self.assertEqual(document.page_count, expected_pages)
                self.assertTrue(all(page.rect.width == 612 and page.rect.height == 792 for page in document))
        previews = list((ROOT / "thumbnails/grade-1/social-studies/geography/land-and-water-maps-and-globes").glob("*.png"))
        previews += list((ROOT / "thumbnails/grade-1/social-studies/geography/land-and-water-maps-and-globes-practice").glob("*.png"))
        self.assertEqual(len(previews), 13)
        for preview in previews:
            with Image.open(preview) as image:
                self.assertEqual(image.size, (2550, 3300), preview)

    def test_catalog_pair_is_consecutive_and_reciprocal(self):
        textbook = load("land-and-water-maps-and-globes.json")
        practice = load("land-and-water-maps-and-globes-practice.json")
        self.assertEqual((textbook["ordering"]["catalog"], practice["ordering"]["catalog"]), (184, 185))
        self.assertEqual((textbook["ordering"]["withinTopic"], practice["ordering"]["withinTopic"]), (5, 6))
        self.assertEqual(textbook["relatedResources"], [practice["id"]])
        self.assertEqual(practice["relatedResources"], [textbook["id"]])
        self.assertEqual(len(textbook["pages"]), 8)
        self.assertEqual(len(practice["pages"]), 5)
        self.assertTrue(practice["assets"]["answerKeyPdf"].endswith("parent-guide.pdf"))

    def test_generated_pages_use_the_correct_resource_surfaces(self):
        textbook = (ROOT / "resources/land-and-water-maps-and-globes/index.html").read_text(encoding="utf-8")
        practice = (ROOT / "resources/land-and-water-maps-and-globes-practice/index.html").read_text(encoding="utf-8")
        self.assertEqual(textbook.count('data-textbook-reader-page data-page-number='), 8)
        self.assertIn("Download Complete Book (PDF)", textbook)
        self.assertIn('/resources/land-and-water-maps-and-globes-practice/', textbook)
        self.assertEqual(practice.count('class="resource-page-preview"'), 5)
        self.assertIn("Download Complete Pack", practice)
        self.assertIn("Download Parent Guide", practice)
        self.assertIn('/resources/land-and-water-maps-and-globes/', practice)


if __name__ == "__main__":
    unittest.main()
