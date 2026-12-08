from __future__ import annotations

import unittest
from pathlib import Path

import pymupdf


ROOT = Path(__file__).resolve().parents[2]
RESOURCE_ID = "how-animals-care-for-their-young"
SOURCE = ROOT / "textbooks/grade-1/science" / RESOURCE_ID
PAGES = SOURCE / RESOURCE_ID
PREVIEWS = ROOT / "thumbnails/grade-1/science/plants-and-animals" / RESOURCE_ID
SOURCE_PAGE_NAMES = (
    f"{RESOURCE_ID}-p1-cover.pdf",
    f"{RESOURCE_ID}-p2-what-are-parents-and-offspring.pdf",
    f"{RESOURCE_ID}-p3-how-do-young-animals-communicate-their-needs.pdf",
    f"{RESOURCE_ID}-p4-how-do-parent-animals-respond.pdf",
    f"{RESOURCE_ID}-p5-feeding-and-protecting-young-animals.pdf",
    f"{RESOURCE_ID}-p6-patterns-that-help-offspring-survive.pdf",
    f"{RESOURCE_ID}-p7-remember-these-facts.pdf",
)


class HowAnimalsCareForTheirYoungTests(unittest.TestCase):
    def test_production_pages_are_locked_and_match_bundle(self) -> None:
        with pymupdf.open(SOURCE / f"{RESOURCE_ID}.pdf") as bundle:
            self.assertEqual(bundle.page_count, 7)
            for number, source_name in enumerate(SOURCE_PAGE_NAMES, start=1):
                source_page = SOURCE / source_name
                production_page = PAGES / f"page-{number:02d}.pdf"
                self.assertEqual(production_page.read_bytes(), source_page.read_bytes())
                with pymupdf.open(production_page) as page_pdf:
                    self.assertEqual(page_pdf.page_count, 1)
                    self.assertEqual(tuple(page_pdf[0].rect), (0.0, 0.0, 612.0, 792.0))
                    self.assertEqual(page_pdf[0].get_images(full=True), [])
                    expected = bundle[number - 1].get_pixmap(
                        dpi=200, colorspace=pymupdf.csRGB, alpha=False
                    )
                    actual = page_pdf[0].get_pixmap(
                        dpi=200, colorspace=pymupdf.csRGB, alpha=False
                    )
                    self.assertEqual(actual.samples, expected.samples)

    def test_production_previews_are_exact_approved_previews(self) -> None:
        for number in range(1, 8):
            source_preview = SOURCE / f"preview-{number}.png"
            production_preview = PREVIEWS / f"page-{number:02d}.png"
            self.assertEqual(production_preview.read_bytes(), source_preview.read_bytes())
            preview = pymupdf.Pixmap(production_preview)
            self.assertEqual((preview.width, preview.height), (2550, 3300))


if __name__ == "__main__":
    unittest.main()
