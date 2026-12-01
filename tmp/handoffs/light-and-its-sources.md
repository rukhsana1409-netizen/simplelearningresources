# Handoff: Grade 1 Science Light and Its Sources mini-textbook, approved

**Book:** Light and Its Sources
**Series:** Grade 1 Science Mini-Textbook Series, Book 1
**Strand:** Rochester Community Schools (RCS) Grade 1 Science, Waves: Light and Sound (light only)
**Format:** US Letter portrait, the standard for the Science mini-textbook series
**Status:** APPROVED by her 2026-12-01 (all seven pages: educational content, layout, illustrations, and diagrams approved). FINALIZED and LOCKED. No further changes.
**Branch:** `muse/grade1-handoff` (this commit). Codex handles the website integration and assigns the catalog number. Do NOT merge to main until she approves. No R2 upload by Muse; her local R2 upload is still needed before any merge to main.

## What this book is

A seven-page Grade 1 Science mini-textbook that teaches first, before any practice. The textbook teaches; separate worksheets develop and assess skills afterward. This is a Science mini-textbook, NOT a worksheet pack: there are no student activity pages, no questions, no quizzes, no tracing, no matching, and no separate answer key. The matching Light and Its Sources practice worksheets will be planned separately and are NOT part of this handoff.

The book covers light only. Transparent, translucent, and opaque materials and shadows belong in a separate textbook, not this one.

## The seven pages (as approved, text verbatim)

**Page 1. Cover.** Title "Light and Its Sources", subtitle "A Grade 1 Science Book", "Learning Made Simple", small Sun with rays. No teaching text.

**Page 2. What Is Light?** Vocabulary: light, energy. Text: "Light is a form of energy. Energy can make things happen or change. Light helps us see the world around us. Without light, we cannot see." Illustration: small sunny scene (Sun shining over a tree and a house).

**Page 3. What Is a Light Source?** Vocabulary: light source. Text: "A light source is something that gives off its own light. The Sun is a light source. A lamp is a light source too. Light sources give us the light we need to see." Illustration: small lamp with straight rays coming out of it, labeled "light source".

**Page 4. Natural Light Sources.** Vocabulary: natural. Text: "Natural light sources come from nature. The Sun gives us light during the day. Stars make their own light, just like the Sun. Lightning is a bright flash of light in the sky. Fireflies are small insects that make their own light." Illustration: four small labeled pictures in a row (Sun, stars in a night sky, lightning from a cloud, firefly on a leaf).

**Page 5. Human-Made Light Sources.** Vocabulary: human-made. Text: "Some light sources are made by people. We call them human-made light sources. A lamp gives light inside a house. A flashlight gives light when we need it in the dark. Streetlights give light on roads at night." Illustration: three small labeled pictures in a row (lamp on a table, flashlight with its beam, streetlight on a road at night).

**Page 6. How Does Light Help Us See?** Vocabulary: reflection. Text: "Light travels from a light source. It reaches an object, such as a ball. Some light bounces off the object and reaches our eyes. This helps us see the object. When light bounces off a surface, we call it reflection." Illustration: simple labeled diagram, Sun to ball to eye, with correctly directed arrows. Arrow 1 points from the Sun to the ball (labeled "light travels"); arrow 2 points from the ball to the eye (labeled "light bounces off (reflects)"). Labels: "light source", "object (ball)", "eye".

**Page 7. Remember These Facts.** Vocabulary: review only, no new words. Five short fact lines: "Light is a kind of energy that helps us see." / "A light source gives off its own light." / "Some light sources are natural. Some are made by people." / "The Sun is a light source. The Moon is not." / "We see the Moon because sunlight bounces off it." Illustration: small Sun and Moon side by side, Sun labeled "makes its own light", Moon labeled "reflects sunlight".

Total new vocabulary for the book: light, energy, light source, natural, human-made, reflection. New words appear in bold in the text and are defined in the sentence where they first appear. There is no separate vocabulary box. About 30 sentences total; no unnecessary repetition.

