---
title: a2_evom_ep02 scene-cue script v4.0 (Visual Standard v3 engine)
series: "Maximo to MRI Evolution migration"
episode_title: "The status called 'Done' that wasn't"
presenter: Mark
clearance: public
author: Flavio Negri
standard: SCAITECHS Video Visual Standard v3 (engine branch visual-v3-engine)
identity: "hero diagram = statement → predicate → hash chain with a hash that scrambles; opening = status badge flipping from DONE to INPRG over 900 lit tiles; motif = punched-card grid; accent = amber #EF8F00"
---

# The status called "Done" that wasn't

## How to read this file

- Same format as MAS92_Ep00_SceneCues_v3.1. Cues are stripped before TTS; `[[+ ...]]` is a build step on the next word.
- Speakers: `MARK` (AI-generated presenter), `CHALLENGER` (placeholder; voice and name for Flavio to confirm).
- Scenarios are synthetic and tagged "Synthetic example" on screen. SQL panels labelled "Illustrative, confirm for your release". No episode numbers on screen.
- Asset policy: Pexels, Pixabay or Unsplash only; no logos, no recognisable people, no real stores or brands.

---

## 0. Cold open

[[H01 hook_burst | id=S01 | text="DONE" | motion="a status badge reading DONE fills the frame; at 2.4 s it flips like a card to reveal INPRG; behind it 900 small tiles light up amber" | beats=0.8;1.6;2.4;3.2 | sfx=whoosh | family=drawn]]
**MARK:** Nine hundred live jobs, about to be left behind by one word.
[[K01 kinetic | id=S02 | layout=kt_center | text="The word was 'Done'." | motion="words punch in; 'Done' gets amber quote marks" | sfx=tick | family=drawn]]
The word was "Done".
[[PX101 broll | id=SP101 | layout=photo_full | text="And it didn't mean done" | broll="Engineer in hi-vis checking an air-handling unit, face turned away or out of frame" | kw="engineer hvac maintenance back view; technician air handling unit" | src="Pexels, Pixabay or Unsplash" | motion="slow Ken Burns 100 to 107%" | fallback="drawn illustration in house style: Engineer in hi-vis checking an air-handling unit, gentle parallax" | family=photo]]
And it didn't mean done.
[[P01 presenter | id=S03 | slot=[MARK ON SCREEN] | layout=pip_card | lower_third="Mark · AI-generated presenter · SCAITECHS Academy (4 s)" | text="Scope rules you can sign" | motion="name card slides in; AI label pulses" | beats=0.5;2.0 | family=drawn]]
I'm Mark, an AI-generated presenter. MRI Software isn't affiliated with SCAITECHS; we name MRI Evolution only as the target of a migration.
[[R01 timeline | id=S04 | layout=roadmap_rail | text="What you'll get" | steps="The Done story; Internal values; Statement, predicate, hash; The register; Conflicts; Calls and phases" | motion="rail draws; six stations pop" | beats=0.6;1.4;2.2;3.0;3.8;4.6 | family=drawn]]
Today is about scope: deciding which records move from Maximo to MRI Evolution, and writing that down so firmly that nobody can apply it wrongly.
[[+ step=2 | motion="highlight moves to the element just named; next label slides in"]]
The story of the word Done. Why status text lies. How to turn a business statement into a rule you can prove.
[[+ step=3 | motion="highlight moves to the element just named; next label slides in"]]
The exclusion register. Conflicts between rules. And the help-desk calls that carry a clock.

---

## 1. The Done story

