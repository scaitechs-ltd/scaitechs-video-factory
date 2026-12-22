# Round 2 and consistency patches: applied (22 Dec 2026)

Applied by the patch-apply agent on branch content-v4. Previews only; nothing is published.
Sources: `/home/claude/rewrite/<series>/ROUND2_PATCH.md` (round-2 and the appended "Consistency patches" sections), rules in `/home/claude/rewrite/CANON.md` (unchanged for over 10 minutes before applying).

Method: every find string was checked to match exactly once in its target before any write (132 of 132 matched). Spoken patches went into `narration.md` and the same sentence in `scenecues.md`; cue-only patches into `scenecues.md`. Each series' own regenerator/checker was then run on a scratch copy and the regenerated spoken text compared word for word with the patched `narration.md` (identical for every episode). For Ada and Mei (nt_ada_mei) `src.txt` was patched too and the episodes rebuilt with `_tools/build.py` (the template's internal notes naming the owner were removed after the build, so no presenter-facing "Flavio" returns).

Round-2 improved `article.md` copied into `episodes/<key>/v4/article.md` for all 69 episodes.

## Patches applied

| Series | Episode | Patch | File | Word change |
|---|---|---|---|---|
| mas92 | mas92_ep05 | ep05-1 challenger | narration.md | +7 |
| mas92 | mas92_ep05 | ep05-1 challenger | scenecues.md | +7 |
| mas92 | mas92_ep05 | ep05-2 answer | narration.md | +11 |
| mas92 | mas92_ep05 | ep05-2 answer | scenecues.md | +11 |
| mas92 | mas92_ep05 | ep05-3 card Z32 | scenecues.md | -1 |
| mas92 | mas92_ep02 | ep02 NVL accuracy | narration.md | +2 |
| mas92 | mas92_ep02 | ep02 NVL accuracy | scenecues.md | +2 |
| mas92 | mas92_ep03 | ep03 roadmap open loop | narration.md | +10 |
| mas92 | mas92_ep03 | ep03 roadmap open loop | scenecues.md | +10 |
| mas92 | mas92_ep06 | ep06 synthetic beat (B) | narration.md | +34 |
| mas92 | mas92_ep06 | ep06 synthetic beat (B) | scenecues.md | +34 |
| mas92 | mas92_ep00 | ep00 trailer repeat (B) | narration.md | -3 |
| mas92 | mas92_ep00 | ep00 trailer repeat (B) | scenecues.md | -3 |
| mas92 | mas92_ep09 | C-mas92-1 end card | scenecues.md | +8 |
| integration | a2_int_ep02 | ep02-1 Kafka race (P1) | narration.md | +44 |
| integration | a2_int_ep02 | ep02-1 Kafka race (P1) | scenecues.md | +44 |
| integration | a2_int_ep02 | ep02-2 Kafka wording (P1) | narration.md | -3 |
| integration | a2_int_ep02 | ep02-2 Kafka wording (P1) | scenecues.md | -3 |
| integration | a2_int_ep02 | ep02-3 filter (P2) | narration.md | +12 |
| integration | a2_int_ep02 | ep02-3 filter (P2) | scenecues.md | +12 |
| integration | a2_int_ep03 | ep03-1 keys (P1) | narration.md | +33 |
| integration | a2_int_ep03 | ep03-1 keys (P1) | scenecues.md | +33 |
| integration | a2_int_ep04 | ep04-1 columns (P1) | narration.md | +23 |
| integration | a2_int_ep04 | ep04-1 columns (P1) | scenecues.md | +23 |
| integration | a2_int_ep04 | ep04-2 test/prod (P1) | narration.md | +20 |
| integration | a2_int_ep04 | ep04-2 test/prod (P1) | scenecues.md | +20 |
| integration | a2_int_ep04 | ep04-3 a fifth (P2) | narration.md | +6 |
| integration | a2_int_ep04 | ep04-3 a fifth (P2) | scenecues.md | +6 |
| integration | a2_int_ep04 | ep04-4 keys retired (P2) | narration.md | +10 |
| integration | a2_int_ep04 | ep04-4 keys retired (P2) | scenecues.md | +10 |
| integration | a2_int_ep05 | ep05-1 effort (P1) | narration.md | +9 |
| integration | a2_int_ep05 | ep05-1 effort (P1) | scenecues.md | +9 |
| integration | a2_int_ep05 | ep05-2 rehearse twice (P1) | narration.md | +19 |
| integration | a2_int_ep05 | ep05-2 rehearse twice (P1) | scenecues.md | +19 |
| integration | a2_int_ep00 | C-int-1 end card | scenecues.md | +9 |
| ai92 | ai92_ep05 | P1 scorecard greens | narration.md | +9 |
| ai92 | ai92_ep05 | P1 scorecard greens | scenecues.md | +9 |
| ai92 | ai92_ep05 | P1 cue S29 | scenecues.md | +3 |
| ai92 | ai92_ep05 | P2 run-hour | narration.md | +0 |
| ai92 | ai92_ep05 | P2 run-hour | scenecues.md | +0 |
| ai92 | ai92_ep05 | P2 cue S37 motion | scenecues.md | +0 |
| ai92 | ai92_ep05 | P2 cue S37 payload | scenecues.md | +0 |
| ai92 | ai92_ep04 | P3 hook (nr) | narration.md | +14 |
| ai92 | ai92_ep04 | P3 hook (sc, new step cue) | scenecues.md | +31 |
| ai92 | ai92_ep04 | P3 payoff Part 4 | narration.md | +6 |
| ai92 | ai92_ep04 | P3 payoff Part 4 | scenecues.md | +6 |
| ai92 | ai92_ep06 | P4 standby visits | narration.md | +8 |
| ai92 | ai92_ep06 | P4 standby visits | scenecues.md | +8 |
| ai92 | ai92_ep06 | P4 cue S23 step 3 | scenecues.md | +9 |
| ai92 | ai92_ep02 | P5 forty to four | narration.md | +0 |
| ai92 | ai92_ep02 | P5 forty to four | scenecues.md | +0 |
| ai92 | ai92_ep07 | P6 companion teaser | narration.md | +5 |
| ai92 | ai92_ep07 | P6 companion teaser | scenecues.md | +5 |
| ai92 | ai92_ep04 | C-ai92-1 OpenShift | narration.md | +13 |
| ai92 | ai92_ep04 | C-ai92-1 OpenShift | scenecues.md | +13 |
| evom | a2_evom_ep03 | P1 clients | narration.md | +0 |
| evom | a2_evom_ep03 | P1 clients | scenecues.md | +0 |
| evom | a2_evom_ep04 | P2 support clock trim (sc) | scenecues.md | -42 |
| evom | a2_evom_ep04 | P2 support clock trim (nr) | narration.md | -42 |
| evom | a2_evom_ep07 | P3 open loop | narration.md | +20 |
| evom | a2_evom_ep07 | P3 open loop | scenecues.md | +20 |
| evom | a2_evom_ep07 | C-evom-1 support dates (nr) | narration.md | -10 |
| evom | a2_evom_ep07 | C-evom-1 (sc a) | scenecues.md | -12 |
| evom | a2_evom_ep07 | C-evom-1 (sc b) | scenecues.md | +9 |
| evom | a2_evom_ep07 | C-evom-1 (sc c) | scenecues.md | -7 |
| evo | evo_ep05 | 1 Power BI pointer (A) | narration.md | +6 |
| evo | evo_ep05 | 1 Power BI pointer (A) | scenecues.md | +6 |
| evo | evo_ep12 | 2 series-end teaser (A) | narration.md | +2 |
| evo | evo_ep12 | 2 series-end teaser (A) | scenecues.md | +2 |
| evo | evo_ep10 | 3 hook a (B) | narration.md | -7 |
| evo | evo_ep10 | 3 hook a (B) | scenecues.md | -7 |
| evo | evo_ep10 | 3 hook b (B) | narration.md | -6 |
| evo | evo_ep10 | 3 hook b (B) | scenecues.md | -6 |
| evo | evo_ep08 | 4 decimals (B) | narration.md | -2 |
| evo | evo_ep08 | 4 decimals (B) | scenecues.md | -2 |
| evo | evo_ep07 | 5 open loop (C) | narration.md | +20 |
| evo | evo_ep07 | 5 open loop (C) | scenecues.md | +20 |
| evo | evo_ep09 | 6 open loop (C) | narration.md | +19 |
| evo | evo_ep09 | 6 open loop (C) | scenecues.md | +19 |
| sup | sup_ep01 | E01-1 IBM support (accuracy) | narration.md | +12 |
| sup | sup_ep01 | E01-1 IBM support (accuracy) | scenecues.md | +12 |
| sup | sup_ep01 | E01-1 cue S47 | scenecues.md | +3 |
| sup | sup_ep01 | E01-2 open loop | narration.md | +15 |
| sup | sup_ep01 | E01-2 open loop | scenecues.md | +15 |
| sup | sup_ep02 | E02-1 roadmap payoff | narration.md | +10 |
| sup | sup_ep02 | E02-1 roadmap payoff | scenecues.md | +10 |
| sup | sup_ep03 | E03-1 second cause | narration.md | +13 |
| sup | sup_ep03 | E03-1 second cause | scenecues.md | +13 |
| sup | sup_ep04 | E04-1 IBM support (accuracy) | narration.md | +2 |
| sup | sup_ep04 | E04-1 IBM support (accuracy) | scenecues.md | +2 |
| sup | sup_ep04 | E04-1 cue S48 | scenecues.md | +3 |
| sup | sup_ep05 | E05-1 hold the list | narration.md | +23 |
| sup | sup_ep05 | E05-1 hold the list | scenecues.md | +23 |
| sup | sup_ep02 | C-sup-1 Power BI repeat | narration.md | -5 |
| sup | sup_ep02 | C-sup-1 Power BI repeat | scenecues.md | -5 |
| nt_mark | a2_nt01 | P1 extended support (HIGH) | narration.md | +32 |
| nt_mark | a2_nt01 | P1 extended support (HIGH) | scenecues.md | +32 |
| nt_mark | a2_nt01 | P2 hook numbers | narration.md | -6 |
| nt_mark | a2_nt01 | P2 hook numbers | scenecues.md | -6 |
| nt_mark | a2_nt01 | P3 roadmap open loop | narration.md | +20 |
| nt_mark | a2_nt01 | P3 roadmap open loop | scenecues.md | +20 |
| nt_mark | a2_nt18 | P4 thanks | narration.md | +14 |
| nt_mark | a2_nt18 | P4 thanks | scenecues.md | +14 |
| nt_mark | a2_nt15 | C-nt-1 SFG20 (spoken) | narration.md | +0 |
| nt_mark | a2_nt15 | C-nt-1 SFG20 (spoken) | scenecues.md | +0 |
| nt_mark | a2_nt15 | C-nt-1 cue motion | scenecues.md | -3 |
| nt_mark | a2_nt15 | C-nt-1 cue payload | scenecues.md | -1 |
| nt_mark | a2_nt17 | C-nt-2 SFG20 (spoken) | narration.md | +6 |
| nt_mark | a2_nt17 | C-nt-2 SFG20 (spoken) | scenecues.md | +6 |
| nt_mark | a2_nt17 | C-nt-2 cue motion | scenecues.md | +2 |
| nt_mark | a2_nt17 | C-nt-2 cue kinetic | scenecues.md | +2 |
| nt_mark | a2_nt17 | C-nt-2 cue payload | scenecues.md | +2 |
| nt_ada_mei | nt_10 | A1 drift check open loop | narration.md | +17 |
| nt_ada_mei | nt_10 | A1 drift check open loop | scenecues.md | +17 |
| nt_ada_mei | nt_20 | A2 challenger promise | narration.md | +23 |
| nt_ada_mei | nt_20 | A2 challenger promise | scenecues.md | +23 |
| nt_ada_mei | nt_08 | A3 pair 1 (optional) | narration.md | +25 |
| nt_ada_mei | nt_08 | A3 pair 1 (optional) | scenecues.md | +25 |
| nt_ada_mei | nt_08 | A3 pair 2 (optional, delete) | narration.md | -17 |
| nt_ada_mei | nt_08 | A3 pair 2 (optional, delete) | scenecues.md | -17 |
| nt_ada_mei | nt_07 | B nt_07 end card | scenecues.md | +5 |
| nt_ada_mei | nt_22 | C-ada-1 spoken pointer | narration.md | +5 |
| nt_ada_mei | nt_22 | C-ada-1 spoken pointer | scenecues.md | +5 |
| nt_ada_mei | nt_22 | C-ada-1 end card | scenecues.md | -1 |
| nt_ada_mei | nt_23 | C-ada-2 teaser | narration.md | +5 |
| nt_ada_mei | nt_23 | C-ada-2 teaser | scenecues.md | +5 |
| nt_ada_mei | nt_23 | C-ada-3 end card | scenecues.md | +2 |
| nt_ada_mei | nt_24 | C-ada-4 teaser | narration.md | +0 |
| nt_ada_mei | nt_24 | C-ada-4 teaser | scenecues.md | +0 |
| nt_ada_mei | nt_24 | C-ada-5 end card | scenecues.md | +0 |
| nt_ada_mei | nt_24 | C-ada-6 title (sc) | scenecues.md | -1 |
| nt_ada_mei | nt_24 | C-ada-6 title (nr header) | narration.md | -1 |

