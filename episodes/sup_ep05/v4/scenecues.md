---
title: "Worked Example: A Six-Week Hypercare Plan After an MRI Evolution Go-Live"
series: "Support and Hypercare"
episode_key: sup_ep05
presenter: Ada
version: "v4.0 rewrite draft, 22 Dec 2026"
clearance: public
standard: "SCAITECHS Video Visual Standard v3 (cue format of MAS92_Ep00_SceneCues_v3.1)"
next: "Series close: back to the Support and Hypercare playlist"
identity: {motif: "six-week calendar strip along the bottom edge", hook_style: "an engineer's task list scrolling and scrolling", chapter_card: "calendar page tears off", accent: "#00897B green-teal", hero_diagram: "S40 six-week dashboard: tickets, Level 1 resolution, interface error rate and knowledge articles animating week by week to the exit gate"}
parts: {1: ["0", "0B", "1"], 2: ["2", "3"], 3: ["4"], 4: ["5"], 5: ["6"], 6: ["7", "8"]}
---

# Worked Example: A Six-Week Hypercare Plan After an MRI Evolution Go-Live

**Series:** Support and Hypercare. **Presenter:** Ada (AI-generated, labelled on screen). Challenger lines use the placeholder `CHALLENGER` (no voice chosen).
**Scope split with "Hypercare After a CAFM or EAM Go-Live":** that episode is the design (exit criteria, one tolerance, decision rights). This one is the execution diary: one synthetic Go-Live, week by week, with numbers. Same four exit criteria and the same 0.5% interface tolerance, so the two episodes agree.
**Setting (synthetic, generalised in v4):** the in-house estates team of a fictional private hospital group, 14 hospitals and 6 clinics, moving to MRI Evolution with Microsoft Power BI reporting. No FM provider, no contract move, no regions.
**Accent:** green-teal #00897B on deep navy #0B1726. Photos: Pexels or Pixabay only; hospital plant rooms and corridors only, no patients, no recognisable staff, no hospital names.

## Visual families (addendum 22 Dec 01:40)
- Every scene cue carries `family=drawn | photo | slide`. drawn = new v3 engine scenes; photo = real stock photo or B-roll with slow Ken Burns (no identifiable faces, no logos), each with `query=` (stock search) and `fallback=` (drawn illustration if no licence-safe image is found); slide = version-1-style multi-box slide, animated (boxes enter one by one, highlight moves, boxes slide or scale).
- Never more than 2 scenes in a row from one family (chapter wipes and the end card are ignored); at least 8 photo and 6 slide scenes. `[ADA ON SCREEN]` presenter shots tagged photo sit Ada's PiP over a real photo plate.

---

## 0. Hook

[[T01 hook_burst | id=S01 | style=scrolling_list | text="Hundreds of jobs. Nobody planned them." | broll="Drawn plate: hospital plant room at night, pipework and pumps under cool light, no people" | kw="hospital plant room pipes; boiler room pumps night" | src="Pexels or Pixabay" | motion="a phone-sized task list scrolls and keeps scrolling; a counter beside it climbs past 500 extra jobs" | beats=0.6;1.4;2.4;3.4 | sfx=whoosh | family=drawn]]
**ADA:** Week two after Go-Live. Engineers at five hospitals open their task lists and find hundreds of jobs nobody planned.
[[TS title_slide | id=S02 | text="A Six-Week Hypercare Plan" | series="Support and Hypercare" | subtitle="After an MRI Evolution Go-Live, worked example" | motion="six calendar tiles flip into a row behind the title" | beats=0.8;1.8 | family=drawn]]
And the data had passed every check before Go-Live.

## 0B. Roadmap

[[T02 presenter | id=S03 | slot=[ADA ON SCREEN] | layout=Ada PiP over a real photo plate (hospital plant room, pipework, no people); the six-week calendar strip on the right | lower_third="Ada, AI-generated presenter, SCAITECHS Academy" | text="AI-generated presenter" | motion="gentle push-in" | beats=0.5;4.5 | family=photo | query="hospital plant room pipework" | fallback="drawn v3 line illustration of the same subject (hospital plant room pipework), slow parallax; caption: AI-generated presenter"]]
**ADA:** I'm Ada, an AI-generated presenter. In the episode on hypercare design, we decided what to sign before Go-Live. Today, a synthetic plan actually running, week by week, with the numbers.
[[T14 timeline | id=S04 | text="Six weeks" | steps="The setting; Two checks a day; A day in week one; Week two: causes; The frequency problem; Rehearse, then close; Exit on evidence" | motion="calendar strip lights week by week as milestones pop" | beats=0.5;1.1;1.7;2.3;2.9;3.5;4.1 | family=slide | slide_style="v1 multi-box slide, animated: boxes enter one by one, highlight moves to the item being spoken, boxes slide or scale"]]
The setting and the team. Two checks a day. A day in week one. Week two, and that frequency problem. Month-end. And the exit meeting.

