---
title: NT_08 scene cues v4.0 (Visual Standard v3 engine, rewrite of 22 Dec 2026)
clearance: public
source: narration.md in this folder (narration below is identical, word for word)
author: Flavio Negri
presenter: Ada (AI-generated presenter, labelled as AI on screen)
method: "Written from the compact source with tools/build.py; est times at 150 wpm; checked with the pre-gate in this folder's review.md. Engine gate tools/gate_v3.py runs only after narration is recorded and rendered."
---

# Workflow Design in MRI Concept Estates: Quotes, Authorisations, Suppliers and the Clock

**Series:** Workflows and Automation. No episode numbers on screen. **Presenter:** Ada (AI-generated, labelled on screen; no face). **Challenger:** placeholder voice `[CHALLENGER]`, name not approved.
**Accent colour:** MRI teal #00857C, authorisation amber #E8A33D. **Episode identity (must differ from siblings):** "two clocks racing (authorisation clock against repair clock); hero diagram = a status-history ribbon that shows where each hour of a job went". **Opening:** "cold open as a race: two stopwatches side by side, authorisation overtakes repair; a split-screen comparison states the ratio"
**Structure (own to this episode, see ../VARIETY.md):** opening type Race (split screen); hero visual: the status-history ribbon that shows where each hour of a job went; chapter card: ticket stub: a helpdesk ticket tears along the perforation to reveal the chapter number; intro title, presenter PiP, roadmap; chapter openers QPKAQQP (P photo, K kinetic then photo, Q presenter PiP over photo, A presenter then photo), close: presenter delivers the recap to camera, then PiP over a photo plate for the article, then end card.
**Format:** 16:9 master 1920x1080, long format. Product names in full; DB2, ORACLE, SQL SERVER in capitals on screen; Microsoft product names as Microsoft writes them ("SQL Server Reporting Services": open house-style decision).

## How to read this file

- Same conventions as MAS92_Ep00_SceneCues_v3.1: cues in `[[...]]` on their own line, stripped before TTS; a scene lasts until the next scene cue; `[[+ ...]]` is a build step aligned to the next word; data payloads in the YAML block at the end, keyed by scene id.
- Asset policy: Pexels, Pixabay or Unsplash only, logged in assets/manifest.csv; no logos, no recognisable people, no real client sites, no AI images imitating product screens. Simulated product screens are drawn by the engine and labelled "Simulated screen". Every scenario number carries the tag "Synthetic example".
- Every scene carries `family=drawn|photo|slide` (addendum 22 Dec 01:40): drawn = new v3 engine scenes; photo = real stock photo or B-roll with slow Ken Burns, with a `stock` search query and a drawn `fallback`; slide = version-1-style multi-box slide, animated (boxes enter one by one, highlight moves, boxes slide or scale). Never more than two scenes in a row from one family; chapter wipes are furniture and not counted.
- `est` is an estimate at 150 words a minute; the engine re-times every scene against the recorded narration.

## Notes for the illustrator and the render

- Peer review recommends scrapping this episode or merging it into the MRI Evolution workflow automation episode. This rewrite keeps it, but gives it a different job: the control layer (quotes, authorisation, permits, supplier status rights) and outside-in measurement. The automation-rules episode keeps assignment, escalation ladders and notifications. See review.md.
- Unverified product names from version 1 (the Concept-era automation add-on and portal names) are removed.
- Hero diagram: a status-history ribbon for one job, coloured by status, with the authorisation stretch in amber (used in the hook, the stage chart and the heat map).
- MRI non-affiliation is spoken in 0B and shown on the end card.

---

## 0. Hook

[[T01 hook_burst | id=S01 | family=photo | text="Approval took longer than the repair." | broll="Real B-roll (stock clip) with drawn overlay: two stopwatches side by side over a warehouse loading bay silhouette; the left one, labelled authorisation, overtakes the right one, labelled repair" | kw="two stopwatches; warehouse loading bay" | motion="drawn plate push-in from frame 1; words punch in" | beats=0.8;1.8;2.8;3.8 | sfx=whoosh | stock="two stopwatches" | fallback="v3 drawn illustration of the same subject in line art, accent colour, slow push-in" | opening_style="race: split screen, two clocks run side by side and the authorisation clock overtakes" | est="0:00.0-0:08.0 (8 s)"]]
**ADA:** On one synthetic logistics park, jobs waited three days for authorisation and one and a half days for the repair.
[[T07 comparison | id=S02 | family=slide | text="Authorisation 3 days, repair 1.5 days" | motion="v1 two-box slide: left box (authorisation) grows to twice the right (repair); 2x badge pops" | beats=1.0;2.0;3.0;4.0 | est="0:08.0-0:11.6 (4 s)"]]
The approval took twice as long as the work.
[[TS title_slide | id=S03 | family=drawn | text="Quotes, authorisations, suppliers and the clock" | motion="title elements slide in staggered 0.1 s" | beats=1.0;2.0 | series="Workflows and Automation" | subtitle="Workflow design in MRI Concept estates" | est="0:11.6-0:21.2 (10 s)"]]
Today, how to design the control layer of a facilities helpdesk, and how to measure it even when you can't see inside the product.

