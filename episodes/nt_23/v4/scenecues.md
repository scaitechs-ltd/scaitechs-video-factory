---
title: NT_23 scene cues v4.0 (Visual Standard v3 engine, rewrite of 22 Dec 2026)
clearance: public
source: narration.md in this folder (narration below is identical, word for word)
author: Flavio Negri
presenter: Mei (AI-generated presenter, labelled as AI on screen)
method: "Written from the compact source with tools/build.py; est times at 150 wpm; checked with the pre-gate in this folder's review.md. Engine gate tools/gate_v3.py runs only after narration is recorded and rendered."
---

# From Start Centers to Power BI: What the Backlog Was Last Tuesday

**Series:** Reporting and analytics. No episode numbers on screen. **Presenter:** Mei (AI-generated, labelled on screen; no face). **Challenger:** placeholder voice `[CHALLENGER]`, name not approved.
**Accent colour:** Maximo blue #1F5FBF, history violet #5E35B1, Power BI yellow #F2C811 (outline only, no logos). **Episode identity (must differ from siblings):** "a morphing tile: one Start Center portlet becomes an Operational Dashboard card, then a Power BI trend line with a snapshot history; hero diagram = the three-lane sorter (act, watch, analyse)". **Opening:** "cold open on a question to the viewer: a drawn Start Center tile reads 412; 'Last Tuesday?' punches in over a calendar photo"
**Structure (own to this episode, see ../VARIETY.md):** opening type Direct question to the viewer; hero visual: the three-lane sorter (act, watch, analyse); chapter card: tile flip: a dashboard tile flips over to show the chapter number; intro title, presenter, roadmap; chapter openers PPPQQPP (P photo, K kinetic then photo, Q presenter PiP over photo, A presenter then photo), close: recap over a real photo plate, then presenter, then end card.
**Format:** 16:9 master 1920x1080, long format. Product names in full; DB2, ORACLE, SQL SERVER in capitals on screen; Microsoft product names as Microsoft writes them ("SQL Server Reporting Services": open house-style decision).

## How to read this file

- Same conventions as MAS92_Ep00_SceneCues_v3.1: cues in `[[...]]` on their own line, stripped before TTS; a scene lasts until the next scene cue; `[[+ ...]]` is a build step aligned to the next word; data payloads in the YAML block at the end, keyed by scene id.
- Asset policy: Pexels, Pixabay or Unsplash only, logged in assets/manifest.csv; no logos, no recognisable people, no real client sites, no AI images imitating product screens. Simulated product screens are drawn by the engine and labelled "Simulated screen". Every scenario number carries the tag "Synthetic example".
- Every scene carries `family=drawn|photo|slide` (addendum 22 Dec 01:40): drawn = new v3 engine scenes; photo = real stock photo or B-roll with slow Ken Burns, with a `stock` search query and a drawn `fallback`; slide = version-1-style multi-box slide, animated (boxes enter one by one, highlight moves, boxes slide or scale). Never more than two scenes in a row from one family; chapter wipes are furniture and not counted.
- `est` is an estimate at 150 words a minute; the engine re-times every scene against the recorded narration.

## Notes for the illustrator and the render

- Fixes applied: Operational Dashboard described from IBM Docs (card types, KPICronTask, work queues, person-group visibility); "work queues as the Maximo Application Suite replacement for result-set portlets" and "KPICronTask as the bridge" added per research; practitioner note that Start Center tricks may need redesign (IBM Community thread, Nov 2025).
- Version 1 ran 14:01; this version targets about 12 minutes.
- Shorts and reels (short/, reel/) must be re-cut from this script later.
- Reconciliation arithmetic: 412 - 391 = 21 (work awaiting approval).
- Sorting arithmetic: 147 + 125 + 61 + 38 + 9 = 380.

---

## 0. Hook

[[T01 hook_burst | id=S01 | family=drawn | text="What was the backlog last Tuesday?" | broll="Drawn v3 plate (no stock): a desk calendar flips back a week; a tile reading 412 open work orders goes blank; a violet trend line draws the missing days" | kw="desk calendar flipping; calendar pages close up" | motion="drawn plate push-in from frame 1; words punch in" | beats=0.8;1.8;2.8;3.8 | sfx=whoosh | opening_style="direct question: a single drawn Start Center tile, camera very close" | est="0:00.0-0:04.4 (4 s)"]]
**MEI:** Your Start Center says four hundred and twelve open work orders.
[[KT kinetic | id=S02 | family=photo | text="What was it last Tuesday?" | motion="words punch in on the spoken word; accent underline draws" | sfx=tick | stock="desk calendar flipping" | fallback="v3 drawn desk calendar" | layout_hint="kt_plate: words over a real stock photo plate, slow Ken Burns" | est="0:04.4-0:10.4 (6 s)"]]
Now tell me what it said last Tuesday. It can't. It only knows right now.
[[TS title_slide | id=S03 | family=drawn | text="What the backlog was last Tuesday" | motion="title elements slide in staggered 0.1 s" | beats=1.0;2.0 | series="Reporting and analytics" | subtitle="From Start Centers to Power BI" | est="0:10.4-0:20.8 (10 s)"]]
Today, how to move Maximo Start Centers into Maximo Application Suite and Power BI, keeping what people act on every morning, and finally giving them history.

