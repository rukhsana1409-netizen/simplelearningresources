# Handoff: Grade 1 Writing "Small Moments: My Narrative" v2 (R5 v2)

**Status: APPROVED, FINALIZED and LOCKED** by the user in her own words on 2026-12-07, after a complete visual review. She approved Page 5 as shown, including the new spelling-pattern checklist, and directed that the Parent Guide stay as resource-page notes (no standalone Parent Guide PDF), and that only the fully approved revisions be finalized and locked.

- Slug: `small-moments`
- Placement: Grade 1 Reading, Writing topic (Small Moments)
- Catalog: 137 (unchanged). This is a REVISION of a live pack, not a new resource. Codex does not assign a new catalog number.
- Resource: R5 Small Moments: My Narrative, still 5 student pages plus resource-page notes (v1 had 5 student pages plus a 1-page Parent Guide as resource-page notes).
- Path: `worksheets/grade-1/reading/small-moments/` (v2 files alongside the live v1 files, under v2 filenames; the v1 files are NOT overwritten and stay live until Codex integrates v2).
- Builder: `worksheet-generator/build_small_moments_v2.py` (the v1 builder `build_small_moments.py` is untouched).
- Codex integrates separately. NOT integrated, uploaded, or published. The user's local R2 upload is still needed before any merge to main. Do NOT merge this branch to main. Do NOT deploy the website.

## Approval path

- Grade 1 Literacy coverage audit (2026-12-05) found one genuine gap: spelling-pattern transfer (W.1.5). R5 is the most open-ended Grade 1 writing (a whole story the child planned, wrote, and revises), so it is the best place to prompt the child to check spelling against the patterns learned in R2 (digraphs), R3 (final-e and vowel teams), R11 (word endings), and R12 (tricky parts).
- Revision plan presented 2026-12-05 (see `grade-1-literacy-revision-plan.md`, Fix 5). The plan's proposed wording was "Did I spell my words the way I learned?" The user later gave her exact wording, which is what was built.
- First v2 build presented 2026-12-05 for one visual review: one revised page (Page 5), plus revised resource-page notes. Pages 1-4 byte-identical to v1.
- The user approved R5 v2 Page 5 as shown on 2026-12-07, including the new spelling-pattern checklist, and directed that the Parent Guide stay as resource-page notes with no standalone Parent Guide PDF.

## What changed (v1 to v2)

- **Pages 1-4: unchanged.** "Plan Your Small Moment", "Tell It in Order", "Add a Detail", "Write Your Story". Byte-identical to the live v1 files on this branch (verified by git blob SHA against the branch; see below).
- **Revised Page 5, "Make It Better."** The CHECKLIST panel has a fourth item, with the user's exact wording: "Check one word. Did you use a spelling pattern you know?" The checklist panel grew by one row (30pt) and the "Add one more detail" and "Revise your story" sections shifted down 30pt with identical spacing. All other text is unchanged, including the closing line "You wrote a real story. Great work!"
- **Resource-page notes (revised, NOT a PDF).** The v1 notes are unchanged except for the Page 5 section (the fourth checklist item and how to help the child check one word) and the header (final bundle hash and locked status). Per the user's instruction, the Parent Guide for this pack is kept as resource-page notes; there is no standalone Parent Guide PDF.
- **"For adults" website guidance: unchanged from v1.** No new wording was proposed for R5 v2.

## The Dec 5 bundle defect, and how it was fixed (read before rebuilding)

The first v2 bundle built on 2026-12-05 (SHA-256 `732b3136...`) was DEFECTIVE and was never pushed. Its Page 2 had FOUR steps (First, Next, **Then**, Last) and read "Read your **four** sentences", but the approved, locked, live v1 Page 2 has THREE steps (First, Next, Last) and reads "Read your **three** sentences" (approval record `tmp/reviews/small-moments/approval.json`, 2026-11-11, bundle SHA-256 `692ac56a...`, "frozen unchanged"). The user approved only the Page 5 checklist addition; pushing that bundle would have silently changed an approved page.

Root cause: the v2 builder copied Pages 1-4 from `~/workspace/your_files/small-moments/pages/`, the SUPERSEDED Nov 11 first build (15:27), instead of the approved build (`pages-v2/`, 15:35). Pages 1, 3, and 4 happen to render identically between the two builds, so only Page 2 differed. The Dec 5 previews for Pages 1-4 were also copied stale Nov 11 renders, not fresh.

Fix (2026-12-07, authorized by the user in her own words: "Yes, rebuild R5 v2 correctly and push it"):

1. The remote branch v1 per-page PDFs were downloaded from `muse/grade1-handoff` and verified against their git blob SHAs (P1 `10683549fe`, P2 `9c74930532`, P3 `1b58bed539`, P4 `51e7240265`). These byte-identical copies are the rebuild source.
2. The builder's v1 source directory was corrected from the superseded `pages/` to the approved source, with the defect and the blob SHAs recorded in a comment so the pack can be rebuilt later. The builder now also generates all previews fresh from the rebuilt bundle at 300 dpi (never copied from an old directory).
3. Page 5 was kept as approved. Note: the Dec 5 Page 5 file (`32f017ec...`) was re-rendered by the rebuild from the unchanged builder code (`f9be010e...`); the fresh 300 dpi preview is byte-identical to the Dec 5 preview (`f31bbf8e...`), proving the content is unchanged, and the PDF bytes differ only by the reportlab creation timestamp.
4. The notes-file header was corrected with the new bundle hash and locked status.
5. The full verification suite was re-run (see below) and passed before the push.

## Format

