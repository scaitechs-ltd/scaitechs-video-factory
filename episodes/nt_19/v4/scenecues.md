---
title: NT_19 scene cues v4.0 (Visual Standard v3 engine, rewrite of 22 Dec 2026)
clearance: public
source: narration.md in this folder (narration below is identical, word for word)
author: Flavio Negri
presenter: Mei (AI-generated presenter, labelled as AI on screen)
method: "Written from the compact source with tools/build.py; est times at 150 wpm; checked with the pre-gate in this folder's review.md. Engine gate tools/gate_v3.py runs only after narration is recorded and rendered."
---

# BIRT, Cognos or the Operational Dashboard: Which Maximo Report Belongs Where

**Series:** Reporting and analytics. No episode numbers on screen. **Presenter:** Mei (AI-generated, labelled on screen; no face). **Challenger:** placeholder voice `[CHALLENGER]`, name not approved.
**Accent colour:** Maximo blue #1F5FBF, report amber #E0A100, dashboard teal #00897B. **Episode identity (must differ from siblings):** "three doors (inside Manage, on the landing page, beside the suite); hero diagram = a four-way decision tree that sorts report cards into four bins". **Opening:** "cold open as a quiz: a version-1-style question card asks how many people may author, and the answer '3' stamps in"
**Structure (own to this episode, see ../VARIETY.md):** opening type Quiz question; hero visual: the four-way decision tree that sorts report cards into four bins; chapter card: door: a door slides open on the chapter number; intro title, presenter PiP, kinetic 'N stops', roadmap; chapter openers PPPQ-PQ (P photo, K kinetic then photo, Q presenter PiP over photo, A presenter then photo), close: kinetic line, then hero diagram reprise, then PiP with the article, then end card; running device: a report card slides along a v1-style track and drops through the door this chapter belongs to.
**Format:** 16:9 master 1920x1080, long format. Product names in full; DB2, ORACLE, SQL SERVER in capitals on screen; Microsoft product names as Microsoft writes them ("SQL Server Reporting Services": open house-style decision).

## How to read this file

- Same conventions as MAS92_Ep00_SceneCues_v3.1: cues in `[[...]]` on their own line, stripped before TTS; a scene lasts until the next scene cue; `[[+ ...]]` is a build step aligned to the next word; data payloads in the YAML block at the end, keyed by scene id.
- Asset policy: Pexels, Pixabay or Unsplash only, logged in assets/manifest.csv; no logos, no recognisable people, no real client sites, no AI images imitating product screens. Simulated product screens are drawn by the engine and labelled "Simulated screen". Every scenario number carries the tag "Synthetic example".
- Every scene carries `family=drawn|photo|slide` (addendum 22 Dec 01:40): drawn = new v3 engine scenes; photo = real stock photo or B-roll with slow Ken Burns, with a `stock` search query and a drawn `fallback`; slide = version-1-style multi-box slide, animated (boxes enter one by one, highlight moves, boxes slide or scale). Never more than two scenes in a row from one family; chapter wipes are furniture and not counted.
- `est` is an estimate at 150 words a minute; the engine re-times every scene against the recorded narration.

## Notes for the illustrator and the render

- Fixes applied: the Operational Dashboard added as the third option (IBM Docs overview); the practitioner-reported 3-author Cognos limit, Cloud Pak for Data requirement, no direct print and no delivered Cognos reports as of 9.1 (IBM Community thread, Nov 2025), framed as practitioner-reported; no BIRT-to-Cognos converter; BIRT not formally end-of-life.
- House style: version 1's "DB2 and SQL Server ... Oracle" line is replaced; on screen DB2, ORACLE, SQL SERVER in capitals.
- Shorts and reels in this folder (short/, reel/) were cut from version 1 and must be re-cut from this script later. Not done here.
- Hero diagram: four-way decision tree (chapter 6), echoed by the three-doors opening.
- Sorting arithmetic: 180 + 40 + 64 + 21 + 5 = 310.

---

## 0. Hook

[[T01 hook_burst | id=S01 | family=slide | text="Three authors. That's the limit." | broll="Version-1-style animated slide (no stock): three empty chairs at a long office desk; a wall of 310 report cards fans out behind them and most fade to grey" | kw="empty office chairs desk; stack of reports" | motion="drawn plate push-in from frame 1; words punch in" | beats=0.8;1.8;2.8;3.8 | sfx=whoosh | opening_style="quiz: question card, three answer boxes, the answer 3 stamps in" | est="0:00.0-0:12.0 (12 s)"]]
**MEI:** Three. According to an IBM Community explanation of the licence, that's how many people can build Cognos content under the entitlement in Maximo Application Suite, however big your organisation is.
[[TS title_slide | id=S02 | family=drawn | text="Which Maximo report belongs where" | motion="title elements slide in staggered 0.1 s" | beats=1.0;2.0 | series="Reporting and analytics" | subtitle="BIRT, Cognos or the Operational Dashboard" | est="0:12.0-0:21.2 (9 s)"]]
So before you move three hundred reports anywhere, let's decide which tool each one actually belongs in. There are three candidates, not two.

