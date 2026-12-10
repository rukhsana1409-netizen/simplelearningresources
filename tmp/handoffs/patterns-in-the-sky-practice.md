# Handoff: Grade 1 Science Patterns in the Sky Practice

**Status:** APPROVED, FINALIZED, LOCKED. Pushed to `muse/grade1-handoff`.
**Date finalized:** 2026-12-10
**Slug:** patterns-in-the-sky-practice
**Companion to:** Grade 1 Science Book 6, Patterns in the Sky (7-page textbook, approved, finalized, locked, handed off 2026-12-07 at commit `05d4ee41`; standards 1-ESS1-1 and 1-ESS1-2).
**Path:** `worksheets/grade-1/science/patterns-in-the-sky-practice/`

## Approval record

- Plan delivered 2026-12-07; APPROVED 2026-12-10 with two changes (below).
- Pages 1-4 APPROVED 2026-12-10 exactly as shown (v1).
- Page 5 revised per her direction and APPROVED 2026-12-10 as v2.
- Complete pack APPROVED 2026-12-10. Nothing was finalized, locked, or pushed before that approval.

## The two approved changes, as built

1. **Page 2, The Moon Looks Different:** the planned fixed Moon-picture sequencing activity was replaced with a visual matching activity. Four Moon pictures (thin curve, round circle, faint dotted outline, half circle, top to bottom) are matched to four shuffled appearance pills (half circle, round circle, not there, thin curve). No timeline, no joining arrows, no numbering, no sequence words, no phase names. Nothing implies round to thin to invisible to round happens on consecutive nights.
2. **Page 5, Show What You Know:** the "Look at the sky tonight" observation box includes an option to check "I did not see the Moon" if it isn't visible. The Parent Guide's "Try this next: Watch the Moon" says some nights the Moon cannot be seen, and that is fine, and to check the box instead of guessing a shape.

## Locked version

Bundle v2: Pages 1-4 are the v1 versions, Page 5 is the revised v2 version. Parent Guide v1, unchanged throughout.

### Page 5 v2 revision history

The v1 Page 5 was reviewed and the Suns in Row 1 and Row 4 were too big for their answer boxes. In v2: Row 1 low Suns disc radius 12 to 9pt, high Sun 13 to 9pt, rays 8 to 6pt, trees 0.45 to 0.40; Row 4 all three Suns now r=8 with 5pt rays, seasonal objects slightly smaller (summer tree 0.50 to 0.45, ball 9 to 8pt, flower 0.60 to 0.55, bare trees 0.55 to 0.50, snowman 0.42 to 0.38). In v1 the summer Sun was touching the top border at 0pt; it is now 7pt clear. Minimum border clearance on the page is 6pt by design (about 5.3pt counting the ray outline). Rows 2 and 3, all questions, answer order, and the observation box are unchanged; Page 5 text is byte-identical to v1. Pages 1-4 are byte-identical to v1.

## Files and verification hashes (SHA-256)

