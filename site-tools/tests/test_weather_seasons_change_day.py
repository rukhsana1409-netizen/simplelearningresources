import hashlib
import json
import unittest
from pathlib import Path

import pymupdf
from PIL import Image


ROOT = Path(__file__).resolve().parents[2]
SOURCE = ROOT / "worksheets/grade-1/social-studies/weather-and-seasons-change-our-day"
CATALOG = ROOT / "catalog/resources/grade-1/social-studies/geography-grade-1"


def digest(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def load(name: str) -> dict:
    return json.loads((CATALOG / name).read_text(encoding="utf-8"))


class WeatherSeasonsChangeDayTests(unittest.TestCase):
    def test_locked_bundles_match_the_handoff(self):
        expected = {
            SOURCE / "weather-seasons-textbook-final.pdf": "63d2add79cef768edeb268cb9036087f51eb8e56a0e6f98cc3be7fad0fd43957",
            SOURCE / "weather-seasons-practice-final.pdf": "b24936187b0cfb94b9b7c86a4c8f8055db8a628dad98a568e3f2582633c52b9e",
            SOURCE / "weather-seasons-parent-guide-final.pdf": "154e8730cbcba8a344072bf9166a86299e9378df5110af281a4cd4dbd890b119",
        }
        for path, expected_hash in expected.items():
            self.assertEqual(digest(path), expected_hash, path)

    def test_production_assets_are_byte_identical_to_approved_sources(self):
        pairs = [
            (
                SOURCE / "weather-seasons-textbook-final.pdf",
                ROOT / "textbooks/grade-1/social-studies/weather-and-seasons-change-our-day/weather-and-seasons-change-our-day.pdf",
            ),
            (
                SOURCE / "weather-seasons-practice-final.pdf",
                ROOT / "worksheets/grade-1/social-studies/weather-and-seasons-change-our-day-practice/weather-and-seasons-change-our-day-practice.pdf",
            ),
            (
                SOURCE / "weather-seasons-parent-guide-final.pdf",
                ROOT / "worksheets/grade-1/social-studies/weather-and-seasons-change-our-day-practice/weather-and-seasons-change-our-day-parent-guide.pdf",
            ),
        ]
        for number in range(1, 11):
            pairs.append((
                SOURCE / f"weather-seasons-textbook-final-p{number}.pdf",
                ROOT / f"textbooks/grade-1/social-studies/weather-and-seasons-change-our-day/weather-and-seasons-change-our-day/page-{number:02}.pdf",
            ))
        for number in range(1, 6):
            pairs.append((
                SOURCE / f"weather-seasons-practice-final-p{number}.pdf",
                ROOT / f"worksheets/grade-1/social-studies/weather-and-seasons-change-our-day-practice/weather-and-seasons-change-our-day-practice/page-{number:02}.pdf",
            ))
        for approved, production in pairs:
            self.assertEqual(digest(production), digest(approved), production)

    def test_pdf_pages_and_previews_keep_letter_proportions(self):
        for path, expected_pages in (
            (SOURCE / "weather-seasons-textbook-final.pdf", 10),
            (SOURCE / "weather-seasons-practice-final.pdf", 5),
            (SOURCE / "weather-seasons-parent-guide-final.pdf", 2),
        ):
            with pymupdf.open(path) as document:
                self.assertEqual(document.page_count, expected_pages)
                self.assertTrue(all(page.rect.width == 612 and page.rect.height == 792 for page in document))
        previews = list((ROOT / "thumbnails/grade-1/social-studies/geography/weather-and-seasons-change-our-day").glob("*.png"))
        previews += list((ROOT / "thumbnails/grade-1/social-studies/geography/weather-and-seasons-change-our-day-practice").glob("*.png"))
        self.assertEqual(len(previews), 15)
        for preview in previews:
            with Image.open(preview) as image:
                self.assertEqual(image.size, (1224, 1584), preview)

    def test_catalog_pair_is_consecutive_and_reciprocal(self):
        textbook = load("weather-and-seasons-change-our-day.json")
        practice = load("weather-and-seasons-change-our-day-practice.json")
        self.assertEqual((textbook["ordering"]["catalog"], practice["ordering"]["catalog"]), (186, 187))
        self.assertEqual((textbook["ordering"]["withinTopic"], practice["ordering"]["withinTopic"]), (7, 8))
        self.assertEqual(textbook["relatedResources"], [practice["id"]])
        self.assertEqual(practice["relatedResources"], [textbook["id"]])
        self.assertEqual(len(textbook["pages"]), 10)
        self.assertEqual(len(practice["pages"]), 5)
        self.assertTrue(practice["assets"]["answerKeyPdf"].endswith("parent-guide.pdf"))

    def test_generated_pages_use_the_correct_resource_surfaces(self):
        textbook = (ROOT / "resources/weather-and-seasons-change-our-day/index.html").read_text(encoding="utf-8")
        practice = (ROOT / "resources/weather-and-seasons-change-our-day-practice/index.html").read_text(encoding="utf-8")
        self.assertEqual(textbook.count("data-textbook-reader-page data-page-number="), 10)
        self.assertIn("Download Complete Book (PDF)", textbook)
        self.assertIn("/resources/weather-and-seasons-change-our-day-practice/", textbook)
        self.assertEqual(practice.count('class="resource-page-preview"'), 5)
        self.assertIn("Download Complete Pack", practice)
        self.assertIn("Download Parent Guide", practice)
        self.assertIn("/resources/weather-and-seasons-change-our-day/", practice)


if __name__ == "__main__":
    unittest.main()
