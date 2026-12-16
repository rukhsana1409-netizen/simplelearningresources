"""Focused integration checks for How Do We Get What We Need or Want?"""

from __future__ import annotations

import hashlib
import json
import unittest
from pathlib import Path

import pymupdf
from PIL import Image


ROOT = Path(__file__).resolve().parents[2]
SOURCE = ROOT / "worksheets/grade-1/social-studies/how-we-get-what-we-need-or-want"
PAGE_ROOT = SOURCE / "how-we-get-what-we-need-or-want"
PREVIEW_ROOT = ROOT / "thumbnails/grade-1/social-studies/economics/how-we-get-what-we-need-or-want"
CATALOG = ROOT / "catalog/resources/grade-1/social-studies/economics-grade-1/how-we-get-what-we-need-or-want.json"


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


class HowWeGetWhatWeNeedOrWantTests(unittest.TestCase):
    def test_locked_handoff_files_match_approved_hashes(self):
        expected = {
            "worksheets/grade-1/social-studies/how-we-get-what-we-need-or-want/how-we-get-what-we-need-or-want.pdf": "620fdd4ea654a7e5c0761a0499644ae8f0ab300db34e09b7a528b5594d598b03",
            "worksheets/grade-1/social-studies/how-we-get-what-we-need-or-want/how-we-get-what-we-need-or-want-p1-who-makes-it-who-uses-it.pdf": "632eb001c98ec1ca87c7a6f9231d1315e64491e80281f783f284e641219c465f",
            "worksheets/grade-1/social-studies/how-we-get-what-we-need-or-want/how-we-get-what-we-need-or-want-p2-what-does-this-family-use.pdf": "f557390393aef8b6d9c1a2b6378b2e043ad0b3ae41fbdaebe652046d972918be",
            "worksheets/grade-1/social-studies/how-we-get-what-we-need-or-want/how-we-get-what-we-need-or-want-p3-i-cannot-have-both.pdf": "2fad8a7172afbf367c307a34f95dfe942930ad344fc81712343372332319f73e",
            "worksheets/grade-1/social-studies/how-we-get-what-we-need-or-want/how-we-get-what-we-need-or-want-p4-lets-trade.pdf": "38873905d2a050955cba735e3c6c7b20f4f584c50e8fe205c5982aca2c09396f",
            "worksheets/grade-1/social-studies/how-we-get-what-we-need-or-want/how-we-get-what-we-need-or-want-p5-jobs-help-us-all.pdf": "5516a582f9ee8d572072d076843b9c8b1c684c5034657efa76bb735b08cf2a86",
            "worksheets/grade-1/social-studies/how-we-get-what-we-need-or-want/how-we-get-what-we-need-or-want-parent-guide.pdf": "3b54ceeff028cc58fdcc40b9c8088d563ae6685bf783dcac4d8c3b605f7da773",
        }
        for relative_path, expected_hash in expected.items():
            with self.subTest(path=relative_path):
                self.assertEqual(sha256(ROOT / relative_path), expected_hash)

        builder = ROOT / "worksheet-generator/build_how_we_get_what_we_need_or_want_v2.py"
        normalized_builder = builder.read_bytes().replace(b"\r\n", b"\n")
        self.assertEqual(
            hashlib.sha256(normalized_builder).hexdigest(),
            "dbda813129b102f6d6426a5baa5976ab3a7d002f9e37e9aefc6d9ddfe412e5a8",
        )

    def test_canonical_pages_and_previews_preserve_supplied_assets(self):
        source_pages = [
            "how-we-get-what-we-need-or-want-p1-who-makes-it-who-uses-it.pdf",
            "how-we-get-what-we-need-or-want-p2-what-does-this-family-use.pdf",
            "how-we-get-what-we-need-or-want-p3-i-cannot-have-both.pdf",
            "how-we-get-what-we-need-or-want-p4-lets-trade.pdf",
            "how-we-get-what-we-need-or-want-p5-jobs-help-us-all.pdf",
        ]
        with pymupdf.open(SOURCE / "how-we-get-what-we-need-or-want.pdf") as bundle:
            self.assertEqual(bundle.page_count, 5)
            for index, source_name in enumerate(source_pages, start=1):
                self.assertEqual((SOURCE / source_name).read_bytes(), (PAGE_ROOT / f"page-{index:02d}.pdf").read_bytes())
                self.assertEqual((SOURCE / f"preview-{index}.png").read_bytes(), (PREVIEW_ROOT / f"page-{index:02d}.png").read_bytes())
                with Image.open(PREVIEW_ROOT / f"page-{index:02d}.png") as preview:
                    self.assertEqual(preview.size, (2550, 3300))
        with pymupdf.open(SOURCE / "how-we-get-what-we-need-or-want-parent-guide.pdf") as guide:
            self.assertEqual(guide.page_count, 2)

    def test_catalog_identity_taxonomy_and_assets(self):
        resource = json.loads(CATALOG.read_text(encoding="utf-8"))
        self.assertEqual(resource["id"], "how-we-get-what-we-need-or-want")
        self.assertEqual(resource["routing"]["slug"], "how-we-get-what-we-need-or-want")
        self.assertEqual(resource["ordering"]["catalog"], 178)
        self.assertEqual(resource["taxonomy"], {
            "grade": "grade-1",
            "subject": "social-studies",
            "topic": "economics-grade-1",
            "skills": ["how-we-get-what-we-need-or-want-grade-1"],
        })
        self.assertEqual(len(resource["pages"]), 5)
        self.assertEqual(resource["assets"]["answerKeyPdf"], "worksheets/grade-1/social-studies/how-we-get-what-we-need-or-want/how-we-get-what-we-need-or-want-parent-guide.pdf")

    def test_generated_page_uses_canonical_url_and_parent_guide(self):
        html = (ROOT / "resources/how-we-get-what-we-need-or-want/index.html").read_text(encoding="utf-8")
        self.assertIn('<link rel="canonical" href="https://simplelearningresources.com/resources/how-we-get-what-we-need-or-want/">', html)
        self.assertIn("Download Complete Pack", html)
        self.assertIn("Download Parent Guide", html)
        self.assertEqual(html.count('class="resource-page-preview"'), 5)


if __name__ == "__main__":
    unittest.main()
