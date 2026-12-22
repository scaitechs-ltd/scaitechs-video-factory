---
title: "What Good Level 1 to Level 3 Support Looks Like"
series: "Support and Hypercare"
episode_key: sup_ep01
presenter: Ada
version: "v4.0 rewrite draft, 22 Dec 2026"
clearance: public
standard: "SCAITECHS Video Visual Standard v3 (cue format of MAS92_Ep00_SceneCues_v3.1)"
next: "Hypercare After a CAFM or EAM Go-Live"
identity: {motif: "ticket ladder (thin rungs in the background)", hook_style: "cost meter ticking up in dollars", chapter_card: "ladder rung slides up", accent: "#2E7D6B teal", hero_diagram: "S08 cost staircase: one ticket climbing five rungs, meter running"}
parts: {1: ["0", "0B", "1"], 2: ["2"], 3: ["3"], 4: ["4"], 5: ["5", "6"], 6: ["7"]}
---

# What Good Level 1 to Level 3 Support Looks Like

**Series:** Support and Hypercare. **Presenter:** Ada (AI-generated presenter, labelled as AI on screen). Challenger lines use the placeholder `CHALLENGER` (neutral challenger voice).
**Accent:** teal #2E7D6B on deep navy #0B1726; ticket-state colours: open = amber #F2A93B, bounced = red #C62828, resolved = green #2E9E5B. Fonts Inter / JetBrains Mono. No logos, no real product screens (mock screens only, labelled "Mock-up").
**Running device (this episode only):** a cost meter in the top right corner that ticks up every time the synthetic ticket changes hands. It is the episode's identity and does not appear in sibling episodes.

## How to read this file
- Same rules as the Ep00 v3.1 cue file: one cue per line in double square brackets; `[[+ ...]]` is a build step on the first word after it; narration lines follow their cue; data payloads are in the YAML block at the end.
- Every scenario is synthetic and carries the on-screen tag "Synthetic example". Benchmark figures carry their source chip on screen ("MetricNet benchmark, US dollars, IT service desks").
- Photo / B-roll briefs: Pexels or Pixabay only; no logos, no recognisable people, no real sites.

## Visual families (addendum 22 Dec 01:40)
- Every scene cue carries `family=drawn | photo | slide`. drawn = new v3 engine scenes; photo = real stock photo or B-roll with slow Ken Burns (no identifiable faces, no logos), each with `query=` (stock search) and `fallback=` (drawn illustration if no licence-safe image is found); slide = version-1-style multi-box slide, animated (boxes enter one by one, highlight moves, boxes slide or scale).
- Never more than 2 scenes in a row from one family (chapter wipes and the end card are ignored); at least 8 photo and 6 slide scenes. `[ADA ON SCREEN]` presenter shots tagged photo sit Ada's PiP over a real photo plate.

---

## 0. Hook

[[T01 hook_burst | id=S01 | style=meter | text="$22 to log it." | broll="Drawn plate: airport finance office at dusk, runway lights through the window, screens blurred" | kw="airport office dusk; runway lights window" | src="Pexels or Pixabay" | motion="push-in from frame 1; a ticket card drops in; the cost meter appears top right at $22 and ticks on each beat" | beats=0.6;1.4;2.4;3.4 | sfx=whoosh | family=drawn]]
**ADA:** This ticket cost twenty-two dollars to log.
[[+ step=2 | text="$885 to close."]]
By the time it closed, it had cost almost nine hundred.
[[TS title_slide | id=S02 | text="What Good Level 1 to Level 3 Support Looks Like" | series="Support and Hypercare" | subtitle="IBM Maximo, Maximo Application Suite and MRI Evolution" | motion="title slides in on a ladder of five rungs; the ticket card sits on the bottom rung" | beats=0.8;1.8 | family=drawn]]
And nothing in it was hard.

## 0B. Roadmap

[[T02 presenter | id=S03 | slot=[ADA ON SCREEN] | layout=Ada PiP over a real photo plate (open-plan service desk, morning, screens blurred); the ticket card with its meter on the right | lower_third="Ada, AI-generated presenter, SCAITECHS Academy" | text="AI-generated presenter" | motion="gentle push-in; AI label in the corner" | beats=0.5;1.5 | family=photo | query="open plan office service desk morning empty" | fallback="drawn v3 line illustration of the same subject (open plan office service desk morning empty), slow parallax; caption: AI-generated presenter"]]
**ADA:** I'm Ada, an AI-generated presenter. Today we follow one ticket through every level of support, and watch what each level costs.
[[T14 timeline | id=S04 | text="One ticket, five stops" | steps="The ticket that bounced; Level one; Level two; Level three; Priorities and the vendor; Measures" | motion="roadmap line draws left to right; six milestones pop as named; the ticket card rides the line" | beats=0.5;1.2;1.9;2.6;3.3;4.0 | family=slide | slide_style="v1 multi-box slide, animated: boxes enter one by one, highlight moves to the item being spoken, boxes slide or scale"]]
First the ticket that bounced. Then what level one, level two and level three should each have done. Then priorities, the vendor line, and the four numbers that tell you support is working.

## 1. The ticket that bounced