---

## 0B. What you'll get

[[T03 pip | id=S04 | family=slide | pip=Ada | lower_third="Ada, AI presenter, SCAITECHS Academy + AI-presenter label (4 s)" | text="Ada, AI-generated presenter" | main="the episode's hero visual in miniature, softly animated" | motion="presenter picture-in-picture lower right; main panel animates" | beats=0.5;2.0 | est="0:21.2-0:30.0 (9 s)"]]
**ADA:** I'm Ada, an AI-generated presenter. And one note before we start: we're independent of MRI Software, and nothing here is vendor material.
[[T14 timeline | id=S05 | family=slide | layout="two-lane race track: six stops alternate between the authorisation lane and the repair lane" | text="Six stops" | steps="Which Concept are you on?; Authorisation is a cost; The logistics park; Permits and defects; Suppliers on the clock; Measure from outside" | motion="roadmap as two-lane race track: six stops alternate between the authorisation lane and the repair lane" | beats=0.5;1.5;2.5;3.5;4.5;5.5 | est="0:30.0-0:51.6 (22 s)"]]
Six stops. Which product you're really on. Why every authorisation is a cost. A worked example that cut approval requests by three quarters. Permits and the defects that leak out of planned visits. Suppliers and the honest clock. And how to measure all of it from the outside, with a small extract and a couple of queries.

---

## 1. Which Concept are you on?

[[CW chapter_wipe | id=S06 | chapter=1 | text="Which Concept are you on?" | hold=0.6 | sfx=whoosh | motion="0.6 s chapter card, this episode's own design: ticket stub: a helpdesk ticket tears along the perforation to reveal the chapter number; chapter bar updates"]]
[[T03 pip | id=S07 | family=photo | pip=Ada | text="Many teams still call it Concept" | kw="helpdesk headset desk; call centre desk monitors" | main="real stock photo plate, full-bleed, slow Ken Burns: Full-bleed: a facilities helpdesk desk with headset and two monitors showing abstract job lists, no faces" | motion="presenter picture-in-picture lower right; main panel animates" | beats=1.0;2.5;4.0 | stock="helpdesk headset desk" | fallback="v3 drawn illustration of the same subject in line art, accent colour, slow push-in" | layout_hint="presenter PiP lower left over the photo; chapter question as a caption" | est="0:52.2-1:09.8 (18 s)"]]
**ADA:** We'll get to the three changes that cut those approvals by three quarters. First, one question that settles half the arguments in a design workshop. Many facilities teams still call their system Concept. The product family came from FSI, a UK facilities software company.
[[T05 migration_path | id=S08 | family=drawn | text="From Concept Evolution to MRI Evolution" | steps="Concept Evolution (FSI); MRI acquires FSI, August 2021; Renamed MRI Evolution, June 2022" | motion="name plates travel along the path; the last one lights teal" | beats=1.0;2.0;3.0;4.0 | est="1:09.8-1:27.0 (17 s)"]]
MRI Software acquired FSI in August twenty twenty-one, and in June twenty twenty-two Concept Evolution became MRI Evolution. So if your team says Concept, you're on an older release of the same product line, or on the renamed product with an old habit.
[[KT kinetic | id=S09 | family=photo | text="Design is portable. Screens aren't." | motion="words punch in on the spoken word; accent underline draws" | sfx=tick | stock="Design is portable. Screens aren't." | fallback="v3 drawn illustration of the same subject in line art, accent colour, slow push-in" | layout_hint="kt_plate: words over a real stock photo plate, slow Ken Burns" | est="1:27.0-1:31.4 (4 s)"]]
That matters for one reason. Screens and options differ by release.
[[T03 pip | id=S10 | family=drawn | pip=Ada | text="What we can and can't see" | main="a card with three columns: 'public material says', 'your release shows', 'we flag on screen'" | motion="presenter picture-in-picture lower right; main panel animates" | beats=1.0;2.0;3.0;4.0 | est="1:31.4-1:51.8 (20 s)"]]
Public material describes the capabilities: a helpdesk, business rules, a service level matrix with escalations, task authorisation, permits, portals and mobile apps, all configured without programming. There's a public user guide for many screens, but we found no published table structure. So this episode is about design, which carries across releases, and about measuring behaviour from the outside.
[[KT kinetic | id=S11 | family=drawn | text="Ask for the release notes." | motion="words punch in on the spoken word; accent underline draws" | sfx=tick | est="1:51.8-1:57.4 (6 s)"]]
One practical step before anything else: ask your account team which release you're on.
[[T07 comparison | id=S12 | family=slide | text="Brochure against your release" | motion="left: capability list from public material; right: the same list with your release's ticks and two question marks" | beats=1.0;2.5 | est="1:57.4-1:59.8 (2 s)"]]
And ask for its release notes.

---

## 2. Every authorisation is a cost

