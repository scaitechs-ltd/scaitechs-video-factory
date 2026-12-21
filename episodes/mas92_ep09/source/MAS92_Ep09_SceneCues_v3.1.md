---
peer_review: "v3.1, peer review P3b 21 Dec 2026: supersedes MAS92_Ep09_SceneCues_v3.0.md (12RRoOnWFS2ClohM4V_hdQaL3KNWqf9p2). Narration matches MAS92_Ep09_Script_v2.1.md; code and SQL panels labelled 'Illustrative, confirm for your release'; worked sizing cards labelled as synthetic planning values; fixes listed in PeerReview_MAS92_Ep09_v1.0.md."
clearance: public
title: MAS92_Ep09 scene-cue script v3.1 (Visual Standard v3)
source: MAS92_Ep09_Script_v2.1.md (narration taken from it word for word; Drive id in INDEX_PeerReview_Mark_MAS92_v1.0.md)
standard: SCAITECHS Video Visual Standard v3.0 (Google Doc 1BIXWjKjfh6n6vQV9igEocVCNI_J-6vxtkxPTyZ2a8DI)
style_reference: MAS92_Ep03_SceneCues_v3.0.md (Drive 1n43EXg1inRGZGlRQnsbHjkm69FbmneID), hand-built pilot
job: Job Queue D1 (day-run worker), 21 Dec 2026
author: Flavio Negri
method: "Automated pre-pass (gen_cues.py) used as a scaffold, then hand-built cue by cue from the script's own facts (pilot style); checked with j09_validate.py (presenter Mark). Narration is taken from the source by tool, never retyped. Stored as a new file; the source script is not changed. The Gemini visual rubric and the Claude frame check still apply before render."
review: "Hand-built after an automated pre-pass. Every ON SCREEN brief of the source is used, including the worked calculation cards line by line; [ADA ON SCREEN] slots become [MARK ON SCREEN]. All figures are the script's synthetic estate. OPEN POINT - Mark's first spoken line still says "I'm Ada"; narration is word for word, so a script revision is needed before recording."
---

# Sizing Maximo Application Suite 9.2 on AWS: From Measured Users to Nodes, Database and Storage

**Series:** Moving to Maximo Application Suite 9.2 (scene-cue v3.0 of script v2.0). No episode numbers on screen: series pointers use episode titles only.
**Area:** Area 2, Solution Architecture, Migration and Modernisation. **Presenter:** Mark (AI-generated presenter, labelled as AI on screen). **Narration voice:** Mark, Gemini Charon (Flash TTS, free tier); Mark's lines are the same voice on camera.
**Challengers:** [FRENCH CHALLENGER] (young French man, provisional voice Gemini Puck) and [SPANISH CHALLENGER] (young Spanish woman, provisional voice Gemini Leda). Names not approved. First challenger in this episode: [FRENCH CHALLENGER] (J13 allocation); the two then alternate.
**Accent colour:** IBM Maximo blue #1F5FBF (light #5B8FE0). Technology tokens where items are compared: DB2 = Maximo blue, ORACLE = #C62828, SQL SERVER and items with no area colour = slate #8A99AD; Azure = #0078D4 outline only, AWS = #FF9900 outline only (no logos). Background deep navy #0B1726, off-white #F5F7FA. Fonts Inter / JetBrains Mono. Icons Lucide, 2 px line.
**Format:** long, 16:9 master 1920x1080. Short and reel are cut later from this scene plan.

## How to read this file

- Spoken lines are unchanged from script v2.0. Speaker labels: `NARRATION` = Mark's voice-over; `ADA` lines become `MARK`; `CHALLENGER` / `QUESTION` lines become `[FRENCH CHALLENGER]` or `[SPANISH CHALLENGER]`.
- Cues are on their own line in double square brackets (Standard 3.2) and are stripped before TTS. A scene cue opens a scene that lasts until the next scene cue. `[[+ ...]]` is a build step aligned to the first word after it. Where a cue line splits a sentence, the sentence is spoken as one.
- Keys: `id`; `text` on-screen text (max 7 words a line, max 3 lines); `motion`; `beats` in-scene changes in seconds from scene start; `hold` silent seconds at scene start; `pip` presenter picture-in-picture; `slot` presenter slot; `photo` / `broll` asset brief; `kw` stock search keywords; `src` licence-safe source; `sfx`; `illustrative=true` for numbers the script does not source; `tag="Synthetic example"` on every scenario; `est` estimated time (stamped by the validator at 145 words a minute). Data payloads for charts, matrices, code and counters are in the YAML block at the end, keyed by scene id.
- **Asset policy for every photo and B-roll brief (Standard 3.4):** Pexels, Pixabay or Unsplash only; log URL, author, licence and download date in assets/manifest.csv. No brand logos or trademarks, no recognisable people in endorsing or sensitive contexts, nothing that shows a real client site or name, no editorial-only images, no AI images that imitate product screens. Every photo moves (Ken Burns 100 to 108% or a gentle pan).
- Organisations named in scenarios are synthetic and carry the on-screen tag "Synthetic example"; no client names. Product names in full (Maximo Application Suite, never the abbreviation); ORACLE, DB2 and SQL SERVER in capitals on screen.
- Chapter bar on every frame except the title slide, full-frame presenter open and close, and end card. Chapter wipe = 0.6 s Maximo-blue wipe with whoosh.

---

## 0. Title and series banner

[[T01 hook_burst | id=S01 | text="Show every multiplication." | broll="Full-bleed B-roll: calculator and pencil over printed tables, slow push-in, hands only" | kw="calculator pencil tables; calculating desk" | src="Pexels or Pixabay video" | motion="B-roll push-in from frame 1; words punch in; a 'x' operator icon pops at 2.4 s" | beats=0.8;1.6;2.4;3.2 | sfx=whoosh | est="0:00.0-0:03.7 (4 s)"]]
**NARRATION:** Moving to Maximo Application Suite nine point two.
[[TS title_slide | id=S02 | text="Sizing Maximo Application Suite 9.2 on AWS" | series="Moving to Maximo Application Suite 9.2" | subtitle="From measured users to nodes, database and storage" | motion="house-style title slide; elements slide in staggered 0.1 s; SCAITECHS logo" | beats=1.2;2.4 | est="0:03.7-0:06.6 (3 s)"]]
Sizing Maximo Application Suite nine point two
[[KT kinetic | id=S03 | text="On AWS." | motion="word punches in with an orange outline" | beats=0.8 | est="0:06.6-0:08.3 (2 s)"]]
on A W S.

