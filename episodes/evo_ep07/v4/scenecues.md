---
title: EVO_Ep07 scene cues v4.0 (Visual Standard v3, new engine) — Mobile Working With MRI Evo GO: The Field Basics
presenter: Ada (AI-generated presenter)
series: MRI Evolution Deep Dives
next: "A Power BI Technician Dashboard for MRI Evolution"
format: cue grammar of MAS92_Ep00_SceneCues_v3.1.md; "#### Part n" lines mark narration parts and are skipped by the parser.
clearance: public; all organisations and figures synthetic
---

# Mobile Working With MRI Evo GO: The Field Basics

**Series:** MRI Evolution Deep Dives. **Presenter:** Ada (AI-generated, labelled). **Challenger:** placeholder "Challenger".
**Product name:** the app's public store name is "MRI Evo GO" (developer listed as FSI (FM Solutions) Ltd). Never "MRI Evolution Go".
**Episode identity:** opening = an upload progress bar crawling at lunchtime while a red P1 card waits behind it; hero diagram = a phone timeline (tap offline → signal → sync) with two clocks; signature visual = a sync-latency histogram with median and P90 markers. Accent: signal cyan #18A0C8 on navy. Phone mock-ups are drawn wireframes, labelled "Illustrative mock-up", never copies of the real app screens.

**Visual families (addendum 22 Dec 01:40):** every scene carries family=drawn | photo | slide (chapter wipes and the end card are family=transition). Never more than two scenes in a row from one family; at least 8 photo/B-roll and 6 slide scenes. Photo scenes carry a stock search query (kw=, Pexels/Pixabay/Unsplash, no faces, no logos) and a fallback drawn illustration (fallback=). Slide scenes are version-1-style multi-box slides, animated (slide_style=). Kinetic scenes tagged photo use the kt_plate layout (words over the photo); PiP scenes tagged photo put the presenter card over the photo backdrop — the engine may need a small change to honour family on those kinds (see report).

## 0. Cold open

#### Part 1
[[T01 hook_burst | id=S01 | text="12:40 · Uploading 252 MB" | broll="Engineer's van cab at lunchtime, phone in a dashboard mount, screen blurred, rain on the windscreen" | kw="van cab phone mount rain; work van lunch break phone" | src="Pexels or Pixabay video" | motion="push-in on the phone; an upload bar creeps from 12% to 14%; a red P1 card slides in behind it at 2.4 s" | beats=0.8;1.6;2.4;3.2 | sfx=whoosh | fallback="drawn line-art illustration of: 12:40 · Uploading 252 MB" | family=photo]]
**ADA:** Twenty to one. A morning's photos are uploading from a van: two hundred and fifty-two megabytes.
[[T05 migration_path | id=S02 | text="One queue, one phone" | steps="84 photos uploading; P1 job waiting; Engineer unaware" | motion="lanes: a long upload block crawls along the lane; the red P1 card waits behind it with a timer" | beats=1.0;2.5;3.5 | slide_style="version-1 multi-box slide, animated: boxes enter one by one, highlight moves to the item being spoken, boxes slide or scale" | family=slide]]
Behind them in the queue, an emergency job is waiting to reach the same phone.
[[TS title_slide | id=S03 | text="Mobile Working With MRI Evo GO: The Field Basics" | series="MRI Evolution Deep Dives" | subtitle="Every number in this series starts with a tap" | motion="title assembles inside a phone outline" | family=drawn]]
I'm Ada, an AI-generated presenter.
[[T02 presenter | id=S04 | slot=[ADA ON SCREEN] | lower_third="Ada · AI-generated presenter · SCAITECHS Academy" | text="A data design problem, not a gadget problem" | motion="presenter card left; timestamps stream out of a phone icon" | beats=1.5;3.0 | kw="engineer smartphone plant room" | src="Pexels, Pixabay or Unsplash (no faces, no logos)" | layout_hint="presenter PiP over the photo backdrop, Ken Burns 100 to 106%" | fallback="drawn line-art illustration of: A data design problem, not a gadget problem" | family=photo]]
Response times, fix times, compliance percentages: in the end, each one is a moment when somebody pressed a button on a phone in a plant room or a car park. That makes the mobile set-up a question of data quality before it's a question of gadgets. Today: the field basics that decide whether those taps can be trusted.

