---
title: "Hypercare After a CAFM or EAM Go-Live: Design It Before You Need It"
series: "Support and Hypercare"
episode_key: sup_ep02
presenter: Ada
version: "v4.0 rewrite draft, 22 Dec 2026"
clearance: public
standard: "SCAITECHS Video Visual Standard v3 (cue format of MAS92_Ep00_SceneCues_v3.1)"
next: "Worked Example: A Month-End KPI Failure in MRI Evolution and Microsoft Power BI"
identity: {motif: "gate posts and a horizon line", hook_style: "calendar pages flipping to 'Week 7', then freezing", chapter_card: "gate swings open", accent: "#3D5AFE indigo", hero_diagram: "S10 exit gate: four criteria lamps that must all turn green before the gate opens"}
parts: {1: ["0", "0B", "1"], 2: ["2"], 3: ["3", "4"], 4: ["5"], 5: ["6"], 6: ["7", "8"]}
---

# Hypercare After a CAFM or EAM Go-Live: Design It Before You Need It

**Series:** Support and Hypercare. **Presenter:** Ada (AI-generated, labelled on screen). Challenger lines use the placeholder `CHALLENGER` (no voice chosen).
**Scope split with the six-week worked example:** this episode is the design: what to decide and sign before Go-Live. The worked example later in the series shows a plan running week by week. No week-by-week story here.
**Accent:** indigo #3D5AFE on deep navy #0B1726; status colours green #2E9E5B, amber #F2A93B, red #C62828. Fonts Inter / JetBrains Mono. Photos: Pexels or Pixabay only; no logos, no recognisable people.

## Visual families (addendum 22 Dec 01:40)
- Every scene cue carries `family=drawn | photo | slide`. drawn = new v3 engine scenes; photo = real stock photo or B-roll with slow Ken Burns (no identifiable faces, no logos), each with `query=` (stock search) and `fallback=` (drawn illustration if no licence-safe image is found); slide = version-1-style multi-box slide, animated (boxes enter one by one, highlight moves, boxes slide or scale).
- Never more than 2 scenes in a row from one family (chapter wipes and the end card are ignored); at least 8 photo and 6 slide scenes. `[ADA ON SCREEN]` presenter shots tagged photo sit Ada's PiP over a real photo plate.

---

## 0. Hook

[[T01 hook_burst | id=S01 | style=calendar | text="Week 7." | broll="Drawn plate: meeting room at dusk, empty chairs around a table, a wall calendar" | kw="empty meeting room dusk; conference table calendar" | src="Pexels or Pixabay" | motion="calendar pages flip fast from 'Go-Live' to 'Week 7' and freeze; three red 'P2' tags pin to the calendar" | beats=0.5;1.2;2.0;3.0 | sfx=whoosh | family=drawn]]
**ADA:** Week seven after Go-Live. The budget's gone. The build team's gone. Three P2s are still open.
[[TS title_slide | id=S02 | text="Hypercare After a CAFM or EAM Go-Live" | series="Support and Hypercare" | subtitle="Design it before you need it" | motion="title rises behind two gate posts; the gate stays closed" | beats=0.8;1.8 | family=drawn]]
And someone asks: "Are we out of hypercare?" Nobody can answer.

## 0B. Roadmap

[[T02 presenter | id=S03 | slot=[ADA ON SCREEN] | layout=Ada PiP over a real photo plate (empty project office after hours, desks cleared); the closed gate drawn on the right | lower_third="Ada, AI-generated presenter, SCAITECHS Academy" | text="AI-generated presenter" | motion="gentle push-in" | family=photo | query="empty office desks after hours" | fallback="drawn v3 line illustration of the same subject (empty office desks after hours), slow parallax; caption: AI-generated presenter"]]
**ADA:** I'm Ada, an AI-generated presenter. Nobody can answer because nobody wrote down what "out" means. Today, how to design hypercare before Go-Live, so that question has an answer.
[[T14 timeline | id=S04 | text="What to decide before Go-Live" | steps="What hypercare is for; Exit criteria you can score; Baselines; The morning check; Decision rights; People and vendors; Five questions" | motion="roadmap line draws towards the gate; seven milestones pop as named" | beats=0.5;1.1;1.7;2.3;2.9;3.5;4.1 | family=slide | slide_style="v1 multi-box slide, animated: boxes enter one by one, highlight moves to the item being spoken, boxes slide or scale"]]
What hypercare is for. Exit criteria you can actually score. Baselines. The morning check, with one tolerance. Who decides what. People and vendors. And five questions to ask before you sign. By the end, that week-seven meeting will take five minutes.

## 1. What hypercare is for

