"""Generate and validate Discoverability Phase 2 shadow resource pages."""

from __future__ import annotations

import hashlib
import json
import shutil
from html import escape
from pathlib import Path
from typing import Any
from urllib.parse import quote

from catalog_lib import (
    REPOSITORY_ROOT,
    load_resources,
    load_site,
    load_taxonomy,
    taxonomy_indexes,
    validate_catalog,
)
from resource_discoverability import (
    default_preview_alt,
    default_social_image,
    effective_language,
    effective_resource_type,
    is_public_page_eligible,
    page_label,
    related_resource_ids,
    resource_page_href,
)


SHADOW_ROOT = REPOSITORY_ROOT / "tmp" / "resource-pages-shadow"
TEMPLATE_ROOT = REPOSITORY_ROOT / "site-tools" / "templates"
DOWNLOAD_ANALYTICS_TEMPLATE = TEMPLATE_ROOT / "download-analytics.js"
GENERATOR_VERSION = 1
RELATED_RESOURCE_LIMIT = 4
CLOUDFLARE_BEACON_TAG = (
    '<script type="module" src="https://static.cloudflareinsights.com/beacon.min.js" '
    'data-cf-beacon=\'{"token":"a6fe9e891acb4cffadbe27263f7ec4bd"}\'></script>'
)


def download_analytics_version(path: Path = DOWNLOAD_ANALYTICS_TEMPLATE) -> str:
    """Return a stable cache key derived from the deployed analytics client."""
    canonical = path.read_text(encoding="utf-8").encode("utf-8")
    return hashlib.sha256(canonical).hexdigest()[:12]


class StaticPageValidationError(ValueError):
    """Raised when generated shadow pages do not match the authoritative catalog."""