## 0B. The route

[[T14 timeline | id=S05 | text="Today's route" | steps="What the app is; Offline and the two clocks; Photos and bandwidth; Measure sync; The field budget; Real time or fiction; Evidence" | motion="line draws along a signal-strength strip; seven milestones pop" | beats=1.0;2.5;4.0;5.5;7.0;8.5;10.0 | family=drawn]]
**ADA:** Here's what we'll test. What the app actually is, today. Offline working and the two clocks. Photos and bandwidth. Measuring sync properly. The field budget. A test for real-time status. And readings and evidence that stand up to an audit. Along the way, a hospital building whose response figures fell twenty-five points in a month, while nobody worked any slower.

## 1. What the app is

[[CW chapter_wipe | id=S06 | chapter=1 | text="What the app is" | hold=0.6 | sfx=whoosh | family=transition]]
[[PH photo | id=S07 | text="MRI Evo GO" | photo="Full-bleed: engineer's gloved hand holding a phone beside a plant room control panel, screen not readable" | kw="engineer gloves phone control panel; technician smartphone plant room" | src="Pexels or Pixabay" | motion="Ken Burns 100 to 107%" | beats=3.5;7.0 | fallback="drawn line-art illustration of: MRI Evo GO" | family=photo]]
**ADA:** First, the name. In the app stores it's MRI Evo GO, and the listing still names the original developer, F S I.
[[T06 matrix | id=S08 | text="Recent app releases (Apple App Store listing)" | cols="Version; When; What changed" | rows="6.1.2; Aug 2025; background sync improved, inactivity logouts fixed; 6.2.0; Feb 2026; Face ID / Touch ID login, attachments in SurveyJS surveys; 6.3.0; Apr 2026; login improved, annotated photo quality improved" | motion="rows slide in; version chips light" | beats=2.0;4.0;6.0 | slide_style="version-1 multi-box slide, animated: boxes enter one by one, highlight moves to the item being spoken, boxes slide or scale" | family=slide]]
The store history shows steady change. Version six point two, in February twenty twenty-six, added Face ID and Touch ID login and attachments in survey forms. Version six point three, in April, improved login and the quality of annotated photos. It needs iOS thirteen or later, and MRI's service listing describes native apps for both Apple and Android. Behind it sits the hub MRI calls its digital workforce: the configuration that decides which job types, forms and fields reach which users.
[[T04 architecture | id=S09 | text="A family of apps, not one screen" | motion="hub with six tiles snapping in one by one: Task Manager, Audit, Asset Manager, Cleaning, Ad hoc tasks, Supervisor; QR scan icon on Asset Manager" | beats=1.5;3.0;4.5;6.0;7.5 | family=drawn]]
MRI's own page describes a family of mobile apps rather than one screen: task management, audits, asset management, cleaning, ad hoc tasks, and a supervisor view that can accept, reject and reassign work. Plus QR and barcode scanning, and risk assessments. The supervisor view matters more than it sounds: if a supervisor can pull a job back from one phone and push it to another in the field, the helpdesk stops being the bottleneck for every change of plan.
[[KT kinetic | id=S10 | text="Not the desktop, smaller." | motion="desktop window shrinks, then is replaced by a single focused task card" | sfx=tick | kw="phone photo upload signal" | src="Pexels, Pixabay or Unsplash (no faces, no logos)" | layout_hint="kt_plate: words over the photo, Ken Burns 100 to 106%" | fallback="drawn line-art illustration of: Not the desktop, smaller." | family=photo]]
The design principle follows: decide which tasks belong on a phone.
[[T07 comparison | id=S10c | text="Not built to copy the desktop" | cols="Desktop form; Phone task" | rows="About forty fields / six inputs; Every option / only what is recorded on site" | motion="split screen; the desktop side fades field by field while the phone side stays crisp" | beats=2.0;4.0 | slide_style="version-1 multi-box slide, animated: boxes enter one by one, highlight moves to the item being spoken, boxes slide or scale" | family=slide]]
MRI's older public listing said the same thing plainly: the apps aren't meant to copy the desktop.
[[T03 pip | id=S11 | pip=Ada | text="Start from what the engineer must record" | main="a phone wireframe with only six inputs; a desktop form with forty fields fades behind it" | motion="Ada PiP lower right" | beats=2.5;5.0 | family=drawn]]
Then design them for a phone, starting from what the engineer must record on site, not from the desktop form. Confirm with MRI which app version your Evolution release supports before you plan any device roll-out.
[[PH photo | id=S11b | text="Managed devices, not personal ones" | photo="Full-bleed: row of identical work phones charging in a rack on a depot shelf, screens dark" | kw="phones charging rack office; work smartphones charging station" | src="Pexels or Unsplash" | motion="Ken Burns 100 to 106%" | beats=3.5;7.0;10.5;14.0;17.5 | fallback="drawn line-art illustration of: Managed devices, not personal ones" | family=photo]]
And decide how devices are managed before the first one is handed out. Company phones or personal ones, who installs updates, who can wipe a lost device, and which version everyone runs. Two engineers on different app versions will see different screens, and they'll report different bugs.