[[CW chapter_wipe | id=S05 | chapter=1 | text="What hypercare is for" | hold=0.6 | sfx=whoosh | motion="0.6 s gate-swing wipe; chapter bar updates" | family=drawn]]
[[PH photo | id=S06 | text="Real load. Real calendars." | photo="Full-bleed: busy railway station concourse at rush hour, motion blur, no faces identifiable" | kw="station rush hour motion blur; crowd blur concourse" | src="Pexels or Pixabay" | motion="Ken Burns 100 to 107%" | beats=1.0;4.0 | family=photo | query="station rush hour motion blur" | fallback="drawn v3 line illustration of the same subject (busy railway station concourse at rush hour, motion blur, no faces identifiable), slow parallax; caption: Real load. Real calendars."]]
**ADA:** Testing proves a system can work. The first weeks of live running prove whether it does, under real load, real calendars and real people.
[[T04 architecture | id=S07 | text="Where hidden problems surface" | nodes="Data under real workload; Interfaces at real volume; Scheduled jobs on real calendars; Users on unscripted paths; Reports on a full month" | motion="five tiles light one by one around a 'Go-Live' marker; each gets a small warning pulse" | beats=1.0;2.2;3.4;4.6;5.8 | family=slide | slide_style="v1 multi-box slide, animated: boxes enter one by one, highlight moves to the item being spoken, boxes slide or scale"]]
Data meets real workloads. Interfaces meet volumes they never saw in testing. Scheduled jobs meet real shifts. Users find paths nobody scripted. And reports meet a full month of live data for the first time.
[[T07 comparison | id=S08 | text="Hypercare is not..." | left="A project extension; the home of cut enhancements" | right="A planned period of extra support, ending on evidence" | motion="left side crosses out item by item; right side glows" | beats=1.0;4.0;7.0 | family=slide | slide_style="v1 multi-box slide, animated: boxes enter one by one, highlight moves to the item being spoken, boxes slide or scale"]]
Hypercare is the planned period of extra support that covers that window. It isn't an extension of the project, and it isn't where the enhancements cut from scope finally get built. Every hour spent on one of those is an hour not spent on stability.
[[KT kinetic | id=S09 | text="Several weeks. Not forever." | motion="words punch; a slider settles between 2 and 8 weeks" | sfx=tick | family=drawn]]
How long? Typically several weeks, and long enough to include one full month-end.
[[T07 comparison | id=S09a | text="Three phases, three owners" | left="Hypercare: extra support, build team on hand, daily review" | right="Warranty: vendor or partner fixes defects; Steady state: normal service levels" | motion="three columns slide in; the boundary lines between them draw as dates with owners" | beats=1.0;4.0;7.0;10.0 | family=slide | slide_style="v1 multi-box slide, animated: boxes enter one by one, highlight moves to the item being spoken, boxes slide or scale"]]
Keep three things apart. Hypercare is extra support with the build team on hand. Warranty is the vendor or partner fixing defects they own, often on a different clock. And steady state is your normal service, with normal service levels. Write the boundaries down, with an owner for each.
[[T13 checklist | id=S09c | text="Ready to start hypercare?" | items="Exit criteria signed; Baselines captured; Morning check rehearsed; Rota and contacts published; Known issues from testing listed" | motion="five entry checks tick; a 'Go' lamp turns green only after the last" | sfx=tick | beats=1.0;2.5;4.0;5.5;7.0 | family=slide | slide_style="v1 multi-box slide, animated: boxes enter one by one, highlight moves to the item being spoken, boxes slide or scale"]]
And give hypercare its own entry criteria. Exit criteria signed. Baselines captured. The morning check rehearsed at least once in the final test cycle. The rota and contact list published. And the known issues from testing written down, so nobody rediscovers them as new tickets.

## 2. Exit criteria you can score

