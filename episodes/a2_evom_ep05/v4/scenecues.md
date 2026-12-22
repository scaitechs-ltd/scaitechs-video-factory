---
title: a2_evom_ep05 scene-cue script v4.0 (Visual Standard v3 engine)
series: "Maximo to MRI Evolution migration"
episode_title: "Ten thousand in, ten thousand out, four hundred wrong"
presenter: Mark
clearance: public
author: Flavio Negri
standard: SCAITECHS Video Visual Standard v3 (engine branch visual-v3-engine)
identity: "hero diagram = ledger waterfall; opening = twin odometers that agree, then split; motif = ledger grid; accent = reconciliation green #2E7D32 with defect red #C62828"
---

# Ten thousand in, ten thousand out, four hundred wrong

## How to read this file

- Same format as MAS92_Ep00_SceneCues_v3.1: a scene cue opens a scene that lasts until the next cue; `[[+ ...]]` is a build step aligned to the first word after it. Cues are stripped before TTS.
- Speakers: `MARK` (AI-generated presenter), `CHALLENGER` (placeholder; voice and name for Flavio to confirm).
- Every scenario is synthetic and carries the on-screen tag "Synthetic example" (shown once per scene, never spoken more than once per episode).
- SQL panels carry the label "Illustrative, confirm for your release". DB2, ORACLE, SQL SERVER in capitals on screen. No episode numbers on screen.
- Asset policy: Pexels, Pixabay or Unsplash only; no logos, no recognisable people, no real client sites; no AI imitation of product screens (MRI Evolution screens are drawn as neutral wireframes labelled "Illustrative layout").

---

## 0. Cold open

[[H01 hook_burst | id=S01 | text="10,000 out. 10,000 in." | motion="two odometers spin up side by side and stop on 10,000 together; a green tick stamps; at 3.2 s the tick cracks and a red counter '400' punches in between them" | beats=0.8;1.6;2.4;3.2 | sfx=whoosh | est="0:00-0:05" | family=drawn]]
**MARK:** Ten thousand work orders out of Maximo. Ten thousand tasks into MRI Evolution. Perfect counts.
[[K01 kinetic | id=S02 | layout=kt_center | text="Four hundred wrong." | motion="words slam in one by one, red underline draws" | sfx=tick | family=drawn]]
And four hundred of them are wrong.
[[P01 photo | layout=photo_full | pip=true | photo="Full-bleed: building-management control room with screens, people out of focus, no logos; Mark PiP name card bottom right" | kw="control room screens building management; operations centre monitors" | src="Pexels or Pixabay" | id=S03 | lower_third="Mark · AI-generated presenter · SCAITECHS Academy (4 s)" | text="Reconciliation that proves it" | motion="name card slides in; AI label pulses once" | beats=0.5;2.0 | fallback="drawn illustration in house style: control room with wall screens, gentle parallax" | family=photo]]
I'm Mark, an AI-generated presenter. MRI Software isn't affiliated with SCAITECHS; we name MRI Evolution only as the target of a migration.
[[R01 timeline | id=S04 | layout=roadmap_rail | text="What you'll get" | steps="Why counts lie; The ledger; The hidden bug; Fingerprints; What FM checks; Evidence without a login" | motion="rail draws left to right; six stations pop on the spoken word" | beats=0.6;1.4;2.2;3.0;3.8;4.6 | family=drawn]]
In the next twelve minutes: why counts lie, the ledger that doesn't, a query bug that hides records, fingerprints, the checks a facilities team really cares about, and how to prove all of it when you can't log in to the target database.

---

## 1. Why counts lie