## 2. Offline, and the two clocks

[[CW chapter_wipe | id=S12 | chapter=2 | text="Offline, and the two clocks" | hold=0.6 | sfx=whoosh | family=transition]]
[[PH broll | id=S13 | text="Basements, roofs, lift motor rooms" | broll="Full-bleed: descending concrete stairwell into a basement plant area, emergency lighting, no people" | kw="basement stairwell plant room; concrete stairs basement" | src="Pexels or Pixabay video" | motion="slow descent dolly" | beats=3.5;7.0;10.5;14.0 | fallback="drawn line-art illustration of: Basements, roofs, lift motor rooms" | family=photo]]
**ADA:** Test where the work is. The places that matter are under the ground, on the roof, behind the lift doors and at the far end of the estate. The project office, with perfect wifi, tells you nothing.
[[T10 timeline | id=S14 | text="Tap time vs sync time" | steps="09:02 tap 'arrived' (offline); 09:47 walk to signal; 09:47 sync; Which time lands?" | motion="phone timeline; two clocks above it, 'tap' and 'sync'; a question mark between them" | beats=2.0;4.0;6.0 | family=drawn]]
MRI's material describes offline working with the date and time stamped on the device and sent when the signal returns. Prove it. Complete a planned task offline with six readings and two photos, tap arrival at two minutes past nine, then walk to signal at quarter to ten. Which time lands in the job: the tap, or the sync? Repeat it with the phone switched off and on halfway, and with the battery saver on, because both happen in real life.
[[T09 chart | id=S15 | text="One building: 96% → 71% (synthetic)" | motion="monthly response compliance line drops from 96% to 71% for one building only; a basement icon appears under the drop" | beats=2.0;4.0 | tag="Synthetic example" | slide_style="version-1 multi-box slide, animated: boxes enter one by one, highlight moves to the item being spoken, boxes slide or scale" | family=slide]]
Here's why it matters. A synthetic hospital saw one building's response performance collapse from ninety-six per cent to seventy-one in a month, while the wards reported no change at all. That building's plant was all underground, with no coverage. The phones were recording the moment they reconnected, not the moment the engineer pressed arrived.
[[T11 pitfall | id=S16 | text="Pitfall: the sync time recorded as arrival" | fix="Fix: test offline; confirm the tap time is stored" | motion="sync clock stamp shakes on the arrival field; flips to the tap clock" | beats=3.0;6.0 | family=drawn]]
One configuration check fixed it. Nothing about the engineers' work changed; only the clock that was written down. The building went back to ninety-five per cent the next month.
[[T15 challenger | id=S17 | who=CHALLENGER | text="What about shared night-shift tablets?" | motion="card slides in from the right; music dips" | slide_style="version-1 multi-box slide, animated: boxes enter one by one, highlight moves to the item being spoken, boxes slide or scale" | family=slide]]
**CHALLENGER:** And the shared tablet on the night shift?
[[T03 pip | id=S18 | pip=Ada | text="Two engineers, one device, zero mix-ups" | main="tablet passes between two user icons; each job and photo keeps its owner's badge" | motion="Ada PiP lower left" | beats=2.5;5.0 | family=drawn]]
**ADA:** Test it with two engineers signing in and out in turn, offline and online. No job and no photo may land against the wrong name. And signing out should clear the previous user's cached photos and readings from the device, so nothing travels to the next person's jobs. Biometric login on recent versions helps, but only if each person has their own sign-in.

