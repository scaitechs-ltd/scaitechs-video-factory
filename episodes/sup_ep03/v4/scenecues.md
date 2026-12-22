---
title: "Worked Example: A Month-End KPI Failure in MRI Evolution and Microsoft Power BI"
series: "Support and Hypercare"
episode_key: sup_ep03
presenter: Ada
version: "v4.0 rewrite draft, 22 Dec 2026"
clearance: public
standard: "SCAITECHS Video Visual Standard v3 (cue format of MAS92_Ep00_SceneCues_v3.1)"
next: "Worked Example: Escalating a Data Corruption Issue in IBM Maximo 7.6.1.x"
identity: {motif: "thin bar-chart columns as wallpaper", hook_style: "KPI tile crashes from 94% to 41%, glass-crack effect", chapter_card: "bar drops into place", accent: "#F2A93B amber", hero_diagram: "S31 waterfall 94.1% -> 44.4% -> 41.0% and back to 94.1%"}
parts: {1: ["0", "0B", "1"], 2: ["2", "3"], 3: ["4", "5"], 4: ["6"], 5: ["7"], 6: ["8", "9"]}
---

# Worked Example: A Month-End KPI Failure in MRI Evolution and Microsoft Power BI

**Series:** Support and Hypercare. **Presenter:** Ada (AI-generated, labelled on screen). Challenger lines use the placeholder `CHALLENGER` (no voice chosen).
**Setting (synthetic, generalised in v4):** the in-house property team of a fictional retail group, 180 stores, MRI Evolution for helpdesk and planned tasks, a monthly property performance pack to the operations board built in Microsoft Power BI. No customer contract and no outsourced provider in the story.
**Accent:** amber #F2A93B on deep navy #0B1726; KPI red #C62828, reconciled green #2E9E5B. Mock screens only, labelled "Mock-up". SQL and DAX panels labelled "Illustrative, adapt to your model". Photos: Pexels or Pixabay only.
**Video vs article:** the three SQL queries appear on screen for a few seconds each but are not read aloud; full text and the SQL SERVER, ORACLE and DB2 date handling are in the article.

## Visual families (addendum 22 Dec 01:40)
- Every scene cue carries `family=drawn | photo | slide`. drawn = new v3 engine scenes; photo = real stock photo or B-roll with slow Ken Burns (no identifiable faces, no logos), each with `query=` (stock search) and `fallback=` (drawn illustration if no licence-safe image is found); slide = version-1-style multi-box slide, animated (boxes enter one by one, highlight moves, boxes slide or scale).
- Never more than 2 scenes in a row from one family (chapter wipes and the end card are ignored); at least 8 photo and 6 slide scenes. `[ADA ON SCREEN]` presenter shots tagged photo sit Ada's PiP over a real photo plate.

---

## 0. Hook

[[T01 hook_burst | id=S01 | style=kpi_crash | text="94% → 41%" | broll="Drawn plate: retail store back office at night, one laptop open with a glowing dashboard, shelves blurred" | kw="store back office laptop night; retail stockroom desk" | src="Pexels or Pixabay" | motion="a KPI tile shows 94%, cracks and falls to 41% on the first beat; red glow; board-meeting chip '10:00 tomorrow' drops in" | beats=0.6;1.4;2.4;3.4 | sfx=whoosh | family=drawn]]
**ADA:** Forty-one per cent. Last month it was ninety-four. The board meets at ten tomorrow morning.
[[TS title_slide | id=S02 | text="A Month-End KPI Failure" | series="Support and Hypercare" | subtitle="MRI Evolution and Microsoft Power BI, worked example" | motion="title drops in as a bar settling on a chart" | beats=0.8;1.8 | family=drawn]]
And every screen in the system is working.

## 0B. Roadmap

[[T02 presenter | id=S03 | slot=[ADA ON SCREEN] | layout=Ada PiP over a real photo plate (store back office, laptop glow, night); the cracked KPI tile on the right | lower_third="Ada, AI-generated presenter, SCAITECHS Academy" | text="AI-generated presenter" | motion="gentle push-in" | beats=0.5;4.0 | family=photo | query="store back office laptop night" | fallback="drawn v3 line illustration of the same subject (store back office laptop night), slow parallax; caption: AI-generated presenter"]]
**ADA:** I'm Ada, an AI-generated presenter. This is a synthetic worked example, start to finish: the first call, the cause, the arithmetic that proves it, and the changes that stop it happening again.
[[T14 timeline | id=S04 | text="One day, one KPI" | steps="Protect the deadline; Level one; The missing target; Read-only proof; Why 94 became 41; Reconcile, then release; Root cause; Three months later" | motion="roadmap line draws as a working-day clock from 08:40 to 15:00; eight milestones pop" | beats=0.5;1.0;1.5;2.0;2.5;3.0;3.5;4.0 | family=slide | slide_style="v1 multi-box slide, animated: boxes enter one by one, highlight moves to the item being spoken, boxes slide or scale"]]
We'll protect the deadline, follow level one, find the missing target, prove it with read-only queries, check the arithmetic, release a reconciled figure, and fix the root cause. There are two causes, and the second is one most teams would miss.