[[CW chapter_wipe | id=S05 | chapter=1 | text="The Done story" | hold=0.6 | sfx=whoosh | motion="0.6 s punched-card wipe, amber" | family=transition]]
[[PH photo | id=S06 | layout=photo_full | tag="Synthetic example" | text="A retail chain · 140 stores" | photo="Full-bleed: empty shopping street at dawn with shutters half up, no brand names visible" | kw="empty high street dawn shutters" | src="Pexels or Pixabay" | motion="Ken Burns 100 to 107%" | fallback="drawn illustration in house style: empty shopping street at dawn with shutters half up, gentle parallax" | family=photo]]
**MARK:** A retail chain, a hundred and forty stores, three weeks before its first dry run. The migration team circulates the scope rule for work orders.
[[+ step=2 | motion="cut to a second framing of the same subject (tighter crop, slow push continues); caption updates to the phrase just spoken"]]
Exclude anything with status Done, Closed or Cancelled. It looks obvious. Everyone signs.
[[A01 architecture | id=S07 | layout=arch_map | text="What 'Done' really meant" | motion="a job card moves along a track: engineer on site → DONE → invoice → manager sign-off → closed; the DONE station glows amber and is labelled 'still open: money and quality'" | beats=1.0;2.5;4.0;5.5 | family=drawn]]
But years earlier, the stores team had created Done as a synonym of Maximo's internal status for in progress.
[[+ step=2 | motion="invoice station glows"]]
In that business, Done meant the engineer had finished on site. The job was still waiting for the contractor's invoice,
[[+ step=3 | motion="sign-off station glows"]]
and for the store manager to sign off the quality. The money was open. The check was open.
[[+ step=4 | motion="900 tiles fade to grey as if deleted, then snap back"]]
Nine hundred live jobs across the estate would have vanished from the new system on Go-Live morning.
[[+ step=5 | motion="highlight moves to the element just named; next label slides in"]]
And the first anyone would have heard was a contractor chasing payment for work the new system had never seen.
[[PH photo | id=S07b | layout=photo_frame | text="Open money, open checks" | photo="Framed: stack of paper invoices and a calculator on a desk, figures not legible" | kw="invoices calculator desk paperwork" | src="Pexels or Unsplash" | motion="Ken Burns 100 to 106%" | fallback="drawn illustration in house style: stack of paper invoices and a calculator on a desk, gentle parallax" | family=photo]]
Think about what that does to finance. Nine hundred contractor invoices arrive for jobs that don't exist in the new system.
[[+ step=2 | motion="cut to a second framing of the same subject (tighter crop, slow push continues); caption updates to the phrase just spoken"]]
Accounts payable can't match them. Store managers can't sign off work they can't see. And the old system, the only place those jobs still live, is the one everybody has just been told to stop using.
[[K02 kinetic | id=S08 | layout=kt_stack | text="Run it twice. Count the difference." | motion="two counters appear: 'displayed status' and 'internal status'; the difference 900 flashes" | sfx=tick | family=drawn]]
It was caught because one analyst ran the rule twice: once on the displayed status, once on the internal value. The counts differed by nine hundred.
[[PX102 broll | id=SP102 | layout=photo_full | text="That afternoon is the reason for…" | broll="Server racks with blue light, slow dolly, no brand" | kw="server racks blue light data centre" | src="Pexels, Pixabay or Unsplash" | motion="slow Ken Burns 100 to 107%" | fallback="drawn illustration in house style: Server racks with blue light, gentle parallax" | family=photo]]
That afternoon is the reason for everything in this episode. Not because the team was careless. Because the rule was written in the language people speak, and executed in a language the database speaks.

---

## 2. Why status text lies

[[CW chapter_wipe | id=S09 | chapter=2 | text="Why status text lies" | hold=0.6 | sfx=whoosh | family=transition]]
[[MG01 migration_path | id=S10 | layout=lanes | text="Displayed value → internal value" | steps="Global synonym; Organisation synonym; Site synonym" | motion="three lanes; a status value travels down and resolves at the most specific lane that has a match" | beats=1.0;2.5;4.0 | family=drawn]]
**MARK:** Here's the mechanism. Maximo lets every organisation rename statuses. The synonym domain table holds, for each status domain, the value people see, and the internal value it stands for, called max value.
[[+ step=2 | motion="highlight moves to the element just named; next label slides in"]]
Maximo's own logic runs on the internal value.
[[+ step=3 | motion="organisation lane lights"]]
Synonyms can be defined globally, per organisation, or per site. So the same text can mean different things in different places.
[[+ step=4 | motion="site lane lights; one token finds no lane and falls off red"]]
And a status can exist on records with no synonym behind it at all: an old integration, a bulk load, a synonym retired years ago.
[[K03 kinetic | id=S11 | layout=kt_plate | text="Rules run on internal values." | motion="plate flips; 'internal' underlined" | family=drawn]]
So, three rules.
[[SL01 slide | id=SL01 | layout=v1_boxes | slide_style="version-1 multi-box slide: boxes enter one by one on the spoken word, highlight bar moves to the item being named, boxes slide and scale" | text="Three rules" | boxes="Rules on internal values; Most specific synonym wins; Never drop a record" | family=slide]]
 Write every scope rule on the internal value, never the displayed text.
