---
title: EVO_Ep08 scene cues v4.0 (Visual Standard v3, new engine) — A Power BI Technician Dashboard for MRI Evolution
presenter: Mei (AI-generated presenter; guest from the data and reporting area)
series: MRI Evolution Deep Dives
next: "Client Portals With MRI Evolution Reach"
format: cue grammar of MAS92_Ep00_SceneCues_v3.1.md; "#### Part n" lines mark narration parts and are skipped by the parser.
clearance: public; all organisations, people and figures synthetic
---

# A Power BI Technician Dashboard for MRI Evolution

**Series:** MRI Evolution Deep Dives. **Presenter:** Mei (AI-generated, labelled; the data and reporting presenter, guesting in Ada's series — explained in the first minute). **Challenger:** placeholder "Challenger".
**Episode identity:** opening = an engineer's phone showing one job while a question bubble asks "what's overdue on my list?"; hero diagram = a star schema assembling (jobs fact in the centre, four dimensions) and then a phone layout building tile by tile; signature visual = two users side by side, "view as role", seeing different rows of the same report. Accent: report gold #E8B10E on charcoal #1B1F24 (Mei's area palette). All report visuals are drawn mock-ups labelled "Illustrative build"; no Microsoft or MRI logos.

**Visual families (addendum 22 Dec 01:40):** every scene carries family=drawn | photo | slide (chapter wipes and the end card are family=transition). Never more than two scenes in a row from one family; at least 8 photo/B-roll and 6 slide scenes. Photo scenes carry a stock search query (kw=, Pexels/Pixabay/Unsplash, no faces, no logos) and a fallback drawn illustration (fallback=). Slide scenes are version-1-style multi-box slides, animated (slide_style=). Kinetic scenes tagged photo use the kt_plate layout (words over the photo); PiP scenes tagged photo put the presenter card over the photo backdrop — the engine may need a small change to honour family on those kinds (see report).

## 0. Cold open

#### Part 1
[[T01 hook_burst | id=S01 | text="What's overdue on my list?" | broll="Engineer's hand holding a phone in a corridor at 07:30, screen blurred, toolbag strap on shoulder" | kw="engineer phone corridor morning; technician holding phone toolbag" | src="Pexels or Pixabay" | motion="push-in; a speech bubble pops above the phone; the phone shows a single job card" | beats=0.8;1.8;3.0 | sfx=whoosh | fallback="drawn line-art illustration of: What's overdue on my list?" | family=photo]]
**MEI:** Half past seven, in a plant room corridor. An engineer looks at the phone and asks: what on my list is already late?
[[T07 comparison | id=S02 | text="One job, or the whole list?" | cols="The app; The question" | rows="The job in front of you: excellent / What on my list is late?: no answer" | motion="split: a single crisp job card on the left; twelve ghosted cards with three red flags on the right" | beats=1.0;2.5 | slide_style="version-1 multi-box slide, animated: boxes enter one by one, highlight moves to the item being spoken, boxes slide or scale" | family=slide]]
The app is excellent at the job in front of them. Across all twelve open jobs, it has no answer.
[[TS title_slide | id=S03 | text="A Power BI Technician Dashboard for MRI Evolution" | series="MRI Evolution Deep Dives" | subtitle="Seven questions, one phone, read-only" | motion="title builds as dashboard tiles snapping into a phone frame" | family=drawn]]
I'm Mei, an AI-generated presenter.
[[T02 presenter | id=S04 | slot=[MEI ON SCREEN] | lower_third="Mei · AI-generated presenter · data and reporting" | text="A guest episode from the reporting desk" | motion="presenter card right; Ada's series badge with a small 'guest' tag" | beats=1.5;3.0 | kw="analyst laptop charts" | src="Pexels, Pixabay or Unsplash (no faces, no logos)" | layout_hint="presenter PiP over the photo backdrop, Ken Burns 100 to 106%" | fallback="drawn line-art illustration of: A guest episode from the reporting desk" | family=photo]]
Data and reporting is my usual beat, so Ada has lent me her series for one episode. We're going to build a small Power BI report that answers an engineer's questions in seconds, on a phone, and never writes a single value back into MRI Evolution.

## 0B. The route

[[T14 timeline | id=S05 | text="The build, in order" | steps="Built-in first; Seven questions; The data route; A star model; Measures checked by hand; Security as two users; The phone layout; The pilot" | motion="line draws as a build pipeline; eight milestones pop" | beats=1.0;2.5;4.0;5.5;7.0;8.5;10.0;11.5 | family=drawn]]
**MEI:** Here's how the build runs. First, see what the product already offers. Then seven questions, each with a written definition. A data route that's actually permitted. A star-shaped model. Measures proved with a pencil. Security proved with two logins. A layout made for a phone. And what changed after a month's pilot.

## 1. Built-in first

[[CW chapter_wipe | id=S06 | chapter=1 | text="Built-in first" | hold=0.6 | sfx=whoosh | family=transition]]
[[T07 comparison | id=S07 | text="Three ways to answer the question" | cols="Evolution dashboards and Agora Insights; SSRS reports; Power BI" | rows="Best for: in-product views / scheduled, printable reports / combining sources, phone layouts; Data: live in product / product database / an extract you manage; You own: configuration / report definitions / the whole pipeline" | motion="three columns slide in; a 'try first' badge lands on the left column" | beats=2.0;4.0;6.0 | slide_style="version-1 multi-box slide, animated: boxes enter one by one, highlight moves to the item being spoken, boxes slide or scale" | family=slide]]
**MEI:** Start inside the product. Version seven adds Agora Insights, MRI's dashboards for facilities, assets and the wider portfolio, along with the Agora Assistant. And MRI's own reporting offer is built on S S R S plus its dashboard tool. If any of that answers your engineers within the licence you already pay for, stop here, and save yourself a project. Give it a fair test: put the seven questions you'll hear in a moment to the built-in tools first, and note which ones they answer.
[[T13 checklist | id=S08 | text="Build outside only if…" | items="You already run Power BI for management; You must combine other data; One definition must match existing reports; Phone layouts matter" | motion="items tick" | beats=2.0;4.0;6.0 | slide_style="version-1 multi-box slide, animated: boxes enter one by one, highlight moves to the item being spoken, boxes slide or scale" | family=slide]]
Going outside needs a reason you'd be happy to read out in a meeting. Perhaps Power BI already carries your management reporting. Perhaps you must blend in data Evolution doesn't hold, like overtime or vehicle tracking. Or perhaps a measure has to match an existing report to the decimal place. Record the reason, and test it again at every upgrade, because the product may catch up.
[[KT kinetic | id=S09 | text="Read-only. Always." | motion="a write-back arrow is crossed out" | sfx=tick | family=drawn]]
One rule doesn't bend: read-only.
[[PH photo | id=S10 | text="Jobs are still done in the app" | photo="Full-bleed: engineer completing a job on a phone beside an open boiler, face out of frame" | kw="engineer phone boiler; technician completing work phone" | src="Pexels or Pixabay" | motion="Ken Burns 100 to 106%" | beats=3.5 | fallback="drawn line-art illustration of: Jobs are still done in the app" | family=photo]]
Engineers still accept, update and finish their jobs in the app. This report sits next to it on the home screen. It never replaces it, and nothing typed into it changes a job.

## 2. Seven questions

[[CW chapter_wipe | id=S11 | chapter=2 | text="Seven questions" | hold=0.6 | sfx=whoosh | family=transition]]
[[T08 metric | id=S12 | text="38 engineers · 5 supervisors · 2 workshops" | motion="three counters tick up; a 'version one: 7 questions' chip lands" | beats=3.5;7.0 | family=drawn]]
**MEI:** The synthetic team behind this build: thirty-eight engineers, five supervisors. Two forty-minute workshops, one with each group, and a strict rule: version one answers seven questions, and nothing more.
[[T13 checklist | id=S13 | text="The seven questions" | items="What's on my list?; What's overdue?; Which statutory tasks are due?; How am I doing?; Which assets keep failing?; Who's overloaded? (supervisor); Which jobs are about to breach? (supervisor)" | motion="five engineer questions tick, then two supervisor questions in a different colour" | beats=1.5;3.0;4.5;6.0;7.5;9.0 | slide_style="version-1 multi-box slide, animated: boxes enter one by one, highlight moves to the item being spoken, boxes slide or scale" | family=slide]]
From the engineers: what's on my list today, what's already late, which statutory tasks are coming up, how am I doing, and which kit keeps breaking. From supervisors: who has too much, and which jobs are about to miss their target.
[[T06 matrix | id=S14 | text="Definitions, before Power BI Desktop opens" | cols="Measure; Definition" | rows="Overdue; open, target date before today; First-time fix; no follow-on, no repeat on same asset and problem within 14 days; Repeat failure; 3 or more reactive jobs on an asset in 90 days; Breach watch; next target within 2 hours" | motion="rows type in one by one; a 'same as management reports' stamp lands" | beats=2.0;4.0;6.0;8.0 | slide_style="version-1 multi-box slide, animated: boxes enter one by one, highlight moves to the item being spoken, boxes slide or scale" | family=slide]]
Each question then gets a written meaning, before the first visual is drawn. Late means still open after its target date. Fixed first time means no second visit and no return of the same fault on the same asset inside a fortnight. Keeps breaking means three or more reactive jobs on one asset within ninety days. About to miss means its next target falls within two hours. Every line is copied from the management reporting definitions, so a number on a phone never contradicts a number in a board pack.
[[KT kinetic | id=S14b | text="Meaning before visuals." | motion="a definition card slides under an empty chart frame" | sfx=tick | family=drawn]]
No written meaning, no visual.

## 3. The data route

#### Part 2
[[CW chapter_wipe | id=S15 | chapter=3 | text="The data route" | hold=0.6 | sfx=whoosh | family=transition]]
[[T05 migration_path | id=S16 | text="A route you're allowed to use" | steps="MRI Evolution (hosted); Agreed read-only extract or reporting copy; Staging area with an owner; Power BI dataset; Phone" | motion="pipeline draws left to right; a padlock on the first arrow reads 'agreed with MRI'; an owner badge on staging" | beats=2.0;4.0;6.0;8.0 | family=drawn]]
**MEI:** Next, where the data comes from. You need jobs, assets, locations and engineers, a few times a day. With a hosted service, connecting Power BI straight to the production database is normally off the table, and rightly so. So the route is agreed in writing with MRI and your I T team: a scheduled extract, a reporting copy, or an interface, whichever your contract offers. It lands in a staging area with a named owner, and an alert when a load fails.
[[PH photo | id=S16b | text="Staging: owned and monitored" | photo="Full-bleed: server racks with blue status lights in a data centre aisle, no logos" | kw="server racks blue light data centre; data center aisle" | src="Pexels or Pixabay" | motion="Ken Burns 100 to 106%" | fallback="drawn line-art illustration of: Staging: owned and monitored" | family=photo]]
Staging is also where codes become names, and where every timestamp gets converted, once.
[[T11 pitfall | id=S17 | text="Pitfall: a personal export on someone's laptop" | fix="Fix: a scheduled, owned, monitored route" | motion="a laptop icon with a 'Downloads' folder shakes; flips to a scheduled pipeline with an alert bell" | beats=3.0;6.0 | family=drawn]]
Watch out for the route nobody owns: one analyst exporting a grid every morning by hand. It's reliable right up to their first week off.
[[T09 chart | id=S18 | text="Refreshes per day" | motion="two capacity bars: shared capacity 8 a day, Premium or Fabric 48 a day; two schedule chips drop on them: 2-hourly 07:00-17:00 = 6 (fits), hourly 07:00-18:00 = 12 (needs larger capacity)" | beats=2.0;4.0;6.0 | slide_style="version-1 multi-box slide, animated: boxes enter one by one, highlight moves to the item being spoken, boxes slide or scale" | family=slide]]
Then check the refresh sums against your licence. Microsoft's limit is eight scheduled refreshes a day on shared capacity, and forty-eight on Premium, Premium Per User or Fabric capacity. A refresh every two hours from seven till five is six a day, inside the smaller limit with two in reserve. Every hour from seven till six is twelve, which only the larger capacity allows.
[[T15 challenger | id=S19 | who=CHALLENGER | text="Is two-hourly fresh enough?" | motion="card slides in from the right; music dips" | family=drawn]]
**CHALLENGER:** Data that's up to two hours old, though. Is that good enough?
[[T03 pip | id=S20 | pip=Mei | text="For planning, yes. For emergencies, no." | main="a page header with 'Data as at 10:00 · use the app for live job updates'" | motion="Mei PiP lower right" | beats=2.5;5.0 | kw="power bi style charts monitor blurred" | src="Pexels, Pixabay or Unsplash (no faces, no logos)" | layout_hint="presenter PiP over the photo backdrop, Ken Burns 100 to 106%" | fallback="drawn line-art illustration of: For planning, yes. For emergencies, no." | family=photo]]
**MEI:** To plan a day's work, yes. To handle an emergency, no. So the top of every page shows the time of the last refresh, and one sentence: for live job status, use the app. If a supervisor genuinely needs minute-by-minute status, that's a job for the product's own live views, not for a refreshed report.

## 4. A star model

[[CW chapter_wipe | id=S21 | chapter=4 | text="A star model" | hold=0.6 | sfx=whoosh | family=transition]]
[[T04 architecture | id=S22 | text="One fact, four dimensions" | motion="jobs fact table in the centre (93,366 rows); dimensions snap in around it one by one: sites, assets, engineers, calendar; one-way filter arrows draw from each; a small 'refresh stamp' table docks last" | beats=1.5;3.0;4.5;6.0;7.5 | family=drawn]]
**MEI:** Now the model. Put one jobs table at the centre, one row per job; our synthetic year has about ninety-three thousand of them. Around it go four lookup tables: sites, assets, engineers and dates. Each one filters jobs, and the filter only ever flows one way.
[[T07 comparison | id=S23 | text="One-way vs both-way filters" | cols="One-way; Both ways" | rows="Security: easy to reason about / surprising leaks; Speed: predictable / slower; Maintenance: simple / fragile" | motion="split screen; the right side shows arrows looping back" | beats=2.0;4.0 | slide_style="version-1 multi-box slide, animated: boxes enter one by one, highlight moves to the item being spoken, boxes slide or scale" | family=slide]]
Two-way filters are tempting, and they cause the hardest problems you'll meet: security rules that leak in surprising ways, and pages that slow down for no obvious reason. Two small additions earn their place. A one-row table written at every refresh, so each page can say how old its data is. And a proper date table, with weeks that start on Monday, matching how supervisors plan.
[[PH photo | id=S24 | text="Eleven jobs you can check with a pencil" | photo="Full-bleed: printed table with a pencil and a calculator on a desk, numbers unreadable" | kw="pencil calculator printed table; checking figures by hand desk" | src="Pexels or Unsplash" | motion="Ken Burns 100 to 107%" | beats=3.5;7.0;10.5;14.0;17.5 | fallback="drawn line-art illustration of: Eleven jobs you can check with a pencil" | family=photo]]
Before writing a single measure, make a test set you can check on paper: eleven invented jobs, frozen at midday on a Wednesday. Two engineers. A lift with history. A pump whose fault came back. An urgent job about to run out of time. Tiny, but full of the cases that break measures.
[[KT kinetic | id=S24b | text="Eleven jobs. One pencil." | motion="pencil ticks eleven small rows" | sfx=tick | family=drawn]]
Small test sets find big mistakes, and you keep them forever.

## 5. Measures, checked by hand

[[CW chapter_wipe | id=S25 | chapter=5 | text="Measures, checked by hand" | hold=0.6 | sfx=whoosh | family=transition]]
[[T12 code | id=S26 | text="Overdue (illustrative DAX)" | lang=dax | motion="measure types in; REMOVEFILTERS on the calendar highlights; result card shows 1 for engineer one" | label="Illustrative build" | beats=2.0;4.0;6.0 | family=drawn]]
**MEI:** The first measure counts late jobs: open, with a target date before today. It deliberately ignores the page's date filter, because a late job is late whichever week you happen to be looking at.
[[T09 chart | id=S27 | text="Only targets that have passed count" | motion="hourly line of response compliance: without the rule it starts the morning at 97% and sinks to 89%; with the rule it holds flat near 90%" | tag="Synthetic example" | beats=2.0;4.0;6.0 | slide_style="version-1 multi-box slide, animated: boxes enter one by one, highlight moves to the item being spoken, boxes slide or scale" | family=slide]]
Response compliance needs more care. Count only jobs whose target time has already passed. Otherwise every morning a crop of early arrivals, not yet due, inflates the figure, and it sinks back by the afternoon. The breach watch measure works the other way round: open jobs whose next target falls in the coming two hours, sorted soonest first.
[[T06 matrix | id=S28 | text="Engineer one: by hand vs by measure" | cols="Measure; By hand; Report" | rows="Open; 4; 4; Overdue; 1; 1; Due today; 1; 1; Response compliance; 3 of 4 = 75%; 75%; First-time fix; 3 of 5 = 60%; 60%; Repeat-failure assets; 1 (the lift); 1" | motion="two columns fill; ticks land row by row" | beats=1.5;3.0;4.5;6.0;7.5 | slide_style="version-1 multi-box slide, animated: boxes enter one by one, highlight moves to the item being spoken, boxes slide or scale" | family=slide]]
Then the step most builds skip: compare the report with a pencil. Engineer one has four open jobs: one late, one due today. Four targets have passed, three were met, so seventy-five per cent. Five reactive jobs are finished, but the pump's fault returned within a week and the lift needed a second visit, so three of five were fixed first time: sixty per cent. One asset keeps breaking: the lift. If any figure in the report disagrees with the pencil, the report is wrong until proved otherwise.
[[T15 challenger | id=S29 | who=CHALLENGER | text="What about time zones? We're in the UK." | motion="card slides in from the left; music dips" | family=drawn]]
**CHALLENGER:** We're in the UK. Do time zones even matter?
[[T08 metric | id=S30 | text="90.33% vs 90.24% · 42 jobs" | motion="two counters for the same year: management report 90.33%, dashboard 90.24%; a 42-job slice labelled '23:00-00:00 in summer' highlights" | beats=2.0;4.0;6.0 | tag="Synthetic example" | slide_style="version-1 multi-box slide, animated: boxes enter one by one, highlight moves to the item being spoken, boxes slide or scale" | family=slide]]
**MEI:** More than you'd expect. The Power BI service evaluates today and now in U T C. During British Summer Time, someone opening the report at twenty-five to one in the morning is still in yesterday, as far as the measures are concerned. Our synthetic year showed it: the management report said ninety point three per cent, the first version of the dashboard ninety point two. The gap was forty-two jobs with targets in the last hour of summer evenings.
[[KT kinetic | id=S31 | text="Convert once. In staging." | motion="UTC clock and UK clock merge into one" | sfx=tick | family=drawn]]
Convert every timestamp once, in staging. Compare UK times with a UK clock, never the service's own, and test both clock-change weekends.

## 6. Security, tested as two people

#### Part 3
[[CW chapter_wipe | id=S32 | chapter=6 | text="Security, tested as two people" | hold=0.6 | sfx=whoosh | family=transition]]
[[T04 architecture | id=S33 | text="Dynamic row-level security" | motion="signed-in user's email flows into the engineers table; the filter travels along the relationship to jobs; a supervisor path filters by the supervisor column instead" | beats=2.0;4.0;6.0 | family=drawn]]
**MEI:** Who sees what is the job of row-level security. The usual dynamic design reads the identity of whoever is signed in, keeps only their row in the engineers table, and the relationship passes that restriction on to their jobs. Supervisors get a second rule that filters on the supervisor column, so they see their whole team.
[[T07 comparison | id=S34 | text="View as role: two users" | cols="Engineer seven; Their supervisor" | rows="Open jobs visible: 1 / 5 across the team; Team average: yes / yes; Colleagues' names: no / yes" | motion="split screen; the same report page renders twice with different rows" | beats=2.0;4.0;6.0 | slide_style="version-1 multi-box slide, animated: boxes enter one by one, highlight moves to the item being spoken, boxes slide or scale" | family=slide]]
Prove it with two logins before anyone else gets access. Power BI Desktop's view as role lets you become engineer seven: one open job. Then become their supervisor: five open jobs across the team.
[[T11 pitfall | id=S35 | text="Pitfall: everyone added as workspace members" | fix="Fix: publish an app; users as viewers only" | motion="43 user icons enter a workspace and suddenly see everything; they move out into an app audience and the view narrows" | beats=3.0;6.0 | tag="Synthetic example" | family=drawn]]
Now the line that catches experienced teams. These rules only restrict people who are viewers. A synthetic team gave all forty-three users workspace membership to save time, and every engineer could read every colleague's figures. Share it as an app, give users viewer access, and keep the workspace for the handful who build and maintain it.
[[T03 pip | id=S36 | pip=Mei | text="Team averages without names" | main="a small team table, secured by team, feeds a 'team average' card; no individual rows" | motion="Mei PiP lower left" | beats=2.5;5.0 | family=drawn]]
Next, engineers asked to compare themselves with the team. But a team average built from secured rows is just their own figure again. The answer was a tiny summary table of team results, secured by team: the average is visible to everyone, and no individual's numbers are.
[[PH photo | id=S36b | text="Supervisors by group, not by hand" | photo="Full-bleed: team noticeboard with rota sheets in a workshop office, names unreadable" | kw="workshop noticeboard rota; office noticeboard papers" | src="Pexels or Unsplash" | motion="Ken Burns 100 to 106%" | beats=3.5;7.0;10.5;14.0 | fallback="drawn line-art illustration of: Supervisors by group, not by hand" | family=photo]]
Keep the people mapping in one place: the engineers table holds each person's sign-in name and supervisor, maintained from the same source as the job data. When someone joins or moves team, the next refresh fixes their access, and nobody edits security by hand.

## 7. The phone layout and the pilot

[[CW chapter_wipe | id=S37 | chapter=7 | text="The phone layout and the pilot" | hold=0.6 | sfx=whoosh | family=transition]]
[[T10 timeline | id=S38 | text="Building 'My work today' for the phone" | steps="Data-as-at banner; Overdue and due-today cards; Job list by priority then target time; Site, room, asset on each row; Tap address to open maps" | motion="phone frame fills top to bottom, tile by tile" | beats=1.5;3.0;4.5;6.0;7.5 | family=drawn]]
**MEI:** Then the phone. Microsoft's guidance for mobile layouts is short: the most important visuals go first, only cards, K P Is and buttons may sit side by side, and nothing smaller than nine-point text. Design each phone page alongside its desktop page from the start. On the today page, jobs sort by priority and then by target time, and every row carries the site, the room and the asset. One small touch the pilot loved: tapping the address opens the phone's maps app.
[[KT kinetic | id=S38b | text="Phone first. Not squeezed." | motion="a desktop page tries to shrink into a phone and is replaced by a purpose-built layout" | sfx=tick | family=drawn]]
Designed for the phone, not squeezed onto it.
[[T09 chart | id=SR1 | text="Today page: seconds to ready on a phone (synthetic)" | motion="chart_duo: jobs table 4.1 s before, 0.8 s after; a five-second budget line across the chart" | beats=2.0;4.0;6.0 | tag="Synthetic example" | slide_style="version-1 multi-box slide, animated: boxes enter one by one, highlight moves to the item being spoken, boxes slide or scale" | family=slide]]
**MEI:** Then speed. Engineers open this standing in a corridor on a mobile signal, so set a budget: the today page ready in under five seconds. Power BI Desktop's performance analyser times every visual on a page. In our build the jobs table alone took four seconds, because it sorted all ninety-three thousand rows before narrowing them to one engineer's open work.
[[KT kinetic | id=SR2 | text="Filter in the model." | motion="kt_stack: a funnel drops into the model diagram; the table snaps to a handful of rows" | beats=1.2 | sfx=tick | family=drawn]]
**MEI:** The fix was an is-open flag, worked out once in staging.
[[T03 pip | id=SR2b | pip=Mei | text="Under one second" | main="an is-open flag column in staging; the page filter icon; a stopwatch reading 0.8 s; visual count per page shown as small query arrows" | motion="Mei PiP lower left" | beats=2.5;5.0;7.5 | kw="analyst laptop charts" | src="Pexels, Pixabay or Unsplash (no faces, no logos)" | layout_hint="presenter PiP over the photo backdrop, Ken Burns 100 to 106%" | fallback="drawn line-art illustration of: Under one second" | family=photo]]
**MEI:** With a page filter on it, the table was ready in under one second. Fewer visuals help too, because each visual runs its own query. So the phone pages keep only what the seven questions need.
[[T13 checklist | id=SR3 | text="Every change is a release" | items="Publish to a test workspace; Pencil test set still passes; Two-login check; Phone page under five seconds; Update the app" | motion="items tick on the spoken word; a progress ring closes" | beats=2.0;4.0;6.0;8.0;10.0 | slide_style="version-1 multi-box slide, animated: boxes enter one by one, highlight moves to the item being spoken, boxes slide or scale" | family=slide]]
**MEI:** And treat every change as a release. Publish to a test workspace first, rerun the pencil test set and the two-login check, time the phone page, then update the app. It takes twenty minutes, and it's the difference between a report people trust and one they quietly stop opening.
[[PH photo | id=S39 | text="Four pages for engineers, two for supervisors" | photo="Full-bleed: supervisor at a standing desk in a workshop office looking at a tablet, back view" | kw="supervisor tablet workshop office; manager tablet back view" | src="Pexels or Unsplash" | motion="Ken Burns 100 to 106%" | beats=3.5;7.0 | fallback="drawn line-art illustration of: Four pages for engineers, two for supervisors" | family=photo]]
Engineers get four pages: today, statutory work, my performance, and assets that keep failing. Supervisors get two more: team workload, and jobs close to breach. In the pilot, supervisors checked breach watch at ten and at two, and moved work between engineers before targets were missed, not after.
[[T09 chart | id=S40 | text="Pilot: 8 engineers, 4 weeks (synthetic)" | motion="daily-open dots: 7 of 8 engineers open 'today' every morning; then a team line for real-time status updates rises from 68% to 83% over eight weeks" | beats=2.0;4.0;6.0 | tag="Synthetic example" | family=drawn]]
The pilot ran for four weeks with one supervisor and eight engineers. Seven of them opened the today page every single morning. The performance page made people nervous, so team averages were added and the purpose was agreed in writing: coaching, never discipline. Eight weeks after the whole team had it, the share of status changes tapped in real time had gone from sixty-eight per cent to eighty-three.
[[KT kinetic | id=S41 | text="Seen lists stay current." | motion="a tap icon ripples outward into every report tile" | sfx=tick | kw="engineer phone checklist" | src="Pexels, Pixabay or Unsplash (no faces, no logos)" | layout_hint="kt_plate: words over the photo, Ken Burns 100 to 106%" | fallback="drawn line-art illustration of: Seen lists stay current." | family=photo]]
When people can see their own list, they keep it up to date.

## 8. Close

[[CW chapter_wipe | id=S42 | chapter=8 | text="Close" | hold=0.6 | sfx=whoosh | family=transition]]
[[T02 presenter | id=S43 | slot=[MEI ON SCREEN] | text="Recap" | motion="recap card: five takeaways tick in" | beats=1.5;3.0;4.5;6.0 | family=drawn]]
**MEI:** To sum up. Look inside the product first, and keep a written reason for building outside it. Seven questions, one page of meanings. A permitted, owned, read-only data route, refreshed within your capacity. Measures checked against a pencil, at midnight too. Security proved with two logins, and everyone else a viewer.
[[T07 comparison | id=S44 | text="Next: client portals with Reach" | cols="Client sees; Helpdesk sees" | rows="Same job, two views" | motion="teaser: one job card splits into two differently styled views" | beats=2.0 | slide_style="version-1 multi-box slide, animated: boxes enter one by one, highlight moves to the item being spoken, boxes slide or scale" | family=slide]]
Ada's back next time, with client portals in MRI Evolution Reach, and a phone call at ten past four on a Thursday afternoon.
[[PH photo | id=S45 | text="Independent of MRI Software and Microsoft" | photo="Full-bleed: soft-focus office window at dusk with city lights, no logos" | kw="office window dusk city lights blur; evening office bokeh" | src="Pexels or Unsplash" | motion="slow drift; small text block bottom left, no logos" | beats=3.5;7.0;10.5 | fallback="drawn line-art illustration of: Independent of MRI Software and Microsoft" | family=photo]]
MRI Evolution is a product of MRI Software, and Power BI is a Microsoft product. Sky Tecks is independent and not affiliated with either. Examples are synthetic, and nothing here is professional advice.
[[EC end_card | id=S46 | text="Flavio Negri, Director and Chief Architect, SCAITECHS LTD" | contact="info@scaitechs.com" | pointers="Article with the model, every measure and the validation table: scaitechs.com; Playlist: MRI Evolution Deep Dives" | disclaimer="General information only. Examples are synthetic. Validate with Microsoft and MRI Software documentation and your own testing. SCAITECHS LTD accepts no responsibility for errors in calculations, information or advice. MRI Evolution is a product of MRI Software; Power BI is a Microsoft product; SCAITECHS LTD is not affiliated with either." | ai_notice="Mei is an AI-generated presenter. The voice is synthetic." | motion="elements slide in staggered; music rises" | family=transition]]
**MEI:** Thanks for watching.

---

## Data payloads (YAML, keyed by scene id)

```yaml
data:
  S18:
    limits: {shared: 8, premium_ppu_fabric: 48}
    schedules: ["2-hourly 07:00-17:00 = 6", "hourly 07:00-18:00 = 12"]
    source: "Microsoft Learn, Power BI data refresh"
  S26:
    code: |
      Overdue =
      VAR UkToday = [UK Today]
      RETURN CALCULATE (
          COUNTROWS ( Jobs ),
          Jobs[IsOpen] = TRUE (),
          Jobs[TargetDate] < UkToday,
          NOT ISBLANK ( Jobs[TargetDate] ),
          REMOVEFILTERS ( 'Calendar' )
      )
  S27:
    code: |
      Response Compliance % =
      VAR Due = CALCULATE ( COUNTROWS ( Jobs ), Jobs[AttendTargetUtc] <= UTCNOW (), NOT ISBLANK ( Jobs[AttendTargetUtc] ) )
      VAR Met = CALCULATE ( COUNTROWS ( Jobs ), Jobs[AttendTargetUtc] <= UTCNOW (), NOT ISBLANK ( Jobs[AttendTargetUtc] ), Jobs[AttendMet] = TRUE () )
      RETURN DIVIDE ( Met, Due )
  S28:
    engineer_one: {open: 4, overdue: 1, due_today: 1, response: "3/4 = 75%", ftf: "3/5 = 60%", repeat_assets: 1, breach_watch: 1}
  S30:
    jobs_with_passed_targets: 46683
    management_met: 42169
    dashboard_met: 42127
    pct: ["42,169 / 46,683 = 90.33%", "42,127 / 46,683 = 90.24%"]
    difference: "42 jobs with targets between 23:00 and 00:00 UK summer time"
  S33:
    rule: "[Email] = USERPRINCIPALNAME()  -- on the Engineers table; the same role also filters TeamSummary by team"
```