---

## 1. Why sizing goes wrong

[[CW chapter_wipe | id=S04 | chapter=1 | text="Chapter 1 - Why sizing goes wrong" | hold=0.6 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | est="0:08.3-0:08.9 (1 s)"]]
[[T02 presenter | id=S05 | slot=[MARK ON SCREEN] | layout=split, Mark left, standing by the desk, tablet in hand; right half: a licence report turning into a node count | lower_third="Mark, AI presenter, SCAITECHS Academy + AI-presenter label (4 s)" | text="Mistakes made in the first fortnight" | motion="camera zooms from full body to close-up; on the right: licence report -> x rule of thumb -> node count, each step stamped 'not measured'" | beats=0.5;2.0;4.0 | est="0:08.9-0:29.5 (21 s)"]]
**MARK:** I'm Mark, an AI-generated presenter.
[[+ step=2 | motion="highlight moves to the element just named; next label slides in"]]
Most sizing mistakes are made in the first fortnight.
[[+ step=3 | text="Named users x rule of thumb = node count?"]]
Someone copies the number of named users from
[[+ step=4 | motion="highlight moves to the element just named; next label slides in"]]
a licence report, multiplies it by a rule
[[+ step=5 | motion="highlight moves to the element just named; next label slides in"]]
of thumb, and turns it into a node
[[+ step=6 | motion="highlight moves to the element just named; next label slides in"]]
count before anyone has looked at what the
[[+ step=7 | motion="highlight moves to the element just named; next label slides in"]]
system actually does.

[[T07 comparison | id=S06 | text="Two outcomes" | left="Oversized cluster" | right="Undersized database" | rows="Half the nodes greyed out: twice the size it needs / gauge pinned red under 'Month-end': out of I/O on the first close" | motion="two panels slide in side by side; left nodes grey out; right gauge swings to red" | beats=1.5;3.0 | est="0:29.5-0:40.7 (11 s)"]]
**NARRATION:** The result is either a cluster twice the size it needs to be,
[[+ step=2 | motion="highlight moves to the element just named; next label slides in"]]
or a database that runs out of I/O on the first month-end.
[[T14 timeline | id=S07 | text="One synthetic estate, end to end" | steps="Measurement; Pods; Nodes; Database; Storage" | motion="line draws; milestones pop as named; 'every multiplication on screen' tag" | beats=1.5;3.0 | est="0:40.7-0:49.0 (8 s)"]]
Today we follow one synthetic estate from measurement to nodes, database and storage, and we show every multiplication on screen.

[[T15 challenger | id=S08 | who=[FRENCH CHALLENGER] | text="Can't I just use IBM's sizing figures?" | voice="Gemini Puck (provisional)" | motion="avatar chip slides in from the right with speech bubble; music dips" | est="0:49.0-0:53.5 (5 s)"]]
**[FRENCH CHALLENGER]:** Can't I just use IBM's sizing figures and be done?

[[T03 pip | id=S09 | pip=Mark | main="IBM reference figures card stamped 'for reference only'; an input slot labelled 'peak concurrent users, measured on your system' clicks into it" | text="Feed them the right input" | motion="Mark PiP lower right; input card slides into the slot" | est="0:53.5-1:00.5 (7 s)"]]
**MARK:** Use them, but feed them the right input. IBM's own figures are published for reference only,
[[PH photo | id=S10 | text="Start from peak concurrent users, measured" | photo="Full-bleed: busy office at a peak hour, faces not identifiable, screens blurred" | kw="busy office desks screens blurred; office peak hour" | src="Pexels or Unsplash" | motion="Ken Burns 100 to 106%; caption lower left" | est="1:00.5-1:07.2 (7 s)"]]
and they only work if you start from peak concurrent users measured on your own system.

---

## 2. Measure before you size

[[CW chapter_wipe | id=S11 | chapter=2 | text="Chapter 2 - Measure before you size" | hold=0.6 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | est="1:07.2-1:07.8 (1 s)"]]
[[T05 migration_path | id=S12 | text="The sizing flow" | steps="Measure; Translate; Size the database; Measure again" | motion="flow chevrons draw; 'Measure' box lights up; token waits on it" | beats=1.5 | est="1:07.8-1:13.1 (5 s)"]]
**NARRATION:** A baseline is a set of measurements taken over a defined window.
[[T13 checklist | id=S13 | text="Three baseline rules" | items="A full business cycle (a month at least, incl. month-end); 1 to 15 minute intervals (hourly hides bursts); Label every peak with its business cause" | motion="rule cards appear one by one; tick draws on as spoken; a sparkline shows hourly average vs 5-minute bursts on rule 2" | sfx=tick | est="1:13.1-1:32.6 (19 s)"]]
Three rules make it useful. Capture a full business cycle, a month at least, including month-end.
[[+ step=2 | text="1 to 15 minute intervals"]]
Capture at one to fifteen minute intervals, because hourly averages hide the bursts that cause time-outs.
[[+ step=3 | text="Label every peak"]]
And label every peak with its business cause, or you will size the wrong tier.

[[T06 matrix | id=S14 | text="Each measurement drives one part" | cols="Measurement; Drives" | rows="Peak concurrent users; Heavy-application share; Cron instances and overlap; Integration messages per hour; Report runs per hour; Database CPU, memory, IOPS, data size; Attachments and growth" | motion="baseline table builds row by row; each 'drives' cell (ui bundle, users per pod, cron bundle, mea bundle, report bundle, database class and storage, shared storage) lights as named" | beats=1.0;2.0;3.0 | est="1:32.6-1:47.9 (15 s)"]]
**NARRATION:** Each measurement drives one part of the design. Concurrent users drive the user interface pods. Cron,
[[+ step=2 | motion="highlight moves to the element just named; next label slides in"]]
integration and report activity drive their own bundles. Database CPU, memory and I/O drive the instance class and storage.

