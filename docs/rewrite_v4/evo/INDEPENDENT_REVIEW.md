# MRI Evolution series: independent review (22 Dec 2026)

Reviewer: a separate agent that did not write the rewrite. I read all 12 narrations in full, checked the articles against them, and checked every worked example. I checked product claims against public sources on 22 Dec 2026. Standards used: `BRIEF.md` (including the 01:40 addendum), `peer/evo_sup.md` and `research/evo_sup_evom.md`.

I fixed problems directly. Originals are in `_backup_pre_review/`. The scripts that made each change are in `_work/review/`: `openings.py`, `additions.py`, `fix2.py` and `articles.py`. `narration.md` is rebuilt word for word from `scenecues.md` by `_work/build.py`. Its lint now also checks for at least 12:45 of speech, and it accepts a title-slide roadmap.

**Process note.** The per-episode `review.md` files say their two "independent" reviews were done by the same agent. This is the first truly separate pass. It is still a single reviewer, not a panel.

## Headline findings (before my fixes)

1. **The runtimes were too short.** Speech ran from 11:51 (Ep08) to 12:28 (Ep01). Five episodes were under 12:00 before the 10-second end card.
2. **All 12 openings had the same layout.** Every episode ran hook → metric → title slide → presenter → timeline. Six roadmaps opened with the same words, "The route." The hero diagrams were already distinct; the openings were not.
3. **Ep10 got a fact wrong in a way that would embarrass MRI and us.** It said the current G-Cloud 15 wording was weaker than G-Cloud 13 ("in accordance with Cyber Essentials", "best practice", no certification). In fact the G-Cloud 15 service definition says MRI is **certified** with Cyber Essentials. The G-Cloud 15 marketplace listing for the same service (231765895062207) lists **ISO/IEC 27001 certification** (accredited 4 Dec 2025, not every MRI solution covered) plus **Cyber Essentials and Cyber Essentials Plus**.
4. **Smaller defects:**
   - Ep10: the second slider read as if it added to the first one, but the 4.05 figure is from the signed baseline.
   - Ep05: "merge 510 items" read as if 510 items vanished.
   - Ep08: spoke "ninety-three thousand three hundred and sixty-six" (the brief says round spoken numbers).
   - Ep01: "five counts" then "four matched and two didn't".
   - Ep07: the same template twice in a row (S10c, S11).
   - Ep12: "Evolution already in place for the provider's other contracts" was a marker that resembles past engagements, and its non-affiliation line said "not affiliated with it".

## What I changed

**Runtime.** I added new substance to every episode, each with its own scenes, and none of it padding. Speech now runs from **12:49 to 13:16**, plus about 10 seconds of end card. All are under the 14:30 cap.

| Ep | New content (narration, scenes and article) | Speech now |
|---|---|---|
| 01 | Written no-go triggers; rollback timed with the host; two-week change freeze | 13:16 |
| 02 | Shared plant: record it where it stands, plus a "serves" relationship (serial-number tell) | 12:59 |
| 03 | Sample-size honesty: 40 assets gives 85% ±11 pts; about 200 needed for ±5 | 13:02 |
| 04 | Calibrate estimates before flattening: 240 tests × 7 min = 28 h a building, 1,120 h over 40 buildings, against 260 h of slack | 13:10 |
| 05 | Insurer-done inspections missing from every sheet: 18 lifts × 2 = 36 thorough examinations (LOLER, six-monthly), plus pressure systems | 12:52 |
| 06 | Duplicate calls inflate "met": 352/393 = 89.6%, not 90.0%; separate closure code | 13:00 |
| 07 | App release rings: 5 phones for a week, re-run offline, photo and sync tests, keep a release log | 13:02 |
| 08 | Phone speed budget (Performance Analyzer, IsOpen flag 4 s → <1 s); every change treated as a release | 12:53 |
| 09 | Quarterly portal access review: 31 of 180 accounts = 17% stale; 90-day disable; Agora Gateway | 12:59 |
| 10 | Corrected assurance wording (two documents in one framework); upgrade cadence and the training cost of a redesign | 12:49 |
| 11 | Final delta extract: 96 new, 31 gone, 214 changed; 48-hour freeze; paper form loaded as its own batch | 12:51 |
| 12 | Survey team sizing: 750 h = 100 surveyor-days + 30 = 130; seven surveyors, not five | 12:52 |

