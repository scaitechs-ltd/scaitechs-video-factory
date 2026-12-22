---
title: NT_14 scene cues v4.0 (Visual Standard v3 engine, rewrite of 22 Dec 2026)
clearance: public
source: narration.md in this folder (narration below is identical, word for word)
author: Flavio Negri
presenter: Ada (AI-generated presenter, labelled as AI on screen)
method: "Written from the compact source with tools/build.py; est times at 150 wpm; checked with the pre-gate in this folder's review.md. Engine gate tools/gate_v3.py runs only after narration is recorded and rendered."
---

# Planned Preventive Maintenance in MRI Evolution: Calendar, Shiftable and the Late Legal Test

**Series:** MRI Evolution and MRI Concept. No episode numbers on screen. **Presenter:** Ada (AI-generated, labelled on screen; no face). **Challenger:** placeholder voice `[CHALLENGER]`, name not approved.
**Accent colour:** MRI teal #00857C, interval violet #6A4C93. **Episode identity (must differ from siblings):** "dual timeline: a calendar plan and a shiftable plan run in parallel lanes under a shaded twelve-month legal window; hero diagram = the window that one early visit breaks". **Opening:** "cold open as a failure replay: the early visit plays, then a scrubber rewinds and replays it on a two-lane timeline until the legal window turns red"
**Structure (own to this episode, see ../VARIETY.md):** opening type Failure replay (rewind); hero visual: the dual timeline under a shaded twelve-month legal window that one early visit breaks; chapter card: calendar page: a tear-off calendar page rips away to show the chapter number as a date; intro title, presenter PiP over a photo, roadmap; chapter openers QKKPPQ (P photo, K kinetic then photo, Q presenter PiP over photo, A presenter then photo), close: recap as a scoreboard of four counters, then presenter, then end card.
**Format:** 16:9 master 1920x1080, long format. Product names in full; DB2, ORACLE, SQL SERVER in capitals on screen; Microsoft product names as Microsoft writes them ("SQL Server Reporting Services": open house-style decision).

## How to read this file

- Same conventions as MAS92_Ep00_SceneCues_v3.1: cues in `[[...]]` on their own line, stripped before TTS; a scene lasts until the next scene cue; `[[+ ...]]` is a build step aligned to the next word; data payloads in the YAML block at the end, keyed by scene id.
- Asset policy: Pexels, Pixabay or Unsplash only, logged in assets/manifest.csv; no logos, no recognisable people, no real client sites, no AI images imitating product screens. Simulated product screens are drawn by the engine and labelled "Simulated screen". Every scenario number carries the tag "Synthetic example".
- Every scene carries `family=drawn|photo|slide` (addendum 22 Dec 01:40): drawn = new v3 engine scenes; photo = real stock photo or B-roll with slow Ken Burns, with a `stock` search query and a drawn `fallback`; slide = version-1-style multi-box slide, animated (boxes enter one by one, highlight moves, boxes slide or scale). Never more than two scenes in a row from one family; chapter wipes are furniture and not counted.
- `est` is an estimate at 150 words a minute; the engine re-times every scene against the recorded narration.

## Notes for the illustrator and the render

- Differentiation: this episode is the schedule engine (records, frequency, class, families, dormant records, issuing, compliance, migration dates). Instruction set content (steps, compulsory, estimates, governance) belongs to the instruction sets episode; only the "annual set includes monthly checks" pointer remains.
- Correction against version 1: the twelve-month maximum is broken by an EARLY visit on a calendar plan (the fixed next date stretches the following interval), not by a late visit as such. The hook and chapter 3 show this.
- "Daily frequency in recent releases" from version 1 is not repeated as a fact: no public release number or date was found; the script says "check whether your release offers a daily frequency".
- Hero diagram: dual timeline under a shaded 12-month window (hook, chapter 3).
- SFG20 survey figures: Electrical Times, 21 Apr 2026 (State of FM 2026).

---

## 0. Hook

