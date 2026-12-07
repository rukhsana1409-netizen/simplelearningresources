# Handoff: Grade 1 Reading "How-To Books" v2 (R6 v2)

**Status: APPROVED, FINALIZED and LOCKED** by the user in her own words on 2026-12-07, after a complete visual review of all six pages.

- Slug: `how-to-books`
- Placement: Grade 1 Reading, Writing topic (How-To Books)
- Catalog: 142 (unchanged). This is a REVISION of a live pack, not a new resource. Codex does not assign a new catalog number.
- Resource: R6 How-To Books: Writing the Steps, now 6 student pages plus a 1-page Parent Guide (was 4 student pages, no Parent Guide PDF).
- Path: `worksheets/grade-1/reading/how-to-books/` (v2 files alongside the live v1 files, under v2 filenames; the v1 files are NOT overwritten and stay live until Codex integrates v2).
- Builder: `worksheet-generator/build_how_to_books_v2.py` (the v1 builder `build_how_to_books.py` is untouched).
- Codex integrates separately. NOT integrated, uploaded, or published. The user's local R2 upload is still needed before any merge to main. Do NOT merge this branch to main. Do NOT deploy the website.

## Approval path

- Grade 1 Literacy coverage audit (2026-12-05) found one genuine gap: informational writing, the "All About" fact piece (W2). R6 taught how-to writing only; a child who could write steps could not yet write facts about a topic.
- Revision plan presented 2026-12-05 (see `grade-1-literacy-revision-plan.md`, Fix 1). Approved 2026-12-05 with the plan as written.
- First v2 build presented 2026-12-05 for one visual review: two new pages appended after P4, plus a revised Parent Guide. Pages 1-4 byte-identical to v1.
- The user reviewed all six pages and approved Pages 1-4 unchanged, and asked for three small corrections to Pages 5-6:
  1. Change the main heading on Pages 5-6 from "How-To Books: Writing the Steps" to "All About Writing: Sharing Facts", so the informational-writing activity is clearly distinguished from how-to writing.
  2. On Page 6, provide sufficient handwriting space to complete the closing sentence beginning "My favorite fact is".
  3. Change the final checklist item to "Did I write a closing sentence?"
- Revised Pages 5 and 6 presented 2026-12-06 for final approval. The user approved all six pages in her own words on 2026-12-07, including the revised Pages 5 and 6, and directed finalization, locking, and handoff. No further design changes.

## What changed (v1 to v2)

- **Pages 1-4: unchanged.** "Pick Your How-To", "Order the Steps", "Write the Steps", "Close It and Check It". Byte-identical to the live v1 files (verified by git blob SHA against the branch).
- **New Page 5, "All About a Topic."** Header title "All About Writing: Sharing Facts", subtitle "All About a Topic". Direction: "Pick a topic. Write three true facts about it." A "My topic is:" line, then three numbered fact panels (Fact 1, Fact 2, Fact 3), each with two ruled lines. No step numbers, no time words, no order. The facts are independent, which is what makes this different from how-to writing.
- **New Page 6, "Draw It and Check It."** Header title "All About Writing: Sharing Facts", subtitle "Draw It and Check It". Direction: "Draw your topic. Then check your facts." A drawing box labeled "Draw your topic here." A closing line section, "My closing line:", with the starter "My favorite fact is" on the first row of a two-row handwriting guide (solid top, dashed midline, solid baseline, 36pt rows), so the child finishes the sentence on that line and has a full second row to continue. A CHECKLIST panel with three items: "Did I name my topic?", "Did I write three true facts?", "Did I write a closing sentence?" Closing line at the bottom: "You wrote a real All About page. Great work!"
- **Parent Guide (new as a PDF; v1 had none).** Built on the established guide pattern. Covers Pages 1-4 help (unchanged), a new "All About pages" section (Pages 5 and 6 help, with the checklist worded as "named the topic, wrote three true facts, wrote a closing sentence"), the "For adults" section (unchanged from v1), "What your child learns" (how-to vs All About, facts have no order), and Answers. Footer: "Grade 1 Reading: How-To Books. For parents, not for the child."
- **"For adults" website guidance: unchanged from v1.** No new wording was proposed for R6 v2.

## Format

Learning Made Simple worksheet header with the canonical logo (verbatim `generate_worksheet.py::draw_logo`), teal strip, divider, two-line title, dark subtitle, teal rule, Name/Date. US Letter portrait 612x792. Lightweight vector elements only; no image generation. Page 1 carries the four approved v1 choice-card pictures (JPEG only, unchanged from v1); Pages 2-6 have no raster images. No em dashes. No standards codes on student pages or the guide.

## Files (17)

All files at `worksheets/grade-1/reading/how-to-books/`, except the builder and this doc. The v2 bundle, page PDFs, previews, and Parent Guide sit alongside the live v1 files under v2 filenames and do not overwrite them.

