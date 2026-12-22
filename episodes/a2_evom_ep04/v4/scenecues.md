---
title: a2_evom_ep04 scene-cue script v4.0 (Visual Standard v3 engine)
series: "Maximo to MRI Evolution migration"
episode_title: "The lakehouse that took longer than the migration"
presenter: Mark
clearance: public
author: Flavio Negri
standard: SCAITECHS Video Visual Standard v3 (engine branch visual-v3-engine)
identity: "hero diagram = six-schema staging architecture drawn live; opening = stopwatch racing a calendar over a marina; motif = circuit traces; accent = harbour blue #1565C0 with cost amber"
---

# The lakehouse that took longer than the migration

## How to read this file

- Same format as MAS92_Ep00_SceneCues_v3.1. Cues are stripped before TTS; `[[+ ...]]` is a build step on the next word.
- Speakers: `MARK` (AI-generated presenter), `CHALLENGER` (placeholder; voice and name for Flavio to confirm).
- Scenarios are synthetic and tagged "Synthetic example" on screen. Code panels labelled "Illustrative, confirm for your release". No product logos (tools named in text only). No episode numbers on screen.
- Asset policy: Pexels, Pixabay or Unsplash only; no logos, no recognisable people or marinas.

---

## 0. Cold open

[[H01 hook_burst | id=S01 | text="9 weeks vs 6 weeks" | motion="a calendar flips nine pages labelled 'platform set-up'; beside it a stopwatch for 'migration logic' stops at six; the calendar keeps flipping" | beats=0.8;1.6;2.4;3.2 | sfx=whoosh | family=drawn]]
**MARK:** Nine weeks building the data platform. Six weeks writing the migration it was built for.
[[K01 kinetic | id=S02 | layout=kt_center | text="Right tool. Wrong problem." | motion="two phrases punch in; 'wrong' in amber" | sfx=tick | family=drawn]]
The right tool, for the wrong problem.
[[P01 photo | layout=photo_full | pip=true | photo="Full-bleed: building-management control room with screens, people out of focus, no logos; Mark PiP name card bottom right" | kw="control room screens building management; operations centre monitors" | src="Pexels or Pixabay" | id=S03 | lower_third="Mark · AI-generated presenter · SCAITECHS Academy (4 s)" | text="Architecture, tools and cost" | motion="name card slides in; AI label pulses" | beats=0.5;2.0 | fallback="drawn illustration in house style: control room with wall screens, gentle parallax" | family=photo]]
I'm Mark, an AI-generated presenter. MRI Software isn't affiliated with SCAITECHS; we name MRI Evolution only as the target of a migration.
[[R01 timeline | id=S04 | layout=roadmap_rail | text="What you'll get" | steps="The marina story; Reference architecture; Out of Maximo; Choosing tools; Into Evolution; Parity, cost, security" | motion="rail draws; six stations pop" | beats=0.6;1.4;2.2;3.0;3.8;4.6 | family=drawn]]
This episode is the machinery. A marina group's expensive lesson. A reference architecture you can draw on one page.
[[+ step=2 | motion="highlight moves to the element just named; next label slides in"]]
How data gets out of Maximo, and into a hosted MRI Evolution. How to choose tools without repeating the marina's mistake.
[[+ step=3 | motion="highlight moves to the element just named; next label slides in"]]
And the parity check, the cost model and the security position that hold it all together.

---

## 1. The marina story