[[CW chapter_wipe | id=S05 | chapter=1 | text="Why counts lie" | hold=0.6 | sfx=whoosh | motion="0.6 s ledger-grid wipe, green" | family=transition]]
[[PH photo | id=S06 | layout=photo_full | tag="Synthetic example" | text="A private hospital group · dry run two" | photo="Full-bleed: hospital plant room corridor with pipework, no people, no signage" | kw="hospital plant room pipes; boiler room corridor" | src="Pexels or Pixabay" | motion="Ken Burns 100 to 107%" | fallback="drawn illustration in house style: hospital plant room corridor with pipework, gentle parallax" | family=photo]]
**MARK:** Let me tell you how it happens, with a synthetic but very typical case. A private hospital group is on its second dry run.
[[+ step=2 | motion="cut to a second framing of the same subject (tighter crop, slow push continues); caption updates to the phrase just spoken"]]
Sunday night, the extract log says ten thousand work orders left Maximo. Monday morning, the export from MRI Evolution says ten thousand tasks arrived.
[[A01 slide | layout=v1_flow | slide_style="version-1 box-and-arrow slide, animated: boxes enter left to right, arrows draw, highlight bar follows the narration" | id=S07 | text="Two errors, one balance" | motion="left stack of 10,000 blocks; 200 blocks fade out on the left (grey ghosts); 200 duplicate blocks drop in on the right, outlined red; the totals stay equal" | beats=1.0;3.0;5.0;7.0 | family=slide]]
What nobody could see yet: a batch had timed out and been re-run, so two hundred tasks were loaded twice.
[[+ step=2 | motion="ghost blocks labelled 'never extracted' glow grey"]]
And two hundred other work orders had never left the source. They weren't excluded. They weren't rejected. They were simply gone.
[[+ step=3 | motion="the two 200s slide together and cancel; the equals sign turns amber"]]
Two errors of the same size, cancelling out.
[[PX101 broll | id=SP101 | layout=photo_full | text="The counts were perfect, and the…" | broll="Engineer in hi-vis checking an air-handling unit, face turned away or out of frame" | kw="engineer hvac maintenance back view; technician air handling unit" | src="Pexels, Pixabay or Unsplash" | motion="slow Ken Burns 100 to 107%" | fallback="drawn illustration in house style: Engineer in hi-vis checking an air-handling unit, gentle parallax" | family=photo]]
The counts were perfect, and the migration was wrong.
[[K02 kinetic | id=S08 | layout=kt_stack | text="Lost? · Invented? · Changed?" | motion="three words stack, each with an icon: hole, copy, pencil" | sfx=tick | family=drawn]]
So reconciliation has to prove three things. Nothing was lost. Nothing was invented. Nothing was changed by accident.
[[+ step=2 | motion="key phrase of the sentence punches in, replacing the previous words"]]
A row count can't prove any of them on its own. And remember, this kind of move is selective by design.
[[+ step=3 | motion="key phrase of the sentence punches in, replacing the previous words"]]
Closed work, paid invoices, superseded order revisions and disposed assets stay behind in Maximo. So rows out will never equal rows in, and it shouldn't.
[[+ step=4 | motion="key phrase of the sentence punches in, replacing the previous words"]]
The question isn't whether the numbers match. It's whether every single record can say where it went.

---

## 2. The ledger