---

## 0B. What you'll get

[[T03 pip | id=S03 | family=slide | pip=Mei | lower_third="Mei, AI presenter for data and reporting, SCAITECHS Academy + AI-presenter label (4 s)" | text="Mei, AI-generated presenter" | main="the episode's hero visual in miniature, softly animated" | motion="presenter picture-in-picture lower right; main panel animates" | beats=0.5;2.0 | est="0:21.2-0:24.8 (4 s)"]]
**MEI:** I'm Mei, an AI-generated presenter for data and reporting.
[[KT kinetic | id=S04 | family=drawn | text="Seven stops." | motion="the number punches in, then breaks into its stops as small chips" | sfx=tick | est="0:24.8-0:25.6 (1 s)"]]
Seven stops.
[[T14 timeline | id=S05 | family=drawn | layout="a corridor of three doors that opens onto seven stops" | text="Seven stops" | steps="Three tools, three jobs; BIRT inside Manage; The Operational Dashboard; Cognos beside the suite; One requirement, three builds; What travels in a burst; The decision tree" | motion="roadmap as a corridor of three doors that opens onto seven stops" | beats=0.5;1.5;2.5;3.5;4.5;5.5;6.5 | est="0:25.6-0:48.4 (23 s)"]]
Three tools and the job each was built for. BIRT, and the one mistake that slows everyone down. The Operational Dashboard, the option most reporting plans forget. Cognos, with its real costs. One requirement built three ways. What changes when a report leaves the system. And a decision tree you can run on your own report list.

---

## 1. Three tools, three jobs

[[CW chapter_wipe | id=S06 | chapter=1 | text="Three tools, three jobs" | hold=0.6 | sfx=whoosh | motion="0.6 s chapter card, this episode's own design: door: a door slides open on the chapter number; chapter bar updates"]]
[[PH photo | id=S07 | family=photo | text="Three doors" | photo="Full-bleed: three different doors side by side in a corridor, one open, soft light, no signage" | kw="three doors corridor; doorways hallway" | src="Pexels or Pixabay" | motion="Ken Burns 100 to 106%; each door gets a label as named" | beats=1.5;3.5 | stock="three doors corridor" | fallback="v3 drawn illustration of the same subject in line art, accent colour, slow push-in" | est="0:49.0-1:04.2 (15 s)"]]
**MEI:** Every Maximo reporting meeting has the same cast. Someone wants a proper dashboard. Someone else says Maximo already ships hundreds of reports. And someone remembers that the company bought Cognos years ago, and nobody's sure who uses it.
[[T04 architecture | id=S08 | family=drawn | text="Where each tool lives" | motion="three blocks build as named: BIRT inside Manage; Operational Dashboard as the landing page; Cognos Analytics beside the suite on Cloud Pak for Data or stand-alone; arrows show who reads live data" | beats=1.0;2.0;3.0;4.0 | est="1:04.2-1:27.4 (23 s)"]]
The three tools live in different places. BIRT runs inside Manage, against the live database, in the user's own context. The Operational Dashboard is the landing page in Maximo Application Suite: KPI cards, work queues and quick actions. And Cognos Analytics sits beside the suite, on Cloud Pak for Data or a stand-alone server, reading a published model.
[[KT kinetic | id=S09 | family=photo | text="Not which is better. Which job." | kw="three doors corridor; doorways hallway" | motion="words punch in on the spoken word; accent underline draws" | sfx=tick | stock="three doors corridor" | fallback="v3 drawn illustration of the same subject in line art, accent colour, slow push-in" | layout_hint="kt_plate: words over a real stock photo plate, slow Ken Burns" | est="1:27.4-1:32.2 (5 s)"]]
The question isn't which tool is better. It's which job you're doing.
[[T15 challenger | id=S10 | family=drawn | who=[CHALLENGER] | text="Isn't BIRT being phased out?" | motion="question card slides in from the right; words appear with the voice; music dips" | beats=1.5;3.5 | est="1:32.2-1:34.6 (2 s)"]]
**[CHALLENGER]:** Isn't BIRT being phased out anyway?
[[T03 pip | id=S11 | family=drawn | pip=Mei | text="Opinion, not a notice" | main="source chips: 'IBM end-of-life notice: none found'; 'community threads: phasing out (opinion)'; 'BIRT present in Maximo Application Suite 9'" | motion="presenter picture-in-picture lower right; main panel animates" | beats=1.0;2.0;3.0;4.0 | est="1:34.6-1:43.0 (8 s)"]]
**MEI:** That's community language, not an IBM notice. We found no formal end-of-life date. BIRT is still in Maximo Application Suite nine.
[[T05 migration_path | id=S12 | family=slide | text="Tracker: Three tools, three jobs" | motion="running device: a report card slides along a v1-style track and drops through the door this chapter belongs to" | beats=0.5;1.5;2.5 | est="1:43.0-1:54.6 (12 s)"]]
Scheduling, output locations and libraries change in the move, though, so every report still needs a test, and the upgrade is when you find out which ones nobody runs.