## 1. The setting and the team

[[CW chapter_wipe | id=S05 | chapter=1 | text="The setting and the team" | hold=0.6 | sfx=whoosh | motion="0.6 s calendar-tear wipe; chapter bar updates" | family=drawn]]
[[PH photo | id=S06 | text="14 hospitals. 6 clinics. 24/7." | tag="Synthetic example" | photo="Full-bleed: long hospital service corridor with plant-room doors, empty, soft light" | kw="hospital corridor empty service; hospital back corridor" | src="Pexels or Pixabay" | motion="slow dolly along the corridor" | beats=1.0;5.0 | family=photo | query="hospital corridor empty service" | fallback="drawn v3 line illustration of the same subject (long hospital service corridor with plant-room doors, empty, soft light), slow parallax; caption: 14 hospitals. 6 clinics. 24/7."]]
**ADA:** Our synthetic organisation is the in-house estates team of a private hospital group: fourteen hospitals and six clinics, running around the clock.
[[T08 metric | id=S07 | text="What moved to MRI Evolution" | motion="counters tick: assets 21,500; planned maintenance schedules 6,800; engineers 160; task history 1 year; interfaces 3" | beats=1.0;2.0;3.0;4.0;5.0 | sfx=tick | family=slide | slide_style="v1 multi-box slide, animated: boxes enter one by one, highlight moves to the item being spoken, boxes slide or scale"]]
They're moving twenty-one and a half thousand assets, six thousand eight hundred planned maintenance schedules, a year of task history and a hundred and sixty engineers onto MRI Evolution, with reporting in Microsoft Power BI.
[[T04 architecture | id=S08 | text="Three interfaces" | nodes="MRI Evolution; Finance (orders and costs); HR (engineers, leavers); Specialist contractor portal" | motion="three spokes draw from the hub; message counters on each spoke run up to about 3,000 a day in total" | beats=1.0;2.5;4.0;5.5 | family=drawn]]
Three interfaces carry about three thousand messages a day: finance, HR, and a portal for specialist contractors like lift and medical gas engineers.
[[T13 checklist | id=S09 | text="Signed three weeks before Go-Live" | items="No open P1 or P2 for 10 working days; Every interface at or under 0.5% errors, 10 working days; First month-end on time and reconciled; Level 1 at 65% for 2 weeks, runbooks accepted" | motion="the four exit criteria from the design episode tick in; a signature draws underneath" | sfx=tick | beats=1.0;3.0;5.0;7.0 | family=slide | slide_style="v1 multi-box slide, animated: boxes enter one by one, highlight moves to the item being spoken, boxes slide or scale"]]
The exit criteria are the four from the design episode, signed by the service owner three weeks before Go-Live. Same half per cent interface tolerance, same ten working days.
[[KT kinetic | id=S09b | text="Monday. Day one of the month." | motion="a calendar lands on Monday the 1st" | sfx=tick | family=drawn]]
Go-Live was a Monday at the start of a month.
[[PH photo | id=S09c | text="A week before the first weekend" | photo="Full-bleed: desk calendar open on the first week of a month beside a coffee cup, morning light" | kw="desk calendar first week; calendar coffee morning" | src="Pexels or Pixabay" | motion="Ken Burns 100 to 106%" | beats=1.0;5.0 | family=photo | query="desk calendar first week" | fallback="drawn v3 line illustration of the same subject (desk calendar open on the first week of a month beside a coffee cup, morning light), slow parallax; caption: A week before the first weekend"]]
That gave a full week of live running before the first weekend, and almost a month of live data before the first month-end.
[[T09 chart | id=S10 | text="Staffing follows the risk" | motion="stacked bars per fortnight: build team falls, steady-state lead rises from half to full time, reporting lead peaks in weeks 3 and 4" | beats=1.0;3.0;5.0 | family=slide | slide_style="v1 multi-box slide, animated: boxes enter one by one, highlight moves to the item being spoken, boxes slide or scale"]]
And the team follows the risk. The reporting lead ramps up towards month-end. The functional and technical leads ramp down after it. The steady-state support lead is there from day one, half time, then full time for the last fortnight.
[[T15 challenger | id=S11 | who=CHALLENGER | text="Migration's done. Why keep the data lead?" | motion="question card from the right; music dips" | family=drawn]]
**CHALLENGER:** The migration's finished. Why keep the data migration lead?
[[T03 pip | id=S12 | pip=Ada | main="a curve of migrated-data questions per day: steep in week one, flattening by week three" | text="Questions arrive fastest in week one" | motion="Ada PiP lower right" | beats=1.0;5.0 | family=drawn]]
**ADA:** Because migrated-data questions arrive fastest in the first fortnight, and only the person who wrote the mappings can answer them in minutes instead of days. Keep them until the curve flattens.

