---
clearance: public
title: EVO_Ep08 scene-cue script v3.1 (Visual Standard v3, presenter Mei)
source: EVO_Ep08_Script_v2.1.md (Drive 1Rb70j1EZZJ2NLe1wF6jWQGKpTq3nifRb), script v2.1 from peer review P4 on 2026-12-21; narration identical to it word for word
fact_reference: EVO_Ep08_Article_v2.0.md (Drive 1RGgYQoseEkJhjaDUhhai0mPpDR3phUMG): DAX, data model, synthetic job table and validation table
standard: SCAITECHS Video Visual Standard v3.0 (Google Doc 1BIXWjKjfh6n6vQV9igEocVCNI_J-6vxtkxPTyZ2a8DI)
job: Job Queue D3 (day run 21 Dec 2026), Cues_Mei_v1
author: Flavio Negri
version: v3.1
supersedes: EVO_Ep08_SceneCues_v3.0.md (Cues_Mei_v1)
peer_review: PeerReview_Mei_v1 (three independent reviews: facts, house style and confidentiality, video quality)
review: "v3.1 after peer review P4 (2026-12-21): narration follows EVO_Ep08_Script_v2.1.md word for word (presenter Mei, no episode or topic numbers spoken); code windows labelled Illustrative, confirm for your release; re-validated with j09_validate.py presenter Mei, 27/27. v3.0 history: hand-authored data-visual pass over the J09 pre-pass."
---

# A Microsoft Power BI Technician Dashboard for MRI Evolution Users

**Episode file:** EVO_Ep08. **Source format:** v2 (NARRATION / MEI / CHALLENGER lines with ON SCREEN briefs). **Series on screen:** MRI Evolution Deep Dives (no episode or topic numbers on screen).
**Presenter:** Mei, the Academy's AI presenter for data, analytics and reporting (AI-generated, labelled as AI on screen). Lower third on her first appearance: line 1 "Mei, AI presenter, SCAITECHS Academy", line 2 "DATA, ANALYTICS AND REPORTING", plus the AI-presenter label. **Voice:** Mei, Gemini Aoede (Gemini Flash TTS, free tier), as in the EVO_Ep08 short and reel file; her on-camera lines and the NARRATION voice-over are the same voice. Any "Voice: Antonia" or "[ADA ON SCREEN]" line in the source header is history only.
**Challengers:** [FRENCH CHALLENGER] (young French man, provisional voice Gemini Puck) and [SPANISH CHALLENGER] (young Spanish woman, provisional voice Gemini Leda). Names not approved: placeholders only. First challenger in this file: [SPANISH CHALLENGER]; the two then alternate.
**Accent colour:** Microsoft Power BI dark yellow #C99A06 (light #E6BE3A), with a thin MRI Evolution dark green #1B5E3A strip on the series banner only (Standard 1.7; the source header's #9a7b00 is history). Neutrals: deep navy #0B1726, off-white #F5F7FA, mid grey #6B7785. Technology tokens where items are compared: DB2 = IBM blue #1F5FBF, ORACLE = #C62828, SQL SERVER and items with no area colour = slate #8A99AD, Microsoft Power BI = #C99A06, MRI Evolution = #1B5E3A. Fonts Inter / JetBrains Mono (code min 28 px). Icons Lucide, 2 px line.
**Format:** long, 16:9 master 1920x1080. Short and reel cut plans at the end.

## How to read this file

- Spoken text is unchanged from the source, word for word. Labels: `NARRATION` = Mei's voice-over; presenter lines are spoken by Mei and carry the label `MEI`; challenger questions (`CHALLENGER` / `QUESTION`) become `[FRENCH CHALLENGER]` or `[SPANISH CHALLENGER]`. Where a cue line splits a sentence, the sentence is spoken as one: the split only marks the word that triggers the visual.
- Cues are in double square brackets on their own line and are stripped before TTS (Standard 3.2). A scene cue opens a scene that lasts until the next one; `[[+ step=n]]` is a build step aligned to the first word after it. Keys: `id`; `text` on-screen text (max 7 words a line, max 3 lines); `motion`; `beats`; `hold` (silent reading seconds at scene start); `pip=Mei`; `slot`; `photo` / `broll` with `kw` and `src`; `sfx`; `illustrative=true`; `est` (estimated time, stamped by j09_validate.py at 145 words a minute). Data payloads for charts, tables, report mock-ups, data models and code windows are in the YAML block at the end, keyed by scene id: the renderer reads numbers and code from there, never from prose.
- **Data-presenter visual language:** charts are flat (bars grow from the baseline, lines draw left to right, values printed on marks, a 1-line takeaway title, units, "synthetic" or "illustrative" note). Report mock-ups are generic and drawn from the synthetic data (no product screenshots, no vendor logos). Data models are drawn as star diagrams (fact centre, dimensions around it, one-way filter arrows). Code windows use Shiki with JetBrains Mono, line highlights in narration order; all code and data are synthetic and labelled "illustrative: test in your own environment".
- Numbers on counters and charts are only figures spoken in the script, its ON SCREEN / SCREEN briefs, or the synthetic data of the fact-reference article, labelled "synthetic" or "illustrative" on screen.
- **Asset policy for every photo and B-roll brief (Standard 3.4):** Pexels, Pixabay or Unsplash only (free licences; credit anyway as "Photos: Pexels / Pixabay / Unsplash contributors" in the description). Log URL, author, licence and download date in assets/manifest.csv. No logos or trademarks, no identifiable people in endorsing or sensitive contexts, no real client sites or names, no editorial-only images, no AI images that imitate product screens. Every photo moves (Ken Burns 100 to 108% or a gentle pan).
- Chapter bar on every frame except the title slide, full-frame presenter open and close, and end card. Chapter wipe = 0.6 s accent-colour wipe with whoosh.

---

## 0. Title and series banner

[[T01 hook_burst | id=S01 | text="What is on my list today?" | broll="Full-bleed B-roll: maintenance engineer in a plant room glancing at a phone, face not shown, slow push-in" | kw="engineer phone plant room; technician smartphone maintenance" | src="Pexels or Pixabay video" | motion="B-roll push-in from frame 1; kinetic question punches in word by word; at 2.4 s a phone outline pops with three KPI cards (Due today 1, Overdue 1, Emergency and urgent 1) ticking up from 0" | beats=0.8;1.6;2.4;3.2;4.0 | sfx=whoosh | est="0:00.0-0:02.9 (3 s)"]]

**NARRATION:** M R I Evolution Deep Dives.
[[TS title_slide | id=S02 | text="A Microsoft Power BI Technician Dashboard for MRI Evolution Users" | series="MRI Evolution Deep Dives" | brief="House-style title slide in Microsoft Power BI dark yellow; thin MRI Evolution green strip on the series banner only; SCAITECHS logo. No episode number on screen." | motion="house-style title slide; elements slide in staggered 0.1 s" | beats=1.2;2.4 | est="0:02.9-0:06.2 (3 s)"]]
Today: a Microsoft Power B I technician dashboard
[[KT kinetic | id=S03 | text="Built for MRI Evolution users" | motion="words punch in; yellow underline sweep under Built" | beats=1.0 | est="0:06.2-0:08.7 (2 s)"]]
for M R I Evolution users.

---

## 1. Alongside the app, never instead

[[CW chapter_wipe | id=S04 | text="Chapter 1 - Alongside the app, never instead" | chapter=1 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="0:08.7-0:09.3 (1 s)"]]