[[PX103 broll | id=SP103 | layout=photo_split | text="Resolve the most specific synonym for…" | broll="Building-management control room with screens, people out of focus, no logos" | kw="control room screens building management; operations centre monitors" | src="Pexels, Pixabay or Unsplash" | motion="slow Ken Burns 100 to 107%" | fallback="drawn illustration in house style: Building-management control room with screens, gentle parallax" | family=photo]]
Resolve the most specific synonym for each record, site before organisation before global. And never let a lookup drop a record.
[[CD01 code | id=S12 | layout=code_editor | lang=sql | label="Illustrative, confirm for your release" | text="Two queries before any rule" | motion="first query types in: values with more than one meaning; result shows DONE → INPRG; second query: statuses with no synonym; result shows three legacy values" | beats=1.5;3.5;5.5 | family=drawn]]
Before you write a single rule, run two queries. First: which displayed values have more than one internal meaning, and where are they defined?
[[+ step=2 | motion="highlight moves to the clause being described; the matching result rows pulse"]]
In the retail chain, that would have shown Done pointing at in progress on day one. Second: which status values are used on records but have no synonym row at all?
[[+ step=3 | motion="highlight moves to the clause being described; the matching result rows pulse"]]
There's almost always a handful nobody remembers. And look at the completed statuses in particular. Many organisations add their own: waiting for invoice, waiting for parts, works complete pending certificate.
[[+ step=4 | motion="highlight moves to the clause being described; the matching result rows pulse"]]
Each one is a synonym of something, and the something decides whether nine hundred jobs move or stay.
[[PF01 slide | layout=v1_pitfall | slide_style="multi-box slide in the version-1 house style (boxes, arrows, highlight bar), animated: boxes enter one by one on the spoken word, highlight moves to the item being named, boxes slide or scale" | id=S13 | text="Inner join = silent drop" | motion="card shakes; a record falls through a gap in a join diagram; flips to 'outer join + UNMAPPED bucket'" | sfx=tick | family=slide]]
And when you resolve statuses for the real rules, use an outer join, with an "unmapped" bucket that must be empty before you accept an extract.
[[+ step=2 | motion="highlight bar moves to the next box; the box just named scales up slightly"]]
An inner join quietly drops every record it can't match, and that is exactly how records disappear without trace.
[[+ step=3 | motion="highlight bar moves to the next box; the box just named scales up slightly"]]
We'll see the full damage of that in the reconciliation episode.

---

## 3. Statement, predicate, hash