[[CW chapter_wipe | id=S05 | chapter=1 | text="The ticket that bounced" | hold=0.6 | sfx=whoosh | motion="0.6 s ladder-rung wipe; chapter bar updates" | family=drawn]]
[[PH photo | id=S06 | text="Quarter-end. September 18% short." | tag="Synthetic example" | photo="Full-bleed: calculator, printed cost report and coffee on a desk, numbers unreadable" | kw="finance report desk calculator; quarter end accounts" | src="Pexels or Pixabay" | motion="Ken Burns 100 to 107%; red '-18%' stamp lands on the report" | beats=1.0;4.0 | family=photo | query="finance report desk calculator" | fallback="drawn v3 line illustration of the same subject (calculator, printed cost report and coffee on a desk, numbers unreadable), slow parallax; caption: Quarter-end. September 18% short."]]
**ADA:** A synthetic regional airport. It's quarter-end, and finance says September's maintenance costs are eighteen per cent lower than the platform's own figures.
[[KT kinetic | id=S07 | text="No error. Anywhere." | motion="words punch in one by one; a row of green status dots behind them" | sfx=tick | family=drawn]]
No error on any screen. Every dashboard green.
[[T05 migration_path | id=S08 | text="One ticket, five hands" | steps="Service desk; Reporting team; Service desk again; Application team; Vendor; Integration specialist" | motion="the ticket card climbs a staircase rung by rung; at each rung the cost meter adds the handling cost; red return arrows show the two bounces" | beats=1.0;2.5;4.0;5.5;7.0;8.5 | sfx=tick | family=drawn]]
Here's what happened to the ticket. The service desk logged "cost report wrong" and passed it to the reporting team.
[[+ step=2 | text="Reporting: 'report is fine'"]]
The reporting team checked the report, found nothing wrong with it, and sent it back.
[[+ step=3 | text="Application team: 'not us either'"]]
The desk asked the user again and passed it to the application team, who found nothing wrong with the screens.
[[+ step=4 | text="Vendor ticket: 'your interface is broken'"]]
Someone raised a vendor ticket.
[[+ step=5 | text="Day 9: integration specialist"]]
And on day nine, an integration specialist finally looked at the finance interface. The answer had been sitting on one screen all along. We'll get to which one.
[[T08 metric | id=S09 | text="What each handling costs" | source="MetricNet benchmark via Giva (updated 2026); US IT support, not CAFM-specific" | motion="five counters tick up in a row: $22, $69, $104, $221, $599; a caption 'ratio matters, not the dollar' types in" | beats=0.8;1.6;2.4;3.2;4.0 | sfx=tick | family=slide | slide_style="v1 multi-box slide, animated: boxes enter one by one, highlight moves to the item being spoken, boxes slide or scale"]]
Industry benchmarks from MetricNet put rough prices on each stop, and the costs add up: an escalated ticket pays for every level it touched. About twenty-two dollars a ticket at the service desk, sixty-nine at desktop or level two, a hundred and four at level three, two hundred and twenty for field support, and about six hundred when a vendor handles it.
[[T07 comparison | id=S10 | text="Same cause. Two routes." | left="Bounced: 6 handlings, 9 days, about $885" | right="Routed: 2 handlings, same day, about $126" | tag="Illustrative, from benchmark costs" | motion="split screen; left meter runs to 885 with red return arrows; right meter stops at 126; a '7x' badge pops between them" | beats=1.0;3.5;6.0;8.5 | family=slide | slide_style="v1 multi-box slide, animated: boxes enter one by one, highlight moves to the item being spoken, boxes slide or scale"]]
These are general IT figures, not prices for your service. But the ratio is the point. Six handlings cost about eight hundred and eighty-five dollars. The right route, desk to specialist, costs about a hundred and twenty-five. Seven times less, and more than a week sooner.
[[T15 challenger | id=S11 | who=CHALLENGER | text="So should everything go straight to level three?" | motion="question card slides in from the right; music dips" | family=drawn]]
**CHALLENGER:** So the answer is to send everything straight to level three?
[[T03 pip | id=S12 | pip=Ada | main="the staircase returns; only the rungs with evidence light up" | text="Right level, first time" | motion="Ada PiP lower right; one arrow from the bottom rung to the right rung" | beats=1.0;5.0;9.0 | family=drawn]]
**ADA:** No. The answer is to send it to the right level the first time, with enough evidence that nobody has to ask again.
[[+ step=2 | text="The problem lived between the teams"]]
And notice that nobody was lazy. Each team checked its own part properly and found it fine. The fault lived between the teams, in the interface, and nobody owned the space in between. Fixing that starts at level one.

## 2. Level one: the first ten minutes

