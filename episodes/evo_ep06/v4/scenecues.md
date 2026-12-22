---
title: EVO_Ep06 scene cues v4.0 (Visual Standard v3, new engine) — Helpdesk, Reactive Jobs and SLAs in MRI Evolution: Define the Clock
presenter: Ada (AI-generated presenter)
series: MRI Evolution Deep Dives
next: "Mobile Working With MRI Evo GO"
format: cue grammar of MAS92_Ep00_SceneCues_v3.1.md; "#### Part n" lines mark narration parts and are skipped by the parser.
clearance: public; all organisations, jobs and figures synthetic
---

# Helpdesk, Reactive Jobs and SLAs in MRI Evolution: Define the Clock

**Series:** MRI Evolution Deep Dives. **Presenter:** Ada (AI-generated, labelled). **Challenger:** placeholder "Challenger".
**Episode identity:** opening = water dripping from a ceiling tile into a bucket at night, a stopwatch starting; hero diagram = a job timeline with a running stopwatch that pauses (grey segments) and resumes; signature visual = two managers' verdict stamps, MET and BREACHED, on the same job. Accent: alert amber #F2A900 on navy.

**Visual families (addendum 22 Dec 01:40):** every scene carries family=drawn | photo | slide (chapter wipes and the end card are family=transition). Never more than two scenes in a row from one family; at least 8 photo/B-roll and 6 slide scenes. Photo scenes carry a stock search query (kw=, Pexels/Pixabay/Unsplash, no faces, no logos) and a fallback drawn illustration (fallback=). Slide scenes are version-1-style multi-box slides, animated (slide_style=). Kinetic scenes tagged photo use the kt_plate layout (words over the photo); PiP scenes tagged photo put the presenter card over the photo backdrop — the engine may need a small change to honour family on those kinds (see report).

## 0. Cold open

#### Part 1
[[T01 hook_burst | id=S01 | text="Friday 22:40" | broll="Night-time office ceiling with a stained tile dripping into a bucket, single desk lamp, no people" | kw="ceiling leak bucket; water drip ceiling tile" | src="Pexels or Pixabay video" | motion="drip in slow motion; a stopwatch in the corner starts at 0:00 on the first drop" | beats=0.8;1.8;3.0 | sfx=whoosh | fallback="drawn line-art illustration of: Friday 22:40" | family=photo]]
**ADA:** Friday, twenty to eleven at night. Water is coming through a ceiling, and a stopwatch starts.
[[T07 comparison | id=S02 | text="Same job. Two verdicts." | cols="Manager A; Manager B" | rows="Fix target 24 h: BREACHED / MET" | motion="two stamps slam onto the same job card, one red, one green" | beats=1.0;2.5 | slide_style="version-1 multi-box slide, animated: boxes enter one by one, highlight moves to the item being spoken, boxes slide or scale" | family=slide]]
On Monday, two managers look at the same job. One says the service level was breached. The other says it was met.
[[T02 presenter | id=S03 | slot=[ADA ON SCREEN] | lower_third="Ada · AI-generated presenter · SCAITECHS Academy" | text="Ada · AI-generated presenter" | motion="presenter card left; a clock face with no hands" | beats=1.5;3.0 | kw="helpdesk operator headset desk" | src="Pexels, Pixabay or Unsplash (no faces, no logos)" | layout_hint="presenter PiP over the photo backdrop, Ken Burns 100 to 106%" | fallback="drawn line-art illustration of: Ada · AI-generated presenter" | family=photo]]
I'm Ada, an AI-generated presenter.
[[PH photo | id=S04 | text="Nobody wrote the clock down" | photo="Full-bleed: wall clock in a dim office at night, desk lamp on, no people" | kw="office wall clock night; clock dim office" | src="Pexels, Pixabay or Unsplash (no faces, no logos)" | motion="Ken Burns 100 to 106%; a stopwatch outline draws and the words write themselves around its rim" | beats=2.0;4.0;6.0 | fallback="drawn line-art illustration of: Nobody wrote the clock down" | family=photo]]
Both of them are reading the system correctly. The argument isn't about the data. It's about a clock that was never written down, so each of them is using a different one. Today we write it down.

## 0B. The route

