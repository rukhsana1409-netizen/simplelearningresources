import json
import sys
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "site-tools"))

from catalog_lib import load_resources, load_site, load_taxonomy, validate_catalog  # noqa: E402
from static_resource_pages import render_page  # noqa: E402


class GradeOneLightResourcesTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.site = load_site()
        cls.taxonomy = load_taxonomy()
        cls.resources = load_resources()
        cls.by_id = {resource["id"]: resource for resource in cls.resources}

    def test_catalog_registers_learn_then_practice(self):
        validate_catalog(self.site, self.taxonomy, self.resources)
        textbook = self.by_id["light-and-its-sources"]
        practice = self.by_id["light-and-its-sources-practice"]
        self.assertEqual(textbook["ordering"]["catalog"], 162)
        self.assertEqual(practice["ordering"]["catalog"], 163)
        self.assertEqual(textbook["resourceType"], "mini-textbook")
        self.assertEqual(practice["resourceType"], "worksheet-pack")
        self.assertEqual(textbook["relatedResources"], [practice["id"]])
        self.assertEqual(practice["relatedResources"], [textbook["id"]])

    def test_textbook_page_uses_book_language(self):
        html, related_ids = render_page(
            self.by_id["light-and-its-sources"],
            self.resources,
            self.site,
            self.taxonomy,
        )
        self.assertIn("Science mini-textbook", html)
        self.assertIn("Download Full Book", html)
        self.assertIn('id="pages-heading">Book pages</h2>', html)
        self.assertIn("Preview and read each of the 7 book pages.", html)
        self.assertNotIn("Worksheet pages", html)
        self.assertEqual(related_ids, ["light-and-its-sources-practice"])

    def test_practice_page_links_back_to_textbook(self):
        html, related_ids = render_page(
            self.by_id["light-and-its-sources-practice"],
            self.resources,
            self.site,
            self.taxonomy,
        )
        self.assertIn("Download Complete Pack", html)
        self.assertIn("Download Parent Guide", html)
        self.assertIn("Light and Its Sources", html)
        self.assertEqual(related_ids, ["light-and-its-sources"])

    def test_publisher_contracts_cover_15_and_12_objects(self):
        textbook = json.loads(
            (ROOT / "textbook-generator/content/light-and-its-sources.json").read_text(encoding="utf-8")
        )
        practice = json.loads(
            (ROOT / "worksheet-generator/content/light-and-its-sources-practice.json").read_text(encoding="utf-8")
        )
        self.assertEqual(textbook["asset_output"]["expected_page_count"], 7)
        self.assertNotIn("answer_key_pdf", textbook)
        self.assertEqual(practice["asset_output"]["expected_page_count"], 5)
        self.assertTrue(practice["answer_key_pdf"].endswith("-parent-guide.pdf"))


if __name__ == "__main__":
    unittest.main()