[[CW chapter_wipe | id=S14 | chapter=3 | text="Statement, predicate, hash" | hold=0.6 | sfx=whoosh | family=transition]]
[[A02 architecture | id=S15 | layout=arch_chain | text="One rule, three links" | motion="three linked blocks build: business statement (signed) → SQL predicate → SHA-256 hash" | beats=1.0;2.5;4.0 | family=drawn]]
**MARK:** Every scope rule has two halves that must never drift apart. A business statement a data owner can sign. "Finished, closed, cancelled or historic work orders stay behind."
[[+ step=2 | motion="predicate block types in"]]
And a technical predicate that implements it, written on internal values, with a number and a version.
[[+ step=3 | motion="hash block fills with 64 characters"]]
Then a third link: a hash of the predicate text, stored when the owner approves it.
[[CD02 code_diff | id=S16 | layout=code_swap | lang=sql | label="Illustrative, confirm for your release" | text="One character changed" | motion="'CAN' is edited to 'CANC'; the hash below scrambles completely and turns red; a padlock closes on the run button" | beats=1.5;3.0;4.5 | sfx=tick | family=drawn]]
Why? Because rules change between dry runs. Somebody "just fixes a typo" the night before cut-over. Change one character, cancel spelled with an extra letter, and the hash changes completely.
[[PX104 broll | id=SP104 | layout=photo_split | text="At run time, the pipeline compares…" | broll="Pipework and pumps in a clean plant room, no people" | kw="plant room pumps pipework; mechanical room pipes" | src="Pexels, Pixabay or Unsplash" | motion="slow Ken Burns 100 to 107%" | fallback="drawn illustration in house style: Pipework and pumps in a clean plant room, gentle parallax" | family=photo]]
At run time, the pipeline compares the hash of what's about to run with the hash that was approved.
[[+ step=2 | motion="cut to a second framing of the same subject (tighter crop, slow push continues); caption updates to the phrase just spoken"]]
If they differ, the run stops, and the change goes back to the owner as version two. One detail makes this honest: the pipeline must execute the predicate straight from the register table, never from a copy pasted into a script.
[[+ step=3 | motion="cut to a second framing of the same subject (tighter crop, slow push continues); caption updates to the phrase just spoken"]]
Otherwise you're proving that the register wasn't edited, not that the approved rule is the one that ran.
[[+ step=4 | motion="cut to a second framing of the same subject (tighter crop, slow push continues); caption updates to the phrase just spoken"]]
Version one isn't deleted. It stays in the register with its own counts, so you can always show which version ran on which dry run, and what changed between them.
[[+ step=5 | motion="cut to a second framing of the same subject (tighter crop, slow push continues); caption updates to the phrase just spoken"]]
When the steering group asks why dry run three excluded four hundred fewer purchase orders than dry run two, the answer is a version number and a signed statement, not an archaeology project.
[[CH01 challenger | id=S17 | text="Isn't that overkill for a WHERE clause?" | motion="question card; words appear with the voice" | family=drawn]]
**CHALLENGER:** Isn't hashing a where clause a bit much? It's one line of SQL.
[[K04 kinetic | id=S18 | layout=kt_block | text="One line decided 900 jobs." | motion="block text; '900' in amber" | family=drawn]]
**MARK:** One line of SQL decided the fate of nine hundred jobs in the retail chain. The hash costs nothing, it runs in milliseconds, and it's the difference between "we think we applied the approved rule" and "here is proof we did".
[[+ step=2 | motion="key phrase of the sentence punches in, replacing the previous words"]]
Auditors like proof.
[[X01 slide | layout=v1_matrix | slide_style="multi-box slide in the version-1 house style (boxes, arrows, highlight bar), animated: boxes enter one by one on the spoken word, highlight moves to the item being named, boxes slide or scale" | id=S19 | text="Decisions that need a named owner" | rows="Completed but not closed; Resolved help-desk calls; Superseded PO revisions; Obsolete items with stock" | cols="Owner; Decision; Rule" | motion="rows build; owner chips drop in" | beats=1.0;2.5;4.0;5.5 | family=slide]]
Two decisions always need an explicit owner. Completed-but-not-closed work: some organisations still invoice or quality-check it, others call it history.
[[+ step=2 | motion="highlight bar moves to the next box; the box just named scales up slightly"]]
The Done story was a variant of exactly this.
[[+ step=3 | motion="row 2"]]
And resolved help-desk calls. If your contracts measure service levels to closure, a resolved call that the requester hasn't confirmed still counts. It moves.
[[+ step=4 | motion="rows 3 and 4"]]
Superseded purchase-order revisions and obsolete items with stock on the shelf need the same treatment. A decision, an owner, a rule.
[[+ step=5 | motion="highlight bar moves to the next box; the box just named scales up slightly"]]
And watch the direction of every predicate. Write them all the same way, as what stays behind, so the register reads as one list of exclusions.
[[+ step=6 | motion="highlight bar moves to the next box; the box just named scales up slightly"]]
A mix of keep rules and leave rules is how a record ends up caught by neither.

---

## 4. The exclusion register

[[CW chapter_wipe | id=S20 | chapter=4 | text="The exclusion register" | hold=0.6 | sfx=whoosh | family=transition]]
[[PH photo | id=S21 | layout=photo_split | text="Rules, not opinions" | photo="Split: ledger book open on a desk with a fountain pen, columns blank" | kw="ledger book pen desk" | src="Pexels or Unsplash" | motion="Ken Burns 100 to 106%; right half: register rows slide in" | fallback="drawn illustration in house style: ledger book open on a desk with a fountain pen, gentle parallax" | family=photo]]
**MARK:** The exclusion register is where rules live.
[[SL02 slide | id=SL02 | layout=v1_boxes | slide_style="version-1 multi-box slide: boxes enter one by one on the spoken word, highlight bar moves to the item being named, boxes slide and scale" | text="One row per rule version" | boxes="Statement; Predicate + hash; Owner + approval; Cascade; Archive destination; Keys per run" | family=slide]]
 One row per rule version: the statement, the predicate, its hash, the owner, the approval, what it cascades to, and where the excluded records go in the archive.
