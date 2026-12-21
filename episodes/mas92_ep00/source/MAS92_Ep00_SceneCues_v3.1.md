---
peer_review: "v3.1, peer review P3b 21 Dec 2026: supersedes MAS92_Ep00_SceneCues_v3.0.md (13QxoeXLnoUdfUGPWJrd2sqEHdCt0EjuO). Narration matches MAS92_Ep00_Script_v2.1.md; code and SQL panels labelled 'Illustrative, confirm for your release'; worked sizing cards labelled as synthetic planning values; fixes listed in PeerReview_MAS92_Ep00_v1.0.md."
clearance: public
title: MAS92_Ep00 scene-cue script v3.1 (Visual Standard v3)
source: MAS92_Ep00_Script_v2.1.md (narration taken from it word for word; Drive id in INDEX_PeerReview_Mark_MAS92_v1.0.md)
standard: SCAITECHS Video Visual Standard v3.0 (Google Doc 1BIXWjKjfh6n6vQV9igEocVCNI_J-6vxtkxPTyZ2a8DI)
style_reference: MAS92_Ep03_SceneCues_v3.0.md (Drive 1n43EXg1inRGZGlRQnsbHjkm69FbmneID), hand-built pilot
job: Job Queue D1 (day-run worker), 21 Dec 2026
author: Flavio Negri
method: "Automated pre-pass (gen_cues.py) used as a scaffold, then hand-built cue by cue from the script's own facts (pilot style); checked with j09_validate.py (presenter Mark). Narration is taken from the source by tool, never retyped. Stored as a new file; the source script is not changed. The Gemini visual rubric and the Claude frame check still apply before render."
review: "Hand-built (no generated scaffold kept). Each episode gets its own takeaway visual built from that episode's facts, plus a route bar that lights the stage. No episode numbers on screen: chapter wipes and cards show episode titles only (the source asked for 'Ep 1' to 'Ep 10' in the chapter bar; replaced under the no-numbers rule). OPEN POINT - Mark's first spoken line still says "I'm Ada"; narration is word for word, so a script revision is needed before recording."
---

# Moving to Maximo Application Suite 9.2: The Series in Under 4 Minutes

