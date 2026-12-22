---
title: a2_evom_ep07 scene-cue script v4.0 (Visual Standard v3 engine + 22 Dec addendum)
series: "Maximo to MRI Evolution migration"
episode_title: "Two years later, the insurer called"
presenter: Mark
clearance: public
author: Flavio Negri
standard: SCAITECHS Video Visual Standard v3 (engine branch visual-v3-engine); 22 Dec addendum (families drawn | photo | slide)
identity: "hero diagram = five-year inspection timeline with a dashed cut-over line, grey archive dots left, teal current dots right; opening = ringing phone over warehouse sprinkler pipes; motif = filing-drawer grid; accent = archive slate #455A64 with signal teal"
---

# Two years later, the insurer called

## How to read this file

- Same format as MAS92_Ep00_SceneCues_v3.1. Cues are stripped before TTS; `[[+ ...]]` is a build step on the next word.
- Every scene carries `family=drawn | photo | slide` (chapter wipes and end card = transition). Never more than two scenes in a row from one family. Photo scenes carry a stock query (`kw`) and a drawn `fallback`. `slide` = version-1-style multi-box slide, animated.
- Speakers: `MARK` (AI-generated presenter), `CHALLENGER` (neutral challenger voice).
- Scenarios are synthetic and tagged "Synthetic example" on screen. SQL panels labelled "Illustrative, confirm for your release". No episode numbers on screen.
- Asset policy: Pexels, Pixabay or Unsplash only; no identifiable faces, no logos, no real sites.

---

## 0. Cold open

[[H01 hook_burst | id=S01 | text="Five years of history. One week." | motion="a phone rings over a dark frame; a calendar strip shows five years; at 2.4 s it splits in two halves labelled 'archive' and 'MRI Evolution'" | beats=0.8;1.6;2.4;3.2 | sfx=whoosh | family=drawn]]
**MARK:** Two years after Go-Live, the insurer calls. They want five years of sprinkler inspection history before they'll renew.
[[PH01 photo | id=S02 | layout=photo_full | pip=true | lower_third="Mark · AI-generated presenter · SCAITECHS Academy (4 s)" | tag="Synthetic example" | text="Three years in one place. Two in another." | photo="Full-bleed: cold-storage warehouse aisle with high racking and sprinkler pipes overhead, no people" | kw="cold storage warehouse racking sprinkler pipes" | src="Pexels or Pixabay" | motion="Ken Burns 100 to 108%; Mark PiP bottom right" | family=photo | fallback="drawn illustration in house style: warehouse aisle with racking and sprinkler pipes, gentle parallax"]]
Three of those years are in an archive of the old Maximo. Two are in MRI Evolution. You have one week.
[[+ step=2 | motion="cut to a second framing of the same subject (tighter crop, slow push continues); caption updates to the phrase just spoken"]]
I'm Mark, an AI-generated presenter. MRI Software isn't affiliated with SCAITECHS; we name MRI Evolution only as the target of a migration.
[[R01 timeline | id=S03 | layout=roadmap_rail | text="What you'll get" | steps="Two stories; The support clock; What to keep; Eight steps; History plus current; Switch-off" | motion="rail draws; six stations pop; the last station is a power switch" | beats=0.6;1.4;2.2;3.0;3.8;4.6 | family=drawn]]
This last episode of the series is about everything that stayed behind. How to archive it so you can answer that call in an hour, how to switch Maximo off without losing the things it quietly did for people, and how to prove nothing was lost.

---

## 1. Two stories