## 1. Protect the deadline

[[CW chapter_wipe | id=S05 | chapter=1 | text="Protect the deadline" | hold=0.6 | sfx=whoosh | motion="0.6 s bar-drop wipe; chapter bar updates" | family=drawn]]
[[PH photo | id=S06 | text="180 stores. One pack. Working day 2." | tag="Synthetic example" | photo="Full-bleed: shopping street at early morning, shutters half up, no shop names or logos readable" | kw="shopping street early morning shutters; high street dawn" | src="Pexels or Pixabay" | motion="Ken Burns 100 to 107%" | beats=1.0;5.0 | family=photo | query="shopping street early morning shutters" | fallback="drawn v3 line illustration of the same subject (shopping street at early morning, shutters half up, no shop names or logos readable), slow parallax; caption: 180 stores. One pack. Working day 2."]]
**ADA:** Our synthetic setting is the in-house property team of a retail group with a hundred and eighty stores. Repairs and planned checks run in MRI Evolution.
[[KT kinetic | id=S06b | text="Judged by people outside the system." | motion="a row of board-member silhouettes appears behind the words" | sfx=tick | family=drawn]]
Month-end is when the system is judged by people who never log in.
[[T04 architecture | id=S07 | text="Where the number comes from" | nodes="MRI Evolution tasks; Nightly reporting extract; Power BI semantic model; Target lookup (hand-kept); Property performance pack" | motion="pipeline draws node by node; the hand-kept lookup sits off to the side with a small 'manual' tag" | beats=1.0;2.0;3.0;4.0;5.0 | family=slide | slide_style="v1 multi-box slide, animated: boxes enter one by one, highlight moves to the item being spoken, boxes slide or scale"]]
Here, every night, an extract feeds a Microsoft Power BI model, and on working day two a property performance pack goes to the operations board, for its meeting on day three. Its headline measure: tasks completed within target. Reports like this are fragile by design. They join tasks, stores, categories and targets, some of those lookups live outside the platform, and they run against a fixed date.
[[T08 metric | id=S08 | text="This morning" | motion="counters: usual range 92% to 96%; this month 41% in red; board meeting in 25 hours" | beats=1.0;2.5;4.0 | sfx=tick | family=slide | slide_style="v1 multi-box slide, animated: boxes enter one by one, highlight moves to the item being spoken, boxes slide or scale"]]
The usual range is ninety-two to ninety-six. This morning, the head of property operations opens the pack and sees forty-one.
[[T15 challenger | id=S09 | who=CHALLENGER | text="The board sees it tomorrow. Isn't that a P1?" | motion="question card from the right; music dips" | family=drawn]]
**CHALLENGER:** The board sees it tomorrow. Surely that's a P1?
[[T03 pip | id=S10 | pip=Ada | main="priority ladder P1 to P4; the marker settles on P2 with the label 'key deliverable failing on its due date'" | text="P2, and the reason is written down" | motion="Ada PiP lower right" | beats=1.0;5.0;9.0 | family=drawn]]
**ADA:** It's a P2. The platform works and stores are being looked after normally. But a key deliverable is failing on its due date, with no acceptable workaround. That's the textbook P2, and the reason goes on the ticket.
[[T05 migration_path | id=S11 | text="Two tracks from the first hour" | steps="Deadline track: holding message; Diagnosis track: no pressure to guess; 13:00 decision point" | motion="two lanes draw side by side; a vertical line drops at 13:00 where they meet" | beats=1.0;3.0;5.0;7.0 | family=slide | slide_style="v1 multi-box slide, animated: boxes enter one by one, highlight moves to the item being spoken, boxes slide or scale"]]
A good P2 response splits into two tracks in the first hour. On the deadline track, the head of property sends the board secretary a three-sentence holding message. On the diagnosis track, support finds the cause with no pressure to publish a guess.
[[T07 comparison | id=S12 | text="The holding message" | left="'One figure is being validated against the source system.'" | right="'The pack follows this afternoon. Nothing is needed from you.'" | motion="message card types out; 'no causes, no blame' stamp lands" | beats=1.0;4.0;7.0 | family=slide | slide_style="v1 multi-box slide, animated: boxes enter one by one, highlight moves to the item being spoken, boxes slide or scale"]]
One figure is being validated against the source system. The pack will follow this afternoon. Nothing is needed from the board. It names no cause, because none is known yet.
[[KT kinetic | id=S13 | text="One decision at 13:00." | motion="a clock hand sweeps to 1 o'clock; words punch" | sfx=tick | family=drawn]]
And both tracks agree one decision point, at one o'clock.
[[T06 matrix | id=S14 | text="At 13:00, the service owner chooses" | cols="When" | rows="Release the reconciled pack; Release with the measure marked under review" | motion="two rows build; a red 'rushed number at 11:00' option appears and is struck out" | beats=1.0;3.0;5.0 | family=drawn]]
At one, the service owner chooses: release a reconciled pack, or release it with that measure clearly marked as under review. What the decision point prevents is the worst outcome: a rushed number at eleven that has to be corrected again at four.

