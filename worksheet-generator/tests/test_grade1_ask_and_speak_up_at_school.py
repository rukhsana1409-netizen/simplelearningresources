from __future__ import annotations

import hashlib
import sys
import unittest
from pathlib import Path

import pymupdf


ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "site-tools"))

from catalog_lib import load_resources  # noqa: E402


RESOURCE_ID = "ask-and-speak-up-at-school"
SOURCE = ROOT / "worksheets/grade-1/communication" / RESOURCE_ID
BUNDLE = SOURCE / f"{RESOURCE_ID}.pdf"
GUIDE = SOURCE / f"{RESOURCE_ID}-parent-guide.pdf"
PAGES = SOURCE / RESOURCE_ID
PREVIEWS = ROOT / "thumbnails/grade-1/communication/self-advocacy-and-safety" / RESOURCE_ID
BUILDER = ROOT / "worksheet-generator/build_ask_and_speak_up_at_school.py"


class Grade1AskAndSpeakUpAtSchoolTests(unittest.TestCase):
    def test_locked_handoff_hashes(self) -> None:
        expected_hashes = {
            BUILDER: "c005b477dc37d9cfcb99fee877c1752ecb5d931c308b3e32adef74ae4c6e4cbc",
            BUNDLE: "529d187539bf35080884e30465ee8b87c7ea7eed5e8ea387803370880288ec6d",
            GUIDE: "165a297ee5b4667cf250095e69d89f1fa0a1f4aeea931cf3c379700abee5ecc5",
            PAGES / "page-01.pdf": "ccfe5257552f4b1e9eef1a56b0bcc304fba3c554eaab8465b6b82af93105b522",
            PAGES / "page-02.pdf": "34b786653a73f6c8eb304c1fac0676beb6bed1683845be221dfb9c66bf658297",
            PAGES / "page-03.pdf": "d3867dab40315def3ced114e29b67c737c6e04e110795ed7b355c7d9458a2710",
            PAGES / "page-04.pdf": "5a959768da2a2fbfc3c96ef17673430b810e5cfb4522ad6295da4d20abb2e97d",
            PAGES / "page-05.pdf": "ea59c029ee436da25521fdeb72647dc435c58d5106c094e37944fa7d936bf14c",
            SOURCE / "preview-1.png": "f7730f06c4f24bd0741b98651c25de2923224df4d0f0109b8710944a4b369ec9",
            SOURCE / "preview-2.png": "f93fa8babd7da45f5f387abdd781296feb43eaaea85f9aa46d4740fe9fae29f8",
            SOURCE / "preview-3.png": "f86a5af0c68601b986ba0dec64a8c926942cc1df6635a0c7feb89c403c918487",
            SOURCE / "preview-4.png": "d7d38834ddf47b74a74103b9feead5e4f880b7b4b177f990e76ff489e82a0987",
            SOURCE / "preview-5.png": "6fb174bf95feb358eda14435511c69233e4a66180ca31a67d784a917231bba96",
            SOURCE / "asu-speaker.jpg": "10bd587896704eb24764506cc1183eaee2bb3233cc12025352107ccfce901c36",
            SOURCE / "asu-p2-confused.jpg": "88074b334b006e32772a8d9cb76de0167964651ee22d8b4d2264546d16dc8e83",
            SOURCE / "asu-p2-hard.jpg": "2c1eddd730f9619fd371b35fd5dc6a067d945efc9b89b967aa2e5175be082fff",
            SOURCE / "asu-p3-break.jpg": "23ff33d478e8de0b2573f3b6fc494679c02e52b4673af1ef401205d4a3131167",
            SOURCE / "asu-p3-notice.jpg": "7c4af0bb57a5a1d7e9d597eb4267ae07c4e4761e3210a2a937a0a6bb32a37ef2",
            SOURCE / "asu-p3-ask.jpg": "3740fd75a605997e0fe4e46d7fcb9a8bf9075c991ab97a50e4e53b562c15c99c",
            SOURCE / "asu-p4-bus.jpg": "ba6e925466451878aea4c24c65fd01c7db9bed9873a75b10e1594a0ba06fe4cc",
            SOURCE / "asu-p4-lunchroom.jpg": "ec03078ef1a2790bdcf35fd77d3884acba8dd87de4f15c7c260e4a2e556d25d8",
            SOURCE / "asu-librarian.jpg": "57d577696ac34d9ba7c3c8bc0fc23bb7fa29c13d88b66d9fbdf769133106d9a0",
            SOURCE / "asu-bus-driver.jpg": "461bac314e89bfd1c10c3244e50881c5c36247be8e6a5f93b64dd999302fb1ba",
            SOURCE / "asu-lunch-aide.jpg": "3ee245d737d0c4532fce9e5aee90690e2d80db888ceaf5c818b30f2df4077403",
            SOURCE / "asu-library.jpg": "f8a43ce8c8e26fc43f02e65f714ebc45ad8be8ffd5a35e985698b989eca8614b",
        }
        for path, expected in expected_hashes.items():
            with self.subTest(path=path.name):
                self.assertEqual(hashlib.sha256(path.read_bytes()).hexdigest(), expected)

    def test_pages_match_bundle_previews_and_final_parent_guide(self) -> None:
        with pymupdf.open(BUNDLE) as bundle:
            self.assertEqual(bundle.page_count, 5)
            for number, bundle_page in enumerate(bundle, start=1):
                with self.subTest(page=number):
                    expected = bundle_page.get_pixmap(dpi=200, colorspace=pymupdf.csRGB, alpha=False)
                    with pymupdf.open(PAGES / f"page-{number:02d}.pdf") as page_pdf:
                        self.assertEqual(page_pdf.page_count, 1)
                        self.assertEqual(tuple(page_pdf[0].rect), (0.0, 0.0, 612.0, 792.0))
                        actual = page_pdf[0].get_pixmap(dpi=200, colorspace=pymupdf.csRGB, alpha=False)
                    self.assertEqual(expected.samples, actual.samples)
                    preview = pymupdf.Pixmap(PREVIEWS / f"page-{number:02d}.png")
                    self.assertEqual((preview.width, preview.height), (1224, 1584))

        with pymupdf.open(GUIDE) as guide:
            self.assertEqual(guide.page_count, 1)
            self.assertEqual(tuple(guide[0].rect), (0.0, 0.0, 612.0, 792.0))
            self.assertTrue(guide.metadata["creationDate"].startswith("D:20261201"))
            guide_text = guide[0].get_text()
            self.assertIn("Any clear request for help finding a dinosaur book", guide_text)
            self.assertRegex(guide_text, r"speech, pointing, AAC, or\s+supported writing")
            self.assertIn("Did I share what I needed?", guide_text)

    def test_catalog_registration_uses_stable_resource_contract(self) -> None:
        resource = next(item for item in load_resources() if item["id"] == RESOURCE_ID)
        self.assertEqual(resource["routing"]["slug"], RESOURCE_ID)
        self.assertEqual(resource["taxonomy"], {
            "grade": "grade-1",
            "subject": "communication-life-skills",
            "topic": "self-advocacy-and-safety",
            "skills": ["ask-and-speak-up-at-school"],
        })
        self.assertEqual(resource["ordering"], {"catalog": 161, "withinTopic": 1})
        self.assertEqual(resource["learningFocus"], [
            "Ask questions to clear up confusion about topics and texts under discussion (SL.1.1(c)).",
            "Ask and answer questions about what a speaker says to gather information or clarify something not understood (SL.1.3).",
        ])
        self.assertEqual(resource["assets"]["answerKeyPdf"], GUIDE.relative_to(ROOT).as_posix())
        self.assertEqual([page["label"] for page in resource["pages"]], [
            "Ask a Question to Learn",
            "Say It Is Hard and Ask for Help",
            "Ask for a Break",
            "Tell the Right Adult",
            "Now I Can Say It",
        ])


if __name__ == "__main__":
    unittest.main()