[[CW chapter_wipe | id=S04 | chapter=1 | text="Two stories" | hold=0.6 | sfx=whoosh | motion="0.6 s filing-drawer wipe, slate" | family=transition]]
[[BR01 broll | id=S05 | layout=photo_split | tag="Synthetic example" | text="A cold-storage logistics operator" | broll="Wide: forklift lane in a cold-storage warehouse, operator not identifiable, frost on racking" | kw="cold storage warehouse forklift frost" | src="Pexels or Pixabay video" | motion="slow dolly" | family=photo | fallback="drawn illustration in house style: frosty warehouse with racking, gentle parallax"]]
**MARK:** A cold-storage logistics operator moved from Maximo to MRI Evolution. Two years later, its insurer asked for five years of inspection and maintenance history on the sprinkler systems in its three biggest warehouses.
[[A01 architecture | id=S06 | layout=arch_timeline | text="One question, two systems" | motion="five-year timeline; grey inspection dots on the left (archive); teal dots on the right (MRI Evolution); a dashed cut-over line drops between them; one export button lights" | beats=1.0;2.5;4.0;5.5 | family=drawn]]
It took an hour. One business view joined archived work history to current tasks on the sprinkler assets.
[[+ step=2 | motion="legacy-reference chips link grey dots to teal assets"]]
The join worked because the migration had stored a legacy reference on every moved record, in exactly the same format the archive used.
[[+ step=3 | motion="export button pulses"]]
One query, one export, one covering note. The insurer renewed.
[[PH02 photo | id=S07 | layout=photo_frame | text="The email nobody listed" | photo="Framed: fire-safety certificate on a clipboard, text not legible, red pen nearby" | kw="certificate clipboard inspection red pen" | src="Pexels or Unsplash" | motion="Ken Burns 100 to 106%" | family=photo | fallback="drawn illustration in house style: certificate on a clipboard with an expiry stamp, gentle parallax"]]
The same operator was less lucky with something else. For years, a Maximo escalation had emailed the facilities team sixty days before each contractor's fire-safety certificate expired.
[[+ step=2 | motion="cut to a second framing of the same subject (tighter crop, slow push continues); caption updates to the phrase just spoken"]]
Nobody had ever listed it as a process. It was just there.
[[M01 metric | id=S08 | layout=metric_dots | tag="Synthetic example" | text="60 days' warning → 0" | motion="a countdown of 60 dots empties to zero; the last dot turns red 'lapsed'" | beats=1.0;2.5;4.0 | sfx=tick | family=drawn]]
It was switched off at the freeze, with the rest of Maximo. Four months later, a certificate lapsed, and nobody noticed until the contractor's next visit.
[[K01 kinetic | id=S09 | layout=kt_center | text="Keep the data. Keep the behaviour." | motion="two lines punch in; 'behaviour' in teal" | family=drawn]]
Two stories, one lesson. Retiring a system means keeping its data, and keeping the useful things it did for people.

---

## 2. The support clock

[[CW chapter_wipe | id=S10 | chapter=2 | text="The support clock" | hold=0.6 | sfx=whoosh | family=transition]]
[[SL01 slide | id=S11 | layout=v1_timeline | slide_style="version-1 timeline slide: four boxes on a line slide in from the left; a highlight bar moves along; a 'Today' marker drops after the third box" | text="Support for Maximo 7.6.1.x" | boxes="Base support ended 30 September 2025; Extended (7.6.1.3+ only) ended 30 September 2026; Sustained, no new fixes: up to September 2030; Today" | family=slide]]
**MARK:** First, why switching off matters. IBM ended base support for Maximo seven point six point one on the thirtieth of September twenty twenty-five.
[[+ step=2 | motion="highlight bar moves to the next box; the box just named scales up slightly"]]
The one paid year of extended support ended in September twenty twenty-six.
[[+ step=3 | motion="'Today' marker drops after the Extended box; the Sustained box dims"]]
What can remain is sustained support, for up to five years, and only from seven point six point one point three. IBM's last date for any support is September twenty thirty.
[[+ step=4 | motion="highlight bar moves to the next box; the box just named scales up slightly"]]
Sustained means help with known problems and existing fixes, not new ones, so confirm your terms with IBM.
[[+ step=5 | motion="highlight bar moves to the next box; the box just named scales up slightly"]]
Either way, the clock only runs one way.
[[PH03 photo | id=S12 | layout=photo_band | text="'Just in case' is a running server" | photo="Band: old server in a dim rack with a single amber light, no brand" | kw="old server rack amber light dim" | src="Pexels or Pixabay" | motion="slow pan" | family=photo | fallback="drawn illustration in house style: lone server with an amber light, gentle parallax"]]
For retirement planning, the point is simple. An old Maximo kept running "just in case" is an application stack you have to patch and pay for, increasingly without vendor support.
[[+ step=2 | motion="cut to a second framing of the same subject (tighter crop, slow push continues); caption updates to the phrase just spoken"]]
A read-only copy is a bridge, not an archive.
[[K04 kinetic | id=S12b | layout=kt_plate | text="A bridge, not an archive." | motion="plate flips; a small bridge icon draws under the words" | sfx=tick | family=drawn]]
Bridges are fine for a few months after Go-Live, while people still reach for the old screens.
[[+ step=2 | motion="key phrase of the sentence punches in, replacing the previous words"]]
Give the bridge an end date on the day you build it, and put that date in the runbook.
[[+ step=3 | motion="key phrase of the sentence punches in, replacing the previous words"]]
Otherwise the bridge quietly becomes the archive, and you're back to running an unsupported system for years.

