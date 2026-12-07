from __future__ import annotations

import unittest
from pathlib import Path

import pymupdf


ROOT = Path(__file__).resolve().parents[2]
RESOURCE_ID = "plant-and-animal-parts-and-their-functions-practice"
SOURCE = ROOT / "worksheets/grade-1/science" / RESOURCE_ID
BUNDLE = SOURCE / f"{RESOURCE_ID}.pdf"
PAGES = SOURCE / RESOURCE_ID
PREVIEWS = ROOT / "thumbnails/grade-1/science/plants-and-animals" / RESOURCE_ID
SOURCE_PAGE_NAMES = (
    f"{RESOURCE_ID}-p1-plant-parts-or-animal-parts.pdf",
    f"{RESOURCE_ID}-p2-how-do-plant-parts-help.pdf",
    f"{RESOURCE_ID}-p3-how-do-animal-parts-help.pdf",
    f"{RESOURCE_ID}-p4-inspired-by-nature.pdf",
    f"{RESOURCE_ID}-p5-design-like-nature.pdf",
)


class PlantAndAnimalPartsPracticeTests(unittest.TestCase):
    def test_production_pages_are_exact_approved_individual_pdfs(self) -> None:
        with pymupdf.open(BUNDLE) as bundle:
            self.assertEqual(bundle.page_count, 5)
            for number, source_name in enumerate(SOURCE_PAGE_NAMES, start=1):
                source_page = SOURCE / source_name
                production_page = PAGES / f"page-{number:02d}.pdf"
                self.assertEqual(production_page.read_bytes(), source_page.read_bytes())
                with pymupdf.open(production_page) as page_pdf:
                    self.assertEqual(page_pdf.page_count, 1)
                    self.assertEqual(tuple(page_pdf[0].rect), (0.0, 0.0, 612.0, 792.0))
                    expected = bundle[number - 1].get_pixmap(
                        dpi=200, colorspace=pymupdf.csRGB, alpha=False
                    )
                    actual = page_pdf[0].get_pixmap(
                        dpi=200, colorspace=pymupdf.csRGB, alpha=False
                    )
                    self.assertEqual(actual.samples, expected.samples)

    def test_production_previews_are_exact_approved_previews(self) -> None:
        for number in range(1, 6):
            source_preview = SOURCE / f"preview-{number}.png"
            production_preview = PREVIEWS / f"page-{number:02d}.png"
            self.assertEqual(production_preview.read_bytes(), source_preview.read_bytes())
            preview = pymupdf.Pixmap(production_preview)
            self.assertEqual((preview.width, preview.height), (2550, 3300))

    def test_parent_guide_is_separate_and_letter_sized(self) -> None:
        guide = SOURCE / f"{RESOURCE_ID}-parent-guide.pdf"
        with pymupdf.open(guide) as document:
            self.assertEqual(document.page_count, 1)
            self.assertEqual(tuple(document[0].rect), (0.0, 0.0, 612.0, 792.0))
        with pymupdf.open(BUNDLE) as bundle:
            self.assertEqual(bundle.page_count, 5)


if __name__ == "__main__":
    unittest.main()
