# Handoff: Grade 1 Science Light and Materials mini-textbook, approved

**Book:** Light and Materials
**Series:** Grade 1 Science Mini-Textbook Series, Book 2
**Strand:** Rochester Community Schools (RCS) Grade 1 Science, Waves: Light and Sound (light only; the "objects made with different materials in the path of a beam of light" idea plus shadow formation)
**Format:** US Letter portrait, the standard for the Science mini-textbook series
**Status:** APPROVED by her 2026-12-02 (all seven pages: content, typography, layout, illustrations, and diagrams approved, including the three revised pages). FINALIZED and LOCKED. No further changes.
**Branch:** `muse/grade1-handoff` (this commit). Codex handles the website integration and assigns the catalog number. Do NOT merge to main until she approves. No R2 upload by Muse; her local R2 upload is still needed before any merge to main.

## What this book is

A seven-page Grade 1 Science mini-textbook that teaches first, before any practice. The textbook teaches; separate worksheets develop and assess skills afterward. This is a Science mini-textbook, NOT a worksheet pack: there are no student activity pages, no questions, no quizzes, no tracing, no matching, and no separate answer key.

The book builds on Book 1, *Light and Its Sources*: it does NOT re-teach light, energy, light source, natural, human-made, or reflection. It adds what happens when light reaches an object: transparent, translucent, and opaque materials, and how shadows form. The Sun reappears as a familiar light source, not as a re-teach.

## The seven pages (as approved, text verbatim)

**Page 1. Cover.** Title "Light and Materials", subtitle "A Grade 1 Science Book", "Learning Made Simple", small Sun with rays shining through a window (two vertical arrows passing through a clear panel). No teaching text.

**Page 2. What Happens When Light Reaches an Object?** Vocabulary: material. Text: "A material is what something is made of. When light reaches an object, it can pass through the material, or it can be blocked. Some materials let most light pass through. Some materials let only some light pass through. Some materials block light completely." Illustration: a simple three-part diagram showing the three behaviors, using the same Sun, arrow, and panel style as Pages 3, 4, and 5. Top row "transparent": three straight arrows pass through a clear panel and continue straight. Middle row "translucent": three arrows enter a frosted panel and five arrows fan out in different directions. Bottom row "opaque": three arrows stop at a brown wooden block, with nothing on the other side.

**Page 3. Transparent Materials.** Vocabulary: transparent. Text: "A transparent material lets most light pass through it. We can see clearly through a transparent material. A window is made of clear glass. Clear glass is transparent. We can see the world outside through a window." Illustration: diagram, Sun on the left with three straight arrows passing through a clear window and continuing straight on the other side, labeled "light passes through".

**Page 4. Translucent Materials.** Vocabulary: translucent. Text: "A translucent material lets light pass through it, but the light spreads out in different directions. We can see light through a translucent material, but we cannot see clearly through it. Things look blurry behind a translucent material. Frosted glass is translucent. A thin curtain is translucent too." Illustration: diagram, Sun on the left with three parallel arrows entering a frosted panel, then five arrows fanning out in different directions on the other side, labeled "light spreads out".

**Page 5. Opaque Materials.** Vocabulary: opaque. Text: "An opaque material does not let light pass through it. We cannot see through an opaque material. Wood is opaque. A book is opaque too. Light cannot pass through a wall." Illustration: diagram, Sun on the left with three parallel arrows hitting a wooden block and stopping at its surface, with nothing on the other side, labeled "light is blocked".

**Page 6. How Do Shadows Form?** Vocabulary: shadow. Text: "When light hits an opaque object, the light is blocked. A dark shape forms behind the object. We call this dark shape a shadow. A shadow needs light and an opaque object. A tree makes a shadow on a sunny day." Illustration: labeled diagram, Sun on the left, two light arrows angling down-right and stopping at the tree's canopy, and a shadow on the ground to the right of the tree. The shadow starts at the trunk's base and extends right, away from the Sun, shaped like a stretched tree silhouette (a narrow trunk shadow widening into a rounded canopy shadow), not a detached oval. Labels: "light", "opaque object", "shadow".