## 3. Photos and bandwidth

#### Part 2
[[CW chapter_wipe | id=S19 | chapter=3 | text="Photos and bandwidth" | hold=0.6 | sfx=whoosh | family=transition]]
[[T08 metric | id=S20 | text="84 photos × 3 MB = 252 MB" | motion="photo thumbnails stack into a 252 MB block" | beats=2.0;4.0 | tag="Synthetic example" | slide_style="version-1 multi-box slide, animated: boxes enter one by one, highlight moves to the item being spoken, boxes slide or scale" | family=slide]]
**ADA:** Back to the van. Eighty-four photos from a morning of inspections, at around three megabytes each. Two hundred and fifty-two megabytes.
[[T09 chart | id=S21 | text="Upload time at 2 Mbit/s" | motion="two bars: full size 1,008 s (about 17 min); compressed to 400 KB each 134 s (about 2 min 15)" | beats=2.0;4.0 | tag="Synthetic example" | family=drawn]]
On a weak mobile uplink of two megabits a second, that's about seventeen minutes of uploading. Compress each photo to around four hundred kilobytes, still sharp enough to read a label, and the same batch takes about two and a quarter minutes.
[[PH photo | id=S22 | text="A photo that answers a question" | photo="Full-bleed: close-up of a corroded pipe joint with a gloved finger pointing at it, shallow focus" | kw="corroded pipe joint close up; pipe leak inspection" | src="Pexels or Pixabay" | motion="Ken Burns 100 to 108%" | beats=3.5;7.0;10.5 | fallback="drawn line-art illustration of: A photo that answers a question" | family=photo]]
Then cut the number of photos, not just their size. Ask for a photo only where it answers a question someone will actually ask: the defect, the label, the completed repair. Recent versions improved annotated photos, so one marked-up picture can replace three plain ones.
[[KT kinetic | id=S22b | text="Fewer, smaller, inside the job." | motion="photo stack shrinks and slides into a job card" | sfx=tick | family=drawn]]
Fewer photos, smaller files, always inside the job.
[[T03 pip | id=S22c | pip=Ada | text="Compress on the phone" | main="two arrows: phone-side compression shrinks the upload; server-side compression shrinks nothing in the van" | motion="Ada PiP lower right" | beats=2.5 | family=drawn]]
Check whether compression happens on the phone or on the server, because only compression on the phone saves the upload.
[[T13 checklist | id=S23 | text="Photo rules" | items="Compressed on the device; Taken inside the job, never the camera roll; Only where it answers a question; Annotated where it helps; Personal data kept out" | motion="items tick" | beats=2.0;4.0;6.0;8.0 | slide_style="version-1 multi-box slide, animated: boxes enter one by one, highlight moves to the item being spoken, boxes slide or scale" | family=slide]]
And keep them inside the job, not in someone's personal gallery. A synthetic halls-of-residence team found pictures of students' rooms being shared in a group chat. A photo of a defect in someone's bedroom is personal data, and it needs handling like it.

## 4. Measure sync, not anecdotes

