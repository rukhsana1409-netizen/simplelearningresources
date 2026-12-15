# Handoff: Grade 1 Science Parent Guide updates, approved

**Resources:** three in-place Parent Guide replacements for published Grade 1 Science practice packs. Guide PDFs only; student pages and textbooks untouched.
**Status:** APPROVED by her. Mirror guide (Light and Materials) approved as drafted 2026-12-14. Moon log (Patterns in the Sky) approved 2026-12-15. Dancing Rice (Sound and Vibrations) approved 2026-12-15 with two wording edits, applied: Step 4 is "Watch the rice closely. Does it jiggle, jump, or stay still?" and the Talk about it explanation is conditional: "If the rice moved, sound made the top of the drum vibrate, and that movement made the rice move." FINALIZED and LOCKED. No further changes.
**Branch:** `muse/grade1-handoff` (this commit). Codex handles website integration. Do NOT merge to main, deploy, or publish until she gives separate approval. No R2 upload by Muse; her local R2 re-upload is needed before any merge to main goes live.

## What changed

Each guide grows from 1 page to 2 pages. Page 1 is copied losslessly and is pixel-identical to the published guide at 400 dpi. Page 2 adds one hands-on investigation in the guide's existing style, with short family directions, safety notes, and room for the child to record what they saw:

- **Sound and Vibrations Practice (catalog 167):** Try This Next: Dancing Rice. Rice on a drum, quiet comparison first, a nearby second drum or pot held in the air off the supporting surface (no loud-clap option), conditional observation and explanation wording as approved. Record boxes: Quiet and Sound nearby.
- **Light and Materials Practice (catalog 165):** Try This Next: Mirror and Flashlight. Predict where the reflected spot will land, tilt the mirror, observe where the spot moves. Record boxes: First spot and After tilting.
- **Patterns in the Sky Practice (catalog 174):** Seven-Day Moon Log, extending the three-night Page 1 activity (top line says so). Quick sketches plus "not visible" and "cloudy" circle options. No star-observation activity, no phase names, no sequencing implication.

These close the Parent Guide revision batch from the 2026-12-14 Grade 1 Science gap audit (rice-on-drum, mirror in the flashlight beam, extended Moon log). Standards codes are never printed in the guides.

## Files pushed (LOCKED)

| Repo path | SHA-256 | Bytes |
| --- | --- | --- |
| worksheet-generator/build_grade1_science_guide_updates_final.py | bacce97f381d5063dd7f361e7c12573092cc9b07249218666e141bd55565a04d | 11747 |
| worksheets/grade-1/science/sound-and-vibrations-practice/sound-and-vibrations-practice-parent-guide-update-20261215.pdf | 9cf214976c24c0bb8aa910dba6ac3af8c08ae3e62e11c5e958b9ff09c8137278 | 6873 |
| worksheets/grade-1/science/sound-and-vibrations-practice/preview-guide-update-20261215-p2.png | 3b0ff5bf2abd9b3bac6faeab0296bd57138993805a3b3d01192e944bf4269e4e | 375470 |
| worksheets/grade-1/science/light-and-materials-practice/light-and-materials-practice-parent-guide-update-20261215.pdf | 61597cb42df5ab58d9698f0eb3bc0602d26637c1792e18547862aeb261f7b019 | 6682 |
| worksheets/grade-1/science/light-and-materials-practice/preview-guide-update-20261215-p2.png | 79992e5b87b195f1ad46c9938baf2a3cff1fbb8855d53fff2a580b98bfae4405 | 361655 |
| worksheets/grade-1/science/patterns-in-the-sky-practice/patterns-in-the-sky-practice-parent-guide-update-20261215.pdf | 7c76f844236b59dae7479185bb8651ae96d237f3f1dfb6bc71292dd2300d23b3 | 6315 |
| worksheets/grade-1/science/patterns-in-the-sky-practice/preview-guide-update-20261215-p2.png | 6e199177b38d96bcd4cb6d532d43053bad70e73e44c63e6c4f850bd49095c848 | 324475 |

This handoff doc itself is the 8th file in the push, at `tmp/handoffs/grade-1-science-parent-guide-updates-20261215.md`.

Previews are 300 dpi renders of guide Page 2, generated separately and never used to create PDFs; thumbnails are regenerated at integration.

## Verification (2026-12-15, final checks before the push)

- Approved draft hashes verified first: Sound v2 8b31f6fa, mirror 61597cb4, Moon v2 7c76f844, all exact. Mirror and Moon finals are byte-identical to the approved drafts.
- Sound final text diff against approved v2 shows only the two approved wording edits (Step 4 and the conditional Talk about it explanation); layout kept, no text shrink, visual check at full size clean.
- Page 1 of each final guide pixel-identical to the published guide at 400 dpi (MD5 Sound 736c8872, Light 03928515, Patterns f6e3aa6a).
- All guides 2 pages, US Letter 612x792. Page 2 previews byte-identical to fresh 300 dpi renders.
- No em dash or en dash and no standards codes in any guide, confirmed by text extraction.

## Codex integration notes

- IN-PLACE replacements only: preserve catalog numbers (Sound Practice 167, Light Practice 165, Patterns Practice 174), canonical URLs, and analytics identity. Replace each Parent Guide PDF asset in place; no new catalog entries. Student pages and textbooks are untouched.
- Regenerate guide thumbnails from the final 2-page PDFs at integration.
- Her local R2 re-upload of the three guide PDFs is needed before any merge to main goes live. Do NOT merge to main, deploy, or publish until she gives separate approval.