[[CW chapter_wipe | id=S13 | chapter=2 | text="Level one: the first ten minutes" | hold=0.6 | sfx=whoosh | motion="0.6 s ladder-rung wipe; chapter bar updates" | family=drawn]]
[[PH photo | id=S14 | text="Level one decides the cost" | photo="Full-bleed: service desk headset on a desk beside a keyboard, no people" | kw="headset desk keyboard; help desk workstation" | src="Pexels or Pixabay" | motion="slow pan left to right; lower caption" | family=photo | query="headset desk keyboard" | fallback="drawn v3 line illustration of the same subject (service desk headset on a desk beside a keyboard, no people), slow parallax; caption: Level one decides the cost"]]
**ADA:** Everything that happens later depends on what level one captures in the first ten minutes.
[[T07 comparison | id=S15 | text="Description vs impact" | left="'Cost report is wrong.'" | right="'September maintenance costs in finance are 18% below the platform's. Nothing posted since 19 Sept. Board pack due Friday.'" | motion="weak ticket greys out; strong ticket types in; three phrases highlight: who, what, by when" | beats=1.0;4.0;7.0;10.0 | family=slide | slide_style="v1 multi-box slide, animated: boxes enter one by one, highlight moves to the item being spoken, boxes slide or scale"]]
"Cost report is wrong" is a description. "September's maintenance costs in finance are eighteen per cent below the platform's, nothing has posted since the nineteenth, and the board pack is due on Friday" is an impact statement.
[[T13 checklist | id=S16 | text="Three questions, every ticket" | items="Who is affected?; What can't they do?; By when does it matter?" | motion="items tick on the spoken word; progress ring fills" | sfx=tick | family=slide | slide_style="v1 multi-box slide, animated: boxes enter one by one, highlight moves to the item being spoken, boxes slide or scale"]]
Three questions get you there every time. Who is affected? What can't they do?
[[PH photo | id=P01 | text="Evidence, collected once" | photo="Full-bleed real photo: hands typing on keyboard close up office; no identifiable faces, no logos" | kw="hands typing on keyboard close up office" | src="Pexels or Pixabay" | motion="Ken Burns 100 to 107%" | beats=1.0;4.0 | family=photo | query="hands typing on keyboard close up office" | fallback="drawn: a case-file folder filling with five cards"]]
And by when does it matter?
[[T04 architecture | id=S17 | text="The evidence pack" | nodes="Record numbers; Exact error text; Time and site; User role; What changed recently" | motion="five evidence cards fly into a case-file folder one by one; the folder seals with a ticket number" | beats=0.8;1.8;2.8;3.8;4.8 | family=slide | slide_style="v1 multi-box slide, animated: boxes enter one by one, highlight moves to the item being spoken, boxes slide or scale"]]
Then the evidence, collected once: record numbers, the exact error copied as text, the time, the site, the user's role, and what changed recently.
[[+ step=2 | text="'What changed recently?' found this one"]]
At the airport, that last question was the one that mattered. Finance had closed some cost centres in mid-September.
[[KT kinetic | id=S18 | text="Data from a process? Route it." | motion="words stack; an arrow skips two rungs on the ladder icon" | sfx=tick | family=drawn]]
And one routing rule beats all the others.
[[T11 pitfall | id=S18x | text="Fix it where it shows?" | fix="Wrong data from an interface or load: route to the integration specialist" | motion="card shakes, flips to the fix" | beats=1.0;4.0 | family=drawn]]
If the wrong data arrived through an interface or a load, it goes to the integration specialist, not to whoever owns the screen.
[[T06 matrix | id=S18a | text="Classify by type, not just priority" | cols="Route" | rows="Question; Incident; Data problem; Change request" | motion="four rows build; 'Data problem' row turns amber with 'never fixed at the desk'" | beats=1.0;2.0;3.0;4.0 | family=slide | slide_style="v1 multi-box slide, animated: boxes enter one by one, highlight moves to the item being spoken, boxes slide or scale"]]
It helps to classify every ticket by type as well as priority: a question, an incident, a data problem or a change request. Each type has its own route, and a data problem is never fixed by hand at the desk.
[[T04 architecture | id=S18b | text="Hand over a case file" | nodes="One reference for life; Five-line summary; Evidence attached; Visible owner" | motion="a case-file folder passes from one desk icon to the next; four tabs light up as named" | beats=1.0;2.5;4.0;5.5;7.0 | family=slide | slide_style="v1 multi-box slide, animated: boxes enter one by one, highlight moves to the item being spoken, boxes slide or scale"]]
When level one routes a ticket, it hands over a case file, not a phone number. One ticket reference for the life of the issue. A five-line summary at every handover: symptom, impact, evidence, what's been tried, and what's being asked. And an owner the user can always see. Handovers are the weakest point in most support models, and those habits fix most of it.
[[T09 chart | id=S19 | text="Tickets level one could have solved" | source="HDI / MetricNet, 2018" | motion="horizontal bar range draws from 2.7% to 35.1%; average marker at 17.8% drops in; top-quartile zone under 10.4% glows green" | beats=1.0;2.0;3.0 | family=drawn]]
The best service desks also solve more themselves. MetricNet tracks tickets resolved higher up that level one could have solved. The average is about eighteen per cent; the best quarter keep it near ten.
[[T03 pip | id=S20 | pip=Ada | main="a knowledge-base article card writes itself; a counter 'same question at level three: 2' turns red" | text="Twice at level three = a gap" | motion="Ada PiP lower left; the counter flips red on 'twice'" | beats=1.0;5.0 | family=drawn]]
The fix is a knowledge base written by the people who solve the problems.
[[PH photo | id=P02 | text="Twice at level three = a gap" | photo="Full-bleed real photo: team reviewing documents at a table hands only; no identifiable faces, no logos" | kw="team reviewing documents at a table hands only" | src="Pexels or Pixabay" | motion="Ken Burns 100 to 107%" | beats=1.0;4.0 | family=photo | query="team reviewing documents at a table hands only" | fallback="drawn: a knowledge-base book with a missing page"]]
Simple rule: if the same question reaches level three twice, the knowledge base has a gap.
[[T15 challenger | id=S21 | who=CHALLENGER | text="Isn't that a lot for a busy desk?" | motion="question card from the left; music dips" | family=drawn]]
**CHALLENGER:** Isn't that a lot to ask of a service desk on a busy Monday?
[[T02 presenter | id=S22 | slot=[ADA ON SCREEN] | layout=full frame, Ada at the desk; the two routes from S10 behind her | text="8 minutes vs 8 days" | motion="slow push-in" | family=drawn]]
**ADA:** It's about eight extra minutes a ticket. Set that against nine days of bounce, and they're the cheapest eight minutes in the whole service.