[[CW chapter_wipe | id=S09b | chapter=2 | text="Exit criteria you can score" | hold=0.6 | sfx=whoosh | motion="0.6 s gate-swing wipe; chapter bar updates" | family=drawn]]
[[T05 migration_path | id=S10 | text="The exit gate" | steps="No critical issues; Key processes running; Service levels met; Support team copes alone" | source="Examples from Microsoft's Dynamics 365 implementation guide" | motion="four lamps on the gate post light amber one by one as named; the gate stays shut" | beats=1.0;2.5;4.0;5.5 | family=drawn]]
Microsoft's implementation guide gives good example exit criteria. No critical issues. Key processes running efficiently. Service levels met. And a support team that can resolve most issues without extra help.
[[T11 pitfall | id=S11 | text="'Key processes running efficiently'" | fix="Turn each into a number, a period and a source" | motion="the vague phrase wobbles and cracks; the fix card flips in" | beats=1.0;4.0 | family=drawn]]
They're the right ideas. But "running efficiently" can't be scored on a Thursday afternoon. Each criterion needs a number, a period, and a place the evidence comes from.
[[T13 checklist | id=S12 | text="Four criteria, each measurable" | items="No open P1 or P2 for 10 working days; Every interface at or under 0.5% errors, 10 working days; First month-end issued on time, reconciled three ways; Level 1 resolves 65% for 2 weeks; runbooks accepted" | motion="items type in one by one; each gets an evidence chip: ticket log, health-check log, reconciliation pack, acceptance form" | sfx=tick | beats=1.0;4.0;7.0;10.0;13.0 | family=slide | slide_style="v1 multi-box slide, animated: boxes enter one by one, highlight moves to the item being spoken, boxes slide or scale"]]
So write them like this. No open P1 or P2 for ten consecutive working days. Every interface at or under half a per cent errors, every working day, for ten working days. The first month-end issued on time and reconciled three ways: platform, reports and finance. And level one resolving at least sixty-five per cent of tickets for two weeks, with runbooks and the knowledge base accepted by the team taking over.
[[T02 presenter | id=S13 | slot=[ADA ON SCREEN] | layout=full frame; a signature line slides under the four criteria | text="Signed before Go-Live" | motion="slow push-in; signature draws" | beats=1.0;5.0 | family=drawn]]
**ADA:** Then the service owner signs them before Go-Live. That signature turns the exit meeting into a check of evidence, not a negotiation.
Here's how scoring works in practice. The interface criterion needs ten working days in a row with every interface at or under half a per cent.
[[T09 chart | id=S13b | text="Ten days in a row" | tag="Synthetic example" | motion="daily bars for 14 working days; day 6 spikes to 0.6% in red and the day counter resets to zero; days 7 to 14 stay green and the counter climbs to 8" | beats=1.0;3.0;5.0;7.0 | family=slide | slide_style="v1 multi-box slide, animated: boxes enter one by one, highlight moves to the item being spoken, boxes slide or scale"]]
In this synthetic log, day six hit zero point six per cent on the finance interface. That's red, so the count restarts. On day fourteen, the count stands at eight. The criterion isn't met yet, and everyone can see exactly when it could be: two more clean days, so day sixteen at the earliest. The steering group can plan the exit meeting for that week.
[[KT kinetic | id=S13c | text="A red day resets the count." | motion="a counter spins back to zero, then ticks up" | sfx=tick | family=drawn]]
One red day resets the count. No arguments.
[[T06 matrix | id=S13d | text="Rules for a mixed result" | cols="Decision" | rows="All met; Partly met; Not met" | motion="three rows build" | beats=1.0;2.0;3.0 | family=slide | slide_style="v1 multi-box slide, animated: boxes enter one by one, highlight moves to the item being spoken, boxes slide or scale"]]
And decide the rules for a mixed result now. All met: exit. Partly met: either exit with named conditions, owners and dates, or extend by one week with a new end condition. What you mustn't do is exit and quietly ignore the "partly" lines.
[[T15 challenger | id=S15 | who=CHALLENGER | text="Why not just set an end date?" | motion="question card slides in from the right; music dips" | family=drawn]]
**CHALLENGER:** Wouldn't a fixed end date be simpler?
[[T03 pip | id=S16 | pip=Ada | main="a calendar with a date circled; the gate beside it opens only when its lamps are green" | text="Plan a date. Exit on evidence." | motion="Ada PiP lower right" | beats=1.0;5.0;9.0 | family=drawn]]
**ADA:** Plan a date, by all means, and resource to it. But exit on evidence. Panorama Consulting lists hypercare that drags on as a real risk: costs rise and nobody is clearly accountable. Criteria fix both.

## 3. Baselines

[[CW chapter_wipe | id=S17 | chapter=3 | text="Baselines" | hold=0.6 | sfx=whoosh | motion="0.6 s gate-swing wipe; chapter bar updates" | family=drawn]]
[[PH photo | id=S18 | text="Count it before you go live" | photo="Full-bleed: warehouse shelving with labelled boxes, hand holding a clipboard, no faces" | kw="warehouse shelves clipboard; inventory count" | src="Pexels or Pixabay" | motion="slow pan right" | family=photo | query="warehouse shelves clipboard" | fallback="drawn v3 line illustration of the same subject (warehouse shelving with labelled boxes, hand holding a clipboard, no faces), slow parallax; caption: Count it before you go live"]]
**ADA:** Without baselines, nobody can prove whether the data has drifted.
[[T09 chart | id=S19 | text="Cutover baseline" | tag="Synthetic example" | motion="bars build per object: sites, locations, assets, active schedules, open work, people, stock lines; a dotted 'baseline' line locks over each" | beats=1.0;2.0;3.0;4.0;5.0 | family=drawn]]
At cutover, capture counts and totals for every object that matters: sites, locations, assets, active schedules, open work, people, stock and open order values.
[[KT kinetic | id=S20 | text="Explain every move." | motion="a bar twitches; a question mark appears; a ticket icon attaches" | sfx=tick | family=drawn]]
After that, any movement nobody can explain becomes a ticket.
[[T08 metric | id=S20b | text="Day four: assets" | tag="Synthetic example" | motion="counters: baseline 18,950; today 18,890; explained disposals 48; unexplained 12 turns red and becomes a ticket" | beats=1.0;2.5;4.0;5.5 | sfx=tick | family=slide | slide_style="v1 multi-box slide, animated: boxes enter one by one, highlight moves to the item being spoken, boxes slide or scale"]]
For example: eighteen thousand nine hundred and fifty assets at cutover, eighteen thousand eight hundred and ninety on day four. Sixty fewer. Forty-eight are disposals logged by users. Twelve nobody can explain. Those twelve are a ticket, today, while the trail is fresh.
[[T03 pip | id=S20c | pip=Ada | main="the same SQL query card runs twice: at cutover and on day one" | text="Test the baseline query too" | motion="Ada PiP lower right; both results match" | family=drawn]]
**ADA:** One practical tip: run the baseline queries on day one as well as at cutover, so the queries themselves are proven before you rely on them.