[[T14 timeline | id=S05 | text="Today's route" | steps="Timestamps; Triage in two minutes; Define the clock; Pauses; Escalation; The denominator; Three warnings" | motion="a stopwatch hand sweeps; seven milestones pop at its ticks" | beats=1.0;2.5;4.0;5.5;7.0;8.5;10.0 | family=drawn]]
**ADA:** We'll follow one job from the phone call to the monthly report. Timestamps first. Triage in under two minutes. The clock, with hours and holidays. Pauses, and that Friday leak. Escalation on the same clock. The denominator that decides your headline figure. And three warnings from the field.

## 1. Timestamps, not statuses

[[CW chapter_wipe | id=S06 | chapter=1 | text="Timestamps, not statuses" | hold=0.6 | sfx=whoosh | family=transition]]
[[T05 migration_path | id=S07 | text="One reactive job, eight timestamps" | steps="Logged; Triaged; Dispatched; Attended; Made safe; Fixed; Closed; Feedback" | motion="eight stations along a line; each gets a clock stamp as it lights" | beats=1.0;2.0;3.0;4.0;5.0;6.0;7.0 | family=drawn]]
**ADA:** Every reactive job goes through the same steps: logged, triaged, dispatched, attended, made safe, fixed, closed, and feedback. Service levels are measured between timestamps, so each step change needs one.
[[PH photo | id=S08 | text="Arrival recorded on site, on the device" | photo="Full-bleed: engineer's hand tapping a phone screen beside an open electrical cabinet, screen not readable" | kw="engineer phone electrical cabinet; technician smartphone site" | src="Pexels or Pixabay" | motion="Ken Burns 100 to 107%; a small clock icon pops on the tap" | beats=3.5;7.0 | fallback="drawn line-art illustration of: Arrival recorded on site, on the device" | family=photo]]
And the most important habit isn't in the software at all. Engineers record arrival and completion on site, on the device, at the moment they happen.
[[T11 pitfall | id=S09 | text="Pitfall: arrival typed at 17:00 for a 09:00 visit" | fix="Fix: on-device status at the moment it happens" | motion="clock stamp '17:00' shakes on a job attended at '09:00'; flips to a live tap" | beats=3.0;6.0 | family=drawn]]
An engineer who attends at nine and types the arrival at five has turned a measurement into an estimate, and every chart downstream repeats it. MRI describes real-time service level monitoring and automatic escalation. Both depend on that tap.
[[PH photo | id=S09b | text="Offline in the basement" | photo="Full-bleed: basement plant room with pipework and a phone showing no signal icon, screen detail blurred" | kw="basement plant room pipes; boiler room pipework dim" | src="Pexels or Pixabay" | motion="Ken Burns 100 to 106%" | beats=3.5;7.0;10.5;14.0 | fallback="drawn line-art illustration of: Offline in the basement" | family=photo]]
And a basement plant room with no signal is no excuse: MRI's mobile material describes offline working with the date and time stamped on the device, sent when the signal returns.
[[KT kinetic | id=S10 | text="No tap, no truth." | motion="finger tap icon; a timestamp appears" | sfx=tick | family=drawn]]
Everything after this rests on that one tap.
[[PH photo | id=S10b | text="What the system can and can't know" | photo="Full-bleed: phone in a rugged case on a ladder step in a corridor, screen dark" | kw="rugged phone ladder; maintenance phone ladder corridor" | src="Pexels or Unsplash" | motion="Ken Burns 100 to 106%" | beats=3.5;7.0;10.5;14.0 | fallback="drawn line-art illustration of: What the system can and can't know" | family=photo]]
The system stamps logging, dispatch and closure by itself. Arrival, made safe and fixed only exist if a person on site taps them. So those three taps are what you train, audit and talk about in toolbox meetings.

## 2. Triage in under two minutes