[[CW chapter_wipe | id=S09 | chapter=2 | text="The ledger" | hold=0.6 | sfx=whoosh | family=transition]]
[[A02 architecture | id=S10 | layout=arch_iso | text="Five equations" | motion="ledger equation builds term by term, each term a coloured block snapping into place" | beats=1.0;3.0;5.0;7.0;9.0 | family=drawn]]
**MARK:** The tool for this is a ledger: a small table in your staging database, and five equations per object, per site, per dry run.
[[+ step=2 | motion="highlight moves to the element just named; next label slides in"]]
First: source total equals in scope, plus excluded by a numbered rule, plus one more bucket I'll come back to, called unmapped.
[[+ step=3 | motion="E2 and E3 blocks snap below"]]
Second: in scope equals extracted plus rejected. Third: extracted equals loaded plus load exceptions.
[[+ step=4 | motion="E4 and E5 complete the stack; E5 has an archive-box icon"]]
Fourth: loaded equals verified plus defects.
[[PX102 broll | id=SP102 | layout=photo_full | text="And fifth, at retirement: everything at…" | broll="Server racks with blue light, slow dolly, no brand" | kw="server racks blue light data centre" | src="Pexels, Pixabay or Unsplash" | motion="slow Ken Burns 100 to 107%" | fallback="drawn illustration in house style: Server racks with blue light, gentle parallax" | family=photo]]
And fifth, at retirement: everything at the freeze equals everything in the archive, each record tagged with its bucket.
[[+ step=2 | motion="cut to a second framing of the same subject (tighter crop, slow push continues); caption updates to the phrase just spoken"]]
Keep this ledger in a table, not a spreadsheet: one row per run, object, site, stage and bucket, and a column called evidence reference that names the query or the export file behind every number.
[[C01 chart | id=S11 | layout=chart_waterfall | tag="Synthetic example" | text="48,210 rows · 25 owners" | motion="waterfall: 48,210 falls to 2,215 in two steps; three thin red slivers peel off; tray labelled '25 records, 25 owners'" | beats=1.0;2.5;4.0;5.5 | sfx=tick | family=drawn]]
Here's one site in a dry run. Forty-eight thousand work orders in the source. Forty thousand are history. Six thousand are finished. About two thousand two hundred are in scope.
[[+ step=2 | motion="red slivers 14, 9, 2 labelled"]]
[[PH photo | id=S11b | layout=photo_frame | text="25 records, 25 owners" | photo="Framed: clipboard with a printed checklist on a plant-room desk, no names legible" | kw="clipboard checklist desk; inspection checklist" | src="Pexels or Unsplash" | motion="Ken Burns 100 to 106%; frame tilts 2 degrees" | fallback="drawn illustration in house style: clipboard with a printed checklist on a plant-room desk, gentle parallax" | family=photo]]
Fourteen are rejected at a quality gate, nine fail to load, two arrive with the wrong status. All five equations close.
[[K03 kinetic | id=S12 | layout=kt_plate | text="Variance is allowed. Unexplained variance isn't." | motion="plate flips in; 'unexplained' turns red" | family=drawn]]
From forty-eight thousand rows, the steering group sees twenty-five named records, each with an owner.
[[PX103 broll | id=SP103 | layout=photo_split | text="Variance is allowed. Unexplained variance isn't" | broll="Pipework and pumps in a clean plant room, no people" | kw="plant room pumps pipework; mechanical room pipes" | src="Pexels, Pixabay or Unsplash" | motion="slow Ken Burns 100 to 107%" | fallback="drawn illustration in house style: Pipework and pumps in a clean plant room, gentle parallax" | family=photo]]
Variance is allowed. Unexplained variance isn't.

---

## 3. The bug that hides records

