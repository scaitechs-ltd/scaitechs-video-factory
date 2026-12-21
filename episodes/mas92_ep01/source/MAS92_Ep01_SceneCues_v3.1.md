---
peer_review: "v3.1, peer review P3b 21 Dec 2026: supersedes MAS92_Ep01_SceneCues_v3.0.md (1Nhm8YbOQRtaFMIC1cNZlOyxi5oblXFiT). Narration matches MAS92_Ep01_Script_v2.3.md; code and SQL panels labelled 'Illustrative, confirm for your release'; worked sizing cards labelled as synthetic planning values; fixes listed in PeerReview_MAS92_Ep01_v1.0.md."
clearance: public
title: MAS92_Ep01 scene-cue script v3.1 (Visual Standard v3)
source: MAS92_Ep01_Script_v2.3.md (narration taken from it word for word; Drive id in INDEX_PeerReview_Mark_MAS92_v1.0.md)
standard: SCAITECHS Video Visual Standard v3.0 (Google Doc 1BIXWjKjfh6n6vQV9igEocVCNI_J-6vxtkxPTyZ2a8DI)
style_reference: MAS92_Ep03_SceneCues_v3.0.md (Drive 1n43EXg1inRGZGlRQnsbHjkm69FbmneID), hand-built pilot
job: Job Queue D1 (day-run worker), 21 Dec 2026
author: Flavio Negri
method: "Automated pre-pass (gen_cues.py) used as a scaffold, then hand-built cue by cue from the script's own facts (pilot style); checked with j09_validate.py (presenter Mark). Narration is taken from the source by tool, never retyped. Stored as a new file; the source script is not changed. The Gemini visual rubric and the Claude frame check still apply before render."
review: "Hand-built after an automated pre-pass. Every SCREEN card of the source is used as on-screen text; the extra visuals are built from facts the narration states (tables, functions, counts). SQL panels use placeholders and are labelled illustrative. Harbourline Water and every other organisation is synthetic."
---

# Moving IBM Maximo 7.6.1.2 from ORACLE to DB2: The Pitfalls That Break Go-Live

**Series:** Moving to Maximo Application Suite 9.2 (scene-cue v3.0 of script v2.3). No episode numbers on screen: series pointers use episode titles only.
**Area:** Area 2, Solution Architecture, Migration and Modernisation. **Presenter:** Mark (AI-generated presenter, labelled as AI on screen). **Narration voice:** Mark, Gemini Charon (Flash TTS, free tier); Mark's lines are the same voice on camera.
**Challengers:** [FRENCH CHALLENGER] (young French man, provisional voice Gemini Puck) and [SPANISH CHALLENGER] (young Spanish woman, provisional voice Gemini Leda). Names not approved. First challenger in this episode: [FRENCH CHALLENGER] (J13 allocation); the two then alternate.
**Accent colour:** IBM Maximo blue #1F5FBF (light #5B8FE0). Technology tokens where items are compared: DB2 = Maximo blue, ORACLE = #C62828, SQL SERVER and items with no area colour = slate #8A99AD; Azure = #0078D4 outline only, AWS = #FF9900 outline only (no logos). Background deep navy #0B1726, off-white #F5F7FA. Fonts Inter / JetBrains Mono. Icons Lucide, 2 px line.
**Format:** long, 16:9 master 1920x1080. Short and reel are cut later from this scene plan.

## How to read this file

- Spoken lines are unchanged from script v2.3. Speaker labels: `NARRATION` = Mark's voice-over; `ADA` lines become `MARK`; `CHALLENGER` / `QUESTION` lines become `[FRENCH CHALLENGER]` or `[SPANISH CHALLENGER]`.
- Cues are on their own line in double square brackets (Standard 3.2) and are stripped before TTS. A scene cue opens a scene that lasts until the next scene cue. `[[+ ...]]` is a build step aligned to the first word after it. Where a cue line splits a sentence, the sentence is spoken as one.
- Keys: `id`; `text` on-screen text (max 7 words a line, max 3 lines); `motion`; `beats` in-scene changes in seconds from scene start; `hold` silent seconds at scene start; `pip` presenter picture-in-picture; `slot` presenter slot; `photo` / `broll` asset brief; `kw` stock search keywords; `src` licence-safe source; `sfx`; `illustrative=true` for numbers the script does not source; `tag="Synthetic example"` on every scenario; `est` estimated time (stamped by the validator at 145 words a minute). Data payloads for charts, matrices, code and counters are in the YAML block at the end, keyed by scene id.
- **Asset policy for every photo and B-roll brief (Standard 3.4):** Pexels, Pixabay or Unsplash only; log URL, author, licence and download date in assets/manifest.csv. No brand logos or trademarks, no recognisable people in endorsing or sensitive contexts, nothing that shows a real client site or name, no editorial-only images, no AI images that imitate product screens. Every photo moves (Ken Burns 100 to 108% or a gentle pan).
- Organisations named in scenarios are synthetic and carry the on-screen tag "Synthetic example"; no client names. Product names in full (Maximo Application Suite, never the abbreviation); ORACLE, DB2 and SQL SERVER in capitals on screen.
- Chapter bar on every frame except the title slide, full-frame presenter open and close, and end card. Chapter wipe = 0.6 s Maximo-blue wipe with whoosh.

---

## 1. Why this move goes wrong

[[T01 hook_burst | id=S01 | text="The copy works. Go-live breaks." | broll="Full-bleed B-roll: slow dolly along a dark server-room aisle with blue status lights, no logos" | kw="server room aisle; data centre corridor" | src="Pexels or Pixabay video" | motion="B-roll push-in from frame 1; words punch in one by one; red ORACLE cylinder icon slides right and turns into a blue DB2 cylinder at 2.4 s" | beats=0.8;1.6;2.4 | sfx=whoosh | est="0:00.0-0:04.5 (5 s)"]]
**NARRATION:** Here is the uncomfortable truth about moving a
[[+ step=2 | motion="highlight moves to the element just named; next label slides in"]]
Maximo database
[[TS title_slide | id=S02 | text="Moving IBM Maximo 7.6.1.2 from ORACLE to DB2" | series="Moving to Maximo Application Suite 9.2" | subtitle="The pitfalls that break go-live" | motion="house-style title slide; elements slide in staggered 0.1 s; SCAITECHS logo" | beats=1.2;2.4 | est="0:04.5-0:06.2 (2 s)"]]
from ORACLE to DB2:
[[KT kinetic | id=S03 | text="The data copy almost never fails." | motion="words punch in; 'never' underlined in blue; copy-progress bar fills to 100% with a green tick" | beats=1.0 | est="0:06.2-0:08.7 (2 s)"]]
the data copy almost never fails.
[[CW chapter_wipe | id=S04 | chapter=1 | text="Chapter 1 - Why this move goes wrong" | hold=0.6 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | est="0:08.7-0:09.3 (1 s)"]]
[[T02 presenter | id=S05 | slot=[MARK ON SCREEN] | layout=split, Mark left, head fully in frame; right half: three failure cards | lower_third="Mark, AI presenter, SCAITECHS Academy + AI-presenter label (4 s)" | text="Three failures that never raise an error" | motion="gentle push-in; failure cards drop into the right half one by one, each with a muted red outline and no error icon" | beats=0.5;2.0 | est="0:09.3-0:22.5 (13 s)"]]
What fails is everything around it,
[[+ step=2 | text="Missing people: a workload report silently drops technicians"]]
such as a report that quietly drops a
[[+ step=3 | motion="highlight moves to the element just named; next label slides in"]]
hundred people,
[[+ step=4 | text="Dead escalation: date logic misfires without warning"]]
an escalation that stops escalating,
[[+ step=5 | text="Broken search: text search fails on the first morning"]]
or a search box that errors on the
[[+ step=6 | motion="highlight moves to the element just named; next label slides in"]]
very first morning.

