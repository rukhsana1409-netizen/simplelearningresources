import hashlib
import json
from pathlib import Path

import fitz
from PIL import Image


ROOT = Path(__file__).resolve().parents[2]
MAPS_SOURCE = ROOT / "worksheets/grade-1/social-studies/maps-around-our-town"
ECON_SOURCE = ROOT / "worksheets/grade-1/social-studies/how-we-get-what-we-need-or-want"


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def load_catalog(path: str) -> dict:
    return json.loads((ROOT / path).read_text(encoding="utf-8"))


def test_locked_textbook_bundles_and_pages_match_handoffs():
    expected = {
        MAPS_SOURCE: {
            "bundle": "109daed8fc83ad79e9351d837dd2508e90c9b8a73341e29dcf6de56832e7236a",
            "pages": [
                "3a8a8db9d0c0c1f24c06bbd9d840e3f74135754c97aad15399057b9a1828cba5",
                "ee8fda4ad2975f9b5b725712157ee1e32b8bac1fb049c04e5afa49e4a793c725",
                "2dc6e8eb9eb2975f066c3b6f794ba456cf09ec871a7da38f6f561752c162f655",
                "01bf777ef7daf2bc924e624ef058767ea6c4defe5ab30162505d0eeb52f9fc65",
                "c196beb8d3e7c5b072e04a33d07e8105fb2cac31d490d69c0e1aa11ea395a6d8",
                "301caa22b35cfde1731c1442b458e420f011481b2ae281ff3cdfc07340d0fec4",
                "411df6f3bd42cbdbaae9baa44778c30967a9c8b1801f1c7f277fb63b93e71535",
                "9e0a639d0cd4b3f00ed92006f3808472b6a982c9356910777cb1c48939f9f6fc",
                "fa9e5148887a9ab5c09439f1af90c4043ed3f38a73968ffb5fd808ec342a3e44",
                "a3eb3ad3bebd9589e9dadbb3620b24596a6a78a326e90ff121a451bd76b1d985",
                "ec23d16bfc2504e4f8d25252afef464485d53226be62837aae941688fa90f606",
                "ffb8fc04d431a0535e385a542be8382c8cc44ffc6285953a802bbcd89a2d97a6",
            ],
        },
        ECON_SOURCE: {
            "bundle": "a888eb4d5458ba93fd5cad4aa6461b88fd42d6beecec8bc282ae783a2a2073eb",
            "pages": [
                "3b4f45023048f0cc2d675da7f47099974412ff566e8de59c799c515effa15239",
                "50caab6fd8bf649d386b8d46ee3456bf6840f6fa6859067be6f70cf6d2b47608",
                "fe1844a63a87840cbd2cb21da2c99153acf3c6f52b5c57ba7b4303a236e6b229",
                "0385d1d850100537403ca61b2d9b54ea9c76fd7ec6e2d72e956622eaf9c73590",
                "e7a25172560fbb4fdb0ca1e205b0b0b07b698f346fed9abbd5837da340117acb",
                "dacc2d77fdd37ef353ca84a1278e4a27e7facbef4451fd234cfc153ee614a642",
                "c7bf8852c94d06ea70718b704399d5d30a3da8fea910b5ddd7da3b282a962ea8",
                "0a74c986f0b2b077453bb9bc9670ed0970c3b131436ecc4b74daed7a65d3df92",
                "df17f993bfd35bf99b2ddf3e3a4ee121979f0deadb42b531e564cc76e8ea768e",
                "8ebdc8d6307f6f09699928c8c0b6f499d97e9965f35c9b4a1e7401aff7919d05",
                "021abcd3109bcf877dd4fc19dfc8b33b324317810388ca48faa9c7f3624f033b",
                "2d9a6115fc54a1c2708ba086027339289555dc5e4351db7b6e0e136bb19cdd67",
            ],
        },
    }
    for source, hashes in expected.items():
        bundle = source / (
            "maps-around-our-town-textbook.pdf"
            if source == MAPS_SOURCE
            else "how-we-get-what-we-need-or-want-textbook.pdf"
        )
        assert sha256(bundle) == hashes["bundle"]
        prefix = (
            "maps-around-our-town-textbook-p"
            if source == MAPS_SOURCE
            else "how-we-get-what-we-need-or-want-textbook-p"
        )
        assert [sha256(source / f"{prefix}{n:02d}.pdf") for n in range(1, 13)] == hashes["pages"]


def test_locked_builders_match_handoff_hashes_after_git_line_normalization():
    expected = {
        ROOT / "worksheet-generator/build_maps_around_our_town_v2.py":
            "0a9737927200eeca73fe49eb96924cb9cba4385a969ff47a64dda2d83bb1f47f",
        ROOT / "worksheet-generator/build_econ_textbook_v3.py":
            "82834c3b8b5f33c338298673c11c9040cb999f1fec7524e8d6f001ac21089c48",
    }
    for path, expected_hash in expected.items():
        normalized = path.read_bytes().replace(b"\r\n", b"\n")
        assert hashlib.sha256(normalized).hexdigest() == expected_hash