**Page 7. Remember These Facts.** Vocabulary: review only, no new words. Five short fact lines: "A material is what something is made of." / "Transparent materials let most light pass through. We can see clearly through them." / "Translucent materials let light pass through, but the light spreads out in different directions. Things look blurry through them." / "Opaque materials do not let light pass through. We cannot see through them." / "A shadow is the dark shape that forms when an opaque object blocks light." Illustration: small Sun and a tree with a tree-shaped shadow on the ground, the shadow starting at the trunk's base and extending right.

Total new vocabulary for the book: material, transparent, translucent, opaque, shadow. New words appear in bold in the text and are defined in the sentence where they first appear. There is no separate vocabulary box. About 30 sentences total; no unnecessary repetition.

## Design and format

- US Letter portrait (612x792), white backgrounds, clear headings in deep navy (#1F3A5F), readable 18pt body text, comfortable spacing, minimal footer "Learning Made Simple | Light and Materials | Page X".
- One consistent illustration style throughout: navy 2pt outlines on every closed shape, tapered rays (wide at base, pointed at tip), flat palette (navy, gold #F4B63E, teal, warm neutrals). No cartoon faces, no decorative elements, no decorative backgrounds, no oversized picture panels.
- All illustrations are vector-drawn inside the builder; zero raster images in the bundle (`pdfimages -list` shows none). There are NO separate illustration asset files.
- No worksheet header, logo, or Name/Date fields. No em dash or en dash anywhere. The only question marks in the book are the two approved section headings ("What Happens When Light Reaches an Object?", "How Do Shadows Form?"); there is no question or activity content. No standards codes in the book.

## Revision history (locked with the approval)

1. **Plan approved (2026-12-02).** The seven-page plan was approved with scientific wording refinements: "most light" instead of "all light" for transparent materials (Pages 2 and 3); translucent materials let light pass through but the light spreads out in different directions, making things look blurry (Page 4, simple first-grade language); the Page 7 recap definitions match the corrected pages.
2. **First build (2026-12-02).** The complete seven-page book was presented for one visual review (bundle dc6ac022). Content, typography, layout, and overall design were approved, subject to three targeted illustration corrections. No text changed.
3. **Illustration revision (2026-12-02).** Page 2: the Sun and red ball illustration was replaced with a simple three-part diagram (transparent, translucent, opaque) reusing the Pages 3, 4, and 5 arrow-and-panel style, spacious and readable. Page 6: the shadow diagram was corrected so the shadow starts at the trunk's base and extends naturally away from the Sun, toward the right, resembling the tree's shape rather than a detached oval. Page 7: the same shadow correction was applied to the recap illustration. No text changed. The revised set (bundle 45ecb1ea, this handoff) was presented for final approval 2026-12-02.
4. **Approval (2026-12-02).** All seven pages approved, including the revised Pages 2, 6, and 7. FINALIZED and LOCKED.

## Files pushed (LOCKED: byte-identical to the approved finals)

| Repo path | SHA-256 | Bytes |
| --- | --- | --- |
| textbook-generator/build_light_and_materials.py | ecad7ff9278e6400a5a962e8fcc8d147894063891ab56ab4026b0f0f1de21a07 | 18703 |
| textbooks/grade-1/science/light-and-materials/light-and-materials.pdf | 45ecb1ea1b6fd9701b1f05c78608f1dfdd6d60add5e79772ce867cc49f994e65 | 12927 |
| textbooks/grade-1/science/light-and-materials/light-and-materials-p1-cover.pdf | ece84178d103d69392daba1b7e7862fe6d80bec3991c0a1f0a474197f13f0ca1 | 1863 |
| textbooks/grade-1/science/light-and-materials/light-and-materials-p2-what-happens-to-light.pdf | 5c99eb2f98bf75025174bbfd232d7167e764f1d16098a6fbfa33ef497917e309 | 2986 |
| textbooks/grade-1/science/light-and-materials/light-and-materials-p3-transparent-materials.pdf | 5cfb556ddc7a101e01dcc7b83dbd7c3eb629607a5bce2018747d727a47b7eb20 | 2073 |
| textbooks/grade-1/science/light-and-materials/light-and-materials-p4-translucent-materials.pdf | 6729542c80bb91b2d80c6c4051c6a70a4e9cb8464aa842b3d09194c1aef10b58 | 2353 |
| textbooks/grade-1/science/light-and-materials/light-and-materials-p5-opaque-materials.pdf | 33c7a4d572f52bcaa1ce4b3655f45e91816d2fb30784f369fa8b3ec348593297 | 2079 |
| textbooks/grade-1/science/light-and-materials/light-and-materials-p6-how-do-shadows-form.pdf | d8341a5a286ad3b6e40b503a138f660f69717855e4b54824984623911d551a67 | 2484 |
| textbooks/grade-1/science/light-and-materials/light-and-materials-p7-remember-these-facts.pdf | 0aad8e33fbf773aa7ee01add08f30dc67632d371ef5037f5319f98dd1cdc45a0 | 2406 |

## Preview PNGs (pushed with this handoff)

| Repo path | SHA-256 | Bytes |
| --- | --- | --- |
| textbooks/grade-1/science/light-and-materials/preview-1.png | 4869fbba48271bbd2183a2e46edb1d138957e6f70f840f2a7a43d2b3022b5c20 | 107387 |
| textbooks/grade-1/science/light-and-materials/preview-2.png | d0d32d629391c61b19f881a8fcd990c1cfc5a933fcc59005d0683485e976a983 | 232759 |
| textbooks/grade-1/science/light-and-materials/preview-3.png | 54711365cde1fa80557270e20cd2ff37a571c28f6b014b1fb028ae5cb07fea71 | 172742 |
| textbooks/grade-1/science/light-and-materials/preview-4.png | 4e7e9087288271f8833e21125a255d904b4c3005346d0274091acf19d2f5dfb6 | 213017 |
| textbooks/grade-1/science/light-and-materials/preview-5.png | fd2a8b39a40c50dc82e145c0b4adee53f4a1f106bfbc142c664555485bd074b2 | 169418 |
| textbooks/grade-1/science/light-and-materials/preview-6.png | c563438c10c55ba989af417acf17ef9d1f94ae1bd54d2fc7a28d68891f9dbab2 | 210691 |
| textbooks/grade-1/science/light-and-materials/preview-7.png | a30cf9035c72715dcc776460bacf89bf4a10369d5f26cb9b82160bec5ac0621b | 232860 |

This handoff doc itself is the 17th file in the push, at `tmp/handoffs/light-and-materials.md`.

Note on the bundle hash: the bundle PDF is built by reportlab, which embeds the build timestamp (CreationDate/ModDate) in its metadata, so its SHA-256 changes on every rebuild even though the text, layout, and illustrations are identical. The hash above (45ecb1ea) is the approved final; verify a rebuild by text extraction and pixel comparison, not by bundle hash. The seven per-page PDFs are byte-stable across rebuilds. This is the same behavior documented for the Book 1 bundle and the practice pack Parent Guide.

## Builder and rebuild

**Builder:** `textbook-generator/build_light_and_materials.py`. Self-contained; it draws the complete textbook layout and all illustrations with reportlab (no external image files, no worksheet header or logo). It reuses the Book 1 builder's cover, section-page, recap, and footer layout and its illustration style. The builder's `build()` carries the content assertions (every approved sentence verbatim, no em/en dash, Letter 612x792 on every page) and the per-page PDFs are split losslessly from the bundle with pypdf.

**Rebuild command** (from a repo checkout, repo-local venv has reportlab and pypdf):

```
cd textbook-generator && ../.venv/bin/python build_light_and_materials.py
```

This regenerates the 7-page bundle, the seven per-page PDFs (split losslessly from the bundle), and the seven preview PNGs at 300 dpi into the output directory. The approved finals above are the lock; do not re-render them for the website. Rebuilt per-page PDFs must match the hashes above byte-for-byte; the rebuilt bundle will differ in CreationDate only (see the note above).

## Illustrations

All illustrations are original vector drawings made for this book, in one consistent restrained educational style: navy 2pt outlines, tapered rays, flat palette, no cartoon faces, no decorative elements. The cover Sun with rays shining through a window; the Page 2 three-part diagram (transparent, translucent, opaque, each labeled); the Page 3 clear-window diagram (straight arrows, "light passes through"); the Page 4 frosted-panel diagram (arrows fanning out, "light spreads out"); the Page 5 wooden-block diagram (arrows stopped, "light is blocked"); the Page 6 shadow diagram (Sun, tree, tree-shaped shadow, labels "light", "opaque object", "shadow"); and the Page 7 Sun and tree with a tree-shaped shadow. No illustration files exist outside the builder; the PDFs contain zero raster images.

## Verification (2026-12-02, final checks before the push)

- **Approved files unchanged:** every SHA-256 first-8 hash matches the approved list exactly (bundle 45ecb1ea; P1 ece84178; P2 5c99eb2f; P3 5cfb556d; P4 6729542c; P5 33c7a4d5; P6 d8341a5a; P7 0aad8e33; builder ecad7ff9; previews P1 4869fbba, P2 d0d32d62, P3 54711365, P4 4e7e9087, P5 fd2a8b39, P6 c563438c, P7 a30cf903).
- **Scientific accuracy:** all 29 approved sentences confirmed present verbatim by text extraction from the bundle, including the corrected wording: "most light" (Pages 2, 3, 7; "all light" appears nowhere), "the light spreads out in different directions" and "blurry" (Pages 4 and 7), "A shadow is the dark shape that forms when an opaque object blocks light" (Page 7). The three diagrams were verified by viewing: Page 3 shows straight arrows passing through clearly; Page 4 shows arrows fanning out in different directions after passing through; Page 5 shows arrows stopping at the surface with nothing on the other side. The Page 2 three-part diagram shows the same three behaviors, clearly different and labeled. The Page 6 and Page 7 shadows start at the trunk's base, extend right away from the Sun, and resemble the tree's shape (a narrow trunk shadow widening into a rounded canopy shadow), not a detached oval. The light arrows stop at the tree's canopy. No Book 1 re-teaching: "light source", "natural", "human-made", and "reflection" do not appear anywhere in the book.
- **Page order:** bundle runs P1 Cover, P2 What Happens When Light Reaches an Object?, P3 Transparent Materials, P4 Translucent Materials, P5 Opaque Materials, P6 How Do Shadows Form?, P7 Remember These Facts, confirmed by per-page heading extraction.
- **Page dimensions:** every PDF is US Letter 612x792 (pdfinfo: 7 pages in the bundle; 1 page in each per-page PDF).
- **PDF integrity:** pdfinfo runs clean, no errors; `pdfimages -list` shows zero raster images in the bundle; all text is vector.
- **Text readability:** all seven previews viewed at full size at 300 dpi: text legible at 18pt, headings clear, no overlaps, no clipped text, no cutoffs, labels clear, pages balanced with no large empty area and no crowding.
- **Per-page vs bundle:** every per-page PDF renders pixel-identical to its bundle page at 400 dpi (MD5: P1 800fd10e6db4078420c05dc8da83a5c0, P2 5abdd4002fd045ab4743aeef3a582a62, P3 525fe5cfc46d13fac41a7d0ffb3b10ae, P4 10a833c4c1de145b1fb76b3c3a19cb59, P5 990dfb85e4e314a84fe09ea6e5df0fb0, P6 8b2b631117ed126f12064890a2cd8a31, P7 8d7dd2e70220a4ebba351fe26ce3faf1).
- **Previews:** all seven previews are byte-identical to fresh 300 dpi renders of the approved final pages (pdftoppm -png -r 300).
- **No em dash or en dash** anywhere in the bundle. The only question marks are the two approved section headings.
- **Lock:** APPROVED and LOCKED 2026-12-02. Builder SHA-256 ecad7ff9278e6400a5a962e8fcc8d147894063891ab56ab4026b0f0f1de21a07. Bundle SHA-256 45ecb1ea1b6fd9701b1f05c78608f1dfdd6d60add5e79772ce867cc49f994e65.

## Codex integration notes

- Assign the catalog number. This is Book 2 of the Grade 1 Science Mini-Textbook Series; it follows Book 1, *Light and Its Sources*, and its practice worksheets. It is not part of the Grade 1 Reading and Language roadmap (which is complete) or the Grade 1 Math roadmap (which is complete and locked).
- Integrate as Grade 1, Science, slug `light-and-materials`, under `textbooks/grade-1/science/`. It is NOT a worksheet pack; do not file it under `worksheets/`.
- No printable answer key and no student activity pages exist for this book. Do not add any.
- US Letter is the standard format for the Science mini-textbook series; keep it.
- Her local R2 upload is still needed before any merge to main. Do NOT merge to main or deploy.