[[CW chapter_wipe | id=S05 | chapter=1 | text="The marina story" | hold=0.6 | sfx=whoosh | motion="0.6 s circuit-trace wipe, harbour blue" | family=transition]]
[[PH photo | id=S06 | layout=photo_full | tag="Synthetic example" | text="A marina group" | photo="Full-bleed: marina at early morning with moored yachts and pontoons, no boat names legible" | kw="marina morning yachts pontoon" | src="Pexels or Pixabay" | motion="Ken Burns 100 to 107%" | fallback="drawn illustration in house style: marina at early morning with moored yachts and pontoons, gentle parallax" | family=photo]]
**MARK:** A marina group decided its move from Maximo to MRI Evolution was the perfect moment to build a modern data platform.
[[+ step=2 | motion="cut to a second framing of the same subject (tighter crop, slow push continues); caption updates to the phrase just spoken"]]
The reasoning sounded good. The platform would run the migration, then hold the archive, then feed analytics for years.
[[C01 chart | id=S07 | layout=chart_stack | tag="Synthetic example" | text="Where the weeks went" | motion="stacked timeline bars: identity, network, workspace design, cost model, data-protection review; a thin bar beside them, 'migration logic', finishes first" | beats=1.0;2.0;3.0;4.0;5.0 | sfx=tick | family=drawn]]
Nine weeks later the platform was still in security review. Identity integration. Network rules. Workspace design. A cost model for consumption. A data-protection assessment. Every one of them was sensible.
[[+ step=2 | motion="migration bar finishes, labelled 'plain SQL, six weeks'"]]
And none of them moved a single work order.
[[PX101 broll | id=SP101 | layout=photo_full | text="Meanwhile the migration logic itself, written…" | broll="Engineer in hi-vis checking an air-handling unit, face turned away or out of frame" | kw="engineer hvac maintenance back view; technician air handling unit" | src="Pexels, Pixabay or Unsplash" | motion="slow Ken Burns 100 to 107%" | fallback="drawn illustration in house style: Engineer in hi-vis checking an air-handling unit, gentle parallax" | family=photo]]
Meanwhile the migration logic itself, written in plain SQL while everyone waited, took six weeks.
[[CN01 slide | layout=v1_counters | slide_style="multi-box slide in the version-1 house style (boxes, arrows, highlight bar), animated: boxes enter one by one on the spoken word, highlight moves to the item being named, boxes slide or scale" | id=S08 | tag="Synthetic example" | text="Two extra months of dual running" | motion="a month counter ticks from 0 to 2; a cost card beside it grows; a third card 'platform saving, year one' stays smaller" | beats=1.0;2.5;4.0 | family=slide]]
Dual running on Maximo grew by two months. Two months of a second system: licence, support, infrastructure and the people to keep both in step.
[[+ step=2 | motion="highlight bar moves to the next box; the box just named scales up slightly"]]
That cost more than the platform saved in its whole first year. And the platform still had to be finished afterwards, by a team that by then had moved on to other work.
[[K02 kinetic | id=S09 | layout=kt_stack | text="Next problem · This problem · Critical path" | motion="three phrases stack; 'critical path' underlined amber" | family=drawn]]
The marina group didn't choose a bad tool. It chose a tool for the next problem, and put it on the critical path of this one.
[[PH photo | id=S09b | layout=photo_band | text="A migration has a deadline. A platform has a roadmap." | photo="Band: harbour crane silhouettes at dusk, wide, no logos" | kw="harbour cranes dusk silhouette" | src="Pexels or Pixabay" | motion="slow pan left" | fallback="drawn illustration in house style: harbour crane silhouettes at dusk, gentle parallax" | family=photo]]
A migration has a deadline: the day the old system stops being supported, or the day the contract says.
[[+ step=2 | motion="cut to a second framing of the same subject (tighter crop, slow push continues); caption updates to the phrase just spoken"]]
A data platform has a roadmap, and roadmaps grow. When the two share a critical path, the roadmap wins, and the deadline pays.

---

## 2. Reference architecture