## 3. Level two: reproduce, then change

[[CW chapter_wipe | id=S23 | chapter=3 | text="Level two: reproduce, then change" | hold=0.6 | sfx=whoosh | motion="0.6 s ladder-rung wipe; chapter bar updates" | family=drawn]]
[[PH photo | id=S24 | text="Level two knows the application" | photo="Full-bleed: two monitors side by side with blurred workflow diagrams, office at night" | kw="two monitors workflow night office; dual screen diagram" | src="Pexels or Pixabay" | motion="Ken Burns 100 to 106%" | family=photo | query="two monitors workflow night office" | fallback="drawn v3 line illustration of the same subject (two monitors side by side with blurred workflow diagrams, office at night), slow parallax; caption: Level two knows the application"]]
**ADA:** Level two is where people who know how the application behaves take over.
[[T06 matrix | id=S25 | text="What level two owns" | cols="IBM Maximo / Maximo Application Suite; MRI Evolution" | rows="Process flow; Organisation; Planning; Access" | motion="grid builds row by row; each cell fills with its term as named" | beats=1.0;2.0;3.0;4.0 | family=slide | slide_style="v1 multi-box slide, animated: boxes enter one by one, highlight moves to the item being spoken, boxes slide or scale"]]
In Maximo, that's workflow, escalations, security groups, cron tasks and preventive maintenance generation. In MRI Evolution, it's helpdesk and task flows, contracts and sites, schedules and service levels.
[[KT kinetic | id=S26 | text="Reproduce before you change." | motion="words punch; a 'test' stamp lands before a 'production' stamp" | sfx=tick | family=drawn]]
The first habit is to reproduce before you change anything.
[[T11 pitfall | id=S27 | text="'Let's try it in production'" | fix="Reproduce in test; if you can't, that's evidence" | motion="card shakes, flips to the fix" | beats=1.0;5.0;9.0 | family=drawn]]
A change made in production to see if it helps is how one ticket becomes three. And if you can't reproduce it in test, that's evidence too: it points to production-only data, to timing, or to one user's settings.
[[T04 architecture | id=S28 | text="Test must look like production" | nodes="Production; Nightly or monthly copy; Test; Level two" | motion="a copy arrow draws from production to test; an age badge on test counts up '4 months old' and turns red; a refresh cycle loop draws and resets it to '2 weeks'" | beats=1.0;2.2;3.4;4.6 | family=slide | slide_style="v1 multi-box slide, animated: boxes enter one by one, highlight moves to the item being spoken, boxes slide or scale"]]
Which only works if test looks like production. A test system four months old can't reproduce this month's fault, so agree a refresh cycle and keep to it.
[[T07 comparison | id=S28b | text="Supported route first" | left="Screens and configuration tools: business rules, audit trail" | right="Direct database update: exception, level three, under control" | motion="left side glows green; right side gets an amber 'exception' badge" | beats=1.0;4.0 | family=slide | slide_style="v1 multi-box slide, animated: boxes enter one by one, highlight moves to the item being spoken, boxes slide or scale"]]
Then fix through supported functions first. The screens and configuration tools respect business rules and leave an audit trail.
[[PH photo | id=P03 | text="Fix it the supported way" | photo="Full-bleed real photo: engineer hands with laptop in plant room; no identifiable faces, no logos" | kw="engineer hands with laptop in plant room" | src="Pexels or Pixabay" | motion="Ken Burns 100 to 107%" | beats=1.0;4.0 | family=photo | query="engineer hands with laptop in plant room" | fallback="drawn: a padlocked database cylinder"]]
A direct database update is the exception, and it belongs to level three, under control.
[[T13 checklist | id=S29 | text="Escalate now if..." | items="Data came from a load or interface; Nobody knows how many records; The fix needs a script; It touches money or compliance" | motion="items tick as spoken; an 'up' arrow pulses after the last" | sfx=tick | beats=1.0;4.0;7.0;10.0;13.0 | family=slide | slide_style="v1 multi-box slide, animated: boxes enter one by one, highlight moves to the item being spoken, boxes slide or scale"]]
The last habit is knowing when to stop. Agree the triggers in advance. If the data came from a load or an interface, if nobody knows how many records are affected, if the fix needs a script, or if it touches money or compliance, it goes up.
[[T15 challenger | id=S30 | who=CHALLENGER | text="Isn't escalating an admission of defeat?" | motion="card slides up from the bottom" | family=drawn]]
**CHALLENGER:** Doesn't escalating fast just mean level two gives up too early?
[[T03 pip | id=S31 | pip=Ada | main="the staircase; a ticket waits on rung two while its meter keeps running" | text="Holding costs more than escalating" | motion="Ada PiP lower right; the waiting meter ticks" | beats=1.0;5.0 | family=drawn]]
**ADA:** Holding a ticket too long at level two is one of the most expensive habits in support. At the airport, two of the nine days were exactly that.

