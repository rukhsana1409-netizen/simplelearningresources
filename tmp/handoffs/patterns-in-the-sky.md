# Handoff: Grade 1 Science "Patterns in the Sky" mini-textbook

**Status: APPROVED, FINALIZED and LOCKED** by the user in her own words on 2026-12-07.

- Slug: `patterns-in-the-sky`
- Placement: Grade 1 Science, Earth & Sky topic (new topic)
- Series: Book 6 in the Grade 1 Science Mini-Textbook Series
- Standard: Michigan adopted NGSS performance expectations; 1-ESS1-1 (use observations of the sun, moon, and stars to describe patterns that can be predicted) and 1-ESS1-2 (make observations at different times of year to relate the amount of daylight to the time of year). First book in the new Earth & Sky strand; closes the missing Earth Science strand at Grade 1.
- Path: `textbooks/grade-1/science/patterns-in-the-sky/`
- Codex assigns the catalog number. Codex integrates separately.
- NOT integrated, uploaded, or published. The user's local R2 upload is still needed before any merge to main. Do NOT merge this branch to main. Do NOT deploy the website.

## Approval path

- Plan presented 2026-12-05. Approved 2026-12-07 with six corrections, all applied:
  1. Page 2 says the Sun "appears to move across the sky" rather than suggesting it physically travels around Earth; morning, noon, and evening illustrations kept.
  2. Page 3 keeps the day/night comparison and clarifies that the Moon can sometimes be seen during the day too.
  3. Page 4 uses "The Moon looks like it changes shape" and "The Moon looks different on different nights"; avoids implying the Moon itself physically changes shape.
  4. Page 5 focuses on stars being visible at night, not identical star positions night after night; clear day/night illustrations, no unnecessary star-position predictions.
  5. Page 6 replaces human figures with simple seasonal objects: a ball and flowers in summer, a snowman in winter; relative daylight comparison with no hours or numbers.
  6. Page 7 recap updated to match all corrections.
- First build presented 2026-12-07 (bundle 2c72efe4). Pages 1, 3, 4, and 6 approved unchanged. Three further wording corrections requested on Pages 2, 5, and 7:
  1. Page 2 heading changed to "The Sun Appears to Move Across the Sky."
  2. Page 5: both "come out" sentences replaced with scientifically accurate, simple wording; the page now reads "We can see stars in the night sky." / "The night sky is dark." / "We can look for the stars every night." (the near-duplicate "We see stars in the dark night sky" was also removed to avoid repetition).
  3. Page 7 recap line 4 changed to "We can see stars in the night sky."
- Corrected build presented 2026-12-07 (bundle 13824f76) and approved by the user in her own words on 2026-12-07, all seven pages. No further changes.

## Format

Same as Books 1-5: US Letter portrait 612x792, clean traditional elementary textbook, white backgrounds, deep navy headings, body 18pt #202A33, one consistent vector style (navy #1F3A5F 2pt outlines, flat palette navy/gold #F4B63E/teal/warm neutrals), footer "Learning Made Simple | Patterns in the Sky | Page X", zero raster images, no questions or activities, no worksheet header, no em dashes, no standards codes, no "child", vocabulary bold where first introduced and defined, no vocabulary box.

Vocabulary (6): observe, pattern, rise, set, daylight, season.

## Artwork

Lightweight vector artwork only. Zero raster images in every PDF (verified with pdfimages). No generated photographs or realistic images were used. All illustrations are original vector drawings in the series' consistent style.

## Approved page contents

