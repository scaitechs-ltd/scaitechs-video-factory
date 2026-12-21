---
peer_review: "v3.1, peer review P3b 21 Dec 2026: supersedes MAS92_Ep08_SceneCues_v3.0.md (1C_8GJm2OpIFL4VsiHAd6KutmY0WD21IZ). Narration matches MAS92_Ep08_Script_v2.3.md; code and SQL panels labelled 'Illustrative, confirm for your release'; worked sizing cards labelled as synthetic planning values; fixes listed in PeerReview_MAS92_Ep08_v1.0.md."
clearance: public
title: MAS92_Ep08 scene-cue script v3.1 (Visual Standard v3)
source: MAS92_Ep08_Script_v2.3.md (narration taken from it word for word; Drive id in INDEX_PeerReview_Mark_MAS92_v1.0.md)
standard: SCAITECHS Video Visual Standard v3.0 (Google Doc 1BIXWjKjfh6n6vQV9igEocVCNI_J-6vxtkxPTyZ2a8DI)
style_reference: MAS92_Ep03_SceneCues_v3.0.md (Drive 1n43EXg1inRGZGlRQnsbHjkm69FbmneID), hand-built pilot
job: Job Queue D1 (day-run worker), 21 Dec 2026
author: Flavio Negri
method: "Automated pre-pass (gen_cues.py) used as a scaffold, then hand-built cue by cue from the script's own facts (pilot style); checked with j09_validate.py (presenter Mark). Narration is taken from the source by tool, never retyped. Stored as a new file; the source script is not changed. The Gemini visual rubric and the Claude frame check still apply before render."
review: "Hand-built after an automated pre-pass. Every SCREEN card of the source is used; every number on screen is the script's own arithmetic (synthetic medium estate). Arithmetic panels show each step so viewers can check it. OPEN POINT - the first spoken line still says "I'm Ada"; narration is word for word, so a script revision is needed before Mark records it."
---

# Sizing Maximo Application Suite 9.2 on Azure

**Series:** Moving to Maximo Application Suite 9.2 (scene-cue v3.0 of script v2.2). No episode numbers on screen: series pointers use episode titles only.
**Area:** Area 2, Solution Architecture, Migration and Modernisation. **Presenter:** Mark (AI-generated presenter, labelled as AI on screen). **Narration voice:** Mark, Gemini Charon (Flash TTS, free tier); Mark's lines are the same voice on camera.
**Challengers:** [FRENCH CHALLENGER] (young French man, provisional voice Gemini Puck) and [SPANISH CHALLENGER] (young Spanish woman, provisional voice Gemini Leda). Names not approved. First challenger in this episode: [SPANISH CHALLENGER] (J13 allocation); the two then alternate.
**Accent colour:** IBM Maximo blue #1F5FBF (light #5B8FE0). Technology tokens where items are compared: DB2 = Maximo blue, ORACLE = #C62828, SQL SERVER and items with no area colour = slate #8A99AD; Azure = #0078D4 outline only, AWS = #FF9900 outline only (no logos). Background deep navy #0B1726, off-white #F5F7FA. Fonts Inter / JetBrains Mono. Icons Lucide, 2 px line.
**Format:** long, 16:9 master 1920x1080. Short and reel are cut later from this scene plan.

## How to read this file

- Spoken lines are unchanged from script v2.2. Speaker labels: `NARRATION` = Mark's voice-over; `ADA` lines become `MARK`; `CHALLENGER` / `QUESTION` lines become `[FRENCH CHALLENGER]` or `[SPANISH CHALLENGER]`.
- Cues are on their own line in double square brackets (Standard 3.2) and are stripped before TTS. A scene cue opens a scene that lasts until the next scene cue. `[[+ ...]]` is a build step aligned to the first word after it. Where a cue line splits a sentence, the sentence is spoken as one.
- Keys: `id`; `text` on-screen text (max 7 words a line, max 3 lines); `motion`; `beats` in-scene changes in seconds from scene start; `hold` silent seconds at scene start; `pip` presenter picture-in-picture; `slot` presenter slot; `photo` / `broll` asset brief; `kw` stock search keywords; `src` licence-safe source; `sfx`; `illustrative=true` for numbers the script does not source; `tag="Synthetic example"` on every scenario; `est` estimated time (stamped by the validator at 145 words a minute). Data payloads for charts, matrices, code and counters are in the YAML block at the end, keyed by scene id.
- **Asset policy for every photo and B-roll brief (Standard 3.4):** Pexels, Pixabay or Unsplash only; log URL, author, licence and download date in assets/manifest.csv. No brand logos or trademarks, no recognisable people in endorsing or sensitive contexts, nothing that shows a real client site or name, no editorial-only images, no AI images that imitate product screens. Every photo moves (Ken Burns 100 to 108% or a gentle pan).
- Organisations named in scenarios are synthetic and carry the on-screen tag "Synthetic example"; no client names. Product names in full (Maximo Application Suite, never the abbreviation); ORACLE, DB2 and SQL SERVER in capitals on screen.
- Chapter bar on every frame except the title slide, full-frame presenter open and close, and end card. Chapter wipe = 0.6 s Maximo-blue wipe with whoosh.

---

## 1. Size the workload, not the hardware

[[T01 hook_burst | id=S01 | text="Don't copy the old servers." | broll="Full-bleed B-roll: old server rack being slid out of a cabinet, hands only, no logos" | kw="server rack hands; old servers data centre" | src="Pexels or Pixabay video" | motion="B-roll push-in from frame 1; words punch in; a 'copy' icon is struck through at 2.4 s" | beats=0.8;1.6;2.4;3.2 | sfx=whoosh | est="0:00.0-0:03.7 (4 s)"]]
**NARRATION:** I'm Mark, an AI-generated presenter,
[[+ step=2 | motion="highlight moves to the element just named; next label slides in"]]
and this is
[[TS title_slide | id=S02 | text="Sizing Maximo Application Suite 9.2 on Azure" | series="Moving to Maximo Application Suite 9.2" | subtitle="Size the workload, show the arithmetic, prove it" | motion="house-style title slide; elements slide in staggered 0.1 s; SCAITECHS logo" | beats=1.2;2.4 | est="0:03.7-0:06.2 (2 s)"]]
Moving to Maximo Application Suite 9.2.
[[KT kinetic | id=S03 | text="The most common sizing mistake." | motion="words punch in; red underline sweep" | beats=1.0 | est="0:06.2-0:10.7 (5 s)"]]
The most common sizing mistake is to copy
[[+ step=2 | motion="highlight moves to the element just named; next label slides in"]]
the old servers.
[[CW chapter_wipe | id=S04 | chapter=1 | text="Chapter 1 - Size the workload, not the hardware" | hold=0.6 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | est="0:10.7-0:11.3 (1 s)"]]
[[T07 comparison | id=S05 | text="What was bought vs what's needed" | left="Old servers" | right="Workload" | rows="6 application servers on 4 eight-core machines / users, transactions, messages, reports, database I/O" | motion="left column slides in with server icons; red label 'what was bought'; right column slides in blue 'what's needed'" | beats=1.5;3.0 | est="0:11.3-0:19.2 (8 s)"]]
Six application servers on four eight-core machines tells
[[+ step=2 | motion="highlight moves to the element just named; next label slides in"]]
you what was bought,
[[+ step=3 | motion="highlight moves to the element just named; next label slides in"]]
but it doesn't tell you what's needed.