---

## 0B. What you'll get

[[T02 presenter | id=S04 | family=drawn | slot=[MEI ON SCREEN] | lower_third="Mei, AI presenter for data and reporting, SCAITECHS Academy + AI-presenter label (4 s)" | text="Mei, AI-generated presenter" | motion="gentle push-in; AI-presenter label in the corner" | beats=0.5;2.0 | est="0:20.8-0:24.4 (4 s)"]]
**MEI:** I'm Mei, an AI-generated presenter for data and reporting.
[[T14 timeline | id=S05 | family=slide | layout="a tile grid: seven tiles flip one by one to show the stops" | text="Seven stops" | steps="What a Start Center really is; Act, watch or analyse; The landing page in 9; History in Power BI; The real-time trap; Two numbers, one truth; Role by role" | motion="roadmap as a tile grid: seven tiles flip one by one to show the stops" | beats=0.5;1.5;2.5;3.5;4.5;5.5;6.5 | est="0:24.4-0:48.0 (24 s)"]]
Seven stops. What a Start Center actually does for people. A three-way sort for every portlet. The new landing page in Maximo Application Suite nine. Adding history in Power BI. The real-time trap that brings the old load problem back. What to do when the same number shows two values. And how to roll it out without a revolt.

---

## 1. What a Start Center really is

[[CW chapter_wipe | id=S06 | chapter=1 | text="What a Start Center really is" | hold=0.6 | sfx=whoosh | motion="0.6 s chapter card, this episode's own design: tile flip: a dashboard tile flips over to show the chapter number; chapter bar updates"]]
[[PH photo | id=S07 | family=photo | text="Every estate has a Start Center story" | photo="Full-bleed: a control room desk with several monitors showing abstract tiles and lists, operators out of frame" | kw="control room monitors desk; operations centre screens" | src="Pexels or Pixabay" | motion="Ken Burns 100 to 106%" | beats=1.5;3.5 | stock="control room monitors desk" | fallback="v3 drawn illustration of the same subject in line art, accent colour, slow push-in" | est="0:48.6-1:07.4 (19 s)"]]
**MEI:** Every Maximo estate has a Start Center story. It began with a sensible template per role. Ten years later there are forty variants, some built for people who left long ago, and a few portlets nobody dares remove, because nobody remembers who asked for them or why.
[[T04 architecture | id=S08 | family=drawn | text="What sits on a Start Center" | motion="a Start Center page assembles portlet by portlet as named: inbox and assignments, result sets, KPI tiles, favourite applications, bulletin board; each result set portlet sends a query arrow to the database on login" | beats=1.0;2.0;3.0;4.0;5.0 | est="1:07.4-1:36.2 (29 s)"]]
Look at what's on one. Workflow assignments. Result sets, which are saved queries showing live lists. KPI tiles. Favourite applications. A bulletin board. It's three different jobs on one page: things to act on, things to watch, and things people wish they could analyse. The trouble is that a Start Center does the first job well, the second job adequately, and the third job not at all, because it has no memory.
[[KT kinetic | id=S09 | family=photo | text="Every login runs every query." | kw="control room monitors desk; operations centre screens" | motion="words punch in on the spoken word; accent underline draws" | sfx=tick | stock="control room monitors desk" | fallback="v3 drawn illustration of the same subject in line art, accent colour, slow push-in" | layout_hint="kt_plate: words over a real stock photo plate, slow Ken Burns" | est="1:36.2-1:38.2 (2 s)"]]
And it has a cost.
[[T09 chart | id=S10 | family=drawn | text="Synthetic example: Monday at nine" | motion="line of database load over a morning; a sharp spike at 09:00 as 600 users log in; each spike segment labelled 'result set portlets'" | beats=1.0;2.5;4.0 | illustrative=true | tag="Synthetic example" | est="1:38.2-2:06.2 (28 s)"]]
Every result set portlet runs its query when the page loads, against the live database, whether or not anyone reads it that morning. In a synthetic estate, six hundred people logging in around nine on a Monday fired thousands of portlet queries in a few minutes. Saving a work order slowed down exactly when the week's planning started. Nobody connected the two, because each portlet looked harmless on its own.