[[T01 hook_burst | id=S01 | family=photo | text="Done early. Legally late." | broll="Real B-roll (stock clip) with drawn overlay: two parallel timelines under a shaded 12-month window; on the top lane a visit jumps early, the next due date stays fixed, and the gap stretches to 14 months as the window flashes red" | kw="calendar pages; timeline abstract" | motion="drawn plate push-in from frame 1; words punch in" | beats=0.8;1.8;2.8;3.8 | sfx=whoosh | stock="calendar pages" | fallback="v3 drawn illustration of the same subject in line art, accent colour, slow push-in" | opening_style="failure replay: real B-roll of a plant room, then a VHS-style rewind scrubber" | est="0:00.0-0:06.8 (7 s)"]]
**ADA:** An engineer did an annual safety test two months early, to fit a shutdown. Everyone was pleased.
[[T14 timeline | id=S02 | family=drawn | text="Replay: 12 months becomes 14" | motion="two-lane timeline replays the visit; the next interval stretches to 14 months and the shaded 12-month window turns red" | beats=1.0;2.0;3.0;4.0 | est="0:06.8-0:16.8 (10 s)"]]
The system then booked the next one for the usual date, fourteen months later, and the test became legally late without anyone missing a visit.
[[TS title_slide | id=S03 | family=drawn | text="Calendar, shiftable and the late legal test" | motion="title elements slide in staggered 0.1 s" | beats=1.0;2.0 | series="MRI Evolution and MRI Concept" | subtitle="Planned preventive maintenance in MRI Evolution" | est="0:16.8-0:25.2 (8 s)"]]
Today, how to build a planned maintenance programme in MRI Evolution that's complete, efficient, and defensible when someone audits the dates.

---

## 0B. What you'll get

[[T03 pip | id=S04 | family=photo | pip=Ada | lower_third="Ada, AI presenter, SCAITECHS Academy + AI-presenter label (4 s)" | text="Ada, AI-generated presenter" | kw="office planning wall" | main="roadmap pre-roll: the stops flash by fast, then settle" | motion="presenter picture-in-picture lower right; main panel animates" | beats=0.5;2.0 | stock="office planning wall" | fallback="v3 drawn illustration of the same subject in line art, accent colour, slow push-in" | layout_hint="presenter PiP over a real photo plate" | est="0:25.2-0:34.0 (9 s)"]]
**ADA:** I'm Ada, an AI-generated presenter. We're independent of MRI Software, and everything here comes from the public user guide and synthetic examples.
[[T14 timeline | id=S05 | family=slide | layout="a twelve-month calendar strip: six stops are month blocks" | text="Six stops" | steps="The moving parts; Frequency; Calendar or shiftable; Families; From dormant to done; A number you can defend" | motion="roadmap as a twelve-month calendar strip: six stops are month blocks" | beats=0.5;1.5;2.5;3.5;4.5;5.5 | est="0:34.0-0:50.0 (16 s)"]]
Six stops. The records that make up a plan. How frequency is expressed. The class decision from the opening. Families, which turn four visits into one. How dormant records become done work. And a compliance number that survives an audit.

---

## 1. The moving parts

[[CW chapter_wipe | id=S06 | chapter=1 | text="The moving parts" | hold=0.6 | sfx=whoosh | motion="0.6 s chapter card, this episode's own design: calendar page: a tear-off calendar page rips away to show the chapter number as a date; chapter bar updates"]]
[[T03 pip | id=S07 | family=photo | pip=Ada | text="Quiet work, measured hardest" | kw="rooftop hvac sunrise; air handling units roof" | main="real stock photo plate, full-bleed, slow Ken Burns: Full-bleed: a rooftop with air handling units at sunrise, no logos" | motion="presenter picture-in-picture lower right; main panel animates" | beats=1.0;2.5;4.0 | stock="rooftop hvac sunrise" | fallback="v3 drawn illustration of the same subject in line art, accent colour, slow push-in" | layout_hint="presenter PiP lower left over the photo; chapter question as a caption" | est="0:50.6-1:05.8 (15 s)"]]
**ADA:** Reactive work is loud. Planned work is quiet, and it's the work that's measured hardest. PPM compliance is often the first number on the monthly report, and that number is only as good as the records behind it.
[[T04 architecture | id=S08 | family=drawn | text="Five records, one plan" | motion="chain builds left to right as named: asset, instruction set, contract, PPM, dormant records, issued task; arrows show what each one borrows" | beats=1.0;2.0;3.0;4.0;5.0;6.0 | est="1:05.8-1:39.0 (33 s)"]]
Follow a plan from left to right. First the thing being maintained, usually an asset. Then the content of the work, which comes from an instruction set. Then the contract, which brings the service weeks, the commercial terms and how many months ahead the plan is generated. Then the PPM itself, holding the interval, the start date and the team. The PPM spawns future occurrences, which MRI calls dormant records, and each of those eventually turns into a task on an engineer's device.
[[KT kinetic | id=S09 | family=photo | text="Scope isn't always an asset." | motion="words punch in on the spoken word; accent underline draws" | sfx=tick | stock="Scope isn't always an asset." | fallback="v3 drawn illustration of the same subject in line art, accent colour, slow push-in" | layout_hint="kt_plate: words over a real stock photo plate, slow Ken Burns" | est="1:39.0-1:40.6 (2 s)"]]
One detail people miss.
[[T03 pip | id=S10 | family=drawn | pip=Ada | text="PPM scope can be wider than one asset" | main="three PPM scope cards: an asset, a building, a classification level; a fabric inspection card snaps to the building" | motion="presenter picture-in-picture lower right; main panel animates" | beats=1.0;2.0;3.0;4.0 | est="1:40.6-2:01.4 (21 s)"]]
The target of a PPM can be bigger than one machine. It can be a whole building, a location or a level in the classification, which is exactly right for a fabric survey or a roof walk. And one asset often has several P P Ms, one for each interval of work.
[[T08 metric | id=S11 | family=drawn | text="The register comes first" | motion="counters roll: 38 percent don't update their register or don't know; 13 percent update monthly" | beats=1.0;2.5 | est="2:01.4-2:28.2 (27 s)"]]
Which record should you fix first when a plan looks wrong? Start at the left. In SFG20's twenty twenty-six State of F M survey, thirty-eight percent of respondents didn't update their asset register or didn't know how often it was updated, and only thirteen percent updated it monthly. A plan built on a register like that is wrong from day one, however clever the PPM settings are.