[[T04 architecture | id=S06 | text="Same application code. Two databases." | motion="Maximo application block draws at the top; two cylinders below, ORACLE (red) and DB2 (blue); identical connector lines flow to both; a ghost layer 'SQL stored as data' fades in between the application and the database" | beats=2.0;4.0 | est="0:22.5-0:45.7 (23 s)"]]
**NARRATION:** Maximo itself is written to run on
[[+ step=2 | motion="highlight moves to the element just named; next label slides in"]]
both ORACLE and DB2,
[[+ step=3 | motion="highlight moves to the element just named; next label slides in"]]
and the standard application code does not care
[[+ step=4 | motion="highlight moves to the element just named; next label slides in"]]
which one sits underneath.
[[+ step=5 | text="SQL written by hand, stored as data" | motion="ghost layer turns solid amber and glows"]]
The trouble sits in the SQL that people wrote by hand over the years and stored as data inside Maximo:
[[+ step=6 | text="Saved queries; conditions; relationship where clauses; automation scripts; report data sets" | motion="five chips pop out of the amber layer in stagger 0.12 s as they are named"]]
saved queries, conditions, relationship where clauses, automation scripts and report data sets.
[[PH photo | id=S07 | text="Find the SQL before it finds you" | photo="Full-bleed: magnifying glass resting on a printout of code, shallow focus" | kw="magnifying glass code printout; magnifier paper code" | src="Pexels or Unsplash" | motion="Ken Burns 100 to 107%; caption slides in lower left" | est="0:45.7-0:50.2 (5 s)"]]
In this episode we find that SQL before it finds you.

[[T15 challenger | id=S08 | who=[FRENCH CHALLENGER] | text="Why not copy the tables and switch the connection?" | voice="Gemini Puck (provisional)" | motion="avatar chip slides in from the right with speech bubble; kinetic question text; music dips" | est="0:50.2-0:57.2 (7 s)"]]
**[FRENCH CHALLENGER]:** If Maximo supports both databases, why not just copy the tables across and switch the connection?

[[T14 timeline | id=S09 | pip=Mark | text="Copy succeeds. Problems arrive later." | steps="Go-live: copy complete, green tick; Week 1: report total short; Week 3: escalation misfires; Week 5: search errors" | motion="Mark PiP slides in lower right; line draws left to right; ticket icons drop onto the line one at a time as a 'tickets' counter ticks 1, 2, 3; labels marked illustrative" | illustrative=true | beats=1.5;3.0;4.5 | est="0:57.2-1:07.2 (10 s)"]]
**NARRATION:** Because the copy succeeds, and the problems arrive weeks later, one ticket at a time.
[[+ step=2 | text="One step at a time"]]
Let's see why, one step at a time.

---

## 2. Same version, new database

[[CW chapter_wipe | id=S10 | chapter=2 | text="Chapter 2 - Same version, new database" | hold=0.6 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | est="1:07.2-1:07.8 (1 s)"]]
[[T05 migration_path | id=S11 | from="Maximo 7.6.1.2 on ORACLE" | to="Maximo Application Suite 9.2 on DB2" | text="Two moves, not one" | motion="from card left, to card right; a direct arrow draws and a red barrier drops across it with a short sting: 'Not in the same step'" | beats=1.5;3.0 | est="1:07.8-1:33.4 (26 s)"]]
**NARRATION:** IBM is clear on one point: you cannot upgrade an ORACLE-based Maximo into a DB2-based Maximo Manage in the same step.
[[+ step=2 | text="Step 1: Maximo 7.6.1.2 on DB2 (same release)" | motion="arrow re-routes through a middle card that slides in: 'Maximo 7.6.1.2 on DB2'; token travels to it"]]
The platform change is a separate move. Most teams we see choose to do it first, on the same release,
[[+ step=3 | text="Step 2: upgrade to Maximo Application Suite 9.2" | motion="token continues from the middle card to the target card"]]
and upgrade to Maximo Application Suite 9.2 afterwards. Changing one thing at a time keeps every defect easy to explain,
[[KT kinetic | id=S12 | text="One change at a time." | motion="words punch in; a single blue chevron underlines the line" | sfx=tick | est="1:33.4-1:37.5 (4 s)"]]
because when something breaks you know which change caused it.

[[T13 checklist | id=S13 | text="Identical software on both sides" | items="Same base release; Same fix pack and interim fixes; Same industry solutions and add-ons; Same customisation archive" | motion="two server cards, Source and Target, sit left and right; each item appears between them with a tick that draws on as it is spoken; progress ring fills" | est="1:37.5-1:52.4 (15 s)"]]
**NARRATION:** The precondition everyone underestimates is identical software on both sides. That means the same base release,
[[+ step=2 | text="Same fix pack and interim fixes"]]
the same fix pack, the same interim fixes,
[[+ step=3 | text="Same add-ons and customisation archive"]]
the same industry solutions and add-ons, and the same customisation archive.
[[T11 pitfall | id=S14 | text="Pitfall: target built on a newer fix pack" | fix="Fix: prove the software is identical before the first load" | motion="warning icon shakes once; one attribute row on the target card changes length and flashes red; card flips to blue 'Fix'" | beats=2.5 | est="1:52.4-2:02.8 (10 s)"]]
A target built from a slightly newer fix pack can carry a different attribute definition, and the move then fails on a column nobody touched.

[[PH photo | id=S15 | text="Prove it. Don't assume it." | photo="Full-bleed: two identical server racks side by side, symmetrical, cool light" | kw="server racks symmetrical; identical servers" | src="Pexels or Pixabay" | motion="slow pan left to right; caption lower left" | est="2:02.8-2:05.7 (3 s)"]]
**NARRATION:** Prove it rather than assume it.
[[T12 code | id=S16 | text="Compare metadata row by row (illustrative)" | lang=sql | pip=Mark | motion="editor panel slides in; query types in; result pane shows one differing row highlighted amber; tick appears when the diff count reaches 0" | illustrative=true | beats=2.0;4.0 | label="Illustrative, confirm for your release" | est="2:05.7-2:18.1 (12 s)"]]
Compare the installed product versions on both systems, then compare the metadata tables, MAXOBJECT, MAXATTRIBUTE and MAXRELATIONSHIP, row by row.
[[+ step=2 | text="Every difference explained or fixed before the first load" | motion="differing row turns green; counter 'differences: 0'"]]
Every difference is explained or fixed before the first load.

---

## 3. Twelve steps, three rehearsals

[[CW chapter_wipe | id=S17 | chapter=3 | text="Chapter 3 - Twelve steps, 3 rehearsals" | hold=0.6 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | est="2:18.1-2:18.7 (1 s)"]]
[[T14 timeline | id=S18 | text="The twelve-step runbook" | steps="1 Freeze configuration; 2 Build DB2 to IBM's guidance; 3 Maximo creates the empty schema; 4 Apply the same customisations; 5 Compare metadata; 6 Move the data; 7 Reset sequences; 8 Restore DB system properties; 9 Fix stored SQL; 10 Refresh statistics; 11 Integrity Checker clean; 12 Reconcile with the business" | motion="line draws left to right; twelve milestones sit greyed; each pops blue as it is named; 'now' marker slides" | beats=1.5 | est="2:18.7-2:36.4 (18 s)"]]
**NARRATION:** The runbook has twelve steps, and the order matters.
[[+ step=2 | text="1 Freeze configuration"]]
First, freeze configuration, so nobody changes an application design or a domain while you are moving it.
[[+ step=3 | text="2 Build DB2 to IBM's guidance"]]
Next, build the DB2 database to IBM's guidance and
[[+ step=4 | text="3 Let Maximo create the empty schema"]]
let Maximo create the empty schema itself;
[[T11 pitfall | id=S19 | text="Pitfall: ORACLE table definitions translated by hand" | fix="Fix: Maximo builds its own empty DB2 schema" | motion="hand-written DDL card shakes once and is struck through; card flips to blue 'Fix'" | est="2:36.4-2:39.3 (3 s)"]]
never translate ORACLE table definitions by hand.
[[T14 timeline | id=S20 | text="The twelve-step runbook" | motion="timeline from S18 returns; milestones 4 to 6 pop as named" | beats=1.0;2.0 | est="2:39.3-2:44.3 (5 s)"]]
Then apply the same customisations, compare the metadata, and move the data.