[[CW chapter_wipe | id=S13 | chapter=3 | text="The bug that hides records" | hold=0.6 | sfx=whoosh | family=transition]]
[[CH01 challenger | id=S14 | text="If every equation closed, how did two hundred go missing?" | motion="question card; words appear with the voice" | family=drawn]]
**CHALLENGER:** Hang on. If every equation closed, how did two hundred work orders go missing?
[[CD01 code | id=S15 | layout=code_editor | lang=sql | label="Illustrative, confirm for your release" | text="The pattern everyone copies" | motion="editor types the CROSS APPLY status lookup; 'CROSS APPLY' highlights red at beat 2" | beats=1.5;3.5 | family=drawn]]
**MARK:** Because the query that decided their scope lost them before the ledger ever saw them.
[[PX104 broll | id=SP104 | layout=photo_split | text="Maximo shows users a status, but…" | broll="Building-management control room with screens, people out of focus, no logos" | kw="control room screens building management; operations centre monitors" | src="Pexels, Pixabay or Unsplash" | motion="slow Ken Burns 100 to 107%" | fallback="drawn illustration in house style: Building-management control room with screens, gentle parallax" | family=photo]]
Maximo shows users a status, but the meaning lives in the synonym domain, in a column called max value.
[[+ step=2 | motion="cut to a second framing of the same subject (tighter crop, slow push continues); caption updates to the phrase just spoken"]]
Synonyms can be global, per organisation or per site, so a common pattern picks the most specific synonym row with a cross apply and a top one.
[[PF01 slide | layout=v1_pitfall | slide_style="multi-box slide in the version-1 house style (boxes, arrows, highlight bar), animated: boxes enter one by one on the spoken word, highlight moves to the item being named, boxes slide or scale" | id=S16 | text="No synonym row → no work order" | motion="card shakes; flips to show a work order sliding off the edge of the result grid" | sfx=tick | family=slide]]
Cross apply behaves like an inner join. If a work order's status has no matching synonym row, for example a synonym defined for a different site, or one deleted years ago, that work order vanishes.
[[+ step=2 | motion="highlight bar moves to the next box; the box just named scales up slightly"]]
Not in scope, not excluded. Gone from the extract and from the ledger, so every equation still balances.
[[+ step=3 | motion="highlight bar moves to the next box; the box just named scales up slightly"]]
How does a status end up with no synonym? More often than you'd think. A site-level synonym that was only ever created for one site.
[[+ step=4 | motion="highlight bar moves to the next box; the box just named scales up slightly"]]
A value written years ago by an integration or a bulk load that skipped validation. A synonym retired after a process change, while old records kept the value.
[[CD02 code_diff | id=S17 | layout=code_swap | lang=sql | label="Illustrative, confirm for your release" | text="Outer apply + an 'unmapped' bucket" | motion="CROSS becomes OUTER; a new first CASE line types in: WHEN maxvalue IS NULL THEN 'UNMAPPED-STATUS'" | beats=1.5;3.0;4.5 | family=drawn]]
The fix is two changes. Use outer apply, so the work order stays even when no synonym matches.
[[+ step=2 | motion="highlight moves to the changed line being described"]]
Then make the first line of the case expression an unmapped-status bucket, before history, before anything, so every one of them surfaces.
[[+ step=3 | motion="highlight moves to the changed line being described"]]
Why first? Because an unmapped status is a defect wherever it sits, even on a record that's history.
[[+ step=4 | motion="highlight moves to the changed line being described"]]
You want to see all of them, hand the list to the data owner, and let them decide: map it, or exclude it with a numbered rule.
[[+ step=5 | motion="highlight moves to the changed line being described"]]
Either way, the bucket empties for a reason you can show.
[[CK01 slide | layout=v1_checklist | slide_style="multi-box slide in the version-1 house style (boxes, arrows, highlight bar), animated: boxes enter one by one on the spoken word, highlight moves to the item being named, boxes slide or scale" | id=S18 | text="Two gates" | items="Gate A: unmapped bucket = 0; Gate B: raw table count = bucketed count" | motion="items tick on the spoken word; progress ring fills" | family=slide]]
Then add two gates. Gate A: the unmapped bucket must be empty before an extract is accepted. Gate B: count the source total from the raw work order table, not from the view, and compare.
[[+ step=2 | motion="highlight bar moves to the next box; the box just named scales up slightly"]]
If the total comes from the same query as the buckets, anything that query loses is lost from both sides of the equation.
[[K04 kinetic | id=S19 | layout=kt_block | text="Count the total from the raw table." | motion="block text, the word 'raw' underlined green" | sfx=tick | family=drawn]]
That single rule would have caught the hospital's two hundred on the first run. Purchase orders need the same fix, with one extra trap: a not-in filter silently drops nulls too, so let the nulls in on purpose.
[[+ step=2 | motion="key phrase of the sentence punches in, replacing the previous words"]]
On DB2 the same idea is a left outer join lateral, and on ORACLE twelve and later it's outer apply again.
[[+ step=3 | motion="key phrase of the sentence punches in, replacing the previous words"]]
Check the syntax on your own release before you trust it.

---

## 4. Fingerprints and three directions