## 2. Two checks a day

[[CW chapter_wipe | id=S13 | chapter=2 | text="Two checks a day" | hold=0.6 | sfx=whoosh | motion="0.6 s calendar-tear wipe; chapter bar updates" | family=drawn]]
[[T06 matrix | id=S14 | text="07:30 check, written thresholds" | cols="Green; Red" | rows="Interface error rate; Scheduled jobs and PPM generation; Counts against baseline; Power BI refresh; New tickets vs forecast; Contractor portal sync" | motion="six rows build with their green and red definitions" | beats=1.0;2.0;3.0;4.0;5.0;6.0 | family=slide | slide_style="v1 multi-box slide, animated: boxes enter one by one, highlight moves to the item being spoken, boxes slide or scale"]]
**ADA:** Every morning at half past seven, before day staff arrive, the team runs six checks, each with a written green and a written red. Interface errors against the half per cent line. Scheduled jobs, including maintenance generation. Counts against the cutover baseline. The Power BI refresh. New tickets against the forecast. And the contractor portal sync. Written thresholds mean nobody makes a judgement call alone at half past seven. The cutover baseline counts were captured the weekend before, with the same queries the check now runs. Hold on to that list. None of these six checks caught the problem from our opening, and in week two you'll see why.
[[KT kinetic | id=S15 | text="Every red is a ticket." | motion="a red cell lifts off the grid and becomes a ticket card" | sfx=tick | family=drawn]]
Every red becomes a ticket.
[[PH photo | id=S16 | text="Estates never sleeps" | photo="Full-bleed: hospital building exterior at night with lit windows, no signage" | kw="hospital at night lit windows; building night exterior" | src="Pexels or Pixabay" | motion="Ken Burns 100 to 106%" | beats=1.0;5.0 | family=photo | query="hospital at night lit windows" | fallback="drawn v3 line illustration of the same subject (hospital building exterior at night with lit windows, no signage), slow parallax; caption: Estates never sleeps"]]
Hospitals don't stop at five, so there's a short second check at half past seven in the evening: interfaces, jobs, and anything urgent waiting for the night shift.
[[T14 timeline | id=S17 | text="The refresh that nobody watched" | steps="Refresh fails; Fails four times in a row; Schedule switched off; Email to a project account; Team checks refresh history directly" | motion="refresh icons turn red; toggle flips off; envelope lands in an inbox marked 'unread'; a hand ticks 'check history daily'" | beats=1.0;2.0;3.0;4.0;5.0 | family=drawn]]
The refresh check has a story. Power BI switches off a scheduled refresh after four failures in a row and emails the owner. Here the owner was a project account nobody read. So the team checked refresh history directly each morning, and moving ownership to a monitored service account went on the handover list.

## 3. A day in week one