## 2. Level one in thirty-five minutes

[[CW chapter_wipe | id=S15 | chapter=2 | text="Level one in thirty-five minutes" | hold=0.6 | sfx=whoosh | motion="0.6 s bar-drop wipe; chapter bar updates" | family=drawn]]
[[T13 checklist | id=S16 | text="35 minutes, four moves" | items="Rule out the obvious; Collect evidence; Ask what changed; Route with the clue first" | motion="items tick as spoken; a stopwatch runs to 35:00" | sfx=tick | beats=1.0;3.0;5.0;7.0 | family=slide | slide_style="v1 multi-box slide, animated: boxes enter one by one, highlight moves to the item being spoken, boxes slide or scale"]]
**ADA:** Level one made four useful moves in thirty-five minutes.
[[T12 code | id=S17 | text="Refresh history (mock-up)" | lang=text | label="Mock-up" | motion="refresh history panel; the 02:14 'Completed' row highlights green" | family=slide | slide_style="v1 multi-box slide, animated: boxes enter one by one, highlight moves to the item being spoken, boxes slide or scale"]]
First, rule out the obvious. Refresh history showed a successful scheduled refresh at fourteen minutes past two.
[[PH photo | id=P01 | text="Not a refresh failure" | photo="Full-bleed real photo: server room aisle blue lights; no identifiable faces, no logos" | kw="server room aisle blue lights" | src="Pexels or Pixabay" | motion="Ken Burns 100 to 107%" | beats=1.0;4.0 | family=photo | query="server room aisle blue lights" | fallback="drawn: a green refresh tick on a server icon"]]
So this wasn't a refresh failure.
[[T04 architecture | id=S18 | text="The evidence log" | nodes="Screenshot with filters visible; Refresh history entry; Last month's issued pack: 94.6%; Change notes" | motion="four evidence cards file into a log, each time-stamped" | beats=1.0;2.5;4.0;5.5 | family=slide | slide_style="v1 multi-box slide, animated: boxes enter one by one, highlight moves to the item being spoken, boxes slide or scale"]]
Second, collect evidence into a log: a screenshot of the measure with its filters visible, the refresh entry, and last month's issued pack at ninety-four point six per cent.
[[KT kinetic | id=S19 | text="What changed this month?" | motion="the question types; a calendar page flips to the 1st and glows" | sfx=tick | family=drawn]]
Third, ask what changed. The answer came straight back.
[[PH photo | id=S20 | text="New task category, from the 1st" | photo="Full-bleed: illuminated green emergency exit sign above a corridor door in a store, no brand" | kw="emergency exit sign corridor; fire exit sign green" | src="Pexels or Pixabay" | motion="slow push-in towards the sign" | beats=1.0;5.0 | family=photo | query="emergency exit sign corridor" | fallback="drawn v3 line illustration of the same subject (illuminated green emergency exit sign above a corridor door in a store, no brand), slow parallax; caption: New task category, from the 1st"]]
On the first of the month, the team had moved its escape-route checks off paper and into MRI Evolution, as a new task category. Three checks a week, in every store.
[[T11 pitfall | id=S21 | text="'Report shows wrong %'" | fix="'New category from the 1st. KPI 41% vs 92-96%. Refresh OK at 02:14.'" | motion="weak first line wobbles; strong first line slides in with the clue first" | beats=1.0;4.0;8.0 | family=drawn]]
Notice what level one didn't do: it didn't try to fix anything. Fourth, route it, with that new category in the very first line of the ticket. The next person reads the first line and decides where to look. Put the clue there. The evidence log travels with the ticket, and later becomes the appendix of the root cause note.

## 3. The missing target