[[CW chapter_wipe | id=S11 | chapter=2 | text="Triage in under two minutes" | hold=0.6 | sfx=whoosh | family=transition]]
[[T13 checklist | id=S12 | text="Two-minute triage" | items="Location picked from the hierarchy; Asset linked where known; Problem type from a controlled list; Contact for updates" | motion="items tick in under a 2:00 timer" | beats=2.0;4.0;6.0;8.0 | slide_style="version-1 multi-box slide, animated: boxes enter one by one, highlight moves to the item being spoken, boxes slide or scale" | family=slide]]
**ADA:** Triage is the most valuable two minutes in reactive work. The operator chooses the place from the hierarchy rather than typing it. Links the equipment if the caller can name it, so its breakdown record grows. Chooses what's wrong from a fixed list. And takes a name and number for updates.
[[T06 matrix | id=S13 | text="Priority = problem type × location criticality" | cols="Problem; Care home ward; Office; Store" | rows="Loss of heating; P1 emergency; P2 urgent; P4 routine; Water leak; P1; P2; P3; Lift fault; P1; P2; P3" | motion="matrix fills; the heating row lights three different colours" | beats=2.0;4.0;6.0 | slide_style="version-1 multi-box slide, animated: boxes enter one by one, highlight moves to the item being spoken, boxes slide or scale" | family=slide]]
Priority shouldn't be a guess either. Each problem type carries a starting priority, and how critical the location is moves it up or down. Loss of heating is urgent in an office, an emergency on a care home ward, and routine in a store room.
[[T05 migration_path | id=S13b | text="'It's getting hot in here' → P1 (synthetic)" | steps="Caller: data room 01-014; Type: loss of cooling; Location criticality: high; Default P2 → P1" | motion="the call's words lift into fields; the priority chip flips from amber to red" | beats=2.0;4.0;6.0 | family=drawn]]
Here's the matrix at work. A caller says the server room is getting hot. Location: the data room on floor one. Problem type: loss of cooling, which defaults to urgent. The room is flagged high criticality, so it becomes an emergency automatically, and nobody had to decide under pressure.
[[T15 challenger | id=S14 | who=CHALLENGER | text="How many problem types is right?" | motion="card slides in from the right; music dips" | family=drawn]]
**CHALLENGER:** So how many problem types should we have?
[[T09 chart | id=S15 | text="'Other' share: keep it under 3%" | motion="donut of call types; the 'other' slice grows to 9% and turns red, then shrinks to 2.5% after two new types are added" | beats=2.0;4.0;6.0 | tag="Synthetic example" | slide_style="version-1 multi-box slide, animated: boxes enter one by one, highlight moves to the item being spoken, boxes slide or scale" | family=slide]]
**ADA:** Usually around thirty. A list people can hold in their heads beats an exhaustive one nobody uses. Review them twice a year against real calls, and watch the share logged as other. If it climbs past about three per cent, a new type is hiding in the free text.
[[T03 pip | id=S16 | pip=Ada | text="Mis-prioritised is already failed" | main="a public FM contract schedule excerpt (paraphrased): wrong priority counts as a KPI failure" | motion="Ada PiP lower right" | beats=2.5;5.0 | family=drawn]]
Some contracts are strict about this. One public sector F M contract schedule we've read counts a wrongly assigned priority as a performance failure in its own right. So triage isn't admin. It's the first measured step.
[[PH photo | id=S17 | text="An assistant at the front door" | photo="Full-bleed: helpdesk operator's desk with headset and keyboard, screen blurred, warm light, no face" | kw="helpdesk desk headset keyboard; service desk workstation" | src="Pexels or Unsplash" | motion="Ken Burns 100 to 106%" | beats=3.5;7.0;10.5;14.0 | fallback="drawn line-art illustration of: An assistant at the front door" | family=photo]]
Version seven adds Agora Assistant, which MRI positions as an intelligent helpdesk. If it suggests problem types or priorities, hold it to the same controlled list and the same matrix, and review a sample of its suggestions every week.

## 3. Define the clock

