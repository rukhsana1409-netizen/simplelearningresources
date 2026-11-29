from __future__ import annotations

import hashlib
import sys
import unittest
from pathlib import Path

import pymupdf


ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "site-tools"))

from catalog_lib import load_resources  # noqa: E402


RESOURCE_ID = "comparing-characters-adventures-experiences"
SOURCE = ROOT / "worksheets/grade-1/reading" / RESOURCE_ID
BUNDLE = SOURCE / f"{RESOURCE_ID}.pdf"
GUIDE = SOURCE / f"{RESOURCE_ID}-parent-guide.pdf"
PAGES = SOURCE / RESOURCE_ID
PREVIEWS = ROOT / "thumbnails/grade-1/reading/literature" / RESOURCE_ID
BUILDER = ROOT / "worksheet-generator/build_comparing_characters_adventures_experiences.py"


class Grade1ComparingCharactersTests(unittest.TestCase):
    def test_locked_pdf_builder_and_supplied_preview_hashes(self) -> None:
        expected_hashes = {
            BUILDER: "a262af975f6d559b84d6a1205f2887eab7cac84a761f53a4ce313fc40aa6a4fa",
            BUNDLE: "b9b80e73d90688274d695796fbfe4427433cda178f021595d8f0d0ed45d3bc9c",
            GUIDE: "abf1177853dda9fa6cccb78594acf89f2a3c4bf8f521c21fcfee32bcb49b6bf7",
            PAGES / "page-01.pdf": "78cb2bf1125c2a4b9087af16e6ffc7a7a3e84e348db71418937e205125eca30f",
            PAGES / "page-02.pdf": "e0813208b734b1e73c1f12e7e2d3cda335519bf2ca3a14c8cd58ff3d426fb632",
            PAGES / "page-03.pdf": "5f6377b78fbd1b372c3017a9a9af288b1d0d505af497db3df4524295b480d8af",
            PAGES / "page-04.pdf": "411c066650ada8c6399b95f0e4f1dc616ddb04776e74ac9b2e347662d403e118",
            PAGES / "page-05.pdf": "05c8557242a0e1421cbb678430609fedc89138ad02be63196402292cdb383f11",
            SOURCE / "preview-1.png": "a85b91ae572a708cd297a0525dd5f7924779289a94f0244747a6f7f4bec269eb",
            SOURCE / "preview-2.png": "a48ca61121171ecd4a9b218f890f470d7b739dd6c6e799da9ca49c00bca6e03f",
            SOURCE / "preview-3.png": "397342c430a1af994d7e7714887adf29b0f584b6d438a1c747e7a3d4dab8950d",
            SOURCE / "preview-4.png": "188739a845f3a7301f6329c4e8b11a7ef027e9af30e33bb761bdb922449caa73",
            SOURCE / "preview-5.png": "0409ffe659c181b7c2b5829ebcb3704e379767deae562f7e709752e4c6b469b6",
            SOURCE / "preview-6.png": "311c02df0e59575badcac4c59b5b4eab88fc62ab2436ff51fa45dbb1de60d0eb",
            SOURCE / "cca-ana-help.jpg": "3bd5bdbce1a49364b448931698a93d562e42e872bf45cbc60d777137e5fef474",
            SOURCE / "cca-both-scared.jpg": "3822bc85c2227ba18e88bc7f005188ed78cf382e5ba95eb5451c043c5abc1529",
            SOURCE / "cca-dad-help.jpg": "d7d7fff6e4ea0ce0584b606f5cfedc5b613cc8bcb80b57d84b2e50e714b347dd",
            SOURCE / "cca-maya-again.jpg": "f6db8cc9ee654d2a2acd53d4ba80fce5aa60b15018de8e62843240e0e00badf6",
            SOURCE / "cca-maya-happy.jpg": "3f68a93db68dbd9e27afacb702f1e241f3ebbe1a3b13ec85da4190f4c808c150",
            SOURCE / "cca-maya-scared.jpg": "d857aebb621ca293725d51b9621151c50ac3f0894ca1ba371b2be749d1418f01",
            SOURCE / "cca-maya-slide.jpg": "22213bf6d8ed9c4142c685b95d4e8f07cdbc65c7e9468b243cd8114b93cdeae9",
            SOURCE / "cca-theo-again.jpg": "b6b43e48f251b4be9c0de4527f4a8071122832648e6d61b0309322fde5e1d1d1",
            SOURCE / "cca-theo-happy.jpg": "79d2326cb5cbaac4d518641320fe92a72f43f5b6ffc2de58f41f9cdc70630811",
            SOURCE / "cca-theo-pool.jpg": "a2a0be5bd6eb12dd9707e02b59087760087d953f8e8a691a12d881b335ca3482",
            SOURCE / "cca-theo-scared.jpg": "d43ba044fd4377ad5a213b928d1e4515d3abf9025a9f83bf5a062c0d8cd0fd5d",
            SOURCE / "cca-together.jpg": "4fd7beeeececeac284b11baf4244662331e179c315a05bac9cf745c88b57242e",
        }
        for path, expected in expected_hashes.items():
            with self.subTest(path=path.name):
                self.assertEqual(hashlib.sha256(path.read_bytes()).hexdigest(), expected)

    def test_pages_match_bundle_and_production_previews(self) -> None:
        with pymupdf.open(BUNDLE) as bundle:
            self.assertEqual(bundle.page_count, 5)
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
            "skills": ["comparing-characters"],
        })
        self.assertEqual(resource["ordering"], {"catalog": 159, "withinTopic": 1})
        self.assertEqual(resource["assets"]["answerKeyPdf"], GUIDE.relative_to(ROOT).as_posix())
        self.assertEqual([page["label"] for page in resource["pages"]], [
            "Two Adventures",
            "How Are They Alike?",
            "How Are They Different?",
            "Alike and Different",
            "Tell About Both",
        ])


if __name__ == "__main__":
    unittest.main()
