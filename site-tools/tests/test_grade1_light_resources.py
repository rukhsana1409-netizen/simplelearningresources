import json
import hashlib
import sys
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "site-tools"))

from catalog_lib import load_resources, load_site, load_taxonomy, validate_catalog  # noqa: E402
from static_resource_pages import render_page  # noqa: E402


class GradeOneLightResourcesTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.site = load_site()
        cls.taxonomy = load_taxonomy()
        cls.resources = load_resources()
        cls.by_id = {resource["id"]: resource for resource in cls.resources}

    def test_catalog_registers_learn_then_practice(self):
        validate_catalog(self.site, self.taxonomy, self.resources)
        textbook = self.by_id["light-and-its-sources"]
        practice = self.by_id["light-and-its-sources-practice"]
        self.assertEqual(textbook["ordering"]["catalog"], 162)
        self.assertEqual(practice["ordering"]["catalog"], 163)
        self.assertEqual(textbook["resourceType"], "mini-textbook")
        self.assertEqual(practice["resourceType"], "worksheet-pack")
        self.assertEqual(textbook["relatedResources"], [practice["id"]])
        self.assertEqual(practice["relatedResources"], [textbook["id"]])

    def test_textbook_page_uses_book_language(self):
        html, related_ids = render_page(
            self.by_id["light-and-its-sources"],
            self.resources,
            self.site,
            self.taxonomy,
        )
        self.assertIn("Science mini-textbook", html)
        self.assertIn("Download Complete Book (PDF)", html)
        self.assertIn('class="textbook-hero-cover"', html)
        self.assertIn('body class="static-resource-page static-resource-page--textbook"', html)
        self.assertIn('class="textbook-reader" data-textbook-reader', html)
        self.assertIn('data-textbook-reader-previous', html)
        self.assertIn('data-textbook-reader-next', html)
        self.assertIn('data-textbook-reader-counter', html)
        self.assertEqual(html.count('class="textbook-reader-page"'), 7)
        self.assertNotIn('class="page-download"', html)
        self.assertNotIn('class="resource-page-preview"', html)
        self.assertIn("Open Practice Worksheets", html)
        self.assertNotIn("Worksheet pages", html)
        self.assertEqual(related_ids, ["light-and-its-sources-practice"])

    def test_light_and_materials_uses_the_shared_textbook_reader(self):
        textbook = self.by_id["light-and-materials"]
        practice = self.by_id["light-and-materials-practice"]
        self.assertEqual(textbook["ordering"]["catalog"], 164)
        self.assertEqual(practice["ordering"]["catalog"], 165)
        self.assertEqual(textbook["resourceType"], "mini-textbook")
        self.assertEqual(practice["resourceType"], "worksheet-pack")
        self.assertEqual(textbook["relatedResources"][0], practice["id"])
        self.assertEqual(practice["relatedResources"], [textbook["id"]])
        self.assertEqual(len(textbook["pages"]), 7)
        html, related_ids = render_page(textbook, self.resources, self.site, self.taxonomy)
        self.assertIn("Download Complete Book (PDF)", html)
        self.assertIn('body class="static-resource-page static-resource-page--textbook"', html)
        self.assertEqual(html.count('class="textbook-reader-page"'), 7)
        self.assertNotIn('class="page-download"', html)
        self.assertIn("Open Practice Worksheets", html)
        self.assertIn("Light and Materials Practice", html)
        self.assertEqual(related_ids, ["light-and-materials-practice", "light-and-its-sources"])

    def test_light_and_materials_practice_links_back_to_book(self):
        practice = self.by_id["light-and-materials-practice"]
        html, related_ids = render_page(practice, self.resources, self.site, self.taxonomy)
        self.assertIn("Download Complete Pack", html)
        self.assertIn("Download Parent Guide", html)
        self.assertIn("Light and Materials", html)
        self.assertEqual(related_ids, ["light-and-materials"])

    def test_sound_and_vibrations_uses_shared_textbook_reader(self):
        textbook = self.by_id["sound-and-vibrations"]
        practice = self.by_id["sound-and-vibrations-practice"]
        self.assertEqual(textbook["ordering"]["catalog"], 166)
        self.assertEqual(practice["ordering"]["catalog"], 167)
        self.assertEqual(textbook["resourceType"], "mini-textbook")
        self.assertEqual(practice["resourceType"], "worksheet-pack")
        self.assertEqual(textbook["relatedResources"][0], practice["id"])
        self.assertEqual(practice["relatedResources"], [textbook["id"]])
        self.assertEqual(len(textbook["pages"]), 7)
        self.assertNotIn("answerKeyPdf", textbook["assets"])
        html, related_ids = render_page(textbook, self.resources, self.site, self.taxonomy)
        self.assertIn("Science mini-textbook", html)
        self.assertIn("Download Complete Book (PDF)", html)
        self.assertIn('class="textbook-reader" data-textbook-reader', html)
        self.assertEqual(html.count('class="textbook-reader-page"'), 7)
        self.assertNotIn('class="page-download"', html)
        self.assertEqual(
            related_ids,
            ["sound-and-vibrations-practice", "light-and-materials", "light-and-its-sources"],
        )

    def test_sound_and_vibrations_practice_links_back_to_book(self):
        practice = self.by_id["sound-and-vibrations-practice"]
        html, related_ids = render_page(practice, self.resources, self.site, self.taxonomy)
        self.assertIn("Download Complete Pack", html)
        self.assertIn("Download Parent Guide", html)
        self.assertIn("Sound and Vibrations", html)
        self.assertEqual(related_ids, ["sound-and-vibrations"])

    def test_plant_and_animal_parts_textbook_links_to_practice(self):
        textbook = self.by_id["plant-and-animal-parts-and-their-functions"]
        self.assertEqual(textbook["ordering"]["catalog"], 168)
        self.assertEqual(textbook["resourceType"], "mini-textbook")
        self.assertEqual(textbook["taxonomy"]["topic"], "plants-grade-1")
        self.assertEqual(textbook["taxonomy"]["additionalTopics"], ["animals-grade-1"])
        self.assertEqual(
            textbook["relatedResources"],
            ["plant-and-animal-parts-and-their-functions-practice"],
        )
        self.assertEqual(len(textbook["pages"]), 7)
        self.assertNotIn("answerKeyPdf", textbook["assets"])

        html, related_ids = render_page(textbook, self.resources, self.site, self.taxonomy)
        self.assertIn("Science mini-textbook", html)
        self.assertIn("Download Complete Book (PDF)", html)
        self.assertIn('class="textbook-reader" data-textbook-reader', html)
        self.assertEqual(html.count('class="textbook-reader-page"'), 7)
        self.assertNotIn('class="page-download"', html)
        self.assertIn("Open Practice Worksheets", html)
        self.assertEqual(
            related_ids,
            ["plant-and-animal-parts-and-their-functions-practice"],
        )

    def test_plant_and_animal_parts_practice_is_cataloged_and_links_to_book(self):
        practice = self.by_id["plant-and-animal-parts-and-their-functions-practice"]
        self.assertEqual(practice["ordering"]["catalog"], 169)
        self.assertEqual(practice["resourceType"], "worksheet-pack")
        self.assertEqual(practice["taxonomy"]["topic"], "plants-grade-1")
        self.assertEqual(practice["taxonomy"]["additionalTopics"], ["animals-grade-1"])
        self.assertEqual(
            practice["relatedResources"],
            ["plant-and-animal-parts-and-their-functions"],
        )
        self.assertEqual(len(practice["pages"]), 5)
        self.assertTrue(practice["assets"]["answerKeyPdf"].endswith("-parent-guide.pdf"))

        html, related_ids = render_page(practice, self.resources, self.site, self.taxonomy)
        self.assertIn("Download Complete Pack", html)
        self.assertIn("Download Parent Guide", html)
        self.assertIn("Plant and Animal Parts and Their Functions", html)
        self.assertEqual(related_ids, ["plant-and-animal-parts-and-their-functions"])

    def test_plant_and_animal_parts_practice_approved_assets_are_locked(self):
        expected = {
            "plant-and-animal-parts-and-their-functions-practice.pdf": "389ee8fd52570ff8dad08412f02badeb44e55cd235a17b87ff489738ec83b03b",
            "plant-and-animal-parts-and-their-functions-practice-p1-plant-parts-or-animal-parts.pdf": "a99b28714b0fdd258d2ed0c7cc1757a263bd29f7ded41ab2dfe8739fa066ef77",
            "plant-and-animal-parts-and-their-functions-practice-p2-how-do-plant-parts-help.pdf": "8097e0efd46b5ec5ee51c455539093bffbc7728fbb56fe2c93a6f36f6abb1cc4",
            "plant-and-animal-parts-and-their-functions-practice-p3-how-do-animal-parts-help.pdf": "640568356200febb1623aa208821d242c663359dc9dcce5f2ab9f2c81ad00b7a",
            "plant-and-animal-parts-and-their-functions-practice-p4-inspired-by-nature.pdf": "9adecca6036e0afb177af4c0358057e30ac15a268cc1365b99190b17df09e784",
            "plant-and-animal-parts-and-their-functions-practice-p5-design-like-nature.pdf": "5e3eccd7e2141a76d0d3f56a44879ab9766be91b3faa5518fc0a8cbada4936a0",
            "plant-and-animal-parts-and-their-functions-practice-parent-guide.pdf": "26cea2274a0eb67f43cd1de8bf888ace8fd0a4b8d28126b2607f81e0eafed3c6",
        }
        root = ROOT / "worksheets/grade-1/science/plant-and-animal-parts-and-their-functions-practice"
        for filename, expected_hash in expected.items():
            self.assertEqual(
                hashlib.sha256((root / filename).read_bytes()).hexdigest(),
                expected_hash,
                filename,
            )

    def test_plant_and_animal_parts_approved_assets_are_locked(self):
        expected = {
            "textbooks/grade-1/science/plant-and-animal-parts-and-their-functions/plant-and-animal-parts-and-their-functions.pdf": "816c8018f97dc51879cfe398ad50970b77913c0cab8b19587b4637cab58b07f3",
            "textbooks/grade-1/science/plant-and-animal-parts-and-their-functions/plant-and-animal-parts-and-their-functions-p1-cover.pdf": "6b65e1fd26cf6ca07e1bf5e97df76335f7fc08d4341ba126c79d71ad80a46ca1",
            "textbooks/grade-1/science/plant-and-animal-parts-and-their-functions/plant-and-animal-parts-and-their-functions-p2-what-are-external-parts.pdf": "00f4adabace1ba30b8de749ef8dd96f3a6ec9e2e84b28c1b9c74e3196d5beed2",
            "textbooks/grade-1/science/plant-and-animal-parts-and-their-functions/plant-and-animal-parts-and-their-functions-p3-how-plant-parts-help-plants-survive-and-grow.pdf": "8975bc73be4f280c79650fa725a9f3e893c2ccdec6417768a4fce52bee26d665",
            "textbooks/grade-1/science/plant-and-animal-parts-and-their-functions/plant-and-animal-parts-and-their-functions-p4-how-animal-parts-help-animals-meet-their-needs.pdf": "bc6e1a2a8119d53871d786b32d2f43afdfb9381d0e343d89b363d9dff53cf9a3",
            "textbooks/grade-1/science/plant-and-animal-parts-and-their-functions/plant-and-animal-parts-and-their-functions-p5-parts-in-real-life.pdf": "704aef8eb943be79a1f226114895281cb865ca04f938181b44a0149aa002b8c3",
            "textbooks/grade-1/science/plant-and-animal-parts-and-their-functions/plant-and-animal-parts-and-their-functions-p6-people-learn-from-plant-and-animal-parts.pdf": "873d78d504fec1531566f154c7d2175f2d59bbfd7610e6c8fc0385cdc44d061c",
            "textbooks/grade-1/science/plant-and-animal-parts-and-their-functions/plant-and-animal-parts-and-their-functions-p7-remember-these-facts.pdf": "c08f96955e1bc64a5e2ebb7b5790537837255f1025824743da643bc0159e8230",
        }
        for relative_path, expected_hash in expected.items():
            actual_hash = hashlib.sha256((ROOT / relative_path).read_bytes()).hexdigest()
            self.assertEqual(actual_hash, expected_hash, relative_path)

    def test_corrected_light_and_materials_assets_are_locked(self):
        expected = {
            "worksheets/grade-1/science/light-and-materials-practice/light-and-materials-practice.pdf": "aa36f2a1225450cc31aae3776606b73e781899ec98b28a0fb5f78b49cfe4fcc0",
            "worksheets/grade-1/science/light-and-materials-practice/light-and-materials-practice-p2-what-can-light-pass-through.pdf": "97a85084715acc2ced019bc47b80628596ac6a4539fbcf1625e4b71b233796c5",
            "worksheets/grade-1/science/light-and-materials-practice/light-and-materials-practice-parent-guide.pdf": "84045678e5cce8caddeba596075cccd1db199d7548b3402f5b44684943b05f45",
            "worksheets/grade-1/science/light-and-materials-practice/preview-2.png": "818588e48c49ef24b99cc78c5eeb9234523a5e2d17afbf51fa2b9d1e055fde89",
            "worksheets/grade-1/science/light-and-materials-practice/preview-guide.png": "6fe490c8671be0f49d99ff45de9801c1578b327930375db61258ff0f6e79d0b5",
        }
        for relative_path, expected_hash in expected.items():
            actual_hash = hashlib.sha256((ROOT / relative_path).read_bytes()).hexdigest()
            self.assertEqual(actual_hash, expected_hash, relative_path)

        resource = self.by_id["light-and-materials-practice"]
        self.assertTrue(resource["assets"]["bundlePdf"].endswith("-v2.pdf"))
        self.assertTrue(resource["assets"]["answerKeyPdf"].endswith("-v2-parent-guide.pdf"))
        self.assertTrue(resource["assets"]["pagePdfDirectory"].endswith("-v2"))
        self.assertTrue(resource["assets"]["previewDirectory"].endswith("-v2"))

    def test_topic_listing_is_resource_type_aware(self):
        topic = (ROOT / "topic.html").read_text(encoding="utf-8")
        runtime = (ROOT / "site-tools/generate_production_runtime.py").read_text(encoding="utf-8")
        reader_script = (ROOT / "site-tools/templates/resource-pages.js").read_text(encoding="utf-8")
        self.assertIn("f\"resourceType:{js_string(resource.get('resourceType', 'worksheet'))}\"", runtime)
        self.assertIn('resource.resourceType === "mini-textbook"', topic)
        self.assertIn('(Mini-Textbook)', topic)
        self.assertIn('View Textbook', topic)
        self.assertIn('View Worksheets', topic)
        self.assertIn('Explore science mini-textbooks and printable practice worksheets.', topic)
        self.assertIn('[data-textbook-reader]', reader_script)
        self.assertIn('touchstart', reader_script)
        self.assertIn('touchend', reader_script)

    def test_grade_one_science_resources_are_split_between_light_and_sound(self):
        expected_topics = {
            "light-and-its-sources": "light",
            "light-and-its-sources-practice": "light",
            "light-and-materials": "light",
            "light-and-materials-practice": "light",
            "sound-and-vibrations": "sound",
            "sound-and-vibrations-practice": "sound",
        }
        for resource_id, topic_id in expected_topics.items():
            resource = self.by_id[resource_id]
            self.assertEqual(resource["taxonomy"]["topic"], topic_id)
            self.assertEqual(resource["legacy"]["backLabel"], f"Back to {topic_id.title()}")
            self.assertIn(f"topic={topic_id.title()}", resource["legacy"]["backHref"])

        grade_one_topics = {
            topic["id"]: topic
            for topic in self.taxonomy["topics"]
            if topic["grade"] == "grade-1" and topic["subject"] == "science-discovery"
        }
        self.assertIn("light", grade_one_topics)
        self.assertIn("sound", grade_one_topics)
        self.assertNotIn("light-and-sound", grade_one_topics)

    def test_old_grade_one_light_and_sound_route_redirects_to_light(self):
        topic_page = (ROOT / "topic.html").read_text(encoding="utf-8")
        self.assertIn('topic === "Light & Sound"', topic_page)
        self.assertIn('query.set("topic", "Light")', topic_page)

    def test_textbook_reader_styles_preserve_page_shape_and_mobile_layout(self):
        css = (ROOT / "site-tools/templates/resource-pages.css").read_text(encoding="utf-8")
        self.assertIn(".resource-page-hero--textbook", css)
        self.assertIn("aspect-ratio:8.5 / 11", css)
        self.assertIn("object-fit:contain", css)
        self.assertRegex(
            css,
            r"(?s)@media \(max-width:768px\).*?\.resource-page-hero--textbook \{\s*grid-template-columns:minmax\(0,1fr\)",
        )
        self.assertRegex(
            css,
            r"(?s)@media \(max-width:520px\).*?\.textbook-reader-controls \{.*?grid-template-columns:1fr 1fr",
        )
        self.assertRegex(
            css,
            r"\.textbook-reader-controls button \{\s*width:100%;",
        )
        self.assertIn(".static-resource-page--textbook .resource-page-main", css)
        self.assertIn("width:calc(100% - 16px)", css)
        self.assertIn(".resource-preview-section--textbook", css)
        self.assertIn("padding:14px 6px 16px", css)
        self.assertIn(".resource-page-hero--textbook", css)
        self.assertIn("gap:16px", css)
        self.assertIn("min-height:0", css)
        self.assertRegex(
            css,
            r"(?s)@media \(max-width:520px\).*?\.textbook-reader-page img \{.*?height:auto",
        )

    def test_practice_page_links_back_to_textbook(self):
        html, related_ids = render_page(
            self.by_id["light-and-its-sources-practice"],
            self.resources,
            self.site,
            self.taxonomy,
        )
        self.assertIn("Download Complete Pack", html)
        self.assertIn("Download Parent Guide", html)
        self.assertIn("Light and Its Sources", html)
        self.assertEqual(related_ids, ["light-and-its-sources"])

    def test_how_animals_care_for_their_young_uses_shared_textbook_reader(self):
        textbook = self.by_id["how-animals-care-for-their-young"]
        self.assertEqual(textbook["ordering"]["catalog"], 170)
        self.assertEqual(textbook["resourceType"], "mini-textbook")
        self.assertEqual(textbook["taxonomy"]["topic"], "animals-grade-1")
        self.assertEqual(len(textbook["pages"]), 7)
        self.assertNotIn("answerKeyPdf", textbook["assets"])

        html, related_ids = render_page(textbook, self.resources, self.site, self.taxonomy)
        self.assertIn("Science mini-textbook", html)
        self.assertIn("Download Complete Book (PDF)", html)
        self.assertIn('class="textbook-reader" data-textbook-reader', html)
        self.assertEqual(html.count('class="textbook-reader-page"'), 7)
        self.assertNotIn('class="page-download"', html)
        self.assertIn("Plant and Animal Parts and Their Functions", html)
        self.assertEqual(
            related_ids,
            ["plant-and-animal-parts-and-their-functions"],
        )

    def test_how_animals_care_for_their_young_approved_assets_are_locked(self):
        expected = {
            "how-animals-care-for-their-young.pdf": "2a82607872c09225282f5ec2a363f98793e3475d943920373f94f329743d99f0",
            "how-animals-care-for-their-young-p1-cover.pdf": "8b3a5cd11df56c23b26715977770ef1ef3a36bf5fa3f2df734356661ffc32006",
            "how-animals-care-for-their-young-p2-what-are-parents-and-offspring.pdf": "aa353b494e1e0f9523481efbda533667b43c900e48fce2cc409902a145cec3b6",
            "how-animals-care-for-their-young-p3-how-do-young-animals-communicate-their-needs.pdf": "7f77ec42dec4cd1981cad50644b905bd0c4b8abbd8798c8f22d018bedf93a2e6",
            "how-animals-care-for-their-young-p4-how-do-parent-animals-respond.pdf": "2174589fae4f3a823e9917cb44f80cf62410bfecc3a8ec06b8b7a23f85a1a336",
            "how-animals-care-for-their-young-p5-feeding-and-protecting-young-animals.pdf": "89eb90af53c2616acb204966a851d5ab8612b35c50581951fac71abd68fa7982",
            "how-animals-care-for-their-young-p6-patterns-that-help-offspring-survive.pdf": "9506bfbe9ca302ea9024ab2fea25a1bf0c6f1e80413aec8cc90de8a5b851a352",
            "how-animals-care-for-their-young-p7-remember-these-facts.pdf": "2123a1dc8465bff03d9b7d42a94344f0f37493d84079c09cfb43cd2ccd71d9ac",
            "preview-1.png": "4a93ae8c3f700e640966b7e5ad7983d50628fcc178b5ec46fdc577be18503b42",
            "preview-2.png": "76c0da9e75641e31a823f47815818d89e2181fc664dd9cd3ba139d6c87b41e15",
            "preview-3.png": "45c9a21d1a5bf79c9f79ef0be7f1c22c57900237dce508b26842dd19ce1e33ed",
            "preview-4.png": "2e8f074329b068409a16f134c7a7bb96963b35b9039b04d89d4c5a0653df7bc9",
            "preview-5.png": "e228ada9b98f842f5ade8ce5febcf0c35740baca12b5cb6717235f0c547a3e8f",
            "preview-6.png": "e2c32ace6999aa36a164160d8fb48ec1dfe58f076353c3b18381952219356409",
            "preview-7.png": "b8f30e2f1ba9db389167d81c4b6d3d85ff00bd2a057c61b0e6d5ab20b494e54b",
        }
        root = ROOT / "textbooks/grade-1/science/how-animals-care-for-their-young"
        for filename, expected_hash in expected.items():
            self.assertEqual(
                hashlib.sha256((root / filename).read_bytes()).hexdigest(),
                expected_hash,
                filename,
            )
        builder_bytes = (
            ROOT / "textbook-generator/build_how_animals_care_for_their_young.py"
        ).read_bytes().replace(b"\r\n", b"\n")
        self.assertEqual(
            hashlib.sha256(builder_bytes).hexdigest(),
            "46b27cc82a5028e6ba9610049acfe2f716700cfc838d5054e2057af2840eaa04",
        )

    def test_publisher_contracts_cover_15_and_12_objects(self):
        textbook = json.loads(
            (ROOT / "textbook-generator/content/light-and-its-sources.json").read_text(encoding="utf-8")
        )
        practice = json.loads(
            (ROOT / "worksheet-generator/content/light-and-its-sources-practice.json").read_text(encoding="utf-8")
        )
        self.assertEqual(textbook["asset_output"]["expected_page_count"], 7)
        self.assertNotIn("answer_key_pdf", textbook)
        self.assertEqual(practice["asset_output"]["expected_page_count"], 5)
        self.assertTrue(practice["answer_key_pdf"].endswith("-parent-guide.pdf"))

        materials = json.loads(
            (ROOT / "textbook-generator/content/light-and-materials.json").read_text(encoding="utf-8")
        )
        self.assertEqual(materials["asset_output"]["expected_page_count"], 7)
        self.assertNotIn("answer_key_pdf", materials)

        materials_practice = json.loads(
            (ROOT / "worksheet-generator/content/light-and-materials-practice.json").read_text(encoding="utf-8")
        )
        sound = json.loads(
            (ROOT / "textbook-generator/content/sound-and-vibrations.json").read_text(encoding="utf-8")
        )
        sound_practice = json.loads(
            (ROOT / "worksheet-generator/content/sound-and-vibrations-practice.json").read_text(encoding="utf-8")
        )
        self.assertEqual(materials_practice["asset_output"]["expected_page_count"], 5)
        self.assertTrue(materials_practice["answer_key_pdf"].endswith("-parent-guide.pdf"))
        self.assertEqual(sound["asset_output"]["expected_page_count"], 7)
        self.assertNotIn("answer_key_pdf", sound)
        self.assertEqual(sound_practice["asset_output"]["expected_page_count"], 5)
        self.assertTrue(sound_practice["answer_key_pdf"].endswith("-parent-guide.pdf"))

        plant_animal_parts = json.loads(
            (ROOT / "textbook-generator/content/plant-and-animal-parts-and-their-functions.json").read_text(
                encoding="utf-8"
            )
        )
        self.assertEqual(plant_animal_parts["asset_output"]["expected_page_count"], 7)
        self.assertNotIn("answer_key_pdf", plant_animal_parts)

        plant_animal_parts_practice = json.loads(
            (ROOT / "worksheet-generator/content/plant-and-animal-parts-and-their-functions-practice.json").read_text(
                encoding="utf-8"
            )
        )
        self.assertEqual(plant_animal_parts_practice["asset_output"]["expected_page_count"], 5)
        self.assertTrue(
            plant_animal_parts_practice["answer_key_pdf"].endswith("-parent-guide.pdf")
        )

        animal_care = json.loads(
            (ROOT / "textbook-generator/content/how-animals-care-for-their-young.json").read_text(
                encoding="utf-8"
            )
        )
        self.assertEqual(animal_care["asset_output"]["expected_page_count"], 7)
        self.assertNotIn("answer_key_pdf", animal_care)


if __name__ == "__main__":
    unittest.main()