## 4. Level three: the cause, not the symptom

[[CW chapter_wipe | id=S32 | chapter=4 | text="Level three: the cause, not the symptom" | hold=0.6 | sfx=whoosh | motion="0.6 s ladder-rung wipe; chapter bar updates" | family=drawn]]
[[PH photo | id=S33 | text="Integration. Database. Reporting." | photo="Full-bleed: network cables and patch panel with soft blue light, no logos" | kw="patch panel cables blue; network cabling close up" | src="Pexels or Pixabay" | motion="slow dolly right" | family=photo | query="patch panel cables blue" | fallback="drawn v3 line illustration of the same subject (network cables and patch panel with soft blue light, no logos), slow parallax; caption: Integration. Database. Reporting."]]
**ADA:** Level three finds root causes, and they cluster in three places: integration, the database, and reporting.
[[T04 architecture | id=S34 | text="A sequential queue" | nodes="Platform; Outbound queue (sequential); Finance; Message in error" | motion="cost messages flow as dots into a single-file queue; one dot turns red at the front; every dot behind it stops; a day counter runs to 11, then on to 20 while the ticket bounces" | beats=1.0;2.0;3.0;4.5 | sfx=tick | family=slide | slide_style="v1 multi-box slide, animated: boxes enter one by one, highlight moves to the item being spoken, boxes slide or scale"]]
Back at the airport. Cost postings flowed to finance through a sequential queue. One posting was rejected, because its cost centre had been closed. On a sequential queue, everything behind a failed message waits. It had waited eleven days before anyone noticed, and nine more days while the ticket bounced.
[[+ step=2 | text="Continuous queue: errors pile up quietly"]]
A continuous queue does the opposite: processing carries on, and errors pile up side by side, just as quietly. Either way, somebody has to read the error list every morning.
[[T12 code | id=S35 | text="The rejected message (mock-up)" | lang=text | label="Mock-up, illustrative" | motion="message panel types in; the error line highlights amber; the closed cost centre code pulses red" | family=slide | slide_style="v1 multi-box slide, animated: boxes enter one by one, highlight moves to the item being spoken, boxes slide or scale"]]
The error was there all along, in the message reprocessing screen. Nobody's morning check looked at it.
[[T11 pitfall | id=S36 | text="Delete the stuck message?" | fix="Correct it, reprocess it, watch the queue drain in order" | motion="a delete button hovers and shakes; the card flips to the fix" | beats=1.0;4.5;8.0 | family=drawn]]
The tempting fix is to delete the stuck message and unblock the queue. That throws away a cost posting. The right fix corrected the one message, reprocessed it, and watched the backlog drain in order.
[[T09 chart | id=S37 | text="Reconcile both sides" | motion="paired bars per month: platform totals vs finance totals; the September gap closes as the queue drains; a green tick on 'difference: 0'" | beats=1.0;2.5;4.0 | family=slide | slide_style="v1 multi-box slide, animated: boxes enter one by one, highlight moves to the item being spoken, boxes slide or scale"]]
Then level three reconciled totals in both systems, and the gap closed to zero.
[[T05 migration_path | id=S38 | text="Bad record back to its source" | steps="Wrong value on screen; Record history; The process that wrote it; How far it spread; Controlled correction" | motion="a path traces backwards from a red cell to a process icon, then forwards to count affected records" | beats=1.0;2.0;3.0;4.0 | family=drawn]]
The database work follows the same path. Trace a bad record back to the process that created it, measure how far it spread, and only then write a controlled correction. In Maximo, electronic audit on the right objects makes that trace possible; Bruno Portaluri's blog has a clear walk-through.
[[T13 checklist | id=S38b | text="Every data fix, five controls" | items="What's wrong, and who confirmed the right values; Tested, peer-reviewed script with a row count; Service owner approval; Backup of the affected rows; Reconciliation afterwards" | motion="items tick as spoken; a padlock closes on the last" | sfx=tick | beats=1.0;3.5;6.0;8.0;10.0 | family=slide | slide_style="v1 multi-box slide, animated: boxes enter one by one, highlight moves to the item being spoken, boxes slide or scale"]]
And any correction to production data gets the same five controls, however urgent it feels. A written description of what's wrong, and who confirmed the right values. A tested, peer-reviewed script with a row-count check. Approval from the service owner. A backup of the affected rows. And a reconciliation afterwards that proves the fix did what it said, and nothing else.
[[KT kinetic | id=S39 | text="Refreshed is not right." | motion="a green 'refresh succeeded' tick morphs into a question mark" | sfx=tick | family=drawn]]
And then reporting, where refreshed doesn't always mean right.
[[T14 timeline | id=S39b | text="Four failures, then silence" | steps="Refresh fails; Fails again; Third failure; Fourth failure: schedule switched off; Email to the owner's mailbox" | motion="five refresh icons drop on a timeline, four turn red; the schedule toggle flips off; an envelope flies to an unread inbox counter" | beats=1.0;2.0;3.0;4.5;6.0;8.0 | family=drawn]]
A wrong figure might be the query, a relationship, a lookup, or a refresh. Ask in order: did it refresh, is the row count plausible, and does a direct count from the source match? And know this: Microsoft Power BI switches a scheduled refresh off after four failures in a row, and emails the owner. If nobody reads that mailbox, the report quietly shows old data.
[[T13 checklist | id=S40 | text="Level three always delivers two things" | items="The fix, reconciled; A root cause note with a recommendation" | motion="two items tick; a note card slides into a 'knowledge base' drawer" | sfx=tick | beats=1.0;4.0;8.0 | family=slide | slide_style="v1 multi-box slide, animated: boxes enter one by one, highlight moves to the item being spoken, boxes slide or scale"]]
Level three always delivers two things: the fix, and a short root cause note with a recommendation. At the airport, the note said cost centres were being closed in finance with no check for open work.
[[T02 presenter | id=S41 | slot=[ADA ON SCREEN] | layout=split, Ada right; left: the note card 'Recommendation: closure check + queue on the morning sheet' | text="The note turns cost into improvement" | motion="slow push-in" | beats=1.0;5.0 | family=drawn]]
**ADA:** The recommendation was a closure check, and the queue's error count on the daily health check. That note is what turns support from a cost into an improvement.