[[T13 checklist | id=S21 | text="After the load: the steps people forget" | items="Reset the sequences; Restore DB system properties; Fix the stored SQL; Refresh the statistics; Integrity Checker until clean" | motion="items appear one by one; tick draws on as each is spoken; progress ring fills" | sfx=tick | est="2:44.3-2:58.4 (14 s)"]]
**NARRATION:** After the load come the steps that people forget. Reset the sequences, restore the database-specific system properties, fix the stored SQL,
[[+ step=2 | text="Refresh statistics; Integrity Checker clean"]]
refresh the statistics, and run the Integrity Checker until it reports clean.
[[T09 chart | id=S22 | text="Reconcile on totals the business trusts" | motion="paired bars grow per site: ORACLE (red outline) and DB2 (blue); equal pairs get a green tick; takeaway title types in" | illustrative=true | beats=1.2;2.4 | est="2:58.4-3:05.4 (7 s)"]]
Then reconcile with the business, using totals they already trust, such as open work orders by site.
[[PH photo | id=S23 | text="Rehearse the whole sequence three times" | photo="Full-bleed: team at a whiteboard with a printed runbook, faces not identifiable" | kw="team whiteboard planning; runbook meeting" | src="Pexels or Unsplash" | motion="Ken Burns 100 to 106%; caption slides in; '3x' badge pops" | est="3:05.4-3:09.1 (4 s)"]]
Finally, rehearse the whole sequence at least three times.

[[T15 challenger | id=S24 | who=[SPANISH CHALLENGER] | text="Three rehearsals: overkill? Why not one?" | voice="Gemini Leda (provisional)" | motion="avatar chip slides in from the left with speech bubble; music dips" | est="3:09.1-3:14.1 (5 s)"]]
**[SPANISH CHALLENGER]:** Three full rehearsals sounds like overkill, so why not just one?

[[T07 comparison | id=S25 | pip=Mark | text="Three rehearsals, three jobs" | cols="Rehearsal 1; Rehearsal 2; Rehearsal 3" | rows="Purpose: find the problems / prove the fixes / prove the timing end to end; Who: project team / project team / the people who run the cutover" | motion="three columns slide in as each rehearsal is named; purpose cells highlight blue" | beats=1.0 | est="3:14.1-3:27.7 (14 s)"]]
**NARRATION:** The first rehearsal finds the problems.
[[+ step=2 | text="Rehearsal 2: prove the fixes"]]
The second rehearsal proves that the fixes work.
[[+ step=3 | text="Rehearsal 3: prove the timing, with the cutover team"]]
The third rehearsal proves the timing, end to end, with the people who will actually run the cutover.
[[T03 pip | id=S26 | pip=Mark | main="cutover weekend calendar: Saturday and Sunday blocks; a stopwatch overruns into Monday in red" | text="Skip one: the real timing arrives on cutover weekend" | motion="Mark PiP lower right; calendar draws; stopwatch hand sweeps past the Sunday line" | est="3:27.7-3:34.3 (7 s)"]]
Skip one, and you discover the real timing on the cutover weekend, with the business waiting.

---

## 4. NULL and missing engineers

[[CW chapter_wipe | id=S27 | chapter=4 | text="Chapter 4 - NULL and missing engineers" | hold=0.6 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | est="3:34.3-3:34.9 (1 s)"]]
[[T07 comparison | id=S28 | text="Empty string vs NULL" | cols="ORACLE; DB2" | rows="An empty string '' is: NULL / a real value; 'Ana' joined to NULL: 'Ana' / NULL" | motion="two columns slide in, ORACLE red outline, DB2 blue; rows reveal as named; the DB2 NULL cell pulses" | beats=1.5 | est="3:34.9-3:49.0 (14 s)"]]
**NARRATION:** The first trap is that on ORACLE an empty string is treated as NULL,
[[+ step=2 | text="DB2: '' is a real value"]]
while on DB2 an empty string is a real value, and NULL behaves differently when you join text together.
[[T12 code | id=S29 | text="Joining names when the last name is missing" | lang=sql | motion="editor panel slides in; ORACLE line types and returns 'Ana'; DB2 line types and returns NULL in red; then the fix line slides in green" | illustrative=true | beats=2.0 | label="Illustrative, confirm for your release" | est="3:49.0-4:05.5 (17 s)"]]
On ORACLE, joining a first name to a missing last name with the double pipe still gives you the first name. On DB2,
[[+ step=2 | text="DB2: the whole result becomes NULL" | motion="result cell flashes red; a person icon fades out of a list"]]
the whole result becomes NULL, and the person disappears from the label, the list or the report.

[[PH photo | id=S30 | text="Harbourline Water: first rehearsal" | tag="Synthetic example" | photo="Full-bleed: water treatment basins and pipework, no signage, no people" | kw="water treatment plant; pipes valves industrial" | src="Pexels or Pixabay" | motion="Ken Burns pan; scenario card slides up" | sfx=tick | est="4:05.5-4:12.6 (7 s)"]]
**NARRATION:** In one synthetic example, a utilities company we will call Harbourline Water ran its first rehearsal,
[[T08 metric | id=S31 | text="140 of 900 technicians missing" | motion="counter ticks 900 to 760 over 1.0 s; red delta '-140' animates; mini bar shrinks; label 'no error raised'" | beats=1.2;2.4 | sfx=tick | est="4:12.6-4:19.2 (7 s)"]]
and its workload report lost a hundred and forty of nine hundred technicians, and nothing errored.
[[T11 pitfall | id=S32 | text="Pitfall: text joined with NULL" | fix="Fix: COALESCE each part, then TRIM" | motion="warning icon shakes once; card flips to blue 'Fix' on 'COALESCE'" | est="4:19.2-4:29.5 (10 s)"]]
The fix itself was simple: wrap each part in COALESCE, and trim the result. Finding it was the hard part, and it was found only
[[KT kinetic | id=S33 | text="Found by comparing report totals." | motion="words stack; 'totals' underlined in blue" | sfx=tick | est="4:29.5-4:34.9 (5 s)"]]
because the team compared report totals between the old and the new systems.

[[T15 challenger | id=S34 | who=[FRENCH CHALLENGER] | text="How do I find every place that does this?" | voice="Gemini Puck (provisional)" | motion="avatar chip slides in from the right; speech bubble; music dips" | est="4:34.9-4:39.0 (4 s)"]]
**[FRENCH CHALLENGER]:** How do I find every place that does this?

[[T12 code | id=S35 | pip=Mark | text="Search for || and = '' (illustrative)" | lang=sql | motion="Mark PiP lower right; search query types in; the two LIKE patterns highlight in turn; hit count ticks up" | illustrative=true | beats=2.0;4.0 | label="Illustrative, confirm for your release" | est="4:39.0-5:00.1 (21 s)"]]
**NARRATION:** Search every stored SQL fragment and every report design for the double pipe, and for comparisons with an empty string,
[[+ step=2 | motion="highlight moves to the element just named; next label slides in"]]
such as a column equal to two single quotes.
[[+ step=3 | text="ORACLE: never match. DB2: suddenly match." | motion="two result badges: ORACLE 0 rows (red outline), DB2 rows returned (amber)"]]
On ORACLE those never match, and on DB2 they suddenly do.
[[+ step=4 | text="Where they live: later in this video" | motion="map pin icon pops"]]
We will list where those fragments live in chapter eight.

---

## 5. Dates, the silent killer