[[CW chapter_wipe | id=S13 | chapter=2 | text="Every authorisation is a cost" | hold=0.6 | sfx=whoosh | motion="0.6 s chapter card, this episode's own design: ticket stub: a helpdesk ticket tears along the perforation to reveal the chapter number; chapter bar updates"]]
[[PH photo | id=S14 | family=photo | text="A signature on every job" | photo="Full-bleed: a pen hovering over a paper form with a signature line, desk light, no readable text" | kw="signing form pen; signature paper" | src="Pexels or Pixabay" | motion="Ken Burns 100 to 107%" | beats=1.5;3.5 | stock="signing form pen" | fallback="v3 drawn illustration of the same subject in line art, accent colour, slow push-in" | est="2:00.4-2:14.4 (14 s)"]]
**ADA:** Here's the idea most quote and authorisation designs miss. Authorisation isn't free. It adds waiting time to every job it touches, and it uses the attention of the people you most need for something else.
[[KT kinetic | id=S15 | family=drawn | text="Authorise spend, safety, compliance." | motion="words punch in on the spoken word; accent underline draws" | sfx=tick | est="2:14.4-2:18.4 (4 s)"]]
So keep it for three things: spend, safety and compliance.
[[T04 architecture | id=S16 | family=drawn | text="A threshold ladder, by risk" | motion="three rungs build bottom up: no authorisation with sampling; site manager above 1,500; regional manager above 7,500; a deputy chip attaches to each rung" | beats=1.0;2.0;3.0;4.0 | est="2:18.4-2:54.8 (36 s)"]]
A synthetic office portfolio shows the shape. Below one thousand five hundred pounds, no authorisation, but a sample is checked every month. Above one thousand five hundred, a quote, authorised by the site manager. Above seven thousand five hundred, the regional manager too. Every rung has a deputy, and every threshold sits in one table, so changing a limit is a data change, not a redesign. And the deputy isn't decoration. Check every August and every December that each deputy is a real, present person, because that's when authorisations quietly stop.
[[T07 comparison | id=S17 | family=slide | text="First draft against final design" | motion="left: workflow per site, authorise above 500, eight emails per job; right: one rule set, risk thresholds, three updates per job" | beats=1.0;2.5;4.0 | est="2:54.8-3:09.2 (14 s)"]]
Compare that with the first draft we usually see: a separate workflow per site, authorisation on every job above five hundred, eight emails per job, and the helpdesk phoning suppliers to update statuses on their behalf.
[[T15 challenger | id=S18 | family=drawn | who=[CHALLENGER] | text="Why not authorise everything? It's only a click." | motion="question card slides in from the right; words appear with the voice; music dips" | beats=1.5;3.5 | est="3:09.2-3:14.4 (5 s)"]]
**[CHALLENGER]:** Why not authorise everything over a few hundred pounds? It's only a click.
[[KT kinetic | id=S19 | family=drawn | text="A click that waits three days." | motion="words punch in on the spoken word; accent underline draws" | sfx=tick | est="3:14.4-3:18.0 (4 s)"]]
**ADA:** It's a click that waits, on average, three days.
[[PH photo | id=S20 | family=photo | text="Two hundred approvals a week" | photo="Full-bleed: an overflowing email inbox drawn as a stack of envelopes on a desk, no screen text" | kw="stack of envelopes desk; paperwork pile office" | src="Pexels or Pixabay" | motion="Ken Burns 100 to 107%; envelope counter ticks to 200" | beats=1.5;3.5 | stock="stack of envelopes desk" | fallback="v3 drawn illustration of the same subject in line art, accent colour, slow push-in" | est="3:18.0-3:24.0 (6 s)"]]
And the approver who clicks two hundred times a week stops reading what they approve.
[[T03 pip | id=S21 | family=drawn | pip=Ada | text="Does authorisation pause the clock?" | main="contract clause card: 'Response clock pauses for: access refused, client authorisation of quote'; second card 'Agreed: date, evidence, who records it'" | motion="presenter picture-in-picture lower right; main panel animates" | beats=1.0;2.0;3.0;4.0 | est="3:24.0-3:46.0 (22 s)"]]
There's a contract side too. Does waiting for a client's authorisation pause the service level clock? Some contracts say yes for quotes and no for everything else. Agree the pause reasons, and how each one is evidenced, before the first monthly report, not after the first dispute. Then configure exactly that, and nothing more generous.

---

## 3. Worked example: the logistics park