## 5. Priorities and the vendor line

[[CW chapter_wipe | id=S42 | chapter=5 | text="Priorities and the vendor line" | hold=0.6 | sfx=whoosh | motion="0.6 s ladder-rung wipe; chapter bar updates" | family=drawn]]
[[T06 matrix | id=S43 | text="Priorities tied to business impact" | cols="Example" | rows="P1 Critical; P2 High; P3 Medium; P4 Low" | motion="four rows build with their example; P2 row highlights: 'key deliverable failing on its due date'" | beats=1.0;2.0;3.0;4.0 | family=slide | slide_style="v1 multi-box slide, animated: boxes enter one by one, highlight moves to the item being spoken, boxes slide or scale"]]
**ADA:** Priorities should mean something, with examples everyone recognises. P1: production down, or no work reaching engineers. P2: a key deliverable failing on its due date. P3: limited impact, with a workaround. P4: cosmetic faults and questions.
[[+ step=2 | text="Changed priority? Write the reason."]]
A priority can change as the impact becomes clear, as long as the reason is written on the ticket.
[[KT kinetic | id=S44 | text="'Urgent' is not a priority." | motion="the word 'URGENT' stamps, then fades to grey; 'check the definition' appears" | sfx=tick | beats=1.0;4.0 | family=drawn]]
And "urgent" from a user isn't a priority. It's a request to check the definitions.
[[PH photo | id=S45 | text="Where your service ends and the vendor's begins" | photo="Full-bleed: phone on a desk with a printed contract beside it, text unreadable" | kw="desk phone contract papers; support contract" | src="Pexels or Pixabay" | motion="Ken Burns 100 to 105%" | family=photo | query="desk phone contract papers" | fallback="drawn v3 line illustration of the same subject (phone on a desk with a printed contract beside it, text unreadable), slow parallax; caption: Where your service ends and the vendor's begins"]]
Then the vendor line: what your vendor promises, and what it doesn't.
[[T08 metric | id=S46 | text="Response, not resolution" | source="MRI Evolution G-Cloud 15 service definition, Jan 2026" | motion="three counters: Critical 'live call', Serious '3 h', Normal '6 h'; a stamp 'response targets, not fixes' lands" | beats=1.0;2.0;3.0 | family=slide | slide_style="v1 multi-box slide, animated: boxes enter one by one, highlight moves to the item being spoken, boxes slide or scale"]]
MRI's published service definition for Evolution lists response targets: a live call for critical cases, three hours for serious and six hours for normal. It says plainly that these are response times, not resolution goals. Your own priorities and promises have to allow for that.
[[+ step=2 | text="Helpdesk, team leader, director, account manager"]]
Know the vendor's escalation route before you need it, too. MRI's runs from the helpdesk to a team leader, then a support director, then your account manager.
[[T14 timeline | id=S47 | text="Maximo 7.6.1.x support" | steps="Base support ended 30 Sep 2025; Extended year ended Sep 2026; Sustained: up to 5 years, no new fixes; Needs 7.6.1.3 or later" | motion="timeline draws; milestones pop; a padlock icon on releases before 7.6.1.3" | beats=1.0;2.0;3.0;4.0 | family=drawn]]
For Maximo seven point six point one, IBM's regular base support ended on the thirtieth of September twenty twenty-five. The one paid extension year ended in September twenty twenty-six. What remains is sustained support, from release seven point six point one point three, and it brings no new fixes. So more of level three lands on your own team.

## 6. Measuring support that works