---

## 2. Act, watch or analyse

[[CW chapter_wipe | id=S11 | chapter=2 | text="Act, watch or analyse" | hold=0.6 | sfx=whoosh | motion="0.6 s chapter card, this episode's own design: tile flip: a dashboard tile flips over to show the chapter number; chapter bar updates"]]
[[PH photo | id=S12 | family=photo | text="Sort before you move" | photo="Full-bleed: three labelled in-trays on a desk with papers being sorted into them, hands only, labels unreadable" | kw="in trays desk sorting; paper trays office" | src="Pexels or Pixabay" | motion="Ken Burns 100 to 107%" | beats=1.5;3.5 | stock="in trays desk sorting" | fallback="v3 drawn illustration of the same subject in line art, accent colour, slow push-in" | est="2:06.8-2:11.6 (5 s)"]]
**MEI:** So before moving anything, sort every portlet into one of three lanes.
[[T04 architecture | id=S13 | family=drawn | text="The three-lane sorter" | motion="portlet cards fly into three lanes as named: act (stays in Maximo: assignments, work queues), watch (Operational Dashboard KPI cards), analyse (Power BI with history)" | beats=1.0;2.0;3.0;4.0 | est="2:11.6-2:50.0 (38 s)"]]
Act: lists people work from, like my assignments, or emergency work not yet accepted. Those stay inside Maximo, because the user clicks straight into the record and does the work there. Moving an action list into a separate reporting tool just adds a click and a delay. Watch: single numbers with a target, like overdue PMs, checked every morning. Those become dashboard cards. Analyse: anything where the question is how has this changed, or how does this site compare. That's Power BI, because answering it needs history and comparison, and that's what Power BI does well.
[[T08 metric | id=S14 | family=slide | text="Synthetic example: forty templates sorted" | motion="counters roll: 380 portlets; 147 duplicates retired; 61 act; 38 watch; 9 Power BI pages; 125 retired as unused" | beats=1.0;2.0;3.0;4.0 | tag="Synthetic example" | est="2:50.0-3:14.8 (25 s)"]]
Here's what that sort looked like in practice. In a synthetic estate with forty Start Center templates and three hundred and eighty portlets, a hundred and forty-seven were duplicates of each other, and a hundred and twenty-five more showed things nobody looked at. Sixty-one stayed as action lists, thirty-eight became dashboard cards, and the analysis questions collapsed into nine Power BI pages.
[[T15 challenger | id=S15 | family=drawn | who=[CHALLENGER] | text="Can't we keep Start Centers as they are?" | motion="question card slides in from the right; words appear with the voice; music dips" | beats=1.5;3.5 | est="3:14.8-3:18.8 (4 s)"]]
**[CHALLENGER]:** Can't we just keep the Start Centers as they are?
[[KT kinetic | id=S16 | family=photo | text="Some tricks won't survive." | kw="in trays desk sorting; paper trays office" | motion="words punch in on the spoken word; accent underline draws" | sfx=tick | stock="in trays desk sorting" | fallback="v3 drawn illustration of the same subject in line art, accent colour, slow push-in" | layout_hint="kt_plate: words over a real stock photo plate, slow Ken Burns" | est="3:18.8-3:21.6 (3 s)"]]
**MEI:** Some of them won't survive the move.
[[T03 pip | id=S17 | family=drawn | pip=Mei | text="Plan the redesign anyway" | main="practitioner note card: 'Start Center tricks and toolbar customisations may need redesign in Maximo Application Suite'" | motion="presenter picture-in-picture lower right; main panel animates" | beats=1.0;2.0;3.0;4.0 | est="3:21.6-3:45.6 (24 s)"]]
Practitioners moving to Maximo Application Suite report that Start Center tricks and classic toolbar customisations may need redesign. So you'll touch them anyway. It's cheaper to sort them once than to rebuild forty variants faithfully, and the sort is the moment to ask each team what they actually look at. The answer is usually three or four things, not fifteen.

---

## 3. The landing page in Maximo Application Suite 9

