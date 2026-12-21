---
peer_review: PeerReview_EVO_Ep07_v1.0 (21 Dec 2026, Team account peer-review worker P1): v2.1 supersedes v2.0; changes listed in the peer-review file; scene plan v3.2 supersedes EVO_Ep07_SceneCues_v3.1.md
clearance: public
title: EVO_Ep07 scene-cue script v3.2 (Visual Standard v3)
source: EVO_Ep07_Script_v2.1.md (Drive folder PeerReview_Ada_AI92_EVO_v1), narration identical word for word (validated)
standard: SCAITECHS Video Visual Standard v3.0 (Google Doc 1BIXWjKjfh6n6vQV9igEocVCNI_J-6vxtkxPTyZ2a8DI)
job: J09, 20 Dec 2026; v3.1 upgrade 21 Dec 2026 (day-run worker D5)
upgrade: "v3.1 replaces every scene marked Derived from narration with a concrete visual (diagram, comparison, payload table, code or config window, timeline, checklist) built only from facts in the source script; upgraded scenes carry upgraded_v3.1=yes. Narration unchanged word for word. v3.0 is kept unchanged."
method: "Automated cue pre-pass (Claude, rule-based on the catalogue trigger column, Standard 3.2 'auto-cueing'), validated by j09_validate.py. Stored as a new version; the source script is not changed. The Gemini visual rubric and Claude frame check still apply before render."
---

# Mobile Working With MRI Evolution Go

