from __future__ import annotations

import hashlib
import sys
import unittest
from pathlib import Path

import pymupdf


ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "site-tools"))

from catalog_lib import load_resources  # noqa: E402


RESOURCE_ID = "story-book-or-information-book"
SOURCE = ROOT / "worksheets/grade-1/reading" / RESOURCE_ID
BUNDLE = SOURCE / f"{RESOURCE_ID}.pdf"
GUIDE = SOURCE / f"{RESOURCE_ID}-parent-guide.pdf"
PAGES = SOURCE / RESOURCE_ID
PREVIEWS = ROOT / "thumbnails/grade-1/reading/literature" / RESOURCE_ID
BUILDER = ROOT / "worksheet-generator/build_story_book_or_information_book.py"


class Grade1StoryBookOrInformationBookTests(unittest.TestCase):
    def test_locked_handoff_hashes_and_excluded_unused_illustration(self) -> None:
        expected_hashes = {
            BUILDER: "d56c7fb9aadce1dcf3c7202e34ca97d514b828614fa60493532525a23b1c2590",
            BUNDLE: "9669ae2fd32b706706ecc61e596bfbf3b80a0d9ace18caf8b3e2e86aa64bfe1d",
            GUIDE: "8669285044824e8c37008fb074959c2f61798b42be3c6037b28c5dddd87c9d7f",
            PAGES / "page-01.pdf": "58ca696ea31be91f71be31e115effe4b56c1ee0271a16e26e533ca3f141688f0",
            PAGES / "page-02.pdf": "b0b063ef3ed49d1c9e8cecf0f034cae32bc39b52ebabb7096619e1021462e187",
            PAGES / "page-03.pdf": "61b7d816495dd059d14471fb2c327234c3bd7a555f1b23a115f435b8dba00a12",
            PAGES / "page-04.pdf": "c98a8e21f58d98e8c33521614ca72193a7b9f9ae61d033e81daa3a236bb9e594",
            SOURCE / "preview-1.png": "2b36b6466b984a67be644f19207329f02585e5c45088cae68f3d4201d1ee2328",
            SOURCE / "preview-2.png": "48da4faa77213057ca6975b213a8560512b54c52799dbaeb2b372107b6fef97c",
            SOURCE / "preview-3.png": "d5f58be7e7fbb00516c5ad6decb5edee4837842aa02ee387cc06978037eb8686",
            SOURCE / "preview-4.png": "16a572d4b1138550988f5225cb3f5b9184a43a96991a53af2d7ba53b29c30891",
            SOURCE / "preview-5.png": "b8bdd39a3e6b8747d14a3097bf0ef89050deb20313abb51cbbd1b7b6763f3406",
            SOURCE / "sbi-apples.jpg": "512570746c0a453f210d316afabb266db4008dbe0ccffcae1d2ce857d81367ac",
            SOURCE / "sbi-bees.jpg": "8bf9033f41a1973f30ba38d86104189d1a4abdb5c0e9b833342c83663e5ed76a",
            SOURCE / "sbi-cat-danced.jpg": "2dbfeb817764bba64d23077b5df90451125489f215b25386aa1893b9ff9a6855",
            SOURCE / "sbi-luna-umbrella.jpg": "a5c78d570eda1dbab1695895e8f11d7b627efc64dd3b3f627258a78ced4ab167",
            SOURCE / "sbi-moon.jpg": "b8261c85cd1faa12e92dde9ebea51af6c96971d3babe2323d4a6948311cf4f39",
            SOURCE / "sbi-p3-apples.jpg": "9399f63323b2858e95d76fe03729c27dbfc0aad9ded1e134a62eae294038d7c8",
            SOURCE / "sbi-p3-bees.jpg": "595e254a4a2e4d56051a931fd288a2d9e98ed48980c9fa7320cf6348426e92d7",
            SOURCE / "sbi-p3-fish.jpg": "83d34710c9e0a8f40c7fa8509fdaa770b06d2cbe7bfff10d06125eede406e42e",
            SOURCE / "sbi-p3-luna.jpg": "d2d38cd0d2791231ab5c4bad7d01f28bf8578ac8270e5a2318b755c9ced7f700",
            SOURCE / "sbi-talking-fish.jpg": "48aabb939e8250facb915ceca83e78e0bcff33f50f8f1882050e6a3c27f94548",
            SOURCE / "sbi-theo-mitten.jpg": "c1ba13d20bcec317b875757736af17644e72ddb655cc31dd87896861d1c3f8af",
            SOURCE / "sbi-winter-animals.jpg": "6ed45e4c510a0306357f5b33beae30bb99059bc51b2e86e08cf3fa6e901d93e9",
        }
        for path, expected in expected_hashes.items():
            with self.subTest(path=path.name):
                self.assertEqual(hashlib.sha256(path.read_bytes()).hexdigest(), expected)
        self.assertFalse((SOURCE / "sbi-luna-standing.jpg").exists())

    def test_student_pages_match_bundle_and_production_previews(self) -> None:
        with pymupdf.open(BUNDLE) as bundle:
            self.assertEqual(bundle.page_count, 4)
            for number, bundle_page in enumerate(bundle, start=1):
                with self.subTest(page=number):
                    expected = bundle_page.get_pixmap(dpi=200, colorspace=pymupdf.csRGB, alpha=False)
                    with pymupdf.open(PAGES / f"page-{number:02d}.pdf") as page_pdf:
                        self.assertEqual(page_pdf.page_count, 1)
                        self.assertEqual(tuple(page_pdf[0].rect), (0.0, 0.0, 612.0, 792.0))
                        actual = page_pdf[0].get_pixmap(dpi=200, colorspace=pymupdf.csRGB, alpha=False)
                    self.assertEqual(expected.samples, actual.samples)
                    preview = pymupdf.Pixmap(PREVIEWS / f"page-{number:02d}.png")
                    self.assertEqual((preview.width, preview.height), (1224, 1584))

        with pymupdf.open(GUIDE) as guide:
            self.assertEqual(guide.page_count, 1)
            self.assertEqual(tuple(guide[0].rect), (0.0, 0.0, 612.0, 792.0))

    def test_catalog_registration_uses_stable_resource_contract(self) -> None:
        resource = next(item for item in load_resources() if item["id"] == RESOURCE_ID)
        self.assertEqual(resource["routing"]["slug"], RESOURCE_ID)
        self.assertEqual(resource["taxonomy"], {
            "grade": "grade-1",
            "subject": "reading-language",
            "topic": "literature",
            "skills": ["book-types"],
        })
        self.assertEqual(resource["ordering"], {"catalog": 160, "withinTopic": 2})
        self.assertEqual(resource["learningFocus"], [
            "Explain major differences between books that tell stories and books that give information (RL.1.5)."
        ])
        self.assertEqual(resource["assets"]["answerKeyPdf"], GUIDE.relative_to(ROOT).as_posix())
        self.assertEqual([page["label"] for page in resource["pages"]], [
            "Meet the Two Kinds",
            "Sort the Books",
            "Which Book Is It From?",
            "Which Book Would You Pick?",
        ])


if __name__ == "__main__":
    unittest.main()