---

## 3. What to keep

[[CW chapter_wipe | id=S13 | chapter=3 | text="What to keep" | hold=0.6 | sfx=whoosh | family=transition]]
[[SL02 slide | id=S14 | layout=v1_grid | slide_style="version-1 grid slide: eleven boxes, one per object family, enter row by row; the metadata box flashes when named" | text="What goes into the archive" | boxes="Work history; Help-desk history; Assets and locations; Planned maintenance; Meters; Purchasing and finance; Inventory; Contracts and suppliers; Metadata; Attachments; Audit" | family=slide]]
**MARK:** What goes in? Work history, with labour, materials and work logs. Help-desk history. Assets and locations, with their hierarchies.
[[+ step=2 | motion="highlight bar moves to the next box; the box just named scales up slightly"]]
Planned maintenance. Meter readings. Purchasing and finance. Inventory. Contracts and suppliers. Attachments. And audit trails, where you had them switched on.
[[K02 kinetic | id=S15 | layout=kt_block | text="A code without its meaning is just a number." | motion="block text; 'meaning' underlined" | sfx=tick | family=drawn]]
And one more family people forget: metadata. The synonym domains, the value lists, the classification structure, the failure codes.
[[+ step=2 | motion="key phrase of the sentence punches in, replacing the previous words"]]
Archive a status code without its synonym row, and in five years nobody can read it.
[[CH01 challenger | id=S16 | text="Shouldn't we just keep everything forever?" | motion="question card; words appear with the voice" | family=drawn]]
**CHALLENGER:** Isn't it safer just to keep everything, forever?
[[PH04 photo | id=S17 | layout=photo_full | text="Storage limitation" | photo="Full-bleed: rows of archive boxes on shelving, labels blank" | kw="archive boxes shelving rows" | src="Pexels or Pixabay" | motion="Ken Burns 100 to 107%" | family=photo | fallback="drawn illustration in house style: archive shelving with boxes, gentle parallax"]]
**MARK:** Safer for audits, maybe. Not for people. Labour records, person records and years of free text are full of personal data, and under UK GDPR you keep personal data no longer than you need it.
[[+ step=2 | motion="cut to a second framing of the same subject (tighter crop, slow push continues); caption updates to the phrase just spoken"]]
So agree retention per object family with your records manager, with the legal or business reason written next to each, and minimise names where history doesn't need them.
[[C01 chart | id=S17b | layout=chart_duo | tag="Synthetic example" | text="Retention per object family (years)" | motion="horizontal bars grow: finance 7, statutory inspections 12, work history 6, help-desk calls 3, labour detail 2; each bar gets its reason chip" | beats=1.0;2.0;3.0;4.0 | sfx=tick | family=drawn]]
In a synthetic estate, the answer looked like this. Financial records kept for at least the period your finance team and auditors require.
[[+ step=2 | motion="highlight moves to the element just named; next label slides in"]]
Statutory inspection evidence kept for longer, because insurers and regulators ask years later, as our cold-storage operator found out.
[[+ step=3 | motion="highlight moves to the element just named; next label slides in"]]
Help-desk calls for a few years. And detailed labour records, with names on them, for the shortest time of all.
[[+ step=4 | motion="highlight moves to the element just named; next label slides in"]]
The numbers are yours to set. The principle is that every bar has a reason written next to it.

---

## 4. Eight steps