## 4. The morning check, with one tolerance

[[CW chapter_wipe | id=S21 | chapter=4 | text="The morning check, with one tolerance" | hold=0.6 | sfx=whoosh | motion="0.6 s gate-swing wipe; chapter bar updates" | family=drawn]]
[[T13 checklist | id=S22 | text="Before users arrive" | items="Interface errors; Scheduled jobs and maintenance generation; Overnight loads; Counts against baseline; Report refreshes; New tickets against forecast" | motion="six items tick as named; a clock in the corner reads 07:45" | sfx=tick | beats=1.0;2.0;3.0;4.0;5.0;6.0 | family=slide | slide_style="v1 multi-box slide, animated: boxes enter one by one, highlight moves to the item being spoken, boxes slide or scale"]]
**ADA:** Design the morning check now: what runs before users arrive, who runs it, and what turns each line red. Interface errors. Scheduled jobs, including maintenance generation. Overnight loads. Counts against the baseline. Report refreshes. New tickets against the forecast.
[[T08 metric | id=S23 | text="One interface tolerance" | motion="formula types: errors / messages x 100; counters: 12 / 4,000 = 0.3%; a traffic light settles on amber" | beats=1.0;3.0;5.0 | sfx=tick | family=drawn]]
Pick one interface tolerance and use it everywhere: in the check, in the exit criteria, in the reports. Here it's half a per cent. Errors divided by messages, per interface, per day. Twelve errors in four thousand messages is zero point three per cent: amber, inside tolerance.
[[T06 matrix | id=S24 | text="Green, amber, red" | cols="Interface error rate" | rows="Green; Amber; Red" | motion="three rows build; the red row adds 'or any error on a sequential queue' in bold" | beats=1.0;2.5;4.0 | family=slide | slide_style="v1 multi-box slide, animated: boxes enter one by one, highlight moves to the item being spoken, boxes slide or scale"]]
Green is under a tenth of a per cent. Amber up to half a per cent. Red above that, or any error at all on a sequential queue, because one failed message there holds up everything behind it.
[[+ step=2 | text="Where to look: reprocessing screen; import and export logs"]]
Name where each person looks. In Maximo and Maximo Application Suite, that's the integration framework's message reprocessing application. In MRI Evolution, it's the import and export logs your release provides. Same check, different screen.
[[T15 challenger | id=S25 | who=CHALLENGER | text="So amber can wait?" | motion="card slides up from the bottom" | family=drawn]]
**CHALLENGER:** So if it's amber, it can wait?
[[T03 pip | id=S26 | pip=Ada | main="a map with depot pins; all amber errors cluster on one pin" | text="Amber with a pattern = ticket" | tag="Synthetic example" | motion="Ada PiP lower left; error dots fly to one depot" | beats=1.0;4.0;7.0 | family=drawn]]
**ADA:** Not always. A synthetic logistics company saw zero point four per cent errors on its parts interface on day three. Amber. But every error came from one depot, where new bin codes didn't match. So add one rule: amber with a pattern is a ticket.
[[T14 timeline | id=S27 | text="Reports fail quietly" | steps="Four failed refreshes in a row; Schedule switched off; Email to the owner; Two months without visits: refresh paused" | source="Microsoft Learn, Power BI refresh" | motion="refresh icons turn red one by one; a toggle flips off; an envelope flies to an unread mailbox; a calendar skips two months" | beats=1.0;2.5;4.0;5.5 | family=slide | slide_style="v1 multi-box slide, animated: boxes enter one by one, highlight moves to the item being spoken, boxes slide or scale"]]
Reports need the same attention. Microsoft Power BI pauses scheduled refresh on a model nobody has visited for two months, and switches it off after repeated failures, telling only the owner. So, at cutover, move ownership to a monitored service account.
[[PH photo | id=S27b | text="15 minutes. Decisions, not status." | photo="Full-bleed: small team standing around a whiteboard with sticky notes, faces not identifiable, shot from behind" | kw="team standup whiteboard from behind; standing meeting sticky notes" | src="Pexels or Pixabay" | motion="Ken Burns 100 to 106%" | beats=1.0;4.0 | family=photo | query="team standup whiteboard from behind" | fallback="drawn v3 line illustration of the same subject (small team standing around a whiteboard with sticky notes, faces not identifiable, shot from behind), slow parallax; caption: 15 minutes. Decisions, not status."]]
The check feeds a fifteen-minute stand-up focused on decisions, not status. Then a daily note, at the same time every day: what was checked, what turned red, what's fixed, what's open, and when the next update is.
[[T09 chart | id=S27c | text="Five trends, every day" | tag="Synthetic shape" | motion="small multiples draw: open P1-P2 falling; 'how do I' share falling; Level 1 resolution rising; reopen rate flat and low; interface error rate falling under the 0.5% line" | beats=1.0;2.0;3.0;4.0;5.0 | family=drawn]]
And watch trends, not single days. Open P1 and P2 tickets. The share of "how do I" questions. Level one resolution. The reopen rate. And the interface error rate against that same half per cent line. If open issues aren't falling by the end of week two, something structural is wrong, and it goes to the steering group.