[[CW chapter_wipe | id=S22 | chapter=3 | text="The missing target" | hold=0.6 | sfx=whoosh | motion="0.6 s bar-drop wipe; chapter bar updates" | family=drawn]]
[[T03 pip | id=S23 | pip=Ada | main="mock task list for the new category: tasks raised, completed, most within 24 hours" | text="The platform was fine" | tag="Mock-up" | motion="Ada PiP lower left; rows scroll; green ticks" | beats=1.0;5.0 | family=drawn]]
**ADA:** Level two checked the platform first. The new category was set up correctly, tasks were raised and completed, and most were finished well inside their time.
[[T04 architecture | id=S24 | text="The lookup nobody updated" | nodes="Tasks; Category; Target lookup (hand-kept); Measure" | motion="relationship lines draw; the new category's line to the lookup snaps and dangles; its rows turn grey" | beats=1.0;2.5;4.0;5.5 | family=slide | slide_style="v1 multi-box slide, animated: boxes enter one by one, highlight moves to the item being spoken, boxes slide or scale"]]
So level three opened the semantic model. Each task's target comes from a lookup table of categories and target hours, kept by hand by the reporting team, outside the platform. The new category wasn't in it.
[[T12 code | id=S25 | text="Fragile measure (illustrative DAX)" | lang=dax | label="Illustrative, adapt to your model" | motion="DAX types in; the RELATED target highlights amber; a blank target turns the comparison red" | beats=1.0;5.0;9.0 | family=slide | slide_style="v1 multi-box slide, animated: boxes enter one by one, highlight moves to the item being spoken, boxes slide or scale"]]
So its tasks had no target, and the measure compared hours taken with a blank.
[[PH photo | id=P02 | text="Blank means late" | photo="Full-bleed real photo: empty clipboard with checklist on desk; no identifiable faces, no logos" | kw="empty clipboard with checklist on desk" | src="Pexels or Pixabay" | motion="Ken Burns 100 to 107%" | beats=1.0;4.0 | family=photo | query="empty clipboard with checklist on desk" | fallback="drawn: an empty target cell turning red"]]
A blank target behaved like zero, so every one of those tasks counted as late.
[[T07 comparison | id=S26 | text="Fragile vs robust" | left="Blank target → silent fail (or pass)" | right="Blank target → left out of the %, counted on its own" | motion="split screen; left output 41%; right output 94.1% plus a red 'no target: 2,300' chip" | beats=1.0;4.0;7.0 | family=slide | slide_style="v1 multi-box slide, animated: boxes enter one by one, highlight moves to the item being spoken, boxes slide or scale"]]
The robust pattern keeps a missing target blank, leaves that task out of the percentage, and counts it separately, where everyone can see it. Test your own measures with a category that has no target, because blank handling depends on the expression and the data types.
[[KT kinetic | id=S27 | text="Refreshed. Still wrong." | motion="green 'refresh succeeded' tick, then a red cross stamps beside it" | sfx=tick | family=drawn]]
And notice: the refresh succeeded.
[[PH photo | id=S27b | text="Delivered is not correct" | photo="Full-bleed: delivery van at a store loading bay at dawn, no logos, no people" | kw="loading bay van dawn; delivery truck dock" | src="Pexels or Pixabay" | motion="Ken Burns 100 to 106%" | beats=1.0;4.0 | family=photo | query="loading bay van dawn" | fallback="drawn v3 line illustration of the same subject (delivery van at a store loading bay at dawn, no logos, no people), slow parallax; caption: Delivered is not correct"]]
A refresh is like a delivery arriving on time. It proves the data turned up. It doesn't prove the logic still fits what turned up.

## 4. Read-only proof

[[CW chapter_wipe | id=S28 | chapter=4 | text="Read-only proof" | hold=0.6 | sfx=whoosh | motion="0.6 s bar-drop wipe; chapter bar updates" | family=drawn]]
[[T12 code | id=S29 | text="Three read-only queries" | lang=sql | label="Illustrative, adapt to your extract" | motion="three query cards fan out: headline rebuilt with separate counts; categories with no target; completions awaiting approval; each shows its one-line result" | beats=1.0;3.5;6.0 | family=slide | slide_style="v1 multi-box slide, animated: boxes enter one by one, highlight moves to the item being spoken, boxes slide or scale"]]
**ADA:** Level three proved the cause with three read-only queries on the nightly reporting copy, never the live system, so diagnosis could never make anything worse. The first rebuilt the headline with separate counts: completed, within target, no target, and awaiting approval. The second listed categories with no matching target. One row: the new category, two thousand three hundred tasks.
[[KT kinetic | id=S29b | text="First day in. Next one out." | motion="a date bracket draws: [1st ... 1st of next month)" | sfx=tick | family=drawn]]
Note the range: from the first, up to but not including the next first.
[[PH photo | id=S29c | text="Half-open ranges lose nothing" | photo="Full-bleed: wall clock at 23:59 beside a dark store window, no logos" | kw="clock midnight dark window; clock 23:59" | src="Pexels or Pixabay" | motion="slow push-in; second hand ticks past midnight" | beats=1.0;4.0 | family=photo | query="clock midnight dark window" | fallback="drawn v3 line illustration of the same subject (wall clock at 23:59 beside a dark store window, no logos), slow parallax; caption: Half-open ranges lose nothing"]]
That half-open range means a task completed at eleven fifty-nine on the last evening is never lost, whatever the time format. The article shows it for SQL SERVER, ORACLE and DB2.
[[T09 chart | id=S30 | text="A second, smaller cause" | motion="bar for approvals by hour on the due date: 146 completions approved between 08:00 and 10:00, after the 02:00 extract line" | beats=1.0;3.0;5.0 | family=slide | slide_style="v1 multi-box slide, animated: boxes enter one by one, highlight moves to the item being spoken, boxes slide or scale"]]
The third found something else. A hundred and forty-six completions in the old categories, all finished on the last day of the month, were approved by area supervisors between eight and ten on the due date. The extract ran at two. The model only scores approved tasks as within target.