[[CW chapter_wipe | id=S36 | chapter=5 | text="Chapter 5 - Dates, the silent killer" | hold=0.6 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | est="5:00.1-5:00.7 (1 s)"]]
[[PH photo | id=S37 | text="Dates: the silent killer" | photo="Full-bleed: wall calendar with a clock beside it, soft light" | kw="calendar clock close up; wall calendar" | src="Pexels or Unsplash" | motion="Ken Burns 100 to 106%; caption lower left" | est="5:00.7-5:04.4 (4 s)"]]
**NARRATION:** Dates cause more silent errors than anything else,
[[KT kinetic | id=S38 | text="Wrong rows. No error." | motion="words punch in; a result grid flickers behind them" | sfx=tick | est="5:04.4-5:09.0 (5 s)"]]
because wrong date logic usually returns rows, only the wrong ones.
[[T07 comparison | id=S39 | text="ORACLE to DB2: date phrasebook" | cols="ORACLE; DB2" | rows="SYSDATE / CURRENT TIMESTAMP; TRUNC(SYSDATE) / CURRENT DATE; + 1 / + 1 DAY" | motion="columns slide in; each row reveals as spoken; DB2 cells highlight blue" | beats=1.0 | est="5:09.0-5:19.7 (11 s)"]]
SYSDATE becomes CURRENT TIMESTAMP, truncating SYSDATE to the day becomes CURRENT DATE,
[[+ step=2 | text="+ 1 becomes + 1 DAY"]]
and adding a day becomes plus one DAY, written out as a labelled duration.

[[T12 code | id=S40 | text="Thirty days in two dialects" | lang=sql | motion="editor splits in two panes; ORACLE pane: date minus date = 30 (days); DB2 pane: timestamp minus timestamp = packed duration, digits colour-coded years, months, days, hours, minutes, seconds" | illustrative=true | beats=2.0;4.0 | label="Illustrative, confirm for your release" | est="5:19.7-5:37.1 (17 s)"]]
**NARRATION:** One translation is not straightforward at all. On ORACLE, subtracting two dates gives you a number of days. On DB2,
[[+ step=2 | motion="highlight moves to the element just named; next label slides in"]]
subtracting two timestamps gives you
[[+ step=3 | text="DB2: a packed duration, not days" | motion="DB2 result digits split into coloured groups with labels"]]
a timestamp duration, which is a packed number of years, months, days, hours, minutes and seconds.
[[T08 metric | id=S41 | text="1 minute = 100. 1 day = 1,000,000." | motion="two counters tick up: '1 minute -> 100' then '1 day -> 1,000,000'; the second counter overshoots the frame and settles" | beats=1.5 | sfx=tick | est="5:37.1-5:45.8 (9 s)"]]
A difference of one minute comes back as one hundred, and a difference of one day comes back as one million.

[[T11 pitfall | id=S42 | text="Pitfall: '> 30' compared with packed durations" | fix="Fix: move the arithmetic to the other side" | motion="escalation icon fires repeatedly; open work-order list fills red row after row; warning icon shakes once" | beats=2.0;4.0;6.0 | est="5:45.8-6:06.1 (20 s)"]]
**NARRATION:** So an escalation that flags work orders open for more than thirty days, translated word for word, compares thirty with those packed numbers.
[[+ step=2 | text="Older than about 30 seconds: passes the test" | motion="all rows turn red"]]
Anything older than about half a minute passes the test, so the escalation fires on almost every open work order, and nobody can see why.
[[T12 code | id=S43 | text="The safe form" | lang=sql | motion="diff mode: the word-for-word line red-strikes; the safe form slides in green; index icon lights on 'faster'; DAYS() line slides in last" | illustrative=true | beats=2.0;4.0 | label="Illustrative, confirm for your release" | est="6:06.1-6:24.7 (19 s)"]]
The safe form moves the arithmetic to the other side: report date earlier than CURRENT TIMESTAMP minus thirty DAYS,
[[+ step=2 | motion="highlight moves to the element just named; next label slides in"]]
which is also faster because it can use the index.
[[+ step=3 | text="True day count: DAYS(a) - DAYS(b)"]]
For a true count of days, subtract DAYS of one date from DAYS of the other.

[[T15 challenger | id=S44 | who=[SPANISH CHALLENGER] | text="Time zones, when the servers sit in different places?" | voice="Gemini Leda (provisional)" | motion="avatar chip slides in from the left; speech bubble; music dips" | est="6:24.7-6:30.9 (6 s)"]]
**[SPANISH CHALLENGER]:** What about time zones, when the old and new servers sit in different places?

[[T14 timeline | id=S45 | pip=Mark | text="Test the night the clocks change" | steps="Old server: UK time; New database: UTC; Summer: records 1 hour apart; Test: record created 00:30 on clock-change night" | motion="Mark PiP lower right; two parallel clock lanes draw, offset by one hour; a record marker drops at 00:30 and is checked on both lanes" | beats=1.5;3.0;4.5 | est="6:30.9-6:51.1 (20 s)"]]
**NARRATION:** Agree them before the first rehearsal, because if the old server ran on UK time and the new database runs on UTC,
[[+ step=2 | motion="highlight moves to the element just named; next label slides in"]]
every record created after go-live is an hour apart in summer,
[[+ step=3 | motion="highlight moves to the element just named; next label slides in"]]
so test a record created at half past midnight on the night the clocks change.

---

## 6. Joins, trees and row limits

[[CW chapter_wipe | id=S46 | chapter=6 | text="Chapter 6 - Joins, trees and row limits" | hold=0.6 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | est="6:51.1-6:51.7 (1 s)"]]
[[T12 code | id=S47 | text="Outer join: plus sign to LEFT OUTER JOIN" | lang=sql | motion="editor panel; old where clause with (+) types in; diff plays: (+) line red-strikes, LEFT OUTER JOIN version slides in green" | illustrative=true | beats=2.0;4.0 | label="Illustrative, confirm for your release" | est="6:51.7-7:05.4 (14 s)"]]
**NARRATION:** Older where clauses still use the ORACLE plus sign for outer joins. DB2 accepts it today, with restrictions,
[[+ step=2 | motion="highlight moves to the element just named; next label slides in"]]
but rewrite it to the standard LEFT OUTER JOIN whenever you touch the statement.

[[T04 architecture | id=S48 | text="Walking a location tree" | motion="tree draws top-down: Site; Building B1; Floors; Rooms; a CONNECT BY cursor walks parent to child; then a flat ancestor table slides in beside the tree" | beats=2.0;4.0 | est="7:05.4-7:36.4 (31 s)"]]
**NARRATION:** Hierarchies come next, and they need more thought. CONNECT BY on ORACLE walks parents and children.
[[+ step=2 | text="DB2 options: compatibility setting (not recommended) or recursive query" | motion="two option chips; the first gets an amber 'not for the Maximo database' badge"]]
On DB2 you would need a compatibility setting we do not recommend for the Maximo database, or a recursive query.
[[+ step=3 | motion="highlight moves to the element just named; next label slides in"]]
For locations and assets there is a better answer already inside Maximo, which is
[[+ step=4 | text="LOCANCESTOR and ASSETANCESTOR" | motion="ancestor table rows light up: every record paired with every parent"]]
the ancestor tables.
[[+ step=5 | text="Everything under building B1: one simple join" | motion="all nodes under B1 glow blue; join line draws to the ancestor table"]]
LOCANCESTOR and ASSETANCESTOR hold every parent of every record, so everything under building B1 becomes a simple join on any database.

[[T12 code | id=S49 | text="ROWNUM to FETCH FIRST n ROWS ONLY" | lang=sql | motion="diff mode: ROWNUM line red-strikes; ORDER BY ... FETCH FIRST 10 ROWS ONLY slides in green; ORDER BY line highlights" | illustrative=true | label="Illustrative, confirm for your release" | est="7:36.4-7:43.8 (7 s)"]]
**NARRATION:** Row limits change too, because ROWNUM becomes FETCH FIRST ten ROWS ONLY, placed after the ORDER BY.
[[T07 comparison | id=S50 | text="Pick then sort vs sort then pick" | cols="Old ORACLE query; Converted DB2 query" | rows="Order of work: pick 10 rows, then sort / sort, then pick 10 rows; Result: any 10 rows, sorted / the first 10 rows" | motion="two lists of ten cards animate side by side; three cards differ and glow amber" | beats=2.0 | est="7:43.8-7:52.5 (9 s)"]]
Watch this: an old ORACLE query that picks ten rows and then sorts them can legitimately return different rows after conversion.
[[PH photo | id=S51 | text="'The list changed': check the row limit first" | photo="Full-bleed: person pointing at a list on a laptop screen, face not shown, screen blurred" | kw="pointing at laptop screen; office laptop list" | src="Pexels or Unsplash" | motion="Ken Burns 100 to 107%; caption slides in" | est="7:52.5-7:57.9 (5 s)"]]
When a user says the list changed, check this before raising a defect.