[[T13 checklist | id=S06 | text="Measure for at least four weeks" | items="Concurrent users; Transactions; Integration messages; Reports; Database input and output; Month end and known peaks" | motion="items tick one by one; a 4-week calendar strip fills underneath with month end highlighted" | sfx=tick | est="0:19.2-0:31.6 (12 s)"]]
**NARRATION:** Size from the workload instead: concurrent users,
[[+ step=2 | motion="highlight moves to the element just named; next label slides in"]]
transactions, integration messages, reports and database input and
[[+ step=3 | motion="highlight moves to the element just named; next label slides in"]]
output, measured for at least four weeks,
[[+ step=4 | motion="highlight moves to the element just named; next label slides in"]]
including month end and your known peaks.
[[T05 migration_path | id=S07 | text="The engine is fixed" | from="ORACLE; DB2; SQL SERVER" | to="ORACLE on Azure; DB2 on Azure; SQL SERVER on Azure" | motion="three straight lanes draw, each in its technology colour; no lane crosses" | beats=1.5;3.0 | est="0:31.6-0:46.1 (14 s)"]]
And remember the engine is already decided. The upgrade keeps the database platform, so an ORACLE estate goes to ORACLE on Azure,
[[+ step=2 | motion="highlight moves to the element just named; next label slides in"]]
a DB2 estate to DB2, and a SQL SERVER estate to SQL SERVER.

[[T15 challenger | id=S08 | who=[SPANISH CHALLENGER] | text="Can't we just run IBM's sizing calculator?" | voice="Gemini Leda (provisional)" | motion="avatar chip slides in from the left with speech bubble; music dips" | est="0:46.1-0:51.5 (5 s)"]]
**[SPANISH CHALLENGER]:** Can't we just run IBM's sizing calculator and be done with it?

[[T02 presenter | id=S09 | slot=[MARK ON SCREEN] | layout=split, Mark left, head fully in frame; right half: calculator and inputs table | lower_third="Mark, AI presenter, SCAITECHS Academy + AI-presenter label (4 s)" | text="Use it, and cross-check it" | motion="gentle push-in; calculator icon on the right with an inputs table feeding it" | beats=0.5;2.0 | est="0:51.5-1:00.1 (9 s)"]]
**NARRATION:** Use it, and cross-check it. A calculator needs good inputs, and the inputs are exactly what this episode is about.
[[PH photo | id=S10 | text="Synthetic medium estate. Planning values." | tag="Synthetic example" | photo="Full-bleed: engineer with a clipboard in a plant room, face not shown" | kw="engineer clipboard plant room; maintenance clipboard" | src="Pexels or Unsplash" | motion="Ken Burns 100 to 106%; caption: replace per-pod capacities with your own load test" | est="1:00.1-1:10.1 (10 s)"]]
Every figure you'll see is from a synthetic medium estate, and the per-pod capacities are planning values to replace with your own load test.

---

## 2. The inputs table

[[CW chapter_wipe | id=S11 | chapter=2 | text="Chapter 2 - The inputs table" | hold=0.6 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | est="1:10.1-1:10.7 (1 s)"]]
[[T06 matrix | id=S12 | text="One inputs table" | cols="Input; Source in IBM Maximo 7.6.1.2" | rows="Users by type and peak share; Mobile devices; Cron task minutes; Integration messages; Report runs; Database figures" | motion="grid builds row by row; source cells fill: login tracking, cron task history, message tracking, report usage log" | beats=1.0;2.0 | est="1:10.7-1:37.1 (26 s)"]]
**NARRATION:** Every number in the design should trace back to one row of a single inputs table. That means users by type,
[[+ step=2 | motion="highlight moves to the element just named; next label slides in"]]
how many are logged in at the peak, mobile devices, cron task minutes, integration messages, report runs, and the database figures.
[[+ step=3 | text="Login tracking; cron task history; message tracking; report usage log"]]
Most of it already sits in IBM Maximo 7.6.1.2: login tracking, cron task history, message tracking and the report usage log.

[[T09 chart | id=S13 | text="Peak concurrent users: 500" | motion="three stacked bars by user type (premium 40, base 900, limited 1,075) shrink to their peak-share slices; slices drop into a single total bar that counts up to 500" | beats=1.5;3.0;4.5 | est="1:37.1-1:54.1 (17 s)"]]
**NARRATION:** Here's the synthetic medium estate. There are forty premium users, nine hundred base users and just over a thousand limited users.
[[+ step=2 | motion="highlight moves to the element just named; next label slides in"]]
Multiply each group by its measured peak share and add them up, and you get five hundred concurrent users.

[[KT kinetic | id=S14 | text="Derive concurrency twice." | motion="words stack; '2x' badge pops" | sfx=tick | est="1:54.1-1:58.6 (5 s)"]]
**NARRATION:** Concurrency is the most sensitive input, so derive it twice.
[[T12 code | id=S15 | text="Little's law" | lang=text | motion="formula panel types in: sessions = logins per hour x session length; values slide in: 1,000 x 0.5 h = 500; result highlights blue and matches the bar from S13" | beats=1.5;3.0 | label="Synthetic estate: illustrative planning values" | est="1:58.6-2:10.6 (12 s)"]]
Little's law says concurrent sessions equal logins per hour times average session length. A thousand logins in the peak hour,
[[+ step=2 | motion="highlight moves to the element just named; next label slides in"]]
at half an hour each, gives five hundred again.
[[PH photo | id=S16 | text="Sampler disagrees? Check timeouts and the real peak" | photo="Full-bleed: hourglass on a desk beside a laptop, shallow focus" | kw="hourglass desk laptop; sand timer" | src="Pexels or Unsplash" | motion="Ken Burns 100 to 106%" | est="2:10.6-2:18.9 (8 s)"]]
If the session sampler disagrees, look for sessions ending by timeout, or a peak hour that isn't the real peak.

---

## 3. From users to pods

[[CW chapter_wipe | id=S17 | chapter=3 | text="Chapter 3 - From users to pods" | hold=0.6 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | est="2:18.9-2:19.5 (1 s)"]]
[[T04 architecture | id=S18 | text="Each bundle scales on its own" | motion="workloads on the left (browser users, mobile, cron, integration, reports) draw arrows to bundles on the right (ui, cron, mea, report) one to one" | beats=1.5;3.0 | est="2:19.5-2:31.9 (12 s)"]]
**NARRATION:** Maximo Manage runs in server bundles, and each bundle scales on its own. That's the most useful property for sizing,
[[+ step=2 | motion="highlight moves to the element just named; next label slides in"]]
because every workload you measured maps to one bundle.