[[CW chapter_wipe | id=S20 | chapter=4 | text="Fingerprints" | hold=0.6 | sfx=whoosh | family=transition]]
[[PH photo | id=S20b | layout=photo_full | text="The other two hundred" | photo="Full-bleed: two identical paper files side by side on a desk, top-down, no text legible" | kw="duplicate documents desk top view" | src="Pexels or Unsplash" | motion="Ken Burns 100 to 105%; a red outline draws around the second file" | fallback="drawn illustration in house style: two identical paper files side by side on a desk, gentle parallax" | family=photo]]
**MARK:** Now the other two hundred, the duplicates.
[[MG01 migration_path | id=S21 | layout=lanes | text="Three directions" | steps="Source to target; Target to source; Excluded to archive" | motion="three lanes light one after another; tokens travel and a duplicate token bounces back red in lane 2" | beats=1.0;3.0;5.0 | family=drawn]]
Reconcile in three directions. Source to target: did every in-scope record arrive?
[[+ step=2 | motion="lane 2 lights; red duplicate token"]]
Target to source: did anything arrive with no legacy key, or with the same key twice? That query takes seconds, and it finds a re-run batch immediately.
[[+ step=3 | motion="lane 3 lights; archive box"]]
Excluded to archive: is every excluded key safe in the archive? Which means your exclusion register must store keys, not just counts.
[[+ step=4 | motion="highlight moves to the element just named; next label slides in"]]
Keys are also how you answer the first engineer who asks, on day two, where their job has gone.
[[+ step=5 | motion="highlight moves to the element just named; next label slides in"]]
With keys, that's a five-second lookup: excluded by work-order rule one, completed in March, safe in the archive.
[[BR01 broll | id=S22 | layout=photo_split | text="Same fields, same hash" | broll="Close-up: fingerprint scanner glass, abstract, no hands" | kw="fingerprint abstract macro" | src="Pexels or Pixabay" | motion="Ken Burns 100 to 106%; right half shows two hash strings typing in and matching" | fallback="drawn illustration in house style: fingerprint scanner glass, gentle parallax" | family=photo]]
Counts and keys prove existence. Fingerprints prove content. Take the mapped fields of a record, status, building, priority, fault code, cost code, due date, normalise them, join them with a separator and hash them.
[[+ step=2 | motion="cut to a second framing of the same subject (tighter crop, slow push continues); caption updates to the phrase just spoken"]]
Do the same on the target export.
[[M01 metric | id=S23 | layout=metric_dots | tag="Synthetic example" | text="1% sample every dry run · 100% at rehearsal" | motion="a grid of 100 dots; one turns green per dry run; at rehearsal all fill" | beats=1.0;2.5;4.0 | family=drawn]]
Hashes differ, content differs. Normalise first: trailing spaces, line breaks and date formats cause most false alarms. And replace every empty field with an empty string before you join them.
[[+ step=2 | motion="highlight moves to the element just named; next label slides in"]]
On SQL SERVER, the function that joins with a separator quietly skips empty fields, separator and all. So a job with no priority and fault code F1 hashes exactly like a job with priority F1 and no fault code.
[[+ step=3 | motion="highlight moves to the element just named; next label slides in"]]
Two different records, one fingerprint, and the check you trusted is blind. On big objects, hash a one percent sample every dry run, and everything on the final rehearsal.
[[+ step=4 | motion="highlight moves to the element just named; next label slides in"]]
In the hospital's case, a sample that size would have flagged the duplicates too: join one source key to the target and you get two rows back, so the sample shows the duplicates within minutes.
[[+ step=5 | motion="highlight moves to the element just named; next label slides in"]]
One mismatch is a curiosity. Twenty in a one percent sample is a pattern, and patterns get a root cause before the next dry run.

---

## 5. What a facilities team checks