#### Part 2
[[CW chapter_wipe | id=S18 | chapter=3 | text="Define the clock" | hold=0.6 | sfx=whoosh | family=transition]]
[[T06 matrix | id=S19 | text="The clock, on one page (synthetic)" | cols="Priority; Attend; Fix; Clock hours; Pauses allowed" | rows="P1 emergency; 2 h; 6 h; 24/7; none; P2 urgent; 4 h; 24 h; 24/7; access, approved; P3 routine; 1 day; 5 days; Mon–Fri 08:00–18:00; access, parts, approved; P4 planned; 5 days; 20 days; Mon–Fri 08:00–18:00; approved" | motion="table builds row by row; 'approved' cells glow" | beats=2.0;4.0;6.0;8.0 | slide_style="version-1 multi-box slide, animated: boxes enter one by one, highlight moves to the item being spoken, boxes slide or scale" | family=slide]]
**ADA:** A service level is a promise, and a promise needs a clock. Per priority, the page answers four questions. How fast must someone arrive? How fast must it be fixed? Which hours count: all of them, or office hours, and with which holidays removed? And when may the clock stop, who stops it, and who signs that off?
[[KT kinetic | id=S20 | text="Write it. Agree it. Lock it." | motion="three stamps on a one-page table" | sfx=tick | family=drawn]]
Both sides sign that page before anyone touches configuration.
[[T04 architecture | id=S21 | text="Locked targets" | motion="the priority table drops into Evolution; padlocks snap onto each target; an 'extend this job?' button greys out" | beats=2.0;4.0 | slide_style="version-1 multi-box slide, animated: boxes enter one by one, highlight moves to the item being spoken, boxes slide or scale" | family=slide]]
Then lock the targets in Evolution, so nobody can quietly extend them one job at a time. Changes to the page go through the same two signatures, and apply from the first of a month, to new calls only.
[[T10 timeline | id=S22 | text="Routine, five working days (synthetic)" | steps="Thu 16:30 logged; Thu 1.5 h; Fri 10 h; Mon, Tue, Wed 30 h; Thu 8.5 h; due Thu 16:30" | motion="working-hour blocks fill along a two-week strip; weekend greyed" | beats=2.0;4.0;6.0;8.0 | tag="Synthetic example" | family=drawn]]
Now the arithmetic. Take a routine fix target of five working days, on an eight-till-six clock: fifty counted hours. The call comes in at four thirty on a Thursday. That day counts ninety minutes. Friday counts ten hours, the weekend nothing, then ten each on Monday, Tuesday and Wednesday, and the final eight and a half on the next Thursday. It falls due at four thirty, exactly a week later.
[[T09 chart | id=S23 | text="Same job, logged before Good Friday" | motion="the strip redraws; Good Friday and Easter Monday grey out; the due marker slides from Thursday to the following Monday; a small flag notes 'Scotland: Easter Monday not a bank holiday'" | beats=2.0;4.0;6.0 | tag="Synthetic example" | slide_style="version-1 multi-box slide, animated: boxes enter one by one, highlight moves to the item being spoken, boxes slide or scale" | family=slide]]
Now let the same call arrive on the Thursday before Easter. Good Friday and Easter Monday don't count, so the due time lands on the Monday after, eleven days from the call. A calendar without the holidays would show a breach on a job the contract says was on time. And which calendar? Easter Monday is a bank holiday in England, Wales and Northern Ireland, but not in Scotland. Name someone to update the calendars every year.
[[T03 pip | id=S24 | pip=Ada | text="Out of hours on a working-hours clock" | main="a call logged at 19:00 shows its clock starting at 08:00 the next morning" | motion="Ada PiP lower left" | beats=2.5 | family=drawn]]
And one line people leave off. On an office-hours clock, a call that arrives at seven in the evening doesn't start counting until eight the next morning. Put it on the page.
[[T06 matrix | id=S24b | text="A public example (paraphrased)" | cols="Priority; Attend; Rectify" | rows="A, core; 2 h; 6 h; A, non-core; 3 h; 6 h; Lift entrapment; release within 1 h; –" | motion="rows build; source line under the table" | beats=2.0;4.0 | slide_style="version-1 multi-box slide, animated: boxes enter one by one, highlight moves to the item being spoken, boxes slide or scale" | family=slide]]
If you want a reference point, published public sector contracts show the same shape. One council's F M service schedule sets its top priority at two hours to attend, or three in its non-core category, six hours to put right, and one hour to release someone trapped in a lift.

## 4. Pauses, and the Friday leak