## 5. Decision rights

[[CW chapter_wipe | id=S28 | chapter=5 | text="Decision rights" | hold=0.6 | sfx=whoosh | motion="0.6 s gate-swing wipe; chapter bar updates" | family=drawn]]
[[PH photo | id=S29 | text="08:00, day two" | photo="Full-bleed: wall clock at 8 o'clock above an office doorway, soft morning light" | kw="office wall clock morning; clock eight" | src="Pexels or Pixabay" | motion="Ken Burns 100 to 106%; second hand ticks" | family=photo | query="office wall clock morning" | fallback="drawn v3 line illustration of the same subject (wall clock at 8 o'clock above an office doorway, soft morning light), slow parallax; caption: 08:00, day two"]]
**ADA:** Eight o'clock on day two, a data fix is ready. Who approves it? If you're deciding that on day two, you're already late.
[[T06 matrix | id=S30 | text="Who decides" | cols="Recommends; Decides" | rows="Pause an interface; Data fix under the agreed size; Data fix above it; Accept a known issue; Extend hypercare" | motion="grid builds row by row; 'Decides' column fills: service owner, hypercare lead, service owner, service owner, steering group" | beats=1.0;2.0;3.0;4.0;5.0 | family=slide | slide_style="v1 multi-box slide, animated: boxes enter one by one, highlight moves to the item being spoken, boxes slide or scale"]]
Write down who recommends and who decides. Pausing an interface. A small data fix. A large one. Accepting a known issue. Extending hypercare.
[[+ step=2 | text="Known issue = impact, workaround, owner, review date"]]
And define what a known issue is: impact, workaround, owner and review date. Without an owner and a date, it isn't a known issue. It's a forgotten one.
[[T07 comparison | id=S31 | text="A standing rule for small fixes" | left="Under the agreed size: hypercare lead approves, reports at stand-up" | right="Above it: service owner approves" | motion="a size slider sets the boundary; both sides keep the same three locks: script, backup, reconciliation" | beats=1.0;4.0;7.0 | family=slide | slide_style="v1 multi-box slide, animated: boxes enter one by one, highlight moves to the item being spoken, boxes slide or scale"]]
A standing rule for small fixes saves days. Under an agreed number of records, say fifty, with a tested script and a backup, the hypercare lead approves and reports it at stand-up. Above it, the service owner decides.
[[PH photo | id=P01 | text="Small fixes, same locks" | photo="Full-bleed real photo: padlock on a metal door close up; no identifiable faces, no logos" | kw="padlock on a metal door close up" | src="Pexels or Pixabay" | motion="Ken Burns 100 to 107%" | beats=1.0;4.0 | family=photo | query="padlock on a metal door close up" | fallback="drawn: three padlocks on a slider"]]
Both still need a reconciliation.
[[T04 architecture | id=S32 | text="Regulated? Plan the route." | nodes="Fix prepared; Tested on a copy; Quality assurance approval; Before-and-after evidence; Change record" | tag="Synthetic example" | motion="a validated-change pipeline draws node by node; a 'QA' stamp lands" | beats=1.0;2.0;3.0;4.0;5.0 | family=slide | slide_style="v1 multi-box slide, animated: boxes enter one by one, highlight moves to the item being spoken, boxes slide or scale"]]
In regulated settings, go further. At a synthetic laboratory, calibration due dates came out a week late after Go-Live. The correction needed quality assurance approval and before-and-after evidence, exactly like a validated change. Plan that route before Go-Live, not when the first problem appears.
[[KT kinetic | id=S32b | text="Emergency lane. Same locks." | motion="a fast lane opens beside a slow lane; three padlocks ride along both" | sfx=tick | family=drawn]]
The same goes for change. Agree an emergency lane in your change process now.
[[T05 migration_path | id=S32c | text="Emergency change, same controls" | steps="Raised with evidence; Tested on a copy; Approved by the named decider; Applied with a backup; Logged and reconciled" | motion="a token travels the lane quickly; every gate still lights" | beats=1.0;2.0;3.0;4.0;5.0 | family=drawn]]
It's faster, not looser: evidence, a test on a copy, approval by the named decider, a backup, and a log entry with a reconciliation. Hypercare is when people are tempted to skip steps, so that lane has to be quick enough that nobody wants to.