[[T15 challenger | id=S52 | who=[FRENCH CHALLENGER] | text="And DECODE, NVL and the DUAL table?" | voice="Gemini Puck (provisional)" | motion="avatar chip slides in from the right; speech bubble; music dips" | est="7:57.9-8:02.0 (4 s)"]]
**[FRENCH CHALLENGER]:** And what about DECODE, NVL and the DUAL table?

[[T06 matrix | id=S53 | pip=Mark | text="ORACLE-only to portable" | cols="ORACLE only; Portable form; Runs on both" | rows="NVL; DECODE; FROM DUAL" | motion="grid builds row by row; ticks pop in the 'runs on both' column with stagger; portable column highlights blue" | beats=1.0;2.0 | est="8:02.0-8:11.5 (10 s)"]]
**NARRATION:** Replace them with portable forms: COALESCE for NVL, CASE for DECODE,
[[+ step=2 | text="FROM DUAL becomes SYSIBM.SYSDUMMY1 or VALUES"]]
and SYSIBM.SYSDUMMY1 or a VALUES clause instead of selecting from DUAL.
[[T11 pitfall | id=S54 | text="Pitfall: DECODE treats two NULLs as equal" | fix="Fix: a simple CASE does not, so test NULL inputs every time" | motion="two NULL tokens meet: under DECODE they match (tick), under CASE they don't (cross); card flips to blue 'Fix'" | beats=2.0 | est="8:11.5-8:21.5 (10 s)"]]
One subtle point is that DECODE treats two NULLs as equal, and a simple CASE does not, so test the NULL inputs every time.

---

## 7. Locks, statistics, page sizes

[[CW chapter_wipe | id=S55 | chapter=7 | text="Chapter 7 - Locks, statistics, pages" | hold=0.6 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | est="8:21.5-8:22.1 (1 s)"]]
[[T04 architecture | id=S56 | text="How DB2 locks escalate" | motion="reader and writer icons pass freely on the ORACLE side; on the DB2 side a memory bar 'lock list' fills with row-lock squares; at full, the squares merge into one table-lock padlock that pulses red" | beats=1.5;3.0;5.0;7.0 | est="8:22.1-8:39.4 (17 s)"]]
**NARRATION:** Now comes the difference your users will feel first. On ORACLE, readers never block writers. On DB2, locks are real,
[[+ step=2 | motion="highlight moves to the element just named; next label slides in"]]
they live in memory, and when the lock list fills,
[[+ step=3 | text="Lock list full: row locks escalate to a table lock" | motion="row squares merge into a single padlock over the whole table"]]
row locks can escalate to a lock on the whole table.

[[PH photo | id=S57 | text="A hospital, month-end report at 09:00" | tag="Synthetic example" | photo="Full-bleed: empty hospital corridor, soft light, no people, no signage" | kw="empty hospital corridor; hospital hallway" | src="Pexels or Unsplash" | motion="slow push-in; scenario card slides up; clock icon shows 09:00" | est="8:39.4-8:46.4 (7 s)"]]
**NARRATION:** In a synthetic hospital example, a large month-end report ran at nine on the first morning.
[[T08 metric | id=S58 | text="09:00 report. 09:20 three sites frozen." | motion="clock counter ticks 09:00 to 09:20; three site tiles turn grey one by one with a spinning wait icon" | beats=1.0;2.0 | sfx=tick | est="8:46.4-8:49.8 (3 s)"]]
Twenty minutes later, screens froze across three sites.
[[T11 pitfall | id=S59 | text="Pitfall: lock timeout still -1 (wait forever)" | fix="Fix: finite lock timeout; monitor escalations from day one; heavy reports on a read-only HADR standby" | motion="warning icon shakes once; hourglass spins forever; card flips to blue 'Fix'; three fix items reveal" | beats=2.0;4.0;6.0 | est="8:49.8-9:17.9 (28 s)"]]
The report held locks, they escalated, and the lock timeout was still minus one, which on DB2 means wait forever. Users saw no error;
[[+ step=2 | motion="highlight moves to the element just named; next label slides in"]]
they simply waited. Set a finite lock timeout, monitor escalations from day one, and move heavy reports to a read-only HADR standby.
[[+ step=3 | text="Registry settings: test on your workload, confirm for your release" | motion="amber 'confirm for your release' stamp lands"]]
IBM's guidance also discusses registry settings that reduce lock contention; test them on your own workload and confirm them for your release.

[[T14 timeline | id=S60 | text="Statistics before performance tests" | steps="Freshly loaded: no statistics, optimiser guesses; RUNSTATS on every table and index; Rebind the packages; Then performance testing" | motion="process line draws; milestones pop as named; a 'slow, blame DB2' speech bubble pops and is struck out" | beats=1.5;3.0 | est="9:17.9-9:36.1 (18 s)"]]
**NARRATION:** The second fix is statistics, because a freshly loaded DB2 database has none and the optimiser has to guess. The migration looks slow,
[[+ step=2 | motion="highlight moves to the element just named; next label slides in"]]
and people blame DB2.
[[+ step=3 | text="RUNSTATS, rebind, then test"]]
Run RUNSTATS on every table and index, rebind the packages, and only then start performance testing.

[[T04 architecture | id=S61 | text="One row must fit inside one page" | motion="DB2 page tiles 4K, 8K, 16K and 32K draw in a row; a wide customised row slides into the 8K page and overflows in red; it moves to the 32K page; a headroom gauge appears" | beats=2.0;4.0;6.0 | est="9:36.1-9:51.0 (15 s)"]]
**NARRATION:** The third fix is page sizes, because DB2 stores a row inside one page. Wide, heavily customised tables need larger pages,
[[+ step=2 | motion="highlight moves to the element just named; next label slides in"]]
and adding attributes later can fail if a table already sits near the limit.
[[KT kinetic | id=S62 | text="Check row widths. Leave headroom." | motion="words stack; headroom gauge fills to 80% in blue" | sfx=tick | est="9:51.0-9:54.7 (4 s)"]]
Check row widths before the move, and leave headroom.

---

## 8. Where ORACLE SQL hides

[[CW chapter_wipe | id=S63 | chapter=8 | text="Chapter 8 - Where ORACLE SQL hides" | hold=0.6 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | est="9:54.7-9:55.3 (1 s)"]]
[[T04 architecture | id=S64 | text="Where ORACLE SQL hides inside Maximo" | motion="Maximo hub in the centre; hiding places draw on as satellite nodes as they are named; each node shows a small SQL icon" | beats=1.0 | est="9:55.3-10:15.6 (20 s)"]]
**NARRATION:** Here is where ORACLE SQL hides inside Maximo.
[[+ step=2 | text="Relationships; conditions; saved queries; start centre KPIs"]]
It sits in relationship where clauses, conditional expressions, saved queries and start centre KPIs.
[[+ step=3 | text="Escalations; table domains; security restrictions"]]
It also sits in escalation conditions, table domains, security restrictions,
[[+ step=4 | text="Cron task parameters; automation scripts; BIRT report data sets"]]
cron task parameters, automation scripts and BIRT report data sets. All of it moves as data,
[[KT kinetic | id=S65 | text="It moves as data. It waits." | motion="words punch in; all satellite icons dim, one pulses amber" | sfx=tick | est="10:15.6-10:20.5 (5 s)"]]
so the move succeeds, and the problem waits until someone uses it.