| File | SHA-256 |
|---|---|
| Bundle `patterns-in-the-sky-practice-v2.pdf` (5 pp, 27,766 bytes) | `7ae2ba9c05b598aacd2ebb052b6e3f6262ac63213fcd50081b95ded79ffd64ce` |
| P1 `patterns-in-the-sky-practice-p1-where-is-the-sun-v1.pdf` | `cab2e765a65d9c88666fede4d13a0094f03dc5f62b0f574551ba998608eeba8c` |
| P2 `patterns-in-the-sky-practice-p2-the-moon-looks-different-v1.pdf` | `c729d0ef04bb7717a018254a5ec6a18b8459efeefb0d0690a6e1e6474ea13dc3` |
| P3 `patterns-in-the-sky-practice-p3-day-or-night-v1.pdf` | `176c0ce0df4f8227c91d91a993f0c3176f7af50c65197de89093053faaf3d302` |
| P4 `patterns-in-the-sky-practice-p4-more-daylight-or-less-daylight-v1.pdf` | `529313995590acb35cd41037d30b597c9a5c736c07604998657069ff61711fa2` |
| P5 `patterns-in-the-sky-practice-p5-show-what-you-know-v2.pdf` | `c7d9c460aa07df225ee2b8b0a5f76325acba00d38752c934df0de4964817959a` |
| Parent Guide `patterns-in-the-sky-practice-parent-guide-v1.pdf` (1 p, 4,238 bytes) | `17c56335fbc812178ecdd05687fe6174697cd2b0211c2656a2ee62a13b3a6fe6` |
| Builder `build_patterns_in_the_sky_practice_v2.py` | `e87cdd3fc15c2527c584c1819b3c84ed77e57a9948c7b2cb7af80e5bcd84920e` |
| Preview `preview-1-v1.png` (md5 `87fd0241ed3a790ce8d3ff417a49ef2b`) | `a0c7eb22e4eb40c8be43e645dc7f54b0e53c3eed28c8dfe2783fefa677df0d38` |
| Preview `preview-2-v1.png` (md5 `2237acc80cc4d05d0df3ee2f9d4e77bb`) | `d280350db880648b2caec91c12bb3461361c7b9615ee8162b0b269499784c3e9` |
| Preview `preview-3-v1.png` (md5 `245af39a3e08e4ed20e9e5135762c592`) | `211c5d91ed59056eeb3ef6e6de42aa4335e9fc4a7977f99d4335732dab0428c2` |
| Preview `preview-4-v1.png` (md5 `e0542387a7e7db50346fedc7e266cf43`) | `4d4c4235c626e198f8e0e0950a7ceda8e23fd0223016e8a5a465e181c42ea8d6` |
| Preview `preview-5-v2.png` (md5 `011d53a5f9c1e6035f27550efdf23fb6`) | `5ab92e7996f824c6bd6e66b45e475c97399506dfb9ef7e50435fa83b277b2d59` |

## Final checks — all passed before the push

1. **Dimensions:** every page of the v2 bundle, every per-page PDF, and the Parent Guide is US Letter 612x792.
2. **PDF integrity:** `pdfimages -list` empty for the bundle and every per-page PDF — zero raster images, vector only. Every per-page PDF pixel-identical to its bundle page at 400 dpi (P1 `09a365f9`, P2 `6645b41c`, P3 `6b7eb38d`, P4 `91a82d9b`, P5 `91049c17`).
3. **Preview accuracy:** all five previews byte-identical to fresh 300 dpi renders of the corresponding v2 bundle page.
4. **Text:** approved wording on all five pages; no em dashes, no en dashes, no standards codes, no "copy", no "child" on student pages; no phase names (crescent, gibbous, phase, orbit, axis, revolution, rotation, constellation) in bundle or guide; no sequence words on Page 2; "For adults" guidance 48 words verbatim (see below).
5. **Answer-key consistency:** every Parent Guide answer checked against the pages and all match. P1: morning Sun to morning, noon Sun to noon, evening Sun to evening; circle the noon picture. P2: thin curve to thin curve, round circle to round circle, not there to not there, half circle to half circle. P3: Day, the two Sun pictures; Night, the three Moon and stars pictures; Sometimes, the Moon in the daytime sky. P4: summer to more daylight, winter to less daylight; circle summer for more daylight and winter for less daylight. P5: 1. the morning Sun, first picture; 2. the thin curve Moon, third picture; 3. night, middle picture; 4. summer, first picture; in the sky box, any drawing of the Moon as seen is correct, or the box checked for not seeing the Moon.
6. **Image licensing:** this pack is vector-only with zero raster images and no photographs. No stock photos, no generated pictures, nothing to license, no attribution owed.
7. **Visual spot-check:** all five pages read at full size from the final v2 bundle — colorful, spacious, one activity per page, no overlapping text, no illustration touching or nearly touching a box border.

## "For adults" guidance (48 words, for the website resource page)

Look at the sky together often, and let your child describe what they see in their own words. Ask what is the same each day and what looks different. Praise careful looking and honest answers. Keep it short and fun, and follow your child's questions wherever they lead.

## Notes for Codex (integration)

- Codex assigns the catalog number at integration.
- Her local R2 upload is still needed before any merge to main. No R2 upload by Muse. Do NOT merge to main.
- Generate thumbnails for all five student pages at integration (per-page PDFs are the source; never build PDFs from thumbnails).
- The companion Book 6 textbook is also on this branch, unintegrated, at commit `05d4ee41`.
- Superseded files (v1 bundle, v1 Page 5 single, v1 builder, plan file, for-adults-guidance.txt) were NOT pushed; they stay local.
- P4's winter ground line is faint by design (light grey on the dusk panel, same as textbook Page 6), and the bare winter tree is small, matching the textbook's own rendering.