[[T08 metric | id=S19 | text="300 devices -> 60 equivalent users" | motion="counter: 300 devices; x 80% syncing at shift start; x a quarter of a browser user's load; ticks down to 60" | beats=1.0;2.0;3.0 | sfx=tick | est="2:31.9-2:46.0 (14 s)"]]
**NARRATION:** Start with mobile, because it is the load most often forgotten. Three hundred devices, eighty per cent syncing at shift start,
[[+ step=2 | motion="highlight moves to the element just named; next label slides in"]]
at a quarter of a browser user's load, give sixty equivalent users.
[[T12 code | id=S20 | text="Pods per bundle, medium estate" | lang=text | motion="worksheet panel; ui line types: (500 + 60) / 50 = 11.2 -> 12 + 1 spare = 13; then cron, mea, report lines; total 20 highlights" | beats=2.0;4.0;6.0 | label="Synthetic estate: illustrative planning values" | est="2:46.0-3:22.8 (37 s)"]]
For the user interface bundle, five hundred and sixty users at fifty per pod is eleven point two, so twelve pods,
[[+ step=2 | motion="highlight moves to the element just named; next label slides in"]]
plus one spare for restarts, which makes thirteen.
[[+ step=3 | text="cron 2; mea 2; report 2"]]
Cron has a hundred and ten busy minutes in the peak hour, so it needs two pods.
[[+ step=4 | motion="highlight moves to the element just named; next label slides in"]]
Integration needs one pod for the messages and one more for resilience. Reports use Little's law again: seven and a half concurrent runs,
[[+ step=5 | motion="highlight moves to the element just named; next label slides in"]]
at four per pod, round up to two pods.
[[+ step=6 | text="+ 1 JMS = 20 pods" | motion="total row highlights blue"]]
Add one stand-alone JMS server, and the total is twenty pods.

[[T15 challenger | id=S21 | who=[FRENCH CHALLENGER] | text="Why not add pods when an interface gets slow?" | voice="Gemini Puck (provisional)" | motion="avatar chip slides in from the right; speech bubble; music dips" | est="3:22.8-3:27.3 (5 s)"]]
**[FRENCH CHALLENGER]:** Why not just add pods whenever an interface gets slow?

[[T07 comparison | id=S22 | pip=Mark | text="More mea pods: what speeds up?" | cols="Sequential inbound queue; Continuous queues and REST" | rows="Processing: one message at a time, in order / parallel; More pods help?: no / yes" | motion="Mark PiP lower right; messages flow single-file on the left, in parallel on the right" | beats=2.0 | est="3:27.3-3:41.4 (14 s)"]]
**NARRATION:** Because a sequential inbound queue processes one message at a time to keep the order.
[[+ step=2 | motion="highlight moves to the element just named; next label slides in"]]
More integration pods speed up continuous queues and REST traffic, but they don't speed up a sequential queue.
[[PH photo | id=S23 | text="Fix the interface design, not the pod count" | photo="Full-bleed: single-file queue of parcels on a conveyor belt, no logos" | kw="conveyor belt parcels; packages conveyor" | src="Pexels or Pixabay" | motion="slow pan; caption lower left" | est="3:41.4-3:45.9 (5 s)"]]
That fix belongs in the interface design, not the pod count.

---

## 4. From pods to worker nodes

[[CW chapter_wipe | id=S24 | chapter=4 | text="Chapter 4 - From pods to worker nodes" | hold=0.6 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | est="3:45.9-3:46.5 (1 s)"]]
[[T09 chart | id=S25 | text="From pods to resource requests" | motion="stacked bar builds: bundle pods 40 cores / 160 GiB; suite overhead 14 cores / 56 GiB (core, licensing, operators, MongoDB) in amber 'fixed overhead'; headroom +30% hatched on top" | beats=1.5;3.0;4.5 | est="3:46.5-4:07.2 (21 s)"]]
**NARRATION:** Each bundle pod requests two virtual cores and eight gig of memory. Twenty pods means forty cores and a hundred and sixty gig.
[[+ step=2 | text="+ suite overhead 14 cores, 56 GiB (fixed, even when small)"]]
Then add what IBM Maximo 7.6.1.2 never had: the suite core, the licensing service, the operators and MongoDB,
[[+ step=3 | motion="highlight moves to the element just named; next label slides in"]]
which come to fourteen cores and fifty-six gig.
[[KT kinetic | id=S25b | text="Fixed overhead, even when small." | motion="amber overhead block pulses; words stack" | sfx=tick | est="4:07.2-4:10.5 (3 s)"]]
That's fixed overhead, even for a small estate.
[[T09 chart | id=S25c | text="+30% headroom: about 70 cores, 281 GiB" | motion="stacked bar from S25 returns; hatched +30% block grows on top; totals tick to 70.2 cores and 280.8 GiB" | beats=1.5 | est="4:10.5-4:18.4 (8 s)"]]
Add thirty per cent headroom, and you need just over seventy cores and about two hundred and eighty-one gig.

[[T14 timeline | id=S26 | text="From requests to nine workers" | steps="D16s_v5 allocatable: 13.6 cores, 51.2 GiB; 6 nodes by CPU, 6 by memory; + 1 spare; Round up to 3 zones: 9 workers" | motion="process line draws; milestones pop as named; nine node icons settle into three zone columns" | beats=1.5;3.0;4.5 | est="4:18.4-4:38.2 (20 s)"]]
**NARRATION:** A D16s_v5 worker gives about thirteen point six cores and fifty-one gig you can actually allocate.
[[+ step=2 | motion="highlight moves to the element just named; next label slides in"]]
That means six nodes by CPU and six by memory. Add one spare, round up to a multiple of three availability zones,
[[+ step=3 | motion="highlight moves to the element just named; next label slides in"]]
and the medium estate lands on nine workers.

[[T13 checklist | id=S27 | text="Three checks before you settle" | items="Largest pod fits with room to spare; Losing one node is survivable without a long restart queue; Size supported by Azure Red Hat OpenShift (confirm release and region)" | motion="items tick one by one; progress ring fills" | sfx=tick | est="4:38.2-4:52.3 (14 s)"]]
**NARRATION:** Before you settle on the size, check three things. The largest pod must fit with room to spare.
[[+ step=2 | motion="highlight moves to the element just named; next label slides in"]]
Losing one node must be survivable without a long queue of pods waiting to restart.
[[PH photo | id=S28 | text="Confirm the size for your release and region" | photo="Full-bleed: row of identical rack servers with blue lights, slow pan" | kw="rack servers blue lights; server row" | src="Pexels or Pixabay" | motion="slow pan; caption lower left" | est="4:52.3-5:03.0 (11 s)"]]
And the size must be supported by Azure Red Hat OpenShift, at install time or as a later change,
[[+ step=2 | motion="highlight moves to the element just named; next label slides in"]]
so confirm for your release and region.