---

## 2. Frequency, said one way

[[CW chapter_wipe | id=S12 | chapter=2 | text="Frequency, said one way" | hold=0.6 | sfx=whoosh | motion="0.6 s chapter card, this episode's own design: calendar page: a tear-off calendar page rips away to show the chapter number as a date; chapter bar updates"]]
[[KT kinetic | id=S13 | family=slide | text="Six-monthly, three ways" | motion="chapter question punches in word by word; accent underline draws" | sfx=tick | est="2:28.8-2:34.0 (5 s)"]]
**ADA:** MRI Evolution stores an interval as a pair: a number, and a unit.
[[PH photo | id=S14 | family=photo | text="Six-monthly, three ways" | photo="Full-bleed: a wall planner with coloured stickers in a pattern, no text" | kw="wall planner stickers; year planner office" | src="Pexels or Pixabay" | motion="Ken Burns pan across the planner" | beats=1.5;3.5 | stock="wall planner stickers" | fallback="v3 drawn illustration of the same subject in line art, accent colour, slow push-in" | est="2:34.0-2:42.0 (8 s)"]]
Every six months is six, monthly. The same interval could just as easily be typed as twenty-six, weekly. Please don't.
[[KT kinetic | id=S15 | family=drawn | text="One convention per interval." | motion="words punch in on the spoken word; accent underline draws" | sfx=tick | est="2:42.0-2:46.4 (4 s)"]]
Choose one way to write each interval, and use only that.
[[T07 comparison | id=S16 | family=slide | text="Mixed conventions against one convention" | motion="left: six-monthly as 6 months, 26 weeks and 2 per year in three PPMs; families fail to line up; right: one convention, families align" | beats=1.0;2.5;4.0 | est="2:46.4-3:10.0 (24 s)"]]
Mixed conventions make families and reports harder than they need to be. Twenty-six weeks is a hundred and eighty-two days. Six months is about a hundred and eighty-three. Over a few years the two versions of the same task drift apart, and the visits that should coincide stop coinciding, so families break and reports count the same work twice.
[[T12 code | id=S17 | family=drawn | text="Uneven work: seasonal PPMs" | motion="a seasonal PPM card types: occurrences 2, dates 1 Oct heating start-up, 1 May shut-down; active months unticked June to August" | beats=1.0;2.5;4.0 | label="Illustrative" | lang="text" | est="3:10.0-3:44.0 (34 s)"]]
Not everything recurs at even spacing. Heating start-up and shut-down, gutter clearance before autumn. That's what seasonal P P Ms are for: set the number of occurrences a year, then add the dates. Two more settings help. Active months let you suspend occurrences in months you untick, and a default day fixes monthly work to, say, the first Tuesday. Check whether your release offers a daily frequency before you design daily rounds around it. Older set-ups used weekly P P Ms or scheduled tasks instead.

---

## 3. Calendar or shiftable

