from __future__ import annotations

import hashlib
import json
import unittest
from pathlib import Path

import pymupdf


ROOT = Path(__file__).resolve().parents[2]
RESOURCE_ID = "contractions"
SOURCE = ROOT / "worksheets/grade-1/reading/contractions"
PAGES = SOURCE / RESOURCE_ID
PREVIEWS = ROOT / "thumbnails/grade-1/reading/grammar-and-sentences/contractions"
CATALOG = (
    ROOT
    / "catalog/resources/grade-1/reading-language/grammar-and-sentences/contractions.json"
)

EXPECTED_HASHES = {
    "contractions.pdf": "750721be92bb89f600a863b0f1f7d7074b1a46f922b8909aea4b7861ce38353f",
    "page-1.pdf": "54e988f910f4d8045fc6bb66ef45a1479af83df6865591d140de6d8b64cdb674",
    "page-2.pdf": "4f73dd8c057adb18ba1aced6847ef2b743b4db822e965f388992a7188785e955",
    "page-3.pdf": "1bb8c3ebef473033cf08f55309c976261e78bca01550672c48aa7b2db433620f",
    "page-4.pdf": "9f5ee2431382c72d8b8e5ef35755b1358b109251cbf207bb9e777acd6a91ddc2",
    "page-5.pdf": "322d6e64b7022583e9733b6115556caedab000783c299046a2c12752ff731cb4",
    "contractions-parent-guide.pdf": "a3b506af03f80da23e77196132606014a1343c1adb79655923b2a6d4e905f8c1",
}


class ContractionsTests(unittest.TestCase):
    def test_locked_approved_pdfs_are_unchanged(self) -> None:
        for filename, expected_hash in EXPECTED_HASHES.items():
            with self.subTest(filename=filename):
                self.assertEqual(
                    hashlib.sha256((SOURCE / filename).read_bytes()).hexdigest(),
                    expected_hash,
                )

    def test_pages_and_previews_match_the_locked_bundle(self) -> None:
        with pymupdf.open(SOURCE / "contractions.pdf") as bundle:
            self.assertEqual(bundle.page_count, 5)
            for number, bundle_page in enumerate(bundle, start=1):
                with self.subTest(page=number):
                    expected = bundle_page.get_pixmap(
                        dpi=144, colorspace=pymupdf.csRGB, alpha=False
                    )
                    with pymupdf.open(PAGES / f"page-{number:02d}.pdf") as page_pdf:
                        self.assertEqual(page_pdf.page_count, 1)
                        self.assertEqual(tuple(page_pdf[0].rect), (0.0, 0.0, 612.0, 792.0))
                        actual = page_pdf[0].get_pixmap(
                            dpi=144, colorspace=pymupdf.csRGB, alpha=False
                        )
                    preview = pymupdf.Pixmap(PREVIEWS / f"page-{number:02d}.png")
                    self.assertEqual(expected.samples, actual.samples)
                    self.assertEqual(expected.samples, preview.samples)
                    self.assertEqual((preview.width, preview.height), (1224, 1584))

    def test_catalog_uses_the_approved_resource_contract(self) -> None:
        resource = json.loads(CATALOG.read_text(encoding="utf-8"))
        self.assertEqual(resource["id"], RESOURCE_ID)
        self.assertEqual(resource["ordering"]["catalog"], 171)
        self.assertEqual(resource["taxonomy"]["topic"], "grammar-and-sentences")
        self.assertEqual(len(resource["pages"]), 5)
        self.assertEqual(
            resource["assets"]["answerKeyPdf"],
            "worksheets/grade-1/reading/contractions/contractions-parent-guide.pdf",
        )


if __name__ == "__main__":
    unittest.main()