[[CW chapter_wipe | id=S22 | chapter=3 | text="Worked example: the logistics park" | hold=0.6 | sfx=whoosh | motion="0.6 s chapter card, this episode's own design: ticket stub: a helpdesk ticket tears along the perforation to reveal the chapter number; chapter bar updates"]]
[[KT kinetic | id=S23 | family=drawn | text="Synthetic example: a logistics park" | motion="chapter question punches in word by word; accent underline draws" | sfx=tick | est="3:46.6-3:49.4 (3 s)"]]
**ADA:** Now the logistics park from the opening.
[[PH photo | id=S24 | family=photo | text="Synthetic example: a logistics park" | photo="Full-bleed: aerial of warehouse roofs and loading bays at dawn, no logos or signage" | kw="warehouse aerial; logistics park drone" | src="Pexels or Pixabay" | motion="slow drone-style push-in; 'Synthetic example' tag" | beats=1.5;3.5 | stock="warehouse aerial" | fallback="v3 drawn illustration of the same subject in line art, accent colour, slow push-in" | est="3:49.4-4:05.4 (16 s)"]]
Every reactive job above two hundred and fifty pounds went to the park manager for authorisation. About twelve hundred jobs a year. Most of them were dock doors, lighting and small plumbing, and the park manager was rarely on site.
[[T09 chart | id=S25 | family=drawn | text="Synthetic example: days per stage" | motion="stacked bar per stage grows: logged, awaiting authorisation 3.1 days in amber, assigned, on site, repair 1.4 days" | beats=1.0;2.0;3.0 | illustrative=true | tag="Synthetic example" | est="4:05.4-4:15.4 (10 s)"]]
The status history showed where the time went. Three point one days, on average, waiting for authorisation. One point four days for the repair itself.
[[T04 architecture | id=S26 | family=slide | text="Three changes" | motion="three blocks drop in as named: threshold 250 to 1,000; first approver = warehouse supervisor; 1 in 10 sample of low-value jobs" | beats=1.0;2.5;4.0 | est="4:15.4-4:35.8 (20 s)"]]
Three changes fixed it. The threshold rose from two hundred and fifty to one thousand. The warehouse supervisor, who actually knew whether a dock door mattered today, became the first approver. And one in ten lower-value jobs went into a monthly verification sample, so spend below the threshold was still checked.
[[T08 metric | id=S27 | family=drawn | text="Synthetic example: after three months" | motion="counters roll: requests per year 1,200 to 300; average authorisation wait 3.1 to 0.6 days" | beats=1.0;2.5 | tag="Synthetic example" | est="4:35.8-4:54.2 (18 s)"]]
Requests fell from about twelve hundred a year to about three hundred, a drop of three quarters. The authorisation wait fell to just over half a day. That's about six requests a week instead of twenty-three, and every one of them gets read.
[[T10 pitfall | id=S28 | family=slide | text="The sample nobody reviews" | motion="card: 'Sample: 1 in 10 jobs'; shakes; flips to 'Owner, date, findings, action: logged monthly'" | beats=1.5;3.5 | est="4:54.2-5:17.4 (23 s)"]]
One trap. A verification sample only works if somebody owns it and records what they found. Without that, raising the threshold just means less control.
In the synthetic example, the first month's sample found two jobs priced above the agreed rates. Both suppliers were told, and the third month's sample found none. That's the sample doing its job.
[[T07 comparison | id=S29 | family=slide | text="Synthetic example: authorised quote against final invoice" | motion="left: quote authorised at 1,000 pounds; right: invoice at 1,240; the 10 percent tolerance line draws; the excess flashes amber and routes to a second authorisation" | beats=1.0;2.5;4.0 | illustrative=true | tag="Synthetic example" | est="5:17.4-5:54.6 (37 s)"]]
[[+ step=2 | text="Quote against invoice"]]
[[+ step=3 | text="Tolerance line"]]
One more control belongs here, because a threshold only governs the first number. Record the authorised quote on the job, and compare it with the invoice at completion. In the synthetic park, one quarter's check found eight percent of authorised jobs invoiced more than ten percent above their quote, and almost all came from two suppliers. Set a tolerance, for example ten percent or two hundred pounds, whichever is lower. Above it, the variation needs its own authorisation before the invoice is paid. Without that rule, you authorise one price and pay another.

---

## 4. Permits and the defects that leak