[[CW chapter_wipe | id=S18 | chapter=3 | text="Calendar or shiftable" | hold=0.6 | sfx=whoosh | motion="0.6 s chapter card, this episode's own design: calendar page: a tear-off calendar page rips away to show the chapter number as a date; chapter bar updates"]]
[[KT kinetic | id=S19 | family=slide | text="What happens to the next date?" | motion="chapter question punches in word by word; accent underline draws" | sfx=tick | est="3:44.6-3:46.2 (2 s)"]]
**ADA:** Back to the opening.
[[PH photo | id=S20 | family=photo | text="What happens to the next date?" | photo="Full-bleed: a desk calendar with one date circled in red pen and an arrow drawn to another date" | kw="desk calendar red circle; calendar date marked" | src="Pexels or Pixabay" | motion="Ken Burns push-in on the circled date" | beats=1.5;3.5 | stock="desk calendar red circle" | fallback="v3 drawn illustration of the same subject in line art, accent colour, slow push-in" | est="3:46.2-3:57.0 (11 s)"]]
Each PPM belongs to a class, and the class answers one question: when a visit doesn't happen on its due date, where does the following visit land?
[[T05 migration_path | id=S21 | family=drawn | text="Two classes, one early visit" | steps="Due 15 March; Done early 20 January; Calendar: next due 15 March, gap 14 months; Shiftable: next due 20 January, gap 12 months" | motion="two lanes; the token jumps early on both; the calendar lane stretches and turns red; the shiftable lane stays inside the shaded window" | beats=1.0;2.0;3.0;4.0 | est="3:57.0-4:36.6 (40 s)"]]
Calendar keeps the original rhythm: the next visit stays where it was always going to be. Shiftable resets the rhythm from the day the work was actually finished. MRI's guide illustrates it with a visit due on the fifteenth and finished on the thirteenth: on a shiftable plan, the following one moves to the thirteenth. Now apply that to an annual test that must happen at least every twelve months. Done early in January on a calendar plan, the next one stays in March, fourteen months later. On a shiftable plan, it moves to January, and the interval holds.
[[T15 challenger | id=S22 | family=drawn | who=[CHALLENGER] | text="So shiftable is always right?" | motion="question card slides in from the right; words appear with the voice; music dips" | beats=1.5;3.5 | est="4:36.6-4:39.4 (3 s)"]]
**[CHALLENGER]:** So shiftable is always the right answer?
[[KT kinetic | id=S23 | family=photo | text="Decide per regime." | kw="desk calendar red circle; calendar date marked" | motion="words punch in on the spoken word; accent underline draws" | sfx=tick | stock="desk calendar red circle" | fallback="v3 drawn illustration of the same subject in line art, accent colour, slow push-in" | layout_hint="kt_plate: words over a real stock photo plate, slow Ken Burns" | est="4:39.4-4:42.6 (3 s)"]]
**ADA:** No. Decide per regime, and write down why.
[[PH photo | id=S24 | family=photo | text="Tuesdays, or twelve months?" | photo="Full-bleed: a pressure vessel with a gauge in a boiler house beside a cleaning trolley, no labels" | kw="pressure gauge boiler room; cleaning trolley corridor" | src="Pexels or Pixabay" | motion="Ken Burns 100 to 106%" | beats=1.5;3.5 | stock="pressure gauge boiler room" | fallback="v3 drawn illustration of the same subject in line art, accent colour, slow push-in" | est="4:42.6-4:51.0 (8 s)"]]
A cleaning round that must happen on Tuesdays wants calendar. A pressure system examination with a legal maximum interval wants shiftable.
[[T06 matrix | id=S25 | family=slide | text="Which class protects what" | cols="Protects fixed visit dates; Protects the maximum interval; Suits contract schedules" | rows="Calendar; Shiftable" | motion="grid builds; calendar ticks dates and schedules; shiftable ticks the interval" | beats=1.0;2.0;3.0 | est="4:51.0-5:25.8 (35 s)"]]
Calendar protects the calendar, which suits fixed contract visits and site access windows. Shiftable protects the interval, which suits tests with a legal or manufacturer maximum. Whatever you choose, test it: complete one PPM early, complete one late, and look at the next dates in the planner before you trust the design across the estate. The guide also lists a calendar class with P A T in its name. Its name suggests portable appliance testing, but confirm what it does on your release before relying on it.
[[T14 timeline | id=S26 | family=drawn | text="When the regulation decides: the two-month window" | motion="annual line draws; a check lands seven weeks early inside a shaded two-month window; the anniversary marker stays put; a ghost shiftable line drifts earlier each year until a whole extra visit appears by year six" | beats=1.0;2.0;3.0;4.0 | est="5:25.8-6:03.0 (37 s)"]]
[[+ step=2 | text="Early, inside the window"]]
[[+ step=3 | text="Anniversary kept"]]
Sometimes the regulation itself settles the choice. For landlord gas safety checks in Great Britain, the amended rules since twenty eighteen let a check done up to two months early keep its original anniversary date, a bit like an M O T. For that regime, a calendar plan with a two-month early window is exactly right. A shiftable plan would pull the date earlier every time an engineer is early, and over six years of two-month-early visits, that's a whole extra visit. So read each regime's own rules before you pick the class.