[[CW chapter_wipe | id=S25 | chapter=4 | text="Pauses, and the Friday leak" | hold=0.6 | sfx=whoosh | family=transition]]
[[T10 timeline | id=S26 | text="Ceiling leak, P2, fix target 24 h (synthetic)" | steps="Fri 22:40 logged; Sat 01:10 attended, made safe; Sat 02:30 paused: no access to flat above; Sun 05:30 resumed; Sun 07:10 fixed" | motion="stopwatch runs along the timeline, greys out during the pause, resumes; elapsed and clock counters run side by side" | beats=2.0;4.0;6.0;8.0;10.0 | tag="Synthetic example" | family=drawn]]
**ADA:** Back to the leak. Priority two, fix within twenty-four hours, clock running around the clock. Logged on Friday at twenty to eleven. Attended at ten past one and made safe. The source is a burst pipe in the flat above, and nobody can get in. At half past two on Saturday morning the clock is paused for access, and the duty supervisor approves it ten minutes later, with the reason: no access to the flat above. Access comes at half past five on Sunday morning. Fixed at ten past seven.
[[T08 metric | id=S27 | text="32 h 30 elapsed − 27 h paused = 5 h 30" | motion="three counters: elapsed 32:30, paused 27:00, clock 5:30; a 24 h target bar beside the clock counter turns green" | beats=2.0;4.0;6.0 | slide_style="version-1 multi-box slide, animated: boxes enter one by one, highlight moves to the item being spoken, boxes slide or scale" | family=slide]]
Do the sums on the clock, not the calendar. Elapsed time: thirty-two and a half hours. Paused: twenty-seven. Clock time: five and a half hours against a twenty-four hour target.
[[T15 challenger | id=S28 | who=CHALLENGER | text="So which manager is right?" | motion="card slides in from the left; music dips" | family=drawn]]
**CHALLENGER:** So which manager is right, A or B?
[[T03 pip | id=S29 | pip=Ada | text="Approved pause: met. Unapproved: breached." | main="the pause segment with an approval stamp; without the stamp it turns red" | motion="Ada PiP lower right" | beats=2.5;5.0 | kw="helpdesk operator headset desk" | src="Pexels, Pixabay or Unsplash (no faces, no logos)" | layout_hint="presenter PiP over the photo backdrop, Ken Burns 100 to 106%" | fallback="drawn line-art illustration of: Approved pause: met. Unapproved: breached." | family=photo]]
**ADA:** It depends on one field. If the contract allows access pauses and the pause was approved, by the named person, with a reason, it's met. If nobody approved it, manager A is right, and it's breached by eight and a half hours.
[[KT kinetic | id=S30 | text="Reason. Approver. Recorded." | motion="pause icon gains two tags: reason, approver" | sfx=tick | family=drawn]]
So every pause needs a reason and an approver, recorded on the job.
[[PH photo | id=S30b | text="Who may stop the clock" | photo="Full-bleed: supervisor's hand signing a tablet with a stylus in a corridor, face not shown" | kw="tablet signature stylus; approval sign tablet" | src="Pexels or Unsplash" | motion="Ken Burns 100 to 107%" | beats=3.5;7.0;10.5 | fallback="drawn line-art illustration of: Who may stop the clock" | family=photo]]
Keep the list of pause reasons short: no access, waiting for parts, waiting for the client's decision. Let engineers request a pause, but only a named supervisor approve it, within an hour, or the clock keeps running.

## 5. Escalate on the same clock

[[CW chapter_wipe | id=S31 | chapter=5 | text="Escalate on the same clock" | hold=0.6 | sfx=whoosh | family=transition]]
[[T09 chart | id=S32 | text="Escalate at 50% and 80%" | motion="a 4-hour bar; markers drop at 2 h 00 and 3 h 12; a supervisor icon at the first, a manager icon at the second" | beats=2.0;4.0 | family=drawn]]
**ADA:** The point of escalation is a warning while there's still time to act. A common pattern alerts a supervisor at the halfway mark and a manager at eighty per cent. On a four-hour attend target, those fall at two hours and at three hours twelve minutes.
[[PH broll | id=S33 | text="Monday 08:01: 140 emails" | broll="Full-bleed: laptop screen edge with an inbox notification counter climbing, screen content blurred, morning light" | kw="email notifications laptop morning; inbox overflow" | src="Pexels or Pixabay video" | motion="slow push-in; a counter climbs to 140" | beats=3.5;7.0 | fallback="drawn line-art illustration of: Monday 08:01: 140 emails" | family=photo]]
In a synthetic example, a team switched escalation on for routine jobs. At one minute past eight on Monday, a hundred and forty emails arrived at once.
[[T07 comparison | id=S34 | text="Two clocks, one job" | cols="Escalation; Service level" | rows="Counted: elapsed hours / working hours; Weekend: counted / ignored; Result: 140 false alarms / no breaches" | motion="split screen; the weekend block is red on the left, grey on the right; they merge onto one calendar" | beats=2.0;4.0 | slide_style="version-1 multi-box slide, animated: boxes enter one by one, highlight moves to the item being spoken, boxes slide or scale" | family=slide]]
The alerts had been timed in plain elapsed hours, weekend included, while the targets ran on office hours. Different clocks for the same jobs. Once the alerts used the working calendar too, the flood stopped, and the test pack gained two awkward cases: a Thursday-afternoon call, and one on the eve of a bank holiday.
[[KT kinetic | id=S35 | text="Shared mailbox = nobody." | motion="email envelope drops into an empty inbox labelled 'shared'" | sfx=tick | family=drawn]]
And send alerts to named people.
[[T03 pip | id=S35b | pip=Ada | text="Alerts to named people" | main="emergency alert to a duty manager's phone; routine alert to the contract supervisor; a shared mailbox greyed out" | motion="Ada PiP lower right" | beats=2.5;5.0 | kw="stopwatch close up" | src="Pexels, Pixabay or Unsplash (no faces, no logos)" | layout_hint="presenter PiP over the photo backdrop, Ken Burns 100 to 106%" | fallback="drawn line-art illustration of: Alerts to named people" | family=photo]]
A shared mailbox reads them to nobody. Emergencies go to the duty manager's phone; routine alerts go to the supervisor who owns that contract.