[[+ step=2 | motion="highlight bar moves to the next box; the box just named scales up slightly"]]
And then, for every run, the keys each rule excluded.
[[C01 chart | id=S22 | layout=chart_stack | tag="Synthetic example" | text="Excluded per rule, dry run two" | motion="stacked bar per object grows; segments labelled by rule; a small green sliver 'tie-break: 37 re-included'" | beats=1.0;2.0;3.0;4.0 | sfx=tick | family=drawn]]
In a synthetic programme, after the second dry run: nearly a million work orders excluded by the first rule.
[[+ step=2 | motion="highlight moves to the element just named; next label slides in"]]
Four hundred thousand tasks following their parents. Almost three million logs and actuals cascading with them. Eighteen thousand decommissioned assets.
[[+ step=3 | motion="highlight moves to the element just named; next label slides in"]]
And thirty-seven assets re-included by a tie-break, which we'll come to.
[[CN01 counters | id=S23 | layout=metric_cards | text="Keys, not counts" | motion="a counter '979,500' slides aside to reveal a scrolling list of keys behind it" | beats=1.0;2.5 | family=drawn]]
The keys are the point.
[[PX105 broll | id=SP105 | layout=photo_frame | text="Counts tell the steering board how…" | broll="Open-plan office at dusk, empty desks, city lights outside" | kw="empty open plan office dusk" | src="Pexels, Pixabay or Unsplash" | motion="slow Ken Burns 100 to 107%" | fallback="drawn illustration in house style: Open-plan office at dusk, gentle parallax" | family=photo]]
Counts tell the steering board how much. Keys tell an auditor exactly which, and they let you prove later that every excluded record reached the archive.
[[CD03 code | id=S24 | layout=code_terminal | lang=sql | label="Illustrative, confirm for your release" | text="Where did this record go?" | motion="a lookup query runs; a single result row appears: rule, version, statement, owner, approval, archive destination; a stopwatch stops at 5 s" | beats=1.5;3.0 | family=drawn]]
Which turns the auditor's question into one query. Give it a work order, get back the rule, the version, the business statement, who approved it, and where it is in the archive.
[[+ step=2 | motion="highlight moves to the clause being described; the matching result rows pulse"]]
Five seconds. Notice the cascade, too. Tasks follow their parent work order, and they're never judged on their own status.
[[+ step=3 | motion="highlight moves to the clause being described; the matching result rows pulse"]]
Work logs, labour and material actuals follow their work order. Specifications and meters follow their asset. If a child is judged alone, you'll eventually find a task in the new system whose parent stayed behind.

---

## 5. Conflicts and tie-breaks

[[CW chapter_wipe | id=S25 | chapter=5 | text="Conflicts and tie-breaks" | hold=0.6 | sfx=whoosh | family=transition]]
[[RH01 slide | layout=v1_risk_heatmap | slide_style="multi-box slide in the version-1 house style (boxes, arrows, highlight bar), animated: boxes enter one by one on the spoken word, highlight moves to the item being named, boxes slide or scale" | id=S26 | text="Where rules collide" | rows="Excluded asset, open work; Open PO, obsolete item; Active PM, excluded asset; Open call, closed work; Open PO, closed cost code" | motion="five conflict classes drop into a grid; each lights amber then resolves green as its tie-break is named" | beats=1.0;2.0;3.0;4.0;5.0 | family=slide]]
**MARK:** Rules written per object collide across objects. Run a conflict report after every dry run. The classic one: an asset decommissioned, so excluded, but an open work order or an open help-desk call still points at it.
[[+ step=2 | motion="class 2 resolves"]]
An open purchase-order line for an item that's obsolete.
[[+ step=3 | motion="class 3 resolves"]]
An active maintenance schedule on an excluded asset.
[[+ step=4 | motion="class 4 resolves"]]
An open call whose work order is already completed.
[[+ step=5 | motion="class 5 resolves"]]
And an open order line charged to a general-ledger account that finance has since closed.
[[CK01 checklist | id=S27 | text="Tie-breaks are rules too" | items="Re-include the asset, flag for review; Re-include the item as inactive; Exclude the PM, planner confirms; Move the call, link to archived work; Finance maps to a live cost code" | motion="items tick on the spoken word" | family=drawn]]
Each conflict gets a tie-break, and here's the important part: every tie-break is written as a numbered rule, with an owner and a count, like any other.
[[+ step=2 | motion="highlight moves to the element just named; next label slides in"]]
Re-include the asset and flag it for review. Re-include the item as inactive. Exclude the schedule, with the planner's agreement.
[[+ step=3 | motion="highlight moves to the element just named; next label slides in"]]
Move the call and link it to the archived work by reference. Map the order line to a live cost code before load.
[[+ step=4 | motion="highlight moves to the element just named; next label slides in"]]
A tie-break that lives in someone's head will be applied differently at three in the morning on cut-over weekend.
[[+ step=5 | motion="highlight moves to the element just named; next label slides in"]]
In that same programme, that first tie-break brought back thirty-seven decommissioned assets, because open work still pointed at them.
[[+ step=6 | motion="highlight moves to the element just named; next label slides in"]]
Thirty-seven is small. But without the rule, thirty-seven open jobs would have been rejected at load, and thirty-seven engineers would have turned up to a job with no asset on it.