[[PH photo | id=S32d | text="The first month-end is planned" | photo="Full-bleed: wall calendar with the last days of the month circled, pen beside it" | kw="calendar month end circled; planner pen calendar" | src="Pexels or Pixabay" | motion="Ken Burns 100 to 106%" | beats=1.0;4.0;8.0 | family=photo | query="calendar month end circled" | fallback="drawn v3 line illustration of the same subject (wall calendar with the last days of the month circled, pen beside it), slow parallax; caption: The first month-end is planned"]]
**ADA:** And put the first month-end into the plan as an event, with its own decisions. A rehearsal date on month-to-date data. Who reconciles platform, reports and finance. Who stays on hand through the close. And a small data health panel on each key report, counting records with no target or unknown category. It should read zero.

## 6. People and vendors

[[CW chapter_wipe | id=S33 | chapter=6 | text="People and vendors" | hold=0.6 | sfx=whoosh | motion="0.6 s gate-swing wipe; chapter bar updates" | family=drawn]]
[[T09 chart | id=S34 | text="Effort follows the risk" | motion="stacked area chart over six weeks: build team falls, steady-state team rises, crossing in week four; a month-end spike for the reporting lead" | beats=1.0;3.0;5.0 | family=drawn]]
**ADA:** The people who built the configuration and migrated the data must stay, at least for the first fortnight, when data questions arrive fastest. And the steady-state support lead joins on day one, not on the day of handover.
[[T13 checklist | id=S34b | text="A small team, clear roles" | items="Hypercare lead; Functional lead; Technical and integration lead; Data lead; Reporting lead; Steady-state support lead" | motion="six role cards fan out; each gets a named deputy chip" | sfx=tick | beats=1.0;2.0;3.0;4.0;5.0;6.0 | family=slide | slide_style="v1 multi-box slide, animated: boxes enter one by one, highlight moves to the item being spoken, boxes slide or scale"]]
Keep the team small, with clear roles: a hypercare lead, functional, technical and data leads, a reporting lead who ramps up towards month-end, and that steady-state lead. Give every role a named deputy, because nobody can be on call for six weeks straight.
[[KT kinetic | id=S35 | text="Book them, or lose them." | motion="calendar blocks lock with a padlock" | sfx=tick | family=drawn]]
Book them in writing, or, as Microsoft's guide warns, they drift to the next phase.
[[PH photo | id=S36 | text="Read the vendor's small print" | photo="Full-bleed: printed service document with a highlighter pen, text unreadable" | kw="contract highlighter document; reading contract" | src="Pexels or Pixabay" | motion="slow push-in" | family=photo | query="contract highlighter document" | fallback="drawn v3 line illustration of the same subject (printed service document with a highlighter pen, text unreadable), slow parallax; caption: Read the vendor's small print"]]
Then read your vendor's small print.
[[T13 checklist | id=S37 | text="MRI Evolution: check in writing" | items="Early life support: how long?; End-user training: excluded unless added; Train-the-trainer: who trains the rest?" | source="MRI Evolution G-Cloud 15 service definition, Jan 2026" | motion="three items appear with a question tag each; the training row turns amber" | sfx=tick | beats=1.0;3.5;6.0 | family=slide | slide_style="v1 multi-box slide, animated: boxes enter one by one, highlight moves to the item being spoken, boxes slide or scale"]]
MRI's published service definition for Evolution offers early life support for a defined period, so get the length in writing. End-user training is excluded unless added by change control, and the standard approach is train-the-trainer. Plan for that, or week one fills with "how do I" questions.
[[PH photo | id=S37b | text="One super user per site" | photo="Full-bleed: technician showing a tablet screen to a colleague in a plant room, faces turned away" | kw="technician tablet plant room; maintenance worker tablet" | src="Pexels or Pixabay" | motion="slow push-in" | beats=1.0;4.0 | family=photo | query="technician tablet plant room" | fallback="drawn v3 line illustration of the same subject (technician showing a tablet screen to a colleague in a plant room, faces turned away), slow parallax; caption: One super user per site"]]
The cheapest answer is a super user on every site or shift, trained before Go-Live, with a direct line to the hypercare team. They answer most "how do I" questions where they happen, and pass the rest on as clean tickets.
[[T14 timeline | id=S38 | text="Old platform, new platform" | steps="Maximo 7.6.1.x base support ended 30 Sep 2025; Hypercare on the new platform; Old system read-only; Old support contract ends" | motion="two lanes draw in parallel; the old lane fades to grey after the read-only milestone" | beats=1.0;2.5;4.0;5.5 | family=drawn]]
And if you're leaving Maximo seven point six point one, remember IBM's base support ended in September twenty twenty-five. Plan hypercare, the old system going read-only, and the end of the old support contract as one timeline.