## 6. The denominator

#### Part 3
[[CW chapter_wipe | id=S36 | chapter=6 | text="The denominator" | hold=0.6 | sfx=whoosh | family=transition]]
[[T08 metric | id=S37 | text="371 ÷ 412 = 90.0%" | motion="counters: completed 412, on time 371; percentage 90.0% builds" | beats=2.0;4.0 | tag="Synthetic example" | family=drawn]]
**ADA:** Now the headline figure. Routine jobs closed this month: four hundred and twelve. Inside target: three hundred and seventy-one. Ninety per cent.
[[KT kinetic | id=S37b | text="Ninety. Or eighty-five?" | motion="90.0% wobbles; a question mark slides beside it" | sfx=tick | kw="engineer phone electrical cabinet" | src="Pexels, Pixabay or Unsplash (no faces, no logos)" | layout_hint="kt_plate: words over the photo, Ken Burns 100 to 106%" | fallback="drawn line-art illustration of: Ninety. Or eighty-five?" | family=photo]]
Looks healthy. Now look at what's missing.
[[T09 chart | id=S38 | text="+23 still open, already late → 85.3%" | motion="a 23-job block slides into the denominator; the bar drops from 90.0% to 85.3%" | beats=2.0;4.0 | tag="Synthetic example" | family=drawn]]
Meanwhile twenty-three jobs are still open and already late. Put them in the bottom of the fraction and the figure drops to eighty-five point three. Neither number is a calculation error. The contract has to say which one it means.
[[T03 pip | id=S39 | pip=Ada | text="Report a breach when it happens" | main="a job's breach flag appears at the target time, not at closure" | motion="Ada PiP lower left" | beats=2.5;5.0 | family=drawn]]
We recommend the target basis: a breach is reported in the month it happens, not in the month someone finally closes the job. Otherwise the worst jobs hide in next month's figures, or never appear at all.
[[T06 matrix | id=S40 | text="First-time fix (synthetic)" | cols="Measure; Jobs" | rows="Jobs completed; 1,000; Needed a follow-on visit; 96; Same fault again within 14 days; 44; Fixed first time; 860 (86%)" | motion="rows build; the 44 row links to an asset icon" | beats=2.0;4.0;6.0 | slide_style="version-1 multi-box slide, animated: boxes enter one by one, highlight moves to the item being spoken, boxes slide or scale" | family=slide]]
First-time fix has the same trap. Of a thousand jobs, ninety-six needed a second visit, and forty-four were the same fault returning within a fortnight. That leaves eight hundred and sixty, eighty-six per cent. But you can only spot a returning fault if the job is linked to the asset. Without the link, those forty-four look like new jobs and the score looks better than it is.
[[T08 metric | id=SR1 | text="Duplicates: 19 jobs 'met' in five minutes" | motion="the 371 / 412 fraction; 19 duplicate cards lift out of both numbers; the result ticks from 90.0% to 89.6%" | beats=2.0;4.0;6.0 | sfx=tick | tag="Synthetic example" | slide_style="version-1 multi-box slide, animated: boxes enter one by one, highlight moves to the item being spoken, boxes slide or scale" | family=slide]]
**ADA:** Duplicates distort the figure from the other side. When something visible breaks, three people phone it in. If the operator logs three jobs and closes two as duplicates five minutes later, those two count as fixed inside target. In this month's four hundred and twelve, nineteen were duplicates closed that way. Take them out, and on-time drops from ninety per cent to eighty-nine point six.
[[KT kinetic | id=SR2 | text="Link duplicates. Never count them." | motion="kt_block: two duplicate cards clip onto the original job with a chain icon" | beats=1.2 | sfx=tick | family=drawn]]
**ADA:** So give duplicates their own closure code, linked to the original job.
[[PH photo | id=SR3 | text="One leak, three callers" | photo="Full-bleed: office corridor with a wet floor sign and a ceiling tile removed, no people" | kw="wet floor sign office corridor; ceiling tile removed leak" | src="Pexels, Pixabay or Unsplash (no faces, no logos)" | motion="Ken Burns 100 to 106%; three caller icons link to one job card; a 'duplicate rate by building' mini bar chart rises" | beats=2.5;5.0;7.5 | fallback="drawn line-art illustration of: One leak, three callers" | family=photo]]
**ADA:** Exclude that code from every service level calculation, and callers still get updates through the original job. Then watch the duplicate rate itself. A building that generates many is telling you its problem is visible to a lot of people, and nobody has told them it's in hand.
[[T12 code | id=S41 | text="One met flag, calculated once (illustrative)" | lang=sql | motion="a single CASE expression types in; arrows lead from it to helpdesk, dashboard, portal and Power BI icons" | label="Illustrative; names vary by release" | beats=2.0;4.0;6.0 | family=drawn]]
Work out met or breached in exactly one place, and have every screen read that answer: the helpdesk view, Evolution's dashboards, the client portal, and Power BI if you use it. Then every meeting starts from the same number. And before the monthly meeting, pick twenty jobs at random from a plain export, work out the clock by hand, and compare. If even one disagrees with the system, find out why before the slide goes anywhere.