[[PH photo | id=S66 | text="One search on the ORACLE source" | photo="Full-bleed: close-up of a keyboard and a monitor with blurred code, cool light" | kw="keyboard monitor code blurred; programmer screen close up" | src="Pexels or Unsplash" | motion="Ken Burns 100 to 108%; caption lower left" | est="10:20.5-10:25.1 (5 s)"]]
**NARRATION:** One search on the ORACLE source finds most of it.
[[T12 code | id=S67 | text="The stored-SQL search (illustrative)" | lang=sql | motion="editor panel; UNION ALL query types in table by table; the LIKE pattern list highlights token by token: NVL, DECODE, SYSDATE, ROWNUM, (+), CONNECT BY, TRUNC, TO_CHAR" | illustrative=true | beats=2.0;4.0;6.0 | label="Illustrative, confirm for your release" | est="10:25.1-10:35.8 (11 s)"]]
Look for NVL, DECODE, SYSDATE, ROWNUM, the plus sign in brackets, CONNECT BY, TRUNC and TO_CHAR across MAXRELATIONSHIP, CONDITION, QUERY, KPIMAIN, ESCALATION,
[[+ step=2 | motion="highlight moves to the element just named; next label slides in"]]
AUTOSCRIPT and REPORTDESIGN.
[[T09 chart | id=S68 | text="Hits by table: your first effort estimate" | motion="horizontal bars grow per table; highlight moves to the longest bar; takeaway title types in; 'illustrative' label" | illustrative=true | beats=1.0;2.0 | est="10:35.8-10:42.0 (6 s)"]]
Count the hits by table and construct; that is your first real estimate of effort.

[[T06 matrix | id=S69 | text="Classify every hit" | cols="Works unchanged; Rewrite; Retire" | rows="Example; Action" | motion="three columns slide in; example cells pop with stagger; 'Rewrite' column highlights blue" | beats=1.0 | est="10:42.0-10:51.1 (9 s)"]]
**NARRATION:** Then classify every hit into one of three outcomes: it works unchanged, it needs a rewrite, or it can be retired.
[[T05 migration_path | id=S70 | text="Rewrite on ORACLE, before the move" | from="Stored SQL on ORACLE" | to="Proven SQL, moved to DB2" | steps="Rewrite to portable SQL; Test on ORACLE; Proven in production; Move to DB2" | motion="chevrons appear in sequence; token travels; a 'cutover critical path' bar shrinks as the work moves before it" | beats=1.5;3.0;4.5 | est="10:51.1-11:09.7 (19 s)"]]
Do the rewrites on ORACLE, before the move, using portable SQL that runs on both databases, and test them there.
[[+ step=2 | motion="highlight moves to the element just named; next label slides in"]]
That takes the work off the cutover critical path, and it means the rewritten SQL has already been proven in production before the platform changes.

---

## 9. Sequences, properties, search

[[CW chapter_wipe | id=S71 | chapter=9 | text="Chapter 9 - Sequences and properties" | hold=0.6 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | est="11:09.7-11:10.3 (1 s)"]]
[[T04 architecture | id=S72 | text="MAXSEQUENCE feeds every key" | motion="MAXSEQUENCE table on the left; arrows flow to table.column nodes on the right (WORKORDER.WORKORDERID, TICKET.TICKETUID, ASSET.ASSETUID); a 'highest value used' marker rises on each" | beats=1.5;3.0 | est="11:10.3-11:26.0 (16 s)"]]
**NARRATION:** Sequences are the next place where experienced teams get caught. MAXSEQUENCE lists every sequence and the table and column it feeds.
[[+ step=2 | text="Restart above the highest value already used" | motion="each sequence counter jumps above its marker"]]
After the load, every sequence must restart above the highest value already used in its table.
[[PH photo | id=S73 | text="A transport operator: go-live morning" | tag="Synthetic example" | photo="Full-bleed: bus depot at dawn, rows of buses, no logos, no people" | kw="bus depot dawn; bus garage morning" | src="Pexels or Pixabay" | motion="Ken Burns pan; scenario card slides up" | est="11:26.0-11:32.3 (6 s)"]]
In one synthetic example, a transport operator ran the reset before the final delta load.
[[T14 timeline | id=S74 | text="Reset too early" | steps="Sequence reset; Final delta load uses keys above it; Go-live 06:02: first service request; Duplicate key" | motion="timeline draws; milestones pop; at 06:02 a red collision icon bursts" | beats=1.5;3.0 | sfx=tick | est="11:32.3-11:39.3 (7 s)"]]
The first service request on go-live morning failed with a duplicate key at two minutes past six.
[[T13 checklist | id=S75 | text="Sequences: the rule" | items="Reset as the very last data step; Add a safety margin; Keep the evidence" | motion="items appear one by one; ticks draw on; progress ring fills" | sfx=tick | est="11:39.3-11:47.6 (8 s)"]]
The rule is to reset sequences as the very last data step, add a safety margin, and keep the evidence.

[[T15 challenger | id=S76 | who=[SPANISH CHALLENGER] | text="What else catches teams on the first morning?" | voice="Gemini Leda (provisional)" | motion="avatar chip slides in from the left; speech bubble; music dips" | est="11:47.6-11:51.7 (4 s)"]]
**[SPANISH CHALLENGER]:** What else catches experienced teams on the first morning?

[[T07 comparison | id=S77 | pip=Mark | text="mxe.db properties: copy or restore?" | cols="Copied from ORACLE; Exported from a clean DB2 install" | rows="Result: DB2 runs with ORACLE settings / DB2 runs with DB2 settings; When: with the data / before the load, restored straight after" | motion="Mark PiP lower right; columns slide in; left column red-tinted, right column highlights blue" | beats=1.5;3.0 | est="11:51.7-12:07.4 (16 s)"]]
**NARRATION:** Maximo keeps database-specific system properties, the mxe.db family, in its own tables. Copy them from ORACLE, and DB2 receives ORACLE settings.
[[+ step=2 | motion="highlight moves to the element just named; next label slides in"]]
Export them from a clean DB2 install before the load, and restore them straight after it.

[[T12 code | id=S78 | text="Attributes with search type TEXT (illustrative)" | lang=sql | motion="editor panel; query types in; result rows list attributes; two options slide in: DB2 text search set up, or switch to WILDCARD" | illustrative=true | beats=2.0;4.0 | label="Illustrative, confirm for your release" | est="12:07.4-12:27.2 (20 s)"]]
**NARRATION:** Then check every attribute with a search type of TEXT. On ORACLE it used ORACLE Text.
[[+ step=2 | motion="highlight moves to the element just named; next label slides in"]]
On DB2 it needs text search set up, or a switch to wildcard search for those attributes.
[[+ step=3 | text="Synthetic example: a university's description search fails on day one" | motion="search box icon shakes; red error chip"]]
Otherwise, as a synthetic university found, the description search fails on the first morning.

---

## 10. The go-live morning checklist

[[CW chapter_wipe | id=S79 | chapter=10 | text="Chapter 10 - Go-live checklist" | hold=0.6 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | est="12:27.2-12:27.8 (1 s)"]]
[[T13 checklist | id=S80 | text="Signed before switching the connection" | items="Identical software; Stored SQL searched and classified; NULL joins and date arithmetic fixed; Ancestor tables, search type TEXT; Lock timeout, escalations, row widths; Statistics refreshed, packages rebound; Sequences after the final delta; DB properties from a clean install; Integrity Checker clean; Reports compared on totals" | motion="items tick one by one as spoken; progress ring fills" | sfx=tick | est="12:27.8-13:06.3 (38 s)"]]
**NARRATION:** Let's bring it together into the checklist we would want signed before anyone switches the connection.
[[+ step=2 | text="Identical software"]]
Identical software sits on both sides.
[[+ step=3 | text="Stored SQL searched and classified"]]
Every stored SQL fragment has been searched and classified.
[[+ step=4 | text="NULL joins and date arithmetic fixed"]]
Concatenations have been checked for NULL, and date arithmetic has been rewritten with labelled durations.
[[+ step=5 | text="Ancestor tables, search type TEXT"]]
Hierarchies use the ancestor tables, and search type TEXT is handled.
[[+ step=6 | text="Lock timeout, escalations, row widths"]]
The lock timeout and escalation monitoring are agreed, and row widths are checked.
[[+ step=7 | text="Statistics refreshed, packages rebound"]]
Statistics are refreshed and packages rebound.
[[+ step=8 | text="Sequences and DB properties"]]
Sequences are reset after the final delta, and database properties are restored from a clean install.
[[PH photo | id=S81 | text="Integrity Checker clean. Totals compared." | photo="Full-bleed: pen signing a printed checklist on a desk, hands only" | kw="signing checklist pen; sign off document" | src="Pexels or Unsplash" | motion="Ken Burns 100 to 106%; tick stamp lands on the paper" | est="13:06.3-13:13.4 (7 s)"]]
The Integrity Checker is clean, and every custom report has been compared on totals, not just opened.