[[CW chapter_wipe | id=S18 | chapter=3 | text="A day in week one" | hold=0.6 | sfx=whoosh | motion="0.6 s calendar-tear wipe; chapter bar updates" | family=drawn]]
[[T05 migration_path | id=S19 | text="Thursday, day four" | steps="07:30 check: 3 leavers rejected by HR feed; 09:00 stand-up, 15 minutes; 10:30 fix approved; 13:30 helpdesk drop-in; 16:30 daily note; 17:00 steady-state lead reviews" | motion="a clock hand sweeps the day; six stops light as named" | beats=1.0;2.5;4.0;5.5;7.0;8.5 | family=drawn]]
**ADA:** Here's Thursday of week one. At half past seven, the check finds three leavers rejected by the HR feed, because of a date format, and it's a ticket before any user notices. Stand-up at nine, fifteen minutes, decisions only. The fix, a mapping change for one date field, approved by half past ten, and the three leavers reprocessed in order. A drop-in for the helpdesk after lunch. The daily note at half past four.
[[PH photo | id=P02 | text="17:00: the day reviewed" | photo="Full-bleed real photo: office desk lamp at dusk by window; no identifiable faces, no logos" | kw="office desk lamp at dusk by window" | src="Pexels or Pixabay" | motion="Ken Burns 100 to 107%" | beats=1.0;4.0 | family=photo | query="office desk lamp at dusk by window" | fallback="drawn: a clock at 17:00 over a ticket list"]]
And the steady-state lead reviews the day's tickets at five.
[[T07 comparison | id=S20 | text="The daily note" | left="Checked; turned red; fixed" | right="Still open; next update; how to raise an issue" | motion="note card types two columns; a '2-minute read' badge" | beats=1.0;4.0 | family=slide | slide_style="v1 multi-box slide, animated: boxes enter one by one, highlight moves to the item being spoken, boxes slide or scale"]]
The daily note is short on purpose: what was checked, what turned red, what was fixed and what's still open, so the service owner can read it in two minutes.
[[T08 metric | id=S21 | text="Week one" | tag="Synthetic example" | motion="counters: tickets 92; 'how do I' 53 (58%); knowledge articles 14 → 29" | beats=1.0;2.5;4.0 | sfx=tick | family=slide | slide_style="v1 multi-box slide, animated: boxes enter one by one, highlight moves to the item being spoken, boxes slide or scale"]]
Week one brought ninety-two tickets, and fifty-three were "how do I" questions. That's the cost of train-the-trainer with no end-user training. The knowledge base grew from fourteen articles to twenty-nine, because every repeated question became an article the same day.
[[PH photo | id=S21b | text="A super user in every hospital" | photo="Full-bleed: two people looking at a tablet in a hospital plant room, faces turned away, hands visible" | kw="two people tablet plant room; technician tablet together" | src="Pexels or Pixabay" | motion="slow push-in" | beats=1.0;5.0 | family=photo | query="two people tablet plant room" | fallback="drawn v3 line illustration of the same subject (two people looking at a tablet in a hospital plant room, faces turned away, hands visible), slow parallax; caption: A super user in every hospital"]]
It helped that every hospital had a named super user, trained before Go-Live, who answered most questions on the spot and sent the rest in as clean tickets.
[[T07 comparison | id=S22 | text="A standing rule, agreed on day three" | left="Under 50 records, tested script, backup: hypercare lead approves" | right="50 or more: service owner approves" | motion="a size slider; both sides keep the same locks: script, backup, reconciliation" | beats=1.0;4.0;7.0 | family=slide | slide_style="v1 multi-box slide, animated: boxes enter one by one, highlight moves to the item being spoken, boxes slide or scale"]]
On day three, the service owner agreed a standing rule. Data fixes under fifty records, with a tested script and a backup, could be approved by the hypercare lead and reported at the next stand-up. Bigger ones still went to the service owner.
[[T15 challenger | id=S23 | who=CHALLENGER | text="Isn't that just loosening control?" | motion="card slides up from the bottom" | family=drawn]]
**CHALLENGER:** Isn't a standing rule just loosening control?
[[T02 presenter | id=S24 | slot=[ADA ON SCREEN] | layout=full frame; a three-record fix waiting beside a signature clock | text="Control where the risk is" | motion="slow push-in" | beats=1.0;5.0 | family=drawn]]
**ADA:** It moves control to where the risk is. Small fixes still need a script, a backup and a reconciliation. It just stops a three-record fix waiting a day for a signature. The design episode says agree it before Go-Live. Here it took until day three, and that became a lesson.

## 4. Week two: causes, not tickets

[[CW chapter_wipe | id=S25 | chapter=4 | text="Week two: causes, not tickets" | hold=0.6 | sfx=whoosh | motion="0.6 s calendar-tear wipe; chapter bar updates" | family=drawn]]
[[T04 architecture | id=S26 | text="Group by cause" | nodes="Slow task searches; Admin rights left from testing; Repeat 'how do I' topics; Planned work explosion" | motion="scattered ticket cards fly into four cause buckets; bucket counters tick" | beats=1.0;2.5;4.0;5.5 | family=slide | slide_style="v1 multi-box slide, animated: boxes enter one by one, highlight moves to the item being spoken, boxes slide or scale"]]
**ADA:** In week two, the team stopped working tickets one at a time and grouped them by cause.
[[+ step=2 | text="11 + 19 + 6 tickets = 3 causes"]]
Eleven tickets about slow searches. Nineteen about the same three tasks. Six about the contractor portal. Three causes, not thirty-six problems.
[[+ step=3 | text="Fix each cause once"]]
Slow task searches came from an unfiltered default query. A filtered saved query fixed them for everyone at once. A security review found nine users with administrator rights left over from testing, removed the same day. And the drop-in sessions switched from general questions to the three tasks that caused most calls.
[[KT kinetic | id=S27 | text="Remove causes, not tickets." | motion="a ticket counter drops in steps as each bucket closes" | sfx=tick | family=drawn]]
New tickets fell to fifty-eight.
[[T11 pitfall | id=S27b | text="Portal rejects long descriptions" | fix="Known issue KI-07: helpdesk shortens text, adds a note; portal change requested; reviewed monthly" | motion="a long description hits a 500-character wall and bounces; the card flips to the known-issue fix" | beats=1.0;4.0;8.0 | family=drawn]]
That fall came from removing causes, not from closing faster. One cause couldn't be removed in time. The contractor portal rejected task descriptions over five hundred characters, about three tasks a week. It became a known issue with a workaround, an owner and a monthly review, and a lesson: ask interface partners for their field limits during design.
[[PH photo | id=S28 | text="Then the engineers called" | photo="Full-bleed: engineer's gloved hand holding a phone with a long list on screen, screen content blurred, plant room behind" | kw="gloved hand phone plant room; engineer phone hand" | src="Pexels or Pixabay" | motion="slow push-in on the phone" | beats=1.0;4.0 | family=photo | query="gloved hand phone plant room" | fallback="drawn v3 line illustration of the same subject (engineer's gloved hand holding a phone with a long list on screen, screen content blurred, plant room behind), slow parallax; caption: Then the engineers called"]]
And then the engineers at five hospitals called about their task lists.

