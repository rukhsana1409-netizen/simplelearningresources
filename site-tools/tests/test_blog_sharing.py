"""Verify accessible, dependency-free sharing on individual blog articles."""

from __future__ import annotations

import re
import unittest
from pathlib import Path


REPOSITORY_ROOT = Path(__file__).resolve().parents[2]
ARTICLE_ROOT = REPOSITORY_ROOT / "blog"
CANONICAL_ORIGIN = "https://simplelearningresources.com"


class BlogSharingTests(unittest.TestCase):
    def test_each_article_has_one_bottom_share_component_using_its_canonical_url(self):
        articles = sorted(
            path for path in ARTICLE_ROOT.glob("*/index.html") if path.parent != ARTICLE_ROOT
        )
        self.assertGreaterEqual(len(articles), 1)
        for article in articles:
            source = article.read_text(encoding="utf-8")
            canonical = re.search(r'<link rel="canonical" href="([^"]+)">', source)
            title = re.search(r"<h1>([^<]+)</h1>", source)
            with self.subTest(article=article.relative_to(REPOSITORY_ROOT)):
                self.assertIsNotNone(canonical)
                self.assertIsNotNone(title)
                self.assertTrue(canonical.group(1).startswith(f"{CANONICAL_ORIGIN}/blog/"))
                self.assertEqual(source.count('data-share-article'), 1)
                self.assertEqual(source.count(f'data-share-url="{canonical.group(1)}"'), 1)
                self.assertEqual(source.count(f'data-share-title="{title.group(1)}"'), 1)
                self.assertEqual(source.count('class="article-share-toggle"'), 1)
                self.assertEqual(source.count('aria-expanded="false"'), 1)
                self.assertEqual(source.count('role="status" aria-live="polite"'), 1)
                self.assertEqual(source.count('data-share-copy'), 1)
                self.assertEqual(source.count('data-share-facebook'), 1)
                self.assertEqual(source.count('data-share-whatsapp'), 1)
                self.assertEqual(source.count('data-share-email'), 1)
                self.assertEqual(source.count('data-share-native'), 1)
                email = re.search(r'<a data-share-email href="([^"]+)">Email</a>', source)
                self.assertIsNotNone(email)
                self.assertIn(f"subject={title.group(1).replace(' ', '%20')}", email.group(1))
                self.assertIn(f"body={canonical.group(1).replace(':', '%3A').replace('/', '%2F')}", email.group(1))
                self.assertEqual(source.count('<script src="/blog/share-article.js" defer></script>'), 1)

    def test_shared_script_uses_canonical_data_and_progressive_enhancement(self):
        source = (ARTICLE_ROOT / "share-article.js").read_text(encoding="utf-8")
        self.assertIn('container.dataset.shareUrl', source)
        self.assertIn('container.dataset.shareTitle', source)
        self.assertIn('navigator.share', source)
        self.assertIn('navigator.clipboard.writeText', source)
        self.assertIn('document.execCommand("copy")', source)
        self.assertIn('Link copied!', source)
        self.assertIn("Your email app should open. If it doesn't, use Copy Link.", source)
        self.assertIn('emailLink.addEventListener("click"', source)
        self.assertIn('encodeURIComponent', source)
        self.assertNotIn('fetch(', source)

    def test_share_controls_have_touch_targets_and_mobile_layout(self):
        source = (REPOSITORY_ROOT / "editorial.css").read_text(encoding="utf-8")
        self.assertIn("min-height:44px", source)
        self.assertIn(".article-share-panel[hidden] { display:none; }", source)
        self.assertIn(".article-share-panel [hidden] { display:none; }", source)
        self.assertIn("@media (max-width:680px)", source)
        self.assertIn("grid-template-columns:repeat(2,minmax(0,1fr))", source)


if __name__ == "__main__":
    unittest.main()