[[CW chapter_wipe | id=S24 | chapter=5 | text="What a facilities team checks" | hold=0.6 | sfx=whoosh | family=transition]]
[[PH photo | id=S25 | layout=photo_band | text="Help desk, finance, planners" | photo="Wide: modern facilities help-desk office with screens, people out of focus or from behind" | kw="help desk office screens; operations centre" | src="Pexels or Unsplash" | motion="slow pan left to right" | fallback="drawn illustration in house style: modern facilities help-desk office with screens, gentle parallax" | family=photo]]
**MARK:** Generic migration checklists stop at counts and statuses. A UK facilities team runs on four more things, and each one deserves its own check.
[[X01 slide | layout=v1_matrix | slide_style="multi-box slide in the version-1 house style (boxes, arrows, highlight bar), animated: boxes enter one by one on the spoken word, highlight moves to the item being named, boxes slide or scale" | id=S26 | text="Four FM checks" | rows="Open help-desk calls; Cost codes; SFG20 schedules; Fault codes" | cols="Count; Value or date; Coverage" | motion="ticks and crosses build row by row" | beats=1.0;2.5;4.0;5.5 | family=slide]]
First, open help-desk calls. They carry the service-level clock. A call logged on Friday that arrives with Monday's date restarts its targets, and your first month's report flatters you.
[[+ step=2 | motion="highlight bar moves to the next box; the box just named scales up slightly"]]
Reconcile the logged date, not only the count.
[[+ step=3 | motion="row 2 lights"]]
Second, cost codes. Finance won't accept "the total matches". Reconcile open value per cost code, and list everything that landed on a default code because its Maximo general-ledger account had no mapping.
[[+ step=4 | motion="row 3 lights; a red-dot badge 'statutory 100%' appears"]]
Third, SFG20 schedules. Same count and frequency per schedule reference, and statutory schedules at a hundred percent, no exceptions.
[[+ step=5 | motion="highlight bar moves to the next box; the box just named scales up slightly"]]
SFG20 flags statutory tasks in red. A statutory schedule that didn't arrive isn't a data defect. It's a compliance gap, and it belongs on the steering group's first page.
[[+ step=6 | motion="row 4 lights"]]
Fourth, fault codes on open work. Watch for a catch-all code quietly absorbing everything the mapping didn't cover.
[[CN01 counters | id=S27 | layout=metric_cards | tag="Synthetic example" | text="Open PO value" | motion="two cards count up to the same total; a third card shows a difference of 37p ticking in" | beats=1.0;2.5;4.0 | sfx=tick | family=drawn]]
And then there's the thirty-seven pence. Open purchase-order value, twelve hundred lines, out by thirty-seven pence. Easy to call it rounding and move on.
[[CH02 challenger | id=S28 | text="It's 37 pence. Why not just accept it?" | motion="question card; words appear with the voice" | family=drawn]]
**CHALLENGER:** It's thirty-seven pence. Why not just accept it as a tolerance?
[[CP01 slide | layout=v1_comparison | slide_style="multi-box slide in the version-1 house style (boxes, arrows, highlight bar), animated: boxes enter one by one on the spoken word, highlight moves to the item being named, boxes slide or scale" | id=S29 | text="Rounding is a rule, not a tolerance" | left="Maximo: line cost as entered" | right="Target: quantity × unit cost, rounded per line" | motion="split screen; the two formulas merge into one documented rule" | family=slide]]
**MARK:** Because thirty-seven pence is a symptom. The target was recalculating each line and rounding it, while Maximo held the line cost as entered.
[[+ step=2 | motion="highlight bar moves to the next box; the box just named scales up slightly"]]
On a large framework order the same rule moves real money. Either load the line cost explicitly, or write the rounding rule down, apply it to the source side as well, and reconcile to zero against that.

---

## 6. Evidence without a login