[[CW chapter_wipe | id=S48 | chapter=6 | text="Measuring support that works" | hold=0.6 | sfx=whoosh | motion="0.6 s ladder-rung wipe; chapter bar updates" | family=drawn]]
[[PH photo | id=S49 | text="Ticket counts say very little" | photo="Full-bleed: wall of sticky notes being sorted into columns, hands only" | kw="sticky notes wall sorting; kanban board hands" | src="Pexels or Pixabay" | motion="slow push-in" | family=photo | query="sticky notes wall sorting" | fallback="drawn v3 line illustration of the same subject (wall of sticky notes being sorted into columns, hands only), slow parallax; caption: Ticket counts say very little"]]
**ADA:** Ticket counts alone say very little. Measure these four instead.
[[T13 checklist | id=S50 | text="Four measures" | items="Repeat incidents on the same root cause; Resolved at the first level able to; Escalations returned for missing evidence; Root cause actions completed" | motion="items build one by one; each gets a tiny sparkline" | sfx=tick | beats=1.0;3.0;5.0;7.0 | family=slide | slide_style="v1 multi-box slide, animated: boxes enter one by one, highlight moves to the item being spoken, boxes slide or scale"]]
Repeat incidents on the same root cause. Tickets resolved at the first level able to resolve them. Escalations sent back for missing evidence. And root cause actions completed.
[[T09 chart | id=S51 | text="The clearest single sign" | motion="line chart: repeat incidents per month fall from 14 to 3 over six months; markers at each root-cause action" | tag="Synthetic example" | beats=1.0;2.5;4.0 | family=drawn]]
A falling number of repeat incidents is the clearest single sign that support is working.
[[T07 comparison | id=S52 | text="One front door helps" | left="Strict single point of contact: 12.2%" | right="No single point of contact: 25.3%" | source="HDI / MetricNet, 2018" | motion="two bars grow; caption 'share of tickets resolved above level one that level one could have solved'" | beats=1.0;4.0;8.0 | family=slide | slide_style="v1 multi-box slide, animated: boxes enter one by one, highlight moves to the item being spoken, boxes slide or scale"]]
One more benchmark. With a strict single point of contact, about twelve per cent of the tickets resolved higher up could have been solved at level one, against about twenty-five per cent without one. One front door roughly halves the waste.
[[T08 metric | id=S52b | text="What shift-left is worth" | tag="Illustrative" | motion="counters build: 1,000 tickets; x 18% = 180; x $69 = $12,420 a month; the last counter glows" | beats=1.0;3.0;5.0;7.0 | sfx=tick | family=slide | slide_style="v1 multi-box slide, animated: boxes enter one by one, highlight moves to the item being spoken, boxes slide or scale"]]
Here's what that's worth. Say levels two and three resolve a thousand tickets a month, and eighteen per cent could have been solved at level one. That's a hundred and eighty tickets. At sixty-nine dollars of extra handling each, it's about twelve thousand four hundred dollars a month, before you count the waiting.
[[KT kinetic | id=S52c | text="Every note feeds the desk." | motion="words punch in; a note card glides down the ladder" | sfx=tick | family=drawn]]
Shift-left is how you get that money back.
[[T04 architecture | id=S52d | text="The knowledge loop" | nodes="Level three fix; Root cause note; Knowledge article; Service desk; Next ticket stops at level one" | motion="a loop draws node by node; a ticket icon stops on the bottom rung" | beats=1.0;2.0;3.0;4.0;5.0 | family=slide | slide_style="v1 multi-box slide, animated: boxes enter one by one, highlight moves to the item being spoken, boxes slide or scale"]]
Every root cause note feeds a knowledge article, the desk gets the article, and the next ticket like it stops at level one.

## 7. Close

[[CW chapter_wipe | id=S53 | chapter=7 | text="Close" | hold=0.6 | sfx=whoosh | motion="0.6 s ladder-rung wipe; chapter bar updates" | family=drawn]]
[[T02 presenter | id=S54 | slot=[ADA ON SCREEN] | layout=full frame; recap cards beside Ada | text="Key takeaways" | motion="three recap cards stack: Impact and evidence; Reproduce, then change; Fix the cause, write it down" | family=drawn]]
**ADA:** So, three habits. Capture impact and evidence in the first ten minutes. Reproduce before you change. Fix the cause, and write it down.
[[T03 pip | id=S55 | pip=Ada | main="the two routes from S10 side by side, the meter frozen at $126 on the right" | text="Right level, first time" | motion="Ada PiP lower right; right route glows" | beats=1.0;5.0 | family=drawn]]
Do that, and the airport ticket costs a hundred and twenty-five dollars, not nine hundred.
[[PH photo | id=P04 | text="This week: pull ten tickets" | photo="Full-bleed real photo: stack of paper files on office desk; no identifiable faces, no logos" | kw="stack of paper files on office desk" | src="Pexels or Pixabay" | motion="Ken Burns 100 to 107%" | beats=1.0;4.0 | family=photo | query="stack of paper files on office desk" | fallback="drawn: ten ticket cards fanning out"]]
One thing to try this week. Pull ten tickets that reached level three, and ask of each one: could level one have solved it, with the right article? That count is your starting point. The article has the triage checklist, the escalation triggers and the data-fix controls.
[[KT kinetic | id=S56 | text="Next: hypercare, designed." | motion="next-episode title slides in on the ladder's top rung" | sfx=tick | family=drawn]]
Next: how to design hypercare after a CAFM or EAM Go-Live, before you need it.
[[EC end_card | id=S99 | text="Flavio Negri, Director and Chief Architect, SCAITECHS LTD" | pointers="Article on scaitechs.com; Playlist: Support and Hypercare" | disclaimer="General information only, not professional advice. Examples are synthetic. Benchmarks are third-party figures. SCAITECHS LTD accepts no responsibility for errors in calculations, information or advice." | ai_notice="Ada is an AI-generated presenter. The voice is synthetic." | affiliation="SCAITECHS is independent and not affiliated with MRI Software or IBM." | motion="end card elements slide in staggered; music rises after the last word" | family=drawn]]
**NARRATION:** Thanks for watching. Ada and her voice are AI-generated, and every example is synthetic. SCAITECHS is independent and not affiliated with MRI Software or IBM.