---

## 4. Families: one visit instead of four

[[CW chapter_wipe | id=S27 | chapter=4 | text="Families: one visit instead of four" | hold=0.6 | sfx=whoosh | motion="0.6 s chapter card, this episode's own design: calendar page: a tear-off calendar page rips away to show the chapter number as a date; chapter bar updates"]]
[[PH photo | id=S28 | family=photo | text="Synthetic example: one chiller" | photo="Full-bleed: a large chiller unit in a clean plant room, pipes lagged, no brand" | kw="industrial chiller plant room; chiller unit" | src="Pexels or Pixabay" | motion="Ken Burns 100 to 107%; 'Synthetic example' tag" | beats=1.5;3.5 | stock="industrial chiller plant room" | fallback="v3 drawn illustration of the same subject in line art, accent colour, slow push-in" | est="6:03.6-6:20.8 (17 s)"]]
**ADA:** Picture a synthetic chiller with four regimes on it: monthly, quarterly, six-monthly and annual. Schedule each regime separately and, in the month they all fall due, one engineer gets four tasks for one machine, and makes four trips to the same plant room.
[[T09 chart | id=S29 | family=drawn | text="Synthetic example: visits per year" | motion="stacked bar: 12 monthly + 4 quarterly + 2 six-monthly + 1 annual = 19 visits; a second bar collapses to 12 with family override" | beats=1.0;2.0;3.0;4.0 | illustrative=true | tag="Synthetic example" | est="6:20.8-6:42.0 (21 s)"]]
Twelve monthly, four quarterly, two six-monthly and one annual makes nineteen visits a year. Put them in a family and switch on task override, and when regimes coincide the longest one wins and carries the shorter ones inside it. The engineer goes once, with one task. Over the year, nineteen trips become twelve.
[[T13 checklist | id=S30 | family=slide | text="Override happens only if all four match" | items="Same asset; Same family code; Same contract; Same service week" | motion="items tick on the spoken word; progress ring fills" | beats=1.0;2.0;3.0;4.0 | sfx=tick | est="6:42.0-7:04.8 (23 s)"]]
The merge only happens when four things line up: the asset, the family code, the contract and the service week. If any one differs, there's no error message. You simply get separate tasks again. The service week is the one that usually breaks, because P P Ms created in different batches tend to start in different weeks.
[[KT kinetic | id=S31 | family=drawn | text="The big task carries the small." | motion="words punch in on the spoken word; accent underline draws" | sfx=tick | est="7:04.8-7:10.8 (6 s)"]]
And the content has to follow. The big task must carry the small one's checks.
[[T10 pitfall | id=S32 | family=slide | text="The monthly checks that vanish" | motion="card: annual task replaces monthly in December; monthly readings missing; card shakes; flips to 'the annual instruction set includes the monthly checks'" | beats=1.5;3.5 | est="7:10.8-7:24.4 (14 s)"]]
The annual instruction set must include the monthly checks. If it doesn't, the monthly evidence disappears in exactly the months the visits coincide, and nobody notices until the readings have a gap every December.
[[T04 architecture | id=S33 | family=drawn | text="Shiftable families need a controller" | motion="family block with four PPMs; one marked controller; completing it late shifts the whole family together; a second family without a controller stays frozen" | beats=1.0;2.0;3.0;4.0 | est="7:24.4-7:48.8 (24 s)"]]
Shiftable families go one step further, and they're worth the extra set-up on plant with several regimes. Completing the controller PPM early or late shifts the whole family, so it stays aligned. At least one PPM must be the controller, or nothing shifts. And the guide advises against mixing shiftable calendar and shiftable family P P Ms on the same asset.

---

## 5. From dormant to done