[[CW chapter_wipe | id=S24 | chapter=4 | text="Measure sync, not anecdotes" | hold=0.6 | sfx=whoosh | family=transition]]
[[KT kinetic | id=S25 | text="'Jobs arrive late' is an anecdote." | motion="speech bubble crumples into a stopwatch" | sfx=tick | family=drawn]]
**ADA:** Jobs arrive late is an anecdote. Measure it.
[[T09 chart | id=S26 | text="20 urgent jobs: assigned → received (synthetic)" | motion="histogram of 20 delays; median marker at 36.5 s; P90 marker at 140 s; one outlier at 15 min far right; a faint 'average 105 s' line lands where no bar is" | beats=2.0;4.0;6.0;8.0 | tag="Synthetic example" | slide_style="version-1 multi-box slide, animated: boxes enter one by one, highlight moves to the item being spoken, boxes slide or scale" | family=slide]]
Take twenty urgent jobs. Note two times per job: when the helpdesk assigned it, and when the phone actually had it. Sort the gaps. The one in the middle is about thirty-six seconds, which is fine. Eighteen of the twenty arrive within two and a half minutes. One took a quarter of an hour. Average them and you get a hundred and five seconds, a number that matches no job anyone actually experienced.
[[KT kinetic | id=S26b | text="Middle and tail." | motion="median marker and P90 marker pulse" | sfx=tick | family=drawn]]
Two numbers: the middle, and the tail.
[[T07 comparison | id=S27 | text="Report the middle and the tail" | cols="Report; Ignore" | rows="Median; Average; 90th percentile; Best case; Every job over 5 min, investigated; 'It feels slow'" | motion="two columns; the average card slides to the ignore side" | beats=2.0;4.0 | slide_style="version-1 multi-box slide, animated: boxes enter one by one, highlight moves to the item being spoken, boxes slide or scale" | family=slide]]
So the monthly figure is two numbers: the middle value and the ninetieth percentile, plus a name for every job in the long tail. Here, the two slowest both went to people working in one basement. When the attend target is two hours, losing a quarter of an hour before the engineer even knows is not trivial.
[[PH photo | id=S28 | text="Every month, and after every release" | photo="Full-bleed: phone on a desk beside a laptop showing a blurred line chart, office at dusk" | kw="phone laptop chart desk dusk; analysis laptop phone" | src="Pexels or Unsplash" | motion="Ken Burns 100 to 106%" | beats=3.5;7.0 | fallback="drawn line-art illustration of: Every month, and after every release" | family=photo]]
Repeat the measurement every month, and after every app or Evolution release, because the store history shows that sync behaviour does change between versions. Keep the twenty-job sample method identical each time, so a change in the number means a change in the system, not in the method.
[[T14 timeline | id=SR1 | text="Release rings for a new app version" | steps="Store release; Ring 1: five engineers, one week; Offline, photo and sync tests; Ring 2: half the team; Ring 3: everyone" | motion="line draws; rings expand outward from five phone icons to the whole team" | beats=2.0;4.0;6.0;8.0;10.0 | family=drawn]]
**ADA:** That raises a practical question: who decides when phones update? If store updates install themselves, two hundred phones can change overnight, the night before a compliance week. On managed devices, hold updates back and release them in rings. Five engineers, chosen from the hardest sites, run the new version for a week. They repeat the offline and photo tests, and the twenty-job sync sample runs on their jobs.
[[PH photo | id=SR2 | text="Five phones first, not two hundred" | photo="Full-bleed: engineer's tablet and phone on a van passenger seat, screens dark, no people" | kw="field technician van tablet; work van seat phone tablet" | src="Pexels, Pixabay or Unsplash (no faces, no logos)" | motion="Ken Burns 100 to 106%; a small release log card types: version, date, ring, change in the numbers" | beats=3.0;6.0;9.0 | fallback="drawn line-art illustration of: Five phones first, not two hundred" | family=photo]]
**ADA:** If the numbers hold, everyone else follows in two waves, a few days apart. If they don't, you've found the problem on five phones instead of two hundred. Keep a one-line log per release: version, date, ring, and what changed in the numbers. The background sync fixes in version six point one point two are exactly the kind of change you want to measure, not assume.

## 5. The field budget