[[CW chapter_wipe | id=S18 | chapter=4 | text="Eight steps" | hold=0.6 | sfx=whoosh | family=transition]]
[[T01 timeline | id=S19 | layout=step_ladder | text="Building the archive" | steps="Freeze; Inventory; Land raw with checksums; Conform with bucket tags; Business views; Attachments; Close E5; Retention and access" | motion="eight steps climb diagonally; each lights as named" | beats=1.0;2.0;3.0;4.0;5.0;6.0;7.0;8.0 | family=drawn]]
**MARK:** Eight steps. Watch steps four and seven: that's where archives usually fail, and step four holds the detail that answered the insurer. One: freeze Maximo. Remove update rights from everyone except a small break-glass group, disable integrations, and record the freeze time.
[[+ step=2 | motion="highlight moves to the element just named; next label slides in"]]
Then prove nothing changed, by capturing the latest change date per object at the freeze and again at sign-off.
[[+ step=3 | motion="step 2"]]
Two: inventory. Start from the database catalogue, not from a list, and cross-check against Maximo's own object metadata, custom objects first.
[[+ step=4 | motion="highlight moves to the element just named; next label slides in"]]
Custom objects are the ones nobody remembers and somebody, one day, will need: an inspection log a team built themselves, a table of keys issued to contractors.
[[+ step=5 | motion="step 3"]]
Three: land every export exactly as delivered, never edited, with a manifest of row counts and checksums. That raw zone is your evidence that the archive holds exactly what Maximo held.
[[+ step=6 | motion="highlight moves to the element just named; next label slides in"]]
Everything else is built from it, and it is never changed.
[[+ step=7 | motion="step 4"]]
Four: build conformed tables, and tag every record with its migration bucket from the ledger.
[[BR02 broll | id=S20 | layout=photo_split | text="Keys in the vault" | broll="Close-up: key cabinet with hooks, no labels legible" | kw="key cabinet hooks closeup" | src="Pexels or Pixabay" | motion="Ken Burns 100 to 106%" | family=photo | fallback="drawn illustration in house style: key cabinet, gentle parallax"]]
And while you're landing the final backup: put its encryption keys and passwords in your organisation's key vault, with named custodians.
[[+ step=2 | motion="cut to a second framing of the same subject (tighter crop, slow push continues); caption updates to the phrase just spoken"]]
An encrypted backup whose key left with a contractor isn't a backup.
[[CD01 code | id=S21 | layout=code_editor | lang=sql | label="Illustrative, confirm for your release" | text="Bucket tag and legacy reference" | motion="query types in; the CONCAT(siteid, '|', wonum) expression highlights teal; 'NOT-CLASSIFIED' highlights red" | beats=1.5;3.0;4.5 | family=drawn]]
Here's the detail that answered the insurer. When you tag each record, also store its legacy reference in exactly the format MRI Evolution holds: site, a separator, work order number.
[[+ step=2 | motion="highlight moves to the clause being described; the matching result rows pulse"]]
Same format on both sides, and history joins to current data without guesswork. And if any record comes out not classified, the ledger and the archive disagree.
[[+ step=3 | motion="highlight moves to the clause being described; the matching result rows pulse"]]
Stop and find out why. Usually it's a record created after the final extract, or one rejected at load and never given an outcome.
[[+ step=4 | motion="highlight moves to the clause being described; the matching result rows pulse"]]
Either way, it has to land in a bucket before you go on. Watch for one classic cause.
[[+ step=5 | motion="highlight moves to the clause being described; the matching result rows pulse"]]
The bucket view from reconciliation looks at work orders only, not their tasks. Archive the whole table through it, and every task comes out not classified, hundreds of thousands of them.
[[+ step=6 | motion="highlight moves to the clause being described; the matching result rows pulse"]]
Extend the view first, so each task takes its parent's bucket. And when a big table lands in several export files, add the files up before you compare.
[[+ step=7 | motion="highlight moves to the clause being described; the matching result rows pulse"]]
One file against the whole archive never balances.
[[PF01 pitfall | id=S22 | text="A plain join to the synonym table" | motion="card shakes: one work order row becomes two (global and site synonym), another disappears; flips to 'OUTER APPLY, TOP 1, most specific first'" | sfx=tick | family=drawn]]
Five: business views that people can read. Translate status codes into meanings, but carefully. A plain join to the synonym table can duplicate a row when a value is defined both globally and for a site, or drop a row when there's no synonym at all.
[[+ step=2 | motion="highlight moves to the element just named; next label slides in"]]
Pick the most specific synonym with an outer apply and a top one, exactly as in the reconciliation episode.
[[SL03 slide | id=S23 | layout=v1_manifest | slide_style="version-1 table slide: manifest rows slide in; a 'MISSING FILE' row flashes amber, then is labelled 'recorded, not hidden'" | text="Attachments manifest" | boxes="Owner record; Document; File path; Checksum; Status" | family=slide]]
Six: attachments. List every document link, match it to a listing of the file store taken at the freeze, copy the files with checksums, and record the missing ones.
[[+ step=2 | motion="highlight bar moves to the next box; the box just named scales up slightly"]]
They were missing in Maximo too. Recording them is honest. Hiding them is a future argument. And keep each file with the same retention as the record it belongs to: a certificate attached to an inspection lives as long as the inspection.
[[CN01 counters | id=S24 | layout=metric_cards | tag="Synthetic example" | text="E5: landed = archived" | motion="two counters per object family count up and lock together; the unexplained card stays at 0" | beats=1.0;2.0;3.0 | sfx=tick | family=drawn]]
Seven: close the fifth ledger equation. For every object family, rows landed equal rows archived, each with its bucket. The records owner signs it. Until E5 closes, Maximo stays on.
[[PH05 photo | id=S25 | layout=photo_band | text="Retention, hold, access, audit" | photo="Band: secure office door with a badge reader, no logos" | kw="secure door badge reader office" | src="Pexels or Unsplash" | motion="slow pan" | family=photo | fallback="drawn illustration in house style: secure door with badge reader, gentle parallax"]]
And eight: retention per object family, legal hold so that a record under dispute can't be deleted on schedule, read access by role, and a log of every query that touches personal data.
[[+ step=2 | motion="cut to a second framing of the same subject (tighter crop, slow push continues); caption updates to the phrase just spoken"]]
Then review that access once a year. Archives outlive the teams that build them, and the people who can read them should change when the organisation does.