- **Page 1, Cover:** "Patterns in the Sky", "A Grade 1 Science Book", brand, a large Sun with tapered rays on one side and a Moon with gold stars on the other, showing day and night together in one picture.
- **Page 2, The Sun Appears to Move Across the Sky:** "We can **observe** the sky. To observe means to look carefully. When we observe the Sun, we see a **pattern**. A **pattern** is something that happens again and again in the same way. In the morning, the Sun **rises**. To rise means to come up. At noon, the Sun is high in the sky. In the evening, the Sun **sets**. To set means to go down. The Sun appears to move across the sky every day." Three Suns (morning low left, noon high, evening low right) with a curved arrow and a small tree; labels "morning", "noon", "evening".
- **Page 3, Day and Night:** "During the day, the Sun lights up the sky. At night, the Sun is gone from the sky. We can see the Moon and the stars in the dark night sky. Sometimes we can see the Moon during the day too. We see stars at night. We do not see them during the day because the Sun is too bright. Day comes again and again. Night comes again and again." Day panel (light blue sky, Sun, tree) beside night panel (dark navy sky, Moon, gold stars, same tree); labels "day", "night". No Sun in the night scene.
- **Page 4, The Moon Looks Like It Changes Shape:** "The Moon looks like it changes shape. Sometimes the Moon looks like a round circle. Sometimes it looks like a thin curve. Sometimes we cannot see the Moon at all. The Moon looks a little different each night. After many nights, the Moon looks round again. The Moon rises and sets, just like the Sun. What we see changes again and again. We can watch the Moon and tell what will happen next." A row of four Moons (round circle, half, thin curve, faint dotted outline) with gold stars; labels "round", "thin curve". No phase names.
- **Page 5, Stars in the Night Sky:** "We can see stars in the night sky. The night sky is dark. We can look for the stars every night." Day panel (bright sky, Sun, tree, no stars) beside night panel (dark navy, Moon, gold stars, same tree); labels "day", "night". No "come out" wording anywhere in the book.
- **Page 6, Days Are Longer in Summer:** "The Sun is up in the day. **Daylight** is the light we have during the day. The amount of daylight changes during the year. A **season** is a time of year. In summer, the days are long. The Sun is up for a long time. In winter, the days are short. The Sun is up for a short time. In spring and fall, the days are in between. We can tell the time of year by how much daylight there is." Summer scene (Sun high, green tree, flowers, a ball) beside winter scene (Sun low, bare tree, a snowman); labels "summer", "winter". Plain gold bars "more daylight" (long) and "less daylight" (short), no numbers, no clock, no calendar. No children, no faces.
- **Page 7, Remember These Facts:** Five recap lines, in order: "The Sun appears to move across the sky every day." / "We see the Sun in the day. We see the Moon and the stars at night. Sometimes we can see the Moon during the day too." / "The Moon looks like it changes shape. The Moon looks different on different nights." / "We can see stars in the night sky." / "In summer, there is more daylight. In winter, there is less daylight." A Sun labeled "day" and a Moon with three gold stars labeled "night".

## Files (17 on branch muse/grade1-handoff)

Builder: `textbook-generator/build_patterns_in_the_sky.py`
SHA-256: a916bc99f6e626f40a736d13b4727f8c0df05b0cc4d206253067268571266410

Assets at `textbooks/grade-1/science/patterns-in-the-sky/`:

| File | SHA-256 (first 8) |
|---|---|
| patterns-in-the-sky.pdf (bundle, 7 pp) | 13824f76 |
| patterns-in-the-sky-p1-cover.pdf | 2f79b465 |
| patterns-in-the-sky-p2-the-sun-moves-across-the-sky.pdf | 6ad6b313 |
| patterns-in-the-sky-p3-day-and-night.pdf | 82e07152 |
| patterns-in-the-sky-p4-the-moon-looks-like-it-changes-shape.pdf | 8006e7fe |
| patterns-in-the-sky-p5-stars-in-the-night-sky.pdf | e3fd0e2c |
| patterns-in-the-sky-p6-days-are-longer-in-summer.pdf | 4840ac4e |
| patterns-in-the-sky-p7-remember-these-facts.pdf | 87597521 |
| preview-1.png (300 dpi) | fe18f91f |
| preview-2.png (300 dpi, corrected) | efc30b9f |
| preview-3.png (300 dpi) | 63cd6617 |
| preview-4.png (300 dpi) | 302db1b2 |
| preview-5.png (300 dpi, corrected) | c8389a36 |
| preview-6.png (300 dpi) | 8f3e4f76 |
| preview-7.png (300 dpi, corrected) | 2bf4b193 |

Handoff doc: `tmp/handoffs/patterns-in-the-sky.md`

Full SHA-256 hashes:

```
13824f761ba907093df0e32f000f640c4ad6aad1a8f6b9fa3b1782dc353263d5  patterns-in-the-sky.pdf
2f79b46531e22c63e0664b6b757037f3f0a0893e5497f87b032f9c54756968e3  patterns-in-the-sky-p1-cover.pdf
6ad6b313f93e3bf09352c859ae4cb06baab525c200bd3f4b53619b51ae5e2c0c  patterns-in-the-sky-p2-the-sun-moves-across-the-sky.pdf
82e07152cd6aa20c9cde2ac3988e1efa485473064b75e2e51a7729a520e2be23  patterns-in-the-sky-p3-day-and-night.pdf
8006e7fecb21590c9a6f2e481fe0ccaace33dd384069d0c9150001d03d959d11  patterns-in-the-sky-p4-the-moon-looks-like-it-changes-shape.pdf
e3fd0e2c07ff7c3c65bc5a3be16642c54104d9e90f03d55ea9a57be8582d27f6  patterns-in-the-sky-p5-stars-in-the-night-sky.pdf
4840ac4ea1762c68ffac731bececb1f76c90791970d867bd7de645b43aeec930  patterns-in-the-sky-p6-days-are-longer-in-summer.pdf
87597521ef89a22a2ff2c57b786a42376e6c82b4b1803ee9645d76a766c57912  patterns-in-the-sky-p7-remember-these-facts.pdf
fe18f91fc42f31a332404b13bf869fb757fa5a0d297b962075ce9ac094d95c76  preview-1.png
efc30b9fc8cff4130c75dbf9411f78b07d3dde4d3f5c696b68cb0e4da834118c  preview-2.png
63cd6617d8518eba6b95bbe2595e935f813fc5f02ffcf68900d801a4608a48fe  preview-3.png
302db1b25ca9c79176e0a3a6c2e9ad5d9d2d88319913eeb9624eb79656975710  preview-4.png
c8389a36258744911a18cfbdc77c4f6fbb3448e51ad2323fe124323043eefd33  preview-5.png
8f3e4f7671e8dae51037473004fbb9482a845478b721407f0a1c1b42c23b1066  preview-6.png
2bf4b19350f1f9429b0cbc5f776bb0ec87a9ecbd7f5602b3c5ffaf23d52e53cb  preview-7.png
a916bc99f6e626f40a736d13b4727f8c0df05b0cc4d206253067268571266410  build_patterns_in_the_sky.py
```

## Final verification (run 2026-12-07, before the push; no rebuild)

- Bundle and per-page PDF hashes match the values above.
- Every page Letter 612x792; bundle is 7 pages; each per-page PDF is 1 page.
- Zero raster images in the bundle and in every per-page PDF (pdfimages output empty).
- Every per-page PDF pixel-identical to its bundle page at 400 dpi (all 7 identical).
- Every preview byte-identical to a fresh 300 dpi render of its bundle page (all 7 identical; Pages 2, 5, and 7 use the corrected r2 renders).
- Text verified: P2 heading "The Sun Appears to Move Across the Sky."; "The Sun appears to move across the sky every day."; "Sometimes we can see the Moon during the day too."; "The Moon looks like it changes shape."; "The Moon looks a little different each night."; P5 "We can see stars in the night sky." / "The night sky is dark." / "We can look for the stars every night."; P7 recap five lines verbatim, in order. No "come out" anywhere. Vocabulary bold where first introduced (observe, pattern, rises, sets on P2; Daylight, season on P6). No em dashes, no standards codes, no "child", zero question marks, none of the forbidden words (orbit, axis, revolution, rotation, crescent, gibbous, constellation, phase).
- All seven pages reviewed at actual viewing size; no overlaps, no overcrowding.

## Notes for Codex

- The bundle PDF embeds a build timestamp, so its SHA changes on rebuild; the seven per-page PDFs are byte-stable. Verify a rebuild by text extraction and pixel comparison, not bundle hash.
- The Page 2 per-page PDF file stem still reads "p2-the-sun-moves-across-the-sky" (a file name only, not page text); the user did not ask to rename it. The per-page PDF file slugs are the canonical remote names.
- This book is the first book in the Earth & Sky strand (Book 6). With this handoff, the Grade 1 Science strand has: Waves: Light and Sound complete (3 textbooks + 3 practice packs), Book 4 textbook + practice pack, Book 5 textbook, and this Book 6 textbook. The Book 5 practice pack plan is a separate item; Earth Science was entirely absent at Grade 1 before this book.
- Thumbnails are generated at integration.
- The user's local R2 upload is still needed before any merge to main.