[[CW chapter_wipe | id=S29 | chapter=5 | text="The field budget" | hold=0.6 | sfx=whoosh | family=transition]]
[[T07 comparison | id=S30 | text="Show four things, ask for six (illustrative mock-up)" | cols="Show; Ask for" | rows="Priority and target / arrival; Location, access and safety notes / asset confirmed (scan); Asset's last three jobs / cause; – / completion code; – / short note; – / follow-on needed?" | motion="phone wireframe splits: top half 'show', bottom half 'ask'; six inputs light one at a time" | beats=1.5;3.0;4.5;6.0;7.5 | slide_style="version-1 multi-box slide, animated: boxes enter one by one, highlight moves to the item being spoken, boxes slide or scale" | family=slide]]
**ADA:** Every field on a phone costs attention. So count them, like money. On a routine job, the phone should display the priority and its deadline, where to go with any access or safety warnings, and what happened on that asset the last three times. And it should ask for six things only: arrived, asset scanned, cause, completion code, a line of text, and is another visit needed.
[[KT kinetic | id=S31 | text="One hand. Gloves. Two minutes." | motion="glove icon taps six times; a 2:00 timer stops at 1:40" | sfx=tick | family=drawn]]
The test: one hand, wearing gloves, under two minutes of screen time.
[[T09 chart | id=S32 | text="15 inputs asked → 9 left on default (synthetic)" | motion="fifteen input bars; nine turn grey labelled 'default'" | beats=2.0;4.0 | tag="Synthetic example" | family=drawn]]
Ask for fifteen inputs, and expect nine of them to come back on their default value.
[[T06 matrix | id=S32a | text="Already known? Don't ask again" | cols="Field; Known from" | rows="Contract; the job; Cost code; the location; Problem type; the helpdesk" | motion="rows build; each field slides off the phone mock" | beats=2.0;4.0 | slide_style="version-1 multi-box slide, animated: boxes enter one by one, highlight moves to the item being spoken, boxes slide or scale" | family=slide]]
If the helpdesk already captured it, or the system can derive it, like the contract or a cost code, it has no business on the engineer's screen. Review the budget every quarter with two engineers and a supervisor: every new field has to replace an old one, or prove it's worth the extra seconds on every job.
[[PH photo | id=S32b | text="Forms need an owner too" | photo="Full-bleed: clipboard with a blank inspection form on a metal handrail in a plant room, no text legible" | kw="inspection form clipboard plant; checklist clipboard industrial" | src="Pexels or Unsplash" | motion="Ken Burns 100 to 107%" | beats=3.5;7.0;10.5;14.0;17.5 | fallback="drawn line-art illustration of: Forms need an owner too" | family=photo]]
The same goes for survey and audit forms. Version six point two added attachments to SurveyJS forms, which makes it easy to build a new form in an afternoon. Give forms an owner and a short review, or every supervisor will publish their own, and none of the answers will line up.

## 6. Real time or fiction

[[CW chapter_wipe | id=S33 | chapter=6 | text="Real time or fiction" | hold=0.6 | sfx=whoosh | family=transition]]
[[T10 timeline | id=S34 | text="Six events in four minutes, at 16:56" | steps="16:56 arrived job A; 16:57 completed A; 16:57 arrived B; 16:58 completed B; 16:59 arrived C; 17:00 completed C" | motion="six status chips cluster tightly on a timeline at the end of the day; a red 'batch' bracket closes round them" | beats=1.0;2.0;3.0;4.0;5.0;6.0 | tag="Synthetic example" | family=drawn]]
**ADA:** Reports assume arrival and completion were tapped when they happened. You can check. The tell-tale sign is a cluster: one engineer, three or more status changes inside five minutes. This one has six in four minutes, right before clocking off. Whatever really happened that afternoon, the system will never know when. And every response time on those six jobs is now a guess.
[[T08 metric | id=S35 | text="Real-time status rate: 1,640 ÷ 2,000 = 82%" | motion="counter fills to 82%; the 360 batched events show as grey dots" | beats=2.0;4.0 | tag="Synthetic example" | slide_style="version-1 multi-box slide, animated: boxes enter one by one, highlight moves to the item being spoken, boxes slide or scale" | family=slide]]
Turn that into one team number: of all status changes, how many were not in a cluster? Here, sixteen hundred and forty of two thousand, so eighty-two per cent.
[[T03 pip | id=S35b | pip=Ada | text="Per team, never per person" | main="team bars with an 80% floor line; names hidden" | motion="Ada PiP lower left" | beats=2.5;5.0 | family=drawn]]
Watch that figure, and you'll see reporting quality slipping a month before the service levels do. Publish it per team, never per person, and set a floor, say eighty per cent, below which a team's service level figures carry a warning.
[[T12 code | id=S36 | text="Finding batches (illustrative)" | lang=sql | motion="query types in with a window over the previous events per engineer; flagged rows glow" | label="Illustrative; names vary by release" | beats=2.0;4.0;6.0 | family=drawn]]
The check is one query over the status history: for each event, count the same engineer's events in the five minutes around it.
[[T15 challenger | id=S37 | who=CHALLENGER | text="So we mandate real-time taps?" | motion="card slides in from the left; music dips" | slide_style="version-1 multi-box slide, animated: boxes enter one by one, highlight moves to the item being spoken, boxes slide or scale" | family=slide]]
**CHALLENGER:** So we just tell engineers to tap in real time?
[[T03 pip | id=S38 | pip=Ada | text="Ask why before you mandate" | main="a 54% team rate; three cause cards flip: no signal, gloves and small buttons, login timeouts" | motion="Ada PiP lower right" | beats=2.5;5.0 | family=drawn]]
**ADA:** Ask why first. In a synthetic team at fifty-four per cent, the cause wasn't attitude. It was a login that timed out between jobs, and buttons too small to hit with gloves on. Fix those, and the rate climbs on its own.
[[KT kinetic | id=S38b | text="Fix the friction, not the people." | motion="a padlock timer and a tiny button get bigger, smoother" | sfx=tick | family=drawn]]
Fix the friction, not the people. That team reached eighty-five per cent in two months.