---

## 5. History plus current

[[CW chapter_wipe | id=S26 | chapter=5 | text="History plus current" | hold=0.6 | sfx=whoosh | family=transition]]
[[MG01 migration_path | id=S27 | layout=lanes | text="One report, two sources" | steps="Archive views; MRI Evolution exports; Reporting model; One report with a cut-over line" | motion="two lanes converge into a reporting block; a dashed vertical line is drawn across the final chart" | beats=1.0;2.5;4.0;5.5 | family=drawn]]
**MARK:** The insurer's question needs one answer across two systems. Build it in reporting, in Power BI or SQL Server Reporting Services for example, not by copying history into MRI Evolution.
[[+ step=2 | motion="MRI lane lights"]]
One side reads the archive's business views, for everything before cut-over.
[[+ step=3 | motion="reporting block lights"]]
The other reads exports from MRI Evolution, for everything after, joined on the legacy reference. Build that reference the same way on the archive side, site, separator, asset number, rather than the bare asset number.
[[+ step=4 | motion="highlight moves to the element just named; next label slides in"]]
Asset numbers repeat across sites, so a bare number quietly pulls in another site's sprinklers.
[[+ step=5 | motion="dashed cut-over line draws"]]
And every report that spans both sides shows a visible cut-over line, with a footnote naming both sources.
[[CH02 challenger | id=S28 | text="Why not load the history into MRI Evolution after all?" | motion="question card; words appear with the voice" | family=drawn]]
**CHALLENGER:** Wouldn't it be easier to load the history into MRI Evolution once things settle down?
[[PH06 photo | id=S29 | layout=photo_full | text="Two sources, one honest line" | photo="Full-bleed: analyst's desk with two monitors showing blurred charts, no faces" | kw="analyst desk two monitors charts blurred" | src="Pexels or Unsplash" | motion="Ken Burns 100 to 107%" | family=photo | fallback="drawn illustration in house style: twin monitors with charts, gentle parallax"]]
**MARK:** It's tempting, and it usually goes wrong. Old statuses, trades and locations don't exist in the new model, so history arrives mistranslated or on placeholder records, and it clutters every list engineers use.
[[+ step=2 | motion="cut to a second framing of the same subject (tighter crop, slow push continues); caption updates to the phrase just spoken"]]
Reporting joins the two honestly. A report that silently blends two systems will one day be challenged. A report that shows where the line is, won't.
[[K05 kinetic | id=S29b | layout=kt_center | text="Show the line." | motion="a dashed vertical line draws through the words" | family=drawn]]
And give each side a different colour in the visuals, grey for archive, a brand colour for current, so that anyone reading the chart in two years' time can see at a glance which system each number came from, without reading the footnote.