---

## 2. BIRT inside Manage

[[CW chapter_wipe | id=S13 | chapter=2 | text="BIRT inside Manage" | hold=0.6 | sfx=whoosh | motion="0.6 s chapter card, this episode's own design: door: a door slides open on the chapter number; chapter bar updates"]]
[[PH photo | id=S14 | family=photo | text="Seven in the morning" | photo="Full-bleed: a printer tray with a freshly printed work pack, barcodes visible but unreadable, early light" | kw="printer paper tray morning; printed documents office" | src="Pexels or Pixabay" | motion="Ken Burns push-in on the tray" | beats=1.5;3.5 | stock="printer paper tray morning" | fallback="v3 drawn illustration of the same subject in line art, accent colour, slow push-in" | est="1:55.2-2:09.2 (14 s)"]]
**MEI:** BIRT is the operational engine. It prints the work pack a planner needs at seven in the morning, the pick list the storeman takes to the shelves, and the permit an engineer signs before starting.
[[T12 code | id=S15 | family=slide | text="Why BIRT feels native" | motion="a user's filtered list appears; its where clause travels into the report's data set; the printed pack shows the same 23 rows" | beats=1.0;2.5;4.0 | label="Illustrative" | lang="text" | est="2:09.2-2:34.8 (26 s)"]]
Its trick is context. A planner filters the work order list down to twenty-three jobs and presses print. Maximo hands that filter to the report as a parameter, the report folds it into its own query, and the pack contains those twenty-three jobs and nothing else, seen through the planner's own site access. Nobody had to design that security. It came with the context.
[[KT kinetic | id=S16 | family=drawn | text="Live data, live risk." | motion="words punch in on the spoken word; accent underline draws" | sfx=tick | est="2:34.8-2:36.4 (2 s)"]]
And here's the catch.
[[T09 chart | id=S17 | family=drawn | text="The child query per row" | motion="bars climb: 50 work orders, 51 queries; 5,000 work orders, 5,001 queries; a third bar after the fix: 2 queries" | beats=1.0;2.5;4.0 | illustrative=true | est="2:36.4-3:18.0 (42 s)"]]
The report runs while the user waits, on the production database, inside the same application server everyone else is using. So one badly built report is everyone's problem. The classic design fault is fetching the child records one parent at a time. Print fifty work orders with their tasks, and the database answers fifty-one questions. Print five thousand at month end, and it answers five thousand and one, while the helpdesk wonders why saving a job takes a minute. Fetch all the tasks for the whole list in one go and join them in the layout, and it's two questions, whatever the list size.
[[T13 checklist | id=S18 | family=slide | text="What BIRT is genuinely best at" | items="Work packs; Permits; Pick lists with bins and barcodes; Purchase orders; Labels" | motion="items tick on the spoken word; progress ring fills" | beats=1.0;2.0;3.0;4.0;5.0 | sfx=tick | est="3:18.0-3:39.6 (22 s)"]]
That's where BIRT earns its place: documents someone holds in their hand. The planner's pack, the permit, the storeman's pick list with bin locations and barcodes, the purchase order, the asset label. Exact layout, printed from the record or the list in front of you, and no second platform to license, patch or host.
[[T08 metric | id=S19 | family=drawn | text="How BIRT protects production" | motion="counter: reports running at once, capped at a small number; a queue lane fills for large reports; three slowest reports highlight in a usage log list" | beats=1.0;2.0;3.0;4.0 | est="3:39.6-4:07.2 (28 s)"]]
[[+ step=2 | text="Concurrency cap"]]
[[+ step=3 | text="Background queue"]]
BIRT also protects itself, if you let it. Maximo caps how many reports can run at once through a system property, with a small default, five in many releases, so check yours. Large reports can be pushed to the background queue or a schedule, instead of running while the user waits. When users complain, don't just raise the cap. Find the three slowest reports in the usage log first.
[[T05 migration_path | id=S20 | family=slide | text="Tracker: BIRT inside Manage" | motion="running device: a report card slides along a v1-style track and drops through the door this chapter belongs to" | beats=0.5;1.5;2.5 | est="4:07.2-4:15.2 (8 s)"]]
Fixing those usually does more than doubling the limit, which only lets more slow reports fight over the same database.

---

## 3. The Operational Dashboard