[[PH photo | id=S15 | text="Synthetic medium estate: 600 peak users, 30% heavy, DB2" | tag="Synthetic example" | photo="Full-bleed: maintenance planner's desk with work-order printouts, face not shown" | kw="planner desk printouts; maintenance planning desk" | src="Pexels or Unsplash" | motion="Ken Burns pan; input card slides up: 600 peak concurrent (P95); 30% heavy; cron 2, mea 2, report 2, standalonejms 1; DB2 host 16 vCPU at 55%; 64 GiB in use; 900 GiB data; 6,000 IOPS / 180 MiB/s; footer 'Synthetic estate. Illustrative figures.'" | est="1:47.9-2:00.3 (12 s)"]]
**NARRATION:** Here is the estate we'll size: six hundred peak concurrent users, thirty per cent of them heavy users in work orders and scheduling,
[[+ step=2 | motion="highlight moves to the element just named; next label slides in"]]
on a D B two database.
[[KT kinetic | id=S16 | text="Measured, not assumed." | motion="words stack; ruler icon" | sfx=tick | est="2:00.3-2:04.0 (4 s)"]]
Every number on this card was measured, not assumed.

---

## 3. Sizing each Manage bundle

[[CW chapter_wipe | id=S17 | chapter=3 | text="Chapter 3 - Sizing each Manage bundle" | hold=0.6 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | est="2:04.0-2:04.6 (1 s)"]]
[[T04 architecture | id=S18 | text="Manage server bundles" | motion="six bundle tiles appear as named: ui, cron, mea, report, standalonejms, all; the 'all' tile carries 'Development and small test only'" | beats=1.5;3.0;4.5 | est="2:04.6-2:22.4 (18 s)"]]
**NARRATION:** Maximo Manage lets you split the work into server bundles: user interface, cron, integration, reports and a stand-alone message server.
[[+ step=2 | motion="highlight moves to the element just named; next label slides in"]]
Size each one from its own measurement, not from one blended number.
[[+ step=3 | text="all: development and small test only"]]
The all-in-one bundle is for development and small test environments.

[[T09 chart | id=S19 | text="Users per ui pod: IBM reference ranges" | motion="two range bars draw: standard 50 to 75, heavy 30 to 40; mid-point markers drop at 60 and 35 and glow blue; footnote 'replace with your load-test figures'" | beats=1.5;3.0 | est="2:22.4-2:39.3 (17 s)"]]
**NARRATION:** For the user interface, IBM's performance team publishes reference ranges of fifty to seventy-five users per pod for a standard workload,
[[+ step=2 | motion="highlight moves to the element just named; next label slides in"]]
and thirty to forty for heavy work order or scheduler use. We plan with the mid-points: sixty and thirty-five.

[[T12 code | id=S20 | text="ui replicas, worked" | lang=text | motion="calculation card; lines appear one at a time as spoken; result 15 highlights blue and holds" | beats=1.5;3.0;4.5;6.0 | label="Synthetic estate: illustrative planning values" | est="2:39.3-2:56.3 (17 s)"]]
**NARRATION:** Four hundred and twenty standard users need seven pods. A hundred and eighty heavy users need just over five.
[[+ step=2 | text="12.14 -> 13; spare 1.3 -> 2"]]
Twelve point one four rounds up to thirteen, and ten per cent spare rounds up to two.
[[+ step=3 | text="ui replicas = 15" | motion="result line highlights blue"]]
Fifteen user interface pods.

[[T15 challenger | id=S21 | who=[SPANISH CHALLENGER] | text="Fifteen pods for 600 users? A lot!" | voice="Gemini Leda (provisional)" | motion="avatar chip slides in from the left; speech bubble; music dips" | est="2:56.3-3:01.2 (5 s)"]]
**[SPANISH CHALLENGER]:** Fifteen pods for six hundred users? That sounds like a lot.

[[T09 chart | id=S22 | pip=Mark | text="30% of users take almost half the pods" | motion="Mark PiP lower right; donut fills: users 70/30 on the outer ring, pods 7.00 vs 5.14 on the inner ring; heavy slice pulses" | beats=1.5;3.0 | est="3:01.2-3:13.6 (12 s)"]]
**NARRATION:** Heavy users are the reason. Thirty per cent of the users take almost half the pods. Measure that share honestly;
[[+ step=2 | motion="highlight moves to the element just named; next label slides in"]]
it moves the answer more than any other input.
[[T08 metric | id=S23 | text="22 Manage pods" | motion="counter stacks: ui 15 + cron 2 + mea 2 + report 2 + standalonejms 1 = 22; total ticks up" | beats=1.0;2.0 | sfx=tick | est="3:13.6-3:21.1 (7 s)"]]
Add the other bundles from their own baselines, two cron, two integration, two report and one message server,
[[PH photo | id=S24 | text="Twenty-two Manage pods" | photo="Full-bleed: neat rows of shipping containers from above, no logos" | kw="shipping containers aerial; container rows" | src="Pexels or Pixabay" | motion="slow aerial drift; caption lower left" | est="3:21.1-3:24.0 (3 s)"]]
and the estate runs twenty-two Manage pods.

---

## 4. From pods to worker nodes

[[CW chapter_wipe | id=S25 | chapter=4 | text="Chapter 4 - From pods to worker nodes" | hold=0.6 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | est="3:24.0-3:24.6 (1 s)"]]
[[T04 architecture | id=S26 | text="Red Hat OpenShift Service on AWS" | motion="hosted control plane cloud at the top; worker machine pools in three Availability Zones; Manage pods drop in as blue squares; each square tagged '2 vCPU, 8 GiB'" | beats=1.5;3.0 | est="3:24.6-3:44.0 (19 s)"]]
**NARRATION:** The pods run on Red Hat OpenShift Service on A W S, Rosa for short.
[[+ step=2 | motion="highlight moves to the element just named; next label slides in"]]
Pods are placed on worker nodes by their requests, so we plan each Manage pod at two virtual CPUs and eight gigabytes,
[[+ step=3 | motion="highlight moves to the element just named; next label slides in"]]
close to what it really uses in steady state.