[[CW chapter_wipe | id=S30 | chapter=4 | text="Permits and the defects that leak" | hold=0.6 | sfx=whoosh | motion="0.6 s chapter card, this episode's own design: ticket stub: a helpdesk ticket tears along the perforation to reveal the chapter number; chapter bar updates"]]
[[T02 presenter | id=S31 | family=drawn | slot=[ADA ON SCREEN] | text="Permit as a gate" | motion="gentle push-in; AI-presenter label in the corner" | beats=0.5;2.0 | layout_hint="presenter opens the chapter to camera; chapter question as a side caption" | est="5:55.2-5:58.0 (3 s)"]]
**ADA:** Two more parts of the control layer.
[[PH photo | id=S32 | family=photo | text="Permit as a gate" | photo="Full-bleed: a padlock and danger tag on an isolator switch in a plant room" | kw="lockout tagout; isolator padlock" | src="Pexels or Pixabay" | motion="Ken Burns 100 to 108%" | beats=1.5;3.5 | stock="lockout tagout" | fallback="v3 drawn illustration of the same subject in line art, accent colour, slow push-in" | est="5:58.0-6:02.8 (5 s)"]]
First, permits. Treat a permit as a gate, not as a document.
[[T04 architecture | id=S33 | family=drawn | text="No permit, no progress" | motion="job status chips; a gate drops between Assigned and In progress; the gate opens only when a permit reference chip snaps into it" | beats=1.0;2.0;3.0;4.0 | est="6:02.8-6:34.8 (32 s)"]]
For high-risk categories, such as hot works, confined spaces or work at height, the job shouldn't move to in progress without a valid permit reference. If your release can't enforce that directly, make the permit field mandatory for those categories, and run a daily exception report of jobs in progress with no permit. Keep the list of permit categories short and owned by the safety lead, so the gate protects the dangerous work and doesn't slow down every light bulb.
[[KT kinetic | id=S34 | family=drawn | text="Defects leak from planned visits." | motion="words punch in on the spoken word; accent underline draws" | sfx=tick | est="6:34.8-6:37.2 (2 s)"]]
Second, the leak from planned maintenance.
[[T10 pitfall | id=S35 | family=slide | text="The defect in the notes field" | motion="card shows a PPM task note 'belt worn, replace soon'; card shakes; flips to 'follow-on job, priority, service level'" | beats=1.5;3.5 | est="6:37.2-7:00.8 (24 s)"]]
An engineer on a planned visit finds a worn belt and writes it in the notes. That note never gets a priority or a service level, and nobody reads it until the belt snaps. Make the follow-on job a rule, not a habit: a failed check raises a linked reactive job, so it joins the queue and the clock.
[[T13 checklist | id=S36 | family=slide | text="Planned visits that leave evidence" | items="Failed check raises a linked job; Missed visit has its own status and reason; Certificate attached to task and asset; No-access recorded as no-access" | motion="items tick on the spoken word; progress ring fills" | beats=1.0;2.0;3.0;4.0 | sfx=tick | est="7:00.8-7:27.6 (27 s)"]]
Three more rules for planned work. A missed visit gets its own status and a reason, never a quiet close. A statutory certificate is attached to both the task and the asset, so it can be found from either side. And a locked plant room is recorded as no access, not as complete, because a complete task that never happened is the worst record you can have.

---

## 5. Suppliers on the clock

[[CW chapter_wipe | id=S37 | chapter=5 | text="Suppliers on the clock" | hold=0.6 | sfx=whoosh | motion="0.6 s chapter card, this episode's own design: ticket stub: a helpdesk ticket tears along the perforation to reveal the chapter number; chapter bar updates"]]
[[T03 pip | id=S38 | family=photo | pip=Ada | text="Who sets which status?" | kw="van dashboard phone; tradesperson phone app" | main="real stock photo plate, full-bleed, slow Ken Burns: Full-bleed: a contractor's van interior with a phone on a dashboard mount showing an abstract job list" | motion="presenter picture-in-picture lower right; main panel animates" | beats=1.0;2.5;4.0 | stock="van dashboard phone" | fallback="v3 drawn illustration of the same subject in line art, accent colour, slow push-in" | layout_hint="presenter PiP lower left over the photo; chapter question as a caption" | est="7:28.2-7:38.2 (10 s)"]]
**ADA:** Most helpdesks in this world run on suppliers. And most response-time arguments come from one question nobody answered: who is allowed to set which status?
[[T06 matrix | id=S39 | family=slide | text="Status rights: supplier or helpdesk" | cols="Supplier; Helpdesk" | rows="Accept; Attend; Complete; Pause the clock; Cancel" | motion="grid builds row by row; ticks for supplier on accept, attend, complete; helpdesk owns pause and cancel" | beats=1.0;2.0;3.0;4.0 | est="7:38.2-8:11.8 (34 s)"]]
Agree it with each supplier, in writing, as part of onboarding. They accept, attend and complete, on the portal or the mobile app, so the response clock is stamped by the person on site, not by a helpdesk agent who heard about it later. The helpdesk keeps pausing the clock and cancelling. Two parties should never set the same step. When they do, the record shows whichever update arrived last, and the dispute about a missed target becomes a dispute about whose click counts.
[[T15 challenger | id=S40 | family=drawn | who=[CHALLENGER] | text="And if the supplier won't use the portal?" | motion="question card slides in from the right; words appear with the voice; music dips" | beats=1.5;3.5 | est="8:11.8-8:15.0 (3 s)"]]
**[CHALLENGER]:** And if a supplier won't use the portal?
[[KT kinetic | id=S41 | family=photo | text="Then their clock isn't honest." | motion="words punch in on the spoken word; accent underline draws" | sfx=tick | stock="Then their clock isn't honest." | fallback="v3 drawn illustration of the same subject in line art, accent colour, slow push-in" | layout_hint="kt_plate: words over a real stock photo plate, slow Ken Burns" | est="8:15.0-8:17.0 (2 s)"]]
**ADA:** Then their clock isn't honest.
[[T03 pip | id=S42 | family=drawn | pip=Ada | text="Report them separately" | main="two response-time bars: portal updates against phone updates, the phone bar with a question mark" | motion="presenter picture-in-picture lower right; main panel animates" | beats=1.0;2.0;3.0;4.0 | est="8:17.0-8:26.6 (10 s)"]]
It's worth saying so in the contract review. Report response times for portal users and phone updates separately. The gap usually ends the discussion.
[[T09 chart | id=S43 | family=drawn | text="Synthetic example: supplier scorecard" | motion="paired bars per supplier: accepted within target, attended within target; the phone-only supplier's bars stay short and grey" | beats=1.0;2.0;3.0 | illustrative=true | tag="Synthetic example" | est="8:26.6-8:49.4 (23 s)"]]
A simple monthly scorecard per supplier does the rest: accepted within target, attended within target, and completed at the first visit. In a synthetic example, the one supplier still updating by phone showed the lowest attendance figure, but nobody could tell whether that was slow engineers or slow phone calls. Six weeks on the portal answered it.

