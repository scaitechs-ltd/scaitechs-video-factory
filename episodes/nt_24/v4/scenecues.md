---
title: NT_24 scene cues v4.0 (Visual Standard v3 engine, rewrite of 22 Dec 2026)
clearance: public
source: narration.md in this folder (narration below is identical, word for word)
author: Flavio Negri
presenter: Ada (AI-generated presenter, labelled as AI on screen)
method: "Written from the compact source with tools/build.py; est times at 150 wpm; checked with the pre-gate in this folder's review.md. Engine gate tools/gate_v3.py runs only after narration is recorded and rendered."
---

# The First 90 Days of a CAFM or EAM Contract: Mobilisation and Data Gathering

**Series:** CAFM and EAM operations. No episode numbers on screen. **Presenter:** Ada (AI-generated, labelled on screen; no face until Flavio decides on faces). **Challenger:** placeholder voice `[CHALLENGER]`, name not approved.
**Accent colour:** SCAITECHS navy #1B2A41, gate green #2E7D32, risk red #C62828. **Episode identity (must differ from siblings):** "gated 90-day Gantt with four gates lighting A to D; hero diagram = the data gate where a file is held in staging until it passes". **Opening:** "cold open as a mini-story: B-roll of an office at night, the portal login greys out at midnight; then a 15 / 85 counter"
**Structure (own to this episode, see ../VARIETY.md):** opening type Mini-story (midnight); hero visual: the gated 90-day Gantt and the data gate where a file is held in staging until it passes; chapter card: gate barrier: a barrier arm lifts and a day counter shows the chapter number; intro title, presenter PiP over a photo, roadmap; chapter openers AAAAPAA (P photo, K kinetic then photo, Q presenter PiP over photo, A presenter then photo), close: hero diagram reprise as the recap, then presenter, then end card; running device: the 90-day Gantt returns as a thin strip along the bottom; this chapter's bar fills and its gate marker lights.
**Format:** 16:9 master 1920x1080, long format. Product names in full; DB2, ORACLE, SQL SERVER in capitals on screen; Microsoft product names as Microsoft writes them ("SQL Server Reporting Services": open house-style decision for Flavio).

## How to read this file

- Same conventions as MAS92_Ep00_SceneCues_v3.1: cues in `[[...]]` on their own line, stripped before TTS; a scene lasts until the next scene cue; `[[+ ...]]` is a build step aligned to the next word; data payloads in the YAML block at the end, keyed by scene id.
- Asset policy: Pexels, Pixabay or Unsplash only, logged in assets/manifest.csv; no logos, no recognisable people, no real client sites, no AI images imitating product screens. Simulated product screens are drawn by the engine and labelled "Simulated screen". Every scenario number carries the tag "Synthetic example".
- Every scene carries `family=drawn|photo|slide` (addendum 22 Dec 01:40): drawn = new v3 engine scenes; photo = real stock photo or B-roll with slow Ken Burns, with a `stock` search query and a drawn `fallback`; slide = version-1-style multi-box slide, animated (boxes enter one by one, highlight moves, boxes slide or scale). Never more than two scenes in a row from one family; chapter wipes are furniture and not counted.
- `est` is an estimate at 150 words a minute; the engine re-times every scene against the recorded narration.

## Notes for the illustrator and the render