[[CW chapter_wipe | id=S21 | chapter=3 | text="The Operational Dashboard" | hold=0.6 | sfx=whoosh | motion="0.6 s chapter card, this episode's own design: door: a door slides open on the chapter number; chapter bar updates"]]
[[PH photo | id=S22 | family=photo | text="The option plans forget" | photo="Full-bleed: a tablet on a desk showing abstract coloured KPI tiles, no logos" | kw="tablet dashboard tiles; kpi tiles screen" | src="Pexels or Pixabay" | motion="Ken Burns 100 to 107%" | beats=1.5;3.5 | stock="tablet dashboard tiles" | fallback="v3 drawn illustration of the same subject in line art, accent colour, slow push-in" | est="4:15.8-4:24.6 (9 s)"]]
**MEI:** Now the option most reporting plans forget. IBM describes the Operational Dashboard as a modernised landing page, similar to the Start Center.
[[T04 architecture | id=S23 | family=drawn | text="What the dashboard is made of" | motion="dashboard builds card by card as named: KPI chart, KPI value, comparison, table, work queues, favourites, quick actions, external content" | beats=1.0;2.0;3.0;4.0;5.0 | est="4:24.6-4:46.6 (22 s)"]]
It's built from cards: KPI charts, values and comparisons, tables, work queues, favourites, quick actions and external content. Out of the box it shows four KPIs: overdue emergency work, overdue preventive maintenance, PM performance, and the health of assets with PM work. And KPIs refresh through the KPI cron task, on a schedule you control.
[[T08 metric | id=S24 | family=drawn | text="Synthetic example: what the old list really was" | motion="counters: 310 registered reports; 64 are simple counts or trends; 0 rebuilt in another tool" | beats=1.0;2.5;4.0 | tag="Synthetic example" | est="4:46.6-5:17.0 (30 s)"]]
Why does that matter for reporting? Because a surprising share of old reports are really counts and trends. How many work orders are overdue by site? How many PMs closed on time this month? In a synthetic estate of three hundred and ten registered reports, sixty-four were exactly that. None of them needed rebuilding in another tool. They became KPI cards, with a target and a trend arrow, on the page people already open first thing.
[[T10 pitfall | id=S25 | family=slide | text="The work queue nobody sees" | motion="card: work queue assigned to a person group, hidden on the dashboard; card shakes; flips to 'members add it from the card gallery; people outside the group can't see it'" | beats=1.5;3.5 | est="5:17.0-5:25.0 (8 s)"]]
One detail to test. A work queue tied to a person group doesn't appear by default, even for its members. A member has to add it from the card gallery, and people outside the group can't see it.
[[T05 migration_path | id=S26 | family=slide | text="Tracker: The Operational Dashboard" | motion="running device: a report card slides along a v1-style track and drops through the door this chapter belongs to" | beats=0.5;1.5;2.5 | est="5:25.0-5:32.6 (8 s)"]]
So plan it, or a supervisor will think there's no work waiting.

---

## 4. Cognos beside the suite

[[CW chapter_wipe | id=S27 | chapter=4 | text="Cognos beside the suite" | hold=0.6 | sfx=whoosh | motion="0.6 s chapter card, this episode's own design: door: a door slides open on the chapter number; chapter bar updates"]]
[[T03 pip | id=S28 | family=photo | pip=Mei | text="Governed, scheduled, burst" | kw="mail room pigeonholes; sorted envelopes" | main="real stock photo plate, full-bleed, slow Ken Burns: Full-bleed: a mail room with sorted envelopes in pigeonholes, no names visible" | motion="presenter picture-in-picture lower right; main panel animates" | beats=1.0;2.5;4.0 | stock="mail room pigeonholes" | fallback="v3 drawn illustration of the same subject in line art, accent colour, slow push-in" | layout_hint="presenter PiP lower left over the photo; chapter question as a caption" | est="5:33.2-5:50.0 (17 s)"]]
**MEI:** Cognos Analytics is the enterprise platform beside Maximo. It reads a published model, through packages built from report object structures, or through newer data modules. From Maximo Manage nine, IBM documents that you can use your own licence of Cognos Analytics twelve.
[[T13 checklist | id=S29 | family=slide | text="Where Cognos shines" | items="Governed, reusable definitions; Scheduling and bursting; Dashboards with drill-down; Joining finance or telemetry; Runs against a replica" | motion="items tick on the spoken word; progress ring fills" | beats=1.0;2.0;3.0;4.0;5.0 | sfx=tick | est="5:50.0-6:00.4 (10 s)"]]
It shines at governed definitions, scheduling and bursting, dashboards with drill-down, joining Maximo with finance or telemetry data, and running against a replica, away from production.
[[T11 risk_heatmap | id=S30 | family=drawn | text="Practitioner-reported costs in Maximo Application Suite" | motion="four cells fill amber as named: 3 authoring users; Cloud Pak for Data hardware; not embedded in Manage, no direct print; no delivered Cognos reports as of 9.1" | beats=1.0;2.0;3.0;4.0 | est="6:00.4-6:46.4 (46 s)"]]
Now the costs, as practitioners describe them in a November twenty twenty-five IBM Community thread. Authoring needs an administrative base user licence, and only three are included, whatever your size. Cognos in the suite needs Cloud Pak for Data, with significant hardware. It isn't embedded in Manage, so there's no direct print, and launching a report in context is awkward. And as of nine point one, Manage delivered no Cognos reports at all. Confirm every one of these against your own entitlement, in writing, before you plan around them. If they hold for you, three authors and a new platform is a big commitment for a team whose real need may be twenty monthly charts.
[[T15 challenger | id=S31 | family=drawn | who=[CHALLENGER] | text="Can't business users just build their own?" | motion="question card slides in from the right; words appear with the voice; music dips" | beats=1.5;3.5 | est="6:46.4-6:50.4 (4 s)"]]
**[CHALLENGER]:** Can't business users just build their own reports in Cognos?
[[KT kinetic | id=S32 | family=photo | text="On a governed model, yes." | motion="words punch in on the spoken word; accent underline draws" | sfx=tick | stock="On a governed model, yes." | fallback="v3 drawn illustration of the same subject in line art, accent colour, slow push-in" | layout_hint="kt_plate: words over a real stock photo plate, slow Ken Burns" | est="6:50.4-6:52.4 (2 s)"]]
**MEI:** On a governed model, yes.
[[PH photo | id=S33 | family=photo | text="A model needs an owner" | photo="Full-bleed: an architect's model of a building on a table under a lamp, hands adjusting a piece" | kw="architectural model table; hands building model" | src="Pexels or Pixabay" | motion="Ken Burns 100 to 106%" | beats=1.5;3.5 | stock="architectural model table" | fallback="v3 drawn illustration of the same subject in line art, accent colour, slow push-in" | est="6:52.4-7:00.0 (8 s)"]]
Point people at raw tables instead, and you get quick dashboards that disagree with each other in creative ways.
[[T05 migration_path | id=S34 | family=slide | text="Tracker: Cognos beside the suite" | motion="running device: a report card slides along a v1-style track and drops through the door this chapter belongs to" | beats=0.5;1.5;2.5 | est="7:00.0-7:10.8 (11 s)"]]
The modelling work is real: weeks, not days, and someone has to own the model and update it whenever Maximo is upgraded or a field changes meaning.