| Remote path | SHA-256 (first 8) | Notes |
|---|---|---|
| `how-to-books-v2.pdf` | 7a913b45 | Bundle, 6 student pages |
| `how-to-books-v2/page-01.pdf` | a5ff7174 | P1, byte-identical to v1 |
| `how-to-books-v2/page-02.pdf` | 10dde3f4 | P2, byte-identical to v1 |
| `how-to-books-v2/page-03.pdf` | 2d3d7246 | P3, byte-identical to v1 |
| `how-to-books-v2/page-04.pdf` | 3f7bc1d9 | P4, byte-identical to v1 |
| `how-to-books-v2/page-05.pdf` | 09f12a4b | P5, new |
| `how-to-books-v2/page-06.pdf` | 12fbf8fd | P6, new (revised heading, handwriting guide, checklist) |
| `how-to-books-v2-parent-guide.pdf` | bfd58138 | Parent Guide, new as a PDF |
| `how-to-books-v2/preview-1.png` | 64630eed | 300 dpi |
| `how-to-books-v2/preview-2.png` | 36fd8be0 | 300 dpi |
| `how-to-books-v2/preview-3.png` | ef9e0eb6 | 300 dpi |
| `how-to-books-v2/preview-4.png` | d3868b48 | 300 dpi |
| `how-to-books-v2/preview-5.png` | 302666fc | 300 dpi (revised P5) |
| `how-to-books-v2/preview-6.png` | b738e1a9 | 300 dpi (revised P6) |
| `how-to-books-v2/preview-guide.png` | 3a0c3d69 | 300 dpi (revised guide) |
| `worksheet-generator/build_how_to_books_v2.py` | 932f5ed4 | v2 builder |
| `tmp/handoffs/how-to-books-v2.md` | (this doc) | Handoff doc |

Full SHA-256 hashes:

- Bundle: `7a913b457516b13a4cf36655391931c76ebb79812a035afd76862715e7d8a905`
- P1: `a5ff7174408891978423daa00b7ad29ccf357477dd43001131b5bf76fb600c8b`
- P2: `10dde3f4b075ba64806a71d88f2f24b443e73bfe4b26a26c9266cf0d27cffb78`
- P3: `2d3d7246eb6a6cd8e034f2d43618533c600fa02fd546f6a61e3b7458d0084cb0`
- P4: `3f7bc1d92ddafed4c1386391f4d8c501b0c95379b662e05c0af8fcefa0831dc3`
- P5: `09f12a4ba13de008c1edd96976af2b94bc840288e08549e7a69f2ff4d5337c8e`
- P6: `12fbf8fddc4adb00de46b19b53fea51f959f7e8ea61c8d4eaf610740c0f5855a`
- Parent Guide: `bfd58138ef49ff3e27d77758233fe53695ee90b69a15caeb057e8eafffde44f8`
- Preview 1: `64630eed83deffe5aedcb3913cab3589ba683ba90e6986d606c28d907b713e86`
- Preview 2: `36fd8be01c76ea207149192cf26c3f970b32a4e3e708edbb06c1b4be380dd349`
- Preview 3: `ef9e0eb6fac6236701ca328539dfdd818c88407453a5529f0786c0862381cac0`
- Preview 4: `d3868b485b26c10fdc3875ebc7e37b39141f9535b197d3261864d939d7beb850`
- Preview 5: `302666fc6aea60a4cd5d8da53f8426e2207d6c7ea719b0533684e07f7026e298`
- Preview 6: `b738e1a9d407e73d5932b830d8a37c00a002763c10fc6fee2b82f11892303bd2`
- Preview guide: `3a0c3d69c9068195865d27b1df9b54b81aeb748f165781824ae4082f430370c1`
- Builder: `932f5ed4af45fb404939ef72dccf944fb43072f03df58e157f335e086275a66b`

## Final quality checks (all passed before the push)

- Every page Letter 612x792 (bundle, all 6 per-page PDFs, Parent Guide).
- Every per-page PDF pixel-identical to its bundle page at 400 dpi (md5 match on all 6 pages).
- Pages 1-4 pixel-identical to the v1 bundle pages at 400 dpi, and byte-identical to the v1 files on the branch (git blob SHAs match the remote v1 blobs exactly).
- Every preview byte-identical to a fresh 300 dpi render (all 7 previews).
- No em dashes, no en dashes, no standards codes on student pages or the guide.
- Page 5 and Page 6 spot-checked at full size: heading reads exactly "All About Writing: Sharing Facts" on both; Page 6 closing sentence has the two-row handwriting guide with "My favorite fact is" on the first row's baseline; final checklist item reads exactly "Did I write a closing sentence?"; no overlaps, no overcrowding.
- Page 1's four JPEG choice-card pictures are the approved v1 illustrations, unchanged; Pages 2-6 contain no raster images; no WebP anywhere.
- One defect found and fixed during the revision (not in the final build): the first Page 6 rebuild placed a checklist box 6pt too high so its top edge crossed the "CHECKLIST" heading. It was moved down 8pt, rebuilt, and re-verified; the pushed Page 6 is the fixed version.

## Notes for Codex (integration)

- Catalog 142 stays. This replaces the live 4-page v1 bundle with the 6-page v2 bundle at integration; do not publish v2 until the R2 upload is done and the integration is verified.
- The live v1 files (`how-to-books.pdf`, `how-to-books/page-01.pdf` to `page-04.pdf`) stay live until v2 is integrated. After integration, the v1 files may be retired; keep the v2 builder for rebuilds.
- The Parent Guide PDF is new for this pack. Add it as the pack's guide asset; it is a separate asset, never bundled with the student pages.
- Thumbnails for Pages 5 and 6 do not exist yet (v1 thumbnails cover Pages 1-4 only). Generate them at integration from the v2 previews; do not use preview PNGs as thumbnails without the usual thumbnail step.
- The "For adults" website guidance is unchanged from v1; no update needed.
- The other three Literacy v2 revisions (R12 v2, R16 v2, R5 v2) are built and awaiting her visual review; they are separate handoffs and are NOT part of this commit.