[[T12 code | id=S27 | text="From requests to gross capacity" | lang=text | motion="calculation card; lines appear one at a time; result holds 5 s" | beats=1.5;3.0;4.5;6.0 | label="Synthetic estate: illustrative planning values" | est="3:44.0-4:17.1 (33 s)"]]
**NARRATION:** Twenty-two pods ask for forty-four virtual CPUs and a hundred and seventy-six gigabytes.
[[+ step=2 | text="+ foundation 12 vCPU, 48 GiB = 56 vCPU, 224 GiB"]]
Then add the foundation: the suite core, MongoDB, the licensing service,
[[+ step=3 | motion="highlight moves to the element just named; next label slides in"]]
and the OpenShift platform components that run on workers when the control plane is hosted. That brings us to fifty-six and two hundred and twenty-four.
[[+ step=4 | text="/ 0.63 = 88.89 vCPU, 355.56 GiB"]]
Only about ninety per cent of a node can be allocated, and we plan to run at seventy per cent of that,
[[+ step=5 | motion="highlight moves to the element just named; next label slides in"]]
so we divide by nought point six three.

[[T07 comparison | id=S28 | text="Match the family to the pod ratio" | cols="Family; vCPU : GiB; Use" | rows="m6i, m7i, m6a, m7a / 1 : 4 / Manage bundles; r6i, r7i / 1 : 8 / in-cluster DB2 and MongoDB" | motion="instance family table slides in; then node calculation appears below: m6i.4xlarge 16 vCPU, 64 GiB; CPU 5.56 -> 6; memory 5.56 -> 6; +1 spare = 7" | beats=1.5;3.0;4.5 | est="4:17.1-4:29.9 (13 s)"]]
**NARRATION:** On M six I, four X large nodes, sixteen virtual CPUs and sixty-four gigabytes each,
[[+ step=2 | motion="highlight moves to the element just named; next label slides in"]]
both CPU and memory give five point five six, so six nodes, plus one spare.
[[T08 metric | id=S29 | text="7 worker nodes" | motion="counter ticks to 7; CPU and memory bars meet at exactly 5.56 with a green 'agree' tick" | beats=1.0;2.0 | sfx=tick | est="4:29.9-4:40.2 (10 s)"]]
Seven worker nodes. Notice that CPU and memory agree exactly. That's what happens when the pod ratio, one to four, matches the node family ratio.
[[KT kinetic | id=S30 | text="Mismatch: pay for unusable capacity." | motion="half-empty node icon; words stack" | sfx=tick | est="4:40.2-4:44.4 (4 s)"]]
Mismatch them and you pay for capacity nobody can use.

[[T15 challenger | id=S31 | who=[FRENCH CHALLENGER] | text="Can the autoscaler handle peaks instead?" | voice="Gemini Puck (provisional)" | motion="avatar chip slides in from the right; speech bubble; music dips" | est="4:44.4-4:48.5 (4 s)"]]
**[FRENCH CHALLENGER]:** Can I let the autoscaler deal with peaks instead?

[[T11 pitfall | id=S32 | pip=Mark | text="Pitfall: autoscaling ui pods" | fix="Fix: replicas are a planned setting; node autoscaling only for planned changes and failures" | motion="Mark PiP lower right; a scale-in arrow disconnects user icons; card flips to blue 'Fix'" | beats=2.0 | est="4:48.5-4:54.7 (6 s)"]]
**MARK:** Not for user interface pods. Manage sessions are stateful, and scaling in disconnects users.
[[PH photo | id=S33 | text="Replicas: a planned setting" | photo="Full-bleed: technician's hand adjusting a control dial, close-up" | kw="hand adjusting dial; control knob close up" | src="Pexels or Unsplash" | motion="Ken Burns 100 to 107%" | est="4:54.7-5:02.6 (8 s)"]]
Treat replicas as a planned setting, and use node autoscaling only to give room for planned changes and failures.

---

## 5. Losing a zone, keeping the service

[[CW chapter_wipe | id=S34 | chapter=5 | text="Chapter 5 - Losing a zone, keeping the service" | hold=0.6 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | est="5:02.6-5:03.2 (1 s)"]]
[[T02 presenter | id=S35 | slot=[MARK ON SCREEN] | layout=full frame, Mark seated at the meeting table | text="One node is not one zone" | motion="gentle push-in; keyword types under Mark" | beats=1.0;3.0 | est="5:03.2-5:13.1 (10 s)"]]
**MARK:** One spare node protects you from losing one node. It doesn't protect you from losing an Availability Zone. That needs a second check.

[[T04 architecture | id=S36 | text="Remove the biggest zone" | motion="three zone columns: Zone A 3 nodes, Zone B 2, Zone C 2; Zone A turns grey and is crossed out; four nodes remain glowing" | beats=1.5;3.0 | est="5:13.1-5:23.4 (10 s)"]]
**NARRATION:** Spread the seven nodes three, two and two. Remove the biggest zone. Four nodes remain: sixty-four virtual CPUs and two hundred and fifty-six gigabytes.
[[T12 code | id=S37 | text="Zone loss check" | lang=text | motion="calculation card; lines appear; result 'pass, narrowly' highlights amber with '1.8 vCPU and 7.1 GiB to spare'" | beats=1.5;3.0;4.5 | label="Synthetic estate: illustrative planning values" | est="5:23.4-5:39.1 (16 s)"]]
A zone failure is a short, accepted period of high load,
[[+ step=2 | motion="highlight moves to the element just named; next label slides in"]]
so we drop the seventy per cent target and only divide by nought point nine.
[[+ step=3 | motion="highlight moves to the element just named; next label slides in"]]
We need sixty-two point two and two hundred and forty-eight point nine.
[[KT kinetic | id=S38 | text="Pass, by two vCPUs." | motion="words punch in; narrow green bar" | sfx=tick | est="5:39.1-5:42.4 (3 s)"]]
It passes, by less than two virtual CPUs.

[[PH photo | id=S39 | text="A transport operator: upgrade stalls at 80%" | tag="Synthetic example" | photo="Full-bleed: railway signal gantry at dusk, no logos" | kw="railway signals dusk; signal gantry" | src="Pexels or Pixabay" | motion="Ken Burns pan; scenario card slides up: three nodes, one per zone, planned at 92% of requests" | est="5:42.4-5:49.5 (7 s)"]]
**NARRATION:** In one synthetic example, a team ran exactly three nodes at ninety-two per cent of requests.
[[T14 timeline | id=S40 | text="How the window ran out" | steps="First node drains; New node arrives in the wrong zone; Pods stay pending; Maintenance window runs out" | motion="timeline draws; milestones pop; a progress bar stalls at 80%; window clock runs out in red" | beats=1.5;3.0;4.5 | est="5:49.5-6:04.8 (15 s)"]]
During an OpenShift upgrade the first node drained, the new node arrived in the wrong zone, pods stayed pending, and the maintenance window ran out.
[[+ step=2 | text="Fix: two nodes per zone, planned at 70%" | motion="node pairs slide into each zone; bar turns green"]]
The fix was two nodes per zone, planned at seventy per cent.