[[CW chapter_wipe | id=S34 | chapter=5 | text="From dormant to done" | hold=0.6 | sfx=whoosh | motion="0.6 s chapter card, this episode's own design: calendar page: a tear-off calendar page rips away to show the chapter number as a date; chapter bar updates"]]
[[PH photo | id=S35 | family=photo | text="The plan ahead of the work" | photo="Full-bleed: a long corridor of identical doors receding into the distance, soft light" | kw="long corridor doors; perspective hallway" | src="Pexels or Pixabay" | motion="slow dolly forward" | beats=1.5;3.5 | stock="long corridor doors" | fallback="v3 drawn illustration of the same subject in line art, accent colour, slow push-in" | est="7:49.4-8:25.0 (36 s)"]]
[[+ step=2 | text="Months of occurrences generated"]]
[[+ step=3 | text="Regenerate after a change"]]
[[+ step=4 | text="Lead times per regime"]]
**ADA:** The plan exists before the work does. The contract setting decides how many months of future occurrences are generated. Generate years ahead, and you can see the five-yearly overhauls in a lifecycle view. Generate a few months, and changes take effect quickly. Both work. Many estates run twelve months, which shows the annual peaks without making every change a big rebuild. What doesn't work is changing a PPM and forgetting that the occurrences already generated still carry the old pattern. Write down when they're regenerated, and who does it.
[[KT kinetic | id=S36 | family=drawn | text="Lead time by regime." | motion="words punch in on the spoken word; accent underline draws" | sfx=tick | est="8:25.0-8:25.8 (1 s)"]]
Then issuing.
[[PH photo | id=S37 | family=photo | text="Notice for the hard jobs" | photo="Full-bleed: a plant room door with a 'shutdown planned' notice and a padlock, no text legible" | kw="shutdown notice door; maintenance notice padlock" | src="Pexels or Pixabay" | motion="Ken Burns 100 to 106%" | beats=1.5;3.5 | stock="shutdown notice door" | fallback="v3 drawn illustration of the same subject in line art, accent colour, slow push-in" | est="8:25.8-8:31.0 (5 s)"]]
The moment a dormant record becomes real work matters more than it looks.
[[T12 code | id=S38 | family=slide | text="Lead times by regime" | motion="table types: routine 7 days; shutdown work 28 days; permit work 14 days; statutory 21 days" | beats=1.0;2.5 | label="Illustrative" | lang="text" | est="8:31.0-8:55.8 (25 s)"]]
Dormant records become issued tasks, automatically or by hand. Set lead times per regime, because work that needs a shutdown or a permit needs more notice. Avoid manual issuing as a routine. When a planner hand-picks which tasks go out each week, the compliance figure starts measuring the planner's choices, and nobody can explain afterwards why a statutory task was issued late.
[[T04 architecture | id=S39 | family=drawn | text="One visit, detector-level evidence" | motion="fire panel task draws; twenty detector action rows attach beneath; 'before complete' lock holds the task until each action is ticked" | beats=1.0;2.0;3.0;4.0 | est="8:55.8-9:23.0 (27 s)"]]
For systems with many child assets, use PPM actions. One task on the fire panel, with an action for each detector, gives one visit, one compliance result and evidence for every detector. Before complete and before sign off can block the task until every action has an answer. The engineer can't close the panel visit with three detectors untested, and the report shows exactly which three were left.
[[T10 pitfall | id=S40 | family=slide | text="The locked plant room closed as complete" | motion="card: task completed, note 'no access'; card shakes; flips to 'record no access; reschedule; report it'" | beats=1.5;3.5 | est="9:23.0-9:41.0 (18 s)"]]
On the device, record the real completion time, because shiftable P P Ms depend on it. And record a locked plant room as no access, never as complete. A task closed as complete that never happened is a hidden risk with your signature on it.

---

## 6. A number you can defend