## Extra fixes needed so the scene-cue gates still pass (no change to the spoken words)

- **mas92_ep06**: the new synthetic beat (+37 words) left the pitfall scene W15 still for 14.4 s (gate: 12 s). Added counter cue `W15b` (T08 metric, "14 asked. 11 exposed."), the reviewer's optional visual. Gate passes.
- **a2_nt18**: the new thank-you lines put 7.6 s of speech on kinetic card S45b (gate: 6.5 s). Added credit cue `S45a` (T08 metric, "MxLoader: free, by Bruno Portaluri") for the first two sentences; S45b keeps "Thank you, Bruno." Checker RESULT: PASS.
- **nt_20**: the new promise line put 12.8 s of speech on kinetic card S12 (gate fail). Added slide cue `S12b` (pip, "One line decides it") for the new sentence. The id is S12b so later cue ids, and the stock photos keyed to them, do not move. (A rebuild from src.txt would renumber the cues after S12, so nt_20's outputs were edited directly; src.txt carries the same text.)
- **nt_10**: the optional roadmap card text was applied: 7th stop "Clean-up, and the ten-minute drift check".

## Not applied

| Series | Episode | Item | Why |
|---|---|---|---|
| evo | evo_ep10 | 3 optional S02 cue text | optional; reviewer says the current text can stay |
| evo | evo_ep07 | 5 optional kinetic beat on S05 | optional visual; no new cue added (line runs over the existing route scene) |
| evo | evo_ep12 | C-evo-1 | marked SKIP by the consistency reviewer: duplicates round-2 patch 2 |
| nt_mark | a2_nt01 | P1 optional S11 steps insert | optional on-screen change; not applied to keep S11 beats unchanged |
| nt_ada_mei | nt_24 | A4 fire-door teaser | superseded by C-ada-4 to C-ada-6 (Building Safety not approved) |
| nt_ada_mei | nt_23 | B table row nt_23 | superseded by C-ada-3 |
| nt_ada_mei | nt_24 | B table row nt_24 | superseded by C-ada-5 |
| mas92 | mas92_ep06 | optional 14 -> 11 counter cue | optional visual; line runs over the existing scene |

## Re-narration

Spoken text changed in 38 episodes; SSML rebuilt only for them with `tools/v4_narration.py build` (all pass: no "Flavio", presenter intro correct, parts parse):

a2_evom_ep03, a2_evom_ep04, a2_evom_ep07, a2_int_ep02, a2_int_ep03, a2_int_ep04, a2_int_ep05, a2_nt01, a2_nt15, a2_nt17, a2_nt18, ai92_ep02, ai92_ep04, ai92_ep05, ai92_ep06, ai92_ep07, evo_ep05, evo_ep07, evo_ep08, evo_ep09, evo_ep10, evo_ep12, mas92_ep00, mas92_ep02, mas92_ep03, mas92_ep05, mas92_ep06, nt_08, nt_10, nt_20, nt_22, nt_23, nt_24, sup_ep01, sup_ep02, sup_ep03, sup_ep04, sup_ep05

End-card text only (no re-narration; re-render with the existing audio): a2_int_ep00, mas92_ep09, nt_07.

## Checks after applying

- No "Flavio" in any v4 narration.md or SSML (the end-card author credit is not spoken).
- CANON: no narration still says Extended Support can be bought, "no calendar date", "public trackers", "under forecast"; SFG20 "15% fully accurate" is now only in evo_ep03 and nt_24; "four failures in a row" only in sup_ep01 and sup_ep05; no spoken Building Safety pointer.
- Flag for review (not changed, no reviewed patch exists): a2_evom_ep01 says Extended Support was offered "only to systems on 7.6.1.3 or later" and does not say the same condition applies to Sustained Support. CANON asks that 7.6.1.3 be treated as a prerequisite for both.
- Runtimes (150 wpm + 20 s end card) all stay inside 12:30-14:30 (trailer mas92_ep00 4:01). evo_ep10 speech is 12:44, just under the evo series' own 12:45 speech floor, at 13:04 with the end card.