---

## 5. One node or one zone?

[[CW chapter_wipe | id=S29 | chapter=5 | text="Chapter 5 - One node or one zone?" | hold=0.6 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | est="5:03.0-5:03.6 (1 s)"]]
[[T04 architecture | id=S31 | text="One node or one zone?" | motion="three zone columns with three nodes each; first a single node greys out (small dip), then a whole zone greys out (large dip); two promise labels slide in" | beats=1.5;3.0;4.5 | est="5:03.6-5:11.1 (7 s)"]]
**NARRATION:** Surviving the loss of one node and surviving the loss of a whole zone are different promises.
[[KT kinetic | id=S30 | text="Decide. Write it down." | motion="words stack; pen signs under them" | sfx=tick | est="5:11.1-5:14.8 (4 s)"]]
Decide which one you're making, and write it down.

[[T03 pip | id=S31b | pip=Mark | main="zone C greys out; its pods slide into zones A and B; capacity gauges in A and B rise" | text="Two zones carry the full load" | motion="Mark PiP lower right; pods migrate in stagger" | est="5:14.8-5:20.6 (6 s)"]]
**NARRATION:** If a zone fails, the other two zones must carry the full load.
[[T12 code | id=S32 | text="Nodes per zone, medium estate" | lang=text | motion="formula types: nodes per zone = need / (2 x allocatable); 70.2 / 27.2 = 2.58 -> 3; '3 x 3 = 9: pass' highlights green" | beats=1.5;3.0 | label="Synthetic estate: illustrative planning values" | est="5:20.6-5:40.0 (19 s)"]]
Divide what you need by twice the allocatable capacity of a node, and round up to get the nodes per zone.
[[+ step=2 | motion="highlight moves to the element just named; next label slides in"]]
For the medium estate, seventy point two cores divided by twenty-seven point two is two point five eight, so three per zone,
[[+ step=3 | motion="highlight moves to the element just named; next label slides in"]]
and nine nodes pass.
[[T08 metric | id=S33 | text="Large estate after a zone loss: CPU 82%" | motion="gauge needle sweeps to about 82% of allocatable at the peak; headroom band empties; badge 'zone tolerance needs 12 nodes'" | beats=1.5;3.0 | sfx=tick | est="5:40.0-6:00.7 (21 s)"]]
For a synthetic large estate, nine bigger nodes survive one node failing. After losing a zone, though,
[[+ step=2 | motion="highlight moves to the element just named; next label slides in"]]
they can schedule every pod with none of the headroom left,
[[+ step=3 | motion="highlight moves to the element just named; next label slides in"]]
and the CPU sits at about eighty-two per cent of what is allocatable at the peak. Zone tolerance there needs twelve nodes.

[[PH photo | id=S34 | text="A water company: nine nodes 'highly available'" | tag="Synthetic example" | photo="Full-bleed: water treatment works with settling tanks, no signage" | kw="water treatment works; settling tanks" | src="Pexels or Pixabay" | motion="Ken Burns pan; scenario card slides up" | est="6:00.7-6:06.1 (5 s)"]]
**NARRATION:** In one synthetic example, a water company declared nine nodes highly available.
[[T09 chart | id=S35 | text="Zone stopped: response times doubled" | motion="line draws response time through the simulated peak; after the zone stop marker the line jumps to 2x; takeaway types in" | illustrative=true | beats=1.5;3.0 | est="6:06.1-6:13.5 (7 s)"]]
In a planned failure test they stopped a whole zone, and at the simulated peak, response times doubled.
[[T13 checklist | id=S36 | text="The decision" | items="Accept degraded service; Runbook: scale down report and cron pods in a zone loss; Plan the 12-node option for the next budget" | motion="items tick one by one; progress ring fills" | sfx=tick | est="6:13.5-6:26.4 (13 s)"]]
The business chose to accept degraded service, wrote a runbook to scale down report and cron pods when a zone is lost,
[[+ step=2 | motion="highlight moves to the element just named; next label slides in"]]
and planned the twelve-node option for the next budget.

---

## 6. Sizing DB2 on Azure

[[CW chapter_wipe | id=S37 | chapter=6 | text="Chapter 6 - Sizing DB2 on Azure" | hold=0.6 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | est="6:26.4-6:27.0 (1 s)"]]
[[T06 matrix | id=S38 | text="Tested and supported with IBM (per Microsoft)" | cols="Supported" | rows="Azure SQL Managed Instance; DB2; Azure SQL Database" | motion="ticks pop for Managed Instance and DB2; red cross for Azure SQL Database" | beats=1.0;2.0 | est="6:27.0-6:44.7 (18 s)"]]
**NARRATION:** On the database side, the engine follows the source. Microsoft states that Azure SQL Managed Instance and DB2 are tested and supported with
[[+ step=2 | motion="highlight moves to the element just named; next label slides in"]]
IBM, and that Azure SQL Database isn't. Let's size DB2 on an Azure virtual machine for the medium estate.

[[T12 code | id=S39 | text="DB2 virtual machine, medium estate" | lang=text | motion="worksheet panel; cores line types: 10 / 0.6 x 1.1 = 18.3 -> 19; memory line: max(96 x 1.2 = 115.2, 19 x 8 = 152) = 152; '+15% OS -> 178.8 GiB' types last" | beats=2.0;4.0;6.0 | label="Synthetic estate: illustrative planning values" | est="6:44.7-7:27.3 (43 s)"]]
**NARRATION:** Start from the cores actually used at the peak, not the size of the old server. Ten cores,
[[+ step=2 | motion="highlight moves to the element just named; next label slides in"]]
at a target of sixty per cent utilisation, with ten per cent growth, gives eighteen point three, so nineteen.
[[+ step=3 | text="Memory: max(115.2, 152) = 152 GiB"]]
DB2 memory is the larger of today's memory plus twenty per cent, or eight gig per core.
[[+ step=4 | motion="highlight moves to the element just named; next label slides in"]]
Today's ninety-six gig plus twenty per cent is about a hundred and fifteen, and nineteen cores at eight gig is a hundred and fifty-two,
[[+ step=5 | motion="highlight moves to the element just named; next label slides in"]]
so the larger figure wins.
[[+ step=6 | text="VM needs 178.8 GiB"]]
Keep fifteen per cent for the operating system, and the virtual machine needs almost a hundred and seventy-nine gig.