---

## 6. Measure it from the outside

[[CW chapter_wipe | id=S44 | chapter=6 | text="Measure it from the outside" | hold=0.6 | sfx=whoosh | motion="0.6 s chapter card, this episode's own design: ticket stub: a helpdesk ticket tears along the perforation to reveal the chapter number; chapter bar updates"]]
[[T03 pip | id=S45 | family=photo | pip=Ada | text="A small extract, two queries" | kw="laptop chart meeting table; data analysis notebook" | main="real stock photo plate, full-bleed, slow Ken Burns: Full-bleed: a laptop on a meeting table showing an abstract timeline chart, notebook beside it" | motion="presenter picture-in-picture lower right; main panel animates" | beats=1.0;2.5;4.0 | stock="laptop chart meeting table" | fallback="v3 drawn illustration of the same subject in line art, accent colour, slow push-in" | layout_hint="presenter PiP lower left over the photo; chapter question as a caption" | est="8:50.0-8:57.2 (7 s)"]]
**ADA:** Now the question from the start. How do you measure a system when you can't see its tables?
[[T15 challenger | id=S46 | family=drawn | who=[CHALLENGER] | text="If we can't see the tables, how can we measure anything?" | motion="question card slides in from the right; words appear with the voice; music dips" | beats=1.5;3.5 | est="8:57.2-9:01.2 (4 s)"]]
**[CHALLENGER]:** If the schema isn't public, how can we measure anything?
[[T03 pip | id=S47 | family=drawn | pip=Ada | text="Design your own extract" | main="a three-table extract design: jobs, status changes, authorisations" | motion="presenter picture-in-picture lower right; main panel animates" | beats=1.0;2.0;3.0;4.0 | est="9:01.2-9:17.2 (16 s)"]]
**ADA:** You design your own extract and keep it stable: one row per job, one row per status change, one row per authorisation. Take it from the reports or exports your release provides, and load it into any database you have.
[[T12 code | id=S48 | family=slide | text="Time in each status (one window function)" | motion="query types in; LEAD highlights; result grid shows hours per status" | beats=1.0;2.5;4.0 | label="Illustrative; your own extract table, not the product schema" | lang="sql" | est="9:17.2-9:48.0 (31 s)"]]
Then one window function answers the first big question. For each status change, the next change tells you when it ended. Sum the hours by status, and you can see exactly where a job's life goes. On the logistics park, this one query produced the chart you saw earlier, and it took an afternoon to build. Nobody had to guess where the three days went, and nobody had to argue about it in the next contract meeting.
[[T11 risk_heatmap | id=S49 | family=drawn | text="Synthetic example: what the patterns mean" | motion="grid fills: long 'assigned' = suppliers not accepting; long 'awaiting authorisation' = threshold or approver; breaches on Mondays = calendars" | beats=1.0;2.0;3.0 | illustrative=true | est="9:48.0-10:03.2 (15 s)"]]
Then read the patterns. Long time in assigned usually means suppliers aren't accepting. Long time awaiting authorisation means the threshold or the approver is wrong. Breaches clustered on Mondays point to the working calendar, not to the engineers.
[[T12 code | id=S50 | family=slide | text="Approval delay by role" | motion="query types; result grid sorts by average wait; one role row turns amber" | beats=1.0;2.5 | label="Illustrative; your own extract table" | lang="sql" | est="10:03.2-10:21.6 (18 s)"]]
The authorisation table answers the second question. Group the time from request to decision by approver role and threshold level, and count the requests still open. A role with a long average and a long open list usually needs a lower first threshold, or a deputy.
[[T13 checklist | id=S51 | family=slide | text="Treat configuration like code" | items="Log every change; Test with a fixed set of synthetic jobs; Export the workflow before and after; Test in a non-production tenant" | motion="items tick on the spoken word; progress ring fills" | beats=1.0;2.0;3.0;4.0 | sfx=tick | est="10:21.6-10:44.4 (23 s)"]]
And because changes are easy to make, treat configuration like code. Log every change. Test it with the same small set of synthetic jobs every time. The workflow module can export to XML, so keep the before and after exports. And because the public listing says there's no API sandbox, plan interface tests in a non-production tenant.

---

## 7. Carrying it into MRI Evolution