## 7. Five questions before you sign

[[CW chapter_wipe | id=S39 | chapter=7 | text="Five questions before you sign" | hold=0.6 | sfx=whoosh | motion="0.6 s gate-swing wipe; chapter bar updates" | family=drawn]]
[[T10 risk_heatmap | id=S40 | text="Predictable pitfalls" | rows="Unclear ownership; Every ticket critical; Ticket volume as comfort; Slow data fixes; Hypercare that drags on" | source="Panorama Consulting, ERP hypercare checklist, 2026" | motion="five risks drop onto a 5x5 grid at high impact; each slides to low as its fix is named" | beats=1.0;2.0;3.0;4.0;5.0 | family=drawn]]
**ADA:** The pitfalls are predictable, and Panorama's checklist names most of them. Unclear ownership. Every ticket marked critical. Lots of tickets and meetings mistaken for control. Slow data fixes. And hypercare that drags on.
[[+ step=2 | text="Owner per process; priority by impact; trends, not counts; standing fix rule; exit criteria"]]
Each one has a fix you can decide now. An owner per business process. Priorities tied to impact. Trends, not ticket counts. A standing rule for small data fixes. And scored exit criteria.
[[T13 checklist | id=S41 | text="Before you sign the plan" | items="Which month-end does it cover?; Who decides the exit?; Who approves a data fix at 08:00 on day two?; Which checks run every morning?; Which day does the support team take live tickets?" | motion="questions tick in turn; any unanswered one flashes red" | sfx=tick | beats=1.0;3.0;5.0;7.0;9.0 | family=slide | slide_style="v1 multi-box slide, animated: boxes enter one by one, highlight moves to the item being spoken, boxes slide or scale"]]
So, before you sign the plan, ask five questions. Which month-end does it cover? Who decides the exit? Who approves a data fix at eight on day two? Which checks run every morning? And on which day does the support team start taking live tickets?
[[KT kinetic | id=S42 | text="'Later' means not ready." | motion="the word 'later' stamps, then cracks" | sfx=tick | family=drawn]]
If any answer is "we'll work it out later", the plan isn't ready.

## 8. Close

[[CW chapter_wipe | id=S43 | chapter=8 | text="Close" | hold=0.6 | sfx=whoosh | motion="0.6 s gate-swing wipe; chapter bar updates" | family=drawn]]
[[T02 presenter | id=S44 | slot=[ADA ON SCREEN] | layout=full frame; recap cards beside Ada | text="Key takeaways" | motion="three recap cards stack: Score the exit; One tolerance; Decide who decides" | beats=1.0;4.0;7.0 | family=drawn]]
**ADA:** So: exit criteria with numbers, signed before Go-Live. One tolerance, used everywhere. And decision rights written down before anyone needs them.
[[PH photo | id=P02 | text="Week seven, five minutes" | photo="Full-bleed real photo: empty meeting room daylight table chairs; no identifiable faces, no logos" | kw="empty meeting room daylight table chairs" | src="Pexels or Pixabay" | motion="Ken Burns 100 to 107%" | beats=1.0;4.0 | family=photo | query="empty meeting room daylight table chairs" | fallback="drawn: a short meeting timer at 5:00"]]
Back in week seven, that meeting takes five minutes: four lamps, four answers.
[[T03 pip | id=S45 | pip=Ada | main="the exit gate swings open as four lamps turn green" | text="Exit on evidence" | motion="Ada PiP lower right" | beats=1.0;5.0;9.0 | family=drawn]]
The article has the health-check sheet, the decision-rights table and the exit scorecard.
If you only do one thing this week, write the four criteria with numbers, and get them signed.
[[KT kinetic | id=S46 | text="Next: 94 became 41." | motion="a KPI tile drops from 94% to 41% with a thud" | sfx=tick | family=drawn]]
Next: a month-end KPI that fell from ninety-four to forty-one per cent.
[[EC end_card | id=S99 | text="Flavio Negri, Director and Chief Architect, SCAITECHS LTD" | pointers="Article on scaitechs.com; Playlist: Support and Hypercare" | disclaimer="General information only, not professional advice. Examples are synthetic. SCAITECHS LTD accepts no responsibility for errors in calculations, information or advice." | ai_notice="Ada is an AI-generated presenter. The voice is synthetic." | affiliation="SCAITECHS is independent and not affiliated with MRI Software, IBM or Microsoft." | motion="end card elements slide in staggered; music rises after the last word" | family=drawn]]
**NARRATION:** Thanks for watching. Ada and her voice are AI-generated, and every example is synthetic. SCAITECHS is independent and not affiliated with MRI Software, IBM or Microsoft.