[[T15 challenger | id=S82 | who=[FRENCH CHALLENGER] | text="If I could pick only one habit?" | voice="Gemini Puck (provisional)" | motion="avatar chip slides in from the right; speech bubble; music dips" | est="13:13.4-13:18.7 (5 s)"]]
**[FRENCH CHALLENGER]:** If I could pick only one habit, which one should it be?

[[T02 presenter | id=S83 | slot=[MARK ON SCREEN] | layout=full frame, Mark at the meeting table; board with logo and topic title in focus behind | text="Compare business answers, not row counts." | motion="gentle push-in; keyword types under Mark with blue underline" | beats=1.0;3.0 | est="13:18.7-13:27.4 (9 s)"]]
**NARRATION:** Compare business answers, not row counts. None of the failures we looked at today produced an error during the move.
[[T07 comparison | id=S84 | text="Same question. Two answers." | cols="Old system (ORACLE); New system (DB2)" | rows="How many active technicians?: 900 / 760" | motion="question card drops between two columns; answers tick up; mismatch pulses red; magnifier icon pops" | beats=1.5;3.0 | est="13:27.4-13:34.0 (7 s)"]]
Every one was caught by asking the old and the new systems the same business question,
[[KT kinetic | id=S85 | text="Same question. Two answers." | motion="words punch in; '900 vs 760' small caption under (synthetic)" | sfx=tick | est="13:34.0-13:36.1 (2 s)"]]
and getting two different answers.

---

## 11. Close

[[CW chapter_wipe | id=S86 | chapter=11 | text="Close" | hold=0.6 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | est="13:36.1-13:36.7 (1 s)"]]
[[T13 checklist | id=S87 | text="Three takeaways" | items="Same version first; Find the SQL stored as data; Reconcile business answers, not just rows" | motion="summary card; each takeaway ticks as spoken; progress ring fills" | sfx=tick | est="13:36.7-13:47.8 (11 s)"]]
**NARRATION:** Three takeaways stay with you from this episode. Move to the same version first.
[[+ step=2 | text="Find the SQL stored as data"]]
Find the SQL stored as data.
[[+ step=3 | text="Reconcile business answers"]]
Reconcile business answers, not just rows.
[[T02 presenter | id=S88 | slot=[MARK ON SCREEN] | layout=full frame, call to action | text="scaitechs.com: the full article" | next="Next in the series: discovery, before you move to Maximo Application Suite 9.2" | motion="gentle push-in; website card slides in; series card slides in at 3.0 s (title only, no episode number)" | beats=1.0;3.0;5.5 | est="13:47.8-14:01.5 (14 s)"]]
The article on the topic page at scaitechs.com has the full detail, with every side-by-side example from this video.
[[+ step=2 | motion="highlight moves to the element just named; next label slides in"]]
Next in the series is discovery, before you move to Maximo Application Suite 9.2.

[[EC end_card | id=S89 | text="Flavio Negri, Director and Chief Architect, SCAITECHS LTD" | contact="info@scaitechs.com; UK landline (house end card)" | pointers="Discovery before you move to Maximo Application Suite 9.2; Maximo Application Suite 9.2 on OpenShift with DB2" | disclaimer="General information only, not professional advice. SCAITECHS LTD accepts no responsibility for errors, calculations, information or advice. All companies, people, sites and figures are synthetic." | ai_notice="Mark is an AI-generated presenter. The voice is synthetic." | motion="end card elements slide in staggered; music rises after the last word" | beats=1.5;3.0;4.5 | est="14:01.5-14:24.7 (23 s)"]]
**NARRATION:** This video gives general information only, not professional advice. SCAITECHS LTD accepts no responsibility for errors, calculations, information or advice. All companies, people,
[[+ step=2 | motion="highlight moves to the element just named; next label slides in"]]
sites and figures are synthetic. The presenter and voice are AI-generated, so always validate with the vendor's documentation and your own testing.
[[+ step=3 | motion="highlight moves to the element just named; next label slides in"]]
Thanks for watching, and see you in the next episode.

---

## Data payloads (YAML, keyed by scene id)