def _write_json(path: Path, value: Any) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(value, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


def _absolute_url(origin: str, path: str) -> str:
    return f"{origin.rstrip('/')}/{path.lstrip('/')}"


def clean_resource_path(resource: dict[str, Any]) -> str:
    return resource_page_href(resource)


def clean_resource_url(resource: dict[str, Any], site: dict[str, Any]) -> str:
    return _absolute_url(site["canonicalOrigin"], clean_resource_path(resource))


def _topic_href(resource: dict[str, Any], indexes: dict[str, Any]) -> str:
    taxonomy = resource["taxonomy"]
    grade = indexes["grades"][taxonomy["grade"]]["label"]
    subject = indexes["subjects"][taxonomy["subject"]]["label"]
    topic = indexes["topics"][(taxonomy["grade"], taxonomy["subject"], taxonomy["topic"])]["label"]
    return "topic.html?grade={}&subject={}&topic={}".format(
        quote(grade, safe=""), quote(subject, safe=""), quote(topic, safe="")
    )


def _labels(resource: dict[str, Any], indexes: dict[str, Any]) -> dict[str, Any]:
    taxonomy = resource["taxonomy"]
    return {
        "grade": indexes["grades"][taxonomy["grade"]]["label"],
        "subject": indexes["subjects"][taxonomy["subject"]]["label"],
        "topic": indexes["topics"][(taxonomy["grade"], taxonomy["subject"], taxonomy["topic"])]["label"],
        "skills": [
            indexes["skills"][(taxonomy["grade"], taxonomy["subject"], taxonomy["topic"], skill)]["label"]
            for skill in taxonomy["skills"]
        ],
    }


def _json_script(value: Any) -> str:
    return json.dumps(value, ensure_ascii=False, separators=(",", ":")).replace("<", "\\u003c")


def structured_data(
    resource: dict[str, Any],
    site: dict[str, Any],
    labels: dict[str, Any],
    indexes: dict[str, Any],
) -> dict[str, Any]:
    canonical = clean_resource_url(resource, site)
    social_image = _absolute_url(site["assetOrigin"], default_social_image(resource))
    breadcrumb_items = [
        ("Home", _absolute_url(site["canonicalOrigin"], "")),
        (labels["grade"], _absolute_url(site["canonicalOrigin"], site["compatibility"]["directory"]["gradePaths"][resource["taxonomy"]["grade"]])),
        (labels["subject"], _absolute_url(site["canonicalOrigin"], site["compatibility"]["directory"]["subjectPaths"][resource["taxonomy"]["subject"]])),
        (labels["topic"], _absolute_url(site["canonicalOrigin"], _topic_href(resource, indexes))),
        (resource["title"], canonical),
    ]
    return {
        "@context": "https://schema.org",
        "@graph": [
            {
                "@type": "WebPage",
                "@id": f"{canonical}#webpage",
                "url": canonical,
                "name": resource["seo"]["title"],
                "description": resource["seo"]["description"],
                "inLanguage": effective_language(resource),
                "datePublished": resource["publication"]["publishedAt"],
                "dateModified": resource["publication"]["updatedAt"],
                "breadcrumb": {"@id": f"{canonical}#breadcrumb"},
                "mainEntity": {"@id": f"{canonical}#resource"},
            },
            {
                "@type": "LearningResource",
                "@id": f"{canonical}#resource",
                "url": canonical,
                "name": resource["title"],
                "description": resource["description"],
                "inLanguage": effective_language(resource),
                "educationalLevel": labels["grade"],
                "learningResourceType": effective_resource_type(resource),
                "about": [labels["topic"], *labels["skills"]],
                "image": social_image,
                "datePublished": resource["publication"]["publishedAt"],
                "dateModified": resource["publication"]["updatedAt"],
            },
            {
                "@type": "BreadcrumbList",
                "@id": f"{canonical}#breadcrumb",
                "itemListElement": [
                    {
                        "@type": "ListItem",
                        "position": position,
                        "name": name,
                        "item": url,
                    }
                    for position, (name, url) in enumerate(breadcrumb_items, start=1)
                ],
            },
        ],
    }


def render_page(
    resource: dict[str, Any],
    resources: list[dict[str, Any]],
    site: dict[str, Any],
    taxonomy: dict[str, list[dict[str, Any]]],
    review_config: dict[str, str] | None = None,
) -> tuple[str, list[str]]:
    indexes = taxonomy_indexes(taxonomy)
    labels = _labels(resource, indexes)
    canonical = clean_resource_url(resource, site)
    asset_origin = site["assetOrigin"]
    social_image = _absolute_url(asset_origin, default_social_image(resource))
    related_ids = related_resource_ids(resource, resources, RELATED_RESOURCE_LIMIT)
    by_id = {item["id"]: item for item in resources}
    related = [by_id[resource_id] for resource_id in related_ids]
    page_count = len(resource["pages"])
    resource_type = effective_resource_type(resource)
    is_textbook = resource_type == "mini-textbook"
    companion_textbook = resource.get("textbook")
    has_companion_textbook = companion_textbook is not None
    resource_type_label = (
        "Science mini-textbook" if resource["taxonomy"]["subject"] == "science-discovery" else f"{labels['subject']} mini-textbook"
        if is_textbook
        else "Textbook and worksheet pack"
        if has_companion_textbook
        else "Worksheet"
        if resource_type == "worksheet"
        else "Worksheet pack"
    )
    resource_type_detail = (
        f'\n            <dt>Type</dt><dd>{escape(resource_type_label)}</dd>'
        if is_textbook or has_companion_textbook
        else ""
    )
    context_topic_tags = (
        f'<li>{escape(resource_type_label)}</li>\n          <li>{escape(labels["topic"])}</li>'
        if is_textbook
        else f'<li>{escape(labels["topic"])}</li>'
    )
    complete_download_label = (
        "Download Complete Book (PDF)"
        if is_textbook
        else "Download Worksheet"
        if page_count == 1
        else "Download Complete Pack"
    )
    pages_heading = "Read the book" if is_textbook else "Worksheet pages"
    page_gallery_label = "Interactive book reader" if is_textbook else "Worksheet page previews"
    bundle_url = _absolute_url(asset_origin, resource["assets"]["bundlePdf"])
    answer_key_action = ""
    if resource["assets"].get("answerKeyPdf"):
        answer_key_url = _absolute_url(asset_origin, resource["assets"]["answerKeyPdf"])
        supplemental_label = "Parent Guide" if "parent-guide" in resource["assets"]["answerKeyPdf"] else "Answer Key"
        answer_key_action = f'\n        <a class="answer-key-download" href="{escape(answer_key_url, quote=True)}?download=1" download>Download {supplemental_label}</a>'
    grade_href = site["compatibility"]["directory"]["gradePaths"][resource["taxonomy"]["grade"]]
    subject_href = site["compatibility"]["directory"]["subjectPaths"][resource["taxonomy"]["subject"]]
    topic_href = _topic_href(resource, indexes)

    preview_cards = []
    textbook_pages = []
    for index in range(page_count):
        number = index + 1
        label = page_label(resource, index)
        alt = default_preview_alt(resource, index)
        preview_url = _absolute_url(asset_origin, f"{resource['assets']['previewDirectory']}/page-{number:02d}.png")
        web_preview = resource["assets"].get("webPreview")
        web_preview_url = (
            _absolute_url(asset_origin, f"{web_preview['directory']}/page-{number:02d}.webp")
            if web_preview else None
        )
        picture_open = (
            f'<picture><source type="image/webp" srcset="{escape(web_preview_url, quote=True)}">'
            if web_preview_url else ""
        )
        picture_close = "</picture>" if web_preview_url else ""
        pdf_url = _absolute_url(asset_origin, f"{resource['assets']['pagePdfDirectory']}/page-{number:02d}.pdf")
        loading = "eager" if index == 0 else "lazy"
        if is_textbook:
            hidden = "" if index == 0 else " hidden"
            textbook_pages.append(f"""          <figure class="textbook-reader-page" data-textbook-reader-page data-page-number="{number}"{hidden}>
            <img src="{escape(preview_url, quote=True)}" alt="{escape(alt, quote=True)}" width="{resource['assets']['preview']['width']}" height="{resource['assets']['preview']['height']}" loading="{loading}" decoding="async">
            <figcaption>{escape(label)}</figcaption>
          </figure>""")
            continue
        preview_cards.append(f"""        <article class="resource-page-preview">
        <h3>{escape(label)}</h3>
        <a class="resource-preview-link" href="{escape(pdf_url, quote=True)}" aria-label="Open {escape(label, quote=True)} PDF">
          {picture_open}<img src="{escape(preview_url, quote=True)}" alt="{escape(alt, quote=True)}" width="{resource['assets']['preview']['width']}" height="{resource['assets']['preview']['height']}" loading="{loading}" decoding="async">{picture_close}
        </a>
        <div class="page-actions">
          <a class="page-download" href="{escape(pdf_url, quote=True)}?download=1" download>Download {escape(label)}</a>
          <a class="page-print" href="{escape(pdf_url, quote=True)}" target="_blank" rel="noopener">Print Worksheet</a>
        </div>
      </article>""")

    companion_textbook_pages = []
    if companion_textbook:
        companion_assets = companion_textbook["assets"]
        for index, page in enumerate(companion_textbook["pages"]):
            number = index + 1
            label = page.get("label", f"Page {number}")
            alt = page.get("previewAlt", f"{resource['title']} textbook page {number}: {label}")
            preview_url = _absolute_url(
                asset_origin,
                f"{companion_assets['previewDirectory']}/page-{number:02d}.png",
            )
            hidden = "" if index == 0 else " hidden"
            loading = "eager" if index == 0 else "lazy"
            companion_textbook_pages.append(f"""          <figure class="textbook-reader-page" data-textbook-reader-page data-page-number="{number}"{hidden}>
            <img src="{escape(preview_url, quote=True)}" alt="{escape(alt, quote=True)}" width="{companion_assets['preview']['width']}" height="{companion_assets['preview']['height']}" loading="{loading}" decoding="async">
            <figcaption>{escape(label)}</figcaption>
          </figure>""")

    learning_items = "\n".join(f"          <li>{escape(item)}</li>" for item in resource["learningFocus"])
    guidance = ""
    if resource.get("adultGuidance"):
        guidance = f"""
      <section class="resource-support-card" aria-labelledby="adult-guidance-heading">
        <h2 id="adult-guidance-heading">For adults</h2>
        <p>{escape(resource['adultGuidance'])}</p>
      </section>"""
    related_markup = ""
    if related:
        related_items = "\n".join(
            f'        <li><a href="/{clean_resource_path(item)}"><strong>{escape(item["title"])}</strong><span>{escape(item["description"])}</span></a></li>'
            for item in related
        )
        related_markup = f"""
    <section class="resource-related-section" aria-labelledby="related-heading">
      <h2 id="related-heading">Related resources</h2>
      <ul class="resource-related-list">
{related_items}
      </ul>
    </section>"""

    page_gallery_class = "page-preview-gallery page-preview-gallery--large" if page_count > 8 else "page-preview-gallery"
    preview_intro = (
        "Use Previous and Next, the arrow keys, or swipe to read each page."
        if is_textbook
        else
        f"Browse all {page_count} pages. Preview or download each activity separately."
        if page_count > 8
        else f"Preview and download each of the {page_count} worksheet pages."
        if page_count > 1
        else "Preview the worksheet before downloading."
    )

    if is_textbook:
        practice_resource = next(
            (item for item in related if effective_resource_type(item) != "mini-textbook"),
            None,
        )
        practice_action = (
            f'\n            <a class="textbook-practice-action" href="/{clean_resource_path(practice_resource)}">Open Practice Worksheets</a>'
            if practice_resource
            else ""
        )
        hero_markup = f"""        <div class="textbook-hero-cover">
          <img src="{escape(social_image, quote=True)}" alt="Cover of {escape(resource['title'], quote=True)}" width="{resource['assets']['preview']['width']}" height="{resource['assets']['preview']['height']}" loading="eager" decoding="async">
        </div>
        <div class="textbook-hero-content">
          <p class="eyebrow">{escape(labels['grade'])} &bull; {escape(labels['subject'])}</p>
          <h1>{escape(resource['title'])}</h1>__REVIEW_TITLE__
          <p class="resource-page-summary">{escape(resource['description'])}</p>
          <ul class="resource-context-tags" aria-label="Resource details">
            {context_topic_tags}
            <li>{escape(', '.join(labels['skills']))}</li>
            <li>{page_count} pages</li>
          </ul>
          <div class="textbook-hero-actions">
            <a class="resource-primary-action" href="{escape(bundle_url, quote=True)}?download=1" download>{complete_download_label}</a>{practice_action}
          </div>
        </div>"""
        preview_markup = f"""      <section class="resource-preview-section resource-preview-section--textbook" aria-labelledby="pages-heading">
        <div class="resource-section-heading">
          <h2 id="pages-heading">{pages_heading}</h2>
          <p>{preview_intro}</p>
        </div>
        <div class="textbook-reader" data-textbook-reader tabindex="0" aria-label="{page_gallery_label}">
          <div class="textbook-reader-stage">
{chr(10).join(textbook_pages)}
          </div>
          <div class="textbook-reader-controls">
            <button type="button" data-textbook-reader-previous disabled aria-label="Previous book page">&#8592; Previous</button>
            <p data-textbook-reader-counter aria-live="polite">Page 1 of {page_count}</p>
            <button type="button" data-textbook-reader-next aria-label="Next book page">Next &#8594;</button>
          </div>
        </div>
      </section>"""
        hero_class = "resource-page-hero resource-page-hero--textbook"
    else:
        companion_action = ""
        companion_preview = ""
        if companion_textbook:
            companion_assets = companion_textbook["assets"]
            companion_count = len(companion_textbook["pages"])
            companion_bundle_url = _absolute_url(asset_origin, companion_assets["bundlePdf"])
            companion_action = f"""
        <div class="textbook-hero-actions">
          <a class="resource-primary-action" href="{escape(companion_bundle_url, quote=True)}?download=1" download>Download Complete Book (PDF)</a>
          <a class="textbook-practice-action" href="#worksheet-pages">Go to Practice Worksheets</a>
        </div>"""
            companion_preview = f"""      <section class="resource-preview-section resource-preview-section--textbook" aria-labelledby="textbook-pages-heading">
        <div class="resource-section-heading">
          <h2 id="textbook-pages-heading">Read the textbook</h2>
          <p>Use Previous and Next, the arrow keys, or swipe to read each page.</p>
        </div>
        <div class="textbook-reader" data-textbook-reader tabindex="0" aria-label="Interactive book reader">
          <div class="textbook-reader-stage">
{chr(10).join(companion_textbook_pages)}
          </div>
          <div class="textbook-reader-controls">
            <button type="button" data-textbook-reader-previous disabled aria-label="Previous book page">&#8592; Previous</button>
            <p data-textbook-reader-counter aria-live="polite">Page 1 of {companion_count}</p>
            <button type="button" data-textbook-reader-next aria-label="Next book page">Next &#8594;</button>
          </div>
        </div>
      </section>"""
        hero_markup = f"""        <p class="eyebrow">{escape(labels['grade'])} &bull; {escape(labels['subject'])}</p>
        <h1>{escape(resource['title'])}</h1>__REVIEW_TITLE__
        <p class="resource-page-summary">{escape(resource['description'])}</p>
        <ul class="resource-context-tags" aria-label="Resource details">
          {context_topic_tags}
          <li>{escape(', '.join(labels['skills']))}</li>
          <li>{page_count} {"page" if page_count == 1 else "pages"}</li>
        </ul>
{companion_action if companion_textbook else f'        <a class="resource-primary-action" href="{escape(bundle_url, quote=True)}?download=1" download>{complete_download_label}</a>{answer_key_action}'}"""
        practice_actions = ""
        worksheet_section_id = ""
        if companion_textbook:
            worksheet_section_id = ' id="worksheet-pages"'
            practice_actions = f"""        <div class="textbook-hero-actions">
          <a class="resource-primary-action" href="{escape(bundle_url, quote=True)}?download=1" download>{complete_download_label}</a>{answer_key_action}
        </div>
"""
        preview_markup = f"""{companion_preview}      <section class="resource-preview-section"{worksheet_section_id} aria-labelledby="pages-heading">
        <div class="resource-section-heading">
          <h2 id="pages-heading">{pages_heading}</h2>
          <p>{preview_intro}</p>
        </div>
{practice_actions}        <div class="{page_gallery_class}" aria-label="{page_gallery_label}">
{chr(10).join(preview_cards)}
        </div>
      </section>"""
        hero_class = "resource-page-hero"

    review_script = ""
    review_markup = ""
    review_title_markup = ""
    if review_config:
        review_script = '  <script src="../../resource-reviews.js" defer></script>\n'
        review_title_markup = (
            '\n        <p class="resource-title-rating-summary" id="resource-title-rating-summary" '
            'data-review-title-summary hidden></p>'
        )
        review_markup = f"""
      <section class="resource-reviews" aria-labelledby="resource-reviews-heading"
        data-review-resource-id="{escape(resource['id'], quote=True)}"
        data-review-api-origin="{escape(review_config['apiOrigin'], quote=True)}"
        data-review-title-summary-id="resource-title-rating-summary"
        data-turnstile-sitekey="{escape(review_config['turnstileSiteKey'], quote=True)}">
        <div class="resource-section-heading">
          <h2 id="resource-reviews-heading">Ratings &amp; reviews</h2>
          <p>Feedback from parents, teachers, and caregivers.</p>
        </div>
        <div class="review-approved-summary" data-review-summary hidden></div>
        <div class="review-list" data-review-list hidden></div>
        <form class="review-form" data-review-form novalidate>
          <h3>Rate this {"mini-textbook" if is_textbook else "resource" if has_companion_textbook else "worksheet pack"}</h3>
          <p class="review-form-intro">Your rating will be reviewed before it appears publicly.</p>
          <fieldset class="review-stars">
            <legend>Your rating <span aria-hidden="true">*</span></legend>
            <div class="review-star-options">
              {''.join(f'<label><input type="radio" name="rating" value="{rating}" required><span aria-hidden="true">★</span><span class="sr-only">{rating} star{"s" if rating != 1 else ""}</span></label>' for rating in range(1, 6))}
            </div>
          </fieldset>
          <div class="review-form-grid">
            <label>Name <span>(optional)</span><input type="text" name="name" maxlength="50" autocomplete="name"></label>
            <label class="review-comment-field">Comment <span>(optional)</span><textarea name="review" maxlength="500" rows="5" aria-describedby="review-character-count review-privacy-note"></textarea><span class="review-character-count" id="review-character-count" data-review-character-count>0 / 500</span></label>
          </div>
          <p class="review-privacy-note" id="review-privacy-note">For adults: use a first name or nickname only, and do not include personal information about a child.</p>
          <div class="review-turnstile" data-review-turnstile aria-label="Spam protection"></div>
          <button class="review-submit" type="submit">Submit</button>
        </form>
        <p class="review-form-status" data-review-form-status role="status" aria-live="polite"></p>
      </section>"""

    hero_markup = hero_markup.replace("__REVIEW_TITLE__", review_title_markup)
    structured = structured_data(resource, site, labels, indexes)
    body_class = (
        "static-resource-page static-resource-page--textbook"
        if is_textbook or has_companion_textbook
        else "static-resource-page"
    )
    html = f"""<!doctype html>
<html lang="{escape(effective_language(resource), quote=True)}">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <meta name="google-adsense-account" content="ca-pub-7543692368591799">
  <script async src="https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client=ca-pub-7543692368591799" crossorigin="anonymous"></script>
  <link rel="icon" href="/favicon.ico">
  <link rel="icon" type="image/png" sizes="16x16" href="/favicon-16x16.png">
  <link rel="icon" type="image/png" sizes="32x32" href="/favicon-32x32.png">
  <link rel="icon" type="image/png" sizes="192x192" href="/site-icon-192x192.png">
  <link rel="apple-touch-icon" sizes="180x180" href="/apple-touch-icon.png">
  <title>{escape(resource['seo']['title'])}</title>
  <meta name="description" content="{escape(resource['seo']['description'], quote=True)}">
  <link rel="canonical" href="{escape(canonical, quote=True)}">
  <meta property="og:type" content="website">
  <meta property="og:title" content="{escape(resource['seo']['title'], quote=True)}">
  <meta property="og:description" content="{escape(resource['seo']['description'], quote=True)}">
  <meta property="og:url" content="{escape(canonical, quote=True)}">
  <meta property="og:image" content="{escape(social_image, quote=True)}">
  <meta name="twitter:card" content="summary_large_image">
  <meta name="twitter:title" content="{escape(resource['seo']['title'], quote=True)}">
  <meta name="twitter:description" content="{escape(resource['seo']['description'], quote=True)}">
  <meta name="twitter:image" content="{escape(social_image, quote=True)}">
  <link rel="stylesheet" href="/style.css">
  <link rel="stylesheet" href="../../resource-pages.css">
  <script src="../../resource-pages.js" defer></script>
  <script src="../../download-analytics.js?v={download_analytics_version()}" defer></script>
{review_script}  <script type="application/ld+json">{_json_script(structured)}</script>
</head>
<body class="{body_class}">
  <a class="resource-skip-link" href="#main-content">Skip to main content</a>
  <nav class="main-nav" aria-label="Primary navigation">
    <a class="logo" href="/index.html"><img class="logo-mark" src="/site-icon-source.png" alt="" width="34" height="34"><span>Learning Made Simple</span></a>
    <button class="mobile-menu-toggle" type="button" aria-label="Open navigation menu" aria-expanded="false"><span></span><span></span><span></span></button>
    <div class="nav-links">
      <a href="/index.html">Home</a>
      <div class="dropdown"><a href="/worksheets.html">Resources</a><div class="dropdown-menu"><a href="/worksheets.html">All Resources</a><a href="/math.html">Math</a><a href="/reading.html">Reading &amp; Language</a><a href="/communication.html">Communication &amp; Life Skills</a><a href="/science.html">Science &amp; Discovery</a><a href="/thinking-world.html">Thinking &amp; Our World</a><a href="/seasonal.html">Seasonal &amp; Holidays</a></div></div>
      <div class="dropdown"><a href="/preschool.html">By Grade</a><div class="dropdown-menu"><a href="/preschool.html">Preschool</a><a href="/kindergarten.html">Kindergarten</a><a href="/grade-1.html">Grade 1</a><a href="/grade-2.html">Grade 2</a></div></div>
      <a href="/about.html">About</a>
      <a href="/contact.html">Contact</a>
    </div>
  </nav>
  <main id="main-content" class="resource-page-main">
  <nav class="resource-breadcrumb" aria-label="Breadcrumb">
    <ol>
      <li><a href="/">Home</a></li>
      <li><a href="/{escape(grade_href, quote=True)}">{escape(labels['grade'])}</a></li>
      <li><a href="/{escape(subject_href, quote=True)}">{escape(labels['subject'])}</a></li>
      <li><a href="/{escape(topic_href, quote=True)}">{escape(labels['topic'])}</a></li>
      <li aria-current="page">{escape(resource['title'])}</li>
    </ol>
  </nav>
    <article>
      <header class="{hero_class}">
{hero_markup}
      </header>
{preview_markup}{review_markup}
      <div class="resource-support-grid">
        <section class="resource-support-card" aria-labelledby="learning-focus-heading">
          <h2 id="learning-focus-heading">Learning focus</h2>
          <ul>
{learning_items}
          </ul>
        </section>
        <section class="resource-support-card" aria-labelledby="resource-details-heading">
          <h2 id="resource-details-heading">Resource details</h2>
          <dl class="resource-details">
            <dt>Grade</dt><dd>{escape(labels['grade'])}</dd>
            <dt>Subject</dt><dd>{escape(labels['subject'])}</dd>
            <dt>Topic</dt><dd>{escape(labels['topic'])}</dd>{resource_type_detail}
            <dt>Skills</dt><dd>{escape(', '.join(labels['skills']))}</dd>
            <dt>Pages</dt><dd>{page_count}</dd>
          </dl>
        </section>{guidance}
      </div>{related_markup}
    </article>
  </main>
  <footer>
    <div class="footer-content">
      <div class="footer-brand"><h3>Learning Made Simple</h3><p>Simple resources. Meaningful learning.</p></div>
      <div class="footer-links">
        <div><h4>Explore</h4><a href="/index.html">Home</a><a href="/worksheets.html">All Resources</a><a href="/about.html">About</a><a href="/contact.html">Contact</a></div>
        <div><h4>Information</h4><a href="/privacy.html">Privacy Policy</a><a href="/terms.html">Terms of Use</a><a href="/disclaimer.html">Disclaimer</a></div>
      </div>
    </div>
    <div class="footer-bottom"><p>&copy; 2026 Learning Made Simple. All rights reserved.</p></div>
  </footer>
  <!-- Cloudflare Web Analytics -->
  {CLOUDFLARE_BEACON_TAG}
  <!-- End Cloudflare Web Analytics -->
</body>
</html>
"""
    return html, related_ids


def _safe_output_root(output_root: Path) -> Path:
    resolved = output_root.resolve()
    if resolved.name != "resource-pages-shadow":
        raise ValueError(f"Shadow output directory must be named resource-pages-shadow: {resolved}")
    return resolved


def generate(
    output_root: Path = SHADOW_ROOT,
    reviews_for_all_published: bool = False,
    review_api_origin: str = "",
    turnstile_site_key: str = "",
) -> dict[str, Any]:
    resolved_root = _safe_output_root(output_root)
    if resolved_root.exists():
        shutil.rmtree(resolved_root)
    resolved_root.mkdir(parents=True)
    supporting_files = []
    if reviews_for_all_published and (not review_api_origin or not turnstile_site_key):
        raise ValueError("Reviews require an API origin and Turnstile site key")
    supporting_names = ["resource-pages.css", "resource-pages.js", "download-analytics.js"]
    if reviews_for_all_published:
        supporting_names.append("resource-reviews.js")
    for filename in supporting_names:
        source = TEMPLATE_ROOT / filename
        if not source.is_file():
            raise FileNotFoundError(f"Static resource page template is missing: {source}")
        destination = resolved_root / filename
        destination.write_bytes(source.read_bytes())
        supporting_files.append(filename)
    site, taxonomy, resources = load_site(), load_taxonomy(), load_resources()
    counts = validate_catalog(site, taxonomy, resources)
    published = sorted(
        (resource for resource in resources if is_public_page_eligible(resource)),
        key=lambda resource: resource["ordering"]["catalog"],
    )
    published_ids = {resource["id"] for resource in published}
    review_resource_ids = published_ids if reviews_for_all_published else set()
    entries = []
    for resource in published:
        review_config = None
        if resource["id"] in review_resource_ids:
            review_config = {"apiOrigin": review_api_origin, "turnstileSiteKey": turnstile_site_key}
        html, related_ids = render_page(resource, resources, site, taxonomy, review_config)
        relative_path = Path("resources") / resource["routing"]["slug"] / "index.html"
        destination = resolved_root / relative_path
        destination.parent.mkdir(parents=True, exist_ok=True)
        destination.write_text(html, encoding="utf-8", newline="\n")
        entries.append({
            "resourceId": resource["id"],
            "slug": resource["routing"]["slug"],
            "cleanPath": relative_path.as_posix(),
            "canonicalUrl": clean_resource_url(resource, site),
            "relatedResourceIds": related_ids,
            "sha256": hashlib.sha256(html.encode("utf-8")).hexdigest(),
        })
    manifest = {
        "schemaVersion": 1,
        "generatorVersion": GENERATOR_VERSION,
        "cleanUrlPattern": "/resources/{slug}/",
        "publishedResourceCount": len(published),
        "retiredResourceCount": counts.get("retired", 0),
        "supportingFiles": supporting_files,
        "reviewResourceIds": sorted(review_resource_ids),
        "resources": entries,
    }
    _write_json(resolved_root / "manifest.json", manifest)
    review_ids = [
        "trace-numbers-1-20",
        "learn-my-letters-a-z",
        "phrases-i-can-use",
        "pre-writing-lines-strokes",
    ]
    by_id = {entry["resourceId"]: entry for entry in entries}
    _write_json(resolved_root / "review-report.json", {
        "schemaVersion": 1,
        "purpose": "Discoverability Phase 2 shadow review",
        "productionFilesChanged": False,
        "representativePages": [by_id[resource_id] for resource_id in review_ids],
    })
    return manifest


def _require(source: str, expected: str, resource_id: str, field: str) -> None:
    if expected not in source:
        raise StaticPageValidationError(f"{resource_id}: generated page is missing {field}")


def validate_output(output_root: Path = SHADOW_ROOT) -> dict[str, int]:
    resolved_root = _safe_output_root(output_root)
    site, taxonomy, resources = load_site(), load_taxonomy(), load_resources()
    validate_catalog(site, taxonomy, resources)
    indexes = taxonomy_indexes(taxonomy)
    published = sorted(
        (resource for resource in resources if is_public_page_eligible(resource)),
        key=lambda resource: resource["ordering"]["catalog"],
    )
    published_ids = {resource["id"] for resource in published}
    manifest = json.loads((resolved_root / "manifest.json").read_text(encoding="utf-8"))
    entries = manifest.get("resources")
    if not isinstance(entries, list) or len(entries) != len(published):
        raise StaticPageValidationError("Manifest resource count does not match published catalog")
    if manifest.get("publishedResourceCount") != len(published):
        raise StaticPageValidationError("Manifest published count is incorrect")
    review_resource_ids = manifest.get("reviewResourceIds", [])
    if not isinstance(review_resource_ids, list) or any(not isinstance(value, str) for value in review_resource_ids):
        raise StaticPageValidationError("Manifest review resource ids are invalid")
    if review_resource_ids and set(review_resource_ids) != published_ids:
        raise StaticPageValidationError("Manifest review resource ids do not match the published catalog")
    expected_supporting = ["resource-pages.css", "resource-pages.js", "download-analytics.js"]
    if review_resource_ids:
        expected_supporting.append("resource-reviews.js")
    if manifest.get("supportingFiles") != expected_supporting:
        raise StaticPageValidationError("Manifest supporting files are incorrect")
    for filename in manifest["supportingFiles"]:
        if not (resolved_root / filename).is_file():
            raise StaticPageValidationError(f"Shadow supporting file is missing: {filename}")
    clean_paths = [entry.get("cleanPath") for entry in entries]
    if len(clean_paths) != len(set(clean_paths)):
        raise StaticPageValidationError("Generated clean paths are not unique")
    if {entry.get("resourceId") for entry in entries} != published_ids:
        raise StaticPageValidationError("Manifest resource ids do not match published catalog")
    generated_pages = sorted((resolved_root / "resources").glob("*/index.html"))
    if len(generated_pages) != len(published):
        raise StaticPageValidationError("Generated page count does not match published catalog")

    by_id = {resource["id"]: resource for resource in resources}
    for entry in entries:
        resource = by_id[entry["resourceId"]]
        expected_clean_path = f"resources/{resource['routing']['slug']}/index.html"
        if entry.get("slug") != resource["routing"]["slug"] or entry.get("cleanPath") != expected_clean_path:
            raise StaticPageValidationError(
                f"{resource['id']}: manifest clean path does not match catalog routing"
            )
        path = resolved_root / entry["cleanPath"]
        source = path.read_text(encoding="utf-8")
        canonical = clean_resource_url(resource, site)
        labels = _labels(resource, indexes)
        if entry.get("canonicalUrl") != canonical:
            raise StaticPageValidationError(
                f"{resource['id']}: manifest canonical does not match catalog routing"
            )
        _require(source, f"<title>{escape(resource['seo']['title'])}</title>", resource["id"], "SEO title")
        _require(source, escape(resource["seo"]["description"], quote=True), resource["id"], "SEO description")
        _require(source, f'<link rel="canonical" href="{canonical}">', resource["id"], "canonical")
        _require(source, f'<meta property="og:url" content="{canonical}">', resource["id"], "Open Graph URL")
        _require(source, f'<meta property="og:title" content="{escape(resource["seo"]["title"], quote=True)}">', resource["id"], "Open Graph title")
        social_image = _absolute_url(site["assetOrigin"], default_social_image(resource))
        _require(source, f'<meta property="og:image" content="{social_image}">', resource["id"], "Open Graph image")
        _require(source, f"<h1>{escape(resource['title'])}</h1>", resource["id"], "H1")
        _require(source, escape(resource["description"]), resource["id"], "summary")
        for focus in resource["learningFocus"]:
            _require(source, escape(focus), resource["id"], "learning focus")
        for label in [labels["grade"], labels["subject"], labels["topic"], *labels["skills"]]:
            _require(source, escape(label), resource["id"], "taxonomy label")
        is_textbook = effective_resource_type(resource) == "mini-textbook"
        preview_class = 'class="textbook-reader-page"' if is_textbook else 'class="resource-page-preview"'
        if source.count(preview_class) != len(resource["pages"]):
            raise StaticPageValidationError(
                f"{resource['id']}: generated preview count does not match catalog pages"
            )
        for index in range(len(resource["pages"])):
            number = index + 1
            label = page_label(resource, index)
            alt = default_preview_alt(resource, index)
            preview_path = f"{resource['assets']['previewDirectory']}/page-{number:02d}.png"
            pdf_path = f"{resource['assets']['pagePdfDirectory']}/page-{number:02d}.pdf"
            _require(source, escape(label), resource["id"], f"page {number} label")
            _require(source, escape(alt, quote=True), resource["id"], f"page {number} alt text")
            _require(source, _absolute_url(site["assetOrigin"], preview_path), resource["id"], f"page {number} preview")
            if not is_textbook:
                _require(source, _absolute_url(site["assetOrigin"], pdf_path), resource["id"], f"page {number} download")
        _require(source, _absolute_url(site["assetOrigin"], resource["assets"]["bundlePdf"]), resource["id"], "bundle download")
        if resource["assets"].get("answerKeyPdf"):
            _require(
                source,
                _absolute_url(site["assetOrigin"], resource["assets"]["answerKeyPdf"]),
                resource["id"],
                "answer key download",
            )
        companion_textbook = resource.get("textbook")
        if companion_textbook:
            companion_assets = companion_textbook["assets"]
            if source.count('data-textbook-reader-page data-page-number=') != len(companion_textbook["pages"]):
                raise StaticPageValidationError(
                    f"{resource['id']}: generated textbook reader count does not match catalog"
                )
            _require(
                source,
                _absolute_url(site["assetOrigin"], companion_assets["bundlePdf"]),
                resource["id"],
                "companion textbook bundle",
            )
            for index in range(len(companion_textbook["pages"])):
                number = index + 1
                _require(
                    source,
                    _absolute_url(
                        site["assetOrigin"],
                        f"{companion_assets['previewDirectory']}/page-{number:02d}.png",
                    ),
                    resource["id"],
                    f"companion textbook page {number} preview",
                )
        structured = structured_data(resource, site, labels, indexes)
        _require(source, _json_script(structured), resource["id"], "structured data")
        expected_related = related_resource_ids(resource, resources, RELATED_RESOURCE_LIMIT)
        if entry.get("relatedResourceIds") != expected_related:
            raise StaticPageValidationError(
                f"{resource['id']}: related resources do not match catalog derivation"
            )
        if not set(entry["relatedResourceIds"]).issubset(published_ids):
            raise StaticPageValidationError(f"{resource['id']}: related resource is not published")
        expected_hash = hashlib.sha256(source.encode("utf-8")).hexdigest()
        if entry.get("sha256") != expected_hash:
            raise StaticPageValidationError(f"{resource['id']}: manifest hash does not match page")
        has_reviews = resource["id"] in review_resource_ids
        if has_reviews:
            _require(source, 'class="resource-reviews"', resource["id"], "review component")
            _require(source, f'data-review-resource-id="{resource["id"]}"', resource["id"], "review resource id")
            _require(source, '<script src="../../resource-reviews.js" defer></script>', resource["id"], "review script")
        elif 'class="resource-reviews"' in source or "resource-reviews.js" in source:
            raise StaticPageValidationError(f"{resource['id']}: review component was not explicitly enabled")

    retired_slugs = {
        resource["routing"]["slug"] for resource in resources if resource["status"] == "retired"
    }
    if any((resolved_root / "resources" / slug).exists() for slug in retired_slugs):
        raise StaticPageValidationError("A retired resource received a static page")
    return {
        "validatedPageCount": len(generated_pages),
        "publishedResourceCount": len(published),
        "retiredResourceCount": len(retired_slugs),
    }