[[CW chapter_wipe | id=S10 | chapter=2 | text="Reference architecture" | hold=0.6 | sfx=whoosh | family=transition]]
[[A01 architecture | id=S11 | layout=arch_iso | text="Six schemas and a log" | motion="isometric blocks snap in left to right: source copy, src, stg + map, out, MRI Evolution, tgt, rec; an archive zone underneath; a log rail along the bottom" | beats=1.0;2.0;3.0;4.0;5.0;6.0 | family=drawn]]
**MARK:** Here's an architecture you can draw on one page. It starts with a restored copy of Maximo, labelled with its date. Never production.
[[+ step=2 | motion="src block lands"]]
The copy is landed as a snapshot with a run number.
[[+ step=3 | motion="stg and map blocks"]]
Rules and value maps are applied in staging, producing in-scope records with their keys.
[[+ step=4 | motion="out block with file icons"]]
The out area produces import-template files per wave, each with a checksum.
[[+ step=5 | motion="MRI Evolution block; arrow out to tgt"]]
Those go into MRI Evolution through its own documented route. And the results come back out through saved, manifested exports into a target snapshot.
[[+ step=6 | motion="rec block and archive zone light"]]
Then reconciliation runs, and everything that stayed behind lands in an archive zone with its bucket tag. Notice what isn't on this picture: any arrow that writes to Maximo, and any arrow that reads the target's database directly.
[[PX102 broll | id=SP102 | layout=photo_split | text="Both are deliberate. The source stays…" | broll="Building-management control room with screens, people out of focus, no logos" | kw="control room screens building management; operations centre monitors" | src="Pexels, Pixabay or Unsplash" | motion="slow Ken Burns 100 to 107%" | fallback="drawn illustration in house style: Building-management control room with screens, gentle parallax" | family=photo]]
Both are deliberate. The source stays untouched, so every dry run starts from the same truth. And the target is reached only the way its supplier supports, so nothing you rehearse depends on a privilege you won't have on the night.
[[CK01 slide | layout=v1_checklist | slide_style="multi-box slide in the version-1 house style (boxes, arrows, highlight bar), animated: boxes enter one by one on the spoken word, highlight moves to the item being named, boxes slide or scale" | id=S12 | text="Two properties of every step" | items="Logged: run, step, rows in, rows out, status; Idempotent: run twice = run once" | motion="items tick; progress ring fills" | family=slide]]
Every step needs two properties. Logged: a row per step with run number, rows in, rows out and status.
[[+ step=2 | motion="highlight bar moves to the next box; the box just named scales up slightly"]]
A dry run you can't replay from its log is an anecdote. And idempotent: running a step twice gives the same result as once.
[[+ step=3 | motion="highlight bar moves to the next box; the box just named scales up slightly"]]
Each step clears its own output for the run before writing, keys are deterministic, and files carry the run number.
[[+ step=4 | motion="highlight bar moves to the next box; the box just named scales up slightly"]]
When a step fails at two in the morning, you fix and re-run that step, not the whole night.
[[K05 kinetic | id=S12b | layout=kt_block | text="Re-run the step, not the night." | motion="block text drops" | sfx=tick | family=drawn]]
Time every step on every dry run, too. By the third rehearsal, those timings are your cut-over plan, and the slowest step tells you exactly where tuning effort will pay back.
[[+ step=2 | motion="key phrase of the sentence punches in, replacing the previous words"]]
And choose a staging engine your team writes its best SQL in. Translating between database engines is a cost you pay on every query, on every dry run.

---

## 3. Out of Maximo

[[CW chapter_wipe | id=S13 | chapter=3 | text="Out of Maximo" | hold=0.6 | sfx=whoosh | family=transition]]
[[X01 slide | layout=v1_matrix | slide_style="multi-box slide in the version-1 house style (boxes, arrows, highlight bar), animated: boxes enter one by one on the spoken word, highlight moves to the item being named, boxes slide or scale" | id=S14 | text="Four routes out" | rows="SQL on a restored copy; REST and JSON API; MxLoader; Replication" | cols="Good for; Watch-outs" | motion="rows build with ticks and caution icons" | beats=1.0;2.5;4.0;5.5 | family=slide]]
**MARK:** Four routes out of Maximo. SQL on a restored copy does everything: profiling, rules, extraction, reconciliation. It's the most transparent, and it's what most programmes use.
[[+ step=2 | motion="row 2"]]
The REST API, with select and where parameters and an API key per integration user, is useful for small objects and for checks while the source is still live.
[[+ step=3 | motion="row 3; credit chip 'MxLoader by Bruno Portaluri'"]]
MxLoader, the Excel tool by Bruno Portaluri, is brilliant for spot extracts and for data owners reviewing lists. It isn't a pipeline, though: no orchestration, and hard to audit at volume.
[[+ step=4 | motion="row 4 greys"]]
And replication or change capture, which is rarely worth the complexity for a one-off move.
[[CD01 code | id=S15 | layout=code_terminal | lang=http | label="Illustrative, confirm for your release" | text="A live check through the API" | motion="a GET request types in with oslc.select and oslc.where; a JSON page returns; a count badge reads 500 per page" | beats=1.5;3.0 | family=drawn]]
A typical live check: ask the work-order object structure for open records, just the fields you need, five hundred per page.
[[+ step=2 | motion="highlight moves to the clause being described; the matching result rows pulse"]]
Confirm the object structures on your own release. And keep the key in a header, never in the address.
[[PH photo | id=S15b | layout=photo_full | text="Read-only, always" | photo="Full-bleed: storage array in soft blue light, no brand" | kw="storage array data centre blue" | src="Pexels or Pixabay" | motion="Ken Burns 100 to 107%" | fallback="drawn illustration in house style: storage array in soft blue light, gentle parallax" | family=photo]]
Whichever route you use, the source is read-only. The migration never writes to Maximo. If a record needs fixing in the source, the data owner fixes it through the application, with its own validation, and the next dry run picks it up.
[[+ step=2 | motion="cut to a second framing of the same subject (tighter crop, slow push continues); caption updates to the phrase just spoken"]]
That way, the fix survives into the archive too.