## 7. Three warnings

[[CW chapter_wipe | id=S42 | chapter=7 | text="Three warnings" | hold=0.6 | sfx=whoosh | family=transition]]
[[T09 chart | id=S43 | text="Priority inflation (synthetic)" | motion="urgent volume line doubles over six months while estate size stays flat; urgent compliance line falls from 94% to 79%" | beats=2.0;4.0 | tag="Synthetic example" | slide_style="version-1 multi-box slide, animated: boxes enter one by one, highlight moves to the item being spoken, boxes slide or scale" | family=slide]]
**ADA:** Three warnings. First, priority inflation. A synthetic college saw its urgent calls double in half a year while the buildings stayed exactly the same. On-time performance for urgent work slid from ninety-four per cent to seventy-nine. When everything is urgent, nothing is.
[[KT kinetic | id=S43b | text="Everything urgent = nothing urgent." | motion="red priority chips multiply until they turn grey" | sfx=tick | family=drawn]]
The fix: a monthly review of urgent calls against the matrix.
[[T07 comparison | id=S44 | text="Reported vs audited (synthetic)" | cols="Provider report; Client audit" | rows="Compliance: 97% / 88%; Cause: 61 access pauses nobody approved" | motion="split screen; the 61 pauses drop out and the left bar falls to meet the right" | beats=2.0;4.0 | tag="Synthetic example" | slide_style="version-1 multi-box slide, animated: boxes enter one by one, highlight moves to the item being spoken, boxes slide or scale" | family=slide]]
Second, unapproved pauses. A provider reported ninety-seven per cent. The client's audit found eighty-eight. The gap was sixty-one jobs where someone had stopped the clock for access and nobody had signed it off.
[[PH photo | id=S45 | text="Late updates turn reports into fiction" | photo="Full-bleed: engineer's van interior with a phone on the dashboard mount, dusk, no plates, screen dark" | kw="van dashboard phone mount dusk; work van interior" | src="Pexels or Unsplash" | motion="Ken Burns 100 to 106%" | beats=3.5;7.0 | fallback="drawn line-art illustration of: Late updates turn reports into fiction" | family=photo]]
Third, late status updates, entered from the van at the end of the day. They turn every service level report into fiction.
[[T13 checklist | id=S46 | text="One cure for all three" | items="A written definition; A monthly review; A short conversation before numbers reach a client; Customer Satisfaction defined the same way" | motion="items tick" | beats=2.0;4.0;6.0 | slide_style="version-1 multi-box slide, animated: boxes enter one by one, highlight moves to the item being spoken, boxes slide or scale" | family=slide]]
All three are cured the same way. Write the rule down, look at it every month, and talk it through internally before any figure goes to a client. And when a definition changes, switch it on the first day of a reporting month, never halfway through, so no figure mixes two sets of rules. If you use version seven's expanded Customer Satisfaction module, define its score the same way, and decide whether an unanswered survey counts.

## 8. Close