---

## 6. Calls with a clock, and phases

[[CW chapter_wipe | id=S28 | chapter=6 | text="Calls with a clock" | hold=0.6 | sfx=whoosh | family=transition]]
[[BR01 broll | id=S29 | layout=photo_band | text="Open calls carry the SLA clock" | broll="Close-up: wall clock second hand moving, shallow focus, no brand" | kw="wall clock second hand closeup" | src="Pexels or Pixabay video" | motion="slow push-in" | fallback="drawn illustration in house style: wall clock second hand moving, gentle parallax" | family=photo]]
**MARK:** In a facilities migration, open help-desk calls are the records people notice first, because each one carries a service-level clock. Three scope decisions matter.
[[SL03 slide | id=SL03 | layout=v1_boxes | slide_style="version-1 multi-box slide: boxes enter one by one on the spoken word, highlight bar moves to the item being named, boxes slide and scale" | text="Three decisions for open calls" | boxes="Which calls move; Which dates move; Calls logged during the freeze" | family=slide]]
 Which calls move: usually anything not resolved or closed at the freeze. Which dates move with them: the reported date and the response and fix targets must come across as data.
[[+ step=2 | motion="highlight bar moves to the next box; the box just named scales up slightly"]]
If the load re-stamps them, every call restarts its clock, and your first service-level report flatters you.
[[CH02 challenger | id=S30 | text="What about calls logged during the freeze?" | motion="question card; words appear with the voice" | family=drawn]]
**CHALLENGER:** And the calls that come in during the freeze, between the last extract and Go-Live?
[[K05 kinetic | id=S31 | layout=kt_center | text="Original time. Own bucket." | motion="two phrases punch in" | family=drawn]]
**MARK:** Log them on a simple temporary list, key them into MRI Evolution after Go-Live with their original times, and give them their own bucket in the ledger, so they're counted and owned rather than remembered.
[[PH photo | id=S32 | layout=photo_frame | tag="Synthetic example" | text="A science park · three phases" | photo="Framed: modern laboratory building exterior with glass facade, no logos" | kw="laboratory building glass facade" | src="Pexels or Unsplash" | motion="Ken Burns 100 to 106%" | fallback="drawn illustration in house style: modern laboratory building exterior with glass facade, gentle parallax" | family=photo]]
Last, phasing. If the move is phased, make the phase a parameter, not a copy of the rules.
[[+ step=2 | motion="cut to a second framing of the same subject (tighter crop, slow push continues); caption updates to the phrase just spoken"]]
A science-park landlord moved offices first, then laboratories, then shared plant. The rules never changed; only the parameter did.
[[+ step=3 | motion="cut to a second framing of the same subject (tighter crop, slow push continues); caption updates to the phrase just spoken"]]
Records belonging to later phases were tagged as deferred, not excluded, so nobody could archive them and forget them by accident.
[[BR02 broll | id=S32b | layout=photo_full | text="Five gates before any load" | broll="Full-bleed: row of closed turnstile gates in an empty lobby, no logos" | kw="turnstile gates lobby empty" | src="Pexels or Pixabay" | motion="Ken Burns 100 to 107%" | fallback="drawn illustration in house style: row of closed turnstile gates in an empty lobby, gentle parallax" | family=photo]]
And before any load, five gates. No unmapped statuses. Every predicate hash matching its approved version. Every conflict class resolved by a numbered rule.
[[+ step=2 | motion="cut to a second framing of the same subject (tighter crop, slow push continues); caption updates to the phrase just spoken"]]
Every in-scope record with its references in scope: asset, location, cost code. And every excluded record with a key in the register.
[[+ step=3 | motion="cut to a second framing of the same subject (tighter crop, slow push continues); caption updates to the phrase just spoken"]]
Five checks, each a single query, each with a pass mark of zero.