---

## 4. Choosing tools

[[CW chapter_wipe | id=S16 | chapter=4 | text="Choosing tools" | hold=0.6 | sfx=whoosh | family=transition]]
[[C02 chart | id=S17 | layout=chart_duo | tag="Synthetic example" | text="Weighted scores (of 500)" | motion="horizontal bars: SQL scripts 405, pipeline 390, lakehouse 340, SSIS 315, Pentaho 265; weights listed beside" | beats=1.0;2.0;3.0 | sfx=tick | family=drawn]]
**MARK:** Score the options against weights you agree before you look at the options. In a synthetic programme with a strong SQL team: plain SQL scores four hundred and five out of five hundred.
[[+ step=2 | motion="highlight moves to the element just named; next label slides in"]]
A managed pipeline tool, three ninety. The lakehouse, three forty.
[[+ step=3 | motion="a slider for 'time to first dry run' slides from 15 to 0; 'archive synergy' slides from 15 to 30"]]
Now watch what happens if you drop "time to first dry run" from the weights, and double "archive synergy".
[[+ step=4 | motion="bars re-sort: lakehouse 400, pipeline 390, SQL 375; a red flag pops 'on the critical path?'"]]
The lakehouse wins, four hundred to three ninety to three seventy-five. That's the marina's decision, made in a spreadsheet.
[[PX103 broll | id=SP103 | layout=photo_full | text="Weights are decisions. Make them in…" | broll="Server racks with blue light, slow dolly, no brand" | kw="server racks blue light data centre" | src="Pexels, Pixabay or Unsplash" | motion="slow Ken Burns 100 to 107%" | fallback="drawn illustration in house style: Server racks with blue light, gentle parallax" | family=photo]]
Weights are decisions. Make them in daylight.
[[CH01 challenger | id=S18 | text="So we should never use a lakehouse?" | motion="question card; words appear with the voice" | family=drawn]]
**CHALLENGER:** So the answer is never to use a lakehouse for a migration?
[[MG01 migration_path | id=S19 | layout=lanes | text="Two lanes, one snapshot" | steps="Migration: SQL + pipeline; Archive platform: built in parallel" | motion="two lanes run side by side from the same src snapshot; the migration lane reaches cut-over; the archive lane joins later" | beats=1.0;2.5;4.0 | family=drawn]]
**MARK:** No. The answer is to keep it off the critical path. Run the migration on the mixed approach most programmes end with: SQL for rules, mapping and reconciliation, and a pipeline tool for orchestration, retries and alerts.
[[+ step=2 | motion="archive lane lights"]]
Build the archive platform in parallel, landing the same snapshots.
[[+ step=3 | motion="archive lane joins at retirement"]]
If it's ready at cut-over, the archive lands there. If not, it lands in a plain database and moves later. Nobody waits.

---

## 5. Into MRI Evolution