[[CW chapter_wipe | id=S18 | chapter=3 | text="The landing page in Maximo Application Suite 9" | hold=0.6 | sfx=whoosh | motion="0.6 s chapter card, this episode's own design: tile flip: a dashboard tile flips over to show the chapter number; chapter bar updates"]]
[[PH photo | id=S19 | family=photo | text="A modernised landing page" | photo="Full-bleed: a clean office desk with a single large monitor showing abstract cards in a grid" | kw="modern desk single monitor; clean workspace screen" | src="Pexels or Pixabay" | motion="Ken Burns push-in" | beats=1.5;3.5 | stock="modern desk single monitor" | fallback="v3 drawn illustration of the same subject in line art, accent colour, slow push-in" | est="3:46.2-4:08.2 (22 s)"]]
**MEI:** In Maximo Application Suite, IBM's Operational Dashboard is described as a modernised landing page, similar to the Start Center. It's where the act and watch lanes go. It's built from cards rather than portlets, and each card can be shown or hidden by security group, so one page can serve several roles without forty copies.
[[T05 migration_path | id=S20 | family=drawn | text="One tile, three lives" | steps="Start Center portlet: 412 open; Operational Dashboard card: 412, target 350, trend arrow; Power BI page: 412 today, 90 days of history" | motion="the same tile morphs stage by stage: it gains a target band, then a trend line draws behind it" | beats=1.0;2.0;3.0;4.0 | est="4:08.2-4:25.4 (17 s)"]]
Here's one tile in three lives. On the Start Center, it's a number. On the dashboard, it's a KPI card with a target and a trend since the last refresh. In Power BI, it becomes a line, with every day's value behind it.
[[T13 checklist | id=S21 | family=slide | text="Moving the act and watch lanes" | items="Work queues replace action result sets; Workflow assignments due soon card; KPI cards with targets; KPICronTask refresh schedule; Person-group queues: check visibility" | motion="items tick on the spoken word; progress ring fills" | beats=1.0;2.0;3.0;4.0;5.0 | sfx=tick | est="4:25.4-4:54.6 (29 s)"]]
For the act lane, work queues replace most result-set portlets, with search, filters and download built in, and there's a card for workflow assignments due soon. For the watch lane, KPI cards show the value, the target and the trend. Schedule their refresh with the KPI cron task, so a morning number isn't last week's. And check visibility: a work queue tied to a person group doesn't appear by default, even for its members. A member has to add it from the card gallery, and people outside the group can't see it.
[[T10 pitfall | id=S22 | family=slide | text="The KPI nobody refreshed" | motion="card: KPI card showing a value dated three weeks ago; card shakes; flips to 'cron schedule set; last refreshed time shown on the card'" | beats=1.5;3.5 | est="4:54.6-5:16.6 (22 s)"]]
One small trap. A KPI that's never refreshed looks exactly like a KPI that's fine. Set the schedule, and teach people to glance at the last refreshed time. A KPI that refreshes every morning at six, before anyone logs in, also costs nothing at nine o'clock, which is exactly the load problem we started with.

---

## 4. History in Power BI