---

## 7. Recap

[[CW chapter_wipe | id=S33 | chapter=7 | text="Recap" | hold=0.6 | sfx=whoosh | family=transition]]
[[P02 presenter | id=S34 | slot=[MARK ON SCREEN] | layout=recap_site | text="Key takeaways" | items="Rules on internal values; Outer joins, unmapped bucket at zero; Statement, predicate, hash; Keys in the register; Tie-breaks are rules; Calls keep their clock" | motion="recap cards stack beside the name card" | family=drawn]]
**MARK:** So. Write rules on internal values, and run every rule twice the first time, displayed and internal, to see the difference.
[[+ step=2 | motion="next recap card or key phrase highlights beside the name card"]]
Resolve statuses with outer joins and keep the unmapped bucket at zero. Give every rule a statement, a predicate and a hash.
[[+ step=3 | motion="next recap card or key phrase highlights beside the name card"]]
Store keys, not just counts. Write tie-breaks as rules. And let open calls keep their original clock.
[[+ step=4 | motion="next recap card or key phrase highlights beside the name card"]]
If you only do one thing this week, run your scope rule twice, once on displayed status and once on internal value, and look hard at the difference.
[[K06 kinetic | id=S35 | layout=kt_stack | text="Four plant rooms. One building." | motion="four small plant-room icons collide into one building outline" | sfx=tick | family=drawn]]
Next time: mapping and load order. A hotel group that ended up with four plant rooms in one building, and assets from four different cities in them, and the load sequence that makes sure nothing arrives before the thing it points to.
[[E01 end_card | id=S36 | text="Thanks for watching" | next="Four plant rooms, one building: object mapping and load order" | author="Flavio Negri, SCAITECHS LTD" | ai_notice="Presented by an AI-generated presenter" | disclaimer="Synthetic examples. SCAITECHS LTD accepts no responsibility for errors in calculations, information or advice. MRI Software is not affiliated with SCAITECHS LTD." | hold=20 | family=transition]]
The full article, with every query, is on the SCAITECHS website. Thanks for watching.

---

## Data payloads (YAML, keyed by scene id)

```yaml
data:
  S01: {badge_front: "DONE", badge_back: "INPRG", tiles: 900, synthetic: true}
  S08: {synthetic: true, counters: [{label: "Excluded on displayed status", value: 61230}, {label: "Excluded on internal value", value: 60330}, {label: "Difference", value: 900}]}
  S12:
    code: |
      SELECT domainid, value, COUNT(DISTINCT maxvalue) AS meanings
      FROM synonymdomain
      GROUP BY domainid, value
      HAVING COUNT(DISTINCT maxvalue) > 1;
      -- WOSTATUS | DONE | site A = INPRG ; global = COMP
  S16:
    old: "maxvalue IN ('COMP','CLOSE','CAN')   hash 9f1c…a07e (approved v1)"
    new: "maxvalue IN ('COMP','CLOSE','CANC')  hash 3b88…e512 (NOT approved: run blocked)"
  S22:
    synthetic: true
    bars: [{rule: "EXC-WO-01", value: 979500}, {rule: "EXC-WO-02 tasks", value: 412300}, {rule: "EXC-WO-03 logs and actuals", value: 2915000}, {rule: "EXC-AS-03 assets", value: 18400}, {rule: "INC-AS-90 tie-break", value: 37}]
  S24:
    code: |
      SELECT k.rule_id, k.rule_version, r.business_statement, r.owner_role,
             r.approval_ref, r.archive_destination
      FROM rec.exclusion_key k
      JOIN rec.exclusion_rule r ON r.rule_id = k.rule_id AND r.rule_version = k.rule_version
      WHERE k.object_name = 'WORKORDER' AND k.source_key = @workorderid;
```