[[T07 comparison | id=S40 | text="Memory, not CPU, made the choice" | sfx=tick | cols="E20s_v5; E32s_v5" | rows="vCPU: 20 / 32; Memory: 160 GiB (too small) / 256 GiB (chosen)" | motion="two size cards slide in; E20s_v5 memory cell turns red against the 178.8 GiB line; E32s_v5 highlights blue" | beats=1.5;3.0 | est="7:27.3-7:44.7 (17 s)"]]
**NARRATION:** That rules out the E20s_v5, which Microsoft lists in its Esv5 series with twenty cores and a hundred and sixty gig,
[[+ step=2 | motion="highlight moves to the element just named; next label slides in"]]
because it is too small. It picks the E32s_v5, with thirty-two cores and two hundred and fifty-six gig.
[[PH photo | id=S41 | text="Memory, not CPU, made the choice" | photo="Full-bleed: close-up of server memory modules in slots, shallow focus" | kw="ram modules close up; server memory" | src="Pexels or Pixabay" | motion="Ken Burns 100 to 107%; caption lower left" | est="7:44.7-7:48.0 (3 s)"]]
Notice that memory, not CPU, made the choice.

---

## 7. Capacity and the disk cap

[[CW chapter_wipe | id=S42 | chapter=7 | text="Chapter 7 - Capacity and the disk cap" | hold=0.6 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | est="7:48.0-7:48.6 (1 s)"]]
[[T12 code | id=S42b | text="The capacity rule" | lang=text | motion="formula panel types: capacity = today x growth over 3 years x 1.3; 'unrounded' tag pulses on each intermediate value" | beats=1.5;3.0 | label="Synthetic estate: illustrative planning values" | est="7:48.6-7:55.2 (7 s)"]]
**NARRATION:** Data capacity covers three years of growth plus thirty per cent. Here the rule matters:
[[KT kinetic | id=S43 | text="Round up once, at the end." | motion="words stack; a single round-up arrow" | sfx=tick | est="7:55.2-7:59.8 (5 s)"]]
compute from unrounded values and round up once, at the end.
[[T09 chart | id=S44 | text="Data capacity: 600 -> 1,348 GiB" | motion="bars grow year by year: 600, 720, 864, 1,036.8; a +30% block stacks on top to 1,347.84; label rounds up once to 1,348" | beats=1.2;2.4;3.6;5.0 | est="7:59.8-8:30.0 (30 s)"]]
Six hundred gig growing twenty per cent a year reaches one thousand and thirty-six point eight gig in three years.
[[+ step=2 | motion="highlight moves to the element just named; next label slides in"]]
Times one point three is one thousand three hundred and forty-seven point eight four, which rounds up to 1,348 gig.
[[+ step=3 | text="Temporary space: 5% of unrounded = 67.4 -> 68 GiB, 1,000 IOPS"]]
Temporary space is five per cent of that unrounded figure, sixty-seven point four, so 68 gig, with a thousand IOPS.
[[+ step=4 | text="Small estate: 297 GiB"]]
The small estate follows the same rule and lands on 297 gig.

[[T08 metric | id=S45 | text="P95 + 30%: 11,700 IOPS, 325 MB/s" | motion="two counters tick: 9,000 -> 11,700 IOPS and 250 -> 325 MB/s; delta '+30%' animates" | beats=1.2;2.4 | sfx=tick | est="8:30.0-8:44.0 (14 s)"]]
**NARRATION:** Input and output take the ninety-fifth percentile plus thirty per cent. Nine thousand data IOPS becomes eleven thousand seven hundred,
[[+ step=2 | motion="highlight moves to the element just named; next label slides in"]]
and two hundred and fifty megabytes a second becomes three hundred and twenty-five.

[[T15 challenger | id=S46 | who=[SPANISH CHALLENGER] | text="Need more IOPS? Just add more disks?" | voice="Gemini Leda (provisional)" | motion="avatar chip slides in from the left; speech bubble; music dips" | est="8:44.0-8:50.2 (6 s)"]]
**[SPANISH CHALLENGER]:** We'll just put more disks on it if we need more IOPS, won't we?

[[T03 pip | id=S47 | pip=Mark | main="disks stack under a VM icon; a ceiling line labelled 'VM uncached disk cap' stops the stack" | text="Every VM size caps uncached disk I/O" | motion="Mark PiP lower right; disks keep stacking but the throughput bar stops at the ceiling" | beats=2.0 | est="8:50.2-8:59.7 (10 s)"]]
**NARRATION:** Only up to a point. Every Azure virtual machine size caps total uncached disk input and output, however many disks you attach.
[[T12 code | id=S48 | text="Cap check" | lang=text | motion="sum types: 11,700 + 2,340 + 1,000 = 15,040 IOPS; compared against 'cap about 51,000'; green PASS stamp; amber note 'confirm the cap for your region'" | beats=1.5;3.0 | label="Synthetic estate: illustrative planning values" | est="8:59.7-9:13.4 (14 s)"]]
So add data, log and temporary IOPS together, and check them against the cap for that size.
[[+ step=2 | motion="highlight moves to the element just named; next label slides in"]]
Here it's fifteen thousand and forty against a cap of about fifty-one thousand, so it passes,
[[PH photo | id=S49 | text="Confirm the disk cap for your region" | photo="Full-bleed: close-up of SSD drives in a storage tray, cool light" | kw="ssd drives close up; storage drives" | src="Pexels or Pixabay" | motion="Ken Burns 100 to 107%" | est="9:13.4-9:16.3 (3 s)"]]
but confirm the cap for your region.

---

## 8. Logs, files and non-production

[[CW chapter_wipe | id=S50 | chapter=8 | text="Chapter 8 - Logs, files and non-production" | hold=0.6 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | est="9:16.3-9:16.9 (1 s)"]]
[[T04 architecture | id=S51 | text="Where the logs go" | motion="DB2 node in the centre; 'active log' disk attaches with label '2x active log space = 64 GiB'; a separate 'archive log' target draws away from it with '3 days = about 506 GiB'; a save-work-order icon links to the active log 'commit time'" | beats=1.5;3.0;4.5 | est="9:16.9-9:41.3 (24 s)"]]
**NARRATION:** The transaction log decides commit time, and commit time is what a planner feels when saving a work order.
[[+ step=2 | motion="highlight moves to the element just named; next label slides in"]]
Give active logs their own disk, at about twice the active log space, which is sixty-four gig for the medium estate.
[[+ step=3 | text="Archive logs elsewhere: 3 days, about 506 GiB"]]
Send archive logs somewhere else, sized for three days, which is about five hundred and six gig here.