**Openings.** Every episode now has its own S02–S05 layout. The family alternation still holds (no more than two in a row), there are no same-template pairs, and every episode has at least 8 photo and 8 slide scenes. Episodes 2, 3, 5 and 11 use a title-roadmap (the engine's `title_roadmap`) in place of the timeline.

| Ep | Opening (after the hook) | Ep | Opening (after the hook) |
|---|---|---|---|
| 01 | metric · title · presenter · timeline | 07 | migration lanes · title · presenter · timeline |
| 02 | kinetic plate · presenter · photo · title-roadmap | 08 | comparison · title · presenter · timeline |
| 03 | metric · presenter · chart · title-roadmap | 09 | photo · presenter · comparison · timeline |
| 04 | pitfall · presenter · title · timeline | 10 | metric · presenter · pitfall · timeline |
| 05 | chart · presenter · photo · title-roadmap | 11 | metric · presenter · matrix · title-roadmap |
| 06 | comparison · presenter · photo · timeline | 12 | checklist · presenter · architecture · timeline |

I also varied the roadmap wording: "Six stops on the way", "Six moves, in order", "We'll follow one job…", "Here's what we'll test", "Seven stops…", "Six chapters, and a slider…", "Twelve weeks, in five stages".

Layout similarity between any two episodes is now at most **0.52** (the gate's limit is 0.85).

**Checks run.**
- All 12 cue files parse with the engine loader (`mas92_v3_from_scenecues.load`).
- Lint (`_work/build.py`) passes every check: hook first, roadmap, AI line, MRI non-affiliation line spoken in all 12, kinetic text of 6 words or fewer, no still over 9 s, and the challenger label.
- `gate_v3.py` was not run, because it needs a rendered `shots.json` and the brief forbids rendering.

**Articles.** Each article has the matching new subsection. I also fixed:
- Ep10: the assurance table now has two columns (service definition and marketplace listing), the trap line is rewritten, the G-Cloud 13 source is swapped for the G-Cloud 15 listing, and the Slider 2 label now says it starts from the signed weights.
- Ep05: the bridge row now reads "net rows removed by folding".
- Ep12: the marker sentence is generalised.

## Arithmetic: every worked example re-checked

| Ep | Figures checked | Result |
|---|---|---|
| 01 | 570/640 = 89.1%; 570/593 = 96.1%; 148 − 61 = 87; 61/148 = 41% | OK |
| 02 | 1,960 − 214 = 1,746 | OK |
| 03 | 34/40 = 85%; 386 − 3 = 383; 112 × £85 = £9,520; margins ±11 and ±5 (new) | OK |
| 04 | Load table, before: 690 + 310 + 300 + 520 + 8 × 340 = 4,540. After: 11 × 380 + 360 = 4,540. January sheds 70 + 80 + 8 × 20 = 310; April sheds 7 × 20 = 140; every month ≤ 380; 4,540/4,800 = 94.6% | OK. The peer review's +25 h error is fixed |
| 04 | Control total 4 + 24 + 260 + 52 + 60 = 400; 800 − 752 = 48 = 2 × 24; 372/310 = +20%; 21,800 − 17,900 = 2,000 + 1,900; 13 Jan → 15 Feb = 33 days | OK |
| 05 | Register bridge 6,800 − 1,050 − 380 − 120 + 210 − 510 = 4,950 (table and narration agree) | OK |
| 05 | 1,560/12 = 130; 484/1,560 = 31%; 187/1,560 = 12%; 1,373 = 9 × 125 + 2 × 124; pilot +8 − 6 + 2 = 4; 608/640 = 95%; 14 + 8 = 22 | OK |
| 06 | 50 counted hours lands Thursday 16:30; the Easter case lands 11 days later; 32.5 − 27 = 5.5 h; breach 8.5 h; escalation at 2 h and 3 h 12; 371/412 = 90.0%; 371/435 = 85.3%; first-time fix 86% | OK |
| 07 | 252 MB at 2 Mbps ≈ 16.8 min; 33.6 MB ≈ 2.2 min; 1,640/2,000 = 82%; 1,350 × 4.2% = 56.7 ≈ 57 | OK |
| 08 | 3/4 = 75%; 3/5 = 60%; refresh limits 8 and 48 a day; 6 and 12 refreshes | OK |
| 09 | (300 − 110) × 4 min ≈ 12.7 h | OK |
| 10 | Base 3.40 / 4.00 / 3.80. Slider 1 gives 3.10 / 4.00 / 3.90. Slider 2 from baseline gives 3.00 / 4.00 / 4.05. If read as adding to Slider 1, C would be 4.15, which is why the wording now says the second slider starts from the signed weights | OK |
| 11 | 3,050 + 15,210 + 140 = 18,400; 62 + 41 + 25 + 12 = 140 | OK |
| 12 | 312 − 7 − 5 = 300; 9,800 + 30,950 + 250 = 41,000; 0.88/0.92 ≈ 0.96 | OK |

## Facts checked on the web (22 Dec 2026)

**Verified:**
- MRI blog on v7 (published 31 Mar 2026, modified 22 Apr):
  - New navigation and modernised UI, tutorials, in-app What's New notices.
  - Energy Management, Footfall Analytics, IoT Hub and Agora Insights, with starter packs through the account manager.
  - Agora Assistant: a helpdesk that answers questions, supports data insights and automates tasks.
  - Reach Dashboard, Time Sheets and Customer Satisfaction expanded.
  - The blog says nothing about hosting, mobile or licensing. The narration reflects all of this accurately.
- App Store: "MRI Evo GO", developer FSI (FM Solutions) Ltd. v6.3.0 (28 Apr); v6.2.0 (10 Feb) added Face ID/Touch ID and SurveyJS attachments; v6.1.2 improved background sync; needs iOS 13 or later.
- SFG20 × MRI webinar: Facilities-iQ has a real-time web API; Evolution builds classifications and PPM templates; criticality comes across in red/amber/pink/green. This is a sales-webinar claim, and the episodes hedge it correctly.
- G-Cloud 15 service definition: Agora Gateway single sign-on, import templates, 4D Framework, train-the-trainer (end-user training excluded), SSRS and the dashboard tool, AES-256 TDE.
- G-Cloud 15 listing: ISO 27001 certified, Cyber Essentials and Cyber Essentials Plus, native iOS and Android apps.
- GOV.UK FM Standard 002: BS 8544 grades A–F and X; ISO 19650 floor codes; red/pink/amber/green criticality.
- Microsoft's Power BI mobile best practices: most important visuals at the top; only cards, KPIs and buttons side by side; no text under 9 pt.

**Not independently verifiable:**
- Evolution behaviours taken from field experience: a building must be associated with a contract before work can be logged, location type controls bookability, "shiftable" naming, and the dormant-horizon setting. They are worded as "in the builds we've worked with / check your release". **Flavio should confirm them.**

## Scores (1–5). Before = as handed to me; after = with my fixes

| Ep | Accuracy | Depth | Hook | Δ vs v1 (v1 kept) | Confidentiality | House style | Evidence |
|---|---|---|---|---|---|---|---|
| 01 | 5→5 | 4→5 | 4→4 | 4→4 (16%) | 5→5 | 3→4 | v7 facts match the blog; the no-go and rollback section adds operational depth |
| 02 | 5→5 | 4→5 | 4→4 | 4→4 (5%) | 5→5 | 3→4 | Floor codes match FM Standard 002; shared-plant rule added |
| 03 | 5→5 | 4→5 | 4→4 | 4→4 (3%) | 5→5 | 3→4 | Sample margin added, which stops a misleading single figure |
| 04 | 5→5 | 4→5 | 4→4 | 4→4 (4%) | 5→5 | 3→4 | Load table reconciles; estimate calibration added |
| 05 | 4→5 | 5→5 | 4→4 | 4→4 (6%) | 5→5 | 3→4 | Bridge wording fixed; insurer inspections added |
| 06 | 5→5 | 5→5 | 4→4 | 4→4 (4%) | 5→5 | 3→4 | Duplicate-call distortion added |
| 07 | 5→5 | 4→5 | 4→4 | 4→4 (4%) | 5→5 | 3→4 | Product name and version history verified; release rings added; template repeat fixed |
| 08 | 5→5 | 4→5 | 3→4 | 3→3 (18%) | 4→4 | 3→4 | Mobile guidance verified; phone speed and release discipline added. Still resembles past Power BI work: generic, but Flavio to judge |
| 09 | 5→5 | 4→5 | 4→4 | 4→4 (5%) | 5→5 | 3→4 | Access review added |
| 10 | **3→5** | 4→5 | 3→3 | 4→4 (12%) | 5→5 | 3→4 | G-Cloud assurance error fixed; slider wording fixed; upgrades criterion added. The hook is still the weakest in the series |
| 11 | 5→5 | 4→5 | 4→4 | 4→4 (2%) | 5→5 | 3→4 | Delta and freeze step added |
| 12 | 5→5 | 5→5 | 4→4 | 4→4 (6%) | 4→4 | 3→4 | Generalised the "already in place for other contracts" marker; a provider-onboards-contract pattern remains, so Flavio to judge |

"v1 kept" is the share of version-1 narration sentences that survive (similarity ≥ 0.75) in the new narration plus article. Every episode is under the 30% target.

**Why house style is 4, not 5.** The spoken structure is still the same everywhere: hook (2 lines), "I'm Ada, an AI-generated presenter.", a bridge, the roadmap, and a close of "So: …" + teaser + non-affiliation + "Thanks for watching". The brief requires most of these beats, but a viewer watching back to back will hear the formula.

## Open points for Flavio

1. **Runtime conflict.** The peer review recommended 7–9 minutes; Flavio's instruction is at least 12:45. I followed Flavio's instruction.
2. **Merges.** Still recommended by the earlier peer review: EVO04 with EVO05, and EVO11 with EVO12. The boundaries are kept and the content is differentiated.
3. Confirm the Evolution field behaviours listed above, and decide whether to keep the name "SQL Server Reporting Services".
4. Confidentiality judgement on Ep08 and Ep12 (patterns, not identifiers).
5. Challenger voice not chosen; no narration run before Flavio picks.
6. `gate_v3.py` must be run after the first render. The cue-level equivalents pass.
