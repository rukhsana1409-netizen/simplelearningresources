import hashlib
import json
import unittest
from pathlib import Path

import pymupdf
from PIL import Image


ROOT = Path(__file__).resolve().parents[2]
SOURCE = ROOT / "worksheets/grade-1/social-studies/us-national-holidays"
CATALOG = ROOT / "catalog/resources/grade-1/social-studies/history-grade-1"


def digest(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def load(name: str) -> dict:
    return json.loads((CATALOG / name).read_text(encoding="utf-8"))


class UsNationalHolidaysTests(unittest.TestCase):
    def test_locked_bundles_match_the_handoff(self):
        expected = {
            SOURCE / "holidays-textbook-final.pdf": "891741e2b5f3f7b5a7cd49ca2d4620fc6f1404921c6e5bbb345de4bc4c04d0ff",
            SOURCE / "holidays-practice-final.pdf": "db2f3b364fb872a581ccc974847312392c6ec01fcccc606cc93aa27422a77702",
            SOURCE / "holidays-parent-guide-final.pdf": "0e38828fce4fb3feb45a5af6049a29913e6df2030bdd9e378a609f3cdf904316",
        }
        for path, expected_hash in expected.items():
            self.assertEqual(digest(path), expected_hash, path)

    def test_production_pdfs_are_byte_identical_to_approved_sources(self):
        pairs = [
            (
                SOURCE / "holidays-textbook-final.pdf",
                ROOT / "textbooks/grade-1/social-studies/us-national-holidays/us-national-holidays.pdf",
            ),
            (
                SOURCE / "holidays-practice-final.pdf",
                ROOT / "worksheets/grade-1/social-studies/us-national-holidays-practice/us-national-holidays-practice.pdf",
            ),
            (
                SOURCE / "holidays-parent-guide-final.pdf",
                ROOT / "worksheets/grade-1/social-studies/us-national-holidays-practice/us-national-holidays-parent-guide.pdf",
            ),
        ]
        for number in range(1, 9):
            pairs.append((
                SOURCE / f"holidays-textbook-final-p{number}.pdf",
                ROOT / f"textbooks/grade-1/social-studies/us-national-holidays/us-national-holidays/page-{number:02}.pdf",
            ))
        for number in range(1, 6):
            pairs.append((
                SOURCE / f"holidays-practice-final-p{number}.pdf",
                ROOT / f"worksheets/grade-1/social-studies/us-national-holidays-practice/us-national-holidays-practice/page-{number:02}.pdf",
            ))
        for approved, production in pairs:
            self.assertEqual(digest(production), digest(approved), production)

    def test_approved_previews_supply_standard_production_thumbnails(self):
        supplied = sorted(SOURCE.glob("preview-teach-*.png"))
        supplied += sorted(SOURCE.glob("preview-practice-*.png"))
        production = sorted((ROOT / "thumbnails/grade-1/social-studies/history/us-national-holidays").glob("*.png"))
        production += sorted((ROOT / "thumbnails/grade-1/social-studies/history/us-national-holidays-practice").glob("*.png"))
        self.assertEqual((len(supplied), len(production)), (13, 13))
        for preview in supplied:
            with Image.open(preview) as image:
                self.assertEqual(image.size, (935, 1210), preview)
        for preview in production:
            with Image.open(preview) as image:
                self.assertEqual(image.size, (1224, 1584), preview)

    def test_pdf_page_counts_and_letter_dimensions(self):
        for path, expected_pages in (
            (SOURCE / "holidays-textbook-final.pdf", 8),
            (SOURCE / "holidays-practice-final.pdf", 5),
            (SOURCE / "holidays-parent-guide-final.pdf", 2),
        ):
            with pymupdf.open(path) as document:
                self.assertEqual(document.page_count, expected_pages)
                self.assertTrue(all(page.rect.width == 612 and page.rect.height == 792 for page in document))

    def test_catalog_pair_is_consecutive_reciprocal_and_in_history(self):
        textbook = load("us-national-holidays.json")
        practice = load("us-national-holidays-practice.json")
        self.assertEqual((textbook["ordering"]["catalog"], practice["ordering"]["catalog"]), (188, 189))
        self.assertEqual((textbook["ordering"]["withinTopic"], practice["ordering"]["withinTopic"]), (1, 2))
        self.assertEqual(textbook["resourceType"], "mini-textbook")
        self.assertEqual(practice["resourceType"], "worksheet-pack")
        self.assertEqual(textbook["taxonomy"]["topic"], "history-grade-1")
        self.assertEqual(practice["taxonomy"]["topic"], "history-grade-1")
        self.assertEqual(textbook["relatedResources"], [practice["id"]])
        self.assertEqual(practice["relatedResources"], [textbook["id"]])
        self.assertEqual(len(textbook["pages"]), 8)
        self.assertEqual(len(practice["pages"]), 5)

    def test_generated_pages_use_textbook_and_practice_surfaces(self):
        textbook = (ROOT / "resources/us-national-holidays/index.html").read_text(encoding="utf-8")
        practice = (ROOT / "resources/us-national-holidays-practice/index.html").read_text(encoding="utf-8")
        self.assertEqual(textbook.count("data-textbook-reader-page data-page-number="), 8)
        self.assertIn("Download Complete Book (PDF)", textbook)
        self.assertIn("/resources/us-national-holidays-practice/", textbook)
        self.assertEqual(practice.count('class="resource-page-preview"'), 5)
        self.assertIn("Download Complete Pack", practice)
        self.assertIn("Download Parent Guide", practice)
        self.assertIn("/resources/us-national-holidays/", practice)


if __name__ == "__main__":
    unittest.main()
