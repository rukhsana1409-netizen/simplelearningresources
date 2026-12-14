import hashlib
import json
import unittest
from pathlib import Path

import pymupdf
from PIL import Image


ROOT = Path(__file__).resolve().parents[2]


RESOURCES = {
    "light-and-its-sources": (162, "light-and-its-sources-practice", 7, "2f75682ff8df34b2b9db0ccbb069019b9262f4aa3cb079d7ff9f7e7abe7873f0"),
    "light-and-materials": (164, "light-and-materials-practice", 7, "1c1096c71e5f24106f5a6883e658b46b865671159d104e0fb2d0551521b32ffc"),
    "sound-and-vibrations": (166, "sound-and-vibrations-practice", 7, "3464bd0a80353007ed2f2bb94493b0572a7eb5497989a6ef4bd277377b56637f"),
    "plant-and-animal-parts-and-their-functions": (168, "plant-and-animal-parts-and-their-functions-practice", 7, "48b6ee683745e31f10019e94057d59d5cc2b9ec9e2090ac9f25c6232babece96"),
    "how-animals-care-for-their-young": (170, "how-animals-care-for-their-young-practice", 7, "ecc2b0eb17305ad0c69ac1df6667501766eff6eabbd6793c9537a19603edb6df"),
    "light-and-its-sources-practice": (163, "light-and-its-sources", 5, "8197e5c40a67cc1faacf5e88af3cc7f20394575f1dd7e181a899c8043c22936b"),
    "light-and-materials-practice": (165, "light-and-materials", 5, "8b4e762e9e3fc5184f61d7ac374edc5ad4d5f76c6d6be7e122a99ab89ff8a85d"),
    "sound-and-vibrations-practice": (167, "sound-and-vibrations", 5, "07344452bfa6cce1c1a90ad0934a27a4723432ab788a3c81967a1f6760080f9b"),
}

SOURCE_COPIES = {
    "light-and-its-sources": ("worksheets/grade-1/science/light-and-its-sources", "light-and-its-sources-p?-*-refresh-v2.pdf", "book1-refresh-v2-page-*.png"),
    "light-and-materials": ("worksheets/grade-1/science/light-and-materials", "light-and-materials-p?-*-refresh-v2.pdf", "book2-refresh-v2-page-*.png"),
    "sound-and-vibrations": ("worksheets/grade-1/science/sound-and-vibrations", "sound-and-vibrations-p?-*-refresh-v3.pdf", "book3-refresh-v3-page-*.png"),
    "plant-and-animal-parts-and-their-functions": ("worksheets/grade-1/science/plant-and-animal-parts-and-their-functions", "plant-and-animal-parts-and-their-functions-p?-*-refresh-v3.pdf", "preview-*-refresh-v3.png"),
    "how-animals-care-for-their-young": ("worksheets/grade-1/science/how-animals-care-for-their-young", "how-animals-care-for-their-young-p?-*-refresh-v2.pdf", "preview-*-refresh-v2.png"),
    "light-and-its-sources-practice": ("worksheets/grade-1/science/light-and-its-sources-practice", "light-and-its-sources-practice-p?-*-refresh-v2.pdf", "book1-practice-refresh-v2-page-*.png"),
    "light-and-materials-practice": ("worksheets/grade-1/science/light-and-materials-practice", "light-and-materials-practice-p?-*-refresh-v1.pdf", "book2-practice-refresh-page-*.png"),
    "sound-and-vibrations-practice": ("worksheets/grade-1/science/sound-and-vibrations-practice", "sound-and-vibrations-practice-refresh-v2-p?-*.pdf", "book3-practice-refresh-v2-page-*.png"),
}


def load_catalog_resource(resource_id: str) -> dict:
    matches = list((ROOT / "catalog" / "resources").rglob(f"{resource_id}.json"))
    if len(matches) != 1:
        raise AssertionError(f"Expected one catalog record for {resource_id}, found {matches}")
    return json.loads(matches[0].read_text(encoding="utf-8"))