[[CW chapter_wipe | id=S23 | chapter=4 | text="History in Power BI" | hold=0.6 | sfx=whoosh | motion="0.6 s chapter card, this episode's own design: tile flip: a dashboard tile flips over to show the chapter number; chapter bar updates"]]
[[T03 pip | id=S24 | family=photo | pip=Mei | text="Every night, write it down" | kw="notebook daily log pen; journal entries desk" | main="real stock photo plate, full-bleed, slow Ken Burns: Full-bleed: a lab notebook with daily dated entries and a pen, entries unreadable" | motion="presenter picture-in-picture lower right; main panel animates" | beats=1.0;2.5;4.0 | stock="notebook daily log pen" | fallback="v3 drawn illustration of the same subject in line art, accent colour, slow push-in" | layout_hint="presenter PiP lower left over the photo; chapter question as a caption" | est="5:17.2-5:25.6 (8 s)"]]
**MEI:** Now the analyse lane, and last Tuesday's backlog. Maximo stores the current state. To see history, you have to keep it.
[[T12 code | id=S25 | family=slide | text="A nightly KPI snapshot" | motion="insert statement types; a calendar strip fills one violet cell per night; a trend line grows from the cells" | beats=1.0;2.5;4.0 | label="Illustrative; replica to reporting database" | lang="sql" | est="5:25.6-6:08.0 (42 s)"]]
The simplest way is a nightly snapshot. Every night, read the numbers from the replica and write one row per KPI, per site, to a separate reporting database, with the date and the value. Keep it small: a few dozen KPIs, a few dozen sites, one row each per night, which is a few thousand rows a day. After ninety days you have a trend. After a year, you have seasonality, and you can finally answer whether this winter's backlog is worse than last winter's. If your Maximo status history is complete, you can even rebuild the past few months from it, so the trend doesn't have to start on the day you go live.
[[KT kinetic | id=S26 | family=drawn | text="Same definition, everywhere." | motion="words punch in on the spoken word; accent underline draws" | sfx=tick | est="6:08.0-6:11.2 (3 s)"]]
But copy the definition, not just the number.
[[T03 pip | id=S27 | family=drawn | pip=Mei | text="One definition, two displays" | main="KPI definition card exported from Maximo: name, where clause, target, owner; the same card feeding the dashboard card and the Power BI measure" | motion="presenter picture-in-picture lower right; main panel animates" | beats=1.0;2.0;3.0;4.0 | est="6:11.2-6:36.4 (25 s)"]]
Maximo's KPI definitions hold the query behind each KPI, along with its target. Export them, document them in plain words, and build the Power BI measure from the same logic, not from someone's memory of what the tile meant. Then the dashboard card and the Power BI page are two displays of one definition, not two definitions that happen to share a name.
[[T09 chart | id=S28 | family=slide | text="Synthetic example: the backlog with memory" | motion="90-day line of open work orders; last Tuesday marked at 438; a dip after a contractor change; a dashed target at 350; rendered as a version-1-style multi-box slide, animated: boxes enter one by one, the highlight moves to the item being spoken" | beats=1.0;2.5;4.0 | illustrative=true | tag="Synthetic example" | est="6:36.4-7:05.6 (29 s)"]]
And here's what it buys you. Last Tuesday, four hundred and thirty-eight. The dip in week six, when a new contractor started. The target line, and how long the backlog has sat above it. None of that was visible on the Start Center. And the same snapshot table answers the questions managers actually ask in reviews: are we getting better, is this site different, and did the change we made in March work?
[[T12 code | id=S29 | family=slide | text="Make the snapshot safe to rerun" | motion="lines type in: delete today's rows for the KPI; insert today's value with definition version; a red 'no rows last night' alert lights" | beats=1.0;2.5;4.0 | label="Illustrative snapshot step" | lang="sql" | est="7:05.6-7:43.2 (38 s)"]]
Two details make the snapshot trustworthy. First, make it safe to rerun. Delete today's rows for each KPI before inserting them, so a job restarted after a failure doesn't count the day twice. Second, store the definition version with every row. When a definition changes in June, the trend shows a marked break with a note, not a mysterious step that someone spends a week explaining. And alert on silence. If last night's rows are missing, the job failed, and the page should say so before anyone reads a flat line as good news.

---

## 5. The real-time trap

[[CW chapter_wipe | id=S30 | chapter=5 | text="The real-time trap" | hold=0.6 | sfx=whoosh | motion="0.6 s chapter card, this episode's own design: tile flip: a dashboard tile flips over to show the chapter number; chapter bar updates"]]
[[T03 pip | id=S31 | family=photo | pip=Mei | text="Real time, real load" | kw="motorway traffic light trails; highway junction dusk" | main="real stock photo plate, full-bleed, slow Ken Burns: Full-bleed: a busy motorway junction at dusk with light trails, no signage" | motion="presenter picture-in-picture lower right; main panel animates" | beats=1.0;2.5;4.0 | stock="motorway traffic light trails" | fallback="v3 drawn illustration of the same subject in line art, accent colour, slow push-in" | layout_hint="presenter PiP lower left over the photo; chapter question as a caption" | est="7:43.8-7:55.0 (11 s)"]]
**MEI:** Somebody, usually in the first demo, will ask for the Power BI pages to be real time. It sounds reasonable, and it's worth understanding why it usually isn't.
[[T15 challenger | id=S32 | family=drawn | who=[CHALLENGER] | text="Why not DirectQuery production? Then it's live." | motion="question card slides in from the right; words appear with the voice; music dips" | beats=1.5;3.5 | est="7:55.0-8:00.6 (6 s)"]]
**[CHALLENGER]:** Why not point Power BI straight at production with DirectQuery? Then it's always live.
[[KT kinetic | id=S33 | family=drawn | text="That's the Start Center, again." | motion="words punch in on the spoken word; accent underline draws" | sfx=tick | est="8:00.6-8:03.4 (3 s)"]]
**MEI:** Because that's the Start Center problem, rebuilt.
[[T07 comparison | id=S34 | family=slide | text="DirectQuery on production against import from a replica" | motion="left: every click sends a query to production, load spikes at 09:00; right: nightly or hourly import from a replica, production flat" | beats=1.0;2.5;4.0 | est="8:03.4-8:46.2 (43 s)"]]
[[+ step=2 | text="Import from a replica"]]
[[+ step=3 | text="Nightly or hourly"]]
[[+ step=4 | text="Live work stays in Maximo"]]
DirectQuery sends a query to the source for every visual, on every click. Point it at the production Maximo database, and you've moved the Monday morning spike into Power BI, with more users and fancier visuals. Import from a replica or a warehouse instead, nightly for trends, hourly if a page really needs it. Ask what decision the page supports, and how quickly that decision is made. A weekly review doesn't need data that's five minutes old. It needs data that's right, and the same for everyone in the room. And the things that genuinely must be live already have a home: the act lane, inside Maximo.
[[KT kinetic | id=S35 | family=drawn | text="Live belongs in Maximo." | motion="words punch in on the spoken word; accent underline draws" | sfx=tick | est="8:46.2-8:49.4 (3 s)"]]
Live work belongs where the work is done.