[[T11 pitfall | id=S52 | text="Pitfall: active and archive logs on one disk" | tag="Synthetic example" | fix="Fix: size the archive from the busiest batch; alert at 70%" | motion="warning icon shakes once; quarterly PM run fills the shared disk 3x; clock shows 02:10, saves blocked; card flips to blue 'Fix'" | beats=2.0;4.0;6.0 | est="9:41.3-10:04.4 (23 s)"]]
**NARRATION:** In a synthetic example, active and archive logs shared one disk. A quarterly preventive maintenance run produced three times the usual log volume,
[[+ step=2 | motion="highlight moves to the element just named; next label slides in"]]
archiving fell behind, and Manage stopped accepting saves at ten past two in the morning. Size the archive from the busiest batch,
[[+ step=3 | motion="highlight moves to the element just named; next label slides in"]]
not the average day, and alert at seventy per cent.

[[T08 metric | id=S53 | text="Azure Files premium: 1,390 GiB -> 4,390 baseline IOPS" | motion="size counter ticks to 1,390 GiB; IOPS counter follows to 4,390; label 'performance follows provisioned size'" | beats=1.5 | sfx=tick | est="10:04.4-10:21.0 (17 s)"]]
**NARRATION:** Attachments live on a shared file service that every pod can read and write. On Azure Files premium, performance follows the provisioned size:
[[+ step=2 | motion="highlight moves to the element just named; next label slides in"]]
thirteen hundred and ninety gig gives a baseline of four thousand three hundred and ninety IOPS.

[[T07 comparison | id=S54 | text="Size each environment for its purpose" | cols="Production; Dev, test and acceptance; Performance" | rows="Workers: 9 / 6 (one shared cluster) / only during test windows" | motion="three columns slide in; performance column shows a calendar with test windows lit" | beats=1.5;3.0 | est="10:21.0-10:33.0 (12 s)"]]
**NARRATION:** Non-production often costs as much as production, so size each environment for its purpose. For the medium estate, development,
[[+ step=2 | motion="highlight moves to the element just named; next label slides in"]]
test and acceptance share one cluster of six workers,
[[PH photo | id=S55 | text="Performance environment: test windows only" | photo="Full-bleed: office at night with lights switched off on most desks, no people" | kw="office at night lights off; empty office night" | src="Pexels or Unsplash" | motion="slow pan; caption lower left" | est="10:33.0-10:36.7 (4 s)"]]
and the performance environment exists only during test windows.

---

## 9. Headroom versus growth

[[CW chapter_wipe | id=S56 | chapter=9 | text="Chapter 9 - Headroom versus growth" | hold=0.6 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | est="10:36.7-10:37.3 (1 s)"]]
[[T07 comparison | id=S57 | text="Headroom vs growth" | cols="Headroom; Growth" | rows="Covers: peaks above P95, uneven pod load, unknowns / planned change: users, sites, integrations; Size: 30% from day one / add nodes later, disks for the horizon" | motion="two columns slide in; rows reveal as named" | beats=1.5;3.0 | est="10:37.3-11:16.2 (39 s)"]]
**NARRATION:** Headroom and growth are different allowances, and they shouldn't be merged. Headroom, thirty per cent in this guide,
[[+ step=2 | motion="highlight moves to the element just named; next label slides in"]]
covers peaks above the measured ninety-fifth percentile, uneven pod load and the unknowns of a new platform. It is there from day one.
[[+ step=3 | motion="highlight moves to the element just named; next label slides in"]]
Growth covers planned change: more users, more sites and more integrations.

[[+ step=4 | text="Nodes later; database storage for the horizon"]]
**NARRATION:** Worker nodes can be added later, so growth doesn't need to be bought on day one. Database storage, by contrast,
[[+ step=5 | motion="highlight moves to the element just named; next label slides in"]]
is easier to size for the horizon at the start, which is why the data disk already carries three years.

[[T14 timeline | id=S58 | text="Plan the growth date" | steps="Year 0: 500 users, 20 pods, 9 nodes; Year 3: about 666 users, ui 16 pods, 25 pods; Node failure: 9 nodes still fit; Zone failure: 4 per zone = 12 nodes; zone tolerance lost at 23 pods (memory 312 vs 307.2 GiB)" | motion="three-year line draws; milestones pop; a 'now' marker slides; a red flag pops in year 3 'zone tolerance lost'" | beats=1.5;3.0;4.5 | est="11:16.2-11:38.9 (23 s)"]]
**NARRATION:** Take ten per cent workload growth a year for three years. Concurrency rises to about six hundred and sixty-six,
[[+ step=2 | motion="highlight moves to the element just named; next label slides in"]]
the user interface bundle to sixteen pods, and the total to twenty-five. That still fits nine workers for a single node failure.
[[+ step=3 | motion="highlight moves to the element just named; next label slides in"]]
For a zone failure, it needs four per zone, which means twelve nodes.
[[T08 metric | id=S59 | text="At 23 pods: plan the next 3 nodes" | motion="node counter ticks 9 -> 12; three new node icons slide into the three zones" | beats=1.0;2.0 | sfx=tick | est="11:38.9-11:48.0 (9 s)"]]
So the medium design loses zone tolerance as soon as it needs twenty-three pods, because memory after a zone loss runs short,
[[PH photo | id=S60 | text="The date to plan the next three nodes" | photo="Full-bleed: desk calendar with a date circled in pen, shallow focus" | kw="calendar date circled; desk calendar pen" | src="Pexels or Unsplash" | motion="Ken Burns 100 to 106%" | est="11:48.0-11:55.0 (7 s)"]]
and the year that happens in your forecast is the date to plan the next three nodes.

---

## 10. Prove it with a load test

[[CW chapter_wipe | id=S61 | chapter=10 | text="Chapter 10 - Prove it with a load test" | hold=0.6 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | est="11:55.0-11:55.6 (1 s)"]]
[[T02 presenter | id=S61b | slot=[MARK ON SCREEN] | layout=full frame, Mark at the meeting table | text="Every number so far is a plan" | motion="gentle push-in; keyword types under Mark" | est="11:55.6-11:58.9 (3 s)"]]
**NARRATION:** Every number so far is a plan,
[[KT kinetic | id=S61c | text="Load test: plan to evidence." | motion="'plan' card flips to 'evidence' card; words stack" | sfx=tick | est="11:58.9-12:02.2 (3 s)"]]
and the load test turns it into evidence.
[[T09 chart | id=S62 | text="Step test: 25% to 125% of peak" | motion="staircase line draws load steps 25, 50, 75, 100, 125%; response-time line follows; an 8-hour soak band and 'drain a node' and 'database failover' markers pop" | illustrative=true | beats=1.5;3.0;4.5 | est="12:02.2-12:18.8 (17 s)"]]
Script the top business transactions, model the peak hour, and step the load from a quarter of the peak to a hundred and twenty-five
[[+ step=2 | motion="highlight moves to the element just named; next label slides in"]]
per cent.
[[+ step=3 | text="8-hour soak; drain a node; fail over the database"]]
Run an eight-hour soak test, then drain a node and fail over the database.
[[T11 pitfall | id=S63 | text="Pitfall: mobile load never turned into pods" | tag="Synthetic example: a utility" | fix="Fix: two more ui pods and a smaller first download" | motion="load test clock at 07:30; response counter ticks to 9 s in red; card flips to blue 'Fix'" | beats=2.0;4.0 | est="12:18.8-12:34.1 (15 s)"]]
In one synthetic utility, the load test at half past seven showed nine-second responses, because mobile load had never been turned into pods.
[[+ step=2 | motion="highlight moves to the element just named; next label slides in"]]
Two more user interface pods and a smaller first download fixed it before go-live.