[[CW chapter_wipe | id=S41 | chapter=6 | text="A number you can defend" | hold=0.6 | sfx=whoosh | motion="0.6 s chapter card, this episode's own design: calendar page: a tear-off calendar page rips away to show the chapter number as a date; chapter bar updates"]]
[[T03 pip | id=S42 | family=photo | pip=Ada | text="Ninety-one percent" | kw="report meeting table; business report percentage" | main="real stock photo plate, full-bleed, slow Ken Burns: Full-bleed: a printed monthly report on a meeting table with one big percentage figure, other text blurred" | motion="presenter picture-in-picture lower right; main panel animates" | beats=1.0;2.5;4.0 | stock="report meeting table" | fallback="v3 drawn illustration of the same subject in line art, accent colour, slow push-in" | layout_hint="presenter PiP lower left over the photo; chapter question as a caption" | est="9:41.6-9:59.6 (18 s)"]]
**ADA:** Every monthly pack leads with one figure. In a synthetic month, it said planned maintenance compliance was ninety-one percent, and the meeting moved on. Buried inside it were three statutory tasks past their date, and those three are probably all an inspector would ask about.
[[T11 risk_heatmap | id=S43 | family=drawn | text="Synthetic example: what the headline hides" | motion="grid fills by regime: discretionary 88 percent amber; statutory 97 percent with 3 overdue red cells; evidence complete 84 percent" | beats=1.0;2.0;3.0;4.0 | illustrative=true | tag="Synthetic example" | est="9:59.6-10:22.8 (23 s)"]]
So split the figure. Legal and statutory work gets its own line, and it's never blended with discretionary work, where a few percent slippage is a budget choice. Then add a second measure beside the headline: of the tasks marked complete, how many have every compulsory answer and document attached? That tells you whether complete actually means done.
[[T15 challenger | id=S44 | family=drawn | who=[CHALLENGER] | text="What else hides inside the headline?" | motion="question card slides in from the right; words appear with the voice; music dips" | beats=1.5;3.5 | est="10:22.8-10:26.0 (3 s)"]]
**[CHALLENGER]:** What else hides inside a good headline?
**ADA:** Suspensions.
[[KT kinetic | id=S45 | family=photo | text="Suspended work leaves the base." | motion="words punch in on the spoken word; accent underline draws" | sfx=tick | stock="Suspended work leaves the base." | fallback="v3 drawn illustration of the same subject in line art, accent colour, slow push-in" | layout_hint="kt_plate: words over a real stock photo plate, slow Ken Burns" | est="10:26.0-10:28.4 (2 s)"]]
Work that's suspended leaves the denominator.
[[T08 metric | id=S46 | family=drawn | text="Synthetic example: the suspension that slipped" | motion="counters: boiler PPMs suspended 64; months suspended 13; safety checks out of the compliance base 64" | beats=1.0;2.0;3.0 | tag="Synthetic example" | est="10:28.4-11:04.4 (36 s)"]]
A synthetic housing provider suspended sixty-four boiler P P Ms for a refurbishment that slipped by a year. Those checks quietly dropped out of the compliance base, and the percentage went up. Nobody lied. The number was simply measuring less than everyone thought. Suspend, don't delete, record why, and review every suspension older than sixty days. Put the list of suspended P P Ms in the monthly pack, right under the headline, with the reason and the owner beside each one, so the meeting sees what the percentage leaves out.
[[T05 migration_path | id=S47 | family=drawn | text="If you're migrating: the one field that matters" | steps="Old system last completed; Load last completed date; Rebuild next due; Reconcile next due old against new; Switch" | motion="path draws; a date token travels; at reconcile, mismatched rows flash and are fixed" | beats=1.0;2.0;3.0;4.0;5.0 | est="11:04.4-11:38.8 (34 s)"]]
And if you're migrating, the most important field isn't in the PPM at all. It's the last completed date. Get it wrong, and every next date is wrong, and day one is a flood of overdue tasks. Reconcile next due dates between the old and new systems, asset by asset, before you switch. Then look at week one of the new planner, the way an auditor would on a first visit: if it holds far more work than any normal week, a date didn't come across.

---

## 7. Close

[[CW chapter_wipe | id=S48 | chapter=7 | text="Close" | hold=0.6 | sfx=whoosh | motion="0.6 s chapter card, this episode's own design: calendar page: a tear-off calendar page rips away to show the chapter number as a date; chapter bar updates"]]
[[T08 metric | id=S49 | family=slide | text="Four checks, four numbers" | motion="v1 scoreboard slide: four counters, each lights and rolls as its line is said" | beats=1.0;2.0;3.0;4.0 | est="11:39.4-11:59.0 (20 s)"]]
**ADA:** Before you open the planner tomorrow, four checks. Choose calendar or shiftable per regime, and test an early and a late visit. Families need matching weeks and complete content. Record no access as no access. And report statutory work on its own line, with evidence and suspensions beside it.
[[T02 presenter | id=S50 | family=drawn | slot=[ADA ON SCREEN] | text="Article: the plan review checklist and the class decision table" | motion="gentle push-in; AI-presenter label in the corner" | beats=1.0;2.5;4.0 | est="11:59.0-12:14.6 (16 s)"]]
The article on the Sky Tecks website has the plan review checklist and the class decision table. Next, the standard many of these regimes come from: SFG20, and why five bids that all said SFG20 were forty percent apart.
[[EC end_card | id=S51 | family=drawn | text="Flavio Negri, Director and Chief Architect, SCAITECHS LTD" | motion="end card elements slide in staggered; music rises after the last word" | beats=1.5;3.5 | disclaimer="General information only. Examples are synthetic. SCAITECHS LTD is not affiliated with MRI Software. A competent person confirms statutory intervals. SCAITECHS LTD accepts no responsibility for errors in calculations, information or advice." | ai_notice="Ada is an AI-generated presenter. The voice is synthetic." | next="SFG20 in CAFM and EAM systems: five bids, one standard, forty percent apart" | style="end card in this episode's motif: calendar page" | est="12:14.6-12:21.0 (6 s)"]]
**NARRATION:** Thanks for watching. The presenter and voice are AI-generated. Always check behaviour on your own release.

---

## Data payloads (YAML, keyed by scene id)