## 5. Why 94 became 41

[[CW chapter_wipe | id=S30b | chapter=5 | text="Why 94 became 41" | hold=0.6 | sfx=whoosh | motion="0.6 s bar-drop wipe; chapter bar updates" | family=drawn]]
[[T05 migration_path | id=S31 | text="The waterfall" | steps="Old categories: 1,930 / 2,050 = 94.1%; Add 2,300 tasks with no target: 1,930 / 4,350 = 44.4%; Remove 146 late approvals: 1,784 / 4,350 = 41.0%" | motion="waterfall: a bar at 94.1 drops to 44.4 as the grey block of 2,300 lands, then steps to 41.0 as 146 slide out; each label counts up" | beats=1.0;3.5;6.0;8.5;11.0 | family=drawn]]
**ADA:** Now the arithmetic, because a cause should explain the whole gap, not just its direction. The month had four thousand three hundred and fifty completed tasks. The old categories had two thousand and fifty, and nineteen hundred and thirty were within target. That's ninety-four per cent, which is normal.
[[+ step=2 | text="+ 2,300 with no target → 44.4%"]]
Add two thousand three hundred tasks scored as failures, and the same nineteen hundred and thirty out of four thousand three hundred and fifty is about forty-four per cent.
[[+ step=3 | text="− 146 late approvals → 41.0%"]]
Take away the hundred and forty-six that weren't yet approved, and seventeen hundred and eighty-four out of four thousand three hundred and fifty is forty-one per cent. Exactly the figure on the dashboard.
[[PH photo | id=P03 | text="The new checks were fine" | photo="Full-bleed real photo: green fire exit sign over corridor door; no identifiable faces, no logos" | kw="green fire exit sign over corridor door" | src="Pexels or Pixabay" | motion="Ken Burns 100 to 107%" | beats=1.0;4.0 | family=photo | query="green fire exit sign over corridor door" | fallback="drawn: escape-route icon with a green 94% badge"]]
And the new checks themselves were fine: two thousand one hundred and sixty-five of the two thousand three hundred were within target, also about ninety-four per cent.
[[T15 challenger | id=S32 | who=CHALLENGER | text="You found the cause. Why do the maths?" | motion="card slides up from the bottom" | family=drawn]]
**CHALLENGER:** Once you've found the cause, why bother with the arithmetic?
[[T02 presenter | id=S33 | slot=[ADA ON SCREEN] | layout=full frame; the waterfall closes to zero beside Ada | text="If it doesn't close, keep looking" | motion="slow push-in" | beats=1.0;5.0 | family=drawn]]
**ADA:** Because if the numbers hadn't closed, there'd be a second problem still hiding, and the corrected pack would be wrong again. Here, two causes explain every point of the gap.

## 6. Reconcile, then release