---

## 6. Switching off

[[CW chapter_wipe | id=S30 | chapter=6 | text="Switching off" | hold=0.6 | sfx=whoosh | family=transition]]
[[CD02 code | id=S31 | layout=code_terminal | lang=sql | label="Illustrative, confirm for your release" | text="What did Maximo do for people?" | motion="two queries run: active escalations, active cron tasks; result rows appear; one row 'CERT-EXPIRY-60D' highlights teal" | beats=1.5;3.0 | family=drawn]]
**MARK:** Now, the switch-off, and the certificate story. Before you disable a single escalation or scheduled task, list them all.
[[+ step=2 | motion="highlight moves to the clause being described; the matching result rows pulse"]]
Active escalations, with their object and condition. Active cron task instances, with their schedules.
[[SL04 slide | id=S32 | layout=v1_flow | slide_style="version-1 box-and-arrow slide: each escalation box gets an arrow to 'Replaced in MRI Evolution' or 'Dropped, signed by recipient'; arrows draw one by one" | text="Replace or drop, signed" | boxes="Escalation; What it did for a person; Replaced in MRI Evolution; Dropped, signed by its recipient" | family=slide]]
Then ask of each one: what did this do for a person? Every escalation that notified somebody needs a replacement in MRI Evolution, or a documented decision to drop it, signed by the person it used to notify.
[[+ step=2 | motion="highlight bar moves to the next box; the box just named scales up slightly"]]
The certificate email would have been on the first list.
[[K03 kinetic | id=S33 | layout=kt_stack | text="Reports · Keys · Access · Licence · Servers" | motion="five words stack with a tick each" | sfx=tick | family=drawn]]
Then the runbook. Re-point or rebuild every report that read Maximo. Test a restore of the final backup with the keys from the vault.
[[+ step=2 | motion="key phrase of the sentence punches in, replacing the previous words"]]
Remove user access and seal the break-glass account. End the licence and support with IBM. And decommission the servers only after an agreed hold period.
[[SL05 slide | id=S34 | layout=v1_runbook | slide_style="version-1 checklist slide: eight boxes with owner tags slide in; each gains a tick as named" | text="Decommissioning runbook" | boxes="Escalations reviewed; Reports re-pointed; E5 signed; Attachments verified; Restore tested; Access removed; Licence ended; Servers decommissioned" | family=slide]]
Keep the final database backup, with its keys, for that hold period, and then delete it on schedule.
[[+ step=2 | motion="highlight bar moves to the next box; the box just named scales up slightly"]]
Retirement is the riskiest step in the whole migration, precisely because it's the only one you can't undo.
[[BR03 broll | id=S35 | layout=photo_split | text="The last switch" | broll="Close-up: hand switching off a rack power switch, no face, no brand" | kw="hand power switch server rack" | src="Pexels or Pixabay video" | motion="slow push-in" | family=photo | fallback="drawn illustration in house style: hand on a power switch, gentle parallax"]]
When every row of that runbook has an owner's name and a date against it, you switch it off.
[[K06 kinetic | id=S35b | layout=kt_block | text="Owner. Date. Switch." | motion="three words drop in sequence" | sfx=tick | family=drawn]]
Not before. And not by default because a contract ended. The day you switch off should be a decision someone signs, with the evidence pack open on the table: freeze proof, inventory, landing manifest, E5, the escalation list, the restore test.
[[+ step=2 | motion="key phrase of the sentence punches in, replacing the previous words"]]
If any of those is missing, the switch waits.

---

## 7. Recap