[[CW chapter_wipe | id=S52 | chapter=7 | text="Carrying it into MRI Evolution" | hold=0.6 | sfx=whoosh | motion="0.6 s chapter card, this episode's own design: ticket stub: a helpdesk ticket tears along the perforation to reveal the chapter number; chapter bar updates"]]
[[PH photo | id=S53 | family=photo | text="What to take with you" | photo="Full-bleed: moving boxes labelled with plain coloured tags in an empty office, no text" | kw="moving boxes office; packing boxes empty room" | src="Pexels or Pixabay" | motion="Ken Burns 100 to 106%" | beats=1.5;3.5 | stock="moving boxes office" | fallback="v3 drawn illustration of the same subject in line art, accent colour, slow push-in" | est="10:45.0-10:56.6 (12 s)"]]
**ADA:** If you're moving from an older Concept release to MRI Evolution, or re-implementing after years of drift, most of what we built today travels as data, not as screens.
[[T04 architecture | id=S54 | family=drawn | text="Four things that travel" | motion="four blocks lift out of an old system outline and drop into a new one as named: threshold table, status rights matrix, pause reasons, extract design" | beats=1.0;2.0;3.0;4.0 | est="10:56.6-11:16.6 (20 s)"]]
Four things travel well. The threshold table, with its owners and deputies. The status rights matrix you agreed with each supplier. The list of pause reasons and how each one is evidenced. And the extract design, so your time-in-status history continues across the move instead of starting again from zero.
[[KT kinetic | id=S55 | family=drawn | text="Don't migrate the habits." | motion="words punch in on the spoken word; accent underline draws" | sfx=tick | est="11:16.6-11:19.0 (2 s)"]]
What shouldn't travel are the habits.
[[T10 pitfall | id=S56 | family=slide | text="Copying the old rules one for one" | motion="card shows 40 old rules copied across; card shakes; flips to 'start from the threshold table and the rights matrix; rebuild only what still earns its place'" | beats=1.5;3.5 | est="11:19.0-11:39.4 (20 s)"]]
A rule that existed because of an old limitation, such as a manual status update because the old portal couldn't do it, should die in the move. Start from the tables, rebuild only what still earns its place, and run the same synthetic test jobs on both systems before you switch.

---

## 8. Close

[[CW chapter_wipe | id=S57 | chapter=8 | text="Close" | hold=0.6 | sfx=whoosh | motion="0.6 s chapter card, this episode's own design: ticket stub: a helpdesk ticket tears along the perforation to reveal the chapter number; chapter bar updates"]]
[[T02 presenter | id=S58 | family=drawn | slot=[ADA ON SCREEN] | text="Recap: four lines" | motion="gentle push-in; AI-presenter label in the corner" | beats=1.0;2.0;3.0;4.0 | layout_hint="presenter to camera; the four lines stack as captions beside her" | est="11:40.0-12:00.0 (20 s)"]]
**ADA:** Here is the control layer on one card. Authorise spend, safety and compliance, and sample the rest. Permits are gates, and defects become jobs. Suppliers set their own statuses, so the clock is honest. And measure time in status from your own extract, so the history survives the next move.
[[T03 pip | id=S59 | family=photo | pip=Ada | text="Article: threshold table, status rights, the time-in-status query" | kw="desk laptop notebook" | main="real stock photo plate (desk with laptop and notebook, slow Ken Burns); article title card over it" | motion="presenter picture-in-picture lower right; main panel animates" | beats=1.0;2.5;4.0 | stock="desk laptop notebook" | fallback="v3 drawn illustration of the same subject in line art, accent colour, slow push-in" | est="12:00.0-12:16.8 (17 s)"]]
The article on the Sky Tecks website has the threshold table, the status rights matrix and the query for D B two, Oracle and sequel server. Next, the other half of the story: the automation rules, escalations and notifications in MRI Evolution.
[[EC end_card | id=S60 | family=drawn | text="Flavio Negri, Director and Chief Architect, SCAITECHS LTD" | motion="end card elements slide in staggered; music rises after the last word" | beats=1.5;3.5 | disclaimer="General information only. Examples are synthetic. SCAITECHS LTD is not affiliated with MRI Software. Validate with your vendor and your own testing. SCAITECHS LTD accepts no responsibility for errors in calculations, information or advice." | ai_notice="Ada is an AI-generated presenter. The voice is synthetic." | next="Workflow automation in MRI Evolution: rules, escalations and notifications" | style="end card in this episode's motif: ticket stub" | est="12:16.8-12:23.2 (6 s)"]]
**NARRATION:** Thanks for watching. The presenter and voice are AI-generated. Always check behaviour on your own release.

---

## Data payloads (YAML, keyed by scene id)