---

## 5. One requirement, three builds

[[CW chapter_wipe | id=S35 | chapter=5 | text="One requirement, three builds" | hold=0.6 | sfx=whoosh | motion="0.6 s chapter card, this episode's own design: door: a door slides open on the chapter number; chapter bar updates"]]
[[T07 comparison | id=S36 | family=drawn | text="Three builds, one definition" | motion="three panels slide in: BIRT aggregate query; Operational Dashboard PM performance card; Cognos model with flags and a burst by contractor" | beats=1.0;2.0;3.0;4.0 | est="7:11.4-8:03.8 (52 s)"]]
[[+ step=2 | text="Due: target or scheduled finish?"]]
[[+ step=3 | text="Cancelled PMs?"]]
[[+ step=4 | text="Grace period?"]]
**MEI:** Here's a synthetic request from a maintenance manager: for each site and month, how many PMs fell due, and how many were finished on time, finished late, or are still open? Built in BIRT, that's a grouped query that counts each bucket, with site and date range as parameters, and it prints a tidy monthly page per site. On the Operational Dashboard, the delivered PM performance KPI already covers the headline, refreshed by the cron task. In Cognos, you model it once, with flags for on time, late and open, then build a dashboard and a scheduled report burst by contractor. The effort is front-loaded, and every new view after that is cheap, which is the opposite of BIRT, where the first report is cheap and the tenth variant is expensive.
[[T12 code | id=S37 | family=slide | text="The trap in the BIRT version" | motion="query types; the month function highlights; three variants slide in for DB2, ORACLE and SQL SERVER" | beats=1.0;2.5;4.0 | label="Illustrative, confirm for your database" | lang="sql" | est="8:03.8-8:21.8 (18 s)"]]
One trap in the BIRT version. The year and month functions differ by database. What works on D B two and sequel server needs extract on Oracle. BIRT SQL is database-specific unless you plan for it, which matters if your upgrade also changes the database.
[[KT kinetic | id=S38 | family=drawn | text="Definitions before tools." | motion="words punch in on the spoken word; accent underline draws" | sfx=tick | est="8:21.8-8:24.6 (3 s)"]]
So which build gives the right answer?
[[T03 pip | id=S39 | family=drawn | pip=Mei | text="Agree the definitions first" | main="definition card: due = target finish; cancelled PMs excluded; grace window 3 days; signed by the maintenance manager" | motion="presenter picture-in-picture lower right; main panel animates" | beats=1.0;2.0;3.0;4.0 | est="8:24.6-8:47.8 (23 s)"]]
Whichever matches the definition you signed, and most teams haven't signed one. Does due mean the target finish or the scheduled finish? Do cancelled PMs count? Does a job finished a day late count as late, or is there a grace period? When two tools show different numbers, the tools are rarely the cause. The missing definition is.

---

## 6. What travels in a burst

