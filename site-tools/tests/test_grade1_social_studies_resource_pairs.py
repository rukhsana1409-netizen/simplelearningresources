import json
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
CATALOG_ROOT = ROOT / "catalog/resources/grade-1/social-studies"


def load(relative: str) -> dict:
    return json.loads((CATALOG_ROOT / relative).read_text(encoding="utf-8"))


class Grade1SocialStudiesResourcePairTests(unittest.TestCase):
  def test_existing_catalog_identities_and_urls_are_preserved(self):
    economics_practice = load("economics-grade-1/how-we-get-what-we-need-or-want.json")
    town_textbook = load("geography-grade-1/maps-around-our-town.json")
    school_textbook = load("geography-grade-1/maps-and-our-school.json")
    self.assertEqual((economics_practice["ordering"]["catalog"], economics_practice["routing"]["slug"]), (178, "how-we-get-what-we-need-or-want"))
    self.assertEqual((town_textbook["ordering"]["catalog"], town_textbook["routing"]["slug"]), (179, "maps-around-our-town"))
    self.assertEqual((school_textbook["ordering"]["catalog"], school_textbook["routing"]["slug"]), (180, "maps-and-our-school"))


  def test_textbooks_and_practice_packs_are_separate_reciprocal_resources(self):
    pairs = [
        (
            load("geography-grade-1/maps-around-our-town.json"),
            load("geography-grade-1/maps-around-our-town-practice.json"),
        ),
        (
            load("geography-grade-1/maps-and-our-school.json"),
            load("geography-grade-1/maps-and-our-school-practice.json"),
        ),
        (
            load("economics-grade-1/how-we-get-what-we-need-or-want-textbook.json"),
            load("economics-grade-1/how-we-get-what-we-need-or-want.json"),
        ),
    ]
    for textbook, practice in pairs:
        self.assertEqual(textbook["resourceType"], "mini-textbook")
        self.assertEqual(len(textbook["pages"]), 12)
        self.assertEqual(practice["resourceType"], "worksheet-pack")
        self.assertEqual(len(practice["pages"]), 5)
        self.assertTrue(practice["assets"]["answerKeyPdf"].endswith("parent-guide.pdf"))
        self.assertIn(practice["id"], textbook["relatedResources"])
        self.assertIn(textbook["id"], practice["relatedResources"])


  def test_topic_order_and_labels_follow_learn_then_practice_pattern(self):
    geography = [
        load("geography-grade-1/maps-around-our-town.json"),
        load("geography-grade-1/maps-around-our-town-practice.json"),
        load("geography-grade-1/maps-and-our-school.json"),
        load("geography-grade-1/maps-and-our-school-practice.json"),
    ]
    economics = [
        load("economics-grade-1/how-we-get-what-we-need-or-want-textbook.json"),
        load("economics-grade-1/how-we-get-what-we-need-or-want.json"),
    ]
    self.assertEqual([item["ordering"]["withinTopic"] for item in geography], [1, 2, 3, 4])
    self.assertEqual([item["ordering"]["withinTopic"] for item in economics], [1, 2])
    topic_source = (ROOT / "topic.html").read_text(encoding="utf-8")
    self.assertIn("left.topicOrder - right.topicOrder", topic_source)
    self.assertIn('subject === "Social Studies"', topic_source)
    self.assertIn('"View Textbook"', topic_source)
    self.assertIn('"View Worksheets"', topic_source)


  def test_all_six_generated_destinations_have_the_expected_surface(self):
    pairs = [
        ("maps-around-our-town", "maps-around-our-town-practice"),
        ("maps-and-our-school", "maps-and-our-school-practice"),
        ("how-we-get-what-we-need-or-want-textbook", "how-we-get-what-we-need-or-want"),
    ]
    textbook_slugs = [textbook for textbook, _ in pairs]
    practice_slugs = [practice for _, practice in pairs]
    for slug in textbook_slugs:
        source = (ROOT / "resources" / slug / "index.html").read_text(encoding="utf-8")
        self.assertEqual(source.count('data-textbook-reader-page data-page-number='), 12)
        self.assertIn("Download Complete Book (PDF)", source)
        self.assertIn("Open Practice Worksheets", source)
        self.assertNotIn('class="resource-page-preview"', source)
    for textbook_slug, slug in pairs:
        source = (ROOT / "resources" / slug / "index.html").read_text(encoding="utf-8")
        self.assertEqual(source.count('class="resource-page-preview"'), 5)
        self.assertIn("Download Complete Pack", source)
        self.assertIn("Download Parent Guide", source)
        self.assertIn(f'/resources/{textbook_slug}/', source)
        self.assertNotIn("data-textbook-reader-page", source)


if __name__ == "__main__":
  unittest.main()