[[CW chapter_wipe | id=S47 | chapter=8 | text="Close" | hold=0.6 | sfx=whoosh | family=transition]]
[[T02 presenter | id=S48 | slot=[ADA ON SCREEN] | text="Recap" | motion="recap card: five takeaways tick in" | beats=1.5;3.0;4.5;6.0 | family=drawn]]
**ADA:** So: timestamps tapped on site. Two-minute triage with a matrix, not a guess. One page that defines the clock, the holidays and the pauses, signed by both sides. Escalation on the same clock. And one met flag, on the target basis, used everywhere.
[[T08 metric | id=S49 | text="Next: 252 MB at lunchtime" | motion="teaser: an upload progress bar stuck at 40% while a P1 job card waits behind it" | beats=2.0 | family=drawn]]
Next time: mobile working with MRI Evo GO, and two hundred and fifty megabytes of photos uploading at lunchtime while a priority one waits behind them.
[[PH photo | id=S50 | text="Independent of MRI Software" | photo="Full-bleed: soft-focus city street at night with blurred lights, no signage legible" | kw="city night bokeh street; blurred lights night" | src="Pexels or Unsplash" | motion="slow drift; small text block bottom left, no logos" | beats=3.5;7.0;10.5 | fallback="drawn line-art illustration of: Independent of MRI Software" | family=photo]]
MRI Evolution is a product of MRI Software. Sky Tecks is independent and not affiliated with MRI Software. Examples are synthetic, and nothing here is contractual or legal advice.
[[EC end_card | id=S51 | text="Flavio Negri, Director and Chief Architect, SCAITECHS LTD" | contact="info@scaitechs.com" | pointers="Article with the clock page and worked calculations: scaitechs.com; Playlist: MRI Evolution Deep Dives" | disclaimer="General information only. Examples are synthetic. Validate with your contract, MRI Software documentation and your own testing. SCAITECHS LTD accepts no responsibility for errors in calculations, information or advice. MRI Evolution is a product of MRI Software; SCAITECHS LTD is not affiliated with MRI Software." | ai_notice="Ada is an AI-generated presenter. The voice is synthetic." | motion="elements slide in staggered; music rises" | family=transition]]
**ADA:** Thanks for watching.

---

## Data payloads (YAML, keyed by scene id)

```yaml
data:
  S19:
    rows:
      - {priority: P1, attend: "2 h", fix: "6 h", clock: "24/7", pauses: "none"}
      - {priority: P2, attend: "4 h", fix: "24 h", clock: "24/7", pauses: "access, approved"}
      - {priority: P3, attend: "1 working day", fix: "5 working days", clock: "Mon-Fri 08:00-18:00", pauses: "access, parts, approved"}
      - {priority: P4, attend: "5 working days", fix: "20 working days", clock: "Mon-Fri 08:00-18:00", pauses: "approved"}
  S22:
    target_hours: 50
    split: "Thu 1.5 + Fri 10 + Mon 10 + Tue 10 + Wed 10 + Thu 8.5 = 50"
    due: "following Thursday 16:30"
  S23:
    split: "Thu 1.5 + (Good Fri) + (Easter Mon) + Tue 10 + Wed 10 + Thu 10 + Fri 10 + Mon 8.5 = 50"
    due: "Monday 16:30, eleven days after logging"
  S26:
    logged: "Fri 22:40"
    attended: "Sat 01:10 (2 h 30, attend target 4 h: met)"
    paused: "Sat 02:30 - Sun 05:30 = 27 h 00"
    fixed: "Sun 07:10"
    elapsed: "32 h 30"
    clock: "5 h 30 vs 24 h (met if pause approved; 8 h 30 over if not)"
  S32:
    target: "4 h"
    escalations: ["50% = 2 h 00", "80% = 3 h 12"]
  S37:
    completed: 412
    on_time: 371
    pct: "90.0%"
  S38:
    open_past_target: 23
    pct: "371 / 435 = 85.3%"
  S40:
    jobs: 1000
    follow_on: 96
    repeat_14d: 44
    ftf: "860 / 1000 = 86.0%"
  S41:
    code: |
      CASE WHEN fixed_at IS NOT NULL
                AND clock_minutes(logged_at, fixed_at, calendar, approved_pauses) <= fix_target_minutes
           THEN 'Met'
           WHEN fixed_at IS NULL AND clock_minutes(logged_at, NOW(), calendar, approved_pauses) > fix_target_minutes
           THEN 'Breached (open)'
           WHEN fixed_at IS NULL THEN 'Open, in target'
           ELSE 'Breached' END AS met_flag
```