## 7. Readings, evidence, verification

#### Part 3
[[CW chapter_wipe | id=S39 | chapter=7 | text="Readings, evidence, verification" | hold=0.6 | sfx=whoosh | family=transition]]
[[T06 matrix | id=S40 | text="Two limits on every reading" | cols="Reading; Valid range (typo check); Action threshold (remedial)" | rows="Hot water outlet temperature; 20 to 90 °C; below 50 °C within 1 minute; Cold water outlet temperature; 2 to 30 °C; above 20 °C after 2 minutes" | motion="rows build; '5.2' typed in turns red against the valid range; '46' turns amber against the threshold and spawns a remedial card" | beats=2.0;4.0;6.0 | slide_style="version-1 multi-box slide, animated: boxes enter one by one, highlight moves to the item being spoken, boxes slide or scale" | family=slide]]
**ADA:** Capture readings as numbers, and check them as they're typed, with two limits. The first is a plausibility band, which stops a slipped decimal point: five point two where fifty-two was meant. The second is the point where something must be done. For water systems, H S E guidance looks for hot outlets reaching fifty degrees or more inside a minute, and cold outlets dropping under twenty inside two.
[[T05 migration_path | id=S41 | text="Below threshold → linked remedial" | steps="Reading 46 °C; Prompt: raise remedial?; Remedial linked to the reading; Visible in the compliance pack" | motion="a remedial job sprouts from the reading with a link line" | beats=2.0;4.0;6.0 | family=drawn]]
Cross that line and the form asks for a remedial job on the spot, tied to the reading that triggered it.
[[PH photo | id=S42 | text="Scan the asset you're standing at" | photo="Full-bleed: phone scanning a QR label on a pump casing, close-up, screen not readable" | kw="phone scanning qr code equipment; qr label machine scan" | src="Pexels or Unsplash" | motion="Ken Burns 100 to 107%; a scan line passes" | beats=3.5;7.0 | fallback="drawn line-art illustration of: Scan the asset you're standing at" | family=photo]]
Asset verification works the same way. Scanning the label proves the engineer stood at that asset, and a short check confirms it's still what the register says.
[[T08 metric | id=S43 | text="1,350 verified · 4.2% wrong → 57 fixed" | motion="counter 1,350; a 4.2% slice peels off and rounds to 57 corrected records" | beats=2.0;4.0 | tag="Synthetic example" | family=drawn]]
In a synthetic quarter, engineers verified thirteen hundred and fifty assets during normal visits. Four point two per cent didn't match the register: fifty-seven records corrected, with no survey team and no extra visits. That's the register episode's rolling verification, done as a by-product of normal work.
[[T13 checklist | id=S43b | text="What the 57 were (synthetic)" | items="Wrong room after a move; Replaced unit, old serial; Label missing" | motion="items tick" | beats=2.0;4.0 | slide_style="version-1 multi-box slide, animated: boxes enter one by one, highlight moves to the item being spoken, boxes slide or scale" | family=slide]]
Most of the fifty-seven were small: a wrong room after a move, a replaced unit with the old serial number, a label that had fallen off. Each one would have become a wasted visit or a wrong report later.

## 8. Close