---

## 6. Sizing the DB2 database

[[CW chapter_wipe | id=S41 | chapter=6 | text="Chapter 6 - Sizing the DB2 database" | hold=0.6 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | est="6:04.8-6:05.4 (1 s)"]]
[[T13 checklist | id=S42 | text="The database method" | items="CPU = vCPU x P95 use x 1.2 safety x growth; Memory = memory in use x 1.2 / 0.7; Storage = data x growth x 1.3; Growth: 10% a year for 3 years = 1.1^3 = 1.331" | motion="method lines appear one by one; ticks draw on" | sfx=tick | est="6:05.4-6:21.1 (16 s)"]]
**NARRATION:** The database method is the same for every engine. Measured use, times a safety factor of one point two, times growth.
[[+ step=2 | motion="highlight moves to the element just named; next label slides in"]]
We assume ten per cent growth a year for three years: one point three three one.

[[T12 code | id=S43 | text="DB2 sizing, worked" | lang=text | motion="calculation card; vCPU, memory, class, storage and IOPS lines appear one at a time as spoken; results hold 5 s" | beats=1.5;3.0;4.5;6.0 | label="Synthetic estate: illustrative planning values" | est="6:21.1-6:50.0 (29 s)"]]
**NARRATION:** Sixteen virtual CPUs at fifty-five per cent is eight point eight busy. With safety and growth, fourteen.
[[+ step=2 | text="Memory 64 -> 109.7 GiB; class db.r6i.4xlarge"]]
Memory in use of sixty-four gigabytes becomes a hundred and nine point seven once we leave thirty per cent for the operating system and
[[+ step=3 | motion="highlight moves to the element just named; next label slides in"]]
agents. R six I, four X large covers both.
[[+ step=4 | text="Storage 1,558 GiB; 10,382 IOPS; 312 MiB/s"]]
Storage grows to fifteen hundred and fifty-eight gigabytes, and peak I/O to about ten thousand four hundred eye-ops.

[[T15 challenger | id=S44 | who=[SPANISH CHALLENGER] | text="So that's the database done?" | voice="Gemini Leda (provisional)" | motion="avatar chip slides in from the left; speech bubble; music dips" | est="6:50.0-6:52.5 (2 s)"]]
**[SPANISH CHALLENGER]:** So that's the database done?

[[T11 pitfall | id=S45 | text="Amazon RDS for DB2 Standard Edition: largest db.r6i class is 4xlarge" | fix="Options when growth arrives: db.r7i (Standard, up to 8xlarge) or Advanced Edition (licence change)" | motion="red-bordered warning card; estate marker lands exactly on the ceiling line; card flips to show the two options" | beats=2.0;4.0 | est="6:52.5-7:12.8 (20 s)"]]
**NARRATION:** Not quite. On Amazon R D S for D B two Standard Edition,
[[+ step=2 | motion="highlight moves to the element just named; next label slides in"]]
four X large is the largest R six I class on offer. This estate lands exactly on the ceiling.
[[+ step=3 | motion="highlight moves to the element just named; next label slides in"]]
Any further growth means a newer class or a different edition, and that's a licence conversation.
[[KT kinetic | id=S46 | text="Find the ceiling at sizing time." | motion="words stack; ceiling line drawn above them" | sfx=tick | est="7:12.8-7:17.3 (5 s)"]]
Find it at sizing time, not at the first capacity alarm.
[[PH photo | id=S47 | text="IBM support for Amazon RDS for DB2: confirm in writing" | photo="Full-bleed: signed contract pages with a pen, top-down, text unreadable" | kw="contract pen signing; signed papers" | src="Pexels or Unsplash" | motion="Ken Burns 100 to 106%; amber 'to confirm' stamp" | est="7:17.3-7:28.9 (12 s)"]]
And note that IBM's support for Amazon R D S for D B two as the Manage database is still to be confirmed in
[[+ step=2 | motion="highlight moves to the element just named; next label slides in"]]
writing for your release.

---

## 7. Storage thresholds that bite

[[CW chapter_wipe | id=S48 | chapter=7 | text="Chapter 7 - Storage thresholds that bite" | hold=0.6 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | est="7:28.9-7:29.5 (1 s)"]]
[[T09 chart | id=S49 | text="gp3 baseline on Amazon RDS for DB2" | motion="step chart draws: below 400 GiB 3,000 IOPS / 125 MiB/s; from 400 GiB 12,000 IOPS / 500 MiB/s; a marker at 350 GiB sits on the low step and pulses" | beats=1.5;3.0 | est="7:29.5-7:46.0 (17 s)"]]
**NARRATION:** Storage on A W S has thresholds, and they differ by engine. On Amazon R D S for D B two,
[[+ step=2 | motion="highlight moves to the element just named; next label slides in"]]
G P three gives three thousand eye-ops below four hundred gigabytes, and twelve thousand from four hundred upwards.

[[PH photo | id=S50 | text="A housing maintenance organisation: first month-end" | tag="Synthetic example" | photo="Full-bleed: row of terraced houses on a grey day, no signage" | kw="terraced houses street; housing row" | src="Pexels or Unsplash" | motion="Ken Burns pan; scenario card slides up: 310 GiB database, 350 GiB allocated" | est="7:46.0-7:53.1 (7 s)"]]
**NARRATION:** In a synthetic example, a team allocated three hundred and fifty gigabytes to keep a margin.
[[T08 metric | id=S51 | text="Screens 20 to 30 s. Volume flat at 3,000 IOPS." | motion="response counter ticks to 30 s in red; IOPS line stays flat at 3,000; then 450 GiB allocated and the IOPS counter jumps to 12,000" | beats=1.5;3.0;4.5 | sfx=tick | est="7:53.1-8:12.1 (19 s)"]]
On the first month-end, cron and close reports ran together and screens took half a minute. The volume sat flat at three thousand eye-ops.
[[+ step=2 | text="450 GiB allocated -> 12,000 IOPS baseline"]]
Moving to four hundred and fifty fixed it. Size I/O to the peak window, and know the threshold for your engine.

