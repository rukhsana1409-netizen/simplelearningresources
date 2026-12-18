import hashlib
import json
from pathlib import Path

import fitz
from PIL import Image


ROOT = Path(__file__).resolve().parents[2]
SCHOOL_SOURCE = ROOT / "worksheets/grade-1/social-studies/maps-and-our-school"
TOWN_SOURCE = ROOT / "worksheets/grade-1/social-studies/maps-around-our-town"


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def load_catalog(relative: str) -> dict:
    return json.loads((ROOT / relative).read_text(encoding="utf-8"))


def test_handoff_hashes_and_pdf_page_counts_are_locked():
    expected = {
        SCHOOL_SOURCE / "maps-and-our-school-textbook.pdf": ("93c6525e9ce5a5492535856267ef2005650115d8e5d23eff08fdafec63883f48", 12),
        SCHOOL_SOURCE / "maps-and-our-school-practice.pdf": ("68c0da1be3d8597569e6ee2410afa1faa56d29aeb803f6623902cada08cd8f91", 5),
        SCHOOL_SOURCE / "maps-and-our-school-parent-guide.pdf": ("4b9bbd4e3fe02aa694085a18a54e0e0ebbaf534009657d623993e383217351f8", 2),
        TOWN_SOURCE / "maps-around-our-town-practice.pdf": ("d1727482ce653ba232e92f9fd178d2efc2cb6a86308f9ff9f329d95ba22b532e", 5),
        TOWN_SOURCE / "maps-around-our-town-parent-guide.pdf": ("dd2fd297319b5d6e072bc80db37b29c3a051f7d46c4ecc7cae3f4f44c4a1350f", 2),
    }
    for path, (expected_hash, page_count) in expected.items():
        assert sha256(path) == expected_hash
        with fitz.open(path) as document:
            assert document.page_count == page_count
            assert all(round(page.rect.width) == 612 and round(page.rect.height) == 792 for page in document)


def test_handoff_builders_match_after_git_line_normalization():
    expected = {
        ROOT / "worksheet-generator/build_maps_and_our_school_textbook_v3.py": "1118adc96fc6a0f7359cde11682be759a69de653e2c799e0f25fee45eddf0d31",
        ROOT / "worksheet-generator/build_maps_and_our_school_practice_v2.py": "24f8d02a51b383ba19eee18a821811c2ae0073f08e35b14e5f6da6f0bc5b4286",
        ROOT / "worksheet-generator/build_maps_around_our_town_practice_v3.py": "08a2b8a74ac219a1e8cb7a0dd929c76512a3b1c5ee4328ceac8f1c9614958e4c",
    }
    for path, expected_hash in expected.items():
        normalized = path.read_bytes().replace(b"\r\n", b"\n")
        assert hashlib.sha256(normalized).hexdigest() == expected_hash


def test_production_assets_are_byte_identical_to_approved_handoffs():
    pairs = [
        (SCHOOL_SOURCE / "maps-and-our-school-textbook.pdf", ROOT / "textbooks/grade-1/social-studies/maps-and-our-school/maps-and-our-school-textbook.pdf"),
        (SCHOOL_SOURCE / "maps-and-our-school-practice.pdf", SCHOOL_SOURCE / "maps-and-our-school.pdf"),
    ]
    school_pages = [
        "maps-and-our-school-practice-p1-our-classroom-from-above.pdf",
        "maps-and-our-school-practice-p2-places-in-our-school.pdf",
        "maps-and-our-school-practice-p3-between-next-to-and-behind.pdf",
        "maps-and-our-school-practice-p4-natural-or-made-by-people.pdf",
        "maps-and-our-school-practice-p5-show-the-way.pdf",
    ]
    town_pages = [
        "maps-around-our-town-practice-p1-read-the-key.pdf",
        "maps-around-our-town-practice-p2-near-next-to-across-from.pdf",
        "maps-around-our-town-practice-p3-trace-the-route.pdf",
        "maps-around-our-town-practice-p4-tell-the-turns.pdf",
        "maps-around-our-town-practice-p5-add-a-place.pdf",
    ]
    for number in range(1, 13):
        pairs.extend([
            (SCHOOL_SOURCE / f"maps-and-our-school-textbook-p{number:02d}.pdf", ROOT / f"textbooks/grade-1/social-studies/maps-and-our-school/maps-and-our-school-textbook/page-{number:02d}.pdf"),
            (SCHOOL_SOURCE / f"preview-textbook-{number}.png", ROOT / f"thumbnails/grade-1/social-studies/geography/maps-and-our-school-textbook/page-{number:02d}.png"),
        ])
    for number, name in enumerate(school_pages, start=1):
        pairs.extend([
            (SCHOOL_SOURCE / name, SCHOOL_SOURCE / f"maps-and-our-school/page-{number:02d}.pdf"),
            (SCHOOL_SOURCE / f"preview-practice-{number}.png", ROOT / f"thumbnails/grade-1/social-studies/geography/maps-and-our-school/page-{number:02d}.png"),
        ])
    for number, name in enumerate(town_pages, start=1):
        pairs.extend([
            (TOWN_SOURCE / name, TOWN_SOURCE / f"maps-around-our-town-practice/page-{number:02d}.pdf"),
            (TOWN_SOURCE / f"preview-practice-{number}.png", ROOT / f"thumbnails/grade-1/social-studies/geography/maps-around-our-town-practice/page-{number:02d}.png"),
        ])
    for approved, production in pairs:
        assert production.read_bytes() == approved.read_bytes()


def test_all_approved_previews_are_us_letter_at_300_dpi():
    preview_sets = [
        [SCHOOL_SOURCE / f"preview-textbook-{number}.png" for number in range(1, 13)],
        [SCHOOL_SOURCE / f"preview-practice-{number}.png" for number in range(1, 6)],
        [TOWN_SOURCE / f"preview-practice-{number}.png" for number in range(1, 6)],
    ]
    for paths in preview_sets:
        for path in paths:
            with Image.open(path) as preview:
                assert preview.size == (2550, 3300)


def test_catalog_ids_urls_and_combined_page_structures():
    school = load_catalog("catalog/resources/grade-1/social-studies/geography-grade-1/maps-and-our-school.json")
    town = load_catalog("catalog/resources/grade-1/social-studies/geography-grade-1/maps-around-our-town.json")
    assert school["ordering"]["catalog"] == 180
    assert school["routing"]["slug"] == "maps-and-our-school"
    assert len(school["textbook"]["pages"]) == 12 and len(school["pages"]) == 5
    assert town["ordering"]["catalog"] == 179
    assert town["routing"]["slug"] == "maps-around-our-town"
    assert len(town["textbook"]["pages"]) == 12 and len(town["pages"]) == 5
    for slug in ("maps-and-our-school", "maps-around-our-town"):
        source = (ROOT / f"resources/{slug}/index.html").read_text(encoding="utf-8")
        assert source.count('data-textbook-reader-page data-page-number=') == 12
        assert source.count('class="resource-page-preview"') == 5
        assert "Download Complete Book (PDF)" in source
        assert "Download Complete Pack" in source
        assert "Download Parent Guide" in source