[[CW chapter_wipe | id=S40 | chapter=6 | text="What travels in a burst" | hold=0.6 | sfx=whoosh | motion="0.6 s chapter card, this episode's own design: door: a door slides open on the chapter number; chapter bar updates"]]
[[PH photo | id=S41 | family=photo | text="Further than the screen" | photo="Full-bleed: an open laptop on a train table with an email attachment icon drawn over it, no screen text" | kw="laptop train table; working on train laptop" | src="Pexels or Pixabay" | motion="Ken Burns 100 to 107%" | beats=1.5;3.5 | stock="laptop train table" | fallback="v3 drawn illustration of the same subject in line art, accent colour, slow push-in" | est="8:48.4-8:55.6 (7 s)"]]
**MEI:** Before the decision tree, one thing every reporting plan underestimates: security changes shape when a report leaves Maximo.
[[T04 architecture | id=S42 | family=drawn | text="Three security models" | motion="three lanes build as named: BIRT inherits the user's site restrictions; the Operational Dashboard uses security groups for card visibility; Cognos needs its own data security designed; a burst envelope leaves the last lane" | beats=1.0;2.0;3.0;4.0 | est="8:55.6-9:16.8 (21 s)"]]
A BIRT report run from a list inherits the user's site restrictions in the standard pattern, although a report can still select a field the screen hides. Dashboard cards are shown by security group. Cognos needs its own data security, designed and tested. And a scheduled burst is the furthest any data travels.
[[KT kinetic | id=S43 | family=photo | text="Every burst is a distribution decision." | kw="laptop train table; working on train laptop" | motion="words punch in on the spoken word; accent underline draws" | sfx=tick | stock="laptop train table" | fallback="v3 drawn illustration of the same subject in line art, accent colour, slow push-in" | layout_hint="kt_plate: words over a real stock photo plate, slow Ken Burns" | est="9:16.8-9:20.0 (3 s)"]]
Treat every burst as a data distribution decision.
[[T03 pip | id=S44 | family=drawn | pip=Mei | text="A burst register" | main="burst register: recipient group, data included, personal data yes or no, owner, review date" | motion="presenter picture-in-picture lower right; main panel animates" | beats=1.0;2.0;3.0;4.0 | est="9:20.0-9:36.0 (16 s)"]]
Names, phone numbers and addresses travel further in an email attachment than they ever did on screen. Keep a short register of every scheduled burst: who receives it, what it contains, whether it holds personal data, and who owns it.
[[T05 migration_path | id=S45 | family=slide | text="Tracker: What travels in a burst" | motion="running device: a report card slides along a v1-style track and drops through the door this chapter belongs to" | beats=0.5;1.5;2.5 | est="9:36.0-9:41.2 (5 s)"]]
Your data protection officer should be able to read it in five minutes.

---

## 7. The decision tree

[[CW chapter_wipe | id=S46 | chapter=7 | text="The decision tree" | hold=0.6 | sfx=whoosh | motion="0.6 s chapter card, this episode's own design: door: a door slides open on the chapter number; chapter bar updates"]]
[[T03 pip | id=S47 | family=photo | pip=Mei | text="The cheapest moment to sort" | kw="sorting cards trays; paper sorting hands" | main="real stock photo plate, full-bleed, slow Ken Burns: Full-bleed: a sorting table with paper cards being placed into four labelled trays, hands only" | motion="presenter picture-in-picture lower right; main panel animates" | beats=1.0;2.5;4.0 | stock="sorting cards trays" | fallback="v3 drawn illustration of the same subject in line art, accent colour, slow push-in" | layout_hint="presenter PiP lower left over the photo; chapter question as a caption" | est="9:41.8-10:07.0 (25 s)"]]
**MEI:** An upgrade to Maximo Application Suite is the cheapest moment to sort your reports, because every one of them has to be tested anyway. And there's no converter from BIRT designs to Cognos, so anything that moves is a rebuild. A rebuild is expensive, so the first question for every report isn't where it goes. It's whether anyone still needs it at all.
[[T04 architecture | id=S48 | family=drawn | text="Four-way decision tree" | motion="a report card drops into the tree; questions light in turn; the card lands in one of four bins: BIRT, Operational Dashboard, BI platform, burst" | beats=1.0;2.0;3.0;4.0;5.0 | est="10:07.0-10:39.0 (32 s)"]]
Run each report through four questions. Is it a document tied to a record or a list? BIRT, or a paginated tool. Is it a single number or a short trend a supervisor checks every day? An Operational Dashboard card. Is it analysis across months, sites or other systems? A BI platform, Cognos or Power BI, on a replica or a warehouse. Is it a document burst to many recipients on a schedule? Cognos bursting, or paginated reports with subscriptions.
[[T09 chart | id=S49 | family=drawn | text="Synthetic example: three hundred and ten reports, sorted" | motion="bar splits: retire 180; BIRT keep and tune 40; dashboard cards 64; BI platform 21; burst 5" | beats=1.0;2.0;3.0;4.0;5.0 | illustrative=true | tag="Synthetic example" | est="10:39.0-11:04.6 (26 s)"]]
In our synthetic estate, a hundred and eighty of the three hundred and ten were retired, because nobody had run them in a year. Forty stayed in BIRT and were tuned. Sixty-four became dashboard cards. Twenty-one moved to the BI platform, and five became scheduled bursts. Every survivor got a named owner, and the test effort for the upgrade fell by more than half.
[[KT kinetic | id=S50 | family=photo | text="Retire first. Then migrate." | motion="words punch in on the spoken word; accent underline draws" | sfx=tick | stock="Retire first. Then migrate." | fallback="v3 drawn illustration of the same subject in line art, accent colour, slow push-in" | layout_hint="kt_plate: words over a real stock photo plate, slow Ken Burns" | est="11:04.6-11:06.2 (2 s)"]]
Retire first, then migrate.
[[T12 code | id=S51 | family=slide | text="Find what nobody runs" | motion="query types; result grid lists reports with run counts; zero-run rows turn grey" | beats=1.0;2.5;4.0 | label="Illustrative, read-only; confirm the usage table on your release" | lang="sql" | est="11:06.2-11:34.6 (28 s)"]]
The evidence for retiring comes from Maximo itself. Report usage is logged, so a simple count of runs per report over the last twelve months, with the last run date, tells you which ones nobody needs. Send the zero-run list to the business owners with a deadline, and say plainly that silence means retire, and anything unclaimed by then is archived, not deleted, so it can come back if someone shouts.