- Peer review: absorb the "first meetings to feasibility" and "mobilisation toolkit" episodes into this one (outside this rewrite's set). This rewrite opens on the portal that closes on the last day, as the review asked, and leads with the 15% register figure.
- Facts: mobilisation length 30 days to 3 months (CBRE, 3 Aug 2022); 15% fully accurate registers (SFG20 State of FM 2026, Electrical Times 21 Apr 2026; quote the 15% from the body, not the headline). ICO controller/processor contract requirements referenced, not quoted.
- Synthetic numbers are new (version 1 used a 46-building example). Survey shares sum to 100%: 81 + 11 + 3 + 5. Evidence: 47 = 31 found + 16 inspected early.
- Hero diagram: the gated 90-day Gantt (0B roadmap, chapter 2) and the staging gate (chapter 4).

---

## 0. Hook

[[T01 hook_burst | id=S01 | family=photo | text="The portal closes at midnight." | broll="Real B-roll (stock clip) with drawn overlay: a login page for an abstract portal; a clock reaches midnight and the page greys out; behind it a counter reads 15 percent green, 85 percent amber" | kw="login screen abstract; midnight clock" | motion="drawn plate push-in from frame 1; words punch in" | beats=0.8;1.8;2.8;3.8 | sfx=whoosh | stock="login screen abstract" | fallback="v3 drawn illustration of the same subject in line art, accent colour, slow push-in" | opening_style="mini-story: night office, clock ticks to midnight, portal login greys out" | est="0:00.0-0:12.0 (12 s)"]]
**ADA:** On the last day of the old contract, at midnight, the outgoing provider's portal closes. Every certificate you didn't download is now a phone call, a favour, or a gap.
[[T08 metric | id=S02 | family=drawn | text="15% fully accurate" | motion="two counters: 15% rolls up, 85% rolls up beside it in amber" | beats=1.0;2.0;3.0;4.0 | est="0:12.0-0:12.0 (0 s)"]]
[[TS title_slide | id=S03 | family=drawn | text="The first 90 days" | motion="title elements slide in staggered 0.1 s" | beats=1.0;2.0 | series="CAFM and EAM operations" | subtitle="Contract mobilisation and data gathering" | est="0:12.0-0:26.0 (14 s)"]]
And the asset register you inherit? In SFG20's twenty twenty-six survey, only fifteen percent of facilities teams said theirs was fully accurate. Today, a ninety-day plan that assumes yours is one of the other eighty-five.

---

## 0B. What you'll get

[[T03 pip | id=S04 | family=photo | pip=Ada | lower_third="Ada, AI presenter, SCAITECHS Academy + AI-presenter label (4 s)" | text="Ada, AI-generated presenter" | kw="office planning wall" | main="roadmap pre-roll: the stops flash by fast, then settle" | motion="presenter picture-in-picture lower right; main panel animates" | beats=0.5;2.0 | stock="office planning wall" | fallback="v3 drawn illustration of the same subject in line art, accent colour, slow push-in" | layout_hint="presenter PiP over a real photo plate" | est="0:26.0-0:32.8 (7 s)"]]
**ADA:** I'm Ada, an AI-generated presenter. Everything here is generic and synthetic: no real contract, client or date.
[[T14 timeline | id=S05 | family=photo | layout="a 90-day Gantt: seven stops are bars with four gate markers" | text="The route" | steps="Three patterns that hurt for years; Four phases, four gates; The data request; Profile before you load; The Day 30 minimum; Verify on site; A synthetic mobilisation" | motion="roadmap as a 90-day Gantt: seven stops are bars with four gate markers; real stock photo plate behind, slow Ken Burns" | beats=0.5;1.5;2.5;3.5;4.5;5.5;6.5 | stock="office planning wall sticky notes" | fallback="v3 drawn roadmap of the same shape" | est="0:32.8-0:53.2 (20 s)"]]
Here's the route. Three patterns that hurt a contract for years. Four phases with four gates. The data request that gets you usable files. Profiling every file before it touches the live system. The minimum you need on day thirty. Verifying on site. And a full synthetic mobilisation, with its numbers.

---

## 1. Three patterns that hurt for years

[[CW chapter_wipe | id=S06 | chapter=1 | text="Three patterns that hurt for years" | hold=0.6 | sfx=whoosh | motion="0.6 s chapter card, this episode's own design: gate barrier: a barrier arm lifts and a day counter shows the chapter number; chapter bar updates"]]
[[T02 presenter | id=S07 | family=drawn | slot=[ADA ON SCREEN] | text="Most pain starts here" | motion="gentle push-in; AI-presenter label in the corner" | beats=0.5;2.0 | layout_hint="presenter opens the chapter to camera; chapter question as a side caption" | est="0:53.8-0:58.6 (5 s)"]]
**ADA:** Mobilisation is the stretch between contract award and the service running steadily.
[[PH photo | id=S08 | family=photo | text="Most pain starts here" | photo="Full-bleed: boxes of files being carried through a doorway into an empty office, no faces, no logos" | kw="moving boxes office doorway; carrying archive boxes" | src="Pexels or Pixabay" | motion="Ken Burns 100 to 106%" | beats=1.5;3.5 | stock="moving boxes office doorway" | fallback="v3 drawn illustration of the same subject in line art, accent colour, slow push-in" | est="0:58.6-1:17.4 (19 s)"]]
Industry guidance puts it anywhere from thirty days to three months, and it's the stretch where the outgoing team is leaving, the new team is arriving, and nobody yet owns the data. And most of the pain in a maintenance contract can be traced back to it.
[[T04 architecture | id=S09 | family=drawn | text="Three patterns" | motion="three cards drop as named; each casts a long shadow labelled 'year 1, year 2, year 3'" | beats=1.0;2.0;3.0;4.0 | est="1:17.4-1:51.8 (34 s)"]]
Three patterns repeat. The register is loaded exactly as received, never compared with the buildings, so for three years engineers visit assets that were removed and miss ones that were installed. Planned maintenance is switched on before anyone trusts the data, so the first week brings hundreds of tasks for the wrong assets, and the engineers stop believing the system. And statutory compliance is assumed rather than evidenced, with the certificates for the first quarter's inspections sitting in a box, an inbox, or behind that portal.
[[KT kinetic | id=S10 | family=photo | text="Discipline, not software." | kw="moving boxes office doorway; carrying archive boxes" | motion="words punch in on the spoken word; accent underline draws" | sfx=tick | stock="moving boxes office doorway" | fallback="v3 drawn illustration of the same subject in line art, accent colour, slow push-in" | layout_hint="kt_plate: words over a real stock photo plate, slow Ken Burns" | est="1:51.8-1:54.6 (3 s)"]]
None of these is a software problem.
[[T03 pip | id=S11 | family=drawn | pip=Ada | text="Four questions decide it" | main="four questions on a card: who asks for which data, by when, how it's checked, who signs it off" | motion="presenter picture-in-picture lower right; main panel animates" | beats=1.0;2.0;3.0;4.0 | est="1:54.6-2:03.8 (9 s)"]]
They're all mobilisation discipline. Who asks for which data, by when? How is it checked? And who signs it off before it's used?
[[T14 timeline | id=S12 | family=slide | text="Tracker: Three patterns that hurt for years" | motion="running device: the 90-day Gantt returns as a thin strip along the bottom; this chapter's bar fills and its gate marker lights" | beats=0.5;1.5;2.5 | est="2:03.8-2:07.8 (4 s)"]]
The rest of this episode is those four questions, answered.

---

## 2. Four phases, four gates

[[CW chapter_wipe | id=S13 | chapter=2 | text="Four phases, four gates" | hold=0.6 | sfx=whoosh | motion="0.6 s chapter card, this episode's own design: gate barrier: a barrier arm lifts and a day counter shows the chapter number; chapter bar updates"]]
[[T02 presenter | id=S14 | family=drawn | slot=[ADA ON SCREEN] | text="Ninety days on one page" | motion="gentle push-in; AI-presenter label in the corner" | beats=0.5;2.0 | layout_hint="presenter opens the chapter to camera; chapter question as a side caption" | est="2:08.4-2:11.6 (3 s)"]]
**ADA:** Count days from contract award as day zero.
[[PH photo | id=S15 | family=photo | text="Ninety days on one page" | photo="Full-bleed: a large wall planner with four coloured bands and sticky notes, no readable text" | kw="project wall planner; gantt chart wall" | src="Pexels or Pixabay" | motion="Ken Burns pan across the bands" | beats=1.5;3.5 | stock="project wall planner" | fallback="v3 drawn illustration of the same subject in line art, accent colour, slow push-in" | est="2:11.6-2:20.4 (9 s)"]]
We'll show service starting on day thirty, which is common but not universal, so move every number to fit your own contract.
[[T05 migration_path | id=S16 | family=drawn | text="Four phases, four gates" | steps="Day 0-7 set-up, Gate A; Day 8-30 gather and baseline, Gate B; Day 31-60 verify and correct, Gate C; Day 61-90 stabilise and hand over, Gate D" | motion="gated Gantt draws; each gate lights green as named" | beats=1.0;2.0;3.0;4.0;5.0 | est="2:20.4-2:51.2 (31 s)"]]
Phase zero, the first week, is set-up. It ends at gate A, when the data requests are out and the data terms are signed. Phase one runs to day thirty: gather and baseline, ending at gate B, ready for service. Phase two runs to day sixty: verify and correct, ending at gate C, when the baseline register is signed. Phase three runs to day ninety: stabilise and hand over, ending at gate D, when mobilisation formally closes.
[[KT kinetic | id=S17 | family=drawn | text="Day 30 needs enough, not everything." | motion="words punch in on the spoken word; accent underline draws" | sfx=tick | est="2:51.2-2:54.0 (3 s)"]]
And here's the idea that matters most.
[[T13 checklist | id=S18 | family=slide | text="The Day 30 minimum" | items="Take calls against every building; Raise reactive work with the right clocks; Track statutory items due in 90 days; Record what engineers do" | motion="items tick on the spoken word; progress ring fills" | beats=1.0;2.0;3.0;4.0 | sfx=tick | est="2:54.0-3:15.2 (21 s)"]]
On day thirty you need enough in the system to take calls, raise reactive work with the right priorities, track every statutory inspection that falls due, and record what engineers do. You don't need the perfect asset hierarchy. Trying to load everything perfectly before service starts is the most common reason mobilisations slip.
[[T15 challenger | id=S19 | family=drawn | who=[CHALLENGER] | text="Why not move the start date until the data is right?" | motion="question card slides in from the right; words appear with the voice; music dips" | beats=1.5;3.5 | est="3:15.2-3:20.0 (5 s)"]]
**[CHALLENGER]:** Why not just move the start date until the data is right?
[[KT kinetic | id=S20 | family=drawn | text="The start date rarely moves." | motion="words punch in on the spoken word; accent underline draws" | sfx=tick | est="3:20.0-3:22.0 (2 s)"]]
**ADA:** Because it almost never moves.
[[T07 comparison | id=S21 | family=slide | text="Day 30 trusted against Day 40 complete" | motion="left: a small system, green ticks, live on day 30; right: a full system with amber question marks, live on day 40 after a missed date" | beats=1.0;2.5;4.0 | est="3:22.0-3:37.2 (15 s)"]]
Service commencement is written into the contract, tied to the outgoing provider's exit, to staff transfers and to the client's own plans. What you control is what you load by that date, and how well you've checked it.
[[T14 timeline | id=S22 | family=drawn | text="Tracker: Four phases, four gates" | motion="running device: the 90-day Gantt returns as a thin strip along the bottom; this chapter's bar fills and its gate marker lights" | beats=0.5;1.5;2.5 | est="3:37.2-3:43.2 (6 s)"]]
A smaller, trusted system on day thirty beats a complete, untrusted one on day forty.

---

## 3. Set-up and the data request

[[CW chapter_wipe | id=S23 | chapter=3 | text="Set-up and the data request" | hold=0.6 | sfx=whoosh | motion="0.6 s chapter card, this episode's own design: gate barrier: a barrier arm lifts and a day counter shows the chapter number; chapter bar updates"]]
[[T02 presenter | id=S24 | family=drawn | slot=[ADA ON SCREEN] | text="Names on day three" | motion="gentle push-in; AI-presenter label in the corner" | beats=0.5;2.0 | layout_hint="presenter opens the chapter to camera; chapter question as a side caption" | est="3:43.8-3:45.8 (2 s)"]]
**ADA:** Phase zero starts with people.
[[PH photo | id=S25 | family=photo | text="Names on day three" | photo="Full-bleed: a meeting table with seven name cards, faces out of frame, coffee cups" | kw="meeting table name cards; kickoff meeting table" | src="Pexels or Pixabay" | motion="Ken Burns 100 to 107%" | beats=1.5;3.5 | stock="meeting table name cards" | fallback="v3 drawn illustration of the same subject in line art, accent colour, slow push-in" | est="3:45.8-4:12.2 (26 s)"]]
By day three, name the roles in writing: a mobilisation lead who owns the plan, the gates and the risk log; the client's contract manager; leads for data, systems, compliance and operations; and a named contact at the outgoing provider. Then hold a short weekly board from week one to week thirteen, with a one-page status: gates, top risks, data received against requested, and decisions needed.
[[T03 pip | id=S26 | family=drawn | pip=Ada | text="Data terms before data" | main="data terms card: purpose, minimum data, security, sub-processors, return or deletion at the end" | motion="presenter picture-in-picture lower right; main panel animates" | beats=1.0;2.0;3.0;4.0 | est="4:12.2-4:37.8 (26 s)"]]
Before any file moves, settle the data terms, because asset data usually carries some personal data: occupants in room schedules, contact names, engineers on history records. In the UK, the Information Commissioner's Office lists what a controller and processor contract must cover. This isn't legal advice, so involve the data protection officers on both sides, and ask only for the data each purpose needs.
[[KT kinetic | id=S27 | family=drawn | text="Request access on day one." | motion="words punch in on the spoken word; accent underline draws" | sfx=tick | est="4:37.8-4:39.8 (2 s)"]]
One habit saves a week.
[[PH photo | id=S28 | family=photo | text="Passes take longer than plans" | photo="Full-bleed: a security desk with visitor passes and lanyards in a tray, no faces" | kw="visitor passes lanyards; security desk passes" | src="Pexels or Pixabay" | motion="Ken Burns 100 to 106%" | beats=1.5;3.5 | stock="visitor passes lanyards" | fallback="v3 drawn illustration of the same subject in line art, accent colour, slow push-in" | est="4:39.8-4:49.0 (9 s)"]]
Request accounts, remote access, building passes and system roles on day one, because they often take longer than the whole of phase zero.
[[T12 code | id=S29 | family=slide | text="A request that gets a usable file" | motion="vague request 'please send the asset register' strikes through; the specific request types in" | beats=1.0;2.5;4.0 | label="Illustrative request line" | lang="text" | est="4:49.0-5:24.2 (35 s)"]]
Then the data request itself. One request per data area, each with an owner on the receiving side, a format, a due date and a definition of complete. Ask for "the asset register", and you'll get whatever is easiest to export, usually a report designed for something else, with columns nobody can explain. Ask for one row per maintainable asset, with eighteen named columns, in your template, by day ten, including last service date and evidence reference for every statutory item, and you'll get something you can use.
[[T06 matrix | id=S30 | family=slide | text="Fourteen data areas" | cols="Owner; Due; Complete means" | rows="Locations; Asset register; Statutory register; Planned maintenance; Open work; History; People and suppliers" | motion="grid builds row by row; statutory register row glows red as priority" | beats=1.0;2.0;3.0;4.0 | est="5:24.2-5:44.2 (20 s)"]]
The full list has fourteen areas, from locations and assets through statutory registers, open work, people, suppliers, spares, documents and existing interfaces. It's in the article. On screen, the one to chase hardest: the statutory register, because it's the only one with a legal deadline inside your first ninety days.
[[T14 timeline | id=S31 | family=drawn | text="People data has its own clock" | motion="line draws from transfer day backwards; a marker at minus 28 days labelled 'employee liability information'; a competence lane fills with gas, electrical, refrigerant, work at height chips, each with an expiry date" | beats=1.0;2.0;3.0;4.0 | est="5:44.2-6:19.4 (35 s)"]]
[[+ step=2 | text="28 days before transfer"]]
[[+ step=3 | text="Competences as skills"]]
People data has its own clock. Under the UK's TUPE rules, the outgoing employer must give the incoming one employee liability information at least twenty-eight days before the transfer. That's personal data, and it belongs with HR, not in mobilisation spreadsheets. What the system needs from it is narrower: which transferring engineers hold which competences, such as gas, electrical, refrigerant handling and work at height, with expiry dates. Load those as skills, so on day thirty the system only offers statutory work to people qualified to do it.

---

## 4. Profile before you load

[[CW chapter_wipe | id=S32 | chapter=4 | text="Profile before you load" | hold=0.6 | sfx=whoosh | motion="0.6 s chapter card, this episode's own design: gate barrier: a barrier arm lifts and a day counter shows the chapter number; chapter bar updates"]]
[[T02 presenter | id=S33 | family=drawn | slot=[ADA ON SCREEN] | text="Staging, not straight in" | motion="gentle push-in; AI-presenter label in the corner" | beats=0.5;2.0 | layout_hint="presenter opens the chapter to camera; chapter question as a side caption" | est="6:20.0-6:22.8 (3 s)"]]
**ADA:** Never load a file because it arrived.
[[PH photo | id=S34 | family=photo | text="Staging, not straight in" | photo="Full-bleed: a loading dock with pallets held behind a yellow line, waiting for inspection" | kw="loading dock pallets; warehouse inspection line" | src="Pexels or Pixabay" | motion="Ken Burns 100 to 106%" | beats=1.5;3.5 | stock="loading dock pallets" | fallback="v3 drawn illustration of the same subject in line art, accent colour, slow push-in" | est="6:22.8-6:34.0 (11 s)"]]
Load it into staging first: a set of tables in any database you have, holding the data exactly as received, with the file name and the load time.
[[T12 code | id=S35 | family=slide | text="Profiling queries (read-only)" | motion="query types; result cards pop: rows, complete, duplicates, orphans, statutory due without evidence" | beats=1.0;2.0;3.0;4.0 | label="Illustrative; staging tables, any database" | lang="sql" | est="6:34.0-7:17.6 (44 s)"]]
Then ask the same five questions of every file, and keep the answers, version by version, because they become the data quality history you hand over on day ninety. How many rows, and how complete is each mandatory column? How many duplicate references? How many orphans, meaning assets pointing at locations that don't exist? How many values outside the agreed lists, like asset classes? And how many statutory inspections fall due in the next ninety days without last-done evidence? That last one is the question that keeps a mobilisation lead awake, so run it first. Simple read-only queries answer each one, on D B two, Oracle or sequel server.
[[T11 risk_heatmap | id=S36 | family=drawn | text="The gate for the Day 30 load" | motion="five gate rules fill as named; the statutory rule is padlocked and never relaxes" | beats=1.0;2.0;3.0;4.0;5.0 | est="7:17.6-7:40.8 (23 s)"]]
Then agree a gate before anything reaches the live system. For example: mandatory columns at least ninety-five percent complete, no unexplained duplicates, orphans under two percent and each one listed, out-of-list values mapped, and every statutory item due in ninety days backed by evidence. Set your own numbers, but the statutory line is the one you never relax.
[[T15 challenger | id=S37 | family=drawn | who=[CHALLENGER] | text="What if the outgoing provider sends it late?" | motion="question card slides in from the right; words appear with the voice; music dips" | beats=1.5;3.5 | est="7:40.8-7:44.4 (4 s)"]]
**[CHALLENGER]:** And if the outgoing provider sends the register late?
[[KT kinetic | id=S38 | family=photo | text="Late data shrinks scope, not checks." | kw="loading dock pallets; warehouse inspection line" | motion="words punch in on the spoken word; accent underline draws" | sfx=tick | stock="loading dock pallets" | fallback="v3 drawn illustration of the same subject in line art, accent colour, slow push-in" | layout_hint="kt_plate: words over a real stock photo plate, slow Ken Burns" | est="7:44.4-7:47.2 (3 s)"]]
**ADA:** Then you load less, not less checked.
[[T03 pip | id=S39 | family=drawn | pip=Ada | text="Less, but checked" | main="two stacks: 'loaded at Day 30' (statutory items, buildings, open work) and 'through the gate in phase two' (everything else)" | motion="presenter picture-in-picture lower right; main panel animates" | beats=1.0;2.0;3.0;4.0 | est="7:47.2-7:55.6 (8 s)"]]
Go live with the statutory items and the buildings, and bring the rest in through the same gate in phase two.

---

## 5. Gate B and the open work handover

[[CW chapter_wipe | id=S40 | chapter=5 | text="Gate B and the open work handover" | hold=0.6 | sfx=whoosh | motion="0.6 s chapter card, this episode's own design: gate barrier: a barrier arm lifts and a day counter shows the chapter number; chapter bar updates"]]
[[PH photo | id=S41 | family=photo | text="Open work in flight" | photo="Full-bleed: a relay baton being passed between two hands, motion blur, no faces" | kw="relay baton handover; passing baton hands" | src="Pexels or Pixabay" | motion="Ken Burns 100 to 108%" | beats=1.5;3.5 | stock="relay baton handover" | fallback="v3 drawn illustration of the same subject in line art, accent colour, slow push-in" | est="7:56.2-8:02.2 (6 s)"]]
**ADA:** Open work orders are the trickiest file, because they keep changing until the last minute.
[[T04 architecture | id=S42 | family=drawn | text="Rehearse, then reconcile" | motion="three blocks build: day 28 rehearsal with a test extract; real extract after the outgoing provider stops raising work; reconciliation by count and reference published on day 31" | beats=1.0;2.0;3.0;4.0 | est="8:02.2-8:24.2 (22 s)"]]
Rehearse the load on day twenty-eight with a test extract. Load the real one after the outgoing provider stops raising work on their last day. Then reconcile by count and by reference: every open job is loaded, closed by agreement, or listed as an exception, and the reconciliation goes to the client on day thirty-one.
[[T03 pip | id=S43 | family=slide | pip=Ada | text="Gate B is a yes or a no" | main="gate B card: yes or no, with evidence links under each question" | motion="presenter picture-in-picture lower right; main panel animates" | beats=1.0;2.0;3.0;4.0 | est="8:24.2-9:01.0 (37 s)"]]
Gate B itself is a short meeting a few days before service starts, with a yes or no based on evidence. Can the helpdesk log a call against every building, with the right priorities and clocks? Is every statutory item due in the first ninety days in the system, with evidence? Can every engineer and subcontractor receive work? If any answer is no, the gate names the workaround, its owner and its end date, and the workaround goes into the risk log, so it doesn't quietly become the way things are done.

---

## 6. Verify on site, then widen the plan

[[CW chapter_wipe | id=S44 | chapter=6 | text="Verify on site, then widen the plan" | hold=0.6 | sfx=whoosh | motion="0.6 s chapter card, this episode's own design: gate barrier: a barrier arm lifts and a day counter shows the chapter number; chapter bar updates"]]
[[T02 presenter | id=S45 | family=drawn | slot=[ADA ON SCREEN] | text="What's actually there" | motion="gentle push-in; AI-presenter label in the corner" | beats=0.5;2.0 | layout_hint="presenter opens the chapter to camera; chapter question as a side caption" | est="9:01.6-9:04.4 (3 s)"]]
**ADA:** Phase two checks the register against reality.
[[PH photo | id=S46 | family=photo | text="What's actually there" | photo="Full-bleed: an engineer's hand with a torch pointing at a plant label in a riser cupboard, label unreadable" | kw="torch riser cupboard; inspecting equipment label" | src="Pexels or Pixabay" | motion="Ken Burns push-in" | beats=1.5;3.5 | stock="torch riser cupboard" | fallback="v3 drawn illustration of the same subject in line art, accent colour, slow push-in" | est="9:04.4-9:10.0 (6 s)"]]
The received register describes what someone believed was there. A survey checks what is.
[[T09 chart | id=S47 | family=drawn | text="Synthetic example: survey results" | motion="waterfall builds: 81 percent confirmed, 11 percent corrected, 3 percent missing, 5 percent found on site and not in the register" | beats=1.0;2.0;3.0;4.0 | illustrative=true | tag="Synthetic example" | est="9:10.0-9:43.6 (34 s)"]]
Plan surveys building by building, highest risk first: critical plant and statutory items before low-risk offices. Give surveyors a pre-filled sheet from the register, so they confirm, correct or add, rather than starting from a blank page. Surveys produce a delta file that goes through the same staging, profiling and gate as every other file. In our synthetic contract, eighty-one percent of assets were confirmed, eleven percent corrected, three percent were missing, and five percent were found on site but not in the register.
[[T10 pitfall | id=S48 | family=slide | text="The first-Monday spike" | motion="card: all newly loaded PPMs start the same Monday, 600 tasks in one week; card shakes; flips to 'stagger start weeks across the quarter'" | beats=1.5;3.5 | est="9:43.6-9:54.4 (11 s)"]]
From day forty-five, widen planned maintenance from the statutory minimum to the full schedule, but only for buildings whose survey is complete. And stagger the start weeks.
[[T14 timeline | id=S49 | family=drawn | text="Tracker: Verify on site, then widen the plan" | motion="running device: the 90-day Gantt returns as a thin strip along the bottom; this chapter's bar fills and its gate marker lights" | beats=0.5;1.5;2.5 | est="9:54.4-10:02.8 (8 s)"]]
Load every PPM to start on the same Monday, and one week holds six hundred tasks while the next holds forty.

---

## 7. A synthetic mobilisation, end to end

[[CW chapter_wipe | id=S50 | chapter=7 | text="A synthetic mobilisation, end to end" | hold=0.6 | sfx=whoosh | motion="0.6 s chapter card, this episode's own design: gate barrier: a barrier arm lifts and a day counter shows the chapter number; chapter bar updates"]]
[[T02 presenter | id=S51 | family=drawn | slot=[ADA ON SCREEN] | text="Synthetic example: 38 buildings" | motion="gentle push-in; AI-presenter label in the corner" | beats=0.5;2.0 | layout_hint="presenter opens the chapter to camera; chapter question as a side caption" | est="10:03.4-10:05.8 (2 s)"]]
**ADA:** Let's run the whole thing once.
[[PH photo | id=S52 | family=photo | text="Synthetic example: 38 buildings" | photo="Full-bleed: aerial of a mixed campus of office and light industrial buildings, no signage" | kw="business park aerial; office campus drone" | src="Pexels or Pixabay" | motion="slow drone push-in; 'Synthetic example' tag" | beats=1.5;3.5 | stock="business park aerial" | fallback="v3 drawn illustration of the same subject in line art, accent colour, slow push-in" | est="10:05.8-10:12.6 (7 s)"]]
An invented provider is mobilising an invented portfolio of thirty-eight buildings, with service starting on day thirty.
[[T08 metric | id=S53 | family=drawn | text="Synthetic example: first profile, day 9" | motion="counters roll: rows 9,620; complete 87 percent; duplicates 174; orphans 512; statutory due in 90 days 968; without evidence 47 in red" | beats=1.0;2.0;3.0;4.0;5.0 | tag="Synthetic example" | est="10:12.6-10:31.0 (18 s)"]]
The register arrives on day nine with nine thousand six hundred and twenty rows. First profile: eighty-seven percent complete, a hundred and seventy-four duplicates, five hundred and twelve orphans, and nine hundred and sixty-eight statutory items due in ninety days, forty-seven of them with no evidence.
[[KT kinetic | id=S54 | family=photo | text="Forty-seven: the top risk." | kw="business park aerial; office campus drone" | motion="words punch in on the spoken word; accent underline draws" | sfx=tick | stock="business park aerial" | fallback="v3 drawn illustration of the same subject in line art, accent colour, slow push-in" | layout_hint="kt_plate: words over a real stock photo plate, slow Ken Burns" | est="10:31.0-10:35.4 (4 s)"]]
Those forty-seven go straight to the board as the top risk.
[[T05 migration_path | id=S55 | family=drawn | text="From risk to baseline" | steps="Day 9: 47 without evidence; Client finds 31 certificates; 16 inspected early; Day 23: version 3 passes at 96 percent; Day 58: baseline signed" | motion="token travels; the red counter falls 47, 16, 0; the completeness gauge climbs to 96" | beats=1.0;2.0;3.0;4.0;5.0 | est="10:35.4-11:10.2 (35 s)"]]
The client's compliance team finds certificates for thirty-one. The other sixteen are inspected early, as a precaution. Meanwhile the register goes back twice with the profile attached, and the duplicates and orphans are fixed at source, not patched in staging. Version three of the register passes the gate on day twenty-three at ninety-six percent complete. Service starts on day thirty with the minimum configuration. Surveys run through phase two, highest risk first, and the baseline register is signed on day fifty-eight, two days ahead of gate C.
[[T07 comparison | id=S56 | family=slide | text="Day 90: targets against actuals" | motion="left: targets (statutory on time 100 percent, calls against an asset or location over 90 percent, monthly report from the system); right: actuals tick in" | beats=1.0;2.5;4.0 | est="11:10.2-11:38.6 (28 s)"]]
By day ninety: every statutory inspection done on time, more than nine in ten calls logged against a real asset or location rather than a general entry, and the first monthly report produced from the system without manual rework. Gate D closes mobilisation formally, with the client's signature, and the steady-state team receives the risk log, the data quality history, the baseline register and the list of manual workarounds still open.

---

## 8. Close

[[CW chapter_wipe | id=S57 | chapter=8 | text="Close" | hold=0.6 | sfx=whoosh | motion="0.6 s chapter card, this episode's own design: gate barrier: a barrier arm lifts and a day counter shows the chapter number; chapter bar updates"]]
[[T14 timeline | id=S58 | family=slide | text="Recap on the 90-day Gantt" | motion="the gated Gantt returns full screen; four gate markers light A to D as each line is said" | beats=1.0;2.0;3.0;4.0 | est="11:39.2-12:01.2 (22 s)"]]
**ADA:** If the ninety days had a cheat sheet, it would say four things. Plan ninety days as four phases with four gates. Statutory evidence first, before any other data. Profile every file in staging, and never relax the statutory line. And go live with the minimum, then verify on site before you widen the plan.
[[T02 presenter | id=S59 | family=drawn | slot=[ADA ON SCREEN] | text="Article: data request list, profiling queries, week-by-week plan" | motion="gentle push-in; AI-presenter label in the corner" | beats=1.0;2.5;4.0 | est="12:01.2-12:17.2 (16 s)"]]
The article on the Sky Tecks website has the full data request list, the profiling queries and a week-by-week plan. Next, one question a regulator might ask about one fire door, and how long your data takes to answer it.
[[EC end_card | id=S60 | family=drawn | text="Flavio Negri, Director and Chief Architect, SCAITECHS LTD" | motion="end card elements slide in staggered; music rises after the last word" | beats=1.5;3.5 | disclaimer="General information only. Examples and figures are synthetic. Not legal advice. SCAITECHS LTD accepts no responsibility for errors in calculations, information or advice." | ai_notice="Ada is an AI-generated presenter. The voice is synthetic." | next="The golden thread and CAFM data: answering one fire door question in minutes" | style="end card in this episode's motif: gate barrier" | est="12:17.2-12:23.6 (6 s)"]]
**NARRATION:** Thanks for watching. The presenter and voice are AI-generated. Adjust every number to your own contract.

---

## Data payloads (YAML, keyed by scene id)

```yaml
data:
  S09: {layers: ["Register loaded as received", "Planned maintenance before trusted data", "Statutory compliance assumed, not evidenced"]}
  S16: {stages: ["Day 0-7 set-up | Gate A: requests out, data terms signed", "Day 8-30 gather and baseline | Gate B: service readiness", "Day 31-60 verify and correct | Gate C: baseline register signed", "Day 61-90 stabilise and hand over | Gate D: mobilisation closed"]}
  S18: {items: ["Take calls against every building", "Raise reactive work with the right clocks", "Track statutory items due in 90 days, with evidence", "Record what engineers do"]}
  S29:
    code: |
      before: Please send the asset register.
      after:  One row per maintainable asset, 18 named columns (template v2), by Day 10.
              Mandatory for statutory items: last service date + evidence reference.
              Owner (receiving side): data lead. Complete = all mandatory columns >= 95%.
  S30:
    columns: [Owner, Due, "Complete means"]
    rows:
      - ["Locations", "Data lead", "Day 8", "Every building and floor, one level meaning"]
      - ["Asset register", "Data lead", "Day 10", "18 columns, >= 95% mandatory complete"]
      - ["Statutory register", "Compliance lead", "Day 7", "Every item due in 90 days with evidence ref"]
      - ["Planned maintenance", "Operations lead", "Day 12", "Regime, frequency, last done per asset"]
      - ["Open work", "System lead", "Day 28 test / last day real", "Count and reference reconcile"]
      - ["History (2 years)", "Data lead", "Day 20", "Statutory history first"]
      - ["People and suppliers", "Operations lead", "Day 10", "Every engineer and subcontractor can receive work"]
  S35:
    code: |
      -- staging, read-only (any database; adapt date functions)
      SELECT COUNT(*) AS rows_received,
             SUM(CASE WHEN asset_class IS NULL OR location_ref IS NULL THEN 1 ELSE 0 END) AS missing_mandatory,
             COUNT(*) - COUNT(DISTINCT asset_ref) AS duplicate_refs
      FROM stg_asset;
      SELECT COUNT(*) AS orphans FROM stg_asset a
      WHERE NOT EXISTS (SELECT 1 FROM stg_location l WHERE l.location_ref = a.location_ref);
  S36: {risks: [{rule: "Mandatory columns >= 95% complete"}, {rule: "No unexplained duplicates"}, {rule: "Orphans < 2%, each listed"}, {rule: "Out-of-list values mapped or listed"}, {rule: "Every statutory item due in 90 days has evidence (never relaxed)", level: 5}]}
  S42: {layers: ["Day 28: rehearsal with a test extract", "Outgoing provider stops raising work (last day)", "Real extract loaded", "Day 31: reconciliation by count and reference to the client"]}
  S47: {bars: [{label: "Confirmed", value: "81%", colour: green}, {label: "Corrected", value: "11%"}, {label: "Missing", value: "3%", colour: red}, {label: "Found, not in register", value: "5%", colour: amber}]}
  S53: {counters: [{label: "Rows received (Day 9)", value: "9,620"}, {label: "Complete", value: "87%"}, {label: "Duplicates", value: 174}, {label: "Orphans", value: 512}, {label: "Statutory due in 90 days", value: 968}, {label: "Without evidence", value: 47, colour: red}]}
  S55: {stages: ["Day 9: 47 without evidence", "Client finds 31 certificates", "16 inspected early", "Day 23: version 3 passes at 96%", "Day 58: baseline register signed"]}
```

## Pre-gate self-check (tools/build.py, before recording)

| Rule | Need | This file | Result |
|---|---|---|---|
| Runtime incl. wipes and 20 s end card | 12:00-14:30 (cap 15:00) | 12:43.6 | PASS |
| Hook scene first, speech in 5 s | hook_burst first | hook_burst | PASS |
| Title slide in intro | >= 1 | 1 | PASS |
| Roadmap (timeline in chapter 0/0B) | True | True | PASS |
| Numbered chapters | >= 3 | 7 | PASS |
| Photo / B-roll with Ken Burns (+hook) | >= 6 | 9 | PASS |
| Building diagrams (architecture / migration_path, >= 3 events) | >= 4 | 4 | PASS |
| Animated charts or counters (chart, metric, checklist, heatmap) | >= 3 | 5 | PASS |
| Kinetic typography | >= 6 | 6 | PASS |
| Challenger cards | >= 2 | 2 | PASS |
| Presenter / PiP moments | >= 2 | 12 | PASS |
| Distinct layout templates | >= 8 | 19 | PASS |
| Same template twice in a row | 0 | 0 | PASS |
| Illustration scenes with motion (photo/B-roll, hook, drawn diagrams) | >= 6 | 13 | PASS |
| Recap (presenter/pip in Close) | True | True | PASS |
| End card with teaser | True | True | PASS |
| Lower thirds | >= 1 | 1 | PASS |
| Longest gap between visual events (est.) | <= 12 s (target 6) | 8.8 s (S25) | PASS |
| Mean time between visual changes (est.) | <= 6 s | 3.8 s | PASS |
| Kinetic scenes <= 6 words and <= 6 s | 0 over | 0 | PASS |
| YAML payload parses | True | True | PASS |
| Addendum: photo/B-roll scenes (family photo) | >= 8 | 14 | PASS |
| Addendum: version-1-style animated slides (family slide) | >= 6 | 10 | PASS |
| Addendum: never more than 2 scenes in a row from one family | 0 runs of 3 | 0 | PASS |

The engine gate (tools/gate_v3.py) can only run on shots.json after narration is recorded and rendered; this table predicts it from the cues.