---

## 6. Two numbers, one truth

[[CW chapter_wipe | id=S36 | chapter=6 | text="Two numbers, one truth" | hold=0.6 | sfx=whoosh | motion="0.6 s chapter card, this episode's own design: tile flip: a dashboard tile flips over to show the chapter number; chapter bar updates"]]
[[PH photo | id=S37 | family=photo | text="Two screens, two numbers" | photo="Full-bleed: two monitors side by side on a desk showing different large numbers, abstract, no UI" | kw="two monitors desk numbers; dual screen office" | src="Pexels or Pixabay" | motion="Ken Burns pan between the screens" | beats=1.5;3.5 | stock="two monitors desk numbers" | fallback="v3 drawn illustration of the same subject in line art, accent colour, slow push-in" | est="8:50.0-9:00.8 (11 s)"]]
**MEI:** The day you go live, someone will hold up a dashboard card saying four hundred and twelve and a Power BI page saying three hundred and ninety-one.
[[T11 risk_heatmap | id=S38 | family=drawn | text="Why the numbers differ" | motion="four causes fill as named: different status list; different refresh time; site filter or security; child work orders counted" | beats=1.0;2.0;3.0;4.0 | est="9:00.8-9:39.2 (38 s)"]]
Don't argue about which one is right. Check four things, in this order. The status list: does one include work awaiting approval? The refresh time: one is from this morning, one from last night. Security and site filters: is one person seeing fewer sites? And child work orders: does one count tasks as separate jobs? In our synthetic case, the twenty-one difference was work awaiting approval, counted on the card and excluded in Power BI. Neither was wrong. They answered two different questions under one name, which is the most common reason two good reports disagree.
[[T04 architecture | id=S39 | family=drawn | text="Fix it once, at the definition" | motion="the two numbers converge as the definition card updates; both displays re-read it; a signed stamp lands" | beats=1.0;2.0;3.0;4.0 | est="9:39.2-10:02.0 (23 s)"]]
Fix it at the definition, sign it, and let both displays read the same rule. Then print the as of time on every Power BI page, so nobody compares this morning with last night again. Keep a short list of these signed definitions where everyone can read it, and point to it whenever a number is challenged.

---

## 7. Rolling it out, role by role