[[CW chapter_wipe | id=S34 | chapter=6 | text="Reconcile, then release" | hold=0.6 | sfx=whoosh | motion="0.6 s bar-drop wipe; chapter bar updates" | family=drawn]]
[[PH photo | id=S35 | text="Authority first" | photo="Full-bleed: hand signing a printed form on a desk, face not visible" | kw="signing document hand desk; signature form" | src="Pexels or Pixabay" | motion="Ken Burns 100 to 106%" | beats=1.0;5.0 | family=photo | query="signing document hand desk" | fallback="drawn v3 line illustration of the same subject (hand signing a printed form on a desk, face not visible), slow parallax; caption: Authority first"]]
**ADA:** Before touching anything, the head of property confirmed the target for escape-route checks in writing. That gave level three the authority to change a lookup behind a board measure.
[[T08 metric | id=S36 | text="After the fix and a new extract" | motion="counter climbs 41.0% → 94.1%; caption '4,095 of 4,350'" | beats=1.0;3.0 | sfx=tick | family=slide | slide_style="v1 multi-box slide, animated: boxes enter one by one, highlight moves to the item being spoken, boxes slide or scale"]]
The lookup was updated, the extract was run again to pick up the late approvals, the model was refreshed, and the measure read ninety-four point one per cent: four thousand and ninety-five out of four thousand three hundred and fifty.
[[KT kinetic | id=S36b | text="Reconcile before you release." | motion="a 'send' button greys out until three ticks appear" | sfx=tick | family=drawn]]
But it still wasn't released.
[[T13 checklist | id=S37 | text="Three checks before release" | items="A: direct count from the reporting store; B: Power BI measure after refresh; C: old categories unchanged; No-target count = 0" | motion="items tick; A and B show identical numbers side by side; C shows a flat line" | sfx=tick | beats=1.0;3.0;5.0;7.0 | family=slide | slide_style="v1 multi-box slide, animated: boxes enter one by one, highlight moves to the item being spoken, boxes slide or scale"]]
First came three checks. A: a direct count from the reporting store. B: the Power BI measure after the refresh. C: the old categories compared with their usual behaviour. A and B matched exactly, C showed nothing else had moved, and the no-target count was zero. Why three? A and B prove the model matches the source. C proves the fix didn't move anything it shouldn't have.
[[T07 comparison | id=S38 | text="The correction note" | left="Five plain sentences" | right="No names. No blame. A check added." | motion="note card types five lines; a 'sent 15:00' stamp" | beats=1.0;4.0;8.0 | family=slide | slide_style="v1 multi-box slide, animated: boxes enter one by one, highlight moves to the item being spoken, boxes slide or scale"]]
The pack went out at three, with a correction note of five plain sentences. The figure was corrected. A new task category hadn't been added to the report's target table. It now has the agreed target. All figures are reconciled with the source system. And a check has been added so it can't recur unnoticed. The note names no person and blames no system.

## 7. Root cause and the health panel

[[CW chapter_wipe | id=S39 | chapter=7 | text="Root cause and the health panel" | hold=0.6 | sfx=whoosh | motion="0.6 s bar-drop wipe; chapter bar updates" | family=drawn]]
[[T04 architecture | id=S40 | text="Five whys, short version" | nodes="KPI wrong; Target missing; Lookup kept by hand; No reporting step in the change checklist; Nothing on the report showed untargeted tasks" | motion="a chain of five boxes drops downward; the last two glow as root causes" | beats=1.0;2.0;3.0;4.0;5.0 | family=drawn]]
**ADA:** The fix closed the ticket. The root cause actions stop the next one. Five whys led to two causes: the change checklist had no reporting step, and nothing on the report showed tasks without a target.
[[T13 checklist | id=S41 | text="Actions, each with an owner" | items="Add 'update reporting lookups' to the change checklist; Derive targets from platform configuration where possible; Close approvals by end of working day 1; Final refresh after approvals close; Refresh alerts to a group mailbox" | motion="items tick; an owner chip lands on each" | sfx=tick | beats=1.0;2.5;4.0;5.5;7.0 | family=slide | slide_style="v1 multi-box slide, animated: boxes enter one by one, highlight moves to the item being spoken, boxes slide or scale"]]
So: add "update reporting lookups" to the change checklist for new categories, sites and cost centres. Derive targets from the platform's own configuration where your release lets you. Close supervisor approvals by the end of working day one, and run the final refresh after that. And send refresh alerts to a group mailbox. Power BI notifies the model owner by default and lets you add recipients; an owner mailbox nobody reads defeats it.
[[T09 chart | id=S42 | text="The data health panel" | motion="panel builds on page one: tasks with no target; unknown store; awaiting approval; negative durations; last refresh; rows vs last month; each tile green, then the first one turns red" | beats=1.0;2.0;3.0;4.0;5.0;6.0 | family=slide | slide_style="v1 multi-box slide, animated: boxes enter one by one, highlight moves to the item being spoken, boxes slide or scale"]]
Above all, add a small data health panel to page one of the pack. Tasks with no target. Tasks on unknown stores. Completions awaiting approval. Negative durations. Last refresh time. Rows against last month. Green means the headline is probably right. Red means nobody sends the pack until someone has looked.
[[+ step=2 | text="Lookup register: report, source, trigger, owner, last checked"]]
Where a hand-kept lookup can't be removed yet, put it on a register: which report uses it, where the true values live, which event must trigger an update, who owns it, and when it was last checked.
[[T15 challenger | id=S43 | who=CHALLENGER | text="Would the panel have caught this one?" | motion="question card from the left; music dips" | family=drawn]]
**CHALLENGER:** Would that panel actually have caught this one?
[[T03 pip | id=S44 | pip=Ada | main="health panel tile 'tasks with no target' counting up day by day: 76, 310, 620, 1,140 on the 15th" | text="1,140 by mid-month" | motion="Ada PiP lower right; counter climbs" | beats=1.0;4.0;8.0 | family=drawn]]
**ADA:** By the fifteenth it would have read eleven hundred and forty tasks with no target, and rising. Two weeks before the deadline, instead of the morning of it.

## 8. Three months later