class ScienceVisualRefreshBatchTests(unittest.TestCase):
    def test_stable_identities_and_versioned_assets(self):
        for resource_id, (catalog_number, related_id, page_count, bundle_hash) in RESOURCES.items():
            with self.subTest(resource_id=resource_id):
                resource = load_catalog_resource(resource_id)
                self.assertEqual(resource["id"], resource_id)
                self.assertEqual(resource["routing"]["slug"], resource_id)
                self.assertEqual(resource["ordering"]["catalog"], catalog_number)
                self.assertIn(related_id, resource["relatedResources"])
                self.assertEqual(len(resource["pages"]), page_count)
                self.assertIn("refresh-v", resource["assets"]["bundlePdf"])
                self.assertIn("refresh-v", resource["assets"]["pagePdfDirectory"])
                self.assertIn("refresh-v", resource["assets"]["previewDirectory"])
                bundle = ROOT / resource["assets"]["bundlePdf"]
                self.assertEqual(hashlib.sha256(bundle.read_bytes()).hexdigest(), bundle_hash)
                with pymupdf.open(bundle) as document:
                    self.assertEqual(document.page_count, page_count)

    def test_page_pdfs_and_previews_are_complete(self):
        for resource_id, (_, _, page_count, _) in RESOURCES.items():
            with self.subTest(resource_id=resource_id):
                resource = load_catalog_resource(resource_id)
                page_dir = ROOT / resource["assets"]["pagePdfDirectory"]
                preview_dir = ROOT / resource["assets"]["previewDirectory"]
                self.assertEqual(len(list(page_dir.glob("page-*.pdf"))), page_count)
                previews = sorted(preview_dir.glob("page-*.png"))
                self.assertEqual(len(previews), page_count)
                for preview in previews:
                    with Image.open(preview) as image:
                        self.assertEqual(image.size, (2550, 3300))

    def test_versioned_pages_and_previews_match_locked_handoff_files(self):
        for resource_id, (source_directory, page_glob, preview_glob) in SOURCE_COPIES.items():
            with self.subTest(resource_id=resource_id):
                resource = load_catalog_resource(resource_id)
                source_root = ROOT / source_directory
                source_pages = sorted(source_root.glob(page_glob))
                source_previews = sorted(source_root.glob(preview_glob))
                production_pages = sorted((ROOT / resource["assets"]["pagePdfDirectory"]).glob("page-*.pdf"))
                production_previews = sorted((ROOT / resource["assets"]["previewDirectory"]).glob("page-*.png"))
                self.assertEqual(
                    [hashlib.sha256(path.read_bytes()).hexdigest() for path in production_pages],
                    [hashlib.sha256(path.read_bytes()).hexdigest() for path in source_pages],
                )
                self.assertEqual(
                    [hashlib.sha256(path.read_bytes()).hexdigest() for path in production_previews],
                    [hashlib.sha256(path.read_bytes()).hexdigest() for path in source_previews],
                )

    def test_practice_parent_guides_are_versioned(self):
        for resource_id in (
            "light-and-its-sources-practice",
            "light-and-materials-practice",
            "sound-and-vibrations-practice",
        ):
            with self.subTest(resource_id=resource_id):
                resource = load_catalog_resource(resource_id)
                guide_path = resource["assets"]["answerKeyPdf"]
                self.assertIn("refresh-v", guide_path)
                self.assertTrue((ROOT / guide_path).is_file())

    def test_generated_pages_keep_canonical_and_reciprocal_links(self):
        for resource_id, (_, related_id, _, _) in RESOURCES.items():
            with self.subTest(resource_id=resource_id):
                source = (ROOT / "resources" / resource_id / "index.html").read_text(encoding="utf-8")
                self.assertIn(
                    f'<link rel="canonical" href="https://simplelearningresources.com/resources/{resource_id}/">',
                    source,
                )
                self.assertIn(f'/resources/{related_id}/', source)
                self.assertIn("refresh-v", source)

    def test_published_catalog_count_is_unchanged(self):
        records = [
            json.loads(path.read_text(encoding="utf-8"))
            for path in (ROOT / "catalog" / "resources").rglob("*.json")
        ]
        self.assertEqual(sum(record["status"] == "published" for record in records), 175)


if __name__ == "__main__":
    unittest.main()