[[CW chapter_wipe | id=S20 | chapter=5 | text="Into MRI Evolution" | hold=0.6 | sfx=whoosh | family=transition]]
[[BR01 broll | id=S21 | layout=photo_split | text="Files in, exports out" | broll="Close-up: data-centre rack lights blinking, no logos" | kw="server rack lights closeup" | src="Pexels or Pixabay video" | motion="slow push-in" | fallback="drawn illustration in house style: data-centre rack lights blinking, gentle parallax" | family=photo]]
**MARK:** On the receiving side, MRI Evolution runs on SQL SERVER and is hosted, with separate production and test subscriptions.
[[+ step=2 | motion="cut to a second framing of the same subject (tighter crop, slow push continues); caption updates to the phrase just spoken"]]
MRI's public service definition describes data migration as extract, cleanse, load into import templates, then upload and validate.
[[A02 architecture | id=S22 | layout=arch_flow | text="Three routes in" | steps="Import templates; Web services; Provider-assisted load" | motion="three arrows into the Evolution block; a fourth arrow 'direct database load' fades out with a question mark" | beats=1.0;2.5;4.0;5.5 | family=drawn]]
So you have three routes in. Import templates, which is the main one.
[[+ step=2 | motion="web services arrow"]]
Web services, which an earlier public listing describes; confirm what your release actually offers.
[[+ step=3 | motion="provider-assisted arrow"]]
And provider-assisted loads, common during mobilisation.
[[+ step=4 | motion="direct DB arrow fades"]]
Direct database loading isn't publicly described, so don't plan on it for a hosted service. For each object, confirm with MRI which template covers it, what's mandatory, what the validation messages look like, the batch sizes, and how errors come back.
[[+ step=5 | motion="highlight moves to the element just named; next label slides in"]]
Then design for files in, exports out. One more thing to ask MRI early: what comes back when a template row fails.
[[+ step=6 | motion="highlight moves to the element just named; next label slides in"]]
A clear error file, per row, with the legacy reference on it, is worth more than any throughput figure, because it feeds straight into your load-exception register.
[[+ step=7 | motion="highlight moves to the element just named; next label slides in"]]
Ask, too, how many template loads you can run in a day, and who presses the button. If the provider runs every load, a dry run is booked like a meeting, and four dry runs become a calendar problem as much as a technical one.

---

## 6. Parity, cost, security

[[CW chapter_wipe | id=S23 | chapter=6 | text="Parity, cost, security" | hold=0.6 | sfx=whoosh | family=transition]]
[[CP01 slide | layout=v1_comparison | slide_style="multi-box slide in the version-1 house style (boxes, arrows, highlight bar), animated: boxes enter one by one on the spoken word, highlight moves to the item being named, boxes slide or scale" | id=S24 | tag="Synthetic example" | text="Test vs production" | left="Test: priorities P1–P6" | right="Production: priorities P1–P3" | motion="split screen; a full outer join line draws between them; three codes highlight red 'missing in production'" | family=slide]]
**MARK:** You rehearse in test. You execute in production. If their configuration differs, the rehearsal proves nothing. So before every dry run and before cut-over, export the reference lists from both environments and compare them with a full outer join.
[[+ step=2 | motion="highlight bar moves to the next box; the box just named scales up slightly"]]
In one example programme, the check ran on the Thursday before cut-over and found three priority codes set up in test, but not yet in production.
[[+ step=3 | motion="highlight bar moves to the next box; the box just named scales up slightly"]]
Every open call and task uses a priority. Compare descriptions as well as codes, and treat an empty description on one side as a difference: a code that exists in both places but means something else in each is worse than a missing one, because nothing rejects it.
[[+ step=4 | motion="highlight bar moves to the next box; the box just named scales up slightly"]]
Without the check, wave seven would have rejected most of the open work at one in the morning on Saturday.
[[+ step=5 | motion="highlight bar moves to the next box; the box just named scales up slightly"]]
With it, the codes were added on Friday morning.
[[K03 kinetic | id=S25 | layout=kt_plate | text="Thursday's check. Friday's fix. Saturday's calm." | motion="three phrases flip in on a plate" | family=drawn]]
Thursday's check, Friday's fix, Saturday's calm.
[[M01 metric | id=S26 | layout=metric_dots | tag="Synthetic example" | text="155 to 256 person-days" | motion="a dot range from 155 to 256 with a marker at about 190; a monthly dual-running cost dot strip grows to the right" | beats=1.0;2.5;4.0 | sfx=tick | family=drawn]]
Now cost. No prices; they change. Drivers. Objects in scope, scope rules, value maps, dry runs, cut-over, and the archive.
[[SL01 slide | id=SL01 | layout=v1_boxes | slide_style="version-1 multi-box slide: boxes enter one by one on the spoken word, highlight bar moves to the item being named, boxes slide and scale" | text="Six cost drivers" | boxes="Objects in scope; Scope rules; Value maps; Dry runs; Cut-over; Archive" | family=slide]]
 In one example programme that adds up to about a hundred and ninety person-days for the migration team, with a range of a hundred and fifty-five to two hundred and fifty-six.