[[CW chapter_wipe | id=S45 | chapter=8 | text="Three months later" | hold=0.6 | sfx=whoosh | motion="0.6 s bar-drop wipe; chapter bar updates" | family=drawn]]
[[T08 metric | id=S46 | text="One quarter on" | tag="Synthetic example" | motion="three counters: corrections issued 0; packs on working day 2: 3 of 3; hand-kept lookups 4 → 2" | beats=1.0;2.5;4.0 | sfx=tick | family=slide | slide_style="v1 multi-box slide, animated: boxes enter one by one, highlight moves to the item being spoken, boxes slide or scale"]]
**ADA:** Three months later: no corrections issued, the pack out on working day two every month, and the hand-kept lookups down from four to two.
[[PH photo | id=S47 | text="Red at the rehearsal, not on the day" | photo="Full-bleed: new store fit-out, empty shelves and work lights, no branding" | kw="new store fit out empty shelves; shop refit work lights" | src="Pexels or Pixabay" | motion="Ken Burns 100 to 107%" | beats=1.0;5.0 | family=photo | query="new store fit out empty shelves" | fallback="drawn v3 line illustration of the same subject (new store fit-out, empty shelves and work lights, no branding), slow parallax; caption: Red at the rehearsal, not on the day"]]
The panel went red once, at the rehearsal on the twenty-fifth, for a newly opened store. It was fixed before month-end and never reached the board.
[[T14 timeline | id=S47b | text="The month-end runbook" | steps="25th: rehearsal; Compare categories and stores with lookups; WD1: approvals closed; WD2: final refresh, panel, checks, release; WD3: board meets; WD4: ten-minute review" | motion="calendar strip draws; six milestones pop as named" | beats=1.0;2.0;3.0;4.0;5.0;6.0 | family=drawn]]
Month-end now runs to a short runbook. A rehearsal on the twenty-fifth. Categories and stores compared with every lookup. Approvals closed by the end of working day one. The final refresh and checks early on day two, and release the same day. And a ten-minute review after the board has met.
[[T06 matrix | id=S48 | text="Eight questions, in this order" | cols="Ask" | rows="Did it refresh?; Is the row count plausible?; Do totals match source?; Is every reference value matched?; Did reference data change?; Did the report change?; Are dates and time zones consistent?; Wrong for everyone?" | motion="eight rows build quickly; row four glows: 'found it here'" | beats=1.0;2.0;3.0;4.0;5.0;6.0;7.0;8.0 | family=slide | slide_style="v1 multi-box slide, animated: boxes enter one by one, highlight moves to the item being spoken, boxes slide or scale"]]
And for any wrong number, ask the same eight questions in the same order. Did it refresh? Is the row count plausible? Do totals match a direct count from source? Is every reference value matched? Did reference data change? Did the report change? Are dates and time zones consistent? And is it wrong for everyone? Here, question four found it. Without an order, people start at question six and read every measure in the model.
[[+ step=2 | text="Same pattern: any hand-kept list"]]
The same pattern appears wherever a hand-kept list sits between the platform and a report: a store missing from a region list buried in a stored procedure, or response times that double when the clocks change because two date columns use different time zones.

## 9. Close

[[CW chapter_wipe | id=S49 | chapter=9 | text="Close" | hold=0.6 | sfx=whoosh | motion="0.6 s bar-drop wipe; chapter bar updates" | family=drawn]]
[[T02 presenter | id=S50 | slot=[ADA ON SCREEN] | layout=full frame; recap cards beside Ada | text="Key takeaways" | motion="four recap cards stack: Refreshed is not right; Every lookup needs an owner; Health panel on page one; Reconcile before release" | beats=1.0;3.5;6.0;8.5 | family=drawn]]
**ADA:** So: a successful refresh can still be wrong. Every hand-kept lookup needs an owner and a trigger in the change process. Put a health panel on page one. Close the month before the final refresh.
[[PH photo | id=P04 | text="Reconcile, then release" | photo="Full-bleed real photo: empty retail store aisle at night with lights on; no identifiable faces, no logos" | kw="empty retail store aisle at night with lights on" | src="Pexels or Pixabay" | motion="Ken Burns 100 to 107%" | beats=1.0;4.0 | family=photo | query="empty retail store aisle at night with lights on" | fallback="drawn: a send button unlocking after three ticks"]]
And reconcile before you release a corrected figure.
[[T03 pip | id=S51 | pip=Ada | main="the waterfall replays in reverse, 41.0 back to 94.1, all labels green" | text="Explain the whole gap" | motion="Ada PiP lower left" | beats=1.0;5.0;9.0 | family=drawn]]
One thing to try this week: list every hand-kept lookup behind your board reports, and give each one an owner. The article has the queries for SQL SERVER, ORACLE and DB2, the month-end runbook and the lookup register.
[[KT kinetic | id=S52 | text="Next: five records. Or 612?" | motion="a counter flicks from 5 to 612" | sfx=tick | family=drawn]]
Next: five wrong records that turned out to be six hundred and twelve.
[[EC end_card | id=S99 | text="Flavio Negri, Director and Chief Architect, SCAITECHS LTD" | pointers="Article on scaitechs.com; Playlist: Support and Hypercare" | disclaimer="General information only, not professional advice. All organisations, people and figures are synthetic. SCAITECHS LTD accepts no responsibility for errors in calculations, information or advice." | ai_notice="Ada is an AI-generated presenter. The voice is synthetic." | affiliation="SCAITECHS is independent and not affiliated with MRI Software or Microsoft." | motion="end card elements slide in staggered; music rises after the last word" | family=drawn]]
**NARRATION:** Thanks for watching. Ada and her voice are AI-generated, and every example is synthetic. SCAITECHS is independent and not affiliated with MRI Software or Microsoft.