```yaml
data:
  S08: {layers: ["Asset (on what)", "Instruction set (what work)", "Contract (terms, service weeks, horizon)", "PPM (how often, from when, by whom)", "Dormant records (future occurrences)", "Issued task (engineer)"]}
  S11: {counters: [{label: "Don't update their register, or don't know", value: "38%"}, {label: "Update monthly", value: "13%"}], note: "SFG20 State of FM 2026, reported 21 Apr 2026"}
  S17:
    code: |
      PPM class: seasonal | occurrences per year: 2
      dates: 01-Oct heating start-up ; 01-May heating shut-down
      active months: Jan-May, Sep-Dec (Jun, Jul, Aug unticked)
  S21: {stages: ["Due 15 Mar", "Done early 20 Jan", "Calendar: next due 15 Mar (gap 14 months)", "Shiftable: next due 20 Jan (gap 12 months)"]}
  S25:
    columns: ["Protects fixed visit dates", "Protects the maximum interval", "Suits contract schedules"]
    rows:
      - ["Calendar", yes, no, yes]
      - ["Shiftable", no, yes, no]
  S29: {groups: ["Planned separately", "With family override"], series: [{name: "Visits per year", values: [19, 12]}], note: "12 monthly + 4 quarterly + 2 six-monthly + 1 annual = 19"}
  S30: {items: ["Same asset", "Same family code", "Same contract", "Same service week"]}
  S33: {layers: ["Family code CH-01", "Controller: annual PPM", "Members: six-monthly, quarterly, monthly", "Controller shifts -> family shifts"]}
  S38:
    code: |
      regime            issue lead time
      routine           7 days
      permit work       14 days
      statutory         21 days
      shutdown work     28 days
  S39: {layers: ["Task: fire alarm panel, Block B", "Action rows: 20 detectors", "Before complete: all actions answered"]}
  S43: {risks: [{regime: "Statutory", value: "97% (3 overdue)", level: 5}, {regime: "Mandatory", value: "94%", level: 3}, {regime: "Optimal", value: "90%", level: 2}, {regime: "Discretionary", value: "88%", level: 2}, {regime: "Evidence complete", value: "84%", level: 3}]}
  S46: {counters: [{label: "Boiler PPMs suspended", value: 64}, {label: "Months suspended", value: 13}, {label: "Checks out of the compliance base", value: 64}]}
  S47: {stages: ["Old system: last completed", "Load last completed date", "Rebuild next due", "Reconcile next due, old against new", "Switch"]}
```

## Pre-gate self-check (tools/build.py, before recording)

| Rule | Need | This file | Result |
|---|---|---|---|
| Runtime incl. wipes and 20 s end card | 12:00-14:30 (cap 15:00) | 12:41.0 | PASS |
| Hook scene first, speech in 5 s | hook_burst first | hook_burst | PASS |
| Title slide in intro | >= 1 | 1 | PASS |
| Roadmap (timeline in chapter 0/0B) | True | True | PASS |
| Numbered chapters | >= 3 | 6 | PASS |
| Photo / B-roll with Ken Burns (+hook) | >= 6 | 7 | PASS |
| Building diagrams (architecture / migration_path, >= 3 events) | >= 4 | 5 | PASS |
| Animated charts or counters (chart, metric, checklist, heatmap) | >= 3 | 6 | PASS |
| Kinetic typography | >= 6 | 8 | PASS |
| Challenger cards | >= 2 | 2 | PASS |
| Presenter / PiP moments | >= 2 | 5 | PASS |
| Distinct layout templates | >= 8 | 19 | PASS |
| Same template twice in a row | 0 | 0 | PASS |
| Illustration scenes with motion (photo/B-roll, hook, drawn diagrams) | >= 6 | 12 | PASS |
| Recap (presenter/pip in Close) | True | True | PASS |
| End card with teaser | True | True | PASS |
| Lower thirds | >= 1 | 1 | PASS |
| Longest gap between visual events (est.) | <= 12 s (target 6) | 9.0 s (S46) | PASS |
| Mean time between visual changes (est.) | <= 6 s | 4.6 s | PASS |
| Kinetic scenes <= 6 words and <= 6 s | 0 over | 0 | PASS |
| YAML payload parses | True | True | PASS |
| Addendum: photo/B-roll scenes (family photo) | >= 8 | 13 | PASS |
| Addendum: version-1-style animated slides (family slide) | >= 6 | 10 | PASS |
| Addendum: never more than 2 scenes in a row from one family | 0 runs of 3 | 0 | PASS |

The engine gate (tools/gate_v3.py) can only run on shots.json after narration is recorded and rendered; this table predicts it from the cues.