[[+ step=2 | motion="highlight bar moves to the next box; the box just named scales up slightly"]]
Present the range, not the point. A sponsor who hears "about a hundred and ninety" plans for exactly that.
[[+ step=3 | motion="highlight bar moves to the next box; the box just named scales up slightly"]]
A sponsor who sees the range plans contingency.
[[PF01 slide | layout=v1_pitfall | slide_style="multi-box slide in the version-1 house style (boxes, arrows, highlight bar), animated: boxes enter one by one on the spoken word, highlight moves to the item being named, boxes slide or scale" | id=S27 | text="Dual running: the hidden line" | motion="card shakes; a month counter ticks; flips to 'monthly rate × months, shown up front'" | sfx=tick | family=slide]]
Then the hidden line: dual running. Every month of Maximo and MRI Evolution side by side carries two systems' licence, support, infrastructure and people.
[[+ step=2 | motion="highlight bar moves to the next box; the box just named scales up slightly"]]
Model it as a monthly rate, and show the sponsor what a one-month slip costs. And check the support position.
[[+ step=3 | motion="highlight bar moves to the next box; the box just named scales up slightly"]]
IBM ended base support for Maximo seven point six point one on the thirtieth of September twenty twenty-five, and the one-year extended support, open only to seven point six point one point three or later, ended in September twenty twenty-six.
[[+ step=4 | motion="highlight bar moves to the next box; the box just named scales up slightly"]]
What can remain is sustained support: help with known problems, no new fixes.
[[K06 kinetic | id=S27b | layout=kt_center | text="No new fixes." | motion="words punch in; a month counter beside them keeps ticking" | sfx=tick | family=drawn]]
So price each month of dual running twice: once for the second system, and once for the risk of running the first one with nobody to fix it.
[[+ step=2 | motion="key phrase of the sentence punches in, replacing the previous words"]]
Freeze changes to the source, test that you can restore it, and keep the month counter visible to the sponsor.
[[+ step=3 | motion="key phrase of the sentence punches in, replacing the previous words"]]
That decision belongs at the start of the programme, not in month nine. A sponsor who sees the monthly cost on day one protects the cut-over date; a sponsor who sees it in month nine asks why nobody said so.
[[CH02 challenger | id=S28 | text="Is the staging database really a security risk?" | motion="question card; words appear with the voice" | family=drawn]]
**CHALLENGER:** And security? It's only a staging database.
[[PH photo | id=S29 | layout=photo_frame | text="The most sensitive system this quarter" | photo="Framed: padlock on a server cabinet door, no brand" | kw="padlock server cabinet" | src="Pexels or Unsplash" | motion="Ken Burns 100 to 106%" | fallback="drawn illustration in house style: padlock on a server cabinet door, gentle parallax" | family=photo]]
**MARK:** For the duration of the migration, it's one of the most sensitive systems you own. Names, phone numbers and email addresses of staff and callers, because help-desk tickets are full of them.
[[+ step=2 | motion="cut to a second framing of the same subject (tighter crop, slow push continues); caption updates to the phrase just spoken"]]
Supplier bank details, if finance is in scope. And years of free text nobody has ever reviewed. Named access only.
[[+ step=3 | motion="cut to a second framing of the same subject (tighter crop, slow push continues); caption updates to the phrase just spoken"]]
Mask personal data in every copy that doesn't need it. Encrypt, log access, and give every copy a deletion date.
[[+ step=4 | motion="cut to a second framing of the same subject (tighter crop, slow push continues); caption updates to the phrase just spoken"]]
The migration is a processing activity, so record it like one.
[[BR02 broll | id=S29b | layout=photo_split | text="Top risks, owned" | broll="Close-up: hand moving a magnet on a whiteboard grid, face not shown" | kw="whiteboard magnets planning hand" | src="Pexels or Pixabay video" | motion="slow push-in" | fallback="drawn illustration in house style: hand moving a magnet on a whiteboard grid, gentle parallax" | family=photo]]
Put all of this on a short risk register, with owners. Tooling on the critical path. Test and production drifting apart.
[[+ step=2 | motion="cut to a second framing of the same subject (tighter crop, slow push continues); caption updates to the phrase just spoken"]]
Value maps late because owners are busy. A ledger that won't close. Personal data in staging. And the support gap on the source.
[[+ step=3 | motion="cut to a second framing of the same subject (tighter crop, slow push continues); caption updates to the phrase just spoken"]]
Six risks, six owners, reviewed every fortnight. If a risk has no owner's name next to it, it isn't on a register.
[[+ step=4 | motion="cut to a second framing of the same subject (tighter crop, slow push continues); caption updates to the phrase just spoken"]]
It's on a wish list.