---

## Data payloads (YAML, keyed by scene id)

```yaml
data:
  S10:   # exit criteria examples, Microsoft Dynamics 365 implementation guide, transition to support
    stages: ["No critical issues", "Key processes running efficiently", "Service levels met", "Support team resolves most issues without extra help"]
  S12:
    rows:
      - {criterion: "No open P1 or P2", measure: "10 consecutive working days", evidence: "Ticket log"}
      - {criterion: "Interface error rate", measure: "Every interface <= 0.5% every working day, 10 working days", evidence: "Health-check log"}
      - {criterion: "First month-end", measure: "Issued on time; platform = reports = finance", evidence: "Reconciliation pack"}
      - {criterion: "Support team ready", measure: "Level 1 resolution >= 65% for 2 weeks; runbooks and knowledge base accepted", evidence: "Acceptance form"}
  S13b:   # synthetic daily error rate, finance interface (worst interface per day), %
    groups: ["D1","D2","D3","D4","D5","D6","D7","D8","D9","D10","D11","D12","D13","D14"]
    series: [{name: "Worst interface error rate %", values: [0.4, 0.3, 0.3, 0.2, 0.2, 0.6, 0.2, 0.1, 0.1, 0.1, 0.05, 0.05, 0.04, 0.03]}]
    tolerance: 0.5
    consecutive_days_at_d14: 8
  S13d:
    columns: ["Decision"]
    rows:
      - ["All met", "Exit"]
      - ["Partly met", "Exit with named conditions, owners and dates; or extend one week with a new end condition"]
      - ["Not met", "Extend with a new end condition; steering group informed"]
  S20b:
    counters:
      - {label: "Assets at cutover", value: 18950}
      - {label: "Assets on day 4", value: 18890}
      - {label: "Disposals logged", value: 48}
      - {label: "Unexplained", value: 12, colour: red}
  S27c:   # synthetic shape, weeks 1-6
    groups: ["Wk1", "Wk2", "Wk3", "Wk4", "Wk5", "Wk6"]
    series:
      - {name: "Open P1-P2", values: [4, 3, 2, 1, 0, 0]}
      - {name: "'How do I' share %", values: [60, 45, 35, 28, 22, 18]}
      - {name: "Level 1 resolution %", values: [45, 52, 58, 63, 67, 70]}
      - {name: "Reopen rate %", values: [4, 4, 3, 3, 3, 3]}
      - {name: "Worst interface error rate %", values: [1.1, 0.6, 0.4, 0.2, 0.1, 0.05]}
  S19:   # synthetic cutover baseline
    groups: ["Sites", "Locations", "Assets", "Active schedules", "Open work", "People", "Stock lines"]
    series: [{name: "Cutover baseline", values: [64, 4120, 18950, 5310, 1240, 820, 6400]}]
  S23:
    counters:
      - {label: "Messages today", value: 4000}
      - {label: "In error", value: 12}
      - {label: "Error rate", value: "0.3%", colour: amber}
  S24:
    columns: ["Interface error rate"]
    rows:
      - ["Green", "under 0.1%"]
      - ["Amber", "0.1% to 0.5%"]
      - ["Red", "over 0.5%, or any error on a sequential queue"]
  S30:
    columns: ["Recommends", "Decides"]
    rows:
      - ["Pause an interface", "Support lead", "Service owner"]
      - ["Data fix under the agreed size", "Analyst", "Hypercare lead (report at stand-up)"]
      - ["Data fix above it", "Hypercare lead", "Service owner"]
      - ["Accept a known issue", "Hypercare lead", "Service owner"]
      - ["Extend hypercare", "Hypercare lead", "Steering group"]
  S34:   # illustrative staffing shape, full-time equivalents
    groups: ["Wk1", "Wk2", "Wk3", "Wk4", "Wk5", "Wk6"]
    series:
      - {name: "Build team", values: [5, 5, 4, 3, 2, 1]}
      - {name: "Steady-state team", values: [0.5, 0.5, 1, 2, 3, 3]}
      - {name: "Reporting lead", values: [0.5, 0.5, 1, 1, 0.5, 0.5]}
  S40:
    risks: ["Unclear ownership", "Every ticket critical", "Ticket volume as comfort", "Slow data fixes", "Hypercare that drags on"]
```
