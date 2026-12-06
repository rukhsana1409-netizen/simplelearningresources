import hashlib
import json
import sys
import unittest
from pathlib import Path

from PIL import Image


ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "site-tools"))

from catalog_lib import load_resources, load_site, load_taxonomy, validate_catalog  # noqa: E402
from static_resource_pages import render_page  # noqa: E402


class PreviewPerformancePilotTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.resources = load_resources()
        cls.animals = next(resource for resource in cls.resources if resource["id"] == "animals")
        cls.site = load_site()
        cls.taxonomy = load_taxonomy()

    def test_animals_uses_webp_picture_with_png_fallback_and_loading_contract(self):
        html, _ = render_page(self.animals, self.resources, self.site, self.taxonomy)
        self.assertEqual(html.count('<source type="image/webp"'), 5)
        self.assertEqual(html.count("<picture>"), 5)
        self.assertIn("page-02.webp", html)
        self.assertIn("page-02.png", html)
        self.assertEqual(html.count('loading="eager"'), 1)
        self.assertEqual(html.count('loading="lazy"'), 4)
        stylesheet = (ROOT / "resource-pages.css").read_text(encoding="utf-8")
        template_stylesheet = (
            ROOT / "site-tools/templates/resource-pages.css"
        ).read_text(encoding="utf-8")
        self.assertIn(".resource-preview-link picture", stylesheet)
        self.assertEqual(stylesheet, template_stylesheet)

    def test_nonpilot_resource_keeps_existing_png_markup(self):
        resource = next(resource for resource in self.resources if resource["id"] == "plants")
        html, _ = render_page(resource, self.resources, self.site, self.taxonomy)
        self.assertNotIn('<source type="image/webp"', html)
        self.assertNotIn("<picture>", html)
        self.assertIn("page-01.png", html)

    def test_catalog_and_publisher_contract_limit_webp_to_animals(self):
        validate_catalog(self.site, self.taxonomy, self.resources)
        webp_resources = [resource["id"] for resource in self.resources if resource["assets"].get("webPreview")]
        self.assertEqual(webp_resources, ["animals"])
        contract = json.loads(
            (ROOT / "worksheet-generator/content/animals.json").read_text(encoding="utf-8")
        )
        self.assertEqual(
            contract["asset_output"]["web_preview_directory"],
            "thumbnails/preschool/thinking/animals/animals/web-v1",
        )
        self.assertEqual(
            self.animals["assets"]["webPreview"]["directory"],
            "thumbnails/preschool/thinking/animals/animals/web-v1",
        )

    def test_webp_files_are_lightweight_and_original_assets_are_unchanged(self):
        original_hashes = {
            "page-01.png": "569367c95561f3f3611ee885df2061e169f476bf634b6981ccce3b71ba979000",
            "page-02.png": "f2dbcc29cff5f664154286dd44e0b772d3e849654e4dbd8bb252cd5528d0ce92",
            "page-03.png": "58c243e5172d9ee558083769329006a58f13617ea157c99650198ddee9935463",
            "page-04.png": "f90a1a188a884c4747e76e1d1b43cc8cdc5ab2dd144b946a1e8d190e6d2995c5",
            "page-05.png": "126a7ba3313c740ed251de30e0242d78d3824e8eb70176acd653ce887d4cea8f",
        }
        preview_directory = ROOT / "thumbnails/preschool/thinking/animals/animals"
        for filename, expected_hash in original_hashes.items():
            original = preview_directory / filename
            self.assertEqual(hashlib.sha256(original.read_bytes()).hexdigest(), expected_hash)
            webp = preview_directory / "web-v1" / original.with_suffix(".webp").name
            self.assertTrue(webp.is_file())
            with Image.open(webp) as image:
                self.assertEqual(image.size, (612, 792))
                self.assertEqual(image.format, "WEBP")
            self.assertLess(webp.stat().st_size, original.stat().st_size * 0.2)

        expected_pdf_hash = "b944b47ac22b23ef94c8787c93b46753396acb6de17589a35424a8fc26e6a6ef"
        bundle = ROOT / "worksheets/preschool/thinking/animals/animals.pdf"
        self.assertEqual(hashlib.sha256(bundle.read_bytes()).hexdigest(), expected_pdf_hash)


if __name__ == "__main__":
    unittest.main()
