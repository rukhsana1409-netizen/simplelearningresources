"""Generate lightweight WebP previews without changing approved PNG previews."""

from __future__ import annotations

import argparse
import json
from pathlib import Path

from PIL import Image

from catalog_lib import REPOSITORY_ROOT


WEB_PREVIEW_SIZE = (612, 792)
WEB_PREVIEW_QUALITY = 84


def generate(resource_id: str) -> list[Path]:
    matches = []
    for path in (REPOSITORY_ROOT / "catalog" / "resources").rglob("*.json"):
        resource = json.loads(path.read_text(encoding="utf-8"))
        if resource.get("id") == resource_id:
            matches.append(resource)
    if len(matches) != 1:
        raise ValueError(f"Expected one catalog resource for {resource_id}, found {len(matches)}")

    resource = matches[0]
    web_preview = resource["assets"].get("webPreview")
    if web_preview is None:
        raise ValueError(f"Resource does not declare assets.webPreview: {resource_id}")
    if (web_preview["width"], web_preview["height"]) != WEB_PREVIEW_SIZE:
        raise ValueError(f"Unsupported WebP dimensions for {resource_id}")
    if web_preview["quality"] != WEB_PREVIEW_QUALITY:
        raise ValueError(f"Unsupported WebP quality for {resource_id}")

    source_directory = REPOSITORY_ROOT / resource["assets"]["previewDirectory"]
    destination_directory = REPOSITORY_ROOT / web_preview["directory"]
    destination_directory.mkdir(parents=True, exist_ok=True)
    generated = []
    for page_number in range(1, len(resource["pages"]) + 1):
        source = source_directory / f"page-{page_number:02d}.png"
        destination = destination_directory / f"page-{page_number:02d}.webp"
        with Image.open(source) as image:
            if image.size != (1224, 1584):
                raise ValueError(f"Approved preview has unexpected dimensions: {source} is {image.size}")
            resized = image.convert("RGB").resize(WEB_PREVIEW_SIZE, Image.Resampling.LANCZOS)
            resized.save(destination, "WEBP", quality=WEB_PREVIEW_QUALITY, method=6)
        generated.append(destination)
    return generated


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("resource_id")
    args = parser.parse_args()
    generated = generate(args.resource_id)
    print(f"GENERATED web previews resource={args.resource_id} files={len(generated)}")


if __name__ == "__main__":
    main()
