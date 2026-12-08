from __future__ import annotations

import json
import unittest
from pathlib import Path

import pymupdf


ROOT = Path(__file__).resolve().parents[2]


class Grade1FinalizedBatchTests(unittest.TestCase):
    def assert_revision(
        self,
        resource_id: str,
        page_count: int,
        catalog_path: str,
        source_bundle: str,
        source_pages: str,
        preview_directory: str,
        parent_guide: str | None = None,
    ) -> None:
        production = ROOT / source_bundle
        catalog = json.loads((ROOT / catalog_path).read_text(encoding="utf-8"))
        self.assertEqual(catalog["id"], resource_id)
        self.assertEqual(len(catalog["pages"]), page_count)
        self.assertEqual(catalog["assets"]["bundlePdf"], production.relative_to(ROOT).as_posix())
        self.assertEqual(catalog["assets"]["pagePdfDirectory"], source_pages)
        self.assertEqual(catalog["assets"]["previewDirectory"], preview_directory)
        if parent_guide is not None:
            self.assertEqual(catalog["assets"]["answerKeyPdf"], parent_guide)
        with pymupdf.open(production) as bundle:
            self.assertEqual(bundle.page_count, page_count)
            for number in range(1, page_count + 1):
                production_page = ROOT / source_pages / f"page-{number:02d}.pdf"
                production_preview = ROOT / preview_directory / f"page-{number:02d}.png"
                self.assertTrue(production_preview.is_file())
                self.assertEqual(
                    production_preview.read_bytes(),
                    (ROOT / source_pages / f"preview-{number}.png").read_bytes(),
                )
                with pymupdf.open(production_page) as page_pdf:
                    expected = bundle[number - 1].get_pixmap(
                        dpi=96, colorspace=pymupdf.csRGB, alpha=False
                    )
                    actual = page_pdf[0].get_pixmap(
                        dpi=96, colorspace=pymupdf.csRGB, alpha=False
                    )
                    self.assertEqual(actual.samples, expected.samples)

    def test_how_to_books_v2(self) -> None:
        self.assert_revision(
            "how-to-books",
            6,
            "catalog/resources/grade-1/reading-language/writing/how-to-books.json",
            "worksheets/grade-1/reading/how-to-books/how-to-books-v2.pdf",
            "worksheets/grade-1/reading/how-to-books/how-to-books-v2",
            "thumbnails/grade-1/reading/writing/how-to-books-v2",
            "worksheets/grade-1/reading/how-to-books/how-to-books-v2-parent-guide.pdf",
        )

    def test_small_moments_v2(self) -> None:
        self.assert_revision(
            "small-moments",
            5,
            "catalog/resources/grade-1/reading-language/writing/small-moments.json",
            "worksheets/grade-1/reading/small-moments/small-moments-v2.pdf",
            "worksheets/grade-1/reading/small-moments/small-moments-v2",
            "thumbnails/grade-1/reading/writing/small-moments-v2",
        )
        source_root = ROOT / "worksheets/grade-1/reading/small-moments"
        self.assertEqual(
            (source_root / "small-moments-v2.pdf").read_bytes(),
            (source_root / "small-moments-my-narrative-v2.pdf").read_bytes(),
        )

    def test_high_frequency_words_v2(self) -> None:
        self.assert_revision(
            "high-frequency-words",
            10,
            "catalog/resources/grade-1/reading-language/high-frequency-words/high-frequency-words.json",
            "worksheets/grade-1/reading/high-frequency-words/high-frequency-words-v2.pdf",
            "worksheets/grade-1/reading/high-frequency-words/high-frequency-words-v2",
            "thumbnails/grade-1/reading/high-frequency-words/high-frequency-words-v2",
            "worksheets/grade-1/reading/high-frequency-words/high-frequency-words-v2-parent-guide.pdf",
        )

    def test_sentences_that_work_v2(self) -> None:
        self.assert_revision(
            "sentences-that-work",
            5,
            "catalog/resources/grade-1/reading-language/grammar-and-sentences/sentences-that-work.json",
            "worksheets/grade-1/reading/sentences-that-work/sentences-that-work-v2.pdf",
            "worksheets/grade-1/reading/sentences-that-work/sentences-that-work-v2",
            "thumbnails/grade-1/reading/grammar-and-sentences/sentences-that-work-v2",
            "worksheets/grade-1/reading/sentences-that-work/sentences-that-work-v2-parent-guide.pdf",
        )

    def test_patterns_in_the_sky_locked_reader_assets(self) -> None:
        resource_id = "patterns-in-the-sky"
        source = ROOT / "textbooks/grade-1/science" / resource_id
        pages = source / resource_id
        previews = ROOT / "thumbnails/grade-1/science/earth-and-space-science" / resource_id
        catalog = json.loads(
            (
                ROOT
                / "catalog/resources/grade-1/science-discovery/earth-and-space/patterns-in-the-sky.json"
            ).read_text(encoding="utf-8")
        )
        self.assertEqual(catalog["ordering"]["catalog"], 172)
        self.assertEqual(catalog["resourceType"], "mini-textbook")
        self.assertEqual(catalog["taxonomy"]["topic"], "earth-and-space")
        source_names = (
            "patterns-in-the-sky-p1-cover.pdf",
            "patterns-in-the-sky-p2-the-sun-moves-across-the-sky.pdf",
            "patterns-in-the-sky-p3-day-and-night.pdf",
            "patterns-in-the-sky-p4-the-moon-looks-like-it-changes-shape.pdf",
            "patterns-in-the-sky-p5-stars-in-the-night-sky.pdf",
            "patterns-in-the-sky-p6-days-are-longer-in-summer.pdf",
            "patterns-in-the-sky-p7-remember-these-facts.pdf",
        )
        with pymupdf.open(source / f"{resource_id}.pdf") as bundle:
            self.assertEqual(bundle.page_count, 7)
            for number, source_name in enumerate(source_names, start=1):
                self.assertEqual(
                    (pages / f"page-{number:02d}.pdf").read_bytes(),
                    (source / source_name).read_bytes(),
                )
                self.assertEqual(
                    (previews / f"page-{number:02d}.png").read_bytes(),
                    (source / f"preview-{number}.png").read_bytes(),
                )
                with pymupdf.open(pages / f"page-{number:02d}.pdf") as page_pdf:
                    expected = bundle[number - 1].get_pixmap(
                        dpi=96, colorspace=pymupdf.csRGB, alpha=False
                    )
                    actual = page_pdf[0].get_pixmap(
                        dpi=96, colorspace=pymupdf.csRGB, alpha=False
                    )
                    self.assertEqual(actual.samples, expected.samples)


if __name__ == "__main__":
    unittest.main()