[[T06 matrix | id=S52 | text="Instance storage limits" | cols="EBS baseline MB/s; IOPS; Covers 312 MiB/s, 10,382 IOPS?" | rows="r6i.2xlarge; r6i.4xlarge" | motion="grid builds row by row; 2xlarge borderline amber; 4xlarge tick in blue" | beats=1.5;3.0 | est="8:12.1-8:32.8 (21 s)"]]
**NARRATION:** There's a second ceiling: the instance itself. Every class has its own storage bandwidth limit,
[[+ step=2 | motion="highlight moves to the element just named; next label slides in"]]
and small classes only reach their maximum in short bursts. Size month-end against the baseline figure.
[[+ step=3 | motion="highlight moves to the element just named; next label slides in"]]
Our estate needs about three hundred and twelve megabytes a second, comfortably inside the four X large baseline.

[[T04 architecture | id=S53 | text="Attachments on Amazon EFS" | motion="Manage pods in three zones connect to one Amazon EFS Regional file system; 'Elastic throughput' badge; a credit meter labelled 'Bursting' drains during a bulk load and is crossed out; database cylinder with a red bar 'never on EFS'" | beats=1.5;3.0;4.5 | est="8:32.8-8:43.9 (11 s)"]]
**NARRATION:** For attachments, use Amazon E F S with elastic throughput and a regional file system.
[[+ step=2 | motion="highlight moves to the element just named; next label slides in"]]
Bursting mode can run out of credits during a bulk load.
[[T12 code | id=S54 | text="Attachments, sized" | lang=text | motion="calculation card types: 800 GiB + 15 GiB x 36 months = 1,340 GiB; warning line slides in red: never database data or active logs on EFS" | beats=1.5 | label="Synthetic estate: illustrative planning values" | est="8:43.9-8:47.7 (4 s)"]]
And never put database files on E F S.

---

## 8. Non-production and growth

[[CW chapter_wipe | id=S55 | chapter=8 | text="Chapter 8 - Non-production and growth" | hold=0.6 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | est="8:47.7-8:48.3 (1 s)"]]
[[T02 presenter | id=S56 | slot=[MARK ON SCREEN] | layout=full frame, Mark at the table, tablet raised | text="Size each environment for its purpose" | motion="Mark raises the tablet; slides return full screen after the first line" | beats=1.5 | est="8:48.3-8:58.6 (10 s)"]]
**MARK:** Non-production is often a third to a half of the bill, because it gets copied from production. Size each environment for its purpose instead.

[[T12 code | id=S57 | text="Non-production cluster, worked" | lang=text | motion="calculation card; lines appear one at a time; '6 nodes' then '5 nodes (shared MongoDB and licensing, to confirm)'" | beats=1.5;3.0;4.5 | label="Synthetic estate: illustrative planning values" | est="8:58.6-9:13.1 (14 s)"]]
**NARRATION:** Development, test and user acceptance together come to six nodes, against seven in production.
[[+ step=2 | motion="highlight moves to the element just named; next label slides in"]]
Sharing one MongoDB and one licensing service across the three, if IBM's support statement allows it, brings that to five.
[[T08 metric | id=S58 | text="Node hours: about -70%" | motion="node-hours counter drops by about 70% as a night band greys out on a 24-hour clock" | beats=1.0;2.0 | sfx=tick | est="9:13.1-9:19.3 (6 s)"]]
Scaling the pools down outside working hours cuts node hours by about seventy per cent.

[[T14 timeline | id=S59 | text="Year three" | steps="Users 600 x 1.08^3 = 756; ui 15.30 -> 16 + 2 = 18; Manage pods 25: 62 vCPU, 248 GiB; 98.4 / 16 = 6.15 -> 7 + 1 = 8 nodes" | motion="three-year line draws; milestones pop with the arithmetic; an eighth node slides in at year three" | beats=1.5;3.0;4.5 | est="9:19.3-9:32.5 (13 s)"]]
**NARRATION:** Now growth. At eight per cent more users a year, six hundred becomes seven hundred and fifty-six in year three.
[[+ step=2 | motion="highlight moves to the element just named; next label slides in"]]
Rerun the same steps and the cluster needs an eighth node.

[[T15 challenger | id=S60 | who=[FRENCH CHALLENGER] | text="Why not build eight nodes now, to be safe?" | voice="Gemini Puck (provisional)" | motion="avatar chip slides in from the right; speech bubble; music dips" | est="9:32.5-9:37.0 (5 s)"]]
**[FRENCH CHALLENGER]:** Then why not build eight nodes now, to be safe?

[[T07 comparison | id=S61 | pip=Mark | text="Grow what is hard to change" | cols="Easy to change; Hard to change" | rows="Example: add a node (minutes) / change a database class (failover); Size for: today plus margin / three years" | motion="Mark PiP lower right; two columns slide in; rows reveal as named" | beats=1.5;3.0 | est="9:37.0-9:43.2 (6 s)"]]
**NARRATION:** Because adding a node takes minutes, and changing a database class means a failover.
[[KT kinetic | id=S61b | text="Grow what's hard to change." | motion="database icon grows; node icon stays; words stack" | sfx=tick | est="9:43.2-9:48.2 (5 s)"]]
Grow what is hard to change; measure what is easy to change.
[[PH photo | id=S61c | text="Database: three years. Cluster: today plus margin." | photo="Full-bleed: construction foundations with rebar, wide shot, no people, no logos" | kw="building foundation rebar; construction foundation" | src="Pexels or Pixabay" | motion="Ken Burns 100 to 106%; caption: write down the year each component reaches its limit" | est="9:48.2-9:57.7 (10 s)"]]
Size the database for three years, size the cluster for today plus margin, and write down the year each component reaches its limit.
[[T10 risk_heatmap | id=S62 | text="Headroom stacked twice: 30 to 50% too big" | motion="four headroom layers (utilisation target, spare node, safety factor, growth) stack once in blue; then a ghost second stack grows in red labelled 'stacked twice: 30 to 50% too big'" | illustrative=true | beats=1.5;3.0;4.5 | est="9:57.7-10:09.3 (12 s)"]]
Apply each headroom layer once: utilisation target, spare node, safety factor and growth.
[[+ step=2 | motion="highlight moves to the element just named; next label slides in"]]
Stack them twice and the cluster ends up thirty to fifty per cent too big.