## Design and format

- US Letter portrait (612x792), white backgrounds, clear headings in deep navy (#1F3A5F), readable 18pt body text, comfortable spacing, minimal footer "Learning Made Simple | Light and Its Sources | Page X".
- One consistent illustration style throughout: navy 2pt outlines on every closed shape, tapered rays (wide at base, pointed at tip), flat palette (navy, gold #F4B63E, teal, warm neutrals). No cartoon faces, no decorative elements, no decorative backgrounds, no oversized picture panels.
- All illustrations are vector-drawn inside the builder; zero raster images in the bundle (`pdfimages -list` shows none). There are NO separate illustration asset files.
- No worksheet header, logo, or Name/Date fields. No em dash or en dash anywhere. The only question marks in the book are the three approved section headings ("What Is Light?", "What Is a Light Source?", "How Does Light Help Us See?"); there is no question or activity content.

## Revision history (locked with the approval)

1. **First build (2026-12-01).** The complete seven-page content and layout plan was approved with two content refinements (Page 2 "form of energy" wording; Page 6 "Some light bounces off" and "reflection"). The first build was presented for one visual review 2026-12-01 (bundle 149d970f). Educational content approved.
2. **Design revision (2026-12-01).** The cover Sun, the Page 3 lamp, and the Page 4 firefly were redrawn; one consistent illustration style was applied throughout; page balance was improved and the empty band below the illustrations shrank from about 28% to roughly 11-14% of page height. No new illustrations were added and no text changed. The revised set (bundle df2dbf2c, this handoff) was presented for final visual review 2026-12-01.
3. **Format decision (2026-12-01).** US Letter is the standard format for the Science mini-textbook series. The half-letter mini-book format was evaluated and rejected for print usability and because the diagram and icon rows need the width.
4. **Approval (2026-12-01).** All seven pages approved. FINALIZED and LOCKED.

## Files pushed (LOCKED: byte-identical to the approved finals)

| Repo path | SHA-256 | Bytes |
| --- | --- | --- |
| textbook-generator/build_light_and_its_sources.py | 337b6f375d07fe9a11deef45cdabd5e5a67b5cfe8aa6e3cdb7951c7d5925f9b6 | 23508 |
| textbooks/grade-1/science/light-and-its-sources/light-and-its-sources.pdf | df2dbf2cb1251f8ab81eb017d261328ffe4e181eb097fb9a3528d5ad4724abc8 | 14035 |
| textbooks/grade-1/science/light-and-its-sources/light-and-its-sources-p1-cover.pdf | c9cbe3b39f6f93f26abf505e09cc6734792dd3d891d51a4f7e4c0d4b63c56e71 | 1760 |
| textbooks/grade-1/science/light-and-its-sources/light-and-its-sources-p2-what-is-light.pdf | e7adf8ae9dfd045a96e33505e9aafe6e6f4caf1c3a8b27f10eed2e99e944dfac | 2314 |
| textbooks/grade-1/science/light-and-its-sources/light-and-its-sources-p3-what-is-a-light-source.pdf | 386c95c269b24604c0a6008f00cdf84e681299d55ef95dc629c88faa79ac0989 | 2133 |
| textbooks/grade-1/science/light-and-its-sources/light-and-its-sources-p4-natural-light-sources.pdf | 76e55068a3f77b50419c4fef1d160cbe825d1957b99ca7f038fb729162b61e37 | 3544 |
| textbooks/grade-1/science/light-and-its-sources/light-and-its-sources-p5-human-made-light-sources.pdf | eaa7cc6af6a4fcef36a08bd0b12af16487eade1c051decde54ac09b3cd69313a | 2649 |
| textbooks/grade-1/science/light-and-its-sources/light-and-its-sources-p6-how-does-light-help-us-see.pdf | 8f52c54c67c80d2213871c862f3e710d0c46d4e43f91b625e7f6e7ff327a6c83 | 2646 |
| textbooks/grade-1/science/light-and-its-sources/light-and-its-sources-p7-remember-these-facts.pdf | 11cef2ceb25d6ba8db8889f9b735f6c7547f8d40dc5f097a4ab7900ca7628f37 | 2306 |

## Preview PNGs (pushed with this handoff)

| Repo path | SHA-256 | Bytes |
| --- | --- | --- |
| textbooks/grade-1/science/light-and-its-sources/preview-1.png | de5e38f48c71550ca23fe39212687013807c80077212fce2cb1e5312419a96c4 | 121231 |
| textbooks/grade-1/science/light-and-its-sources/preview-2.png | bfbb2c624c7f2ec5c54306c827393b31ebcdad199fbb52e3c2d65e82bb67cf90 | 157331 |
| textbooks/grade-1/science/light-and-its-sources/preview-3.png | 53dfe9fbbedf3a50f08064446b140bc7c0f016887a3bf304bf47a2f62cf2d3a1 | 166439 |
| textbooks/grade-1/science/light-and-its-sources/preview-4.png | 54ff10b5414715760f3e1838ef3697b60cf76f60cec8a76c16983a7772657449 | 213120 |
| textbooks/grade-1/science/light-and-its-sources/preview-5.png | 7eed050ebb4c7a574f176c0382acefe01c17ab0bdf7ea490c08fd3835603b70d | 182459 |
| textbooks/grade-1/science/light-and-its-sources/preview-6.png | 19775a1cdd19a2780be8a838fff19bdeb6ff0c293e81c0fa589b08e0e01030c0 | 224079 |
| textbooks/grade-1/science/light-and-its-sources/preview-7.png | e264763ab5a4df4c5e3a5fb35aa8c2f639d517bf08d1864d7dc724a6043ede9b | 193084 |

This handoff doc itself is the 17th file in the push, at `tmp/handoffs/light-and-its-sources.md`.

Note on the bundle hash: the bundle PDF is built by reportlab, which embeds the build timestamp (CreationDate/ModDate) in its metadata, so its SHA-256 changes on every rebuild even though the text, layout, and illustrations are identical. The hash above (df2dbf2c) is the approved final; verify a rebuild by text extraction and pixel comparison, not by bundle hash. The seven per-page PDFs are byte-stable across rebuilds (verified 2026-12-01: a fresh rebuild reproduced all seven per-page PDFs byte-for-byte). This is the same behavior documented for the Ask and Speak Up Parent Guide.

## Builder and rebuild

**Builder:** `textbook-generator/build_light_and_its_sources.py`. Self-contained; it draws the complete textbook layout and all illustrations with reportlab (no external image files, no worksheet header or logo). The layout in this builder is the reusable style for the Science mini-textbook series; future books should reuse its cover, section-page, recap, and footer layout. The builder's `build()` carries the content assertions (every approved sentence verbatim, no em/en dash, Letter 612x792 on every page) and the per-page PDFs are split losslessly from the bundle with pypdf.

**Rebuild command** (from a repo checkout, repo-local venv has reportlab and pypdf):

```
cd textbook-generator && ../.venv/bin/python build_light_and_its_sources.py
```

This regenerates the 7-page bundle, the seven per-page PDFs (split losslessly from the bundle), and the seven preview PNGs at 300 dpi into the output directory. The approved finals above are the lock; do not re-render them for the website. Rebuilt per-page PDFs must match the hashes above byte-for-byte; the rebuilt bundle will differ in CreationDate only (see the note above).

## Illustrations

All illustrations are original vector drawings made for this book, in one consistent restrained educational style: navy 2pt outlines, tapered rays, flat palette, no cartoon faces, no decorative elements. The cover Sun (12 tapered rays, navy outline, pale highlight), the Page 2 sunny scene (Sun, tree, house on a ground line), the Page 3 lamp (trapezoid shade, finial, visible bulb, glow, tapered rays, sturdy base), the Page 4 icons (Sun, stars in a night square, lightning from a cloud, firefly with body, wings, and glowing tail light on a leaf), the Page 5 icons (lamp on a table, flashlight with beam, streetlight with beam), the Page 6 diagram (Sun, ball, eye, correctly directed arrows), and the Page 7 Sun and Moon (Sun "makes its own light", Moon "reflects sunlight"). No illustration files exist outside the builder; the PDFs contain zero raster images.

## Verification (2026-12-01, final checks before the push)

- **Approved files unchanged:** every SHA-256 first-8 hash matches the approved list exactly (bundle df2dbf2c; P1 c9cbe3b3; P2 e7adf8ae; P3 386c95c2; P4 76e55068; P5 eaa7cc6a; P6 8f52c54c; P7 11cef2ce; builder 337b6f37).
- **Scientific accuracy:** all 28 approved sentences confirmed present verbatim by text extraction from the bundle, including the two revised pages (Page 2 "Light is a form of energy. Energy can make things happen or change." and Page 6 "Some light bounces off the object and reaches our eyes." and "we call it reflection"). The Page 6 diagram was verified by viewing: arrow 1 points Sun to ball ("light travels"), arrow 2 points ball to eye ("light bounces off (reflects)"), labels "light source", "object (ball)", and "eye" all present and matching the text. The Sun/Moon distinction is correct (the Sun makes its own light; the Moon reflects sunlight). Transparent, translucent, and opaque materials and shadows are correctly absent (separate textbook).
- **Page order:** bundle runs P1 Cover, P2 What Is Light?, P3 What Is a Light Source?, P4 Natural Light Sources, P5 Human-Made Light Sources, P6 How Does Light Help Us See?, P7 Remember These Facts, confirmed by per-page heading extraction.
- **Page dimensions:** every PDF is US Letter 612x792 (pdfinfo: 7 pages in the bundle).
- **PDF integrity:** pdfinfo runs clean, no errors; `pdfimages -list` shows zero raster images in the bundle; all text is vector.
- **Text readability:** all seven previews viewed at full size at 300 dpi: text legible at 18pt, headings clear, no overlaps, no clipped text, no cutoffs, labels clear (including the Page 6 and Page 7 Sun labels, 8-10pt clearances), pages balanced with no large empty area and no crowding.
- **Per-page vs bundle:** every per-page PDF renders pixel-identical to its bundle page at 400 dpi (all 7 matching md5s).
- **Previews:** all seven previews are the 300 dpi renders of the approved final pages.
- **Rebuild:** a fresh rebuild from the builder (2026-12-01) reproduced all seven per-page PDFs byte-for-byte; the rebuilt bundle differed only in CreationDate/ModDate, with identical text and pixel-identical pages at 400 dpi.
- **No em dash or en dash** anywhere in the bundle. The only question marks are the three approved section headings.
- **Lock:** APPROVED and LOCKED 2026-12-01. Builder SHA-256 337b6f375d07fe9a11deef45cdabd5e5a67b5cfe8aa6e3cdb7951c7d5925f9b6. Bundle SHA-256 df2dbf2cb1251f8ab81eb017d261328ffe4e181eb097fb9a3528d5ad4724abc8.

## Codex integration notes

- Assign the catalog number. This is Book 1 of the Grade 1 Science Mini-Textbook Series; it is not part of the Grade 1 Reading and Language roadmap (which is complete) or the Grade 1 Math roadmap (which is complete and locked).
- Integrate as Grade 1, Science, slug `light-and-its-sources`, under `textbooks/grade-1/science/`. It is NOT a worksheet pack; do not file it under `worksheets/`.
- No printable answer key and no student activity pages exist for this book. Do not add any.
- The matching Light and Its Sources practice worksheets will be planned separately; they are NOT part of this handoff and must not be created from this commit.
- US Letter is the standard format for the Science mini-textbook series; keep it.
- Her local R2 upload is still needed before any merge to main. Do NOT merge to main or deploy.