[[CW chapter_wipe | id=S44 | chapter=8 | text="Close" | hold=0.6 | sfx=whoosh | family=transition]]
[[T02 presenter | id=S45 | slot=[ADA ON SCREEN] | text="Recap" | motion="recap card: five takeaways tick in" | beats=1.5;3.0;4.5;6.0 | family=drawn]]
**ADA:** So: use the app's real name, and confirm the version your release supports. Test offline where the work is, and make sure the tap time lands. Shrink photos and ask for fewer. Report sync as a middle value and a ninetieth percentile. Budget every field. And track the real-time status rate before you trust any service level.
[[T03 pip | id=S46 | pip=Ada | text="Next: 'what's overdue on my list?'" | main="teaser: an engineer's phone shows one job; a dashboard tile behind it shows twelve overdue across jobs" | motion="Ada PiP lower left" | beats=2.0 | family=drawn]]
Next time: an engineer asks what's overdue on my list, and the app can't answer across jobs. So Mei builds a Power BI dashboard that can.
[[PH photo | id=S47 | text="Independent of MRI Software" | photo="Full-bleed: soft-focus motorway lights at dusk, no vehicles identifiable" | kw="motorway lights dusk blur; highway night bokeh" | src="Pexels or Unsplash" | motion="slow drift; small text block bottom left, no logos" | beats=3.5;7.0;10.5 | fallback="drawn line-art illustration of: Independent of MRI Software" | family=photo]]
MRI Evolution is a product of MRI Software, and MRI Evo GO is its mobile app. Sky Tecks is independent and not affiliated with MRI Software. Examples are synthetic, and nothing here is professional advice.
[[EC end_card | id=S48 | text="Flavio Negri, Director and Chief Architect, SCAITECHS LTD" | contact="info@scaitechs.com" | pointers="Article with the offline test plan and sync calculation: scaitechs.com; Playlist: MRI Evolution Deep Dives" | disclaimer="General information only. Examples are synthetic. Validate with MRI Software documentation, HSE guidance and your own testing. SCAITECHS LTD accepts no responsibility for errors in calculations, information or advice. MRI Evolution and MRI Evo GO are products of MRI Software; SCAITECHS LTD is not affiliated with MRI Software." | ai_notice="Ada is an AI-generated presenter. The voice is synthetic." | motion="elements slide in staggered; music rises" | family=transition]]
**ADA:** Thanks for watching.

---

## Data payloads (YAML, keyed by scene id)

```yaml
data:
  S08:
    source: "Apple App Store listing 'MRI Evo GO' (developer FSI (FM Solutions) Ltd), checked Nov-Dec 2026"
    rows:
      - {version: "6.1.2", when: "Aug 2025", change: "background sync improved; inactivity logouts fixed"}
      - {version: "6.2.0", when: "10 Feb 2026", change: "Face ID / Touch ID login; SurveyJS attachments"}
      - {version: "6.3.0", when: "28 Apr 2026", change: "login improved; annotated photo quality improved"}
  S20:
    photos: 84
    size_mb_each: 3
    total_mb: 252
  S21:
    uplink_mbit_s: 2
    full: "252 MB x 8 = 2,016 Mbit / 2 = 1,008 s = 16 min 48 s"
    compressed: "84 x 0.4 MB = 33.6 MB = 268.8 Mbit / 2 = 134 s = 2 min 14 s"
  S26:
    n: 20
    median_s: 36.5
    p90_s: 140
    max_s: 900
    mean_s: 105
  S35:
    events: 2000
    not_batched: 1640
    rate: "82.0%"
  S36:
    code: |
      -- SQL SERVER style; names vary by release
      SELECT e.engineer_id, e.event_time, e.status,
             (SELECT COUNT(*) FROM task_status_history x
              WHERE  x.engineer_id = e.engineer_id
                AND  x.event_time BETWEEN DATEADD(minute, -5, e.event_time)
                                      AND DATEADD(minute,  5, e.event_time)) AS events_near
      FROM   task_status_history e;
      -- an event is 'batched' when it belongs to any 5-minute window holding 3 or more events
  S43:
    verified: 1350
    mismatch_pct: 4.2
    corrected: "1,350 x 4.2% = 56.7 -> 57"
```