---

## Data payloads (YAML, keyed by scene id)

```yaml
data:
  S08:
    counters:
      - {label: "Usual range", value: "92-96%"}
      - {label: "This month", value: "41%", colour: red}
      - {label: "Board meeting in", value: "25 h"}
  S14:
    columns: ["When"]
    rows:
      - ["Release the reconciled pack", "If checks A, B and C pass by 13:00"]
      - ["Release with the measure marked under review", "If not reconciled by 13:00"]
  S17:   # mock refresh history
    code: |
      Scheduled   02:14   Completed   (4 min 12 s)
      Scheduled   (yesterday) 02:11   Completed
  S25:   # illustrative DAX, fragile pattern
    code: |
      Within Target % =
      DIVIDE (
          COUNTROWS ( FILTER ( Tasks, Tasks[HoursTaken] <= RELATED ( Targets[TargetHours] ) && Tasks[Approved] ) ),
          COUNTROWS ( Tasks )
      )
      -- no matching target: RELATED returns BLANK, compared like 0, so the task counts as late
  S26:   # illustrative DAX, robust pattern
    code: |
      Tasks With Target = COUNTROWS ( FILTER ( Tasks, NOT ISBLANK ( RELATED ( Targets[TargetHours] ) ) ) )
      Within Target =
          COUNTROWS ( FILTER ( Tasks,
              NOT ISBLANK ( RELATED ( Targets[TargetHours] ) )
              && Tasks[HoursTaken] <= RELATED ( Targets[TargetHours] )
              && Tasks[Approved] ) )
      Within Target % = DIVIDE ( [Within Target], [Tasks With Target] )
      Tasks With No Target = COUNTROWS ( FILTER ( Tasks, ISBLANK ( RELATED ( Targets[TargetHours] ) ) ) )
  S29:   # results shown on the three query cards
    code: |
      Q1  completed 4,350 | within target 1,784 | no target 2,300 | awaiting approval 146
      Q2  ESCAPE_ROUTE_CHECK   2,300
      Q3  awaiting approval at extract time: 146 (all completed on the last day)
  S30:
    groups: ["02:00 extract", "06-08", "08-09", "09-10", "after 10"]
    series: [{name: "Late approvals", values: [0, 0, 71, 75, 0]}]
  S31:   # waterfall, every step checked
    steps:
      - {label: "Old categories", num: 1930, den: 2050, pct: 94.1}
      - {label: "+ 2,300 with no target", num: 1930, den: 4350, pct: 44.4}
      - {label: "- 146 late approvals", num: 1784, den: 4350, pct: 41.0}
      - {label: "After lookup fix and approvals", num: 4095, den: 4350, pct: 94.1}
    note: "4,095 = 1,930 (old) + 2,165 of 2,300 escape-route checks within target"
  S36:
    counters:
      - {label: "Within target", value: 4095}
      - {label: "Completed", value: 4350}
      - {label: "KPI", value: "94.1%", colour: green}
  S42:
    tiles: ["Tasks with no target: 0", "Tasks on unknown store: 0", "Awaiting approval: 0 on final refresh", "Negative durations: 0", "Last refresh: within 24 h", "Rows vs last month: within 20%"]
  S44:
    series: [{name: "Tasks with no target", values: [76, 310, 620, 1140]}]
    x: ["2nd", "5th", "9th", "15th"]
  S46:
    counters:
      - {label: "Corrections issued", value: 0}
      - {label: "Packs on working day 2", value: "3 of 3"}
      - {label: "Hand-kept lookups", value: "4 → 2"}
  S48:
    columns: ["Ask"]
    rows: [["1", "Did it refresh, and when?"], ["2", "Is the row count plausible?"], ["3", "Do totals match a direct count from source?"], ["4", "Is every reference value matched?"], ["5", "Did reference data change this month?"], ["6", "Did the report or model change?"], ["7", "Are dates and time zones consistent?"], ["8", "Is it wrong for everyone, or only some users?"]]
```