---

## 7. Recap

[[CW chapter_wipe | id=S30 | chapter=7 | text="Recap" | hold=0.6 | sfx=whoosh | family=transition]]
[[P02 presenter | id=S31 | slot=[MARK ON SCREEN] | layout=recap_site | text="Key takeaways" | items="Keep the platform off the critical path; Six schemas, logged and idempotent; SQL on a restored copy; Files in, exports out; Parity check before every run; Cost as a range, dual running per month; Treat staging as sensitive" | motion="recap cards stack beside the name card" | family=drawn]]
**MARK:** So. Choose tools for this problem, and keep next year's platform off the critical path. Draw the architecture on one page, and make every step logged and idempotent.
[[+ step=2 | motion="next recap card or key phrase highlights beside the name card"]]
Extract with SQL from a restored copy. Expect files in and exports out of a hosted target. Check environment parity before every run.
[[+ step=3 | motion="next recap card or key phrase highlights beside the name card"]]
Present cost as a range, with dual running priced per month. And treat staging as one of your most sensitive systems.
[[+ step=4 | motion="next recap card or key phrase highlights beside the name card"]]
None of this is glamorous. That's the point. The architecture that wins is the one that gets you to a closed ledger soonest.
[[K04 kinetic | id=S32 | layout=kt_block | text="10,000 in. 10,000 out. 400 wrong." | motion="block text; '400' in red" | sfx=tick | family=drawn]]
Next time: reconciliation. Ten thousand in, ten thousand out, and four hundred of them wrong. Including a single word in a query that made two hundred work orders vanish.
[[E01 end_card | id=S33 | text="Thanks for watching" | next="Ten thousand in, ten thousand out, four hundred wrong: reconciliation" | author="Flavio Negri, SCAITECHS LTD" | ai_notice="Presented by an AI-generated presenter" | disclaimer="Synthetic examples. SCAITECHS LTD accepts no responsibility for errors in calculations, information or advice. MRI Software is not affiliated with SCAITECHS LTD." | hold=20 | family=transition]]
The full article is on the SCAITECHS website. Thanks for watching.

---

## Data payloads (YAML, keyed by scene id)

```yaml
data:
  S01: {synthetic: true, platform_weeks: 9, migration_weeks: 6}
  S07: {synthetic: true, workstreams: ["Identity", "Network", "Workspace design", "Consumption cost model", "Data-protection review"], migration_logic_weeks: 6}
  S08: {synthetic: true, extra_months: 2}
  S15:
    code: |
      GET /maximo/oslc/os/mxwo?lean=1
          &oslc.select=wonum,siteid,status,historyflag,reportdate
          &oslc.where=historyflag=0
          &oslc.pageSize=500
      apikey: <migration integration user key>
  S17:
    synthetic: true
    weights_a: {transparency: 25, skills: 20, orchestration: 15, time_to_first_dry_run: 15, volume: 10, archive_synergy: 15}
    scores_a: {sql: 405, pipeline: 390, lakehouse: 340, ssis: 315, pentaho: 265}
    weights_b: {transparency: 25, skills: 20, orchestration: 15, time_to_first_dry_run: 0, volume: 10, archive_synergy: 30}
    scores_b: {lakehouse: 400, pipeline: 390, sql: 375}
  S24: {synthetic: true, missing_in_production: ["P4", "P5", "P6"]}
  S26: {synthetic: true, low: 155, likely: 188.5, high: 256}
```