```yaml
data:
  S09:   # T14, illustrative weeks (the script says only "weeks later")
    steps: ["Go-live: copy complete", "Week 1: report total short", "Week 3: escalation misfires", "Week 5: search errors"]
    note: "illustrative timing"
  S16:   # T12 SQL, illustrative: run on both systems, then compare the result sets
    code: |
      SELECT objectname, attributename, maxtype, length, scale, required
        FROM maxattribute
       ORDER BY objectname, attributename;
      -- repeat for MAXOBJECT and MAXRELATIONSHIP; diff source vs target
      -- target result: differences = 0 before the first load
    highlight_order: [1, 4]
  S22:   # T09 paired bars, illustrative (synthetic sites)
    title: "Open work orders by site (illustrative)"
    groups: ["Site A", "Site B", "Site C"]
    series:
      - {name: "ORACLE (before)", values: [412, 268, 157], colour: red}
      - {name: "DB2 (after)", values: [412, 268, 157], colour: blue}
  S25:   # T07, from the script
    columns: ["Rehearsal 1", "Rehearsal 2", "Rehearsal 3"]
    rows:
      - ["Purpose", "Find the problems", "Prove the fixes work", "Prove the timing, end to end"]
      - ["Who", "Project team", "Project team", "The people who run the cutover"]
  S28:   # T07, from the script
    columns: ["ORACLE", "DB2"]
    rows:
      - ["Empty string ''", "treated as NULL", "a real value"]
      - ["'Ana' joined to a NULL last name", "'Ana '", "NULL"]
  S29:   # T12 SQL, illustrative
    code: |
      -- ORACLE: returns 'Ana '
      SELECT firstname || ' ' || lastname FROM person;
      -- DB2: returns NULL when lastname is NULL
      SELECT firstname || ' ' || lastname FROM person;
      -- portable fix
      SELECT TRIM(COALESCE(firstname, '') || ' ' || COALESCE(lastname, '')) FROM person;
    highlight_order: [2, 4, 6]
  S31:   # T08, from the script (synthetic)
    counters:
      - {label: "Technicians in the report", from: 900, to: 760}
      - {label: "Missing", value: 140, colour: red}
  S35:   # T12 SQL, illustrative
    code: |
      SELECT 'QUERY' AS source, name, clause FROM query
       WHERE clause LIKE '%||%' OR clause LIKE '%''''%'
      UNION ALL
      SELECT 'CONDITION', conditionnum, expression FROM condition
       WHERE expression LIKE '%||%' OR expression LIKE '%''''%';
    highlight_order: [2, 5]
  S39:   # T07, from the script
    columns: ["ORACLE", "DB2"]
    rows:
      - ["SYSDATE", "CURRENT TIMESTAMP"]
      - ["TRUNC(SYSDATE)", "CURRENT DATE"]
      - ["+ 1", "+ 1 DAY"]
  S40:   # T12 SQL, illustrative
    code: |
      -- ORACLE: a number of days
      WHERE SYSDATE - reportdate > 30
      -- DB2: timestamp duration, packed yyyymmddhhmmss
      --   1 minute = 100      1 day = 1000000
      WHERE CURRENT TIMESTAMP - reportdate > 30
  S41:   # T08, from the script
    counters:
      - {label: "1 minute", value: 100}
      - {label: "1 day", value: 1000000}
  S43:   # T12 diff, illustrative
    code: |
      - WHERE CURRENT TIMESTAMP - reportdate > 30
      + WHERE reportdate < CURRENT TIMESTAMP - 30 DAYS   -- index-friendly
      + -- true number of days:
      + DAYS(CURRENT TIMESTAMP) - DAYS(reportdate)
  S47:   # T12 diff, illustrative
    code: |
      - FROM workorder w, locations l WHERE w.location = l.location(+)
      + FROM workorder w LEFT OUTER JOIN locations l ON l.location = w.location
  S49:   # T12 diff, illustrative
    code: |
      - SELECT * FROM workorder WHERE ROWNUM <= 10 ORDER BY reportdate
      + SELECT * FROM workorder ORDER BY reportdate FETCH FIRST 10 ROWS ONLY
  S53:   # T06, from the script
    columns: ["ORACLE only", "Portable form", "Runs on both"]
    rows:
      - ["NVL", "COALESCE", "yes"]
      - ["DECODE", "CASE", "yes, test NULL inputs"]
      - ["FROM DUAL", "SYSIBM.SYSDUMMY1 or VALUES", "DB2 form"]
  S58:   # T08, from the script (synthetic)
    counters:
      - {label: "Report starts", value: "09:00"}
      - {label: "Screens freeze", value: "09:20", note: "3 sites"}
  S67:   # T12 SQL, illustrative
    code: |
      SELECT tbl, name, sqltext FROM (
        SELECT 'MAXRELATIONSHIP' AS tbl, name, whereclause AS sqltext FROM maxrelationship
        UNION ALL SELECT 'CONDITION', conditionnum, expression FROM condition
        UNION ALL SELECT 'QUERY', name, clause FROM query
        -- ... KPIMAIN, ESCALATION, AUTOSCRIPT, REPORTDESIGN
        -- (wrap CLOB columns with DBMS_LOB.SUBSTR if the UNION types clash)
      ) s
      WHERE REGEXP_LIKE(UPPER(sqltext),
            'NVL\(|DECODE\(|SYSDATE|ROWNUM|\(\+\)|CONNECT BY|TRUNC\(|TO_CHAR\(');
    note: "pseudo-SQL for the panel; run one search per table in practice"
  S68:   # T09 bars, illustrative counts
    title: "Hits by table (illustrative)"
    bars:
      - {label: MAXRELATIONSHIP, value: 64}
      - {label: QUERY, value: 41}
      - {label: CONDITION, value: 27}
      - {label: REPORTDESIGN, value: 23}
      - {label: AUTOSCRIPT, value: 12}
      - {label: ESCALATION, value: 9}
      - {label: KPIMAIN, value: 6}
  S69:   # T06, from the script
    columns: ["Works unchanged", "Rewrite", "Retire"]
    rows:
      - {row: "Example", "Works unchanged": "ANSI join, COALESCE", Rewrite: "SYSDATE - date > 30", Retire: "query nobody has run in years"}
      - {row: "Action", "Works unchanged": "test on DB2", Rewrite: "portable SQL, tested on ORACLE first", Retire: "remove before the move"}
  S74:   # T14, from the script (synthetic)
    steps: ["Sequence reset", "Final delta load", "06:02 first service request", "Duplicate key"]
  S77:   # T07, from the script
    columns: ["Copied from ORACLE", "Exported from a clean DB2 install"]
    rows:
      - ["Result", "DB2 receives ORACLE settings", "DB2 settings"]
      - ["When", "with the data", "export before the load, restore straight after"]
  S78:   # T12 SQL, illustrative
    code: |
      SELECT objectname, attributename
        FROM maxattribute
       WHERE searchtype = 'TEXT';
      -- for each: set up DB2 text search, or switch to WILDCARD
  S84:   # T07, from the synthetic example in chapter 4
    columns: ["Old system (ORACLE)", "New system (DB2)"]
    rows:
      - ["Active technicians in the workload report", 900, 760]
```

## Self-check against Visual Standard v3 (generated by j09_validate.py) - v3.1 re-run, presenter Mark

| # | Rule (Visual Standard v3, long format) | Required | This file | Result |
|---|---|---|---|---|
| 1 | Narration identical to source (turns, order, words) | 0 differences | 41/41 turns, 0 differences | PASS |
| 2 | Speaker labels use presenter / [FRENCH or SPANISH CHALLENGER] | 0 | 0 legacy labels | PASS |
| 3 | Runtime (long 10 to 14.5 min) | 10:00 to 14:30 | 14:24.7 | PASS |
| 4 | Max seconds with no visual change | <= 12 s | 10.4 s (at 10:59.4) | PASS |
| 5 | Max static seconds in first 30 s | <= 4 s | 3.3 s | PASS |
| 6 | Hook: first visual + spoken line within 5 s | T01 at 0 s, speech < 5 s | T01 at 0.0 s; speech at 0.0 s | PASS |
| 7 | Title slide within 5 to 8 s of start, max 4 s | start <= 8 s, <= 4 s | 0:04.5 1.7 s | PASS |
| 8 | Animated diagrams that build (T04, T05, T10) | >= 4 | 8 | PASS |
| 9 | Animated charts or counters (T08, T09) | >= 3 | 5 | PASS |
| 10 | Photos or B-roll (licence-safe) | >= 6 | 11 | PASS |
| 11 | Code / SQL highlight panels (T12) | >= 2 | 9 | PASS |
| 12 | Comparison tables or matrices (T06, T07) | >= 2 | 8 | PASS |
| 13 | Timeline or process animations (T14) | >= 1 | 6 | PASS |
| 14 | Kinetic typography key points (KT) | >= 6 | 7 | PASS |
| 15 | Picture-in-picture presenter moments | >= 3 | 8 | PASS |
| 16 | Challenger question cards (T15) | >= 2 | 7 | PASS |
| 17 | Distinct layout templates (T01-T15) | >= 8 | 14 (T01, T02, T03, T04, T05, T06, T07, T08, T09, T11, T12, T13, T14, T15) | PASS |
| 18 | Same template twice in a row (chapter wipes ignored) | 0 | 0 | PASS |
| 19 | Largest template share of runtime | < 25% | T12 15.9% | PASS |
| 20 | Visual changes per minute (worst minute) | >= 6 | 12 (average 17) | PASS |
| 21 | Max gap between pattern interrupts | <= 75 s | 61 s | PASS |
| 22 | Every scene on screen at least 1.5 s (no zero-length scenes) | 0 | 0 short | PASS |
| 23 | Kinetic typography scenes max 6 s | 0 | 0 over | PASS |
| 24 | Kinetic typography max 6 words on screen | 0 | 0 over | PASS |
| 25 | Full-bleed photo / B-roll per chapter (close excluded) | every content chapter | 10/10 chapters | PASS |
| 26 | Lint: product names in full, DB names in capitals | clean | clean | PASS |
| 27 | Lint: no retired names or unapproved challenger names | none | none | PASS |

### v3.1 status (peer review P3b, 21 Dec 2026)
- Resolved in v3.1: S67 stored-SQL search rewritten as valid ORACLE SQL (the v3.0 panel used LIKE ANY, which ORACLE does not support, and applied the WHERE to the last UNION branch only); code panels labelled. Narration unchanged (script v2.3 remains the source).
- Earlier OPEN POINT lines below are kept for history; where they conflict with this status, this status applies.

### Notes
- Every SCREEN card of script v2.3 appears on screen (S05, S13, S18/S21, S29, S40, S43, S47/S48/S49, S59/S60/S61, S64/S67/S69, S72/S75/S77/S78, S80, S87).
- "Derived from narration" scenes: none. Every visual is built from facts the narration states; figures not stated in the script (S09 week labels, S22 site totals, S68 hit counts) are labelled illustrative.
- SQL panels use generic Maximo table and column names with placeholders; please have them checked in the Gemini technical review before render (the script review already asks Gemini to check the chapter 05 duration arithmetic and the chapter 08 stored-SQL table list).
- The spoken line "We will list where those fragments live in chapter eight" stays word for word; on screen it reads "later in this video" (no numbers on screen).