---

## 9. Close and end card

[[CW chapter_wipe | id=S63 | chapter=9 | text="Close" | hold=0.6 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | est="10:09.3-10:09.9 (1 s)"]]
[[T13 checklist | id=S64 | text="Three takeaways" | items="Measure concurrency, not licences; Do the arithmetic per bundle, per node, per zone; Record every ceiling and the year you'll hit it" | motion="summary card; each takeaway ticks as spoken; small summary table: 7 x m6i.4xlarge; db.r6i.4xlarge, 1,558 GiB gp3, Multi-AZ; EFS Regional, Elastic; footer 'Synthetic estate. Illustrative figures.'" | sfx=tick | est="10:09.9-10:21.1 (11 s)"]]
**NARRATION:** Measure concurrency, not licences.
[[+ step=2 | text="Per bundle, per node, per zone"]]
Do the arithmetic per bundle, per node and per zone.
[[+ step=3 | text="Record every ceiling and its year"]]
And record every ceiling with the year you expect to reach it.
[[T02 presenter | id=S65 | slot=[MARK ON SCREEN] | layout=full frame, call to action | text="scaitechs.com: three estates sized end to end" | next="Next in the series: pre-migration discovery, before you move to Maximo Application Suite 9.2" | motion="gentle push-in; website card slides in; series card (title only, no episode number) at 3.0 s" | beats=1.0;3.0;5.5 | est="10:21.1-10:39.7 (19 s)"]]
The full guide, with three estates sized end to end and the arithmetic for each, is on the Sky Tecks website.
[[+ step=2 | motion="highlight moves to the element just named; next label slides in"]]
Rerun every step there with your own measurements. Next in the series: pre-migration discovery,
[[+ step=3 | motion="highlight moves to the element just named; next label slides in"]]
before you move to Maximo Application Suite nine point two.

[[EC end_card | id=S66 | text="Flavio Negri, Director and Chief Architect, SCAITECHS LTD" | contact="info@scaitechs.com; UK landline (house end card)" | pointers="Sizing Maximo Application Suite 9.2 on Azure; Pre-Migration Discovery" | disclaimer="Indicative information only. Examples and figures are synthetic and are not IBM sizing figures. Validate with vendor documentation, your licence terms and your own load testing. SCAITECHS LTD accepts no responsibility for errors or for decisions based on this content." | ai_notice="Mark is an AI-generated presenter. The voice is synthetic." | motion="end card elements slide in staggered; music rises after the last word" | beats=1.5;3.0 | est="10:39.7-10:51.7 (12 s)"]]
**NARRATION:** Thanks for watching. The presenter and voice in this video are AI-generated. Examples and figures are synthetic;
[[+ step=2 | motion="highlight moves to the element just named; next label slides in"]]
always validate with the vendor's documentation and your own load testing.

---

## Data payloads (YAML, keyed by scene id)

```yaml
data:
  S14:   # T06, from the source brief
    rows:
      - ["Peak concurrent users", "ui bundle"]
      - ["Heavy-application share", "users per pod"]
      - ["Cron instances and overlap", "cron bundle"]
      - ["Integration messages per hour", "mea bundle"]
      - ["Report runs per hour", "report bundle"]
      - ["Database CPU, memory, IOPS, data size", "database class and storage"]
      - ["Attachments and growth", "shared storage"]
  S19:   # T09, from the script
    ranges:
      - {label: "Standard workload, users per pod", min: 50, max: 75, plan: 60}
      - {label: "Heavy work order or scheduler use", min: 30, max: 40, plan: 35}
  S20:   # T12, from the source brief
    code: |
      standard users  600 x 70% = 420      heavy users  600 x 30% = 180
      420 / 60 = 7.00 pods
      180 / 35 = 5.14 pods
      7.00 + 5.14 = 12.14  -> round up to 13
      spare  13 x 10% = 1.3 -> round up to 2
      ui replicas = 13 + 2 = 15
  S22:   # T09 donut, from the script
    outer: [{label: "Standard users", value: 70}, {label: "Heavy users", value: 30}]
    inner: [{label: "Standard pods", value: 7.00}, {label: "Heavy pods", value: 5.14}]
  S23:   # T08, from the script
    counters: [{label: ui, value: 15}, {label: cron, value: 2}, {label: mea, value: 2}, {label: report, value: 2}, {label: standalonejms, value: 1}, {label: "Manage pods", value: 22}]
  S27:   # T12, from the source brief
    code: |
      Manage requests   22 x 2 = 44 vCPU      22 x 8 = 176 GiB
      foundation        + 12 vCPU             + 48 GiB
      total requests    56 vCPU               224 GiB
      gross = requests / (0.9 allocatable x 0.7 target) = / 0.63
      56 / 0.63 = 88.89 vCPU                  224 / 0.63 = 355.56 GiB
  S28:   # T07, from the source brief
    columns: ["Family", "vCPU : GiB", "Use"]
    rows:
      - ["m6i, m7i, m6a, m7a", "1 : 4", "Manage bundles"]
      - ["r6i, r7i", "1 : 8", "in-cluster DB2 and MongoDB"]
    node_calc: ["m6i.4xlarge = 16 vCPU, 64 GiB", "CPU 88.89 / 16 = 5.56 -> 6", "Memory 355.56 / 64 = 5.56 -> 6", "+1 spare = 7 worker nodes"]
  S37:   # T12, from the source brief
    code: |
      nodes left  4 x (16 vCPU, 64 GiB) = 64 vCPU, 256 GiB
      need        56 / 0.9 = 62.2 vCPU     224 / 0.9 = 248.9 GiB
      result      pass, narrowly (1.8 vCPU and 7.1 GiB to spare)
  S43:   # T12, from the source brief
    code: |
      vCPU     16 x 0.55 = 8.80 -> x 1.2 = 10.56 -> x 1.331 = 14.06 vCPU
      memory   64 x 1.2 = 76.8 -> / 0.7 = 109.7 GiB
      class    db.r6i.4xlarge = 16 vCPU, 128 GiB  -> covers both
      storage  900 x 1.331 = 1,197.9 -> x 1.3 = 1,558 GiB
      IOPS     6,000 x 1.3 x 1.331 = 10,382      throughput 180 -> 312 MiB/s
  S49:   # T09 step chart, from the source brief
    steps:
      - {below_gib: 400, iops: 3000, mib_s: 125}
      - {from_gib: 400, iops: 12000, mib_s: 500}
    marker_gib: 350
  S51:   # T08, from the script (synthetic)
    counters:
      - {label: "Screen response at month-end", value: "20-30 s", colour: red}
      - {label: "Volume IOPS at 350 GiB", value: 3000}
      - {label: "Baseline IOPS at 450 GiB", value: 12000}
  S52:   # T06, from the source brief
    columns: ["EBS baseline MB/s", "IOPS", "Covers 312 MiB/s, 10,382 IOPS?"]
    rows:
      - {row: "r6i.2xlarge", mbps: 312.5, iops: 12000, covers: "borderline"}
      - {row: "r6i.4xlarge", mbps: 625, iops: 20000, covers: "yes"}
  S54:   # T12, from the source brief
    code: |
      attachments  800 GiB + 15 GiB x 36 months = 1,340 GiB
      -> Amazon EFS, Regional, Elastic throughput
      # never put database data or active logs on EFS
  S57:   # T12, from the source brief
    code: |
      Manage      3 + 8 + 14 = 25 vCPU        12 + 32 + 56 = 100 GiB
      foundation  (three instances + platform)  22 vCPU, 88 GiB
      total       47 vCPU, 188 GiB -> / 0.63 = 74.6 vCPU, 298.4 GiB
                  -> 5 nodes + 1 spare = 6 nodes
      sharing MongoDB and licensing (to confirm for your release): 5 nodes
  S59:   # T14, from the source brief
    steps:
      - "Users 600 x 1.08^3 = 756"
      - "ui 529.2 / 60 + 226.8 / 35 = 8.82 + 6.48 = 15.30 -> 16, + 2 spare = 18"
      - "Manage pods 18 + 7 = 25 -> 62 vCPU, 248 GiB"
      - "Gross 98.4 vCPU / 16 = 6.15 -> 7 + 1 spare = 8 nodes"
  S62:   # T10 used as a layered stack, qualitative; the 30 to 50% figure is the script's
    layers: ["Utilisation target", "Spare node", "Safety factor", "Growth"]
    stacked_twice: "30 to 50% too big"
```

