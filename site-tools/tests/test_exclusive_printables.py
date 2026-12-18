"""Focused checks for the Exclusive Printables product grid."""

import unittest
from pathlib import Path

from PIL import Image


ROOT = Path(__file__).resolve().parents[2]
PAGE = ROOT / "exclusive-printables" / "index.html"
COVER = ROOT / "images" / "editorial" / "trace-alphabet-product-image-v2.webp"
STYLES = ROOT / "editorial.css"


class ExclusivePrintablesTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.source = PAGE.read_text(encoding="utf-8")
        grid_start = cls.source.index('<div class="editorial-grid">')
        cls.first_card = cls.source[
            cls.source.index('<article class="editorial-card">', grid_start):
            cls.source.index('</article>', grid_start) + len('</article>')
        ]

    def test_trace_alphabet_is_the_first_product_card(self):
        self.assertIn('<h2>Trace the Alphabet</h2>', self.first_card)
        self.assertIn('Preschool · 34 pages', self.first_card)

    def test_trace_alphabet_uses_the_approved_cover_and_payhip_link(self):
        self.assertIn('/images/editorial/trace-alphabet-product-image-v2.webp', self.first_card)
        self.assertIn('href="https://payhip.com/b/NCfxX"', self.first_card)
        self.assertIn('aria-label="View Trace the Alphabet on Payhip"', self.first_card)
        self.assertIn('<span class="editorial-price">$6.99</span>', self.first_card)

    def test_product_buttons_align_to_the_right(self):
        styles = STYLES.read_text(encoding="utf-8")
        self.assertIn(
            ".editorial-card-bottom > .editorial-button { margin-inline-start:auto; }",
            styles,
        )

    def test_trace_alphabet_cover_is_a_square_webp(self):
        self.assertTrue(COVER.is_file())
        with Image.open(COVER) as image:
            self.assertEqual(image.format, "WEBP")
            self.assertEqual(image.size, (2048, 2048))


if __name__ == "__main__":
    unittest.main()