[[CW chapter_wipe | id=S36 | chapter=7 | text="Recap" | hold=0.6 | sfx=whoosh | family=transition]]
[[P02 presenter | id=S37 | slot=[MARK ON SCREEN] | layout=recap_site | text="Key takeaways" | items="Keep the data and the behaviour; The old system gets no new fixes; Archive the metadata too; Same legacy reference on both sides; Close E5 before switch-off; Show the cut-over line" | motion="recap cards stack beside the name card" | family=drawn]]
**MARK:** So. Retiring Maximo means keeping its data and the useful things it did for people. Check your support position: the old system gets no new fixes, so every month it keeps running is a month of risk.
[[+ step=2 | motion="next recap card or key phrase highlights beside the name card"]]
Archive the metadata with the data. Store the legacy reference in the same format on both sides. Close the fifth equation before you switch anything off.
[[+ step=3 | motion="next recap card or key phrase highlights beside the name card"]]
And show the cut-over line on every report.
[[SL06 slide | id=S38 | layout=v1_series | slide_style="version-1 series map slide: seven boxes in a row, one per stage, light in sequence; the last box glows" | text="The whole route" | boxes="Translation, not upgrade; Scope rules; Mapping and load order; Architecture and cost; Reconciliation; Predict day one; Archive and retire" | family=slide]]
That's the whole route, from the first profiling query to the last switch. A translation, not an upgrade.
[[+ step=2 | motion="highlight bar moves to the next box; the box just named scales up slightly"]]
Scope rules a business owner can sign. Keys and waves. Architecture with a closed ledger as its only goal.
[[+ step=3 | motion="highlight bar moves to the next box; the box just named scales up slightly"]]
Reconciliation that can't lose a record. A Monday morning without surprises. And an archive that answers the phone.
[[PH07 photo | id=S39 | layout=photo_full | text="Thanks for following the series" | photo="Full-bleed: sunrise over a commercial estate with modern buildings, no logos" | kw="sunrise commercial buildings estate" | src="Pexels or Pixabay" | motion="Ken Burns 100 to 107%" | family=photo | fallback="drawn illustration in house style: sunrise over office buildings, gentle parallax"]]
If you're planning one of these, start with the profiling queries from the first episode. They cost an afternoon, and they'll shape everything that follows.
[[E01 end_card | id=S40 | text="Thanks for watching" | next="Back to the start: One million work orders, eighteen thousand move" | author="Flavio Negri, SCAITECHS LTD" | ai_notice="Presented by an AI-generated presenter" | disclaimer="Synthetic examples. SCAITECHS LTD accepts no responsibility for errors in calculations, information or advice. MRI Software is not affiliated with SCAITECHS LTD." | hold=20 | family=transition]]
Every article in the series, with all the queries, is on the SCAITECHS website. Thanks for watching.

---

## Data payloads (YAML, keyed by scene id)

```yaml
data:
  S06: {synthetic: true, years: 5, archive_years: 3, current_years: 2, legacy_ref_format: "SITEID|WONUM"}
  S08: {synthetic: true, warning_days: 60, lapsed_after_months: 4}
  S11:
    boxes: ["Base support ended 30 September 2025", "Extended (7.6.1.3+ only) ended 30 September 2026", "Sustained, no new fixes: up to September 2030", "Today"]
    source: "IBM Support node 6570953; IBM Community notice (extended end 30 Sep 2026); endoflife.ai (sustained to 30 Sep 2030)"
  S21:
    code: |
      SELECT w.*,
             COALESCE(b.bucket, 'NOT-CLASSIFIED') AS migration_bucket,
             CASE WHEN b.bucket = 'IN-SCOPE'
                  THEN CONCAT(w.siteid, '|', w.wonum) END AS mri_legacy_ref
      INTO archive.workorder
      FROM raw.workorder w
      LEFT JOIN recon.v_wo_bucket_final b
             ON b.siteid = w.siteid AND b.wonum = w.wonum;
  S24: {synthetic: true, families: ["Work orders", "Assets", "Purchase orders", "Calls"], landed: [1000000, 60000, 150000, 420000], archived: [1000000, 60000, 150000, 420000], unexplained: 0}
  S31:
    code: |
      SELECT escalation, objectname, condition, schedule FROM escalation WHERE active = 1;
      SELECT crontaskname, instancename, schedule FROM crontaskinstance WHERE active = 1;
      -- CERT-EXPIRY-60D | CONTRACT | enddate <= DATEADD(day, 60, GETDATE()) | daily
```