---

## 8. Close

[[CW chapter_wipe | id=S52 | chapter=8 | text="Close" | hold=0.6 | sfx=whoosh | motion="0.6 s chapter card, this episode's own design: door: a door slides open on the chapter number; chapter bar updates"]]
[[KT kinetic | id=S53 | family=slide | text="The sorting rule, in four lines." | motion="words punch in on a v1 slide; four empty bins draw beneath" | sfx=tick | est="11:35.2-11:37.6 (2 s)"]]
**MEI:** The sorting rule, in four lines.
[[T04 architecture | id=S54 | family=drawn | text="Recap on the decision tree" | motion="the four-way decision tree from chapter 7 returns; report cards drop into the four bins as each line is said" | beats=1.0;2.0;3.0;4.0 | est="11:37.6-11:52.0 (14 s)"]]
BIRT for the record, and never a query per row. Counts and trends become Operational Dashboard cards, not rebuilt reports. Cognos for governed analysis and bursting, after you've checked authors and hardware. And definitions before tools.
[[T03 pip | id=S55 | family=slide | pip=Mei | text="Article: the decision tree, the SQL for three databases, the sorting sheet" | main="article page preview scrolls; the items named appear as cards" | motion="presenter picture-in-picture lower right; main panel animates" | beats=1.0;2.5;4.0 | est="11:52.0-12:10.4 (18 s)"]]
The article on the Sky Tecks website has the decision tree, the SQL for D B two, Oracle and sequel server, and a sorting sheet for your own report list. Next, the platform decision: Cognos or Power BI, with twenty twenty-five prices and a five-year view.
[[EC end_card | id=S56 | family=drawn | text="Flavio Negri, Director and Chief Architect, SCAITECHS LTD" | motion="end card elements slide in staggered; music rises after the last word" | beats=1.5;3.5 | disclaimer="General information only. Examples are synthetic. Licensing points are practitioner-reported; confirm your entitlement with IBM. SCAITECHS LTD accepts no responsibility for errors in calculations, information or advice." | ai_notice="Mei is an AI-generated presenter. The voice is synthetic." | next="Cognos or Power BI for Maximo and CAFM: the five-year decision" | style="end card in this episode's motif: door" | est="12:10.4-12:18.4 (8 s)"]]
**NARRATION:** Thanks for watching. The presenter and voice are AI-generated. Check every licence point with IBM before you plan around it.

---

## Data payloads (YAML, keyed by scene id)