**Series:** Moving to Maximo Application Suite 9.2 (scene-cue v3.0 of script v2.0). No episode numbers on screen: series pointers use episode titles only.
**Area:** Area 2, Solution Architecture, Migration and Modernisation. **Presenter:** Mark (AI-generated presenter, labelled as AI on screen). **Narration voice:** Mark, Gemini Charon (Flash TTS, free tier); Mark's lines are the same voice on camera.
**Challengers:** [FRENCH CHALLENGER] (young French man, provisional voice Gemini Puck) and [SPANISH CHALLENGER] (young Spanish woman, provisional voice Gemini Leda). Names not approved. First challenger in this episode: [FRENCH CHALLENGER] (J13 allocation); the two then alternate.
**Accent colour:** IBM Maximo blue #1F5FBF (light #5B8FE0). Technology tokens where items are compared: DB2 = Maximo blue, ORACLE = #C62828, SQL SERVER and items with no area colour = slate #8A99AD; Azure = #0078D4 outline only, AWS = #FF9900 outline only (no logos). Background deep navy #0B1726, off-white #F5F7FA. Fonts Inter / JetBrains Mono. Icons Lucide, 2 px line.
**Format:** series overview, 16:9 master 1920x1080, target 3:45 (the script's own design). The long-format runtime and challenger minimums of the validator do not fit a 3:45 overview; see the notes.

## How to read this file

- Spoken lines are unchanged from script v2.0. Speaker labels: `NARRATION` = Mark's voice-over; `ADA` lines become `MARK`; `CHALLENGER` / `QUESTION` lines become `[FRENCH CHALLENGER]` or `[SPANISH CHALLENGER]`.
- Cues are on their own line in double square brackets (Standard 3.2) and are stripped before TTS. A scene cue opens a scene that lasts until the next scene cue. `[[+ ...]]` is a build step aligned to the first word after it. Where a cue line splits a sentence, the sentence is spoken as one.
- Keys: `id`; `text` on-screen text (max 7 words a line, max 3 lines); `motion`; `beats` in-scene changes in seconds from scene start; `hold` silent seconds at scene start; `pip` presenter picture-in-picture; `slot` presenter slot; `photo` / `broll` asset brief; `kw` stock search keywords; `src` licence-safe source; `sfx`; `illustrative=true` for numbers the script does not source; `tag="Synthetic example"` on every scenario; `est` estimated time (stamped by the validator at 145 words a minute). Data payloads for charts, matrices, code and counters are in the YAML block at the end, keyed by scene id.
- **Asset policy for every photo and B-roll brief (Standard 3.4):** Pexels, Pixabay or Unsplash only; log URL, author, licence and download date in assets/manifest.csv. No brand logos or trademarks, no recognisable people in endorsing or sensitive contexts, nothing that shows a real client site or name, no editorial-only images, no AI images that imitate product screens. Every photo moves (Ken Burns 100 to 108% or a gentle pan).
- Organisations named in scenarios are synthetic and carry the on-screen tag "Synthetic example"; no client names. Product names in full (Maximo Application Suite, never the abbreviation); ORACLE, DB2 and SQL SERVER in capitals on screen.
- Chapter bar on every frame except the title slide, full-frame presenter open and close, and end card. Chapter wipe = 0.6 s Maximo-blue wipe with whoosh.

---

## 0. Title and series banner

[[T01 hook_burst | id=S01 | text="Ten episodes. One route." | broll="Full-bleed B-roll: long straight road through open country at dawn, drone push-in, no vehicles' plates" | kw="straight road dawn drone; empty road aerial" | src="Pexels or Pixabay video" | motion="B-roll push-in from frame 1; words punch in; ten small tiles flick into a row at 2.4 s" | beats=0.8;1.6;2.4;3.2 | sfx=whoosh | est="0:00.0-0:03.7 (4 s)"]]
**NARRATION:** Moving to Maximo Application Suite nine point two.
[[TS title_slide | id=S02 | text="The Series in Under 4 Minutes" | series="Moving to Maximo Application Suite 9.2" | subtitle="One takeaway from each episode" | motion="house-style title slide; elements slide in staggered 0.1 s; SCAITECHS logo; a 4:00 countdown chip" | beats=1.0;2.0;3.0 | est="0:03.7-0:06.6 (3 s)"]]
The whole series, in under four minutes.

---

## 0B. Why this series

[[CW chapter_wipe | id=S03 | chapter=0B | text="Why this series" | hold=0.6 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | est="0:06.6-0:07.2 (1 s)"]]
[[T02 presenter | id=S04 | slot=[MARK ON SCREEN] | layout=split, Mark left, standing by the desk, tablet in hand; right half: route bar | lower_third="Mark, AI presenter, SCAITECHS Academy + AI-presenter label (4 s)" | text="Ten episodes, one route" | motion="camera zooms from full body to close-up; AI presenter label in the corner" | beats=0.5;2.0 | est="0:07.2-0:09.7 (2 s)"]]
**MARK:** I'm Mark, an AI-generated presenter.
[[PH photo | id=S05a | text="Ten episodes, one route" | photo="Full-bleed: long straight railway line converging to the horizon, no trains, no logos" | kw="railway line horizon; straight tracks perspective" | src="Pexels or Pixabay" | motion="Ken Burns 100 to 106%; caption lower left" | est="0:09.7-0:11.3 (2 s)"]]
Ten episodes, one route:
[[T05 migration_path | id=S05 | text="One route" | from="Maximo 7.6.1.2 on ORACLE" | to="Maximo Application Suite 9.2 on DB2, in the cloud" | steps="Maximo 7.6.1.2 on ORACLE; Maximo 7.6.1.2 on DB2; Maximo Application Suite 9.2 on DB2" | motion="route bar animates left to right; token travels; ten episode thumbnails (titles only) drop into place beneath it" | beats=1.0;2.0;3.0;4.0 | est="0:11.3-0:21.7 (10 s)"]]
from Maximo seven point six point one point
[[+ step=2 | motion="highlight moves to the element just named; next label slides in"]]
two on Oracle, to Maximo Application Suite nine
[[+ step=3 | motion="highlight moves to the element just named; next label slides in"]]
point two on D B two, in the cloud.
[[T14 timeline | id=S06 | text="One thing to remember from each" | steps="ORACLE to DB2; Reports to DB2; OpenShift with DB2; Day-to-day teams; Database on Azure; Database on AWS; Right platform; Sizing on Azure; Sizing on AWS; Discovery" | motion="line draws; ten milestones (short titles, no numbers) pop in quick succession" | beats=0.5;1.0;1.5;2.0;2.5 | est="0:21.7-0:25.4 (4 s)"]]
Here is the one thing to remember from each.

---

## 1. Moving Maximo 7.6.1.2 from ORACLE to DB2

[[CW chapter_wipe | id=S07 | chapter=1 | text="Moving Maximo 7.6.1.2 from ORACLE to DB2" | hold=0.6 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | est="0:25.4-0:26.0 (1 s)"]]
[[PH photo | id=S08 | text="Moving Maximo 7.6.1.2 from ORACLE to DB2" | photo="Full-bleed: server room aisle with blue status lights, slow dolly, no logos" | kw="server room aisle blue; data centre corridor" | src="Pexels or Pixabay" | motion="Ken Burns 100 to 106%; episode card: thumbnail left, title right; route bar lights stage 1" | est="0:26.0-0:32.6 (7 s)"]]
**NARRATION:** Moving Maximo seven point six
[[+ step=2 | motion="highlight moves to the element just named; next label slides in"]]
point one point two from Oracle to D
[[+ step=3 | motion="highlight moves to the element just named; next label slides in"]]
B two.
[[KT kinetic | id=S09 | text="Same version first." | motion="words punch in; route bar stage 2 (Maximo 7.6.1.2 on DB2) glows blue" | sfx=tick | est="0:32.6-0:35.9 (3 s)"]]
Change the database first, on the same release.
[[T12 code | id=S10 | text="ORACLE SQL stored as data (illustrative)" | lang=sql | motion="editor panel; a saved query with NVL and SYSDATE types in and highlights amber; tag 'queries, conditions, scripts'" | illustrative=true | beats=1.5;3.0 | label="Illustrative, confirm for your release" | est="0:35.9-0:43.8 (8 s)"]]
What breaks go-live isn't the data copy; it's the Oracle SQL stored as data in queries, conditions and scripts.

---

## 2. BIRT and Cognos reports to DB2

[[CW chapter_wipe | id=S11 | chapter=2 | text="BIRT and Cognos reports to DB2" | hold=0.6 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | est="0:43.8-0:44.4 (1 s)"]]
[[PH photo | id=S12 | text="BIRT and Cognos reports to DB2" | photo="Full-bleed: printed report pages with charts on a desk, numbers unreadable" | kw="printed reports charts desk; business report paper" | src="Pexels or Unsplash" | motion="Ken Burns 100 to 106%; episode card slides in" | est="0:44.4-0:48.1 (4 s)"]]
**NARRATION:** BIRT and Cognos reports to D B two.
[[KT kinetic | id=S13 | text="ORACLE SQL in disguise." | motion="report icon lifts a mask to reveal SQL; words stack" | sfx=tick | est="0:48.1-0:51.8 (4 s)"]]
Every report data set is Oracle SQL in disguise.
[[T09 chart | id=S14 | text="Compare totals, not just layouts" | motion="paired bars grow per report total: old system (red outline) and new system (blue); matching pairs get green ticks; caption 'illustrative'" | illustrative=true | beats=1.5;3.0 | est="0:51.8-0:58.8 (7 s)"]]
Scan every design, rewrite what needs it, and compare report totals between the old and new systems.

---

## 3. Maximo Application Suite 9.2 on OpenShift with DB2

[[CW chapter_wipe | id=S15 | chapter=3 | text="Maximo Application Suite 9.2 on OpenShift with DB2" | hold=0.6 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | est="0:58.8-0:59.4 (1 s)"]]
[[PH photo | id=S16 | text="Maximo Application Suite 9.2 on OpenShift with DB2" | photo="Full-bleed: close-up of server front panels with blinking blue lights" | kw="server lights close up; storage array blue" | src="Pexels or Pixabay" | motion="Ken Burns 100 to 108%; episode card; route bar lights the last stage" | est="0:59.4-1:04.8 (5 s)"]]
**NARRATION:** Maximo Application Suite nine point two on OpenShift with D B two.
[[T04 architecture | id=S17 | text="Operators run the platform" | motion="operator node draws a reconcile loop around the suite; then three DB2 blocks snap under it as named: storage, high availability, backups; a 'day one' badge pops" | beats=1.0;2.0;3.0 | est="1:04.8-1:13.9 (9 s)"]]
Operators now run the platform.
[[+ step=2 | text="Design DB2 storage, HA and backups on day one"]]
Design D B two storage, high availability and backups on day one, not after the first incident.

---

## 4. OpenShift, Azure and DB2 for Maximo teams

[[CW chapter_wipe | id=S18 | chapter=4 | text="OpenShift, Azure and DB2 for Maximo teams" | hold=0.6 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | est="1:13.9-1:14.5 (1 s)"]]
[[PH photo | id=S19 | text="OpenShift, Azure and DB2 for Maximo teams" | photo="Full-bleed: operations room with monitors at night, faces not identifiable" | kw="operations room monitors night; control room" | src="Pexels or Pixabay" | motion="Ken Burns pan; episode card slides in" | est="1:14.5-1:18.6 (4 s)"]]
**NARRATION:** OpenShift, Azure and D B two for Maximo teams.
[[KT kinetic | id=S20 | text="Same jobs. New tools." | motion="wrench icon swaps for a terminal icon; words stack" | sfx=tick | est="1:18.6-1:22.0 (3 s)"]]
The jobs stay the same; the tools change.
[[T12 code | id=S21 | pip=Mark | text="Old job, new command (illustrative)" | lang=shell | motion="Mark PiP lower right; two old-world lines strike through and the new commands slide in green; a red 'no' badge pops over 'edit inside a pod'" | illustrative=true | beats=1.5;3.0;4.5 | label="Illustrative, confirm for your release" | est="1:22.0-1:31.1 (9 s)"]]
Restarting a server becomes rolling a deployment, adding capacity becomes raising a replica count, and you never edit files inside a pod.

---

## 5. Choosing the Maximo database on Azure

[[CW chapter_wipe | id=S22 | chapter=5 | text="Choosing the Maximo database on Azure" | hold=0.6 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | est="1:31.1-1:31.7 (1 s)"]]
[[PH photo | id=S23 | text="Choosing the Maximo database on Azure" | photo="Full-bleed: glowing storage arrays in a data centre, no logos" | kw="storage array lights; data centre storage" | src="Pexels or Pixabay" | motion="Ken Burns 100 to 106%; episode card slides in" | est="1:31.7-1:34.5 (3 s)"]]
**NARRATION:** Choosing the Maximo database on Azure.
[[T06 matrix | id=S24 | text="Three engines. No engine change in the upgrade." | cols="DB2; ORACLE; SQL SERVER" | rows="Supported by Manage; Change engine inside the upgrade" | motion="grid builds row by row; three ticks in row 1; three crosses in row 2; an amber 'managed service: confirm with IBM in writing' banner slides in" | beats=1.0;2.5;4.0 | est="1:34.5-1:45.3 (11 s)"]]
Manage supports D B two, Oracle and sequel server, and the upgrade itself can't change engines.
[[+ step=2 | text="Managed services: confirm with IBM in writing"]]
For any managed database service, get IBM's support in writing.

---

## 6. Choosing the Maximo database on AWS

[[CW chapter_wipe | id=S25 | chapter=6 | text="Choosing the Maximo database on AWS" | hold=0.6 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | est="1:45.3-1:45.9 (1 s)"]]
[[PH photo | id=S26 | text="Choosing the Maximo database on AWS" | photo="Full-bleed: aerial view of a cloud data centre campus at dusk, no logos" | kw="data centre aerial dusk; cloud campus" | src="Pexels or Pixabay" | motion="slow aerial drift; episode card slides in" | est="1:45.9-1:49.6 (4 s)"]]
**NARRATION:** Choosing the Maximo database on A W S.
[[T05 migration_path | id=S27 | text="Same engine, new home" | from="ORACLE; SQL SERVER" | to="Same engine on AWS" | motion="two straight lanes draw (lowest risk, blue); a third lane towards DB2 is labelled 'conversion project'; AWS migration-tool arrows towards DB2 draw and are crossed out in red" | beats=1.5;3.0;4.5 | est="1:49.6-1:53.3 (4 s)"]]
Same engine, new home, is usually the lowest-risk path;
[[KT kinetic | id=S27b | text="DB2: a project of its own." | motion="words stack; project folder icon" | sfx=tick | est="1:53.3-1:58.7 (5 s)"]]
a move to D B two is a conversion project of its own.
[[T11 pitfall | id=S27c | text="Pitfall: expecting AWS tools to convert to DB2" | fix="Fix: plan the conversion yourself" | motion="warning icon shakes once; tool arrows to DB2 cross out; card flips to blue 'Fix'" | est="1:58.7-2:06.2 (7 s)"]]
And A W S migration tools won't convert Oracle or sequel server to D B two for you.

---

## 7. Choosing the right platform

[[CW chapter_wipe | id=S28 | chapter=7 | text="Choosing the right platform" | hold=0.6 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | est="2:06.2-2:06.8 (1 s)"]]
[[PH photo | id=S29 | text="Choosing the right platform" | photo="Full-bleed: road fork seen from above, slow drone drift" | kw="road fork aerial; crossroads drone" | src="Pexels or Pixabay" | motion="slow drift; episode card slides in" | est="2:06.8-2:08.8 (2 s)"]]
**NARRATION:** Choosing the right platform.
[[T07 comparison | id=S30 | pip=Mark | text="Two decisions, not one" | cols="Database engine; Where OpenShift runs" | rows="Costs: own / own; Risks: own / own; Score: separately / separately -> then combine" | motion="Mark PiP lower right; two columns slide in; a merge arrow draws under both to 'combine'" | beats=1.5;3.0 | est="2:08.8-2:14.2 (5 s)"]]
There are two decisions, not one: the database engine, and where OpenShift runs.
[[KT kinetic | id=S31 | text="Score separately, then combine." | motion="two score chips merge; words stack" | sfx=tick | est="2:14.2-2:19.6 (5 s)"]]
Each has its own costs and risks, so score them separately, then combine.

---

## 8. Sizing on Azure

[[CW chapter_wipe | id=S32 | chapter=8 | text="Sizing on Azure" | hold=0.6 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | est="2:19.6-2:20.2 (1 s)"]]
[[PH photo | id=S33 | text="Sizing Maximo Application Suite 9.2 on Azure" | photo="Full-bleed: busy office at a peak hour, faces not identifiable, screens blurred" | kw="busy office screens blurred; office peak" | src="Pexels or Unsplash" | motion="Ken Burns 100 to 106%; episode card slides in" | est="2:20.2-2:21.8 (2 s)"]]
**NARRATION:** Sizing on Azure.
[[T08 metric | id=S34 | text="Measure concurrency, not licences" | motion="two counters: 'named licences 2,015' fades to grey; 'peak concurrent users 500' ticks up in blue; caption 'synthetic medium estate'" | beats=1.0;2.5 | sfx=tick | est="2:21.8-2:28.4 (7 s)"]]
Measure peak concurrent users on your own system, over a full business cycle, not named licences.
[[T04 architecture | id=S35 | text="Each bundle from its own baseline" | motion="workloads draw arrows one to one into bundles ui, cron, mea, report; a single 'blended number' arrow is crossed out" | beats=1.5;3.0 | est="2:28.4-2:34.2 (6 s)"]]
Then size each server bundle from its own baseline, never from one blended number.

---

## 9. Sizing on AWS

[[CW chapter_wipe | id=S36 | chapter=9 | text="Sizing on AWS" | hold=0.6 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | est="2:34.2-2:34.8 (1 s)"]]
[[PH photo | id=S37 | text="Sizing Maximo Application Suite 9.2 on AWS" | photo="Full-bleed: calculator and pencil over printed tables, hands only" | kw="calculator pencil tables; calculating desk" | src="Pexels or Unsplash" | motion="Ken Burns 100 to 106%; episode card slides in" | est="2:34.8-2:37.3 (2 s)"]]
**NARRATION:** Sizing on A W S.
[[T09 chart | id=S38 | text="Per bundle, per node, per zone. Record every ceiling." | motion="three small stacked bars draw (bundle, node, zone); a ceiling line drops above the database bar with a year tag 'year 3'; takeaway types in" | illustrative=true | beats=1.5;3.0;4.5 | est="2:37.3-2:48.1 (11 s)"]]
Do the arithmetic per bundle, per node and per zone, and record every ceiling,
[[+ step=2 | text="e.g. a database edition limit, with the year you reach it"]]
such as a database edition limit, with the year you'll reach it.

---

## 10. Pre-migration discovery

[[CW chapter_wipe | id=S39 | chapter=10 | text="Pre-migration discovery" | hold=0.6 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | est="2:48.1-2:48.7 (1 s)"]]
[[PH photo | id=S40 | hold=0.5 | text="Pre-Migration Discovery" | photo="Full-bleed: magnifying glass on a printout of code, shallow focus" | kw="magnifying glass code printout; magnifier paper" | src="Pexels or Unsplash" | motion="Ken Burns 100 to 107%; episode card slides in" | est="2:48.7-2:50.4 (2 s)"]]
**NARRATION:** Pre-migration discovery.
[[T13 checklist | id=S41 | text="Read-only inventory of the source" | items="Customisations; Stored SQL; Integrations; Reports; Data volumes" | motion="padlock 'read-only' badge; items tick one by one as spoken; progress ring fills" | sfx=tick | est="2:50.4-2:58.7 (8 s)"]]
Before any design decision, run a read-only inventory of the source system: customisations, stored SQL, integrations, reports and data volumes.
[[KT kinetic | id=S42 | text="Evidence first. Then the plan." | motion="evidence folder icon; words stack" | sfx=tick | est="2:58.7-3:02.8 (4 s)"]]
Evidence first, so the plan rests on facts, not memories.

[[T15 challenger | id=S43 | who=[FRENCH CHALLENGER] | text="Ten episodes is a lot. Where do I start?" | voice="Gemini Puck (provisional)" | motion="avatar chip slides in from the right with speech bubble; music dips" | est="3:02.8-3:06.9 (4 s)"]]
**[FRENCH CHALLENGER]:** Ten episodes is a lot. Where should I start?

---

## 11. Close and end card

[[CW chapter_wipe | id=S44 | chapter=11 | text="Close" | hold=0.6 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | est="3:06.9-3:07.5 (1 s)"]]
[[T03 pip | id=S45 | pip=Mark | main="route bar returns; a 'start here' pin drops on Pre-Migration Discovery, then the route lights in order from the first stage to the last" | text="Start with discovery, then follow the route" | motion="Mark PiP lower right at the meeting table; route lights stage by stage" | beats=1.5;3.0 | est="3:07.5-3:11.6 (4 s)"]]
**MARK:** Start with discovery, then follow the route in order.
[[T02 presenter | id=S46 | slot=[MARK ON SCREEN] | layout=full frame, Mark at the meeting table; board with logo and series title in focus behind | text="scaitechs.com: guides, checklists, worked examples" | motion="gentle push-in; website card slides in" | beats=1.0;3.0 | est="3:11.6-3:22.8 (11 s)"]]
Watch the full series, and read the guides on the Sky Tecks website; each one has the detail,
[[+ step=2 | motion="highlight moves to the element just named; next label slides in"]]
the checklists and the worked examples behind these takeaways.

[[EC end_card | id=S47 | text="Flavio Negri, Director and Chief Architect, SCAITECHS LTD" | contact="info@scaitechs.com; UK landline (house end card)" | pointers="Playlist: Moving to Maximo Application Suite 9.2 (all episodes); Guides page on scaitechs.com" | disclaimer="Indicative information only. Examples are synthetic. Validate with vendor documentation and your own testing. SCAITECHS LTD accepts no responsibility for errors or for decisions based on this content." | ai_notice="Mark is an AI-generated presenter. The voice is synthetic." | motion="end card elements slide in staggered; music rises after the last word" | beats=1.5;3.0 | est="3:22.8-3:32.3 (10 s)"]]
**NARRATION:** Thanks for watching. The presenter and voice in this video are AI-generated. Always validate with the vendor's documentation and your own testing.

---

## Data payloads (YAML, keyed by scene id)

```yaml
data:
  S05:   # T05 route bar, from the script
    stages: ["Maximo 7.6.1.2 on ORACLE", "Maximo 7.6.1.2 on DB2", "Maximo Application Suite 9.2 on DB2"]
    episode_to_stage: {"Moving Maximo 7.6.1.2 from ORACLE to DB2": 2, "BIRT and Cognos reports to DB2": 2, "Maximo Application Suite 9.2 on OpenShift with DB2": 3, "OpenShift, Azure and DB2 for Maximo teams": 3, "Choosing the Maximo database on Azure": 3, "Choosing the Maximo database on AWS": 3, "Choosing the right platform": 3, "Sizing on Azure": 3, "Sizing on AWS": 3, "Pre-migration discovery": 1}
    note: "stage mapping for episodes other than the first and third is a suggestion; the script specifies only those two"
  S10:   # T12, illustrative
    code: |
      -- saved query stored as data in Maximo (ORACLE-only syntax)
      NVL(lastname, ' ') ... reportdate > SYSDATE - 30
  S14:   # T09 paired bars, illustrative totals
    groups: ["Open work orders by site", "Labour hours this month"]
    series:
      - {name: "Old system", values: [412, 3186]}
      - {name: "New system", values: [412, 3186]}
  S21:   # T12, illustrative (from the OpenShift, Azure and DB2 episode)
    code: |
      # restart a server       ->  oc rollout restart deployment/<bundle>
      # add capacity           ->  raise the replica count in the workspace
      # edit files in a pod    ->  never
  S24:   # T06, from the script
    columns: [DB2, ORACLE, "SQL SERVER"]
    rows:
      - {row: "Supported by Manage", DB2: yes, ORACLE: yes, "SQL SERVER": yes}
      - {row: "Change engine inside the upgrade", DB2: no, ORACLE: no, "SQL SERVER": no}
  S34:   # T08, from the sizing on Azure episode (synthetic medium estate)
    counters:
      - {label: "Named users (40 + 900 + 1,075)", value: 2015, colour: slate}
      - {label: "Peak concurrent users", value: 500, colour: blue}
  S38:   # T09, illustrative
    note: "three small bars and one ceiling line with a year tag; no figures"
```

## Self-check against Visual Standard v3 (generated by j09_validate.py) - v3.1 re-run, presenter Mark

| # | Rule (Visual Standard v3, long format) | Required | This file | Result |
|---|---|---|---|---|
| 1 | Narration identical to source (turns, order, words) | 0 differences | 15/15 turns, 0 differences | PASS |
| 2 | Speaker labels use presenter / [FRENCH or SPANISH CHALLENGER] | 0 | 0 legacy labels | PASS |
| 3 | Runtime (long 10 to 14.5 min) | 10:00 to 14:30 | 3:32.3 | FAIL |
| 4 | Max seconds with no visual change | <= 12 s | 8.3 s (at 2:50.4) | PASS |
| 5 | Max static seconds in first 30 s | <= 4 s | 3.7 s | PASS |
| 6 | Hook: first visual + spoken line within 5 s | T01 at 0 s, speech < 5 s | T01 at 0.0 s; speech at 0.0 s | PASS |
| 7 | Title slide within 5 to 8 s of start, max 4 s | start <= 8 s, <= 4 s | 0:03.7 2.9 s | PASS |
| 8 | Animated diagrams that build (T04, T05, T10) | >= 4 | 4 | PASS |
| 9 | Animated charts or counters (T08, T09) | >= 3 | 3 | PASS |
| 10 | Photos or B-roll (licence-safe) | >= 6 | 12 | PASS |
| 11 | Code / SQL highlight panels (T12) | >= 2 | 2 | PASS |
| 12 | Comparison tables or matrices (T06, T07) | >= 2 | 2 | PASS |
| 13 | Timeline or process animations (T14) | >= 1 | 1 | PASS |
| 14 | Kinetic typography key points (KT) | >= 6 | 6 | PASS |
| 15 | Picture-in-picture presenter moments | >= 3 | 3 | PASS |
| 16 | Challenger question cards (T15) | >= 2 | 1 | FAIL |
| 17 | Distinct layout templates (T01-T15) | >= 8 | 14 (T01, T02, T03, T04, T05, T06, T07, T08, T09, T11, T12, T13, T14, T15) | PASS |
| 18 | Same template twice in a row (chapter wipes ignored) | 0 | 0 | PASS |
| 19 | Largest template share of runtime | < 25% | PH 16.9% | PASS |
| 20 | Visual changes per minute (worst minute) | >= 6 | 22 (average 30) | PASS |
| 21 | Max gap between pattern interrupts | <= 75 s | 16 s | PASS |
| 22 | Every scene on screen at least 1.5 s (no zero-length scenes) | 0 | 0 short | PASS |
| 23 | Kinetic typography scenes max 6 s | 0 | 0 over | PASS |
| 24 | Kinetic typography max 6 words on screen | 0 | 0 over | PASS |
| 25 | Full-bleed photo / B-roll per chapter (close excluded) | every content chapter | 11/11 chapters | PASS |
| 26 | Lint: product names in full, DB names in capitals | clean | clean | PASS |
| 27 | Lint: no retired names or unapproved challenger names | none | none | PASS |

### v3.1 status (peer review P3b, 21 Dec 2026)
- Resolved in v3.1: Mark now introduces himself as Mark; the ten spoken 'Episode one' to 'Episode ten' lead-ins are removed (titles only, spoken and on screen); route-bar stage for the ORACLE to DB2 and reports episodes moved to stage 2; code panels labelled. Validator 25/27 is the accepted short-format result (runtime and challenger-count rules are long-format only).
- Earlier OPEN POINT lines below are kept for history; where they conflict with this status, this status applies.

### Notes
- This is the 3:45 series overview. Validator result: all applicable rules pass; two long-format rules cannot be met by design and are reported as FAIL, not hidden: runtime (the long-format window is 10:00 to 14:30; this overview is about 3:40 by the script's design) and challenger cards (the script has one challenger line; J13 allocates none to this overview). Reaching 10 minutes would need over six minutes of silent holds, which would break the overview, and a second challenger card would need a new spoken line. A short-format rule set for overviews in j09_validate.py is suggested.
- Every ON SCREEN brief of script v2.0 is used (title slide, Mark slot, route bar with thumbnails, ten episode cards with their takeaway boxes, end card). The source asked for "Ep 1" to "Ep 10" in the chapter bar; under the rule of no episode numbers on screen, chapter wipes and cards show episode titles only.
- OPEN POINT for Flavio: Mark's first spoken line is "I'm Ada, an AI-generated presenter." It needs a script revision before recording (narration is word for word here). The spoken "Episode one" to "Episode ten" stay in the audio.