**Episode:** EVO_Ep07. **Source format:** v2 (NARRATION / ADA / CHALLENGER lines with ON SCREEN briefs).
**Area:** Area 1, CAFM / EAM. **Presenter:** Ada (AI-generated presenter, labelled as AI on screen; on camera HeyGen Antonia, never cloned). **Slide-narration voice:** OPEN DECISION for Flavio (Ada's narration voice is not chosen yet); any "Voice" line in the source header is history only.
**Challengers:** [FRENCH CHALLENGER] (young French man, provisional voice Gemini Puck) and [SPANISH CHALLENGER] (young Spanish woman, provisional voice Gemini Leda). Names not approved. The first challenger follows the J13 allocation; the two then alternate.
**Accent colour:** MRI Evolution dark green #1B5E3A (light #3E8E63). Neutrals: deep navy #0B1726, off-white #F5F7FA, mid grey #6B7785. Fonts Inter / JetBrains Mono. Icons Lucide, 2 px line.
**Format:** long, 16:9 master 1920x1080. **Code panels:** code_na=true (the source has 0 code/SQL visual(s); none invented, as the topic is not code-centred).

## How to read this file

- Spoken text is unchanged from the source. Labels: `NARRATION` = presenter voice-over; `ADA` lines keep the label `ADA`; challenger questions (`CHALLENGER` / `QUESTION`) become `[FRENCH CHALLENGER]` or `[SPANISH CHALLENGER]`. A paragraph or sentence may continue over several lines where a cue marks the trigger word; it is spoken as one.
- Cues are in double square brackets on their own line and are stripped before TTS (Standard 3.2). A scene cue opens a scene that lasts until the next one; `[[+ step=n]]` is a build step on the next word (for R01 sources, steps fire on the SCREEN anchor phrases). `brief` keeps the source's ON SCREEN / SCREEN content (its labels are the on-screen text); "Derived from narration" marks scenes added because the source had no visual there. `est` = estimated time at 145 words a minute plus reading holds.
- **v3.1:** scenes with `upgraded_v3.1=yes` replace the v3.0 placeholder scenes that were marked "Derived from narration". Their fields (nodes, edges, columns, rows, payload, code, milestones, items) are the on-screen content. Figures in them are either spoken in the script or labelled synthetic or illustrative on screen; names in payloads are fictional.
- Numbers on counters and charts are only figures spoken in the script or its synthetic scenarios, labelled "illustrative" on screen. No new figures are invented.
- **Asset policy for every photo and B-roll brief (Standard 3.4):** source from Pexels, Pixabay or Unsplash only (free licences, no attribution required; credit anyway in the description). Log URL, author, licence and download date in assets/manifest.csv. No logos or trademarks, no identifiable people in endorsing or sensitive contexts, no real client sites or names, no editorial-only images, no AI images that imitate product screens. Every photo moves (Ken Burns or gentle pan).
- Chapter bar on every frame except the title slide, full-frame presenter open and close, and end card.

---

## 0. Title and series banner

[[T01 hook_burst | id=S01 | text="Where the work gets done" | beats=0.8;1.6;2.4;3.2;4.0 | sfx=whoosh | broll="Full-bleed B-roll: maintenance technician using a tablet beside plant equipment, face not shown" | kw="engineer with tablet; maintenance technician tablet" | src="Pexels or Pixabay video" | motion="full-bleed B-roll with Ken Burns from frame 1; kinetic headline punches in word by word; icon pop" | est="0:00.0-0:02.9 (3 s)"]]

**NARRATION:** M R I Evolution Deep Dives.
[[TS title_slide | id=S02 | hold=0.6 | text="Mobile Working With MRI Evolution Go" | brief="House-style title slide in MRI dark green. Series banner: 'MRI Evolution Deep Dives'. Title: 'Mobile Working With MRI Evolution Go'. Board in the London room shows the SCAITECHS logo and the topic title." | beats=1.2;2.4 | motion="house-style title slide; elements slide in staggered 0.1 s" | est="0:02.9-0:04.7 (2 s)"]]
Today: mobile working
[[KT kinetic | id=S03 | text="Where the work gets done" | beats=1.0 | motion="words punch in and stack; area-colour underline sweep" | est="0:04.7-0:09.7 (5 s)"]]
with M R I Evolution Go, and getting the field basics right.

---

## 1. Where the work gets done

[[CW chapter_wipe | id=S04 | text="Chapter 1 - Where the work gets done" | chapter=1 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="0:09.7-0:10.3 (1 s)"]]

[[T02 presenter | id=S05 | text="I'm Ada, an AI-generated presenter." | slot=[ADA ON SCREEN] | layout=split with photo | staging="Ada standing, phone in hand rather than tablet; camera moves from full body to medium shot; AI presenter label in the corner." | lower_third="Ada, AI presenter, SCAITECHS Academy + AI-presenter label (4 s)" | photo="Right half: plant room pipes, valves and gauges, slow pan" | kw="plant room pipes and valves; HVAC plant room" | src="Pexels, Pixabay or Unsplash" | keywords="Every SLA figure and...; If that tap happens at the..." | motion="presenter clip; gentle push-in; keyword stack builds on the right half" | est="0:10.3-0:32.6 (22 s)"]]

**ADA:** I'm Ada, an AI-generated presenter.
[[+ step=2]]
Every S L A figure
[[+ step=3]]
and every compliance figure in this series starts the
[[+ step=4]]
same way: a tap on a phone,
[[+ step=5]]
in a plant room, a corridor
[[+ step=6]]
or a car park.
[[+ step=7]]
If that tap happens at the wrong time,
[[+ step=8]]
or not at all, no report can fix it.

[[PH photo | id=S06 | text="This is where your data is created." | brief="Three images: basement plant room, roof plant, car park. Caption: 'This is where your data is created.'" | items="This is where your data is created." | tag="Synthetic example" | photo="Full-bleed: laptop showing an out-of-focus dashboard" | kw="dashboard on laptop blurred; analytics screen" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 108% or gentle pan; caption slides in lower left" | est="0:32.6-0:50.4 (18 s)"]]

**NARRATION:** So mobile working is a data design problem as much as a technology one.
[[+ step=2]]
Today: what's published about mobile working with M R I Evolution,
[[+ step=3]]
how to test it, how to measure it, and the basics that matter more than any dashboard.

[[T15 challenger | id=S07 | text="Isn't mobile just the desktop on a smaller screen?" | who=[FRENCH CHALLENGER] | voice="Gemini Puck (provisional)" | motion="challenger avatar chip slides in with speech bubble; kinetic question text; music dips" | est="0:50.4-0:54.5 (4 s)"]]

**[FRENCH CHALLENGER]:** Isn't mobile just the desktop on a smaller screen?

[[T02 presenter | id=S08 | text="It shouldn't be." | slot=[ADA ON SCREEN] | layout=full frame | keywords="And according to MRI's..." | motion="presenter clip; gentle push-in; keyword stack builds on the right half" | est="0:54.5-1:02.0 (7 s)"]]

**ADA:** It shouldn't be.
And according to M R I's own public listing, it isn't meant to be.

---

## 2. What MRI and public listings say

[[CW chapter_wipe | id=S09 | text="Chapter 2 - What MRI and public listings say" | chapter=2 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="1:02.0-1:02.6 (1 s)"]]

[[T13 checklist | id=S10 | text="Connect with your mobile workforce through an integrated, configurable hub" | brief="Quote cards, each with 'accessed 20 December 2026': MRI Evolution product page, 'Connect with your mobile workforce through an integrated, configurable hub', 'even when offline'. App Store listing 'MRI Evolution GO': 'a cloud based software platform enabling the rapid delivery of enterprise mobile processes'. G-Cloud listing: 'The applications are not designed to mimic, or replicate the desktop service.'" | items="accessed 20 December 2026; Connect with your mobile workforce through an integrated, configurable hub; even when offline; MRI Evolution GO; a cloud based software platform enabling the rapid delivery of enterprise mobile processes; The applications are not designed to mimic, or replicate the desktop service." | motion="items appear one by one; tick draws on as each is spoken; progress ring fills" | hold=1.5 | est="1:02.6-1:34.3 (32 s)"]]

**NARRATION:** M R I Software's product page describes a configurable hub for the mobile workforce, with access even when offline.
[[+ step=2 | text="Connect with your mobile workforce through an integrated, configurable hub"]]
The app store listing describes M R I Evolution Go as a cloud-based platform for delivering enterprise mobile processes.
[[+ step=3 | text="even when offline"]]
And the U K G Cloud listing lists native apps for tasks like call logging,
[[+ step=4 | text="MRI Evolution GO"]]
room booking, task management and asset verification, and says plainly that they're not designed to replicate the desktop service.

[[PH photo | id=S11 | text="What MRI and public listings say" | photo="Full-bleed: service desk with headsets and monitors, faces not identifiable" | kw="service desk headset office; IT support desk" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 108% or gentle pan; caption slides in lower left" | est="1:34.3-1:55.3 (21 s)"]]

**NARRATION:** That's a useful design principle.
Decide which tasks belong on a phone, and design them for a phone,
[[+ step=2]]
starting from what the engineer must record on site.
Don't try to carry every desktop field into the field.
[[+ step=3]]
Device support and offline behaviour vary by release, so confirm them for yours.

---

## 3. What reviews suggest

[[CW chapter_wipe | id=S12 | text="Chapter 3 - What reviews suggest" | chapter=3 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="1:55.3-1:55.9 (1 s)"]]

[[T13 checklist | id=S13 | text="Capterra: 4.2 out of 5, 26 reviews (checked 20 December 2026)" | brief="Two tiles: 'Capterra: 4.2 out of 5, 26 reviews (checked 20 December 2026)'; 'App Store: rating recently reset; few visible reviews'. Under both: 'Small, self-selected samples.'" | items="Capterra: 4.2 out of 5, 26 reviews (checked 20 December 2026); App Store: rating recently reset; few visible reviews; Small, self-selected samples." | motion="items appear one by one; tick draws on as each is spoken; progress ring fills" | hold=1.5 | est="1:55.9-2:27.2 (31 s)"]]

**NARRATION:** Public reviews are few and self-selected, so treat them as a signal, not a verdict.
[[+ step=2 | text="App Store: rating recently reset; few visible reviews"]]
When we checked, reviewers praised flexibility and support.
[[+ step=3 | text="Small, self-selected samples."]]
Several comments this year mentioned the mobile app integrating less smoothly than the desktop,
[[+ step=4]]
sync between portal and devices, and jobs reaching devices late.
[[+ step=5]]
On the app store, the rating had recently been reset,
[[+ step=6]]
and the few visible reviews were mostly about speed and new jobs not appearing.

[[PH photo | id=S14 | text="What reviews suggest" | photo="Full-bleed: empty hospital corridor, soft light, no people, no signage" | kw="empty hospital corridor; hospital plant room" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 108% or gentle pan; caption slides in lower left" | est="2:27.2-2:53.3 (26 s)"]]

**NARRATION:** Our reading: some users want faster sync and a simpler view of their own work.
[[+ step=2]]
On any platform, configuration, connectivity and device management explain a large share of those complaints.
[[+ step=3]]
So let's look at what you control: the devices, the network where your engineers actually stand,
[[+ step=4]]
the screens you configure, and the habits you measure.
None of those needs a new release.

---

## 4. Test where the work is

[[CW chapter_wipe | id=S15 | text="Chapter 4 - Test where the work is" | chapter=4 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="2:53.3-2:53.9 (1 s)"]]

[[T07 comparison | id=S16 | text="Test plan table: basement plant room, roof..." | brief="Test plan table: basement plant room, roof plant, lift motor room, remote depot, shared night-shift tablet. Pass criteria appear beside each." | pip=Ada | motion="columns slide in; rows reveal as named; winning cells highlight in area colour" | hold=1.5 | est="2:53.9-3:23.1 (29 s)"]]

**NARRATION:** Test in basements, on roofs, in lift motor rooms and at remote sites.
Not in the office.
[[+ step=2]]
Complete a P P M with six readings and two photographs offline, then walk to signal.
Does everything sync?
[[+ step=3]]
Is anything duplicated?
Then try a shared night-shift tablet, with two engineers signing in
[[+ step=4]]
and out in turn, and check that no job or photograph lands against the wrong name.

[[PH photo | id=S17 | text="DEMO Health Estates (fictional): P1 response compliance 96% → 71% in one building." | brief="Scenario card: 'DEMO Health Estates (fictional): P1 response compliance 96% → 71% in one building.' Timeline: 'Tap: arrived 10:05 (offline)' → 'Synced: 10:38'. Red label: 'Stored arrival = 10:38'." | items="DEMO Health Estates (fictional): P1 response compliance 96% → 71% in one building.; Tap: arrived 10:05 (offline); Synced: 10:38; Stored arrival = 10:38" | tag="Synthetic example" | photo="Full-bleed: clipboard with a blank inspection checklist on a plant-room surface" | kw="clipboard inspection checklist; building inspection" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 108% or gentle pan; caption slides in lower left" | est="3:23.1-3:48.3 (25 s)"]]

**NARRATION:** Here's the trap most teams miss.
[[+ step=2 | text="Tap: arrived 10:05 (offline)"]]
In a synthetic hospital, response compliance in one building fell from ninety-six to seventy-one per cent,
[[+ step=3 | text="Synced: 10:38"]]
with no complaints from the wards.
The plant rooms were in a basement with no signal.
[[+ step=4 | text="Stored arrival = 10:38"]]
Engineers tapped "arrived" offline, and the configuration stored the time the record synced,
[[+ step=5]]
half an hour later, back on the ground floor.

[[T15 challenger | id=S18 | text="So the engineers were on time, and the report said they weren't?" | who=[SPANISH CHALLENGER] | voice="Gemini Leda (provisional)" | motion="challenger avatar chip slides in with speech bubble; kinetic question text; music dips" | est="3:48.3-3:53.7 (5 s)"]]

**[SPANISH CHALLENGER]:** So the engineers were on time, and the report said they weren't?

[[T02 presenter | id=S19 | text="Exactly." | slot=[ADA ON SCREEN] | layout=full frame | keywords="Always check which timestamp is stored...; That one setting can move an..." | motion="presenter clip; gentle push-in; keyword stack builds on the right half" | est="3:53.7-4:06.1 (12 s)"]]

**ADA:** Exactly.
Always check which timestamp is stored for an offline tap: the tap, or the sync.
[[+ step=2]]
That one setting can move an S L A figure by twenty-five points.

---

## 5. Measure sync, not anecdotes

[[CW chapter_wipe | id=S20 | text="Chapter 5 - Measure sync, not anecdotes" | chapter=5 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="4:06.1-4:06.7 (1 s)"]]

[[T13 checklist | id=S21 | text="Median 36.5 s" | brief="Twenty sorted delays in seconds appear as dots on a line: 12 to 910. Labels: 'Median 36.5 s', '90th percentile 140 s', 'Max 910 s', and a struck-through 'Average 105.3 s'." | items="Median 36.5 s; 90th percentile 140 s; Max 910 s; Average 105.3 s" | motion="items appear one by one; tick draws on as each is spoken; progress ring fills" | hold=1.5 | est="4:06.7-4:28.4 (22 s)"]]

**NARRATION:** "Jobs arrive late" is an anecdote.
Measure it.
[[+ step=2 | text="90th percentile 140 s"]]
Take twenty urgent jobs: the time each was assigned, and the time the device received it.
[[+ step=3 | text="Max 910 s"]]
The median is thirty-six and a half seconds.
Healthy.
The ninetieth percentile is a hundred and forty seconds.
[[+ step=4 | text="Average 105.3 s"]]
And the slowest took fifteen minutes.

[[T09 chart | id=S22 | text="Twenty urgent jobs: assigned to received" | brief="Upgraded v3.1 (built from the script facts): dot-strip chart of the twenty synthetic urgent jobs from the previous scene, with the four statistics spoken in the script marked on the axis" | chart="horizontal dot strip, seconds from assigned to received, log-style axis 0 to 900 s" | marks="median 36.5 s (area colour, labelled 'report this'); 90th percentile 140 s (area colour, labelled 'report this'); average 105 s (grey dashed line, labelled 'describes nobody'); slowest 15 min (red dot, labelled 'investigate the tail')" | highlight="on 'The average' the grey line draws then fades; on 'investigate the tail' the two right-most dots pulse" | illustrative="Synthetic sample of twenty jobs" | hold=1.5 | motion="dots drop onto the strip; median and 90th percentile markers slide in; average line draws then fades; tail dots pulse" | upgraded_v3.1=yes | est="4:28.4-4:39.0 (11 s)"]]

**NARRATION:** The average, a hundred and five seconds, describes nobody's experience.
[[+ step=2]]
Report the median and the ninetieth percentile, and investigate the tail.
[[PH photo | id=X01 | text="Measure sync, not anecdotes" | photo="Full-bleed: maintenance technician using a tablet beside plant equipment, face not shown" | kw="engineer with tablet; maintenance technician tablet" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 108% or gentle pan; caption slides in lower left" | est="4:39.0-4:44.8 (6 s)"]]
In this sample, both slow jobs went to engineers working in the same basement.
[[T04 architecture | id=X02 | brief="previous visual returns and continues building" | motion="nodes draw on one by one; connectors animate as flowing dashed lines; active node glows as narration names it" | hold=1.5 | est="4:44.8-5:01.6 (17 s)"]]
For an emergency with a two-hour response target, fifteen minutes is a real share of the budget.
[[+ step=5]]
Repeat the measurement every month, and after every release, so you can show whether things are getting better rather than
[[KT kinetic | id=X13 | text="Argue about it" | sfx=tick | motion="words punch in and stack; area-colour underline sweep" | hold=0.4 | est="5:01.6-5:03.3 (2 s)"]]
argue about it.

---

## 6. The field budget

[[CW chapter_wipe | id=S23 | text="Chapter 6 - The field budget" | chapter=6 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="5:03.3-5:03.9 (1 s)"]]

[[T07 comparison | id=S24 | text="Show (read-only)" | brief="Three columns: 'Show (read-only)', 'Ask (input)', 'Hide on mobile'. The 'Ask' column has six items: arrival, asset confirmed, cause code, completion code, short notes, follow-on yes or no." | items="Show (read-only); Ask (input); Hide on mobile; Ask" | motion="columns slide in; rows reveal as named; winning cells highlight in area colour" | hold=1.5 | est="5:03.9-5:30.2 (26 s)"]]

**NARRATION:** Every field on a phone screen costs attention.
[[+ step=2 | text="Ask (input)"]]
We use a field budget: the number of inputs an engineer must touch on a routine job.
[[+ step=3 | text="Hide on mobile"]]
Show the priority, the location, access and safety notes, and the asset's last three jobs.
[[+ step=4 | text="Ask"]]
Ask for six things: arrival, asset confirmed, cause, completion code, a short note, and whether a follow-on is needed.
[[KT kinetic | id=X12 | text="The field budget" | sfx=tick | motion="words punch in and stack; area-colour underline sweep" | est="5:30.2-5:33.5 (3 s)"]]
Hide cost centres and anything only finance uses.

[[T08 metric | id=S25 | text="2 minutes" | brief="Counter for the figure spoken in the narration: '2 minutes' (Our test: can an engineer complete a routine job with one hand, wearing gloves, in under two minutes of screen...)" | keywords="If your configuration asks for fifteen...; Anything the helpdesk or the system..." | illustrative=true | motion="big counter ticks up over 1.0 s with ease-out; label slides in; mini bar grows" | est="5:33.5-5:38.9 (5 s)"]]

**NARRATION:** Our test: can an engineer complete a routine job with one hand,
[[PH photo | id=X03 | text="The field budget" | photo="Full-bleed: empty hospital corridor, soft light, no people, no signage" | kw="empty hospital corridor; hospital plant room" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 108% or gentle pan; caption slides in lower left" | est="5:38.9-5:42.6 (4 s)"]]
wearing gloves, in under two minutes of screen time?
[[T08 metric | id=X04 | brief="previous visual returns and continues building" | motion="big counter ticks up over 1.0 s with ease-out; label slides in; mini bar grows" | est="5:42.6-6:00.8 (18 s)"]]
If your configuration asks for fifteen inputs, expect nine of them to be filled with defaults.
[[+ step=4]]
Anything the helpdesk or the system already knows, such as cost codes
[[+ step=5]]
or contract references, should be derived, not asked for again on a roof in the rain.

---

## 7. Real time or fiction

[[CW chapter_wipe | id=S26 | text="Chapter 7 - Real time or fiction" | chapter=7 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="6:00.8-6:01.4 (1 s)"]]

[[T04 architecture | id=S27 | text="Batch" | brief="One engineer's day: J-501 and J-502 recorded at 08:42 and 10:05; then J-503 to J-505, six events between 16:51 and 16:55, highlighted amber: 'Batch'." | items="Batch" | pip=Ada | motion="nodes draw on one by one; connectors animate as flowing dashed lines; active node glows as narration names it" | hold=1.5 | est="6:01.4-6:23.2 (22 s)"]]

**NARRATION:** S L A reports assume arrival and completion are recorded when they happen.
You can check.
[[+ step=2]]
Look for batches: three or more arrival or completion events by the same engineer within five minutes.
[[+ step=3]]
Here, six events in four minutes, just before five o'clock.
Those response times are unknowable.

[[T08 metric | id=S28 | text="Real-time status rate = 1,640 ÷ 2,000 = 82%" | brief="Calculation: 'Real-time status rate = 1,640 ÷ 2,000 = 82%'." | items="Real-time status rate = 1,640 ÷ 2,000 = 82%" | illustrative=true | motion="big counter ticks up over 1.0 s with ease-out; label slides in; mini bar grows" | est="6:23.2-6:31.0 (8 s)"]]

**NARRATION:** For a team, the real-time status rate is the share of events that aren't part of a batch.
[[KT kinetic | id=X10 | text="Real time or fiction" | sfx=tick | motion="words punch in and stack; area-colour underline sweep" | est="6:31.0-6:35.6 (5 s)"]]
Sixteen hundred and forty out of two thousand: eighty-two per cent.
[[T08 metric | id=X11 | brief="previous visual returns and continues building" | motion="big counter ticks up over 1.0 s with ease-out; label slides in; mini bar grows" | est="6:35.6-6:41.4 (6 s)"]]
It's a better early warning for reporting quality than S L A compliance itself.

[[T02 presenter | id=S29 | text="And when the rate is low..." | slot=[ADA ON SCREEN] | layout=full frame | staging="Ada seated at the meeting table." | keywords="In one fictional team the rate...; The cause wasn't attitude.; The job screen asked for seventeen..." | motion="presenter clip; gentle push-in; keyword stack builds on the right half" | est="6:41.4-6:59.1 (18 s)"]]

**ADA:** And when the rate is low, ask why before you mandate anything.
[[+ step=2]]
In one fictional team the rate was fifty-four per cent.
The cause wasn't attitude.
[[+ step=3]]
The job screen asked for seventeen inputs, including three cost codes nobody in the field knew.

[[PH photo | id=S30 | text="Real time or fiction" | photo="Full-bleed: university campus buildings at dusk, no signage" | kw="university campus buildings; empty lecture hall" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 108% or gentle pan; caption slides in lower left" | est="6:59.1-7:10.3 (11 s)"]]

**NARRATION:** Cutting the screen to six inputs took the rate to eighty-five per cent in two months.
[[+ step=2]]
Batching is a design signal, not only a discipline problem.

---

## 8. Readings, evidence, verification

[[CW chapter_wipe | id=S31 | text="Chapter 8 - Readings, evidence, verification" | chapter=8 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="7:10.3-7:10.9 (1 s)"]]

[[T07 comparison | id=S32 | text="Illustrative; follow current HSE guidance and your written scheme." | brief="Validation table: hot outlet after 1 minute, valid 20 to 80 °C, prompt below 50 °C; cold outlet after 2 minutes, valid 2 to 35 °C, prompt at 20 °C or above. Footnote: 'Illustrative; follow current HSE guidance and your written scheme.'" | items="Illustrative; follow current HSE guidance and your written scheme." | motion="columns slide in; rows reveal as named; winning cells highlight in area colour" | hold=1.5 | est="7:10.9-7:35.5 (25 s)"]]

**NARRATION:** Capture readings as numbers, and check them as they're entered.
[[+ step=2]]
A valid range catches typing errors: five point two instead of fifty-two.
An action threshold catches real problems.
[[+ step=3]]
H S E guidance on hot and cold water systems describes hot water reaching at least fifty degrees within a
[[+ step=4]]
minute, and cold below twenty within two.
[[KT kinetic | id=X09 | text="Readings, evidence, verification" | sfx=tick | motion="words punch in and stack; area-colour underline sweep" | est="7:35.5-7:40.9 (5 s)"]]
Below the threshold, the form prompts for a remedial, linked to the reading.

[[T04 architecture | id=S33 | text="Photos live in the job" | brief="Upgraded v3.1 (built from the script facts): evidence flow from the engineer's device into the job record, with the forbidden path to a personal camera roll struck through" | nodes="Engineer's device camera; Mobile job (in-app capture); Job record: photo attached, linked to task and asset; MRI Evolution history; Personal camera roll; Messaging group" | edges="Engineer's device camera -> Mobile job (in-app capture) -> Job record: photo attached, linked to task and asset -> MRI Evolution history; Engineer's device camera -x Personal camera roll; Personal camera roll -x Messaging group" | highlight="'-x' connectors draw red and are struck through on 'never in a personal camera roll'; Job record node glows on 'inside the job record'" | motion="nodes draw on one by one; connectors animate as flowing dashed lines; active node glows as narration names it" | upgraded_v3.1=yes | est="7:40.9-7:46.3 (5 s)"]]

**NARRATION:** Photographs belong inside the job record, never in a personal camera roll.
[[PH photo | id=X05 | text="Readings, evidence, verification" | photo="Full-bleed: university campus buildings at dusk, no signage" | kw="university campus buildings; empty lecture hall" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 108% or gentle pan; caption slides in lower left" | est="7:46.3-7:52.9 (7 s)"]]
In one fictional residential team, defect photos from student rooms ended up in a messaging group.
[[T04 architecture | id=X06 | brief="previous visual returns and continues building" | motion="nodes draw on one by one; connectors animate as flowing dashed lines; active node glows as narration names it" | est="7:52.9-7:55.8 (3 s)"]]
Evidence capture is also personal data handling.

[[T15 challenger | id=S34 | text="And asset verification? Is it worth the engineer's time?" | who=[FRENCH CHALLENGER] | voice="Gemini Puck (provisional)" | motion="challenger avatar chip slides in with speech bubble; kinetic question text; music dips" | est="7:55.8-7:59.9 (4 s)"]]

**[FRENCH CHALLENGER]:** And asset verification?
Is it worth the engineer's time?

[[T03 pip | id=S35 | text="Ten to twenty seconds per PP..." | main="answer keywords build beside the presenter" | keywords="In a synthetic estate of four...; That keeps the clean-up from episode...; Just make 'not found' an acceptable..." | pip=Ada | motion="presenter PiP slides in lower right (22 to 28% width, head never cropped); main visual keeps building" | est="7:59.9-8:25.6 (26 s)"]]

**NARRATION:** Ten to twenty seconds per P P M visit.
[[+ step=2]]
In a synthetic estate of four thousand nine hundred and fifty assets,
[[+ step=3]]
visits cover almost three quarters of the register every year.
That keeps the clean-up from the university case study from decaying.
[[+ step=4]]
Just make "not found" an acceptable answer, and send discrepancies to the register owner, not back to the engineer.

---

## 9. What the app isn't for, and the checklist

[[CW chapter_wipe | id=S36 | text="Chapter 9 - What the app isn't for, and the checklist" | chapter=9 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="8:25.6-8:26.2 (1 s)"]]

[[T13 checklist | id=S37 | text="What's on my list this week?" | brief="Five questions: 'What's on my list this week?', 'What's overdue?', 'Which statutory tasks are due at my sites?', 'How am I doing?', 'Which assets keep failing?'" | items="What's on my list this week?; What's overdue?; Which statutory tasks are due at my sites?; How am I doing?; Which assets keep failing?" | motion="items appear one by one; tick draws on as each is spoken; progress ring fills" | hold=1.5 | est="8:26.2-8:38.8 (13 s)"]]

**NARRATION:** Engineers and supervisors ask questions across many jobs.
[[+ step=2 | text="What's overdue?"]]
An app built for doing one job at a time isn't always the best place to answer them.
[[T14 timeline | id=X14 | text="Answer questions across many jobs" | brief="Upgraded v3.1 (built from the script facts): ordered process for questions that span many jobs: the supplier's own tools first, a read-only report second" | milestones="1 Evaluate MRI Evolution dashboards; 2 Evaluate the MRI Evolution assistant; 3 Gap remains? decision diamond; 4 Read-only Microsoft Power BI view, alongside the app" | highlight="milestones 1 and 2 pop together on 'dashboards and assistant first'; milestone 4 draws with a 'read-only' lock badge on 'a read-only Microsoft Power B I view'" | motion="line draws (linear); milestones pop as named; now marker slides" | upgraded_v3.1=yes | est="8:38.8-8:47.9 (9 s)"]]
Evaluate M R I's own dashboards and assistant first.
[[+ step=4 | text="How am I doing?"]]
Where they don't fit, a read-only Microsoft Power B I view can help,
[[PH photo | id=X07 | text="What the app isn't for, and the checklist" | photo="Full-bleed: high-rise residential block exterior, looking up, no signage" | kw="high-rise residential building exterior; apartment tower" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 108% or gentle pan; caption slides in lower left" | est="8:47.9-8:53.7 (6 s)"]]
alongside the app, never instead of it.
That's the next video in this series.

[[T02 presenter | id=S38 | text="Let's bring it together." | slot=[ADA ON SCREEN] | layout=full frame | staging="Ada standing by the board, which now shows the checklist title." | keywords="Here's what we'd want in place..." | motion="presenter clip; gentle push-in; keyword stack builds on the right half" | est="8:53.7-9:01.2 (7 s)"]]

**ADA:** Let's bring it together.
Here's what we'd want in place before anyone asks for a new dashboard.

[[T13 checklist | id=S39 | text="Checklist" | brief="Checklist ticks one by one; chapter bar shows 'Checklist'." | items="Checklist" | motion="items appear one by one; tick draws on as each is spoken; progress ring fills" | est="9:01.2-9:19.4 (18 s)"]]

**NARRATION:** Devices managed.
Connectivity tested where the work is.
Offline arrival stores the tap time.
[[+ step=2]]
Sync measured as median and ninetieth percentile.
Field budget of about six inputs.
[[+ step=3]]
Readings as data, with ranges and thresholds.
Real-time status rate reported monthly.
Photographs in the job.
[[KT kinetic | id=X08 | text="What the app isn't for, and" | sfx=tick | motion="words punch in and stack; area-colour underline sweep" | est="9:19.4-9:24.7 (5 s)"]]
A champion in every team, and a monthly note of what was fixed.

[[T15 challenger | id=S40 | text="If I could only measure one thing?" | who=[SPANISH CHALLENGER] | voice="Gemini Leda (provisional)" | motion="challenger avatar chip slides in with speech bubble; kinetic question text; music dips" | est="9:24.7-9:28.0 (3 s)"]]

**[SPANISH CHALLENGER]:** If I could only measure one thing?

[[T02 presenter | id=S41 | text="The real-time status rate." | slot=[ADA ON SCREEN] | layout=full frame | keywords="Every other number depends on it." | motion="presenter clip; gentle push-in; keyword stack builds on the right half" | est="9:28.0-9:32.6 (5 s)"]]

**ADA:** The real-time status rate.
Every other number depends on it.

---

## 10. Close and end card

[[CW chapter_wipe | id=S42 | text="Close" | chapter=10 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="9:32.6-9:33.2 (1 s)"]]

[[T13 checklist | id=S43 | text="Test where the work is" | brief="Summary slide with three takeaways: 'Test where the work is', 'Budget every field', 'Measure real time'." | items="Test where the work is; Budget every field; Measure real time" | motion="items appear one by one; tick draws on as each is spoken; progress ring fills" | hold=1.5 | est="9:33.2-9:57.8 (25 s)"]]

**NARRATION:** Test where the work is.
Budget every field.
Measure real time, not just compliance.
[[+ step=2 | text="Budget every field"]]
The full article, with the test plan, the sync calculation,
[[+ step=3 | text="Measure real time"]]
the validation rules and a monthly mobile scorecard, is on the Sky Tecks website.
[[+ step=4]]
Next in the series: a Microsoft Power B I technician dashboard for M R I Evolution users.

[[EC end_card | id=S44 | text="Flavio Negri, Director and Chief Architect, SCAITECHS LTD" | brief="End card: 'Flavio Negri, Director and Chief Architect, SCAITECHS LTD', info@scaitechs.com, UK landline, pointers to the next video (A Microsoft Power BI Technician Dashboard for MRI Evolution Users) and the full article on the website. Disclaimer: 'Indicative information only. All organisations and figures are synthetic. Review figures were correct when checked. Validate with MRI Software documentation, your licensed release notes and your own testing. SCAITECHS LTD accepts no responsibility for errors or for decisions based on this content. MRI Evolution is a product of MRI Software; SCAITECHS LTD is independent.' AI presenter notice: 'Ada is an AI-generated presenter. The voice is synthetic.'" | disclaimer="General information only, not professional advice. Examples are synthetic. SCAITECHS LTD accepts no responsibility for errors, calculations, information or advice. SCAITECHS LTD is not affiliated with MRI Software." | ai_notice="Ada is an AI-generated presenter. The voice is synthetic." | beats=1.5;3.0;4.5 | motion="end card elements slide in staggered; disclaimer and AI-presenter label" | est="9:57.8-10:09.4 (12 s)"]]

**NARRATION:** Thanks for watching.
The presenter and voice in this video are AI-generated.
[[+ step=2]]
Examples are synthetic; always validate with M R I Software's documentation and your own testing.



## Self-check against Visual Standard v3 (generated by j09_validate.py)

| # | Rule (Visual Standard v3, long format) | Required | This file | Result |
|---|---|---|---|---|
| 1 | Narration identical to source (turns, order, words) | 0 differences | 32/32 turns, 0 differences | PASS |
| 2 | Speaker labels use presenter / [FRENCH or SPANISH CHALLENGER] | 0 | 0 legacy labels | PASS |
| 3 | Runtime (long 10 to 14.5 min) | 10:00 to 14:30 | 10:09.4 | PASS |
| 4 | Max seconds with no visual change | <= 12 s | 9.8 s (at 1:02.6) | PASS |
| 5 | Max static seconds in first 30 s | <= 4 s | 4.0 s | PASS |
| 6 | Hook: first visual + spoken line within 5 s | T01 at 0 s, speech < 5 s | T01 at 0.0 s; speech at 0.0 s | PASS |
| 7 | Title slide within 5 to 8 s of start, max 4 s | start <= 8 s, <= 4 s | 0:02.9 1.8 s | PASS |
| 8 | Animated diagrams that build (T04, T05, T10) | >= 4 | 4 | PASS |
| 9 | Animated charts or counters (T08, T09) | >= 3 | 5 | PASS |
| 10 | Photos or B-roll (licence-safe) | >= 6 | 11 | PASS |
| 11 | Code / SQL highlight panels (T12) | >= 2 (technical topics) | 0 (N/A: non-code topic, source has no code/SQL on screen; none invented) | PASS |
| 12 | Comparison tables or matrices (T06, T07) | >= 2 | 3 | PASS |
| 13 | Timeline or process animations (T14) | >= 1 | 1 | PASS |
| 14 | Kinetic typography key points (KT) | >= 6 | 6 | PASS |
| 15 | Picture-in-picture presenter moments | >= 3 | 3 | PASS |
| 16 | Challenger question cards (T15) | >= 2 | 4 | PASS |
| 17 | Distinct layout templates (T01-T15) | >= 8 | 10 (T01, T02, T03, T04, T07, T08, T09, T13, T14, T15) | PASS |
| 18 | Same template twice in a row (chapter wipes ignored) | 0 | 0 | PASS |
| 19 | Largest template share of runtime | < 25% | T13 23.0% | PASS |
| 20 | Visual changes per minute (worst minute) | >= 6 | 10 (average 12) | PASS |
| 21 | Max gap between pattern interrupts | <= 75 s | 37 s | PASS |
| 22 | Every scene on screen at least 1.5 s (no zero-length scenes) | 0 | 0 short | PASS |
| 23 | Kinetic typography scenes max 6 s | 0 | 0 over | PASS |
| 24 | Kinetic typography max 6 words on screen | 0 | 0 over | PASS |
| 25 | Full-bleed photo / B-roll per chapter (close excluded) | every content chapter | 9/9 chapters | PASS |
| 26 | Lint: product names in full, DB names in capitals | clean | clean | PASS |
| 27 | Lint: no retired names or unapproved challenger names | none | none | PASS |

Overall: **PASS** (27/27). Estimated runtime 10:06.7 (145 words a minute plus reading holds; the factory's word timestamps replace these estimates). Scenes: 58. Template share of runtime: T13 23.1%, PH 20.0%, T07 13.2%, T02 11.9%, T04 7.7%, T08 6.1%, KT 4.2%, T03 4.1%, T15 2.8%, EC 1.9%, T09 1.7%, T14 1.5%, CW 1.0%, T01 0.5%, TS 0.3%.

### Open points for this file
- Ada slide-narration voice: open decision (Flavio). Ada on camera = HeyGen Antonia, never cloned.
- Challenger names not approved: [FRENCH CHALLENGER] / [SPANISH CHALLENGER], provisional voices Gemini Puck / Leda.
- v3.1 upgrade: 3 of 3 former "Derived from narration" scenes now carry concrete visuals (upgraded_v3.1=yes). Gemini visual-check requests queued earlier were built on v3.0: re-queue for v3.1. The Gemini visual rubric and the Claude frame check still apply before render.