[[CW chapter_wipe | id=S30 | chapter=6 | text="Evidence without a login" | hold=0.6 | sfx=whoosh | family=transition]]
[[A03 architecture | id=S31 | layout=arch_flow | text="Export, manifest, staging, ledger" | motion="flow draws: saved list view → CSV with checksum → staging table → ledger row with evidence reference" | beats=1.0;2.5;4.0;5.5 | family=drawn]]
**MARK:** MRI Evolution is normally hosted, and its public service definition describes loading through import templates, then upload and validate. So plan to reconcile from exports, not from a database login.
[[+ step=2 | motion="checksum badge stamps on the CSV"]]
Auditors accept exports when they're reproducible. For every export keep a manifest: the saved list view or report, its filters and columns, who ran it and when, the file's checksum and its row count.
[[+ step=3 | motion="ledger row lights with its evidence reference"]]
[[PH photo | id=S31b | layout=photo_split | text="A number with a reference is evidence" | photo="Split: archive boxes on metal shelving, labelled with blank tags" | kw="archive boxes shelves; records storage" | src="Pexels or Pixabay" | motion="Ken Burns 100 to 107%" | fallback="drawn illustration in house style: archive boxes on metal shelving, gentle parallax" | family=photo]]
Then the ledger row points at that manifest. A number with an evidence reference is evidence. A number without one is an opinion.
[[K06 kinetic | id=S31c | layout=kt_center | text="Evidence, not opinion." | motion="words punch in; 'opinion' strikes through" | sfx=tick | family=drawn]]
Every record that fails to load gets an entry in a load exception register: the run, the batch, the key, the error, the root cause, and an outcome.
[[+ step=2 | motion="key phrase of the sentence punches in, replacing the previous words"]]
Loaded and verified. Excluded by a new numbered rule, which then runs in the next dry run so the first equation still closes.
[[+ step=3 | motion="key phrase of the sentence punches in, replacing the previous words"]]
Or accepted as a defect, in writing.
[[C02 chart | id=S31d | layout=chart_stack | tag="Synthetic example" | text="Exceptions by root cause, per dry run" | motion="stacked bars for four dry runs shrink; the 'missing value map' segment shrinks fastest" | beats=1.0;2.0;3.0;4.0 | family=drawn]]
Report exceptions by root cause, not by count. Missing value maps, reference data loaded out of order, and dirty source data usually explain most of them.
[[+ step=2 | motion="highlight moves to the element just named; next label slides in"]]
The trend across dry runs is the honest progress measure: if one root cause isn't shrinking, nobody owns it.
[[CK02 slide | layout=v1_checklist | slide_style="multi-box slide in the version-1 house style (boxes, arrows, highlight bar), animated: boxes enter one by one on the spoken word, highlight moves to the item being named, boxes slide or scale" | id=S32 | text="Cut-over weekend: run these first" | items="Counts and gates A and B; Open PO value; Orphans and placeholders; Duplicates; Open help-desk calls" | motion="items tick fast, a stopwatch in the corner shows minutes, not hours" | family=slide]]
On cut-over weekend, run the fast, decisive checks first: counts and both gates, open purchase-order value, orphans pointing at placeholder records, duplicates, and open help-desk calls.
[[+ step=2 | motion="highlight bar moves to the next box; the box just named scales up slightly"]]
They take minutes, and they decide go or no-go.
[[A04 architecture | id=S32b | layout=arch_ladder | text="Who signs what" | steps="Each dry run: migration lead; Go or no-go: data owners, finance, help-desk lead; Retirement: records owner and auditor" | motion="three rungs build bottom to top, a signature stroke on each" | beats=1.0;3.0;5.0 | family=drawn]]
And agree who signs what before the first dry run, not after the last. The migration lead signs each dry run, on closed equations, empty gates and triaged exceptions.
[[+ step=2 | motion="rung 2 lights"]]
Go or no-go is signed by the people who'll live with the data: each data owner, finance for the values, and the help-desk lead for the open calls.
[[+ step=3 | motion="rung 3 lights with an archive icon"]]
And retirement is signed by the records owner, when the fifth equation closes against the archive. That's the subject of the last episode in this series.

---

## 7. Recap