```yaml
data:
  S08: {layers: ["BIRT: inside Manage, live database, user context", "Operational Dashboard: landing page, KPI cards, work queues", "Cognos Analytics: beside the suite (Cloud Pak for Data or stand-alone), published model"]}
  S15:
    code: |
      user list filter  ->  where = "siteid = 'NORTH' and status = 'APPR'"
      report data set   ->  SELECT ... FROM workorder WHERE <where> AND ...
      printed pack      ->  the same 23 work orders, with the user's restrictions
  S17: {bars: [{label: "50 WOs, query per row", value: "51 queries"}, {label: "5,000 WOs, query per row", value: "5,001 queries", colour: red}, {label: "5,000 WOs, one child query", value: "2 queries", colour: green}]}
  S18: {items: ["Work packs", "Permits", "Pick lists with bins and barcodes", "Purchase orders", "Labels"]}
  S23: {layers: ["KPI chart", "KPI value", "KPI comparison", "Table", "Work queues", "Favourites", "Quick actions", "External content"], note: "default KPIs: overdue emergency work, overdue PM work, PM performance, health of assets for PM work; refresh via KPI Manager or KPICronTask"}
  S24: {counters: [{label: "Registered reports", value: 310}, {label: "Simple counts or trends", value: 64}, {label: "Rebuilt in another tool", value: 0}]}
  S29: {items: ["Governed, reusable definitions", "Scheduling and bursting", "Dashboards with drill-down", "Joins with finance or telemetry", "Runs against a replica"]}
  S30: {risks: [{item: "Authoring: 3 IBM Administrative Base Users included", source: "practitioner, Nov 2025"}, {item: "Cloud Pak for Data hardware", source: "practitioner"}, {item: "Not embedded in Manage: no direct print", source: "practitioner"}, {item: "No delivered Cognos reports as of 9.1", source: "practitioner"}]}
  S37:
    code: |
      -- PM completion by site and month (illustrative, DB2 / SQL SERVER)
      SELECT siteid, YEAR(targcompdate) AS yr, MONTH(targcompdate) AS mon,
             SUM(CASE WHEN actfinish <= targcompdate THEN 1 ELSE 0 END) AS on_time,
             SUM(CASE WHEN actfinish >  targcompdate THEN 1 ELSE 0 END) AS late,
             SUM(CASE WHEN actfinish IS NULL THEN 1 ELSE 0 END)         AS still_open
      FROM workorder WHERE pmnum IS NOT NULL AND <where> GROUP BY ...
      -- ORACLE: EXTRACT(YEAR FROM targcompdate), EXTRACT(MONTH FROM targcompdate)
  S48: {layers: ["Document tied to a record or list? -> BIRT (or paginated)", "Single number or short daily trend? -> Operational Dashboard card", "Analysis across months, sites, systems? -> BI platform on a replica or warehouse", "Burst to many recipients on a schedule? -> Cognos bursting or paginated subscriptions"]}
  S42: {layers: ["BIRT: inherits the user's site restrictions (standard pattern)", "Operational Dashboard: card visibility by security group", "Cognos: data security designed and tested", "Burst: the furthest data travels"]}
  S51:
    code: |
      -- report runs in the last 12 months (DB2; usage table name: confirm on your release)
      SELECT r.reportname, r.appname, COUNT(u.reportname) AS runs, MAX(u.enddate) AS last_run
      FROM report r LEFT JOIN reportusagelog u
        ON u.reportname = r.reportname AND u.enddate > CURRENT TIMESTAMP - 12 MONTHS
      GROUP BY r.reportname, r.appname ORDER BY runs
  S49: {bars: [{label: "Retired (not run in 12 months)", value: 180}, {label: "BIRT, kept and tuned", value: 40}, {label: "Operational Dashboard cards", value: 64}, {label: "BI platform", value: 21}, {label: "Scheduled bursts", value: 5}], note: "sum 310; synthetic"}
```

## Pre-gate self-check (tools/build.py, before recording)

| Rule | Need | This file | Result |
|---|---|---|---|
| Runtime incl. wipes and 20 s end card | 12:00-14:30 (cap 15:00) | 12:38.4 | PASS |
| Hook scene first, speech in 5 s | hook_burst first | hook_burst | PASS |
| Title slide in intro | >= 1 | 1 | PASS |
| Roadmap (timeline in chapter 0/0B) | True | True | PASS |
| Numbered chapters | >= 3 | 7 | PASS |
| Photo / B-roll with Ken Burns (+hook) | >= 6 | 6 | PASS |
| Building diagrams (architecture / migration_path, >= 3 events) | >= 4 | 10 | PASS |
| Animated charts or counters (chart, metric, checklist, heatmap) | >= 3 | 7 | PASS |
| Kinetic typography | >= 6 | 8 | PASS |
| Challenger cards | >= 2 | 2 | PASS |
| Presenter / PiP moments | >= 2 | 7 | PASS |
| Distinct layout templates | >= 8 | 17 | PASS |
| Same template twice in a row | 0 | 0 | PASS |
| Illustration scenes with motion (photo/B-roll, hook, drawn diagrams) | >= 6 | 16 | PASS |
| Recap (presenter/pip in Close) | True | True | PASS |
| End card with teaser | True | True | PASS |
| Lower thirds | >= 1 | 1 | PASS |
| Longest gap between visual events (est.) | <= 12 s (target 6) | 10.4 s (S17) | PASS |
| Mean time between visual changes (est.) | <= 6 s | 4.0 s | PASS |
| Kinetic scenes <= 6 words and <= 6 s | 0 over | 0 | PASS |
| YAML payload parses | True | True | PASS |
| Addendum: photo/B-roll scenes (family photo) | >= 8 | 11 | PASS |
| Addendum: version-1-style animated slides (family slide) | >= 6 | 15 | PASS |
| Addendum: never more than 2 scenes in a row from one family | 0 runs of 3 | 0 | PASS |

The engine gate (tools/gate_v3.py) can only run on shots.json after narration is recorded and rendered; this table predicts it from the cues.