```yaml
data:
  S08: {stages: ["Concept Evolution (FSI)", "MRI Software acquires FSI (16 Aug 2021)", "Renamed MRI Evolution (15 Jun 2022)"]}
  S16: {layers: ["Below 1,500: no authorisation; monthly 1-in-10 sample", "Above 1,500: quote; site manager (deputy: assistant site manager)", "Above 7,500: regional manager as well (deputy: operations director)"]}
  S25: {bars: [{label: "Logged to assigned", value: "0.3 d"}, {label: "Awaiting authorisation", value: "3.1 d", colour: amber}, {label: "Assigned to on site", value: "0.8 d"}, {label: "Repair", value: "1.4 d"}], note: "synthetic averages"}
  S27: {counters: [{label: "Authorisation requests per year", value: "1,200 -> 300"}, {label: "Average authorisation wait (days)", value: "3.1 -> 0.6"}]}
  S39:
    columns: [Supplier, Helpdesk]
    rows:
      - {row: "Accept", Supplier: yes, Helpdesk: no}
      - {row: "Attend (on site)", Supplier: yes, Helpdesk: no}
      - {row: "Complete", Supplier: yes, Helpdesk: no}
      - {row: "Pause the clock", Supplier: no, Helpdesk: yes}
      - {row: "Cancel", Supplier: no, Helpdesk: yes}
  S48:
    code: |
      -- your own extract table, any database (ANSI window function)
      SELECT status,
             SUM(hours_in_status) AS total_hours, COUNT(*) AS episodes
      FROM (
        SELECT job_ref, status, changed_at,
               LEAD(changed_at) OVER (PARTITION BY job_ref ORDER BY changed_at) AS ended_at,
               -- hours between changed_at and ended_at: see article for DB2 / ORACLE / SQL SERVER
               0 AS hours_in_status
        FROM job_status_history) s
      GROUP BY status ORDER BY total_hours DESC
  S36: {items: ["Failed check raises a linked reactive job", "Missed visit: own status and reason", "Certificate on task and asset", "No access recorded as no access"]}
  S43: {groups: ["Supplier A (portal)", "Supplier B (portal)", "Supplier C (phone)"], series: [{name: "Accepted in target %", values: [94, 91, 0]}, {name: "Attended in target %", values: [89, 86, 61]}], note: "synthetic; supplier C acceptance not recorded"}
  S50:
    code: |
      -- your own extract: one row per authorisation request
      SELECT approver_role, threshold_level,
             AVG(hours_to_decision) AS avg_hours,
             SUM(CASE WHEN decided_at IS NULL THEN 1 ELSE 0 END) AS still_open
      FROM authorisation_extract
      GROUP BY approver_role, threshold_level
      ORDER BY avg_hours DESC
  S54: {items: ["Threshold table (owners, deputies)", "Supplier status rights matrix", "Pause reasons and evidence", "Extract design (time in status)"]}
  S49: {risks: [{pattern: "Long time in Assigned", cause: "suppliers not accepting"}, {pattern: "Long time Awaiting authorisation", cause: "threshold or approver"}, {pattern: "Breaches on Mondays", cause: "working calendar"}]}
  S51: {items: ["Log every change", "Test with a fixed set of synthetic jobs", "Export the workflow (XML) before and after", "Test interfaces in a non-production tenant (no API sandbox)"]}
```

## Pre-gate self-check (tools/build.py, before recording)

| Rule | Need | This file | Result |
|---|---|---|---|
| Runtime incl. wipes and 20 s end card | 12:00-14:30 (cap 15:00) | 12:43.2 | PASS |
| Hook scene first, speech in 5 s | hook_burst first | hook_burst | PASS |
| Title slide in intro | >= 1 | 1 | PASS |
| Roadmap (timeline in chapter 0/0B) | True | True | PASS |
| Numbered chapters | >= 3 | 7 | PASS |
| Photo / B-roll with Ken Burns (+hook) | >= 6 | 6 | PASS |
| Building diagrams (architecture / migration_path, >= 3 events) | >= 4 | 5 | PASS |
| Animated charts or counters (chart, metric, checklist, heatmap) | >= 3 | 6 | PASS |
| Kinetic typography | >= 6 | 8 | PASS |
| Challenger cards | >= 2 | 3 | PASS |
| Presenter / PiP moments | >= 2 | 11 | PASS |
| Distinct layout templates | >= 8 | 19 | PASS |
| Same template twice in a row | 0 | 0 | PASS |
| Illustration scenes with motion (photo/B-roll, hook, drawn diagrams) | >= 6 | 11 | PASS |
| Recap (presenter/pip in Close) | True | True | PASS |
| End card with teaser | True | True | PASS |
| Lower thirds | >= 1 | 1 | PASS |
| Longest gap between visual events (est.) | <= 12 s (target 6) | 7.9 s (S35) | PASS |
| Mean time between visual changes (est.) | <= 6 s | 4.0 s | PASS |
| Kinetic scenes <= 6 words and <= 6 s | 0 over | 0 | PASS |
| YAML payload parses | True | True | PASS |
| Addendum: photo/B-roll scenes (family photo) | >= 8 | 12 | PASS |
| Addendum: version-1-style animated slides (family slide) | >= 6 | 15 | PASS |
| Addendum: never more than 2 scenes in a row from one family | 0 runs of 3 | 0 | PASS |

The engine gate (tools/gate_v3.py) can only run on shots.json after narration is recorded and rendered; this table predicts it from the cues.