[[CW chapter_wipe | id=S33 | chapter=7 | text="Recap" | hold=0.6 | sfx=whoosh | family=transition]]
[[P02 presenter | id=S34 | slot=[MARK ON SCREEN] | layout=recap_site | text="Key takeaways" | items="Count totals from raw tables; Outer joins + unmapped bucket; Keys, fingerprints, values; Reconcile what FM runs on; Exports with manifests" | motion="recap cards stack beside the name card" | family=drawn]]
**MARK:** So: count your totals from raw tables, never from the query that applies the rules. Look up statuses with outer joins and an unmapped bucket that must be empty.
[[+ step=2 | motion="next recap card or key phrase highlights beside the name card"]]
Prove existence with keys and content with fingerprints.
[[PX105 broll | id=SP105 | layout=photo_frame | text="Reconcile what a facilities team actually…" | broll="Open-plan office at dusk, empty desks, city lights outside" | kw="empty open plan office dusk" | src="Pexels, Pixabay or Unsplash" | motion="slow Ken Burns 100 to 107%" | fallback="drawn illustration in house style: Open-plan office at dusk, gentle parallax" | family=photo]]
Reconcile what a facilities team actually runs on: calls, cost codes, schedules and faults. And make every export reproducible.
[[+ step=2 | motion="cut to a second framing of the same subject (tighter crop, slow push continues); caption updates to the phrase just spoken"]]
If you do just one thing this week, run gate B against your own source: raw count against bucketed count, per site.
[[+ step=3 | motion="cut to a second framing of the same subject (tighter crop, slow push continues); caption updates to the phrase just spoken"]]
If it returns a row, you've just found your own two hundred.
[[K05 kinetic | id=S35 | layout=kt_center | text="Predict day one." | motion="words fade in over a dark frame; a phone icon rings once" | sfx=tick | family=drawn]]
Next time, we'll go looking for trouble before it happens: six queries you can run this week that predict what will break on day one.
[[+ step=2 | motion="key phrase of the sentence punches in, replacing the previous words"]]
And the help desk that nearly drowned on its first Monday.
[[E01 end_card | id=S36 | text="Thanks for watching" | next="Predict day one: six queries before Go-Live" | author="Flavio Negri, SCAITECHS LTD" | ai_notice="Presented by an AI-generated presenter" | disclaimer="Synthetic examples. SCAITECHS LTD accepts no responsibility for errors in calculations, information or advice. MRI Software is not affiliated with SCAITECHS LTD." | hold=20 | family=transition]]
The full article, with every query, is on the SCAITECHS website. Thanks for watching.

---

## Data payloads (YAML, keyed by scene id)

```yaml
data:
  S07: {left_total: 10000, ghosts: 200, duplicates: 200, right_total: 10000, synthetic: true}
  S11:
    synthetic: true
    steps: [{label: "Source", value: 48210}, {label: "History", value: -39880}, {label: "Finished", value: -6115},
            {label: "In scope", value: 2215, total: true}, {label: "Rejected", value: -14}, {label: "Load exceptions", value: -9},
            {label: "Defects", value: -2}, {label: "Verified", value: 2190, total: true}]
  S15:
    code: |
      CROSS APPLY (SELECT TOP 1 s.maxvalue
                   FROM synonymdomain s
                   WHERE s.domainid = 'WOSTATUS' AND s.value = w.status
                     AND (s.siteid = w.siteid OR s.siteid IS NULL)
                   ORDER BY CASE WHEN s.siteid IS NOT NULL THEN 0 ELSE 1 END) st
  S17:
    old: |
      CROSS APPLY (SELECT TOP 1 s.maxvalue ...) st
      CASE WHEN w.historyflag = 1 THEN 'EXCLUDED-HISTORY' ...
    new: |
      OUTER APPLY (SELECT TOP 1 s.maxvalue ...) st
      CASE WHEN st.maxvalue IS NULL THEN 'UNMAPPED-STATUS'
           WHEN w.historyflag = 1   THEN 'EXCLUDED-HISTORY' ...
  S23: {dots: 100, per_dry_run: 1, rehearsal: 100}
  S26:
    rows: ["Open help-desk calls", "Cost codes", "SFG20 schedules", "Fault codes"]
    cols: ["Count", "Value or date", "Coverage"]
    cells: [[tick, tick, tick], [tick, tick, cross], [tick, tick, tick], [tick, cross, tick]]
  S27: {synthetic: true, counters: [{label: "Maximo open PO value", value: 482316.40}, {label: "Target open PO value", value: 482316.03}, {label: "Difference", value: 0.37}], lines: 1214}
```