## Self-check against Visual Standard v3 (generated by j09_validate.py) - v3.1 re-run, presenter Mark

| # | Rule (Visual Standard v3, long format) | Required | This file | Result |
|---|---|---|---|---|
| 1 | Narration identical to source (turns, order, words) | 0 differences | 36/36 turns, 0 differences | PASS |
| 2 | Speaker labels use presenter / [FRENCH or SPANISH CHALLENGER] | 0 | 0 legacy labels | PASS |
| 3 | Runtime (long 10 to 14.5 min) | 10:00 to 14:30 | 10:51.7 | PASS |
| 4 | Max seconds with no visual change | <= 12 s | 10.3 s (at 3:54.3) | PASS |
| 5 | Max static seconds in first 30 s | <= 4 s | 3.3 s | PASS |
| 6 | Hook: first visual + spoken line within 5 s | T01 at 0 s, speech < 5 s | T01 at 0.0 s; speech at 0.0 s | PASS |
| 7 | Title slide within 5 to 8 s of start, max 4 s | start <= 8 s, <= 4 s | 0:03.7 2.9 s | PASS |
| 8 | Animated diagrams that build (T04, T05, T10) | >= 4 | 6 | PASS |
| 9 | Animated charts or counters (T08, T09) | >= 3 | 7 | PASS |
| 10 | Photos or B-roll (licence-safe) | >= 6 | 9 | PASS |
| 11 | Code / SQL highlight panels (T12) | >= 2 | 6 | PASS |
| 12 | Comparison tables or matrices (T06, T07) | >= 2 | 5 | PASS |
| 13 | Timeline or process animations (T14) | >= 1 | 3 | PASS |
| 14 | Kinetic typography key points (KT) | >= 6 | 6 | PASS |
| 15 | Picture-in-picture presenter moments | >= 3 | 4 | PASS |
| 16 | Challenger question cards (T15) | >= 2 | 5 | PASS |
| 17 | Distinct layout templates (T01-T15) | >= 8 | 15 (T01, T02, T03, T04, T05, T06, T07, T08, T09, T10, T11, T12, T13, T14, T15) | PASS |
| 18 | Same template twice in a row (chapter wipes ignored) | 0 | 0 | PASS |
| 19 | Largest template share of runtime | < 25% | T12 17.3% | PASS |
| 20 | Visual changes per minute (worst minute) | >= 6 | 14 (average 19) | PASS |
| 21 | Max gap between pattern interrupts | <= 75 s | 46 s | PASS |
| 22 | Every scene on screen at least 1.5 s (no zero-length scenes) | 0 | 0 short | PASS |
| 23 | Kinetic typography scenes max 6 s | 0 | 0 over | PASS |
| 24 | Kinetic typography max 6 words on screen | 0 | 0 over | PASS |
| 25 | Full-bleed photo / B-roll per chapter (close excluded) | every content chapter | 8/8 chapters | PASS |
| 26 | Lint: product names in full, DB names in capitals | clean | clean | PASS |
| 27 | Lint: no retired names or unapproved challenger names | none | none | PASS |

### v3.1 status (peer review P3b, 21 Dec 2026)
- Resolved in v3.1: Mark introduces himself as Mark; spoken 'Episode nine' removed; members' area promise removed (pointer to the guide on the website kept); zone check margin shown exactly (1.8 vCPU, 7.1 GiB); worked cards labelled.
- Earlier OPEN POINT lines below are kept for history; where they conflict with this status, this status applies.

### Notes
- Every ON SCREEN brief of script v2.0 is used, including each worked calculation card (S06, S12, S14, S15, S18 to S20, S26 to S28, S36/S37, S39, S42, S43, S45, S49 to S54, S57, S59, S64, S66). Episode numbers in the source briefs are replaced by titles; ROSA is written in full.
- "Derived from narration" scenes: none.
- OPEN POINT for Flavio: Mark's first spoken line is "I'm Ada, an AI-generated presenter." It needs a script revision before recording (narration is word for word here).
- Script content point (not changed here): the close still says "Subscribers can download the sizing workbook from the members' area", a promise the other R01 scripts removed (R13). Nothing on screen repeats it.