[[CW chapter_wipe | id=S40 | chapter=7 | text="Rolling it out, role by role" | hold=0.6 | sfx=whoosh | motion="0.6 s chapter card, this episode's own design: tile flip: a dashboard tile flips over to show the chapter number; chapter bar updates"]]
[[PH photo | id=S41 | family=photo | text="One role at a time" | photo="Full-bleed: a training room with a few laptops open on tables and a whiteboard, people out of frame" | kw="training room laptops; workshop room tables" | src="Pexels or Pixabay" | motion="Ken Burns 100 to 106%" | beats=1.5;3.5 | stock="training room laptops" | fallback="v3 drawn illustration of the same subject in line art, accent colour, slow push-in" | est="10:02.6-10:15.0 (12 s)"]]
**MEI:** The technology is the easy part. The hard part is that people have looked at the same Start Center every morning for years, and they know exactly where their numbers are.
[[T05 migration_path | id=S42 | family=drawn | text="Roll out by role" | steps="Pick one role; Build its landing page; Two weeks side by side; Collect the gaps; Switch the role; Next role" | motion="token travels; a loop arrow returns from 'collect the gaps' to 'build'; each switched role lights violet" | beats=1.0;2.0;3.0;4.0;5.0;6.0 | est="10:15.0-10:58.6 (44 s)"]]
So roll out one role at a time. Start with a role that has a strong opinion and a manageable size, such as maintenance supervisors, because if they're happy, everyone else hears about it. Build their new landing page and their Power BI pages. Run both side by side for two weeks, and ask a simple question every few days: what did you look for and couldn't find? Fix those gaps, switch that role, and move on. Leave the old Start Center template in place, hidden, for a month after each switch, so anyone who panics can still find yesterday's view while they get used to the new one.
[[KT kinetic | id=S43 | family=photo | text="Ask what they couldn't find." | kw="training room laptops; workshop room tables" | motion="words punch in on the spoken word; accent underline draws" | sfx=tick | stock="training room laptops" | fallback="v3 drawn illustration of the same subject in line art, accent colour, slow push-in" | layout_hint="kt_plate: words over a real stock photo plate, slow Ken Burns" | est="10:58.6-11:01.4 (3 s)"]]
That one question finds almost every gap.
[[T03 pip | id=S44 | family=drawn | pip=Mei | text="The gap list" | main="feedback card: three columns, 'looked for', 'found it?', 'fix'; most rows ticked, two rows amber" | motion="presenter picture-in-picture lower right; main panel animates" | beats=1.0;2.0;3.0;4.0 | est="11:01.4-11:23.8 (22 s)"]]
In our synthetic rollout, the supervisors' list had eleven items after the first week. Nine were things they had on the old Start Center and couldn't find, usually because a card was on a second tab. Two were genuinely new needs, and both turned into Power BI pages. After two weeks, nobody asked to go back.
[[T08 metric | id=S45 | family=drawn | text="Synthetic example: after rollout" | motion="counters roll: templates 40 to 7; Monday 09:00 database spike down 70 percent; roles switched 7 of 7" | beats=1.0;2.0;3.0 | tag="Synthetic example" | est="11:23.8-11:37.0 (13 s)"]]
By the end, forty templates had become seven role pages, the Monday morning database spike had dropped by about seventy percent, and the maintenance manager could answer last Tuesday's question in two clicks.

---

## 8. Close

[[CW chapter_wipe | id=S46 | chapter=8 | text="Close" | hold=0.6 | sfx=whoosh | motion="0.6 s chapter card, this episode's own design: tile flip: a dashboard tile flips over to show the chapter number; chapter bar updates"]]
[[PH photo | id=S47 | family=photo | text="Recap: four moves" | photo="Full-bleed real stock photo, slow Ken Burns; four recap lines stack over it lower left" | kw="operations room screens night; office desk morning" | src="Pexels or Pixabay" | motion="Ken Burns 100 to 106%; lines type in one by one" | beats=1.5;3.5 | stock="operations room screens night" | fallback="v3 drawn illustration of the same subject in line art, accent colour, slow push-in" | est="11:37.6-11:56.4 (19 s)"]]
**MEI:** Four moves, in this order. Sort every portlet: act, watch or analyse. Act and watch move to work queues and dashboard cards. Analysis moves to Power BI, with a nightly snapshot so history exists. And never DirectQuery production. That's the Start Center problem with a new face.
[[T02 presenter | id=S48 | family=drawn | slot=[MEI ON SCREEN] | text="Article: portlet sorting sheet, snapshot SQL, reconciliation steps" | motion="gentle push-in; AI-presenter label in the corner" | beats=1.0;2.5;4.0 | est="11:56.4-12:13.2 (17 s)"]]
The article on the Sky Tecks website has the portlet sorting sheet, the snapshot query and the reconciliation steps. Next, a worked example: a month-end KPI in Power BI that fell from ninety-four to forty-one per cent, and how support traced it.
[[EC end_card | id=S49 | family=drawn | text="Flavio Negri, Director and Chief Architect, SCAITECHS LTD" | motion="end card elements slide in staggered; music rises after the last word" | beats=1.5;3.5 | disclaimer="General information only. Examples are synthetic. Check dashboard features on your release with IBM. SCAITECHS LTD accepts no responsibility for errors in calculations, information or advice." | ai_notice="Mei is an AI-generated presenter. The voice is synthetic." | next="Worked Example: A Month-End KPI Failure in MRI Evolution and Microsoft Power BI" | style="end card in this episode's motif: tile flip" | est="12:13.2-12:21.6 (8 s)"]]
**NARRATION:** Thanks for watching. The presenter and voice are AI-generated. Keep the history, and you'll never have to guess last Tuesday again.

---

## Data payloads (YAML, keyed by scene id)