## 5. The frequency problem

[[CW chapter_wipe | id=S29 | chapter=5 | text="The frequency problem" | hold=0.6 | sfx=whoosh | motion="0.6 s calendar-tear wipe; chapter bar updates" | family=drawn]]
[[T07 comparison | id=S30 | text="Every 3 months became every 3 weeks" | left="Old system: frequency 3, unit months (implied by schedule type)" | right="Import template: frequency 3, unit blank → defaulted to weeks" | motion="the number 3 stays; the unit flips from months to weeks; a calendar shows visits multiplying" | beats=1.0;4.0;8.0 | family=slide | slide_style="v1 multi-box slide, animated: boxes enter one by one, highlight moves to the item being spoken, boxes slide or scale"]]
**ADA:** Here's the most instructive issue of the six weeks. In the old system, the frequency field held the number three, and the unit, months, was implied by the schedule type. The import template had a separate unit column. For those schedules it was left blank, and the load defaulted it to weeks. Every three months became every three weeks.
[[T08 metric | id=S31 | text="The extent" | tag="Synthetic example" | motion="counters: schedules 1,120; hospitals 5; visits per year 4 → about 17" | beats=1.0;2.5;4.0 | sfx=tick | family=slide | slide_style="v1 multi-box slide, animated: boxes enter one by one, highlight moves to the item being spoken, boxes slide or scale"]]
That hit eleven hundred and twenty schedules, at the five hospitals whose data came from that old system. Four visits a year became about seventeen, and several hundred extra tasks landed in the first fortnight alone, on engineers who were already learning a new system.
[[T15 challenger | id=S32 | who=CHALLENGER | text="How did reconciliation miss it?" | motion="question card from the left; music dips" | family=drawn]]
**CHALLENGER:** How did the cutover reconciliation miss eleven hundred schedules?
[[T03 pip | id=S33 | pip=Ada | main="a count check shows 6,800 = 6,800 with a green tick; beside it, next-due dates drift apart in red" | text="Counts matched. Behaviour didn't." | motion="Ada PiP lower right" | beats=1.0;5.0 | family=drawn]]
**ADA:** It counted schedules, and the count was right: six thousand eight hundred in, six thousand eight hundred loaded. It never compared next-due dates.
[[T12 code | id=S34 | text="Behaviour check (illustrative)" | lang=sql | label="Illustrative, read-only, adapt to your extract" | motion="query types in; result rows highlight where the next-due date differs by more than 7 days" | beats=1.0;4.0;8.0 | family=slide | slide_style="v1 multi-box slide, animated: boxes enter one by one, highlight moves to the item being spoken, boxes slide or scale"]]
A behaviour check takes each migrated schedule, compares its next-due date in the old system with the first date the new one generates, and flags any difference of more than a few days. It would have flagged all eleven hundred and twenty before Go-Live.
[[T13 checklist | id=S35 | text="The fix" | items="One scripted correction for 1,120 schedules; Tested on a copy; Approved by the service owner (over 50 records); Next-due dates checked against the old system for a sample of 50; Extra tasks cancelled with a reason" | motion="items tick; a stamp 'service owner' lands on the approval line" | sfx=tick | beats=1.0;2.5;4.0;5.5;7.0 | family=slide | slide_style="v1 multi-box slide, animated: boxes enter one by one, highlight moves to the item being spoken, boxes slide or scale"]]
The fix was one scripted correction for all eleven hundred and twenty. Tested on a copy. Approved by the service owner, because it was well over fifty records. Checked against the old system's next-due dates for a sample of fifty. And the extra tasks were cancelled with a recorded reason.
[[KT kinetic | id=S36 | text="Reconcile behaviour, not just counts." | motion="a '=' sign between two counts morphs into two calendars lining up" | sfx=tick | family=drawn]]
The lesson: reconcile behaviour, not just counts.
[[T06 matrix | id=S37 | text="What 'behaviour' means" | cols="Count check; Behaviour check" | rows="Planned maintenance; Costs; Service levels" | motion="grid builds; behaviour column fills: next-due dates; open balances; due times on open jobs" | beats=1.0;2.5;4.0 | family=slide | slide_style="v1 multi-box slide, animated: boxes enter one by one, highlight moves to the item being spoken, boxes slide or scale"]]
For planned maintenance, that's next-due dates. For costs, open balances. For service levels, the due times on open jobs. A count that matches only proves the records arrived.
[[T04 architecture | id=S37b | text="Five whys, short version" | nodes="Schedules 4x too often; Unit defaulted to weeks; Template unit column optional and left blank; Mapping spec silent on units; Reconciliation counted, never compared dates" | motion="five boxes drop in a chain; the last two glow" | beats=1.0;2.0;3.0;4.0;5.0 | family=slide | slide_style="v1 multi-box slide, animated: boxes enter one by one, highlight moves to the item being spoken, boxes slide or scale"]]
The five whys went further. The unit column in the template was optional, the mapping specification never mentioned units, and the test migration had used a sample from a different source system, where units were explicit.

