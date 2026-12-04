import json
import hashlib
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
        practice = self.by_id["sound-and-vibrations-practice"]
        self.assertEqual(textbook["ordering"]["catalog"], 166)
        self.assertEqual(practice["ordering"]["catalog"], 167)
        self.assertEqual(textbook["resourceType"], "mini-textbook")
        self.assertEqual(practice["resourceType"], "worksheet-pack")
        self.assertEqual(textbook["relatedResources"][0], practice["id"])
        self.assertEqual(practice["relatedResources"], [textbook["id"]])
        self.assertEqual(len(textbook["pages"]), 7)
        self.assertNotIn("answerKeyPdf", textbook["assets"])
        html, related_ids = render_page(textbook, self.resources, self.site, self.taxonomy)
        self.assertIn("Science mini-textbook", html)
        self.assertIn("Download Complete Book (PDF)", html)
        self.assertIn('class="textbook-reader" data-textbook-reader', html)
        self.assertEqual(html.count('class="textbook-reader-page"'), 7)
        self.assertNotIn('class="page-download"', html)
        self.assertEqual(
            related_ids,
            ["sound-and-vibrations-practice", "light-and-materials", "light-and-its-sources"],
        )

    def test_sound_and_vibrations_practice_links_back_to_book(self):
        practice = self.by_id["sound-and-vibrations-practice"]
        html, related_ids = render_page(practice, self.resources, self.site, self.taxonomy)
        self.assertIn("Download Complete Pack", html)
        self.assertIn("Download Parent Guide", html)
        self.assertIn("Sound and Vibrations", html)
        self.assertEqual(related_ids, ["sound-and-vibrations"])

    def test_corrected_light_and_materials_assets_are_locked(self):
        expected = {
            "worksheets/grade-1/science/light-and-materials-practice/light-and-materials-practice.pdf": "aa36f2a1225450cc31aae3776606b73e781899ec98b28a0fb5f78b49cfe4fcc0",
            "worksheets/grade-1/science/light-and-materials-practice/light-and-materials-practice-p2-what-can-light-pass-through.pdf": "97a85084715acc2ced019bc47b80628596ac6a4539fbcf1625e4b71b233796c5",
            "worksheets/grade-1/science/light-and-materials-practice/light-and-materials-practice-parent-guide.pdf": "84045678e5cce8caddeba596075cccd1db199d7548b3402f5b44684943b05f45",
            "worksheets/grade-1/science/light-and-materials-practice/preview-2.png": "818588e48c49ef24b99cc78c5eeb9234523a5e2d17afbf51fa2b9d1e055fde89",
            "worksheets/grade-1/science/light-and-materials-practice/preview-guide.png": "6fe490c8671be0f49d99ff45de9801c1578b327930375db61258ff0f6e79d0b5",
        }
        for relative_path, expected_hash in expected.items():
            actual_hash = hashlib.sha256((ROOT / relative_path).read_bytes()).hexdigest()
            self.assertEqual(actual_hash, expected_hash, relative_path)

        resource = self.by_id["light-and-materials-practice"]
        self.assertTrue(resource["assets"]["bundlePdf"].endswith("-v2.pdf"))
        self.assertTrue(resource["assets"]["answerKeyPdf"].endswith("-v2-parent-guide.pdf"))
        self.assertTrue(resource["assets"]["pagePdfDirectory"].endswith("-v2"))
        self.assertTrue(resource["assets"]["previewDirectory"].endswith("-v2"))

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

    def test_grade_one_science_resources_are_split_between_light_and_sound(self):
        expected_topics = {
            "light-and-its-sources": "light",
            "light-and-its-sources-practice": "light",
            "light-and-materials": "light",
            "light-and-materials-practice": "light",
            "sound-and-vibrations": "sound",
            "sound-and-vibrations-practice": "sound",
        }
        for resource_id, topic_id in expected_topics.items():
            resource = self.by_id[resource_id]
            self.assertEqual(resource["taxonomy"]["topic"], topic_id)
            self.assertEqual(resource["legacy"]["backLabel"], f"Back to {topic_id.title()}")
            self.assertIn(f"topic={topic_id.title()}", resource["legacy"]["backHref"])

        grade_one_topics = {
            topic["id"]: topic
            for topic in self.taxonomy["topics"]
            if topic["grade"] == "grade-1" and topic["subject"] == "science-discovery"
        }
        self.assertIn("light", grade_one_topics)
        self.assertIn("sound", grade_one_topics)
        self.assertNotIn("light-and-sound", grade_one_topics)

    def test_old_grade_one_light_and_sound_route_redirects_to_light(self):
        topic_page = (ROOT / "topic.html").read_text(encoding="utf-8")
        self.assertIn('topic === "Light & Sound"', topic_page)
        self.assertIn('query.set("topic", "Light")', topic_page)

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
        sound_practice = json.loads(
            (ROOT / "worksheet-generator/content/sound-and-vibrations-practice.json").read_text(encoding="utf-8")
        )
        self.assertEqual(materials_practice["asset_output"]["expected_page_count"], 5)
        self.assertTrue(materials_practice["answer_key_pdf"].endswith("-parent-guide.pdf"))
        self.assertEqual(sound["asset_output"]["expected_page_count"], 7)
        self.assertNotIn("answer_key_pdf", sound)
        self.assertEqual(sound_practice["asset_output"]["expected_page_count"], 5)
        self.assertTrue(sound_practice["answer_key_pdf"].endswith("-parent-guide.pdf"))


if __name__ == "__main__":
    unittest.main()
