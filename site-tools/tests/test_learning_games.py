"""Focused integration checks for the catalog-driven learning-games directory."""

from __future__ import annotations

import hashlib
import json
import re
import sys
import unittest
import xml.etree.ElementTree as ET
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "site-tools"))

from generate_games_directory import build_analytics_payload, game_directory_paths, load_catalog, render_home_cards  # noqa: E402


GAME_ID = "big-or-small"
GAME_PATH = ROOT / "games" / GAME_ID / "big-or-small-game__5.html"


class LearningGamesTests(unittest.TestCase):
    def test_approved_game_is_byte_identical(self):
        self.assertEqual(
            hashlib.sha256(GAME_PATH.read_bytes()).hexdigest(),
            "78ad3b9f296f05179e28221ddba317e6ee8f14a09ab4186891e8498649b4c367",
        )

    def test_new_approved_games_are_byte_identical(self):
        math_bubble_pop = ROOT / "games" / "math-bubble-pop" / "Math_Bubble_Pop.html"
        self.assertEqual(
            hashlib.sha256(math_bubble_pop.read_bytes()).hexdigest(),
            "4242b5a576853a4cf57c65d24be7fa38f50e63e96b0f1ca0448272880d773da8",
        )
        word_builder = ROOT / "games" / "word-builder" / "word-builder-game__1.html"
        self.assertEqual(
            hashlib.sha256(word_builder.read_bytes()).hexdigest(),
            "72a0e361562007ef9a3395c33802d3c88f6e5eb942d71b2509aa7af6c3487349",
        )

    def test_catalog_drives_the_games_directory(self):
        catalog = json.loads((ROOT / "catalog/games.json").read_text(encoding="utf-8"))
        self.assertEqual(catalog["schemaVersion"], 3)
        self.assertEqual([grade["id"] for grade in catalog["taxonomy"]["grades"]], ["preschool", "kindergarten", "grade-1", "grade-2"])
        self.assertEqual([subject["id"] for subject in catalog["taxonomy"]["subjects"]], ["math-games", "word-play", "brain-boosters", "explore-discover", "talk-learn"])
        self.assertEqual([game["id"] for game in catalog["games"]], [GAME_ID, "number-chomp", "shape-safari", "rocket-rescue", "math-bubble-pop", "word-builder"])
        game = catalog["games"][0]
        self.assertEqual(game["ageRange"], "Preschool and Kindergarten")
        self.assertEqual(game["playHref"], "/games/big-or-small/")
        self.assertEqual(game["analytics"]["difficulties"], {"default": "Standard"})
        self.assertEqual(set(game["analytics"]["categories"]), {"bigger", "smaller"})
        directory = (ROOT / "games.html").read_text(encoding="utf-8")
        self.assertIn("<h1>Learning Games</h1>", directory)
        for grade_id, label in (("preschool","Preschool"),("kindergarten","Kindergarten"),("grade-1","Grade 1"),("grade-2","Grade 2")):
            self.assertIn(f'href="/games/{grade_id}/"', directory)
            self.assertIn(f"<h2>{label}</h2>", directory)

    def test_homepage_features_the_game_once(self):
        homepage = (ROOT / "index.html").read_text(encoding="utf-8")
        self.assertEqual(homepage.count('id="home-games-title"'), 1)
        self.assertIn("Learning Games", homepage)
        self.assertNotIn("Free Learning Games", homepage)
        self.assertIn('href="/games/big-or-small/">Play Now</a>', homepage)
        self.assertIn('href="/games.html">View All Games', homepage)
        self.assertIn('src="/games/big-or-small/big-or-small-preview.png"', homepage)
        self.assertIn('href="/games/number-chomp/">Play Now</a>', homepage)
        self.assertIn('src="/games/number-chomp/number-chomp-preview.png"', homepage)
        self.assertIn('href="/games/shape-safari/">Play Now</a>', homepage)
        self.assertIn('src="/games/shape-safari/shape-safari-preview.png"', homepage)
        self.assertIn('href="/games/rocket-rescue/">Play Now</a>', homepage)
        self.assertIn('src="/games/rocket-rescue/rocket-rescue-preview.png"', homepage)
        self.assertEqual(homepage.count('class="home-game-card"'), 4)
        self.assertNotIn('href="/games/math-bubble-pop/">Play Now</a>', homepage)
        self.assertNotIn('src="/games/math-bubble-pop/math-bubble-pop-preview.png"', homepage)
        self.assertNotIn('href="/games/word-builder/">Play Now</a>', homepage)
        self.assertNotIn('src="/games/word-builder/word-builder-preview.png"', homepage)

    def test_homepage_catalog_renderer_limits_cards_to_four(self):
        games = [
            {
                "id": f"game-{number}",
                "title": f"Game {number}",
                "description": "Description",
                "ageRange": "Kindergarten",
                "skills": "Practice",
                "playHref": f"/games/game-{number}/",
                "previewHref": f"/games/game-{number}/game-{number}-preview.png",
            }
            for number in range(1, 6)
        ]
        markup = render_home_cards(games)
        self.assertEqual(markup.count('class="home-game-card"'), 4)
        self.assertIn("Game 4", markup)
        self.assertNotIn("Game 5", markup)

    def test_game_wrapper_is_indexable_ad_free_and_loads_the_approved_game(self):
        source = (ROOT / "games/big-or-small/index.html").read_text(encoding="utf-8")
        self.assertIn('<link rel="canonical" href="https://simplelearningresources.com/games/big-or-small/">', source)
        self.assertIn('src="big-or-small-game__5.html"', source)
        self.assertIn('src="/game-analytics.js"', source)
        self.assertIn('data-game-id="big-or-small"', source)
        self.assertNotIn("adsbygoogle", source)
        self.assertNotIn("google-adsense-account", source)

    def test_new_game_previews_are_900_by_600(self):
        for game_id in ("math-bubble-pop", "word-builder"):
            preview = ROOT / "games" / game_id / f"{game_id}-preview.png"
            self.assertTrue(preview.is_file(), f"missing preview for {game_id}")
            header = preview.read_bytes()[:33]
            self.assertEqual(header[:8], b"\x89PNG\r\n\x1a\n")
            self.assertEqual(header[12:16], b"IHDR")
            width = int.from_bytes(header[16:20], "big")
            height = int.from_bytes(header[20:24], "big")
            self.assertEqual((width, height), (900, 600))

    def test_new_game_wrappers_are_indexable_ad_free_and_load_the_approved_games(self):
        math_bubble_pop = (ROOT / "games/math-bubble-pop/index.html").read_text(encoding="utf-8")
        self.assertIn('<link rel="canonical" href="https://simplelearningresources.com/games/math-bubble-pop/">', math_bubble_pop)
        self.assertIn('src="Math_Bubble_Pop.html"', math_bubble_pop)
        self.assertIn('src="/game-analytics.js"', math_bubble_pop)
        self.assertIn('data-game-id="math-bubble-pop"', math_bubble_pop)
        self.assertIn('data-game-start-selector=".bubble"', math_bubble_pop)
        self.assertIn('data-game-complete-selector="#end"', math_bubble_pop)
        self.assertNotIn("adsbygoogle", math_bubble_pop)
        self.assertNotIn("google-adsense-account", math_bubble_pop)
        word_builder = (ROOT / "games/word-builder/index.html").read_text(encoding="utf-8")
        self.assertIn('<link rel="canonical" href="https://simplelearningresources.com/games/word-builder/">', word_builder)
        self.assertIn('src="word-builder-game__1.html"', word_builder)
        self.assertIn('src="/game-analytics.js"', word_builder)
        self.assertIn('data-game-id="word-builder"', word_builder)
        self.assertIn('data-game-start-selector=".lvl"', word_builder)
        self.assertNotIn("adsbygoogle", word_builder)
        self.assertNotIn("google-adsense-account", word_builder)

    def test_every_catalog_game_has_a_shell_with_its_own_game_id(self):
        """Dashboard registration guard: each catalog game must have its own
        shell page whose data-game-id matches the catalog id, so a play is
        never attributed to another game. A new game that lacks a shell, or
        a shell copied from another game without changing the id, fails here
        before it can reach the dashboard."""
        catalog = json.loads((ROOT / "catalog/games.json").read_text(encoding="utf-8"))
        game_ids = [game["id"] for game in catalog["games"]]
        self.assertEqual(len(game_ids), len(set(game_ids)), "duplicate game id in catalog/games.json")
        shell_dirs = {
            path.name
            for path in (ROOT / "games").iterdir()
            if path.is_dir() and (path / "index.html").is_file() and "data-game-id=" in (path / "index.html").read_text(encoding="utf-8")
        }
        self.assertEqual(shell_dirs, set(game_ids), "game shell pages must match the catalog game ids exactly")
        for game in catalog["games"]:
            game_id = game["id"]
            source = (ROOT / "games" / game_id / "index.html").read_text(encoding="utf-8")
            self.assertIn(f'data-game-id="{game_id}"', source, f"shell for {game_id} must carry its own game id")
            self.assertEqual(
                source.count("data-game-id="),
                1,
                f"shell for {game_id} must carry exactly one game id",
            )
            self.assertIn('src="/game-analytics.js"', source, f"shell for {game_id} must load the analytics bridge")
            self.assertIn(
                f'<link rel="canonical" href="https://simplelearningresources.com/games/{game_id}/">',
                source,
                f"shell for {game_id} must point at its own game URL",
            )
            self.assertIn('<nav class="game-back-nav game-shell-nav" aria-label="Game navigation">', source)
            self.assertIn('<a class="game-back-link" href="/games.html">&larr; Back to Games</a>', source)
            self.assertNotIn("game-shell-breadcrumbs", source)

    def test_navigation_and_sitemap_include_games(self):
        nav_source = (ROOT / "nav.js").read_text(encoding="utf-8")
        match = re.search(r'const generatedPrimaryNavigation=("(?:\\.|[^"])*");', nav_source)
        self.assertIsNotNone(match)
        markup = json.loads(match.group(1))
        self.assertEqual(markup.count('href="games.html">Free Learning Games</a>'), 0)
        self.assertEqual(markup.count('href="games.html">Games</a>'), 1)
        self.assertLess(
            markup.index('href="games.html">Games</a>'),
            markup.index('href="worksheets.html">Resources</a>'),
        )
        self.assertLess(
            markup.index('href="index.html">Home</a>'),
            markup.index('href="games.html">Games</a>'),
        )
        sitemap = ET.parse(ROOT / "sitemap.xml").getroot()
        namespace = {"s": "http://www.sitemaps.org/schemas/sitemap/0.9"}
        locations = [element.text for element in sitemap.findall("s:url/s:loc", namespace)]
        self.assertEqual(locations.count("https://simplelearningresources.com/games.html"), 1)
        self.assertEqual(locations.count("https://simplelearningresources.com/games/big-or-small/"), 1)
        self.assertEqual(locations.count("https://simplelearningresources.com/games/number-chomp/"), 1)
        self.assertEqual(locations.count("https://simplelearningresources.com/games/shape-safari/"), 1)
        self.assertEqual(locations.count("https://simplelearningresources.com/games/rocket-rescue/"), 1)
        self.assertEqual(locations.count("https://simplelearningresources.com/games/math-bubble-pop/"), 1)
        self.assertEqual(locations.count("https://simplelearningresources.com/games/word-builder/"), 1)
        for path in game_directory_paths():
            self.assertEqual(locations.count(f"https://simplelearningresources.com/{path}"), 1)

    def test_grade_subject_navigation_is_catalog_driven_and_hides_empty_categories(self):
        grades, subjects, games = load_catalog()
        self.assertEqual(len(grades), 4)
        assignments = {game["id"]: {(p["gradeId"], p["subjectId"]) for p in game["placements"]} for game in games}
        self.assertEqual(assignments["big-or-small"], {("preschool", "math-games"), ("kindergarten", "math-games")})
        self.assertEqual(assignments["word-builder"], {("kindergarten", "word-play"), ("grade-1", "word-play"), ("grade-2", "word-play")})
        kindergarten = (ROOT / "games/kindergarten/index.html").read_text(encoding="utf-8")
        self.assertIn("Math Games", kindergarten)
        self.assertIn("Word Play", kindergarten)
        for empty in ("Brain Boosters", "Explore &amp; Discover", "Talk &amp; Learn"):
            self.assertNotIn(empty, kindergarten)
        subject_page = (ROOT / "games/kindergarten/math-games/index.html").read_text(encoding="utf-8")
        self.assertIn('<nav class="game-back-nav" aria-label="Game navigation">', subject_page)
        self.assertIn('<a class="game-back-link" href="/games/kindergarten/">&larr; Back to Kindergarten</a>', subject_page)
        self.assertIn('href="/games/number-chomp/"', subject_page)
        self.assertIn('src="/games/number-chomp/number-chomp-preview.png"', subject_page)
        self.assertNotIn('href="/games/word-builder/"', subject_page)

    def test_directory_layout_is_responsive_and_accessible(self):
        css = (ROOT / "style.css").read_text(encoding="utf-8")
        self.assertIn(".game-grade-grid { display:grid; grid-template-columns:repeat(4,1fr)", css)
        self.assertIn(".game-grade-grid,.game-subject-grid,.game-catalog-grid { grid-template-columns:1fr", css)
        for path in (ROOT / "games/preschool/index.html", ROOT / "games/grade-2/word-play/index.html"):
            source = path.read_text(encoding="utf-8")
            self.assertIn('<meta name="viewport"', source)
            self.assertIn('<nav class="game-back-nav" aria-label="Game navigation">', source)

    def test_grade_cards_hide_counts_and_pages_use_compact_back_navigation(self):
        directory = (ROOT / "games.html").read_text(encoding="utf-8")
        self.assertNotIn("game-grade-count", directory)
        self.assertNotIn("game-breadcrumbs", directory)
        for grade_id in ("preschool", "kindergarten", "grade-1", "grade-2"):
            grade_page = (ROOT / "games" / grade_id / "index.html").read_text(encoding="utf-8")
            self.assertIn('<a class="game-back-link" href="/games.html">&larr; Back to Games</a>', grade_page)
            self.assertNotIn("game-breadcrumbs", grade_page)
            self.assertNotIn("game-subject-count", grade_page)
            self.assertNotRegex(grade_page, r">\d+ games?<")

    def test_game_analytics_collects_only_aggregate_game_events(self):
        source = (ROOT / "game-analytics.js").read_text(encoding="utf-8")
        self.assertIn("/game-event", source)
        self.assertIn('"view"', source)
        self.assertIn('"start"', source)
        self.assertIn('"complete"', source)
        for forbidden in ("email", "name", "cookie", "localStorage", "sessionStorage", "userAgent"):
            self.assertNotIn(forbidden, source)

    def test_declarative_legacy_tracking_supports_dynamic_controls_and_completion_states(self):
        source = (ROOT / "game-analytics.js").read_text(encoding="utf-8")
        self.assertIn("document.body.dataset.gameStartSelector", source)
        self.assertIn("document.body.dataset.gameCompleteSelector", source)
        self.assertIn('gameDocument.addEventListener("click", handleGameClick)', source)
        self.assertIn("!attemptStarted && event.target.closest(declarativeStartSelector)", source)
        self.assertIn("!done.hidden && !completionRecorded", source)
        self.assertIn("attributeFilter: [\"hidden\"]", source)

    def test_generated_game_analytics_metadata_matches_the_catalog(self):
        catalog = json.loads((ROOT / "catalog/games.json").read_text(encoding="utf-8"))
        payload = build_analytics_payload(catalog["games"])
        self.assertEqual(payload["gameCount"], len(catalog["games"]))
        self.assertEqual(payload["games"]["number-chomp"]["title"], "Number Chomp!")
        self.assertEqual(
            payload["games"]["number-chomp"]["difficulties"],
            {"easy": "Easy 1–10", "med": "Medium 1–20", "hard": "Challenge 1–100"},
        )
        committed = json.loads((ROOT / "game-analytics-catalog.json").read_text(encoding="utf-8"))
        self.assertEqual(committed, payload)
        worker_expected = json.dumps(payload["games"], ensure_ascii=False, indent=2)
        worker_committed = (ROOT / "cloudflare/download-analytics/src/game-metadata.mjs").read_text(encoding="utf-8")
        self.assertEqual(
            worker_committed,
            f"// Generated from catalog/games.json. Do not edit.\nexport const GAME_METADATA = Object.freeze({worker_expected});\n",
        )

    def test_production_runtime_refreshes_game_metadata(self):
        source = (ROOT / "site-tools/generate_production_runtime.py").read_text(encoding="utf-8")
        self.assertIn("game_count = generate_games()", source)
        self.assertIn('f"games={game_count} "', source)

    def test_game_side_analytics_contract_is_ready_without_changing_approved_games(self):
        source = (ROOT / "game-analytics.js").read_text(encoding="utf-8")
        self.assertIn('GAME_ANALYTICS_MESSAGE_SOURCE = "lms-game-analytics"', source)
        self.assertIn('eventType === "ready"', source)
        self.assertIn('eventType === "start"', source)
        self.assertIn('eventType === "complete"', source)


if __name__ == "__main__":
    unittest.main()