```yaml
data:
  S08: {layers: ["Inbox and workflow assignments", "Result set portlets (live queries)", "KPI tiles", "Favourite applications", "Bulletin board"]}
  S10: {groups: ["08:30", "08:45", "09:00", "09:15", "09:30"], series: [{name: "Database load (index)", values: [20, 35, 100, 70, 40]}], note: "600 logins around 09:00; synthetic"}
  S13: {layers: ["Act: assignments, work queues (stay in Maximo)", "Watch: KPI cards with targets (Operational Dashboard)", "Analyse: trends and comparisons (Power BI with history)"]}
  S14: {counters: [{label: "Portlets", value: 380}, {label: "Duplicates retired", value: 147}, {label: "Unused retired", value: 125}, {label: "Act (queues, assignments)", value: 61}, {label: "Watch (KPI cards)", value: 38}, {label: "Analyse (Power BI pages)", value: 9}], note: "61 + 38 + questions from 9 portlets folded into 9 pages; 147 + 125 + 61 + 38 + 9 = 380"}
  S20: {stages: ["Start Center portlet: 412 open", "Operational Dashboard card: 412, target 350, trend", "Power BI page: 412 today, 90 days of history"]}
  S21: {items: ["Work queues replace action result sets", "'Workflow assignments due soon' card", "KPI cards with targets", "KPICronTask refresh schedule", "Person-group queues: check visibility"]}
  S25:
    code: |
      -- nightly KPI snapshot (illustrative)
      -- read from the replica, write to a reporting database
      INSERT INTO kpi_snapshot (snapshot_date, kpi_name, siteid, kpi_value)
      SELECT CURRENT_DATE, 'OPEN_WO', siteid, COUNT(*)
      FROM rpt_workorder
      WHERE status_group = 'OPEN'
      GROUP BY siteid;
  S28: {groups: ["W1", "W2", "W3", "W4", "W5", "W6", "W7", "W8", "W9", "W10", "W11", "W12", "W13"], series: [{name: "Open work orders", values: [455, 449, 452, 447, 450, 398, 402, 410, 421, 430, 438, 425, 412]}], note: "target 350; last Tuesday 438; synthetic"}
  S42: {stages: ["Pick one role", "Build its landing page and Power BI pages", "Two weeks side by side", "Collect the gaps", "Switch the role", "Next role"]}
  S45: {counters: [{label: "Start Center templates -> role pages", value: "40 -> 7"}, {label: "Monday 09:00 database spike", value: "-70%"}, {label: "Roles switched", value: "7 of 7"}]}
  S38: {risks: [{cause: "Status list (e.g. WAPPR included?)", level: 5}, {cause: "Refresh time", level: 3}, {cause: "Site filter or security", level: 3}, {cause: "Child work orders counted", level: 2}]}
  S39: {layers: ["Signed definition (status list, sites, children)", "Operational Dashboard card reads it", "Power BI measure reads it", "As-of time printed"]}
```

## Pre-gate self-check (tools/build.py, before recording)

| Rule | Need | This file | Result |
|---|---|---|---|
| Runtime incl. wipes and 20 s end card | 12:00-14:30 (cap 15:00) | 12:41.6 | PASS |
| Hook scene first, speech in 5 s | hook_burst first | hook_burst | PASS |
| Title slide in intro | >= 1 | 1 | PASS |
| Roadmap (timeline in chapter 0/0B) | True | True | PASS |
| Numbered chapters | >= 3 | 7 | PASS |
| Photo / B-roll with Ken Burns (+hook) | >= 6 | 7 | PASS |
| Building diagrams (architecture / migration_path, >= 3 events) | >= 4 | 5 | PASS |
| Animated charts or counters (chart, metric, checklist, heatmap) | >= 3 | 6 | PASS |
| Kinetic typography | >= 6 | 7 | PASS |
| Challenger cards | >= 2 | 2 | PASS |
| Presenter / PiP moments | >= 2 | 7 | PASS |
| Distinct layout templates | >= 8 | 18 | PASS |
| Same template twice in a row | 0 | 0 | PASS |
| Illustration scenes with motion (photo/B-roll, hook, drawn diagrams) | >= 6 | 12 | PASS |
| Recap (presenter/pip in Close) | True | True | PASS |
| End card with teaser | True | True | PASS |
| Lower thirds | >= 1 | 1 | PASS |
| Longest gap between visual events (est.) | <= 12 s (target 6) | 10.6 s (S25) | PASS |
| Mean time between visual changes (est.) | <= 6 s | 4.8 s | PASS |
| Kinetic scenes <= 6 words and <= 6 s | 0 over | 0 | PASS |
| YAML payload parses | True | True | PASS |
| Addendum: photo/B-roll scenes (family photo) | >= 8 | 12 | PASS |
| Addendum: version-1-style animated slides (family slide) | >= 6 | 8 | PASS |
| Addendum: never more than 2 scenes in a row from one family | 0 runs of 3 | 0 | PASS |

The engine gate (tools/gate_v3.py) can only run on shots.json after narration is recorded and rendered; this table predicts it from the cues.