## 6. Rehearse, then close

[[CW chapter_wipe | id=S38 | chapter=6 | text="Rehearse, then close" | hold=0.6 | sfx=whoosh | motion="0.6 s calendar-tear wipe; chapter bar updates" | family=drawn]]
[[T11 pitfall | id=S39a | text="Find it on the due date?" | fix="Rehearse in week three on month-to-date data" | motion="card shakes, flips to the fix" | beats=1.0;4.0;8.0 | family=drawn]]
**ADA:** Week three was the month-end rehearsal: the full Power BI estates pack, on month-to-date data. It found two real problems. One clinic was missing from the hospital breakdown, and a cost measure double-counted tasks with two cost lines. Both were fixed and re-tested by Friday.
[[PH photo | id=S39b | text="Week five: the real month-end" | photo="Full-bleed: printed month-end report pack on a table beside a laptop, numbers unreadable" | kw="report pack laptop table; monthly report printout" | src="Pexels or Pixabay" | motion="Ken Burns 100 to 107%" | beats=1.0;5.0;9.0 | family=photo | query="report pack laptop table" | fallback="drawn v3 line illustration of the same subject (printed month-end report pack on a table beside a laptop, numbers unreadable), slow parallax; caption: Week five: the real month-end"]]
A rehearsal in week three gives you more than a week to fix structural problems calmly. Skip it, and you find them on working day three, with everyone waiting.
[[+ step=2 | text="Week four: fixes and a second dry run"]]
Week four was quieter on purpose. The team closed the rehearsal fixes, ran the three-way reconciliation a second time, and the steady-state lead started shadowing every ticket.
[[+ step=3 | text="Week five: refresh, green panel, three-way check"]]
Then the real thing. The month closed early in week five. A final refresh after the overnight extract. A green data health panel. And task counts and costs reconciled three ways, across MRI Evolution, Power BI and finance. One late purchase order explained the only difference, and the pack went out on working day three, the Friday of week five. Because the three-way check had been rehearsed twice, on the day it took an hour, not a morning.

## 7. Exit on evidence