---

## Data payloads (YAML, keyed by scene id)

```yaml
data:
  S08:   # T05 staircase, synthetic route; handling costs from MetricNet benchmark (S09)
    stages: ["Service desk $22", "Reporting team $69", "Service desk again $22", "Application team $69", "Vendor $599", "Integration specialist $104"]
    running_total: [22, 91, 113, 182, 781, 885]
    tag: "Synthetic example; costs are benchmark averages per handling"
  S09:   # T08 counters, MetricNet via Giva shift-left page (updated 9 Jun 2026)
    counters:
      - {label: "Level 1 service desk", value: 22, unit: "$"}
      - {label: "Level 2 desktop", value: 69, unit: "$"}
      - {label: "Level 3", value: 104, unit: "$"}
      - {label: "Field support", value: 221, unit: "$"}
      - {label: "Vendor", value: 599, unit: "$"}
  S10:
    left: {handlings: 6, days: 9, cost: 885}
    right: {handlings: 2, days: 0, cost: 126}
    note: "885 / 126 = 7.0"
  S19:   # T09 range bar, HDI Metric of the Month, Feb 2018 (upd Dec 2018)
    range: [2.7, 35.1]
    average: 17.8
    top_quartile_below: 10.4
    unit: "% of tickets resolved above level 1 that level 1 could have resolved"
  S25:
    columns: ["IBM Maximo / Maximo Application Suite", "MRI Evolution"]
    rows:
      - {row: "Process flow", "IBM Maximo / Maximo Application Suite": "Workflow, escalations", "MRI Evolution": "Helpdesk and task flows"}
      - {row: "Organisation", "IBM Maximo / Maximo Application Suite": "Sites, security groups", "MRI Evolution": "Contracts and sites"}
      - {row: "Planning", "IBM Maximo / Maximo Application Suite": "PM generation, cron tasks", "MRI Evolution": "Schedules"}
      - {row: "Commitments", "IBM Maximo / Maximo Application Suite": "Service level agreements", "MRI Evolution": "Service levels"}
  S35:   # T12 mock message, illustrative
    code: |
      Queue: FIN_COST_OUT (sequential)        Status: ERROR      Waiting behind: 1,312
      Message: cost posting, work order 48113, 412.60
      Error: GL account rejected - cost centre 4471 is closed
  S37:   # T09 paired bars, synthetic
    groups: ["July", "August", "September"]
    series:
      - {name: "Platform totals", values: [612, 598, 641]}
      - {name: "Finance before fix", values: [612, 598, 526]}
      - {name: "Finance after drain", values: [612, 598, 641]}
    unit: "thousand pounds, synthetic; September gap 115 = 18% of 641"
  S43:
    columns: ["Example"]
    rows:
      - ["P1 Critical", "Production down, or no work reaching engineers"]
      - ["P2 High", "Key deliverable failing on its due date"]
      - ["P3 Medium", "Limited impact, workaround available"]
      - ["P4 Low", "Cosmetic faults, questions, enhancements"]
  S46:   # MRI Evolution G-Cloud 15 service definition (Jan 2026)
    counters:
      - {label: "Critical", value: "live call"}
      - {label: "Serious", value: "3 h response"}
      - {label: "Normal", value: "6 h response"}
  S18a:
    columns: ["Route"]
    rows:
      - ["Question", "Knowledge article, resolve at level one"]
      - ["Incident", "Triage, priority, route by component"]
      - ["Data problem", "Never fixed by hand at the desk; route by source process"]
      - ["Change request", "Backlog with an owner, not the incident queue"]
  S52b:   # illustrative arithmetic: 1,000 x 18% = 180; 180 x 69 = 12,420 (costs are additive; the desk's 22 is spent either way)
    counters:
      - {label: "Tickets resolved at levels 2-3 a month", value: 1000}
      - {label: "Level-1 capable (about 18%)", value: 180}
      - {label: "Extra handling each", value: 69, unit: "$"}
      - {label: "Monthly waste", value: 12420, unit: "$"}
  S51:   # synthetic
    series: [{name: "Repeat incidents per month", values: [14, 12, 9, 7, 5, 3]}]
    x: ["M1", "M2", "M3", "M4", "M5", "M6"]
  S52:
    series: [{name: "Strict SPOC", value: 12.2}, {name: "No strict SPOC", value: 25.3}]
```