[[T02 presenter | id=S05 | text="Mei, AI presenter" | slot=[MEI ON SCREEN] | layout=split, Mei left, head fully in frame | staging="Mei standing, phone in one hand; right half: phone mock-up with three KPI cards, slowly drifting" | lower_third="Line 1: Mei, AI presenter, SCAITECHS Academy; line 2: DATA, ANALYTICS AND REPORTING; AI-presenter label (4 s)" | photo="Right half: phone mock-up of the My Work Today page on a soft yellow-tinted background (generic design, synthetic data)" | kw="phone mockup hand; smartphone in hand" | src="own render" | motion="lower third slides in at 0.5 s; keyword stack builds on the right half as spoken" | beats=0.5;2.0;4.5 | est="0:09.3-0:25.4 (16 s)"]]

**MEI:** I'm Mei, the Academy's AI presenter for data, analytics and reporting.
[[+ step=2 | text="An app is built..." | motion="keyword 1 types on the right half; app icon pops"]]
A mobile app is built
[[+ step=3 | text="...for one job at a time" | motion="keyword 1 completes"]]
for doing one job at a time.
[[+ step=4 | text="Questions across many jobs" | motion="keyword 2 builds"]]
But engineers ask questions across many jobs.
[[+ step=5 | text="What is on my list? What is overdue?" | motion="question chips stack"]]
What's on my list this week?
What's overdue?
[[PH photo | id=X01 | text="How am I doing?" | photo="Full-bleed: engineer checking a phone beside a plant-room control panel, face not shown" | kw="engineer phone control panel; maintenance worker smartphone" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 107%; caption slides in lower left; three question chips stack: list, overdue, performance" | beats=1.0 | est="0:25.4-0:27.1 (2 s)"]]
How am I doing?
[[T03 pip | id=X02 | text="Answers in seconds" | pip=Mei | main="Report mock-up builds on a phone frame: three KPI cards (Due today 1; Overdue 1; Emergency and urgent 1), then a 4-row job list, synthetic" | motion="Mei PiP slides in lower right (25% width); cards drop in with 0.1 s stagger, counters tick from 0; list rows slide up" | beats=1.0;2.0 | est="0:27.1-0:31.6 (5 s)"]]
Today we build a small report that answers those
[[+ step=8 | text="in seconds" | motion="stopwatch icon pops and ticks once"]]
in seconds.

[[T07 comparison | id=S06 | text="App does. Dashboard shows." | left="MRI Evolution app: receive, update, complete" | right="Dashboard: see, plan, improve" | footer="Read-only. Never writes back." | motion="two phone frames slide in from each side; rows reveal; a one-way arrow from app data to dashboard draws, a crossed write-back arrow fades in red" | beats=1.0;2.5 | hold=1.5 | est="0:31.6-0:48.0 (16 s)"]]

**NARRATION:** One rule first.
The dashboard is read-only.
It never writes back to M R I Evolution.
[[+ step=2 | text="App: receive, update, complete" | motion="left phone highlights, then the right phone: alongside, never instead"]]
Jobs are still received, updated and completed in the app.
The dashboard sits alongside it, never instead of it.

[[T15 challenger | id=S07 | text="Why not just use the dashboards MRI already provides?" | who=[SPANISH CHALLENGER] | voice="Gemini Leda (provisional)" | motion="challenger avatar chip slides in with speech bubble; kinetic question text; music dips" | est="0:48.0-0:52.9 (5 s)"]]

**[SPANISH CHALLENGER]:** Why not just use the dashboards M R I already provides?

[[T02 presenter | id=S08 | text="Look at what is built in first" | slot=[MEI ON SCREEN] | layout=full frame | motion="gentle push-in; keyword chip types under Mei" | beats=1.5 | est="0:52.9-0:58.3 (5 s)"]]

**MEI:** Good question, and you should look at those first.
Let's start there.

---

## 2. Built-in first, then five principles

[[CW chapter_wipe | id=S09 | text="Chapter 2 - Built-in first, then five principles" | chapter=2 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="0:58.3-0:58.9 (1 s)"]]

[[T04 architecture | id=S10 | text="Build only if built-in falls short" | brief="Decision tree. Root: Do the built-in MRI Agora Insights dashboards meet the need within your licence? Yes: use them. No: build an external Microsoft Power BI report when you already run Power BI, need other data, or need one shared definition. Source line: MRI Software public material, accessed 20 December 2026." | motion="root node draws; yes branch lights green; no branch draws to three condition chips one by one; active node glows as named" | beats=1.5;3.0 | hold=1.5 | est="0:58.9-1:27.3 (28 s)"]]

**NARRATION:** M R I's public material on M R I Evolution version seven mentions M R I Agora Insights dashboards
[[+ step=2 | text="MRI Agora Insights; MRI Agora assistant" | motion="two chips pop on the root node; source line fades in: MRI Software, accessed 20 December 2026"]]
and the M R I Agora assistant.
If they meet your engineers' needs within your licence, use them.
[[+ step=3 | text="Already run Microsoft Power BI" | motion="No branch draws; condition chip 1 pops"]]
An external report makes sense where you already run Microsoft Power B I,
[[+ step=4 | text="Other data; one shared definition" | motion="condition chips 2 and 3 pop"]]
need to combine other data, or want one definition shared with existing management reports.
[[PH photo | id=X03 | text="Write down why you chose to build" | photo="Full-bleed: top-down desk with an open notebook, pen and laptop, no screen content readable" | kw="notebook desk top view; decision log notebook" | src="Pexels, Pixabay or Unsplash" | motion="slow top-down pan; caption slides in; small calendar chip reads: revisit at every upgrade" | est="1:27.3-1:33.1 (6 s)"]]
Write down why you chose to build, and revisit that decision at every upgrade.

[[T13 checklist | id=S11 | text="Five principles" | items="Read-only; Personal by default; Few visuals, clear numbers; One definition per measure; Fresh enough to trust" | motion="principle cards appear one by one, tick draws on as each is spoken; progress ring fills" | sfx=tick | hold=1.5 | est="1:33.1-1:51.5 (18 s)"]]

**NARRATION:** Then five principles.
Read-only.
Personal by default: engineers see their own work, supervisors their team.
[[+ step=2 | text="Few visuals, clear numbers" | motion="cards 3 and 4 tick"]]
Few visuals and clear numbers.
One definition per measure, matching management reporting.
[[+ step=3 | text="Fresh enough to trust" | motion="card 5 ticks; a refresh-time stamp pops on it"]]
And fresh enough to trust, with the last refresh time on every page.

---

## 3. Questions and definitions

[[CW chapter_wipe | id=S12 | text="Chapter 3 - Questions and definitions" | chapter=3 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="1:51.5-1:52.1 (1 s)"]]

[[PH photo | id=S13 | text="Synthetic team: 38 engineers, 5 supervisors" | tag="Synthetic example" | photo="Full-bleed: morning team briefing beside service vans, faces not identifiable" | kw="maintenance team briefing vans; facilities team morning" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns pan; caption slides in; counters 38 and 5 tick up inside the caption over 1.0 s" | hold=1.5 | est="1:52.1-1:59.4 (7 s)"]]

**NARRATION:** Our synthetic team has thirty-eight engineers and five supervisors.
Workshops produce seven questions.
[[T06 matrix | id=N01 | text="Seven questions, seven pages" | brief="Who / Question / Page grid (YAML N01)" | motion="grid builds row by row; Page column highlights yellow; engineer rows first, supervisor rows last" | beats=1.0;2.0 | est="1:59.4-2:15.6 (16 s)"]]
Engineers ask what's on my list, what's overdue, which statutory tasks are due,
[[+ step=3 | text="Engineer: performance; repeat failures" | motion="rows 4 and 5 build"]]
how am I doing, and which assets keep failing.
[[+ step=4 | text="Supervisor: workload; breach watch" | motion="rows 6 and 7 build with supervisor icon"]]
Supervisors ask who's overloaded, and which jobs are about to breach.
Anything else waits for version two.

[[T07 comparison | id=S14 | text="One page of definitions" | brief="Measure dictionary, two columns: Measure / Definition. Rows: Overdue; First-time fix; Repeat failure asset; Breach watch (full text in YAML)." | motion="table slides in; rows reveal as each measure is named; the spoken row highlights yellow" | beats=1.0 | hold=1.5 | est="2:15.6-2:22.8 (7 s)"]]

**NARRATION:** Then the definitions, on one page, before anyone opens Power B I Desktop.
[[T14 timeline | id=X04 | text="Overdue = open, target before today" | motion="date line draws 6 to 12 March 2027 (linear); TODAY marker slides to 10 March; job dot J-10028 drops on 8 March and turns red with label Overdue; completed job J-10030 dims grey" | illustrative=true | est="2:22.8-2:26.1 (3 s)"]]
Overdue: open, with the target date before today.
[[T07 comparison | id=X05 | text="One definition per measure" | brief="The measure dictionary returns; First-time fix row expands into two helper tests: no follow-on job; no repeat on the same asset and problem within 14 days" | motion="dictionary slides back in; First-time fix row expands; then Repeat failure and Breach watch rows highlight in turn" | hold=1.5 | est="2:26.1-2:45.8 (20 s)"]]
First-time fix: no follow-on job, and no repeat on the same asset and problem within fourteen days.
[[+ step=4 | text="Repeat failure: 3+ reactive jobs in 90 days" | motion="row highlights"]]
Repeat failure: three or more reactive jobs in ninety days.
Breach watch: the next target falls within two hours.
[[+ step=5 | text="Same definitions as management reporting" | motion="link icon draws to a management report tile"]]
They're the same definitions as the management reports.

---

## 4. Data route and refresh arithmetic

[[CW chapter_wipe | id=S15 | text="Chapter 4 - Data route and refresh arithmetic" | chapter=4 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="2:45.8-2:46.4 (1 s)"]]

[[T05 migration_path | id=S16 | text="A supported, read-only data route" | from="MRI Evolution" | to="Phones (Microsoft Power BI app)" | steps="Supported export or web service (read-only); Staging (owned, documented); Microsoft Power BI semantic model" | card="MRI G-Cloud listing: CSV and Excel export, XML, documented web services" | motion="from card left, to card right; chevrons appear as named; a data token travels; owner and alert badges pop on Staging" | beats=1.5;3.0 | hold=1.5 | est="2:46.4-3:08.6 (22 s)"]]

**NARRATION:** The report needs regular job, asset, location and engineer data.
[[+ step=2 | text="MRI G-Cloud listing" | motion="chevron 1 appears; listing card slides up"]]
M R I's public G Cloud listing describes grid exports to C S V
[[+ step=3 | text="CSV, Excel, XML, web services" | motion="G-Cloud card slides up"]]
and Excel, X M L export, and documented web services.
[[+ step=4 | text="Agreed with MRI and your IT team" | motion="chevrons 2 and 3 appear; token travels to phones"]]
Agree a supported, read-only route with M R I and your own I T team,
[[PH photo | id=X06 | text="Staging: who owns it, what happens on failure" | photo="Full-bleed: server room aisle with status lights, no logos" | kw="server room aisle; data centre corridor" | src="Pexels or Pixabay" | motion="slow dolly; caption slides in" | est="3:08.6-3:16.1 (7 s)"]]
land the extracts in a staging area, and document who owns it
and what happens when it fails.

[[T09 chart | id=S17 | text="Refreshes per day vs capacity" | motion="three horizontal bars grow from the baseline: two-hourly 6, hourly 12, half-hourly 48; reference lines draw at 8 (shared capacity) and 48 (Premium, PPU or Fabric); the 6 bar turns yellow with a tick; the 12 bar crosses the 8 line and flags amber" | beats=2.0;4.0;6.0 | pip=Mei | hold=1.5 | est="3:16.1-3:39.1 (23 s)"]]

**NARRATION:** Now the arithmetic.
Microsoft documents up to eight scheduled refreshes a day on shared capacity,
[[+ step=2 | text="Premium, PPU or Fabric: up to 48" | motion="48 reference line draws"]]
and up to forty-eight on Premium, Premium Per User or Fabric capacity.
[[+ step=3 | text="Two-hourly: 6, two spare" | motion="6 bar grows and turns yellow; spare band of 2 shades"]]
Two-hourly in working hours is six refreshes: it fits, with two spare.
[[+ step=4 | text="Hourly 07:00 to 18:00: 12" | motion="12 bar grows past the 8 line; amber flag pops"]]
Hourly from seven till six is twelve, and needs the bigger capacity.

[[T15 challenger | id=S18 | text="Is two-hourly fresh enough?" | who=[FRENCH CHALLENGER] | voice="Gemini Puck (provisional)" | motion="challenger avatar chip slides in with speech bubble; kinetic question text; music dips" | est="3:39.1-3:41.1 (2 s)"]]

**[FRENCH CHALLENGER]:** Is two-hourly fresh enough?

[[T03 pip | id=S19 | text="Planning: yes. Emergencies: no." | pip=Mei | main="Two chips: Planning (green tick), Emergencies (red cross); a banner types in: Use the app for live job updates" | motion="Mei PiP slides in; chips pop as spoken; banner types in" | est="3:41.1-3:49.0 (8 s)"]]

**NARRATION:** For planning, yes.
For emergencies, no.
That's why every page says: use the app for live job updates.

---

## 5. A star-shaped model

[[CW chapter_wipe | id=S20 | text="Chapter 5 - A star-shaped model" | chapter=5 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="3:49.0-3:49.6 (1 s)"]]

[[T04 architecture | id=S21 | text="One fact, four dimensions, one direction" | brief="Star schema: Jobs fact in the centre (one row per job); Sites, Assets, Engineers and Calendar around it; one-way filter arrows into Jobs. Side tables: UserTeam (security mapping), TeamWeeklySummary (team averages), LastRefresh (one row)." | motion="Jobs fact draws first; dimensions pop around it; one-way arrows animate as flowing dashes toward Jobs; a bidirectional arrow appears, turns red and is struck through; side tables slide in" | beats=1.5;3.0 | hold=1.5 | est="3:49.6-4:17.1 (28 s)"]]

**NARRATION:** A star-shaped model keeps it fast and easy to maintain.
One jobs fact table, one row per job.
[[+ step=2 | text="One-way filters into Jobs" | motion="dimension arrows animate one way"]]
Sites, assets, engineers and a calendar around it, each filtering jobs in one direction only.
[[+ step=3 | text="Bidirectional: harder to secure and tune" | motion="red bidirectional arrow appears and is struck through"]]
Bidirectional filters make security and performance much harder to reason about.
[[+ step=4 | text="LastRefresh: one row per refresh" | motion="LastRefresh table slides in with a clock icon"]]
Add a one-row table stamped at every refresh, so each page can say how fresh the data is.
[[PH photo | id=X07 | text="Calendar: a date table, weeks start Monday" | photo="Full-bleed: wall planner calendar on an office wall with coloured markers, no names" | kw="wall planner calendar; weekly planner office" | src="Pexels, Pixabay or Unsplash" | motion="gentle pan along the week row; Monday column highlights yellow" | est="4:17.1-4:25.0 (8 s)"]]
And mark the calendar as a date table, with weeks starting on a Monday, because that's how supervisors plan.

[[T06 matrix | id=S22 | text="11 synthetic jobs, frozen Wed 10 Mar 2027 12:00" | brief="Synthetic test table (from the fact-reference article): JobRef, Engineer, Asset, Type, Priority, Target, Arrived, Completed, Parent" | motion="grid builds row by row; eng01 and eng07 rows tint; lift A-118 and pump A-301 rows get icons; J-10031 pulses amber" | beats=1.0;2.0 | illustrative=true | hold=1.5 | est="4:25.0-4:47.6 (23 s)"]]

**NARRATION:** We'll test everything against eleven synthetic jobs, frozen at noon on a Wednesday.
[[+ step=2 | text="Two engineers; lift with a history; pump repeat" | motion="eng01 and eng07 rows tint; lift and pump icons pop"]]
Two engineers, a lift with a history, a pump with a repeat call,
[[+ step=3 | text="J-10031: urgent, about to hit target" | motion="J-10031 row pulses amber"]]
and one urgent job about to hit its target.
[[+ step=4 | text="Checkable with a pencil" | motion="pencil icon draws on"]]
Small enough to check with a pencil, and awkward enough to catch the usual mistakes.

---

## 6. DAX, checked by hand

[[CW chapter_wipe | id=S23 | text="Chapter 6 - DAX, checked by hand" | chapter=6 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="4:47.6-4:48.2 (1 s)"]]

[[T12 code | id=S24 | text="Overdue Jobs (DAX)" | lang=DAX | motion="editor panel slides in; measure types in; REMOVEFILTERS line highlights on ignoring any calendar filter; then three more measure names stack as tabs" | illustrative=true | hold=1.5 | label="Illustrative, confirm for your release" | est="4:48.2-5:03.7 (16 s)"]]

**NARRATION:** The measures are short.
[[+ step=2 | text="REMOVEFILTERS ( Calendar )" | motion="line highlights yellow"]]
Overdue counts open jobs with a target date before today, ignoring any calendar filter on the page.
[[+ step=3 | text="Due today; Emergency and urgent; Breach watch" | motion="three measure tabs stack above the editor"]]
Due today, emergency and urgent, and breach watch follow the same pattern.

[[T03 pip | id=S25 | text="Count only targets that have passed" | pip=Mei | main="DAX window: Response Compliance % with _now, _due and _met variables (YAML S25); ResponseTargetAt <= _now highlights" | motion="Mei PiP slides in; the _due variable highlights, then _met; a synthetic job card with a future target greys out" | illustrative=true | label="Illustrative, confirm for your release" | est="5:03.7-5:14.9 (11 s)"]]

**NARRATION:** Response compliance counts only jobs whose target has already passed,
[[+ step=2 | text="Future targets do not count yet" | motion="job card with a future target greys out"]]
so a job that arrived early but isn't due yet doesn't count until its target falls.
[[T12 code | id=X22 | text="Helper column: Has Repeat 14d" | lang=DAX | motion="calculated column types in; the ALL ( named columns ) block highlights yellow; the 14-day window line highlights" | illustrative=true | label="Illustrative, confirm for your release" | est="5:14.9-5:20.7 (6 s)"]]
First-time fix uses two helper columns: has follow-on, and has repeat within fourteen days.
[[T11 pitfall | id=X23 | text="Pitfall: FILTER ( Jobs, ... ) scans the whole table" | fix="Fix: scan named columns with ALL ( Jobs[JobRef], Jobs[AssetKey], ... )" | motion="warning icon shakes once; card flips from red-tinted Pitfall to yellow Fix" | est="5:20.7-5:26.1 (5 s)"]]
One technical tip: in those columns, scan named columns, not the whole table.
[[T04 architecture | id=X20 | text="Two whole-table scans = circular dependency" | brief="Two column nodes, Has Follow On and Has Repeat 14d, each with an arrow to the whole Jobs table; the arrows close into a loop that turns red with the label Circular dependency" | motion="nodes draw; arrows animate; loop closes and pulses red once" | est="5:26.1-5:33.5 (7 s)"]]
Two columns that each scan the whole table depend on each other, and you get a circular dependency.

[[T02 presenter | id=S26 | text="Work it out by hand, then compare" | slot=[MEI ON SCREEN] | layout=full frame | staging="Mei at the meeting table, a printed validation table in front of her" | motion="gentle push-in; keyword types under Mei" | est="5:33.5-5:40.5 (7 s)"]]

**MEI:** Now the habit that saves you.
Before publishing, work the answers out by hand, and compare.

[[T06 matrix | id=S27 | text="Validation table for eng01" | brief="Measure / Rows that count / Expected: Open 4; Overdue 1; Due today 1; Emergency and urgent 1; Response compliance 3 / 4 = 75.0%; First-time fix 3 / 5 = 60.0%; Repeat failure assets 1; Breach watch 1" | motion="grid builds row by row as each result is spoken; Expected cells tick green" | illustrative=true | est="5:40.5-5:45.5 (5 s)"]]

**NARRATION:** For engineer one: four open jobs, one overdue, one due today.
[[PH photo | id=X08 | text="Response compliance: 3 of 4 = 75.0%" | photo="Full-bleed: printed table and pencil on a desk, top-down, numbers not readable" | kw="pencil paper table desk; handwritten calculation" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 106%; caption with the fraction slides in; 75.0% ticks up" | est="5:45.5-5:50.5 (5 s)"]]
Response compliance: four targets have passed, three were met, seventy-five per cent.
[[T08 metric | id=X09 | text="First-time fix 3 / 5 = 60.0%" | motion="counter ticks 0 to 60.0% over 1.0 s; mini bar shows 5 completed jobs, two struck (pump repeat, lift follow-on); then counters 1 repeat-failure asset and 1 breach watch pop" | sfx=tick | illustrative=true | est="5:50.5-6:07.0 (17 s)"]]
First-time fix: five completed reactive jobs; the pump job had a repeat call a week later,
[[+ step=4 | text="Lift job: follow-on" | motion="second struck job in the mini bar"]]
and the lift job needed a follow-on.
Three out of five, sixty per cent.
One repeat-failure asset: the lift.
[[+ step=5 | text="1 repeat-failure asset; 1 breach watch" | motion="two small counters pop"]]
One job on breach watch.

[[T15 challenger | id=S28 | text="What about time zones? We're in the UK." | who=[SPANISH CHALLENGER] | voice="Gemini Leda (provisional)" | motion="challenger avatar chip slides in with speech bubble; kinetic question text; music dips" | est="6:07.0-6:11.1 (4 s)"]]

**[SPANISH CHALLENGER]:** What about time zones?
We're in the U K.

[[T03 pip | id=S29 | text="TODAY and NOW run on UTC" | pip=Mei | main="Two clocks side by side: UK summer time 00:30 on 11 July; UTC 23:30 on 10 July; a date chip flips back to yesterday" | motion="Mei PiP slides in; clocks draw; date chip flips with a short tick" | est="6:11.1-6:22.7 (12 s)"]]

**NARRATION:** In the Power B I service, today and now run on U T C.
[[+ step=2 | text="00:30 in summer = yesterday in UTC" | motion="date chip flips back to yesterday"]]
In summer, a report opened at half past midnight still thinks it's yesterday.
[[KT kinetic | id=X19 | text="Convert in staging. Test midnight." | sfx=tick | motion="words punch in and stack; yellow underline sweep" | est="6:22.7-6:28.1 (5 s)"]]
Convert timestamps in staging, and test at midnight and on both clock-change weekends.

---

## 7. Row-level security

[[CW chapter_wipe | id=S30 | text="Chapter 7 - Row-level security" | chapter=7 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="6:28.1-6:28.7 (1 s)"]]

[[T12 code | id=S31 | text="Dynamic RLS with USERPRINCIPALNAME" | lang=DAX | motion="two role filters type in; then a diagram strip under the editor: Engineers filters Jobs, arrow animates; Supervisor role line highlights last" | illustrative=true | label="Illustrative, confirm for your release" | est="6:28.7-6:50.6 (22 s)"]]

**NARRATION:** Microsoft Power B I's row-level security restricts what each user sees.
[[+ step=2 | text="Most common approach (Microsoft)" | motion="Engineer role line highlights"]]
Dynamic security, which Microsoft calls the most common approach,
[[+ step=3 | text="Engineers filters Jobs" | motion="relationship arrow animates under the editor"]]
uses the user principal name to filter the engineers table to the person signed in, and the relationship carries that filter to their jobs.
[[+ step=4 | text="Supervisor: [SupervisorUPN]" | motion="Supervisor role line highlights"]]
Supervisors are filtered by the supervisor column instead.

[[T07 comparison | id=S32 | text="View as role, every role" | brief="Three phone frames: eng01 sees 10 jobs; eng07 sees 1 job; sup01 sees 5 open jobs" | motion="phones slide in one by one; job counts tick; the eng07 phone highlights" | illustrative=true | hold=1.5 | est="6:50.6-6:58.7 (8 s)"]]

**NARRATION:** Test every role with view as role before publishing.
Engineer seven should see one job.
[[T08 metric | id=X21 | text="Supervisor: 5 open jobs" | motion="counter ticks 0 to 5 over 1.0 s; mini bar splits 4 (eng01) + 1 (eng07)" | sfx=tick | illustrative=true | est="6:58.7-7:02.8 (4 s)"]]
Their supervisor should see five open jobs across the team.

[[T11 pitfall | id=S33 | text="RLS applies to Viewers only" | fix="Fix: distribute through an app, as Viewers; workspace for builders only" | brief="Quote card: RLS only restricts data access for users with Viewer permissions. It doesn't apply to workspace Admin, Member, or Contributor roles. Source: Microsoft Learn, accessed 20 December 2026." | motion="warning icon shakes once; quote card types in; flips to Fix later" | est="7:02.8-7:07.8 (5 s)"]]

**NARRATION:** And read this line twice.
Row-level security applies to viewers only.
[[PH photo | id=X10 | text="Synthetic case: 43 users added as members" | tag="Synthetic example" | photo="Full-bleed: open-plan office with many empty desks and monitors, no screens readable" | kw="open plan office desks; office monitors empty" | src="Pexels, Pixabay or Unsplash" | motion="slow pan; caption slides in; counter 43 ticks up" | est="7:07.8-7:14.8 (7 s)"]]
In one synthetic case, a team added all forty-three users as workspace members "to make access easier",
[[T07 comparison | id=X11 | text="Members bypass RLS" | left="Before: 43 workspace members, everyone sees everyone" | right="After: app audience as Viewers, RLS applied" | motion="left column slides in red-tinted; divider wipe; right column slides in yellow with a shield icon" | est="7:14.8-7:25.6 (11 s)"]]
and every engineer could see everyone's performance.
[[+ step=4 | text="Distribute through an app, as Viewers" | motion="right column ticks"]]
Distribute through an app, as viewers, and keep the workspace for the people who build and maintain the report.

[[T15 challenger | id=S34 | text="But engineers asked to see the team average. Doesn't security hide it?" | who=[FRENCH CHALLENGER] | voice="Gemini Puck (provisional)" | motion="challenger avatar chip slides in with speech bubble; kinetic question text; music dips" | est="7:25.6-7:31.0 (5 s)"]]

**[FRENCH CHALLENGER]:** But engineers asked to see the team average.
Doesn't security hide it?

[[T03 pip | id=S35 | text="Team averages without named rows" | pip=Mei | main="Small table TeamWeeklySummary (TeamKey, WeekStart, JobsCompleted, ResponseCompliance, FirstTimeFix), secured by team; an engineer card shows the team average beside their own figure" | motion="Mei PiP slides in; table rows build; lock icon pops on TeamKey" | label="Illustrative, confirm for your release" | est="7:31.0-7:39.6 (9 s)"]]

**NARRATION:** It does, if you calculate it from secured rows.
[[+ step=2 | text="Pre-aggregated, secured by team" | motion="lock icon pops on TeamKey"]]
Use a small pre-aggregated table of team figures, secured by team,
[[KT kinetic | id=X18 | text="Team average. Never a colleague." | sfx=tick | motion="words punch in; yellow underline sweep" | est="7:39.6-7:44.2 (5 s)"]]
so engineers see the team average and never a named colleague.

---

## 8. Pages for the phone

[[CW chapter_wipe | id=S36 | text="Chapter 8 - Pages for the phone" | chapter=8 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="7:44.2-7:44.8 (1 s)"]]

[[T13 checklist | id=S37 | text="Microsoft mobile layout guidance" | items="Most important visuals at the top; No side-by-side visuals, except cards, KPIs and buttons; Fonts 9 pt or larger; Drop gridlines and legends that add nothing" | motion="phone outline on the left; items tick in on the right as spoken; the phone layout updates with each tick" | sfx=tick | est="7:44.8-8:03.0 (18 s)"]]

**NARRATION:** Microsoft's guidance for mobile layouts is clear.
Put the most important visuals at the top.
[[+ step=2 | text="Side by side only for cards, KPIs, buttons" | motion="item 2 ticks"]]
Don't place visuals side by side, except cards, K P Is and buttons.
[[+ step=3 | text="Fonts 9 pt or larger" | motion="items 3 and 4 tick"]]
Keep fonts at nine points or larger, and drop gridlines and legends that add nothing.

[[T04 architecture | id=S38 | text="Six pages, two audiences" | brief="Page map: Engineers: My Work Today, My Statutory PPM, My Performance, Repeat Failures. Supervisors: Team Workload, Breach Watch. Each tile is a mini phone page." | motion="engineer tiles pop in a row of four; supervisor tiles in a row of two; connectors draw from each audience icon" | est="8:03.0-8:10.4 (7 s)"]]

**NARRATION:** Four pages for engineers: my work today, my statutory P P M, my performance, and repeat failures.
[[KT kinetic | id=X17 | text="Four for engineers. Two for supervisors." | sfx=tick | motion="words punch in and stack; yellow underline sweep" | est="8:10.4-8:14.1 (4 s)"]]
Two more for supervisors: team workload, and breach watch.
[[PH photo | id=X12 | text="Designed in the mobile layout from day one" | photo="Full-bleed: technician holding a phone in a corridor of a plant room, screen not readable" | kw="technician holding phone; engineer smartphone corridor" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 108%; caption slides in" | est="8:14.1-8:22.0 (8 s)"]]
Each page is built in the mobile layout at the same time as the desktop one, not squeezed afterwards.
[[T03 pip | id=X13 | text="My Work Today: priority, then target" | pip=Mei | main="Phone report mock-up: refresh stamp on top; job list sorted by priority then target time; each row shows site, room and asset; the address chip pulses and a map pin pops" | motion="Mei PiP slides in; rows sort into order with a short shuffle; address chip pulses at the maps line" | illustrative=true | est="8:22.0-8:39.0 (17 s)"]]
On the today page, the job list is sorted by priority,
[[+ step=5 | text="then target time; site, room, asset" | motion="rows show site, room and asset"]]
then by target time, and each row shows the site,
the room and the asset.
[[+ step=6 | text="Tap the address: maps app opens" | motion="map pin pops"]]
One small touch engineers loved in the pilot: tapping the address opens their maps app.

---

## 9. Pilot, pitfalls and checklist

[[CW chapter_wipe | id=S39 | text="Chapter 9 - Pilot, pitfalls and checklist" | chapter=9 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="8:39.0-8:39.6 (1 s)"]]

[[T08 metric | id=S40 | text="Pilot: 7 of 8 opened Today daily" | brief="Four-week pilot, one supervisor and eight engineers (synthetic)" | motion="counter ticks 0 to 7 of 8 over 1.0 s; 8 engineer dots fill one by one, 7 yellow" | sfx=tick | illustrative=true | est="8:39.6-8:59.0 (19 s)"]]

**NARRATION:** A four-week pilot with one supervisor and eight engineers.
Seven of eight opened the today page every morning.
[[+ step=2 | text="Performance page: team averages, coaching not discipline" | motion="note card slides in"]]
The performance page caused anxiety, so team averages were added, and everyone agreed it's for coaching, not discipline.
[[+ step=3 | text="After eight weeks, whole team" | motion="calendar chip: 8 weeks"]]
After eight weeks across the team, in this synthetic example,
[[T09 chart | id=N02 | text="Real-time status updates: 68% to 83%" | motion="two bars grow from the baseline: before 68%, after 83%; the after bar turns yellow; delta label +15 points types in; note: synthetic" | beats=1.0;2.0 | illustrative=true | est="8:59.0-9:03.1 (4 s)"]]
real-time status updates rose from sixty-eight to eighty-three per cent.
[[PH photo | id=X14 | text="Better data for every SLA report" | photo="Full-bleed: facilities help desk with monitors out of focus, faces not identifiable" | kw="help desk monitors office; service desk screens" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 106%; caption slides in" | est="9:03.1-9:09.8 (7 s)"]]
That's the real prize, because it improves every S L A report, not just this one.

[[T13 checklist | id=S41 | text="Launch checklist" | items="Built-in options evaluated; Questions and definitions first; Read-only route documented; Refresh within capacity; Star schema, one-way filters; Measures validated by hand; Time zones tested; Roles tested, viewers only; Phone layout on every page; Success measures agreed" | motion="ten items tick in two columns as spoken; progress ring fills" | sfx=tick | est="9:09.8-9:23.8 (14 s)"]]

**NARRATION:** Built-in options evaluated.
Questions and definitions first.
Read-only route documented.
Refresh within capacity.
Star schema, one-way filters.
[[+ step=2 | text="Measures validated by hand" | motion="items 6 to 9 tick"]]
Measures validated by hand.
Time zones tested.
Roles tested, viewers only.
Phone layout on every page.
[[KT kinetic | id=X16 | text="Agree success measures before launch" | sfx=tick | motion="words punch in; yellow underline sweep" | est="9:23.8-9:28.4 (5 s)"]]
And success measures agreed before launch, checked again after eight weeks.

[[T02 presenter | id=S42 | text="Keep the validation table" | slot=[MEI ON SCREEN] | layout=full frame | staging="Mei standing by the board, which shows the validation table" | motion="gentle push-in; the validation table on the board highlights" | est="9:28.4-9:35.0 (7 s)"]]

**MEI:** If you do one thing, keep the validation table, and run it after every change.

---

## 10. Close and end card

[[CW chapter_wipe | id=S43 | text="Close" | chapter=10 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="9:35.0-9:35.6 (1 s)"]]

[[T13 checklist | id=S44 | text="Three takeaways" | items="Definitions before visuals; Validate DAX by hand; Viewers only, every role tested" | motion="takeaways tick in on the spoken words (word timestamps); progress ring fills" | sfx=tick | hold=1.5 | est="9:35.6-9:52.0 (16 s)"]]

**NARRATION:** Definitions before visuals.
Validate your dax by hand.
Viewers only, and every role tested.
[[+ step=2 | text="Full article: data model, every DAX measure" | motion="article card slides up beside the takeaways"]]
The full article, with the data model, every measure in dax,
[[+ step=3 | text="scaitechs.com" | motion="website chip types in on the article card"]]
and the validation table, is on the Sky Tecks website.
[[KT kinetic | id=X15 | text="Next: MRI Evolution Reach portals" | sfx=tick | motion="words punch in; MRI green underline sweep" | est="9:52.0-9:56.9 (5 s)"]]
Next in the series: client portals with M R I Evolution Reach.

[[EC end_card | id=S45 | text="Flavio Negri, Director and Chief Architect, SCAITECHS LTD" | contact="info@scaitechs.com; UK landline (house end card)" | pointers="Next in the series: Client Portals With MRI Evolution Reach; full article with every DAX measure on scaitechs.com" | disclaimer="Indicative information only. All data and figures are synthetic; the design is generic. DAX is illustrative; test it in your own model. Validate with Microsoft and MRI Software documentation and your own testing. SCAITECHS LTD accepts no responsibility for errors, calculations, information or advice. Microsoft Power BI is a product of Microsoft; MRI Evolution is a product of MRI Software; SCAITECHS LTD is not affiliated with MRI Software." | ai_notice="Mei is an AI-generated presenter. The voice is synthetic." | motion="end card elements slide in staggered" | beats=1.5;3.0;4.5 | est="9:56.9-10:09.3 (12 s)"]]

**NARRATION:** Thanks for watching.
The presenter and voice in this video are AI-generated.
[[+ step=2]]
Examples are synthetic; always validate with Microsoft's and M R I Software's documentation and your own testing.

## Data payloads (YAML, keyed by scene id)

All values are synthetic, from EVO_Ep08_Article_v2.0 (reference time Wednesday 10 March 2027, 12:00), and are labelled "synthetic" on screen. DAX is illustrative: test it in your own model.

```yaml
data:
  S06:   # T07 app vs dashboard
    columns: ["MRI Evolution app", "Microsoft Power BI dashboard"]
    rows:
      - ["Purpose", "Receive, update, complete one job", "See, plan, improve across jobs"]
      - ["Writes back?", "Yes", "No: read-only"]
  S10:   # T04 decision tree
    root: "Built-in MRI Agora Insights dashboards meet the need, within your licence?"
    yes: "Use them"
    no_when: ["You already run Microsoft Power BI", "You need to combine other data", "You need one definition shared with management reports"]
    source: "MRI Software public material, accessed 20 December 2026"
  N01:   # T06 questions to pages
    columns: [Who, Question, Page]
    rows:
      - [Engineer, "What is on my list today and this week?", "My Work Today"]
      - [Engineer, "What is overdue, and by how much?", "My Work Today"]
      - [Engineer, "Which statutory tasks are due at my sites this month?", "My Statutory PPM"]
      - [Engineer, "How am I doing on response and first-time fix?", "My Performance"]
      - [Engineer, "Which assets at my sites keep failing?", "Repeat Failures"]
      - [Supervisor, "Who is overloaded and who has capacity?", "Team Workload"]
      - [Supervisor, "Which jobs are about to breach their target?", "Breach Watch"]
  S14:   # T07 measure dictionary
    columns: [Measure, Definition]
    rows:
      - [Overdue, "Open, and the target date is before today"]
      - [First-time fix, "No follow-on job, and no repeat on the same asset and problem within 14 days"]
      - [Repeat failure asset, "3 or more reactive jobs logged in the last 90 days"]
      - [Breach watch, "Next target falls within the next 2 hours"]
  X04:   # T14 overdue on a date line
    axis: ["6 Mar", "7 Mar", "8 Mar", "9 Mar", "10 Mar", "11 Mar", "12 Mar"]
    today: "10 Mar"
    points:
      - {job: J-10028, date: "8 Mar", state: open, label: "Overdue", colour: red}
      - {job: J-10029, date: "10 Mar", state: open, label: "Due today", colour: yellow}
      - {job: J-10030, date: "10 Mar", state: completed, label: "Due today, done", colour: grey}
  S16:   # T05 data route
    from: "MRI Evolution"
    steps: ["Supported export or web service (read-only)", "Staging (owner, documentation, failure alert)", "Microsoft Power BI semantic model"]
    to: "Phones"
    card: "MRI G-Cloud listing: grid export to CSV and Excel, XML export, documented web services"
  S17:   # T09 horizontal bars
    title: "Refreshes per day vs capacity"
    unit: "scheduled refreshes a day"
    bars:
      - {label: "Two-hourly, 07:00 to 17:00", value: 6, colour: yellow, badge: "fits, 2 spare"}
      - {label: "Hourly, 07:00 to 18:00", value: 12, colour: slate, badge: "needs Premium, PPU or Fabric"}
      - {label: "Half-hourly, 24 hours", value: 48, colour: slate, badge: "maximum on Premium, PPU or Fabric"}
    reference_lines:
      - {value: 8, label: "Shared capacity: up to 8"}
      - {value: 48, label: "Premium, PPU or Fabric: up to 48"}
    source: "Microsoft Learn, accessed 20 December 2026"
  S21:   # T04 star schema
    fact: {name: Jobs, grain: "one row per job", keys: [JobRef, SiteKey, AssetKey, EngineerKey, TargetDate]}
    dimensions: [Sites, Assets, Engineers, Calendar]
    filter_direction: "dimension -> Jobs only"
    side_tables:
      - {name: UserTeam, role: "security mapping (UPN, TeamKey)"}
      - {name: TeamWeeklySummary, role: "team averages, no individual rows"}
      - {name: LastRefresh, role: "one row, LastRefreshUTC"}
  S22:   # T06 synthetic test table
    columns: [JobRef, Eng, Asset, Type, Pri, Target, Arrived, Completed, Parent]
    rows:
      - [J-09870, eng01, "A-118 Lift", Reactive, P3, "27 Jan 10:00", "21 Jan 09:15", "21 Jan 11:00", ""]
      - [J-10021, eng01, "A-301 Pump", Reactive, P2, "1 Mar 12:00", "1 Mar 10:30", "1 Mar 15:00", ""]
      - [J-10022, eng01, "A-301 Pump", Reactive, P3, "15 Mar 09:00", "9 Mar 10:00", "9 Mar 11:00", ""]
      - [J-10023, eng01, "A-118 Lift", Reactive, P1, "6 Mar 00:40", "6 Mar 00:25", "6 Mar 02:10", ""]
      - [J-10024, eng01, "A-118 Lift", Reactive, P3, "12 Mar 18:00", "", "", J-10023]
      - [J-10025, eng01, "A-205 AHU", Reactive, P2, "9 Mar 17:00", "9 Mar 18:10", "9 Mar 19:30", ""]
      - [J-10028, eng01, "A-402 Emergency lighting", "PPM (statutory)", P4, "8 Mar", "", "", ""]
      - [J-10029, eng01, "A-205 AHU", PPM, P4, "10 Mar", "", "", ""]
      - [J-10030, eng01, "A-301 Pump", PPM, P4, "10 Mar", "", "10 Mar 09:00", ""]
      - [J-10031, eng01, "A-207 Fan coil", Reactive, P2, "10 Mar 13:30", "", "", ""]
      - [J-10032, eng07, "A-519 Boiler", PPM, P4, "11 Mar", "", "", ""]
    note: "Target = response target for reactive jobs (fix target in the article for J-10024 and J-10029 rows as listed); synthetic"
  S24:   # T12 DAX
    caption: "Illustrative, confirm for your release"
    code: |
      Overdue Jobs =
      VAR _today = [Reference Date]
      RETURN
          CALCULATE (
              COUNTROWS ( Jobs ),
              Jobs[IsCompleted] = FALSE (),
              Jobs[TargetDate] < _today,
              REMOVEFILTERS ( 'Calendar' )
          )
    highlight_order: [5, 6, 7]
  S25:   # T03 main: DAX window
    caption: "Illustrative, confirm for your release"
    code: |
      Response Compliance % =
      VAR _now = [Reference Time]
      VAR _due =
          CALCULATE ( COUNTROWS ( Jobs ),
              Jobs[JobType] = "Reactive",
              Jobs[ResponseTargetAt] <= _now )
      VAR _met =
          CALCULATE ( COUNTROWS ( Jobs ),
              Jobs[JobType] = "Reactive",
              Jobs[ResponseTargetAt] <= _now,
              Jobs[Met Response] = 1 )
      RETURN DIVIDE ( _met, _due )
    highlight_order: [3, 6, 7, 11]
  X22:   # T12 DAX calculated column
    caption: "Illustrative, confirm for your release"
    code: |
      Has Repeat 14d =
      VAR _asset = Jobs[AssetKey]
      VAR _problem = Jobs[ProblemType]
      VAR _done = Jobs[CompletedAt]
      VAR _ref = Jobs[JobRef]
      RETURN
          IF ( ISBLANK ( _done ), BLANK (),
              IF ( COUNTROWS ( FILTER (
                      ALL ( Jobs[JobRef], Jobs[AssetKey], Jobs[ProblemType],
                            Jobs[JobType], Jobs[LoggedAt] ),
                      Jobs[AssetKey] = _asset && Jobs[ProblemType] = _problem
                          && Jobs[JobType] = "Reactive" && Jobs[JobRef] <> _ref
                          && Jobs[LoggedAt] > _done && Jobs[LoggedAt] <= _done + 14
                  ) ) > 0, 1, 0 ) )
    highlight_order: [9, 10, 13]
  S27:   # T06 validation table (eng01)
    columns: [Measure, "Rows that count", Expected]
    rows:
      - ["Open Jobs", "J-10024, J-10028, J-10029, J-10031", "4"]
      - ["Overdue Jobs", "J-10028 (due 8 Mar)", "1"]
      - ["Due Today Open", "J-10029 (J-10030 done)", "1"]
      - ["Emergency and Urgent Open", "J-10031 (P2)", "1"]
      - ["Response Compliance %", "J-09870, J-10021, J-10023 met; J-10025 missed", "3 / 4 = 75.0%"]
      - ["First-Time Fix %", "J-10021 repeat; J-10023 follow-on", "3 / 5 = 60.0%"]
      - ["Repeat Failure Assets", "A-118 (3 reactive jobs in 90 days)", "1"]
      - ["Breach Watch Jobs", "J-10031 (target 13:30)", "1"]
  X09:   # T08 counters
    counters:
      - {label: "First-time fix", value: "60.0", unit: "%", detail: "3 of 5 completed reactive jobs"}
      - {label: "Repeat-failure assets", value: "1", unit: "", detail: "A-118 Lift"}
      - {label: "Breach watch", value: "1", unit: "", detail: "J-10031"}
  S29:   # T03 main: two clocks
    clocks:
      - {label: "UK summer time (BST)", time: "00:30", date: "11 Jul"}
      - {label: "Power BI service (UTC)", time: "23:30", date: "10 Jul"}
    note: "TODAY () and NOW () return UTC in the Power BI service (service behaviour; test in your own tenant)"
  S31:   # T12 DAX row-level security
    caption: "Illustrative, confirm for your release"
    code: |
      -- Role: Engineer  (table: Engineers)
      [UPN] = USERPRINCIPALNAME ()

      -- Role: Supervisor  (table: Engineers)
      [SupervisorUPN] = USERPRINCIPALNAME ()
    highlight_order: [2, 5]
  S32:   # T07 view as role
    phones:
      - {role: "Engineer eng01", jobs: 10}
      - {role: "Engineer eng07", jobs: 1}
      - {role: "Supervisor sup01", jobs: "5 open"}
  X21:   # T08 counter
    counters:
      - {label: "Supervisor sup01: open jobs", value: "5", unit: "", split: {eng01: 4, eng07: 1}}
  X11:   # T07 before / after
    columns: ["Before", "After"]
    rows:
      - ["43 users as workspace Members", "App audience as Viewers"]
      - ["RLS does not apply", "RLS applies to every engineer"]
      - ["Everyone sees everyone's performance", "Own rows plus team average"]
  S35:   # T03 main: aggregate table
    caption: "Illustrative, confirm for your release"
    table: TeamWeeklySummary
    columns: [TeamKey, WeekStart, JobsCompleted, ResponseCompliance, FirstTimeFix]
    rls: |
      [TeamKey] IN CALCULATETABLE ( VALUES ( UserTeam[TeamKey] ),
                                    UserTeam[UPN] = USERPRINCIPALNAME () )
  X13:   # T03 main: phone report mock-up (synthetic; site and room are placeholders)
    stamp: "Data as of 10 Mar 2027 11:05 UTC. Use the app for live job updates."
    cards: [{label: "Due today", value: 1}, {label: "Overdue", value: 1}, {label: "Emergency and urgent", value: 1}]
    rows:
      - [J-10031, P2, "Water leak", "A-207 Fan coil", "response by 13:30", "<site>, <room>"]
      - [J-10024, P3, "Lift fault", "A-118 Lift", "fix by 12 Mar 18:00", "<site>, <room>"]
      - [J-10028, P4, "Statutory PPM", "A-402 Emergency lighting", "due 8 Mar (overdue)", "<site>, <room>"]
      - [J-10029, P4, "PPM", "A-205 AHU", "due today", "<site>, <room>"]
  S40:   # T08 counter
    counters:
      - {label: "Opened the Today page every morning", value: "7 of 8", unit: "engineers"}
    note: "Four-week pilot, one supervisor and eight engineers, synthetic"
  N02:   # T09 before / after bars
    title: "Real-time status updates (synthetic)"
    unit: "%"
    bars:
      - {label: "Before", value: 68, colour: slate}
      - {label: "After eight weeks", value: 83, colour: yellow}
    delta: "+15 points"
```

## Short (2 to 3 min) and reel (40 to 60 s) cut plans from this scene plan

- **Short** (follow EVO_Ep08_ShortReel_v1 narration), presenter Mei: S01 hook / S05 Mei split with lower third / S06 app vs dashboard / S21 star schema / S24 Overdue DAX window (pip=Mei) / S27 validation table / S33 RLS Viewers-only pitfall / X13 phone report mock-up / N02 68% to 83% chart / S44 takeaways / end card.
- **Reel** (9:16, Mei on screen most of the time): S01 hook question / Mei to camera with KT "Read-only. Never writes back." / S17 refresh bars (6 fits, 12 does not) / X09 counter 60.0% "checked by hand" / call to the full video.

## Self-check against Visual Standard v3 (generated by j09_validate.py)

| # | Rule (Visual Standard v3, long format) | Required | This file | Result |
|---|---|---|---|---|
| 1 | Narration identical to source (turns, order, words) | 0 differences | 33/33 turns, 0 differences | PASS |
| 2 | Speaker labels use presenter / [FRENCH or SPANISH CHALLENGER] | 0 | 0 legacy labels | PASS |
| 3 | Runtime (long 10 to 14.5 min) | 10:00 to 14:30 | 10:09.3 | PASS |
| 4 | Max seconds with no visual change | <= 12 s | 9.9 s (at 6:37.4) | PASS |
| 5 | Max static seconds in first 30 s | <= 4 s | 3.3 s | PASS |
| 6 | Hook: first visual + spoken line within 5 s | T01 at 0 s, speech < 5 s | T01 at 0.0 s; speech at 0.0 s | PASS |
| 7 | Title slide within 5 to 8 s of start, max 4 s | start <= 8 s, <= 4 s | 0:02.9 3.3 s | PASS |
| 8 | Animated diagrams that build (T04, T05, T10) | >= 4 | 5 | PASS |
| 9 | Animated charts or counters (T08, T09) | >= 3 | 5 | PASS |
| 10 | Photos or B-roll (licence-safe) | >= 6 | 11 | PASS |
| 11 | Code / SQL highlight panels (T12) | >= 2 | 3 | PASS |
| 12 | Comparison tables or matrices (T06, T07) | >= 2 | 8 | PASS |
| 13 | Timeline or process animations (T14) | >= 1 | 1 | PASS |
| 14 | Kinetic typography key points (KT) | >= 6 | 6 | PASS |
| 15 | Picture-in-picture presenter moments | >= 3 | 7 | PASS |
| 16 | Challenger question cards (T15) | >= 2 | 4 | PASS |
| 17 | Distinct layout templates (T01-T15) | >= 8 | 14 (T01, T02, T03, T04, T05, T06, T07, T08, T09, T11, T12, T13, T14, T15) | PASS |
| 18 | Same template twice in a row (chapter wipes ignored) | 0 | 0 | PASS |
| 19 | Largest template share of runtime | < 25% | T04 11.6% | PASS |
| 20 | Visual changes per minute (worst minute) | >= 6 | 10 (average 15) | PASS |
| 21 | Max gap between pattern interrupts | <= 75 s | 30 s | PASS |
| 22 | Every scene on screen at least 1.5 s (no zero-length scenes) | 0 | 0 short | PASS |
| 23 | Kinetic typography scenes max 6 s | 0 | 0 over | PASS |
| 24 | Kinetic typography max 6 words on screen | 0 | 0 over | PASS |
| 25 | Full-bleed photo / B-roll per chapter (close excluded) | every content chapter | 9/9 chapters | PASS |
| 26 | Lint: product names in full, DB names in capitals | clean | clean | PASS |
| 27 | Lint: no retired names or unapproved challenger names | none | none | PASS |

Overall: **PASS** (27/27 rules). Estimated runtime 10:09.3 (145 words a minute plus reading holds; the factory's word timestamps replace these estimates). Scenes: 70. Template share of runtime: T04 11.5%, T13 11.1%, T07 10.2%, T03 10.0%, PH 9.3%, T06 7.2%, T12 7.1%, T08 6.6%, T02 5.7%, T09 4.5%, KT 4.2%, T05 3.7%, T15 2.7%, EC 2.0%, T11 1.7%, CW 1.0%, TS 0.6%, T01 0.5%, T14 0.5%.

### Notes on this file
- **Spoken self-introduction:** resolved in v3.1: Mei says "I'm Mei, the Academy's AI presenter for data, analytics and reporting." (script and scene plan changed together; narration identical).
- **Episode and topic numbers:** resolved in v3.1: removed from the spoken lines; nothing on screen shows an episode or topic number.
- **Source choice:** three Drive copies are named EVO_Ep08_Script_v2.0.md. Used 1erOeF3B6KLbznziS4d20gNgErOvoIjI8 (newest, 20 Dec 11:38, the copy the J07 short and reel file names). The other two (1kaYUIbYq-rXGzTMRX3e34KRDz1pGf_c4, 1pd3ZA6gbDkHDersKEqhDAhk8zIEGI2l4) are an older draft that names a retired presenter; not used.
- **Derived scenes:** 0 scenes are "Derived from narration": every visual comes from the source ON SCREEN briefs or the synthetic data, DAX and tables of the fact-reference article.
- **Placeholders:** site and room names in the X13 phone mock-up are `<site>, <room>` (the article gives none). Challenger names are placeholders only.

### Changes in v3.1 (peer review P4, 2026-12-21)
- Mei's self-introduction and the episode-number lines changed with script v2.1 (narration identical, 0 differences)
- MRI Agora assistant step text; dynamic RLS line re-split at a word boundary
- UTC note no longer attributed to Microsoft Learn (the DAX TODAY page does not state it); shown as service behaviour to test
- Code windows S24, S25, X22, S31, S35 labelled "Illustrative, confirm for your release"
- Re-validated with j09_validate.py, presenter Mei: 27/27 PASS, estimated runtime 10:09.3.
