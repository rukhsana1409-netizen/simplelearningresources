from __future__ import annotations

import hashlib
import json
import unittest
from pathlib import Path

import pymupdf


ROOT = Path(__file__).resolve().parents[2]
RESOURCE_ID = "how-animals-care-for-their-young-practice"
SOURCE_ROOT = ROOT / "worksheets/grade-1/science" / RESOURCE_ID
PAGE_ROOT = SOURCE_ROOT / RESOURCE_ID
PREVIEW_ROOT = ROOT / "thumbnails/grade-1/science/plants-and-animals" / RESOURCE_ID


class HowAnimalsCareYoungPracticeTests(unittest.TestCase):
    def test_locked_assets_and_production_copies(self) -> None:
        expected_hashes = {
            "how-animals-care-for-their-young-practice-r7.pdf": "7a2939fac72e67506590cc76662f8ad0c2bd96315c03f21d2e5bf05851216534",
            "how-animals-care-for-their-young-practice-p1-how-do-young-animals-communicate-r5.pdf": "54c8aab61528dbab298f4e4189fc775dcc8e2e40357ff52f6cc4217d2305aa4f",
            "how-animals-care-for-their-young-practice-p2-match-the-signal-to-the-response-r7.pdf": "6bcbe8d5fd722080fca225b0323d585bab213fc3d00b2507e467a5acf7f17db3",
            "how-animals-care-for-their-young-practice-p3-feeding-or-protecting-r4.pdf": "53b1583eae23812d9da71fe1bf3d0f18d6a3195a9586a935ae9755f7eadb7c27",
            "how-animals-care-for-their-young-practice-p4-what-happens-next-r5.pdf": "cee4bf52ca8ae725ce203dd9c0b4609fc02706b240a9054041a2d999e10a5467",
            "how-animals-care-for-their-young-practice-p5-show-what-you-know-r5.pdf": "4a07bc251a72ade0791c9c34dff882290233959c1e40ea02eea4932ff158b6fc",
            "how-animals-care-for-their-young-practice-parent-guide-r2.pdf": "ca09d7ef82cee76112ff622e263effa6550699cc37638aca1b9a5a720ba0d958",
            "preview-1-r5.png": "2e9542d34df9c607b1a86798cabca43f8174f407da3b79ef8d0befa93641d52f",
            "preview-2-r7.png": "3e209f3e38acce3150fd1d0c2345f2ade6cb54812e4b775518a45010be82e832",
            "preview-3-r4.png": "c3f58d4545eadc81c3f3b587c739f2c44088816fe0e227e9283106e3c879f6dd",
            "preview-4-r5.png": "0333931e235a0741fe913a7da302236a387c2dc23fd471940c57c0b9f58f4070",
            "preview-5-r5.png": "17a802565ebc8988749888120e1b70a2131c8cbfa0436dedff816b2942b389ef",
        }
        for name, expected in expected_hashes.items():
            self.assertEqual(hashlib.sha256((SOURCE_ROOT / name).read_bytes()).hexdigest(), expected)

        source_pages = [
            "how-animals-care-for-their-young-practice-p1-how-do-young-animals-communicate-r5.pdf",
            "how-animals-care-for-their-young-practice-p2-match-the-signal-to-the-response-r7.pdf",
            "how-animals-care-for-their-young-practice-p3-feeding-or-protecting-r4.pdf",
            "how-animals-care-for-their-young-practice-p4-what-happens-next-r5.pdf",
            "how-animals-care-for-their-young-practice-p5-show-what-you-know-r5.pdf",
        ]
        source_previews = [
            "preview-1-r5.png",
            "preview-2-r7.png",
            "preview-3-r4.png",
            "preview-4-r5.png",
            "preview-5-r5.png",
        ]
        self.assertEqual(
            (SOURCE_ROOT / f"{RESOURCE_ID}.pdf").read_bytes(),
            (SOURCE_ROOT / f"{RESOURCE_ID}-r7.pdf").read_bytes(),
        )
        self.assertEqual(
            (SOURCE_ROOT / f"{RESOURCE_ID}-parent-guide.pdf").read_bytes(),
            (SOURCE_ROOT / f"{RESOURCE_ID}-parent-guide-r2.pdf").read_bytes(),
        )
        with pymupdf.open(SOURCE_ROOT / f"{RESOURCE_ID}.pdf") as bundle:
            self.assertEqual(bundle.page_count, 5)
            for index, (source_page, source_preview) in enumerate(
                zip(source_pages, source_previews), start=1
            ):
                page_path = PAGE_ROOT / f"page-{index:02d}.pdf"
                self.assertEqual(page_path.read_bytes(), (SOURCE_ROOT / source_page).read_bytes())
                self.assertEqual(
                    (PREVIEW_ROOT / f"page-{index:02d}.png").read_bytes(),
                    (SOURCE_ROOT / source_preview).read_bytes(),
                )
                with pymupdf.open(page_path) as page_pdf:
                    self.assertEqual(page_pdf[0].rect, pymupdf.Rect(0, 0, 612, 792))
                    expected = bundle[index - 1].get_pixmap(dpi=96, alpha=False)
                    actual = page_pdf[0].get_pixmap(dpi=96, alpha=False)
                    self.assertEqual(actual.samples, expected.samples)

    def test_catalog_contract_links_and_licensing_record(self) -> None:
        catalog = json.loads(
            (
                ROOT
                / "catalog/resources/grade-1/science-discovery/plants-and-animals"
                / f"{RESOURCE_ID}.json"
            ).read_text(encoding="utf-8")
        )
        textbook = json.loads(
            (
                ROOT
                / "catalog/resources/grade-1/science-discovery/plants-and-animals"
                / "how-animals-care-for-their-young.json"
            ).read_text(encoding="utf-8")
        )
        self.assertEqual(catalog["ordering"]["catalog"], 173)
        self.assertEqual(len(catalog["pages"]), 5)
        self.assertEqual(catalog["relatedResources"], ["how-animals-care-for-their-young"])
        self.assertIn(RESOURCE_ID, textbook["relatedResources"])
        self.assertTrue(catalog["assets"]["answerKeyPdf"].endswith("-parent-guide.pdf"))

        handoff = (
            ROOT / "tmp/handoffs/how-animals-care-for-their-young-practice.md"
        ).read_text(encoding="utf-8")
        self.assertIn("photographer NOT captured in the search result", handoff)
        self.assertIn("Pexels photo 30364079", handoff)
        self.assertNotIn("photographer unknown", handoff.lower())


if __name__ == "__main__":
    unittest.main()