def test_production_textbook_assets_are_byte_identical_to_locked_handoffs():
    pairs = [
        (
            MAPS_SOURCE / "maps-around-our-town-textbook.pdf",
            ROOT / "textbooks/grade-1/social-studies/maps-around-our-town/maps-around-our-town.pdf",
        ),
        (
            ECON_SOURCE / "how-we-get-what-we-need-or-want-textbook.pdf",
            ROOT / "textbooks/grade-1/social-studies/how-we-get-what-we-need-or-want/how-we-get-what-we-need-or-want-textbook.pdf",
        ),
    ]
    for number in range(1, 13):
        pairs.extend([
            (
                MAPS_SOURCE / f"maps-around-our-town-textbook-p{number:02d}.pdf",
                ROOT / f"textbooks/grade-1/social-studies/maps-around-our-town/maps-around-our-town/page-{number:02d}.pdf",
            ),
            (
                MAPS_SOURCE / f"preview-textbook-{number}.png",
                ROOT / f"thumbnails/grade-1/social-studies/geography/maps-around-our-town/page-{number:02d}.png",
            ),
            (
                ECON_SOURCE / f"how-we-get-what-we-need-or-want-textbook-p{number:02d}.pdf",
                ROOT / f"textbooks/grade-1/social-studies/how-we-get-what-we-need-or-want/how-we-get-what-we-need-or-want-textbook/page-{number:02d}.pdf",
            ),
            (
                ECON_SOURCE / f"preview-textbook-{number:02d}.png",
                ROOT / f"thumbnails/grade-1/social-studies/economics/how-we-get-what-we-need-or-want-textbook/page-{number:02d}.png",
            ),
        ])
    for approved, production in pairs:
        assert production.read_bytes() == approved.read_bytes()


def test_textbook_assets_are_us_letter_and_previews_are_approved():
    for source in (MAPS_SOURCE, ECON_SOURCE):
        bundle = source / (
            "maps-around-our-town-textbook.pdf"
            if source == MAPS_SOURCE
            else "how-we-get-what-we-need-or-want-textbook.pdf"
        )
        with fitz.open(bundle) as document:
            assert document.page_count == 12
            assert all(round(page.rect.width) == 612 and round(page.rect.height) == 792 for page in document)
            for number in range(1, 13):
                prefix = (
                    "maps-around-our-town-textbook-p"
                    if source == MAPS_SOURCE
                    else "how-we-get-what-we-need-or-want-textbook-p"
                )
                with fitz.open(source / f"{prefix}{number:02d}.pdf") as page_document:
                    assert page_document.page_count == 1
                    assert round(page_document[0].rect.width) == 612
                    assert round(page_document[0].rect.height) == 792
                    assert page_document[0].get_pixmap(alpha=False).samples == document[number - 1].get_pixmap(alpha=False).samples
                preview_name = (
                    f"preview-textbook-{number}.png"
                    if source == MAPS_SOURCE
                    else f"preview-textbook-{number:02d}.png"
                )
                with Image.open(source / preview_name) as preview:
                    assert preview.size == (2550, 3300)


def test_catalog_preserves_economics_and_maps_identities():
    maps = load_catalog("catalog/resources/grade-1/social-studies/geography-grade-1/maps-around-our-town.json")
    economics = load_catalog("catalog/resources/grade-1/social-studies/economics-grade-1/how-we-get-what-we-need-or-want.json")
    assert maps["ordering"]["catalog"] == 179
    assert maps["resourceType"] == "worksheet-pack"
    assert maps["routing"]["slug"] == "maps-around-our-town"
    assert len(maps["pages"]) == 5
    assert len(maps["textbook"]["pages"]) == 12
    assert maps["assets"]["answerKeyPdf"].endswith("parent-guide.pdf")
    assert economics["ordering"]["catalog"] == 178
    assert economics["routing"]["slug"] == "how-we-get-what-we-need-or-want"
    assert economics["resourceType"] == "worksheet-pack"
    assert len(economics["pages"]) == 5
    assert len(economics["textbook"]["pages"]) == 12
    assert economics["assets"]["answerKeyPdf"].endswith("parent-guide.pdf")


def test_generated_pages_use_textbook_reader_without_losing_practice():
    maps = (ROOT / "resources/maps-around-our-town/index.html").read_text(encoding="utf-8")
    economics = (ROOT / "resources/how-we-get-what-we-need-or-want/index.html").read_text(encoding="utf-8")
    assert maps.count('data-textbook-reader-page data-page-number=') == 12
    assert maps.count('class="resource-page-preview"') == 5
    assert "Download Complete Book (PDF)" in maps
    assert "Download Complete Pack" in maps
    assert "Download Parent Guide" in maps
    assert economics.count('data-textbook-reader-page data-page-number=') == 12
    assert economics.count('class="resource-page-preview"') == 5
    assert economics.index("Read the textbook") < economics.index("Worksheet pages")
    assert "Download Complete Book (PDF)" in economics
    assert "Download Complete Pack" in economics
    assert "Download Parent Guide" in economics