Learning Made Simple worksheet header with the canonical logo (verbatim `generate_worksheet.py::draw_logo`), teal strip, divider, two-line title, dark subtitle, teal rule, Name/Date. US Letter portrait 612x792. Page 1 carries the one approved v1 picture (the "spark" photo, JPEG, unchanged from v1); Pages 2-5 have no raster images. No em dashes. No standards codes on student pages (codes appear only in the notes file's internal "Standards (resource page only)" section, carried over unchanged from v1).

## Files (14)

All files at `worksheets/grade-1/reading/small-moments/`, except the builder and this doc. The v2 bundle, page PDFs, previews, and notes sit alongside the live v1 files under v2 filenames and do not overwrite them.

| Remote path | SHA-256 (first 8) | Notes |
|---|---|---|
| `small-moments-my-narrative-v2.pdf` | becf0b8f | Bundle, 5 student pages |
| `small-moments-v2/page-01.pdf` | 78957e5d | P1, byte-identical to v1 |
| `small-moments-v2/page-02.pdf` | 33c0da4b | P2, byte-identical to v1 |
| `small-moments-v2/page-03.pdf` | 9d994b8f | P3, byte-identical to v1 |
| `small-moments-v2/page-04.pdf` | a6bd6dfe | P4, byte-identical to v1 |
| `small-moments-v2/page-05.pdf` | f9be010e | P5, revised (fourth checklist item) |
| `small-moments-resource-page-notes-v2.md` | 6f1ba93f | Revised resource-page notes (no PDF) |
| `small-moments-v2/preview-1.png` | c1bac01e | 300 dpi, fresh render |
| `small-moments-v2/preview-2.png` | d1d5e24e | 300 dpi, fresh render |
| `small-moments-v2/preview-3.png` | 2998179e | 300 dpi, fresh render |
| `small-moments-v2/preview-4.png` | 856aa414 | 300 dpi, fresh render |
| `small-moments-v2/preview-5.png` | f31bbf8e | 300 dpi, fresh render |
| `worksheet-generator/build_small_moments_v2.py` | f0442773 | v2 builder (corrected source dir) |
| `tmp/handoffs/small-moments-v2.md` | (this doc) | Handoff doc |

Full SHA-256 hashes:

- Bundle: `becf0b8f5f52ea7d4c64ca90f9baee7c0da4ebda3918685266a04e8944e78a3a`
- P1: `78957e5d5fcde383e27f054809e33e5bae5625bd48318eeb69d11c2fbedcca72`
- P2: `33c0da4b4448b1e62e4d60cca32ce8e704dcf0615366ef011baa57ec5edf6961`
- P3: `9d994b8fafb4539027bc0a21907c5bdf5eeaa1377f92cca413a937cfcfbb8bf7`
- P4: `a6bd6dfe9a6ce0c3dfb5da4e0e0f38cc9608ec342e600c00b03804bfa175de15`
- P5: `f9be010e03f09e0d0fe8af60c65015d2ad2e528b94045167cea7902297b9ee97`
- Notes: `6f1ba93f196d21b7199dc1229cab70fa29959b8553ea521c87791287086d847b`
- Preview 1: `c1bac01e703ec43c4c5b4ca4d053bf907d04e048c41e4a5396d27efda17ebe48`
- Preview 2: `d1d5e24ee2491c7b94034b1829fd2a581518d2344e72e44ea757ea1f5d82119a`
- Preview 3: `2998179eedf016d5dc56eaff98399125b8b466a8ffa8eb180faec684473b0422`
- Preview 4: `856aa414b1398fa383657586a3c8b2de63a4002fb62b4def18c6013faa256723`
- Preview 5: `f31bbf8ea0fd17f978cfcb065a9cf25e8c5b3326a50a1931a30818f7be785481`
- Builder: `f044277361b9c57344d3371848cbf2accf2e80821d921543e62af07f2caa1305`

## Final quality checks (all passed before the push)

- Every page Letter 612x792 (bundle and all five per-page PDFs).
- Every per-page PDF pixel-identical to its bundle page at 400 dpi (md5: P1 cfcde3aa, P2 a476ab23, P3 777e7d34, P4 917f0a8e, P5 0d171ac6).
- Pages 1-4 byte-identical to the branch v1 blobs (SHA-256 match to the downloaded remote PDFs; git blob SHAs verified on download: P1 `10683549fe`, P2 `9c74930532`, P3 `1b58bed539`, P4 `51e7240265`) and pixel-identical to the approved v1 at 400 dpi. Bundle Page 2 400 dpi md5 `a476ab23` matches the approved v1 Page 2 render.
- Every preview byte-identical to a fresh 300 dpi render of the rebuilt bundle.
- Page 5 carries the exact fourth checklist line: "Check one word. Did you use a spelling pattern you know?"
- Page 2 spot-checked at full size: three sections (First, Next, Last), "Read your three sentences. Do they tell your moment in order?" No "Then", no "four sentences".
- No em dashes, no en dashes, no standards codes on any student page.
- `pdfimages -list`: exactly one raster image in the bundle, the Page 1 spark photo (JPEG, unchanged from v1). Pages 2-5 have no raster images.
- Defective Dec 5 bundle SHA-256 `732b31363bc7c5a7ba97772e7e19516bdde9b5223a010caf6320c658eb6256e3` was never pushed and must never be pushed.

## For Codex

- Catalog 137 stays. At integration the live five-page v1 bundle is replaced by the five-page v2 bundle; the only content change is the fourth checklist item on Page 5.
- The Parent Guide for this pack is resource-page notes (`small-moments-resource-page-notes-v2.md`), NOT a standalone PDF. The live v1 notes stay live until integration.
- Thumbnails for the pack already exist (v1 pages are unchanged); no new thumbnails are needed.
- "For adults" website guidance is unchanged from v1.
- Her local R2 upload is still needed before any merge to main.