[[CW chapter_wipe | id=S40a | chapter=7 | text="Exit on evidence" | hold=0.6 | sfx=whoosh | motion="0.6 s calendar-tear wipe; chapter bar updates" | family=drawn]]
[[KT kinetic | id=S39c | text="92 tickets became 8." | motion="a ticket counter rolls down from 92 to 8" | sfx=tick | family=drawn]]
**ADA:** Then weeks five and six, and the handover.
[[T09 chart | id=S40 | text="Six weeks in four lines" | tag="Synthetic example" | motion="four small line charts draw week by week: tickets 92 → 8; Level 1 resolution 45% → 71%; worst-day interface error rate 1.3% → 0.15%, under the 0.5% line from week 3; knowledge articles 29 → 44" | beats=1.0;3.0;5.0;7.0;9.0 | family=slide | slide_style="v1 multi-box slide, animated: boxes enter one by one, highlight moves to the item being spoken, boxes slide or scale"]]
From week five, the steady-state team handled every new ticket under supervision and ran both checks themselves. The numbers tell the story. New tickets fell from ninety-two to fifty-eight, then thirty-seven, twenty-six, fifteen and eight. Level one resolution rose from forty-five to seventy-one per cent. And interface errors fell from about one per cent on an average day to well under a tenth, with even the worst day inside tolerance from week three.
[[T05 migration_path | id=S41 | text="The exit meeting, Thursday of week six" | steps="No open P1 or P2: last P2 closed day 19, ten clear days; Interfaces: worst day in weeks 5 and 6 was 0.2%; Month-end: issued day 3, reconciled; Level 1: 68% and 71%; 44 articles and 3 runbooks accepted" | motion="the exit gate from the design episode: four lamps turn green one by one; the gate opens" | beats=1.0;3.0;5.0;7.0;9.0 | family=drawn]]
At the exit meeting on Thursday of week six, each criterion was checked against evidence. The last P2 had closed on day nineteen, ten working days earlier. The worst interface day in the last fortnight was zero point two per cent. Month-end was issued and reconciled.
[[PH photo | id=P01 | text="Accepted in writing" | photo="Full-bleed real photo: signed documents in binder on desk with pen; no identifiable faces, no logos" | kw="signed documents in binder on desk with pen" | src="Pexels or Pixabay" | motion="Ken Burns 100 to 107%" | beats=1.0;4.0 | family=photo | query="signed documents in binder on desk with pen" | fallback="drawn: an acceptance form with a signature line"]]
And level one ran at sixty-eight, then seventy-one per cent, with forty-four knowledge articles and three runbooks accepted in writing.
[[T15 challenger | id=S42 | who=CHALLENGER | text="And whatever's still open just carries on?" | motion="card slides in from the right" | family=drawn]]
**CHALLENGER:** And anything still open just carries on?
[[T03 pip | id=S43 | pip=Ada | main="a known-issue card with four fields filling: impact, workaround, owner, review date" | text="Only with an owner" | motion="Ada PiP lower left" | beats=1.0;5.0 | family=drawn]]
**ADA:** Only with an owner. Every open issue was fixed, accepted with a workaround, an owner and a review date, or transferred with notes. A known issue without an owner is just a problem that's been forgotten politely.
[[T13 checklist | id=S43b | text="The exit evidence pack" | items="Signed exit table with evidence links; Known issues with owners and review dates; Runbooks: daily checks, reprocessing, month-end; Baselines and the reconciliation pack; Change log of every production change; Service accounts own datasets and jobs" | motion="six documents stack into a binder; it closes with a green seal" | sfx=tick | beats=1.0;2.0;3.0;4.0;5.0;6.0 | family=slide | slide_style="v1 multi-box slide, animated: boxes enter one by one, highlight moves to the item being spoken, boxes slide or scale"]]
Hypercare closed on the Friday with an evidence pack: the signed exit table, the known issues, the runbooks, the baselines and reconciliation, a change log of every production change, and confirmation that service accounts now own the datasets and jobs. Total effort across six weeks was about a hundred and seventy-five person-days, heavy at the start, light at the end.

## 8. Lessons and close

[[CW chapter_wipe | id=S44 | chapter=8 | text="Lessons and close" | hold=0.6 | sfx=whoosh | motion="0.6 s calendar-tear wipe; chapter bar updates" | family=drawn]]
[[T06 matrix | id=S45 | text="Six lessons, each into a template" | cols="Came from; Goes into" | rows="Reconcile behaviour, not just counts; Agree the standing fix rule before Go-Live; Service accounts own datasets and jobs; Ask partners for field limits in design; Rehearse month-end in week three; Remove test admin rights before Go-Live" | motion="six rows build; each slides into a template folder icon" | beats=1.0;2.5;4.0;5.5;7.0;8.5 | family=slide | slide_style="v1 multi-box slide, animated: boxes enter one by one, highlight moves to the item being spoken, boxes slide or scale"]]
**ADA:** The team wrote six lessons, each into a template so the next Go-Live starts with it. Reconcile behaviour, not just counts. Agree the standing fix rule before Go-Live. Give datasets and jobs to monitored service accounts at cutover. Ask interface partners for their field limits during design. Rehearse month-end in week three. And remove administrator rights left from testing before Go-Live.
[[T02 presenter | id=S46 | slot=[ADA ON SCREEN] | layout=full frame; recap cards beside Ada | text="Key takeaways" | motion="three recap cards stack: Sign the exit early; Staff to the risk; Reconcile behaviour" | beats=1.0;4.0;7.0;10.0 | family=drawn]]
So: sign the exit criteria before Go-Live, staff to the risk, and reconcile behaviour, not just counts. Know your organisation's own clock, too. Here, estates never stops, so the plan had two checks a day. A school estate might treat the first week of term as week one. A leisure site might move its check to six in the morning, before the gates open.
One thing to try before your next Go-Live: run a next-due-date comparison on a sample of fifty migrated schedules. It takes an afternoon. The article has the day-in-week-one timeline, the behaviour query, the effort budget and the exit pack.
[[KT kinetic | id=S47 | text="That closes the series." | motion="the series' five episode tiles light up in a row" | sfx=tick | family=drawn]]
And that closes the Support and Hypercare series.
[[EC end_card | id=S99 | text="Flavio Negri, Director and Chief Architect, SCAITECHS LTD" | pointers="Article on scaitechs.com; Playlist: Support and Hypercare (all episodes)" | disclaimer="General information only, not professional advice. All organisations, people and figures are synthetic. SCAITECHS LTD accepts no responsibility for errors in calculations, information or advice." | ai_notice="Ada is an AI-generated presenter. The voice is synthetic." | affiliation="SCAITECHS is independent and not affiliated with MRI Software or Microsoft." | motion="end card elements slide in staggered; music rises after the last word" | family=drawn]]
**NARRATION:** Thanks for watching. Ada and her voice are AI-generated, and every example is synthetic. SCAITECHS is independent and not affiliated with MRI Software or Microsoft.

