import hashlib
import json
import unittest
from pathlib import Path

import pymupdf
from PIL import Image


ROOT = Path(__file__).resolve().parents[2]
RESOURCE_ID = "send-a-message-build-test-improve"
SOURCE_DIR = ROOT / "worksheets/grade-1/science" / RESOURCE_ID

LOCKED_HASHES = {
    ROOT / "worksheet-generator/build_send_a_message_v3.py": "e5d8902f6b1df5966a651adfed1a56e5d8e3758f4f2bcfc6151338a1d44ebb8c",
    SOURCE_DIR / f"{RESOURCE_ID}.pdf": "94391de447a899d14a5bca043c8efa641dc272d72f78f08cc75071b10fdbf3cf",
    SOURCE_DIR / f"{RESOURCE_ID}-p1-plan-and-build.pdf": "45e4b8e8f87f1d8a48bfcebe27fe73a88ab632337495322fd0b75c8b39b1144e",
    SOURCE_DIR / f"{RESOURCE_ID}-p2-test-compare-and-improve.pdf": "9fb9e9ecad584f1dc518cb9c01ccc7cb6c73849ea4b6a9acc9db1edfe701e572",
    SOURCE_DIR / f"{RESOURCE_ID}-parent-guide.pdf": "085c3eabdb30d1043185598c24750bf8d74e8e7f29ac3d4881930070ed8aacb5",
    SOURCE_DIR / "preview-1.png": "3727e36db384d110e17536b63296021dcb5662856e837a7ffb5393a3bce26590",
    SOURCE_DIR / "preview-2.png": "8ef7991a6003111310a39d0db271b87bcba490f4179da1b5c6a044a53267a9a8",
    SOURCE_DIR / "preview-guide.png": "8655878025e94b911e4bca2e1d0a603f5541c624de6a641d5ae38610120a7777",
}


class SendAMessageIntegrationTests(unittest.TestCase):
    def test_locked_source_hashes_match_the_muse_handoff(self):
        for path, expected in LOCKED_HASHES.items():
            self.assertTrue(path.is_file(), path)
            content = path.read_bytes()
            if path.suffix == ".py":
                content = content.replace(b"\r\n", b"\n")
            self.assertEqual(hashlib.sha256(content).hexdigest(), expected, path)

    def test_catalog_entry_is_a_two_page_sound_resource(self):
        path = ROOT / "catalog/resources/grade-1/science-discovery/sound" / f"{RESOURCE_ID}.json"
        resource = json.loads(path.read_text(encoding="utf-8"))
        self.assertEqual(resource["id"], RESOURCE_ID)
        self.assertEqual(resource["ordering"]["catalog"], 177)
        self.assertEqual(resource["taxonomy"]["topic"], "sound")
        self.assertEqual(len(resource["pages"]), 2)
        self.assertTrue(resource["assets"]["answerKeyPdf"].endswith("-parent-guide.pdf"))

    def test_publisher_contract_covers_bundle_pages_previews_and_parent_guide(self):
        path = ROOT / "worksheet-generator/content" / f"{RESOURCE_ID}.json"
        contract = json.loads(path.read_text(encoding="utf-8"))
        self.assertEqual(contract["asset_output"]["resource_id"], RESOURCE_ID)
        self.assertEqual(contract["asset_output"]["expected_page_count"], 2)
        self.assertTrue(contract["answer_key_pdf"].endswith("-parent-guide.pdf"))

    def test_bundle_pages_match_the_individual_pdfs(self):
        bundle_path = SOURCE_DIR / f"{RESOURCE_ID}.pdf"
        page_directory = SOURCE_DIR / RESOURCE_ID
        with pymupdf.open(bundle_path) as bundle:
            self.assertEqual(bundle.page_count, 2)
            for number in (1, 2):
                with pymupdf.open(page_directory / f"page-{number:02d}.pdf") as individual:
                    self.assertEqual(individual.page_count, 1)
                    self.assertEqual(tuple(individual[0].rect), (0.0, 0.0, 612.0, 792.0))
                    expected = bundle[number - 1].get_pixmap(dpi=144, alpha=False)
                    actual = individual[0].get_pixmap(dpi=144, alpha=False)
                    self.assertEqual(actual.samples, expected.samples)

        with pymupdf.open(SOURCE_DIR / f"{RESOURCE_ID}-parent-guide.pdf") as guide:
            self.assertEqual(guide.page_count, 1)
            self.assertEqual(tuple(guide[0].rect), (0.0, 0.0, 612.0, 792.0))

    def test_supplied_previews_have_production_dimensions(self):
        for name in ("preview-1.png", "preview-2.png", "preview-guide.png"):
            with Image.open(SOURCE_DIR / name) as preview:
                self.assertEqual(preview.size, (2550, 3300))


if __name__ == "__main__":
    unittest.main()