[[T15 challenger | id=S64 | who=[FRENCH CHALLENGER] | text="Does sizing tell us how many AppPoints we need?" | voice="Gemini Puck (provisional)" | motion="avatar chip slides in from the right; speech bubble; music dips" | est="12:34.1-12:39.5 (5 s)"]]
**[FRENCH CHALLENGER]:** Does this sizing also tell us how many app points we need?

[[T13 checklist | id=S65 | pip=Mark | text="Ask IBM in writing, with the inputs table" | items="How each user type counts; How integration accounts and mobile devices count; When a concurrent point returns after a timeout; Whether non-production consumes any" | motion="Mark PiP lower right; questions tick one by one" | sfx=tick | est="12:39.5-13:01.4 (22 s)"]]
**NARRATION:** It doesn't, and nor should it. Sizing produces the facts IBM needs, while app points are set by IBM and your agreement.
[[+ step=2 | motion="highlight moves to the element just named; next label slides in"]]
Bring the inputs table and ask in writing how each user type counts, how integration accounts and mobile devices count,
[[+ step=3 | motion="highlight moves to the element just named; next label slides in"]]
when a concurrent point is returned after a timeout, and
[[PH photo | id=S66 | text="Sizing gives the facts. IBM sets AppPoints." | photo="Full-bleed: printed inputs table on a desk with a pen, numbers unreadable" | kw="printed table pen desk; spreadsheet printout" | src="Pexels or Unsplash" | motion="Ken Burns 100 to 106%" | est="13:01.4-13:03.0 (2 s)"]]
whether non-production consumes any.

---

## 11. Close

[[CW chapter_wipe | id=S67 | chapter=11 | text="Close" | hold=0.6 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | est="13:03.0-13:03.6 (1 s)"]]
[[T13 checklist | id=S68 | text="Three takeaways" | items="Workload first; Show the arithmetic; Prove it with a load test" | motion="summary card; each takeaway ticks as spoken; progress ring fills" | sfx=tick | est="13:03.6-13:16.5 (13 s)"]]
**NARRATION:** To sum up, size the workload and not the hardware.
[[+ step=2 | text="Show the arithmetic"]]
Show every step of the arithmetic, so anyone can check it,
[[+ step=3 | text="Prove it"]]
and prove it with a load test before go-live.
[[T02 presenter | id=S69 | slot=[MARK ON SCREEN] | layout=full frame, call to action | text="The guide: small, medium and large estates, end to end" | next="Also in the series: Choosing the Right Platform for Maximo Application Suite 9.2" | motion="gentle push-in; guide card (title only) and website card 'scaitechs.com' slide in; series card (title only, no episode number) at 3.0 s" | beats=1.0;3.0;5.5 | est="13:16.5-13:32.6 (16 s)"]]
The guide works the small, medium and large estates end to end,
[[+ step=2 | motion="highlight moves to the element just named; next label slides in"]]
and the article on the topic page at scaitechs.com has the full detail. The video on choosing the right platform covers the decision that comes before sizing.

[[EC end_card | id=S70 | text="Flavio Negri, Director and Chief Architect, SCAITECHS LTD" | contact="info@scaitechs.com; UK landline (house end card)" | pointers="Choosing the Right Platform for Maximo Application Suite 9.2; Sizing Maximo Application Suite 9.2 on AWS" | disclaimer="General information only, not professional advice. SCAITECHS LTD accepts no responsibility for errors, calculations, information or advice. All companies, people, sites and figures in the examples are synthetic. Per-pod capacities and disk caps are planning values to confirm for your release." | ai_notice="Mark is an AI-generated presenter. The voice is synthetic." | motion="end card elements slide in staggered; music rises after the last word" | beats=1.5;3.0 | est="13:32.6-13:54.1 (22 s)"]]
**NARRATION:** This video is general information only, not professional advice. SCAITECHS LTD accepts no responsibility for errors, calculations, information or advice. All companies, people,
[[+ step=2 | motion="highlight moves to the element just named; next label slides in"]]
sites and figures in the examples are synthetic. Per-pod capacities and disk caps are planning values to confirm for your release.
[[+ step=3 | motion="highlight moves to the element just named; next label slides in"]]
The presenter and the voice are AI-generated.

---

## Data payloads (YAML, keyed by scene id)

