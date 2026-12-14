"""Regression coverage for the Grade 1 Science topic navigation."""

from __future__ import annotations

import sys
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "site-tools"))

from catalog_lib import load_navigation, load_resources, load_site, load_taxonomy, validate_catalog  # noqa: E402
from resource_discoverability import related_resource_ids  # noqa: E402


class Grade1ScienceNavigationTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.resources = load_resources()
        cls.taxonomy = load_taxonomy()
        cls.navigation = load_navigation()
        cls.directory_source = (ROOT / "directory.js").read_text(encoding="utf-8")
        cls.topic_source = (ROOT / "topic.html").read_text(encoding="utf-8")

    def science_resources(self):
        return [
            resource
            for resource in self.resources
            if resource["status"] == "published"
            and resource["taxonomy"]["grade"] == "grade-1"
            and resource["taxonomy"]["subject"] == "science-discovery"
        ]

    @staticmethod
    def belongs_to(resource, topic):
        classification = resource["taxonomy"]
        return topic == classification["topic"] or topic in classification.get("additionalTopics", [])

    def test_catalog_and_navigation_are_valid(self):
        result = validate_catalog(load_site(), self.taxonomy, self.resources)
        self.assertEqual(
            result["published"],
            len([resource for resource in self.resources if resource["status"] == "published"]),
        )
        self.assertEqual(
            self.navigation["topicVisibility"]["grade-1|science-discovery"],
            ["plants-grade-1", "animals-grade-1", "earth-and-space", "light", "sound"],
        )

    def test_topic_membership_cross_lists_without_duplicate_resources(self):
        resources = self.science_resources()
        self.assertEqual(len(resources), 14)
        by_topic = {
            topic: [resource["id"] for resource in resources if self.belongs_to(resource, topic)]
            for topic in ("plants-grade-1", "animals-grade-1", "earth-and-space", "light", "sound")
        }
        self.assertEqual(len(by_topic["plants-grade-1"]), 4)
        self.assertEqual(len(by_topic["animals-grade-1"]), 6)
        self.assertEqual(len(by_topic["earth-and-space"]), 2)
        self.assertEqual(len(by_topic["light"]), 4)
        self.assertEqual(len(by_topic["sound"]), 2)
        self.assertEqual(len({resource["id"] for resource in resources}), 14)
        self.assertEqual(len({resource["ordering"]["catalog"] for resource in resources}), 14)

    def test_empty_grade1_topics_are_hidden(self):
        visible = self.navigation["topicVisibility"]["grade-1|science-discovery"]
        for topic in (
            "human-body-and-health",
            "weather",
            "materials-and-motion",
            "scientific-thinking",
            "plants-and-animals",
        ):
            self.assertNotIn(topic, visible)

    def test_runtime_matches_secondary_topics_and_legacy_union(self):
        self.assertIn('topics:', self.directory_source)
        self.assertIn('field==="topic"', self.directory_source)
        self.assertIn('topic === "Plants & Animals"', self.topic_source)
        self.assertIn('new Map', self.topic_source)

    def test_generated_navigation_exposes_only_populated_grade1_topics(self):
        self.assertIn(
            '"grade-1|science":["Plants","Animals","Earth & Space","Light","Sound"]',
            self.directory_source,
        )

    def test_same_named_topics_do_not_cross_grade_related_resources(self):
        animals = next(resource for resource in self.resources if resource["id"] == "animals")
        related = related_resource_ids(animals, self.resources)
        by_id = {resource["id"]: resource for resource in self.resources}
        self.assertTrue(related)
        self.assertTrue(all(by_id[resource_id]["taxonomy"]["grade"] == "preschool" for resource_id in related))


if __name__ == "__main__":
    unittest.main()