---

## Data payloads (YAML, keyed by scene id)

```yaml
data:
  S07:
    counters:
      - {label: "Assets", value: 21500}
      - {label: "Planned maintenance schedules", value: 6800}
      - {label: "Engineers", value: 160}
      - {label: "Task history", value: "1 year"}
      - {label: "Interfaces", value: 3}
  S10:   # person-days per fortnight, illustrative (see article effort table; total 175)
    groups: ["Weeks 1-2", "Weeks 3-4", "Weeks 5-6"]
    series:
      - {name: "Build team (functional, technical, data)", values: [30, 25, 10]}
      - {name: "Reporting lead", values: [5, 10, 5]}
      - {name: "Steady-state lead", values: [5, 5, 10]}
      - {name: "Hypercare lead and Level 1 triage", values: [30, 30, 10]}
  S14:
    columns: ["Green", "Red"]
    rows:
      - ["Interface error rate", "<= 0.5% on every interface", "> 0.5%, or any error on a sequential queue"]
      - ["Scheduled jobs and PPM generation", "All ran", "Any failed or did not run"]
      - ["Counts against baseline", "All movement explained", "Any unexplained movement"]
      - ["Power BI refresh", "Succeeded", "Failed or disabled"]
      - ["New tickets vs forecast", "Within forecast", "Above forecast, or any P1"]
      - ["Contractor portal sync", "Synced, no rejects", "Any rejected task"]
  S21:
    counters:
      - {label: "Tickets", value: 92}
      - {label: "'How do I'", value: "53 (58%)"}
      - {label: "Knowledge articles", value: "14 → 29"}
  S31:   # 52 / 12 = 4.3 times more often; 4 visits a year -> 52/3 = 17.3
    counters:
      - {label: "Schedules affected", value: 1120}
      - {label: "Hospitals", value: 5}
      - {label: "Visits per year", value: "4 → about 17"}
  S34:   # illustrative behaviour check, run on a staging copy holding both systems' next-due dates
    code: |
      SELECT m.schedule_ref, o.next_due AS old_next_due, n.first_generated AS new_first_due,
             DATEDIFF(day, o.next_due, n.first_generated) AS diff_days      -- SQL SERVER
      FROM   stage.schedule_map m
      JOIN   stage.old_schedule o ON o.schedule_ref = m.old_ref
      JOIN   stage.new_schedule n ON n.schedule_ref = m.new_ref
      WHERE  ABS(DATEDIFF(day, o.next_due, n.first_generated)) > 7;
  S37:
    columns: ["Count check", "Behaviour check"]
    rows:
      - ["Planned maintenance", "Schedules migrated", "Next-due dates match"]
      - ["Costs", "Cost lines migrated", "Open balances match"]
      - ["Service levels", "Open jobs migrated", "Due times on open jobs match"]
  S45:
    columns: ["Came from", "Goes into"]
    rows:
      - ["Reconcile behaviour, not just counts", "Frequency problem", "Migration checklist"]
      - ["Agree the standing fix rule before Go-Live", "Week one, day three", "Hypercare plan template"]
      - ["Service accounts own datasets and jobs", "Refresh owner mailbox", "Cutover checklist"]
      - ["Ask partners for field limits in design", "Known issue KI-07", "Integration design checklist"]
      - ["Rehearse month-end in week three", "Missing clinic, double count", "Hypercare plan template"]
      - ["Remove test admin rights before Go-Live", "Week-two security review", "Cutover checklist"]
  S40:   # synthetic weekly metrics
    groups: ["Wk1", "Wk2", "Wk3", "Wk4", "Wk5", "Wk6"]
    series:
      - {name: "New tickets", values: [92, 58, 37, 26, 15, 8]}
      - {name: "Level 1 resolution %", values: [45, 53, 60, 64, 68, 71]}
      - {name: "Worst-day interface error rate %", values: [1.3, 0.7, 0.4, 0.3, 0.2, 0.15]}
      - {name: "Weekly average interface error rate %", values: [0.9, 0.5, 0.25, 0.15, 0.08, 0.06]}
      - {name: "Knowledge articles", values: [29, 35, 38, 40, 42, 44]}
    tolerance: 0.5
```
