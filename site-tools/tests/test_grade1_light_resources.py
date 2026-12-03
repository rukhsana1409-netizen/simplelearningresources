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
        self.assertIn("Download Complete Book (PDF)", html)
        self.assertIn('class="textbook-hero-cover"', html)
        self.assertIn('body class="static-resource-page static-resource-page--textbook"', html)
        self.assertIn('class="textbook-reader" data-textbook-reader', html)
        self.assertIn('data-textbook-reader-previous', html)
        self.assertIn('data-textbook-reader-next', html)
        self.assertIn('data-textbook-reader-counter', html)
        self.assertEqual(html.count('class="textbook-reader-page"'), 7)
        self.assertNotIn('class="page-download"', html)
        self.assertNotIn('class="resource-page-preview"', html)
        self.assertIn("Open Practice Worksheets", html)
        self.assertNotIn("Worksheet pages", html)
        self.assertEqual(related_ids, ["light-and-its-sources-practice"])

    def test_light_and_materials_uses_the_shared_textbook_reader(self):
        textbook = self.by_id["light-and-materials"]
        practice = self.by_id["light-and-materials-practice"]
        self.assertEqual(textbook["ordering"]["catalog"], 164)
        self.assertEqual(practice["ordering"]["catalog"], 165)
        self.assertEqual(textbook["resourceType"], "mini-textbook")
        self.assertEqual(practice["resourceType"], "worksheet-pack")
        self.assertEqual(textbook["relatedResources"][0], practice["id"])
        self.assertEqual(practice["relatedResources"], [textbook["id"]])
        self.assertEqual(len(textbook["pages"]), 7)
        html, related_ids = render_page(textbook, self.resources, self.site, self.taxonomy)
        self.assertIn("Download Complete Book (PDF)", html)
        self.assertIn('body class="static-resource-page static-resource-page--textbook"', html)
        self.assertEqual(html.count('class="textbook-reader-page"'), 7)
        self.assertNotIn('class="page-download"', html)
        self.assertIn("Open Practice Worksheets", html)
        self.assertIn("Light and Materials Practice", html)
        self.assertEqual(related_ids, ["light-and-materials-practice", "light-and-its-sources"])

    def test_light_and_materials_practice_links_back_to_book(self):
        practice = self.by_id["light-and-materials-practice"]
        html, related_ids = render_page(practice, self.resources, self.site, self.taxonomy)
        self.assertIn("Download Complete Pack", html)
        self.assertIn("Download Parent Guide", html)
        self.assertIn("Light and Materials", html)
        self.assertEqual(related_ids, ["light-and-materials"])

    def test_sound_and_vibrations_uses_shared_textbook_reader(self):
        textbook = self.by_id["sound-and-vibrations"]
        self.assertEqual(textbook["ordering"]["catalog"], 166)
        self.assertEqual(textbook["resourceType"], "mini-textbook")
        self.assertEqual(len(textbook["pages"]), 7)
        self.assertNotIn("answerKeyPdf", textbook["assets"])
        html, related_ids = render_page(textbook, self.resources, self.site, self.taxonomy)
        self.assertIn("Science mini-textbook", html)
        self.assertIn("Download Complete Book (PDF)", html)
        self.assertIn('class="textbook-reader" data-textbook-reader', html)
        self.assertEqual(html.count('class="textbook-reader-page"'), 7)
        self.assertNotIn('class="page-download"', html)
        self.assertEqual(related_ids, ["light-and-materials", "light-and-its-sources"])

    def test_topic_listing_is_resource_type_aware(self):
        topic = (ROOT / "topic.html").read_text(encoding="utf-8")
        runtime = (ROOT / "site-tools/generate_production_runtime.py").read_text(encoding="utf-8")
        reader_script = (ROOT / "site-tools/templates/resource-pages.js").read_text(encoding="utf-8")
        self.assertIn("f\"resourceType:{js_string(resource.get('resourceType', 'worksheet'))}\"", runtime)
        self.assertIn('resource.resourceType === "mini-textbook"', topic)
        self.assertIn('(Mini-Textbook)', topic)
        self.assertIn('View Textbook', topic)
        self.assertIn('View Worksheets', topic)
        self.assertIn('Explore science mini-textbooks and printable practice worksheets.', topic)
        self.assertIn('[data-textbook-reader]', reader_script)
        self.assertIn('touchstart', reader_script)
        self.assertIn('touchend', reader_script)

    def test_textbook_reader_styles_preserve_page_shape_and_mobile_layout(self):
        css = (ROOT / "site-tools/templates/resource-pages.css").read_text(encoding="utf-8")
        self.assertIn(".resource-page-hero--textbook", css)
        self.assertIn("aspect-ratio:8.5 / 11", css)
        self.assertIn("object-fit:contain", css)
        self.assertRegex(
            css,
            r"(?s)@media \(max-width:768px\).*?\.resource-page-hero--textbook \{\s*grid-template-columns:minmax\(0,1fr\)",
        )
        self.assertRegex(
            css,
            r"(?s)@media \(max-width:520px\).*?\.textbook-reader-controls \{.*?grid-template-columns:1fr 1fr",
        )
        self.assertIn(".static-resource-page--textbook .resource-page-main", css)
        self.assertIn("width:calc(100% - 16px)", css)
        self.assertIn(".resource-preview-section--textbook", css)
        self.assertIn("padding:14px 6px 16px", css)
        self.assertIn(".resource-page-hero--textbook", css)
        self.assertIn("gap:16px", css)
        self.assertIn("min-height:0", css)
        self.assertRegex(
            css,
            r"(?s)@media \(max-width:520px\).*?\.textbook-reader-page img \{.*?height:auto",
        )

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

        materials = json.loads(
            (ROOT / "textbook-generator/content/light-and-materials.json").read_text(encoding="utf-8")
        )
        self.assertEqual(materials["asset_output"]["expected_page_count"], 7)
        self.assertNotIn("answer_key_pdf", materials)

        materials_practice = json.loads(
            (ROOT / "worksheet-generator/content/light-and-materials-practice.json").read_text(encoding="utf-8")
        )
        sound = json.loads(
            (ROOT / "textbook-generator/content/sound-and-vibrations.json").read_text(encoding="utf-8")
        )
        self.assertEqual(materials_practice["asset_output"]["expected_page_count"], 5)
        self.assertTrue(materials_practice["answer_key_pdf"].endswith("-parent-guide.pdf"))
        self.assertEqual(sound["asset_output"]["expected_page_count"], 7)
        self.assertNotIn("answer_key_pdf", sound)


if __name__ == "__main__":
    unittest.main()