```yaml
data:
  S13:   # T09, from the script (synthetic medium estate); peak shares as in the guide
    users: [{type: premium, count: 40}, {type: base, count: 900}, {type: limited, count: 1075}]
    total_concurrent: 500
  S15:   # T12 formula, from the script
    code: |
      concurrent sessions = logins per hour x average session length
                          = 1,000 x 0.5 h
                          = 500
  S19:   # T08, from the script
    counters:
      - {label: "Mobile devices", value: 300}
      - {label: "Syncing at shift start", value: "80%"}
      - {label: "Equivalent browser users", value: 60}
  S20:   # T12 worksheet, from the script
    code: |
      ui      (500 + 60) / 50 = 11.2  -> 12, + 1 spare = 13
      cron    110 busy minutes in the peak hour        =  2
      mea     1 for messages + 1 for resilience        =  2
      report  7.5 concurrent runs / 4 per pod -> 1.9   =  2
      JMS     stand-alone server                       =  1
      total                                              20 pods
  S22:   # T07, from the script
    columns: ["Sequential inbound queue", "Continuous queues and REST"]
    rows:
      - ["Processing", "one message at a time, in order", "in parallel"]
      - ["More mea pods help?", "no", "yes"]
  S25:   # T09 stacked, from the script
    bars:
      - {label: "Bundle pods (20 x 2 cores, 8 GiB)", cores: 40, gib: 160}
      - {label: "Suite overhead (core, licensing, operators, MongoDB)", cores: 14, gib: 56}
      - {label: "Requests", cores: 54, gib: 216}
      - {label: "+30% headroom", cores: 70.2, gib: 280.8}
  S26:   # T14, from the script
    steps: ["D16s_v5 allocatable: 13.6 cores, 51.2 GiB", "6 nodes by CPU, 6 by memory", "+1 spare", "Round up to 3 zones: 9 workers"]
  S32:   # T12, from the script
    code: |
      nodes per zone = need / (2 x allocatable per node)
                     = 70.2 cores / 27.2
                     = 2.58  -> 3 per zone
      3 zones x 3 = 9 nodes: pass
  S33:   # T08, from the script (synthetic large estate)
    counters:
      - {label: "CPU at peak after zone loss, % of allocatable", value: 82}
      - {label: "Nodes for zone tolerance", value: 12}
  S35:   # T09, illustrative shape; the script states only "response times doubled"
    title: "Response time at the simulated peak (illustrative)"
    series:
      - {name: "Before zone stop", value: 1.0}
      - {name: "After zone stop", value: 2.0}
    unit: "x baseline"
  S39:   # T12 worksheet, from the script
    code: |
      cores   = 10 / 0.6 x 1.1 = 18.3  -> 19
      memory  = max(96 x 1.2 = 115.2, 19 x 8 = 152) = 152 GiB
      VM      = 152 / 0.85 = 178.8 GiB
  S40:   # T07, from the script
    columns: ["E20s_v5", "E32s_v5"]
    rows:
      - ["vCPU", 20, 32]
      - ["Memory (GiB)", "160 (too small)", "256 (chosen)"]
  S44:   # T09, from the script
    bars:
      - {label: "Today", value: 600}
      - {label: "Year 1", value: 720}
      - {label: "Year 2", value: 864}
      - {label: "Year 3", value: 1036.8}
      - {label: "x 1.3, rounded up once", value: 1348}
    unit: "GiB"
  S45:   # T08, from the script
    counters:
      - {label: "Data IOPS (P95 + 30%)", from: 9000, to: 11700}
      - {label: "Throughput MB/s (P95 + 30%)", from: 250, to: 325}
  S48:   # T12, from the script
    code: |
      data 11,700 + log 2,340 + temp 1,000 = 15,040 IOPS
      VM uncached disk cap (E32s_v5)      ~ 51,000 IOPS   -> PASS
      # confirm the cap for your region
  S53:   # T08, from the script
    counters:
      - {label: "Azure Files premium, provisioned", value: 1390, unit: GiB}
      - {label: "Baseline IOPS (3,000 + 1 per GiB)", value: 4390}
  S58:   # T14, from the script
    steps: ["Year 0: 500 users, 20 pods, 9 nodes", "Year 3: about 666 users, ui 16 pods, 25 pods", "Node failure: 9 nodes still fit", "Zone failure: 4 per zone = 12 nodes; zone tolerance lost at 23 pods (memory 312 vs 307.2 GiB)"]
  S62:   # T09, load steps from the script; response line illustrative
    steps_percent: [25, 50, 75, 100, 125]
    extras: ["8-hour soak", "drain a node", "database failover"]
```

## Self-check against Visual Standard v3 (generated by j09_validate.py) - v3.1 re-run, presenter Mark

| # | Rule (Visual Standard v3, long format) | Required | This file | Result |
|---|---|---|---|---|
| 1 | Narration identical to source (turns, order, words) | 0 differences | 36/36 turns, 0 differences | PASS |
| 2 | Speaker labels use presenter / [FRENCH or SPANISH CHALLENGER] | 0 | 0 legacy labels | PASS |
| 3 | Runtime (long 10 to 14.5 min) | 10:00 to 14:30 | 13:54.1 | PASS |
| 4 | Max seconds with no visual change | <= 12 s | 10.6 s (at 13:22.0) | PASS |
| 5 | Max static seconds in first 30 s | <= 4 s | 3.3 s | PASS |
| 6 | Hook: first visual + spoken line within 5 s | T01 at 0 s, speech < 5 s | T01 at 0.0 s; speech at 0.0 s | PASS |
| 7 | Title slide within 5 to 8 s of start, max 4 s | start <= 8 s, <= 4 s | 0:03.7 2.5 s | PASS |
| 8 | Animated diagrams that build (T04, T05, T10) | >= 4 | 4 | PASS |
| 9 | Animated charts or counters (T08, T09) | >= 3 | 11 | PASS |
| 10 | Photos or B-roll (licence-safe) | >= 6 | 11 | PASS |
| 11 | Code / SQL highlight panels (T12) | >= 2 | 6 | PASS |
| 12 | Comparison tables or matrices (T06, T07) | >= 2 | 7 | PASS |
| 13 | Timeline or process animations (T14) | >= 1 | 2 | PASS |
| 14 | Kinetic typography key points (KT) | >= 6 | 6 | PASS |
| 15 | Picture-in-picture presenter moments | >= 3 | 4 | PASS |
| 16 | Challenger question cards (T15) | >= 2 | 4 | PASS |
| 17 | Distinct layout templates (T01-T15) | >= 8 | 14 (T01, T02, T03, T04, T05, T06, T07, T08, T09, T11, T12, T13, T14, T15) | PASS |
| 18 | Same template twice in a row (chapter wipes ignored) | 0 | 0 | PASS |
| 19 | Largest template share of runtime | < 25% | T12 15.7% | PASS |
| 20 | Visual changes per minute (worst minute) | >= 6 | 13 (average 16) | PASS |
| 21 | Max gap between pattern interrupts | <= 75 s | 60 s | PASS |
| 22 | Every scene on screen at least 1.5 s (no zero-length scenes) | 0 | 0 short | PASS |
| 23 | Kinetic typography scenes max 6 s | 0 | 0 over | PASS |
| 24 | Kinetic typography max 6 words on screen | 0 | 0 over | PASS |
| 25 | Full-bleed photo / B-roll per chapter (close excluded) | every content chapter | 10/10 chapters | PASS |
| 26 | Lint: product names in full, DB names in capitals | clean | clean | PASS |
| 27 | Lint: no retired names or unapproved challenger names | none | none | PASS |

### v3.1 status (peer review P3b, 21 Dec 2026)
- Resolved in v3.1: Mark introduces himself as Mark; spoken episode numbers and 'Guide 08 v2.1' removed; Azure Files figure corrected to 1,390 GiB -> 4,390 baseline IOPS (3,000 + 1 per GiB); zone-tolerance date corrected (lost at 23 pods: memory 312 GiB needed vs 307.2 GiB left after a zone loss), not 'some point in year three'; worked cards labelled.
- Earlier OPEN POINT lines below are kept for history; where they conflict with this status, this status applies.

### Notes
- Every SCREEN card of script v2.2 is used (S05 to S07, S12/S13/S15, S20, S25/S26, S31 to S36, S39/S40, S44/S48, S51/S52/S54, S57/S58, S62/S65, S68). All arithmetic on screen is the script's.
- "Derived from narration" scenes: none. Only S35 (the doubling shape) and the response line in S62 are illustrative.
- OPEN POINT for Flavio: the first spoken line is "I'm Ada, an AI-generated presenter, and this is episode eight ...". The presenter is Mark; this line needs a script revision before recording. The spoken "Guide 08 v2.1" and "Episode seven" are shown on screen as titles only.
- "app points" is spoken as in the script; on screen it is written AppPoints (IBM's product term).
