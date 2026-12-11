# Handoff: Grade 1 Science "How Animals Care for Their Young" mini-textbook

**Status: APPROVED, FINALIZED and LOCKED** by the user in her own words on 2026-12-05.

- Slug: `how-animals-care-for-their-young`
- Placement: Grade 1 Science, Plants & Animals topic
- Series: Book 5 in the Grade 1 Science Mini-Textbook Series
- Standard: RCS Grade 1 Science, Structure, Function, and Information Processing; 1-LS1-2 (behavior patterns of parents and offspring). Physical similarities between parents and offspring (1-LS3-1) are a separate future book and are NOT in this book.
- Path: `textbooks/grade-1/science/how-animals-care-for-their-young/`
- Codex assigns the catalog number. Codex integrates separately.
- NOT integrated, uploaded, or published. The user's local R2 upload is still needed before any merge to main. Do NOT merge this branch to main. Do NOT deploy the website.

## Approval path

- Plan presented 2026-12-04. Approved 2026-12-05 with four corrections, all applied:
  1. Page 2 uses "A parent is an animal that has offspring.", explains offspring in simple Grade 1 language, and says many animal parents care for their young.
  2. Page 3 puppy example: "A puppy whines when it needs help."
  3. Pages 4 and 5 keep the puppy example consistent; emperor penguins are specified where chicks are kept warm on a parent's feet.
  4. Pages 6 and 7 replace "grow up strong" with "Food, warmth, and protection help young animals survive and grow.", with the behavior patterns particularly clear on Page 6.
- First build presented 2026-12-05 (bundle 096eff0d). The user approved the text and overall layout but was not satisfied with the animal illustrations, especially the bear's unnatural legs and proportions.
- Revised build: the animals were redrawn in the existing vector style only. No realistic images or photographs were generated. The bear was completely redrawn (full rounded body with a shoulder hump, big head with round ears and a rounded snout, four thick tapered legs with rounded paws, two clearly separate cubs). Dogs got sturdy tapered legs with rounded paws and respaced puppies. Birds got thicker legs with tiny feet. The Page 5 penguin chick sits lower so it clearly stands on the parent's feet. The revised book was presented for one visual review and approved by the user in her own words on 2026-12-05, including the existing bear illustrations and all other vector artwork. No further illustration changes.

## Format

Same as Books 1-4: US Letter portrait 612x792, clean traditional elementary textbook, white backgrounds, deep navy headings, body 18pt #202A33, one consistent vector style (navy #1F3A5F 2pt outlines, flat palette navy/gold #F4B63E/teal/warm neutrals), footer "Learning Made Simple | How Animals Care for Their Young | Page X", zero raster images, no questions or activities, no worksheet header, no em dashes, no standards codes, no "child", no "copy", vocabulary bold where first introduced and defined, no vocabulary box.

Vocabulary (11): parent, offspring, care for, need, communicate, respond, feed, protect, safe, survive, pattern.

## Artwork

Lightweight vector artwork only. Zero raster images in every PDF (verified with pdfimages). No generated photographs or realistic images were used. All animals are original vector drawings in the series' consistent style.

## Approved page contents

- **Page 1, Cover:** "How Animals Care for Their Young", "A Grade 1 Science Book", brand, mother bird feeding two chicks in a nest, emperor penguin with chick beside it.
- **Page 2, What Are Parents and Offspring?:** "Animals have parents. A parent is an animal that has offspring. A young animal is called offspring. Offspring are the babies of animals. Many animal parents care for their young. To care for means to look after and help. Many parents help their offspring live and grow." Two labeled pairs (bird parent/chick, penguin parent/chick).
- **Page 3, How Do Young Animals Communicate Their Needs?:** Chick chirping, puppy whining, baby penguin calling, each with sound marks and a label (chirp/whine/call). "A puppy whines when it needs help."
- **Page 4, How Do Parent Animals Respond?:** Bird bringing food, mother dog coming to puppies, parent penguin coming to its chick (labels "brings food", "comes to help", "comes to it"). "When a puppy whines, its mother comes to help it."
- **Page 5, Feeding and Protecting Young Animals:** 2x2 grid with captions ("A bird feeds its chicks.", "A dog feeds its puppies.", "An emperor penguin protects its chick.", "A bear protects its cubs."). "An emperor penguin keeps its chick warm on its feet." "A mother bear keeps her cubs close." Feeding and protecting examples are especially clear.
- **Page 6, Patterns That Help Offspring Survive:** Two pattern rows with arrows: "Young animals call." → "Parents bring food." and "Young animals huddle close." → "Parents keep them warm." "Food, warmth, and protection help young animals survive and grow."
- **Page 7, Remember These Facts:** Five recap lines ending "Food, warmth, and protection help young animals survive and grow.", feeding scene and penguin with chick, no labels.

## Files (17 on branch muse/grade1-handoff)

Builder: `textbook-generator/build_how_animals_care_for_their_young.py`
SHA-256: 46b27cc82a5028e6ba9610049acfe2f716700cfc838d5054e2057af2840eaa04

Assets at `textbooks/grade-1/science/how-animals-care-for-their-young/`:

| File | SHA-256 (first 8) |
|---|---|
| how-animals-care-for-their-young.pdf (bundle, 7 pp) | 2a826078 |
| how-animals-care-for-their-young-p1-cover.pdf | 8b3a5cd1 |
| how-animals-care-for-their-young-p2-what-are-parents-and-offspring.pdf | aa353b49 |
| how-animals-care-for-their-young-p3-how-do-young-animals-communicate-their-needs.pdf | 7f77ec42 |
| how-animals-care-for-their-young-p4-how-do-parent-animals-respond.pdf | 2174589f |
| how-animals-care-for-their-young-p5-feeding-and-protecting-young-animals.pdf | 89eb90af |
| how-animals-care-for-their-young-p6-patterns-that-help-offspring-survive.pdf | 9506bfbe |
| how-animals-care-for-their-young-p7-remember-these-facts.pdf | 2123a1dc |
| preview-1.png (300 dpi) | 4a93ae8c |
| preview-2.png (300 dpi) | 76c0da9e |
| preview-3.png (300 dpi) | 45c9a21d |
| preview-4.png (300 dpi) | 2e8f0743 |
| preview-5.png (300 dpi) | e228ada9 |
| preview-6.png (300 dpi) | e2c32ace |
| preview-7.png (300 dpi) | b8f30e2f |

Handoff doc: `tmp/handoffs/how-animals-care-for-their-young.md`

Full SHA-256 hashes:

```
2a82607872c09225282f5ec2a363f98793e3475d943920373f94f329743d99f0  how-animals-care-for-their-young.pdf
8b3a5cd11df56c23b26715977770ef1ef3a36bf5fa3f2df734356661ffc32006  how-animals-care-for-their-young-p1-cover.pdf
aa353b494e1e0f9523481efbda533667b43c900e48fce2cc409902a145cec3b6  how-animals-care-for-their-young-p2-what-are-parents-and-offspring.pdf
7f77ec42dec4cd1981cad50644b905bd0c4b8abbd8798c8f22d018bedf93a2e6  how-animals-care-for-their-young-p3-how-do-young-animals-communicate-their-needs.pdf
2174589fae4f3a823e9917cb44f80cf62410bfecc3a8ec06b8b7a23f85a1a336  how-animals-care-for-their-young-p4-how-do-parent-animals-respond.pdf
89eb90af53c2616acb204966a851d5ab8612b35c50581951fac71abd68fa7982  how-animals-care-for-their-young-p5-feeding-and-protecting-young-animals.pdf
9506bfbe9ca302ea9024ab2fea25a1bf0c6f1e80413aec8cc90de8a5b851a352  how-animals-care-for-their-young-p6-patterns-that-help-offspring-survive.pdf
2123a1dc8465bff03d9b7d42a94344f0f37493d84079c09cfb43cd2ccd71d9ac  how-animals-care-for-their-young-p7-remember-these-facts.pdf
4a93ae8c3f700e640966b7e5ad7983d50628fcc178b5ec46fdc577be18503b42  preview-1.png
76c0da9e75641e31a823f47815818d89e2181fc664dd9cd3ba139d6c87b41e15  preview-2.png
45c9a21d1a5bf79c9f79ef0be7f1c22c57900237dce508b26842dd19ce1e33ed  preview-3.png
2e8f074329b068409a16f134c7a7bb96963b35b9039b04d89d4c5a0653df7bc9  preview-4.png
e228ada9b98f842f5ade8ce5febcf0c35740baca12b5cb6717235f0c547a3e8f  preview-5.png
e2c32ace6999aa36a164160d8fb48ec1dfe58f076353c3b18381952219356409  preview-6.png
b8f30e2f1ba9db389167d81c4b6d3d85ff00bd2a057c61b0e6d5ab20b494e54b  preview-7.png
46b27cc82a5028e6ba9610049acfe2f716700cfc838d5054e2057af2840eaa04  build_how_animals_care_for_their_young.py
```

## Final verification (run 2026-12-05, before the push; no rebuild)

- Bundle and per-page PDF hashes match the values above.
- Every page Letter 612x792; bundle is 7 pages; each per-page PDF is 1 page.
- Zero raster images in the bundle and in every per-page PDF (pdfimages output empty).
- Every per-page PDF pixel-identical to its bundle page at 400 dpi (all 7 identical).
- Every preview byte-identical to a fresh 300 dpi render of its bundle page (all 7 identical).
- Text verified: "A parent is an animal that has offspring."; "Many animal parents care for their young."; "A puppy whines when it needs help."; "When a puppy whines, its mother comes to help it."; "An emperor penguin keeps its chick warm on its feet."; "Food, warmth, and protection help young animals survive and grow." (appears on Pages 6 and 7). No "grow up strong" anywhere. No em dashes, no standards codes, no "child", no "copy".
- All seven pages reviewed at actual viewing size; the bear, dogs, birds, and penguins read as the intended animals with natural proportions.

## Notes for Codex

- The bundle PDF embeds a build timestamp, so its SHA changes on rebuild; the seven per-page PDFs are byte-stable. Verify a rebuild by text extraction and pixel comparison, not bundle hash.
- The per-page PDF file slugs are the canonical remote names (no -v2/-v3 suffixes).
- This book is the second book in the Structure, Function, and Information Processing strand (Book 4, Plant and Animal Parts and Their Functions, 1-LS1-1, is the first). With this handoff, the Grade 1 Science strand has: Waves: Light and Sound complete (3 textbooks + 3 practice packs), Book 4 textbook + practice pack, and this Book 5 textbook.
- The user's local R2 upload is still needed before any merge to main.
