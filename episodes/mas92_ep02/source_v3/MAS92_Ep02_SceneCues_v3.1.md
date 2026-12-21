---
clearance: public
title: MAS92_Ep02 scene-cue script v3.1 (Visual Standard v3, presenter Mei)
source: MAS92_Ep02_Script_v2.2.md (Drive 1Fz32qJjMJXv66t4x62cMjcsmW6QkcU84), script v2.2 from peer review P4 on 2026-12-21; narration identical to it word for word
fact_reference: MAS92_Ep02_Script_v2.1.md SCREEN blocks (three-dialect items) and its source article E02 v2.0 as cited in the script header; code windows are illustrative and built only from constructs the narration names
standard: SCAITECHS Video Visual Standard v3.0 (Google Doc 1BIXWjKjfh6n6vQV9igEocVCNI_J-6vxtkxPTyZ2a8DI)
job: Job Queue D3 (day run 21 Dec 2026), Cues_Mei_v1
author: Flavio Negri
version: v3.1
supersedes: MAS92_Ep02_SceneCues_v3.0.md (Cues_Mei_v1)
peer_review: PeerReview_Mei_v1 (three independent reviews: facts, house style and confidentiality, video quality)
review: "v3.1 after peer review P4 (2026-12-21): narration follows MAS92_Ep02_Script_v2.2.md word for word (presenter Mei, no episode or topic numbers spoken); code windows labelled Illustrative, confirm for your release; re-validated with j09_validate.py presenter Mei, 27/27. v3.0 history: hand-authored data-visual pass over the J09 pre-pass."
---

# Moving BIRT and Cognos Reports to DB2: A SQL Dialect Cookbook for ORACLE and SQL SERVER

**Episode file:** MAS92_Ep02. **Source format:** R01 (paragraph narration, one SCREEN per chapter with word-for-word anchors). **Series on screen:** Moving to Maximo Application Suite 9.2 (no episode or topic numbers on screen).
**Presenter:** Mei, the Academy's AI presenter for data, analytics and reporting (AI-generated, labelled as AI on screen). Lower third on her first appearance: line 1 "Mei, AI presenter, SCAITECHS Academy", line 2 "DATA, ANALYTICS AND REPORTING", plus the AI-presenter label. **Voice:** Mei, Gemini Aoede (Gemini Flash TTS, free tier), as in the MAS92_Ep02 short and reel file; her on-camera lines and the NARRATION voice-over are the same voice. Any "Voice: Antonia" or "[ADA ON SCREEN]" line in the source header is history only.
**Challengers:** [FRENCH CHALLENGER] (young French man, provisional voice Gemini Puck) and [SPANISH CHALLENGER] (young Spanish woman, provisional voice Gemini Leda). Names not approved: placeholders only. First challenger in this file: [FRENCH CHALLENGER]; the two then alternate.
**Accent colour:** IBM Maximo blue #1F5FBF (light #5B8FE0). Dialect tokens in every code and comparison scene: DB2 = blue, ORACLE = #C62828, SQL SERVER = slate #8A99AD. Neutrals: deep navy #0B1726, off-white #F5F7FA, mid grey #6B7785. Technology tokens where items are compared: DB2 = IBM blue #1F5FBF, ORACLE = #C62828, SQL SERVER and items with no area colour = slate #8A99AD, Microsoft Power BI = #C99A06, MRI Evolution = #1B5E3A. Fonts Inter / JetBrains Mono (code min 28 px). Icons Lucide, 2 px line.
**Format:** long, 16:9 master 1920x1080. Short and reel cut plans at the end.

## How to read this file

- Spoken text is unchanged from the source, word for word. Labels: `NARRATION` = Mei's voice-over; presenter lines are spoken by Mei and carry the label `MEI`; challenger questions (`CHALLENGER` / `QUESTION`) become `[FRENCH CHALLENGER]` or `[SPANISH CHALLENGER]`. Where a cue line splits a sentence, the sentence is spoken as one: the split only marks the word that triggers the visual.
- Cues are in double square brackets on their own line and are stripped before TTS (Standard 3.2). A scene cue opens a scene that lasts until the next one; `[[+ step=n]]` is a build step aligned to the first word after it. Keys: `id`; `text` on-screen text (max 7 words a line, max 3 lines); `motion`; `beats`; `hold` (silent reading seconds at scene start); `pip=Mei`; `slot`; `photo` / `broll` with `kw` and `src`; `sfx`; `illustrative=true`; `est` (estimated time, stamped by j09_validate.py at 145 words a minute). Data payloads for charts, tables, report mock-ups, data models and code windows are in the YAML block at the end, keyed by scene id: the renderer reads numbers and code from there, never from prose.
- **Data-presenter visual language:** charts are flat (bars grow from the baseline, lines draw left to right, values printed on marks, a 1-line takeaway title, units, "synthetic" or "illustrative" note). Report mock-ups are generic and drawn from the synthetic data (no product screenshots, no vendor logos). Data models are drawn as star diagrams (fact centre, dimensions around it, one-way filter arrows). Code windows use Shiki with JetBrains Mono, line highlights in narration order; all code and data are synthetic and labelled "illustrative: test in your own environment".
- Numbers on counters and charts are only figures spoken in the script, its ON SCREEN / SCREEN briefs, or the synthetic data of the fact-reference article, labelled "synthetic" or "illustrative" on screen.
- **Asset policy for every photo and B-roll brief (Standard 3.4):** Pexels, Pixabay or Unsplash only (free licences; credit anyway as "Photos: Pexels / Pixabay / Unsplash contributors" in the description). Log URL, author, licence and download date in assets/manifest.csv. No logos or trademarks, no identifiable people in endorsing or sensitive contexts, no real client sites or names, no editorial-only images, no AI images that imitate product screens. Every photo moves (Ken Burns 100 to 108% or a gentle pan).
- Chapter bar on every frame except the title slide, full-frame presenter open and close, and end card. Chapter wipe = 0.6 s accent-colour wipe with whoosh.

---

## 1. Why reports break quietly

[[T01 hook_burst | id=S01 | text="It ran. It looked fine. Wrong rows." | broll="Full-bleed B-roll: a report printing from an office printer, slow push-in, nothing readable" | kw="office printer printing report; printer pages close up" | src="Pexels or Pixabay video" | motion="B-roll push-in from frame 1; It ran. and It looked fine. punch in white; Wrong rows. stamps in red at 2.4 s" | sfx=whoosh | beats=1.5;3.0;4.5;6.0;7.5;9.0;10.5;12.0;13.5;15.0;16.5;18.0;19.5;21.0;22.5;24.0;25.5;27.0;28.5;30.0 | est="0:00.0-0:04.5 (5 s)"]]

**NARRATION:** Reports rarely fail a database move because of page margins
[[TS title_slide | id=S02 | text="Moving BIRT and Cognos Reports to DB2: A SQL Dialect Cookbook for ORACLE and SQL SERVER" | series="Moving to Maximo Application Suite 9.2" | brief="House-style title slide, Maximo blue; three dialect tokens (ORACLE red, SQL SERVER slate, DB2 blue) slide in under the title; SCAITECHS logo; no episode number on screen" | motion="house-style title slide; elements slide in staggered 0.1 s" | beats=1.5;3.0;4.5;6.0;7.5;9.0;10.5;12.0;13.5;15.0;16.5;18.0;19.5;21.0;22.5;24.0;25.5;27.0;28.5;30.0 | hold=0.4 | est="0:04.5-0:06.2 (2 s)"]]
or chart colours.
[[CW chapter_wipe | id=S03 | text="Chapter 1 - Why reports break quietly" | chapter=1 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="0:06.2-0:06.8 (1 s)"]]
[[T02 presenter | id=S04 | text="The failures hide in the SQL" | slot=[MEI ON SCREEN] | layout=split, Mei left, head fully in frame | staging="Mei standing at the board, tablet in hand" | lower_third="Line 1: Mei, AI presenter, SCAITECHS Academy; line 2: DATA, ANALYTICS AND REPORTING; AI-presenter label (4 s)" | photo="Right half: animated keyword stack on navy" | src="own render" | motion="lower third slides in at 0.5 s; keywords build on the right half as spoken" | beats=1.5;3.0;4.5;6.0;7.5;9.0;10.5;12.0;13.5;15.0;16.5;18.0;19.5;21.0;22.5;24.0;25.5;27.0;28.5;30.0 | est="0:06.8-0:17.5 (11 s)"]]
They fail inside the SQL,
[[+ step=2 | text="The worst ones don't fail" | motion="keyword 1"]]
and the worst ones do not fail at all,
[[+ step=3 | text="They run. They look fine." | motion="keyword 2"]]
because they run, they look fine,
[[+ step=4 | text="Wrong rows" | motion="keyword 3 in red"]]
and they return the wrong rows.

[[T08 metric | id=S05 | text="400 custom reports (synthetic)" | brief="Synthetic utility Northmere Water: 400 maintenance and inventory reports, a decade old, written against ORACLE or SQL SERVER, consolidating onto DB2" | motion="counter ticks 0 to 400 over 1.2 s; report icons fill a grid; ORACLE and SQL SERVER tokens tint the icons" | sfx=tick | illustrative=true | beats=1.5;3.0;4.5;6.0;7.5;9.0;10.5;12.0;13.5;15.0;16.5;18.0;19.5;21.0;22.5;24.0;25.5;27.0;28.5;30.0 | est="0:17.5-0:35.3 (18 s)"]]

**NARRATION:** Picture a synthetic utility we will call Northmere Water,
[[+ step=2 | text="400 reports" | motion="counter lands"]]
with four hundred custom maintenance
[[+ step=3 | text="Written against ORACLE" | motion="red token tints half the icons"]]
and inventory reports written over a decade against ORACLE
[[+ step=4 | text="or SQL SERVER" | motion="slate token tints the rest"]]
or SQL SERVER.
[[+ step=5 | text="Consolidating onto DB2" | motion="all icons flow into a DB2 cylinder"]]
When it consolidates onto DB2 on the way to
[[+ step=6 | text="Maximo Manage in Maximo Application Suite 9.2" | motion="target card slides in"]]
Maximo Manage in Maximo Application Suite 9.2,
[[PH photo | id=X01 | text="Northmere Water (synthetic)" | tag="Synthetic example" | photo="Full-bleed: water treatment plant tanks and walkways, no people, no logos" | kw="water treatment plant; water utility tanks" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns pan; caption slides in" | est="0:35.3-0:37.0 (2 s)"]]
dozens of queries either
[[T04 architecture | id=X02 | text="Three ways a report breaks" | brief="Three cards on a noise scale: Won't compile (noisy, found early); Wrong rows (silent: drops or adds records); Blank labels (silent: text joined to NULL becomes nothing)" | motion="cards draw on one by one as named; a loudness meter under the cards drops from loud to silent" | est="0:37.0-0:52.7 (16 s)"]]
refuse to compile, or
[[+ step=9 | text="Wrong rows" | motion="card 2 draws"]]
quietly drop work orders, miss a status, or
[[+ step=10 | text="Blank labels" | motion="card 3 draws"]]
turn a label into nothing at all.
[[+ step=11 | text="Won't compile = the lucky ones" | motion="card 1 glows green"]]
The ones that refuse to compile are the lucky ones, because somebody notices them on the first test run.

[[T15 challenger | id=S06 | text="Can't AI just translate the whole report library for us?" | who=[FRENCH CHALLENGER] | voice="Gemini Puck (provisional)" | motion="challenger avatar chip slides in with speech bubble; kinetic question text; music dips" | est="0:52.7-0:57.2 (5 s)"]]

**[FRENCH CHALLENGER]:** Can't AI just translate the whole report library for us?

[[T03 pip | id=S07 | text="AI drafts. People prove." | pip=Mei | main="Three-step strip: AI draft (no client data, no schemas in public models); human review of every rewrite; proof against real results; then the cookbook and the production line" | motion="Mei PiP slides in; steps tick in as spoken" | est="0:57.2-1:22.9 (26 s)"]]

**NARRATION:** It can draft the translations and save weeks of typing.
[[+ step=2 | text="No client data or schemas in public models" | motion="step 1 badge"]]
But keep client data and schemas out of public models,
[[+ step=3 | text="Review every rewrite; prove it" | motion="steps 2 and 3 tick"]]
have a person review every rewrite, and prove each report against real results before anyone signs it off.
[[+ step=4 | text="The cookbook" | motion="book icon pops"]]
In this episode we build the cookbook those reviewers need,
[[+ step=5 | text="The production line: 400 on time" | motion="conveyor icon pops"]]
and then the production line that gets four hundred reports across on time.

---

## 2. Compatibility mode is not the answer

[[CW chapter_wipe | id=S08 | text="Chapter 2 - Compatibility mode" | chapter=2 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="1:22.9-1:23.5 (1 s)"]]

[[PH photo | id=S09 | text="Can DB2 pretend to be ORACLE?" | photo="Full-bleed: theatre masks on a dark table, soft light" | kw="theatre masks dark; drama masks table" | src="Pexels, Pixabay or Unsplash" | motion="slow push-in; caption types in" | est="1:23.5-1:29.7 (6 s)"]]

**NARRATION:** The first question is always the same: can DB2 simply pretend to be ORACLE?
[[T12 code | id=N01 | text="The DB2 compatibility vector" | lang=shell | motion="terminal types the registry setting; ORA profile highlights; a note slides in: applies before the database is created" | illustrative=true | label="Illustrative, confirm for your release" | est="1:29.7-1:40.8 (11 s)"]]
There is a compatibility setting, the DB2 compatibility vector, and with the ORACLE profile it switches on ROWNUM,
[[+ step=3 | text="ROWNUM, DUAL, CONNECT BY, ORACLE types and dates" | motion="feature chips pop on the editor"]]
DUAL, CONNECT BY, ORACLE data types and ORACLE-style dates.

[[T14 timeline | id=N02 | text="Creation-time only" | motion="line draws (linear): CREATE DATABASE (vector applied here); later: a new setting only affects newly created databases" | beats=1.5;3.0 | est="1:40.8-1:47.9 (7 s)"]]
**NARRATION:** The catch is that the most important parts only apply when the database is first created.
[[T11 pitfall | id=X15 | text="Retrofitting ORACLE behaviour to Maximo Manage" | fix="Fix: rewrite every data set in portable SQL" | motion="warning icon shakes once; table icons flicker as dates and empty strings change; card flips to blue Fix" | est="1:47.9-2:06.9 (19 s)"]]
You cannot switch them on later, because a new setting only affects newly created databases.
[[+ step=6 | text="Every table: dates and empty strings change" | motion="table icons flicker"]]
Retrofitting a standard Maximo Manage database with instance-wide ORACLE behaviour would change how every table handles dates
[[+ step=7 | text="Nobody can test that fully" | motion="question marks over the tables"]]
and empty strings, which is exactly the kind of change nobody can test fully.

[[T06 matrix | id=S10 | text="Why flags are not the fix" | brief="Grid (YAML S10): ORACLE and SQL SERVER rows; columns: compatibility mode, when it applies, verdict" | motion="grid builds row by row; SQL SERVER cell No SQL SERVER mode pops red; Portable SQL column highlights blue" | est="2:06.9-2:34.6 (28 s)"]]

**NARRATION:** For SQL SERVER reports the picture is simpler, because
[[+ step=2 | text="No SQL SERVER mode" | motion="SQL SERVER row: ISNULL, TOP, GETDATE, + break"]]
DB2 has no SQL SERVER compatibility mode.
ISNULL, TOP, GETDATE and plus-sign concatenation simply break.
[[+ step=3 | text="Check once with your DBA" | motion="DBA badge pops"]]
So check the database settings once with your DBA, record the answer,
[[+ step=4 | text="Rewrite in clean, portable SQL" | motion="Portable SQL column highlights"]]
and then rewrite every data set in clean, portable SQL.
Reports written that way
[[+ step=5 | text="Portable SQL survives the next upgrade" | motion="upgrade arrow passes through"]]
survive the next upgrade too, and they read the same whichever database the next team inherits.

---

## 3. Nulls, CASE and strings

[[CW chapter_wipe | id=S11 | text="Chapter 3 - Nulls, CASE and strings" | chapter=3 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="2:34.6-2:35.2 (1 s)"]]

[[T12 code | id=S12 | text="Null replacement, three dialects" | lang=SQL | motion="three-column editor: ORACLE, SQL SERVER, DB2; NVL and ISNULL strike through red; COALESCE slides in green; CAST line highlights" | illustrative=true | est="2:35.2-2:55.5 (20 s)"]]

**NARRATION:** Here is the cookbook, three columns at a time, starting with null replacement.
[[+ step=2 | text="NVL, ISNULL" | motion="ORACLE and SQL SERVER lines highlight"]]
ORACLE uses NVL, SQL SERVER uses ISNULL, and
[[+ step=3 | text="DB2: COALESCE" | motion="COALESCE slides in"]]
on DB2 you use COALESCE.
Watch the types, because DB2 wants compatible types across every argument,
[[+ step=4 | text="Cast numbers to text explicitly" | motion="CAST line highlights"]]
so cast a number to text explicitly when you mix them.

[[T11 pitfall | id=S13 | text="Simple CASE WHEN NULL never matches" | fix="Fix: searched CASE: CASE WHEN status IS NULL" | motion="DECODE line shows; simple CASE line flashes red; card flips to the searched form in blue" | est="2:55.5-3:13.7 (18 s)"]]

**NARRATION:** DECODE becomes a CASE expression, and there is one trap here.
[[+ step=2 | text="DECODE: two NULLs equal" | motion="DECODE line highlights"]]
DECODE treats two NULLs as equal, but a simple CASE that says when NULL never matches,
[[+ step=3 | text="NULL = NULL is unknown" | motion="simple CASE flashes red"]]
because NULL equals NULL is unknown.
Always use the searched form, case when status is NULL.

[[T07 comparison | id=N03 | text="Concatenation: + or ||, and NULL" | left="SQL SERVER: firstname + ' ' + lastname" | right="DB2: firstname || ' ' || lastname" | motion="columns slide in; a NULL firstname is fed to both; rows reveal the results in narration order" | est="3:13.7-3:31.0 (17 s)"]]
**NARRATION:** Concatenation differs as well, because SQL SERVER uses a plus sign, while DB2 uses the double pipe.
[[+ step=5 | text="ORACLE: empty string is NULL, ignored" | motion="ORACLE row result: Smith"]]
On ORACLE, an empty string is NULL and is quietly ignored when you join text,
[[+ step=6 | text="DB2: NULL in, NULL out" | motion="DB2 row result: NULL in red"]]
but on DB2 anything joined to NULL becomes NULL.
[[T12 code | id=S14 | text="Wrap nullable columns; mind LOCATE order" | lang=SQL | motion="COALESCE-wrapped concatenation types; then LOCATE vs INSTR argument order animates with arrows swapping places" | illustrative=true | label="Illustrative, confirm for your release" | est="3:31.0-3:47.2 (16 s)"]]
Wrap every nullable column in COALESCE before you join it.

**NARRATION:** Finding text is an easy one to miss.
[[+ step=2 | text="LOCATE: search string first" | motion="LOCATE arguments highlight"]]
LOCATE on DB2 takes the search string first, like CHARINDEX on SQL SERVER,
[[+ step=3 | text="INSTR: the reverse" | motion="INSTR arguments swap"]]
but the reverse of INSTR on ORACLE.

[[T15 challenger | id=S15 | text="And what about a status filter that worked fine on SQL SERVER?" | who=[SPANISH CHALLENGER] | voice="Gemini Leda (provisional)" | motion="challenger avatar chip slides in with speech bubble; kinetic question text; music dips" | est="3:47.2-3:52.5 (5 s)"]]

**[SPANISH CHALLENGER]:** And what about a status filter that worked fine on SQL SERVER?

[[PH photo | id=S16 | text="comp is not COMP on DB2" | photo="Full-bleed: macro shot of a keyboard Caps Lock key" | kw="caps lock key macro; keyboard key close up" | src="Pexels, Pixabay or Unsplash" | pip=Mei | motion="Ken Burns 100 to 108%; caption types comp then COMP with a not-equal sign" | est="3:52.5-4:10.3 (18 s)"]]

**NARRATION:** SQL SERVER databases are often case-insensitive, so comp in lower case matched COMP.
[[+ step=2 | text="UPPER on both sides" | motion="UPPER chip on both operands"]]
DB2 is case-sensitive by default, so normalise user text with UPPER on both sides,
[[+ step=3 | text="UPPER on an indexed column can skip the index" | motion="index icon greys out"]]
and remember that wrapping an indexed column in UPPER can stop the index being used.

---

## 4. Dates and durations

[[CW chapter_wipe | id=S17 | text="Chapter 4 - Dates and durations" | chapter=4 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="4:10.3-4:10.9 (1 s)"]]

[[T12 code | id=S18 | text="Date arithmetic across dialects" | lang=SQL | motion="three-column editor; SYSDATE and GETDATE strike to CURRENT TIMESTAMP; + 0.5 strikes to + 12 HOURS; DATEADD strikes to the labelled form" | illustrative=true | est="4:10.9-4:36.5 (26 s)"]]

**NARRATION:** Dates cause the most silent drift in any report library.
SYSDATE and GETDATE both
[[+ step=2 | text="CURRENT TIMESTAMP" | motion="line 1 highlights"]]
become CURRENT TIMESTAMP.
Adding days or hours uses labelled durations,
[[+ step=3 | text="+ 30 DAYS, + 12 HOURS" | motion="line 2 highlights"]]
written out in full, such as plus thirty DAYS or plus twelve HOURS.
[[+ step=4 | text="+ 0.5 becomes + 12 HOURS" | motion="line 3 strike and replace"]]
Fractional days in ORACLE, like plus nought point five, must become plus twelve HOURS,
[[+ step=5 | text="DATEADD: same labelled form" | motion="line 4 strike and replace"]]
and DATEADD on SQL SERVER becomes the same labelled form.

[[PH photo | id=S19 | text="Whole days: DAYS() minus DAYS()" | photo="Full-bleed: tear-off desk calendar pages, shallow focus, no brand" | kw="desk calendar pages; calendar close up" | src="Pexels, Pixabay or Unsplash" | motion="pages flip once; caption slides in" | est="4:36.5-4:45.2 (9 s)"]]

**NARRATION:** For whole days between two dates, use the DAYS function on each date
[[+ step=2 | text="DAYS(d2) - DAYS(d1)" | motion="formula types in the caption"]]
and subtract one result from the other.
[[T08 metric | id=N04 | text="Bare subtraction: a packed duration" | motion="left counter 45 days; right counter ticks to 115 in red; label: packed date duration, not a day count" | sfx=tick | illustrative=true | est="4:45.2-5:05.5 (20 s)"]]
Subtracting dates directly on DB2 returns a packed date duration, not a count of days.
[[+ step=4 | text="45 days old" | motion="left counter lands on 45"]]
A job forty-five days old, for example, can come back as one hundred
[[+ step=5 | text="= 1 month, 15 days" | motion="decoder ring splits 115"]]
and fifteen, meaning one month and fifteen days.
[[+ step=6 | text="It comes back later" | motion="bookmark icon pops"]]
Keep that one in mind, because it comes back in the scenarios later.

[[T15 challenger | id=S20 | text="Does the same problem affect timestamps as well as dates?" | who=[FRENCH CHALLENGER] | voice="Gemini Puck (provisional)" | motion="challenger avatar chip slides in with speech bubble; kinetic question text; music dips" | est="5:05.5-5:10.0 (5 s)"]]

**[FRENCH CHALLENGER]:** Does the same problem affect timestamps as well as dates?

[[T03 pip | id=S21 | text="Timestamp minus timestamp: packed, too" | pip=Mei | main="Code strip: TIMESTAMP('2026-03-02-08.00.00') - TIMESTAMP('2026-03-01-08.00.00') returns 1000000 (1 day, packed); then the labelled-duration rule card" | motion="Mei PiP slides in; result ticks to 1000000; decoder ring splits it into 1 day 00:00:00" | illustrative=true | est="5:10.0-5:38.2 (28 s)"]]

**NARRATION:** It does, and it is even less obvious there.
Timestamp minus timestamp returns a packed value of years, months,
[[+ step=2 | text="1 day = 1000000" | motion="result ticks"]]
days, hours, minutes and seconds, so one day comes back as one million.
[[+ step=3 | text="Compared with plain days: wrong" | motion="red cross"]]
Any report that compares that result with a plain number of days is wrong.
[[+ step=4 | text="Labelled durations or DAYS()" | motion="rule card slides in"]]
The rule for the whole library is that date arithmetic always uses labelled durations
[[+ step=5 | text="Never bare subtraction" | motion="minus sign struck through"]]
or the DAYS function, never bare subtraction.

---

## 5. Joins and row limits

[[CW chapter_wipe | id=S22 | text="Chapter 5 - Joins and row limits" | chapter=5 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="5:38.2-5:38.8 (1 s)"]]

[[PH photo | id=S23 | text="Outer joins: care in both directions" | photo="Full-bleed: aerial view of a road junction with lanes merging, no signage" | kw="road junction aerial; highway interchange from above" | src="Pexels, Pixabay or Unsplash" | motion="slow aerial drift; caption slides in" | est="5:38.8-5:42.0 (3 s)"]]

**NARRATION:** Outer joins need care in both directions.
[[T07 comparison | id=N05 | text="Filter in ON vs WHERE" | left="ON: optional-table filter, unmatched rows kept" | right="WHERE: the outer join becomes an inner join" | motion="two result grids slide in; rows with no location stay on the left and fall away on the right" | label="Illustrative, confirm for your release" | est="5:42.0-6:03.6 (22 s)"]]
Rewrite the ORACLE plus sign as a standard LEFT OUTER JOIN, and then watch where the filter lands.
[[+ step=3 | text="Filter on the optional table: ON" | motion="left column rows stay, NULL rows kept"]]
A filter on the optional table belongs in the ON clause.
[[+ step=4 | text="In WHERE: an inner join" | motion="right column NULL rows vanish"]]
Put it in the WHERE clause instead, and your outer join silently becomes an inner join,
[[+ step=5 | text="Every unmatched row dropped" | motion="dropped rows fall away in red"]]
dropping every row that had no match.

[[T12 code | id=S24 | text="Joins, limits and hierarchies" | lang=SQL | motion="FETCH FIRST n ROWS ONLY types after ORDER BY; ROWNUM and TOP strike through; ROW_NUMBER CTE types, rn = 1 highlights" | illustrative=true | label="Illustrative, confirm for your release" | est="6:03.6-6:28.8 (25 s)"]]

**NARRATION:** Row limits move to FETCH FIRST, placed at the very end,
[[+ step=2 | text="FETCH FIRST after ORDER BY" | motion="line highlights"]]
after the ORDER BY.
ROWNUM on ORACLE and TOP on SQL SERVER both become FETCH FIRST n ROWS ONLY.
[[+ step=3 | text="Latest meter reading per asset" | motion="CTE starts typing"]]
For the latest meter reading per asset,
[[+ step=4 | text="ROW_NUMBER, partitioned by asset" | motion="PARTITION BY highlights"]]
use ROW_NUMBER in a CTE, partitioned by asset and ordered by reading date descending,
[[+ step=5 | text="Keep row 1" | motion="WHERE rn = 1 highlights"]]
and keep the first row of each partition.

[[T04 architecture | id=S25 | text="Hierarchies: recursive CTE or LOCANCESTOR" | brief="Left: location tree built by a recursive CTE with a depth guard (loop in the data is stopped). Right: LOCANCESTOR table already holding every parent of every location; ASSETANCESTOR for assets" | motion="tree draws level by level; a loop edge appears and is cut at the depth guard; right panel: ancestor rows slide in" | est="6:28.8-6:54.0 (25 s)"]]

**NARRATION:** Hierarchies written with CONNECT BY become a recursive CTE with a depth guard,
[[+ step=2 | text="Depth guard" | motion="loop edge cut"]]
so a loop in the data cannot run forever.
[[+ step=3 | text="Or join to LOCANCESTOR" | motion="right panel slides in"]]
For locations, a simpler route is usually a join to the LOCANCESTOR table,
[[+ step=4 | text="Every parent of every location" | motion="ancestor rows slide in"]]
which already holds every parent of every location.
[[+ step=5 | text="ASSETANCESTOR: same pattern, every database" | motion="asset tree mirrors the location tree"]]
The same pattern works for assets with ASSETANCESTOR, and it gives the same answer on every database.

---

## 6. Inside a Maximo BIRT report

[[CW chapter_wipe | id=S26 | text="Chapter 6 - Inside a BIRT report" | chapter=6 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="6:54.0-6:54.6 (1 s)"]]

[[PH photo | id=S27 | text="The SQL lives in a scripted data set" | photo="Full-bleed: developer's hands on a keyboard, screen out of focus" | kw="hands typing keyboard dark; developer typing" | src="Pexels, Pixabay or Unsplash" | motion="slow push-in; caption slides in" | est="6:54.6-7:08.7 (14 s)"]]

**NARRATION:** Now comes the part most cookbooks miss.
[[+ step=2 | text="Not a plain data set" | motion="caption line 2"]]
In a Maximo BIRT report, the SQL usually is not sitting in a plain data set.
[[+ step=3 | text="A scripted data set, in JavaScript" | motion="JS badge pops"]]
It lives in a scripted data set, written as JavaScript.

[[T05 migration_path | id=S28 | text="Anatomy of a scripted data set" | from="Open method: builds the SQL text" | to="Fetch method: binds columns by alias" | steps="Where parameter from the application list" | motion="from card left, to card right; the where-parameter chevron drops in from above carrying a query chip" | est="7:08.7-7:41.4 (33 s)"]]

**NARRATION:** The statement is built as a text string in the open method, often from several pieces, and then
[[+ step=2 | text="Fetch: row by row, binds each column" | motion="to card glows"]]
read row by row in the fetch method, which binds each output column.
On top of that,
[[+ step=3 | text="Where parameter from the list" | motion="chevron drops in with a query chip"]]
the where parameter can arrive from the application list, carrying whatever query the user had applied.
[[+ step=4 | text="Search the design file for select" | motion="search icon sweeps"]]
So search the report design file for select, then
[[+ step=5 | text="Read the whole open method" | motion="every place the string grows highlights"]]
read the whole open method, not just the first line, and list every place the string is extended.

[[T15 challenger | id=S29 | text="Why does the alias matter if the query already runs?" | who=[SPANISH CHALLENGER] | voice="Gemini Leda (provisional)" | motion="challenger avatar chip slides in with speech bubble; kinetic question text; music dips" | est="7:41.4-7:45.9 (5 s)"]]

**[SPANISH CHALLENGER]:** Why does the alias matter if the query already runs?

[[T03 pip | id=S30 | text="The driver returns base name and alias" | pip=Mei | main="Fetch bindings: three DESCRIPTION columns from WORKORDER, ASSET and LOCATIONS collide on one binding" | motion="Mei PiP slides in; three DESCRIPTION chips fall into one slot and flash red" | est="7:45.9-7:52.1 (6 s)"]]

**NARRATION:** Because the DB2 JDBC driver returns the base column name and the alias separately.
[[KT kinetic | id=X12 | text="Three tables. One DESCRIPTION column." | sfx=tick | motion="words punch in; DESCRIPTION in JetBrains Mono" | est="7:52.1-7:56.2 (4 s)"]]
Work order, asset and location all have a description column.
[[T12 code | id=X13 | text="Unique aliases, matching bindings" | lang=SQL and JavaScript | motion="SELECT with wo_desc, asset_desc, loc_desc aliases types; fetch bindings type underneath; matching names highlight in pairs" | illustrative=true | label="Illustrative, confirm for your release" | est="7:56.2-8:11.5 (15 s)"]]
Without unique aliases, the bindings in the fetch method collide, and the report errors or shows the wrong field.
[[+ step=4 | text="Bindings use exactly those names" | motion="pairs highlight"]]
Give every calculated or repeated column its own alias, and make the fetch bindings use exactly those names.

---

## 7. Before and after, one report

[[CW chapter_wipe | id=S31 | text="Chapter 7 - Before and after" | chapter=7 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="8:11.5-8:12.1 (1 s)"]]

[[PH photo | id=S32 | text="Work order cost report (synthetic), ORACLE version" | tag="Synthetic example" | photo="Full-bleed: printed cost report pages on a desk, top-down, numbers not readable" | kw="printed report desk top view; financial report pages" | src="Pexels, Pixabay or Unsplash" | motion="slow top-down pan; caption builds the ORACLE constructs one by one" | est="8:12.1-8:32.4 (20 s)"]]

**NARRATION:** Here is a real-shaped example, fully synthetic, of a work order cost report on ORACLE.
[[+ step=2 | text="NVL; DECODE" | motion="red chips"]]
It uses NVL for costs and DECODE for the status.
[[+ step=3 | text="TRUNC(SYSDATE) - reportdate; (+) joins" | motion="red chips"]]
It calculates age as truncated SYSDATE minus report date, uses plus-sign joins to locations,
[[+ step=4 | text="ROWNUM <= 500 before ORDER BY" | motion="red chip pulses"]]
and takes ROWNUM five hundred before the ORDER BY.

[[T12 code | id=S33 | text="Before and after, one report" | lang=SQL | motion="diff mode: ORACLE lines strike red, DB2 lines slide in green in narration order: COALESCE, searched CASE, DAYS minus DAYS, LEFT OUTER JOIN with site in ON, CURRENT TIMESTAMP - 90 DAYS, aliases, FETCH FIRST after ORDER BY" | illustrative=true | label="Illustrative, confirm for your release" | est="8:32.4-9:00.1 (28 s)"]]

**NARRATION:** After conversion, it uses COALESCE, a searched CASE, and DAYS of CURRENT TIMESTAMP minus DAYS of the report date
[[+ step=2 | text="DAYS minus DAYS: a true age" | motion="age line slides in green"]]
for a true age.
The join becomes a LEFT OUTER JOIN, with
[[+ step=3 | text="LEFT OUTER JOIN, site in ON" | motion="join lines replace"]]
the site match kept in the ON clause, and ninety days ago becomes CURRENT TIMESTAMP minus ninety DAYS.
[[+ step=4 | text="Every column aliased" | motion="alias column highlights"]]
Every calculated column gets its own alias, so the fetch bindings match what the DB2 driver returns.

[[T08 metric | id=S34 | text="500 rows: cut then sort, or the latest 500?" | motion="two counters: Before 500 (first 500 rows found, then sorted) and After 500 (500 most recent); the After counter turns blue with a tick; label: the change is the fix" | sfx=tick | est="9:00.1-9:23.7 (24 s)"]]

**NARRATION:** One more change is worth telling the report owner about.
[[+ step=2 | text="Old: cut 500, then sort" | motion="before counter"]]
The old version cut five hundred rows, then sorted them.
[[+ step=3 | text="New: the 500 most recent" | motion="after counter turns blue"]]
The new one returns the five hundred most recent, as the title always promised,
[[+ step=4 | text="The change is the fix" | motion="tick"]]
so the output changes, and that change is the fix.
[[+ step=5 | text="Prefer platform-neutral helpers to SYSDATE" | motion="helper chip slides in"]]
Where a report hard-codes SYSDATE, prefer the Maximo report library's platform-neutral helpers,
[[KT kinetic | id=X11 | text="Confirm method names per release." | sfx=tick | motion="words punch in; blue underline sweep" | est="9:23.7-9:27.0 (3 s)"]]
and confirm the method names for your release.

---

## 8. Cognos, four layers to move

[[CW chapter_wipe | id=S35 | text="Chapter 8 - Cognos, four layers" | chapter=8 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="9:27.0-9:27.6 (1 s)"]]

[[T04 architecture | id=S36 | text="Four Cognos layers to move" | brief="Layer stack: Connection; Framework model; Native SQL; Packages and reports" | motion="stack builds bottom-up as each layer is named; active layer glows" | est="9:27.6-9:43.7 (16 s)"]]

**NARRATION:** If your Maximo data also feeds Cognos Analytics, the move touches four layers.
[[+ step=2 | text="Layer 1: data source connection" | motion="layer 1 glows"]]
The first layer is the data source connection.
Create the DB2 connection with
[[+ step=3 | text="Same data source name, pointed at DB2" | motion="DB2 token docks"]]
the same data source name, so packages and reports keep finding it,
[[T13 checklist | id=X14 | text="Connection and model checks" | items="Test sign-on and schema first; Recheck metadata against DB2; Date vs timestamp, decimal precision; Relationships and determinants" | motion="items tick in as spoken; progress ring fills" | sfx=tick | est="9:43.7-9:56.1 (12 s)"]]
and test the sign-on and schema before anything else.

**NARRATION:** The second layer is the framework model.
[[+ step=5 | text="Date vs timestamp; decimal precision" | motion="item 3 ticks"]]
Recheck the metadata against DB2, confirm date versus timestamp and decimal precision, and
[[KT kinetic | id=X10 | text="Re-verify relationships and determinants." | sfx=tick | motion="words punch in; blue underline sweep" | est="9:56.1-9:57.8 (2 s)"]]
re-verify relationships and determinants.

[[PH photo | id=S37 | text="Native SQL: rewrite, or let Cognos generate it" | photo="Full-bleed: stacked slate stones balanced in layers, dark background" | kw="stacked stones layers; balanced stones dark" | src="Pexels, Pixabay or Unsplash" | motion="slow push-in; caption builds per layer" | est="9:57.8-10:35.8 (38 s)"]]

**NARRATION:** The third layer is native SQL and pass-through query subjects.
[[+ step=2 | text="ORACLE or SQL SERVER dialect inside" | motion="caption line 2"]]
These carry ORACLE or SQL SERVER dialect, so rewrite them with the cookbook.
[[+ step=3 | text="Better: model query subjects" | motion="caption line 3"]]
Better still, replace them with model query subjects, and let Cognos generate the right dialect for whatever database it is
[[+ step=4 | motion="Cognos generates the dialect chip pops"]]
connected to.

**NARRATION:** The fourth layer is the packages and reports themselves.
[[+ step=5 | text="Republish; same prompts on both; compare totals" | motion="layer 4 caption"]]
Republish the packages, then run every report with the same prompt values on both databases and compare the totals.
[[+ step=6 | text="Data modules: repoint, reload, retest dates" | motion="caption line 5"]]
Data modules follow the same pattern: repoint the connection, reload the metadata, and retest the date calculations.

---

## 9. The library workflow

[[CW chapter_wipe | id=S38 | text="Chapter 9 - The library workflow" | chapter=9 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="10:35.8-10:36.4 (1 s)"]]

[[T06 matrix | id=S39 | text="Inventory first" | brief="Inventory grid mock-up: report design or Cognos specification / owner / last run date / consumers; synthetic placeholder rows" | motion="grid builds row by row; owner column highlights" | illustrative=true | est="10:36.4-10:50.0 (14 s)"]]

**NARRATION:** Converting one report is easy, but converting four hundred on time needs a production line.
[[+ step=2 | text="Owner, last run date, consumers" | motion="columns highlight"]]
Start by inventorying every report design and Cognos specification, with its owner, last run date and consumers.

[[T14 timeline | id=S40 | text="The report production line" | motion="line draws (linear); stations pop as named: Retire first; Classify; Convert in batches; Diff; Measure" | beats=1.5;3.0 | hold=1.5 | est="10:50.0-11:05.2 (15 s)"]]

**NARRATION:** Then
[[+ step=2 | text="Retire first" | motion="station 1 pops"]]
retire before you convert.
Reports nobody has run in twelve months, and nobody needs for audit,
[[+ step=3 | text="A third of the work, or more" | motion="a third of the line greys out"]]
go first, and in most libraries that removes a third of the work
or more.
[[T09 chart | id=N06 | text="Retire a third, classify the rest" | motion="donut draws: one third greys out as retired; the rest splits into three colour chips (green portable, amber mechanical rewrite, red logic change) without proportions" | illustrative=true | est="11:05.2-11:17.6 (12 s)"]]
Classify the rest into three colours: green is portable, amber is a mechanical rewrite, and
[[+ step=5 | text="Red: logic change" | motion="red chip lists hierarchies, date arithmetic, ROWNUM before ORDER BY"]]
red is a logic change, such as hierarchies, date arithmetic, or ROWNUM before ORDER BY.
[[PH photo | id=X03 | text="Batches by application area, one reviewer each" | photo="Full-bleed: factory assembly line with parts moving, no people identifiable" | kw="assembly line conveyor; production line factory" | src="Pexels, Pixabay or Unsplash" | motion="slow pan along the line; caption slides in" | est="11:17.6-11:22.2 (5 s)"]]
Convert in batches by application area, with one reviewer per batch.

[[T13 checklist | id=S41 | text="Diff on a frozen snapshot" | items="Row counts; Missing keys; Column values; NULL vs empty string; Owner sign-off on totals and spot checks" | motion="items tick in as spoken; a snowflake badge marks the snapshot" | sfx=tick | est="11:22.2-11:37.5 (15 s)"]]

**NARRATION:** Next, diff every converted report against the original on a frozen snapshot,
[[+ step=2 | text="Counts, keys, values, NULL vs empty" | motion="items tick"]]
checking row counts, missing keys, column values, and NULL against empty string.
[[+ step=3 | text="Owner signs off" | motion="signature line draws"]]
Sign off with the owner on totals and a few spot-checked records.

[[T15 challenger | id=S42 | text="How do I know whether the programme is on track?" | who=[FRENCH CHALLENGER] | voice="Gemini Puck (provisional)" | motion="challenger avatar chip slides in with speech bubble; kinetic question text; music dips" | est="11:37.5-11:42.0 (5 s)"]]

**[FRENCH CHALLENGER]:** How do I know whether the programme is on track?

[[T09 chart | id=S43 | text="Four measures, every week" | brief="Weekly programme dashboard mock-up: reports retired; reports converted per week; zero diff at first attempt (target line at 80%); open diffs older than five working days" | motion="four tiles assemble; the zero-diff gauge sweeps toward an 80% target line; the open-diffs tile shows an amber 5-working-day threshold" | illustrative=true | est="11:42.0-11:54.4 (12 s)"]]

**NARRATION:** Watch four measures every week: reports retired, reports converted per week,
[[+ step=2 | text="80% zero diff after the first batch" | motion="gauge reaches the target line"]]
the share with a zero diff at first attempt, aiming for eighty per cent after the first batch,
[[KT kinetic | id=X09 | text="No diff open over five days." | sfx=tick | motion="words punch in; amber underline sweep" | est="11:54.4-11:57.7 (3 s)"]]
and open diffs older than five working days.

---

## 10. Three synthetic scenarios

[[CW chapter_wipe | id=S44 | text="Chapter 10 - Three synthetic scenarios" | chapter=10 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="11:57.7-11:58.3 (1 s)"]]

[[T02 presenter | id=S45 | text="Three stories. Zero errors." | slot=[MEI ON SCREEN] | layout=full frame | staging="Mei seated at the meeting table, three story cards face down in front of her" | motion="gentle push-in; keyword types under Mei; three cards flip face up" | est="11:58.3-12:05.7 (7 s)"]]

**NARRATION:** Here are three stories, all invented and all very familiar, and none of them produced an error.

[[T09 chart | id=S46 | text="Labour cost down 7%? Check the join." | motion="two bars: before rehearsal (index 100), after first DB2 rehearsal (index 93) with a -7% label; then a magnifier finds the dropped work orders without a location" | illustrative=true | est="12:05.7-12:26.8 (21 s)"]]

**NARRATION:** A water utility's monthly cost report showed
[[+ step=2 | text="Labour costs down 7%" | motion="after bar drops"]]
labour costs down seven per cent after the first DB2 rehearsal.
[[+ step=3 | text="Site filter moved into WHERE" | motion="magnifier on the join"]]
The site filter had moved into the WHERE clause, turning the outer join into an inner join
[[+ step=4 | text="Work orders without a location: dropped" | motion="dropped rows fall away"]]
and dropping every work order without a location.
The result-set diff caught it in minutes.

[[T08 metric | id=S47 | text="45 days old shown as 115" | motion="left counter ticks to 45 days; right counter ticks to 115 in red; decoder splits 115 into 1 month, 15 days" | sfx=tick | est="12:26.8-12:36.3 (10 s)"]]

**NARRATION:** An estates team's ageing report got every open job's age wrong.
[[+ step=2 | text="Packed duration on DB2" | motion="decoder ring appears"]]
Current date minus a date returns a packed duration on DB2,
[[PH photo | id=X04 | text="Estates team (synthetic)" | tag="Synthetic example" | photo="Full-bleed: university or office estate buildings at dusk, no signage" | kw="office buildings dusk; estate buildings exterior" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns pan; caption slides in" | est="12:36.3-12:41.3 (5 s)"]]
so a job forty-five days old showed as one hundred
and fifteen.
[[T08 metric | id=X05 | text="11 more reports, same pattern" | motion="counter ticks 0 to 11; a search icon sweeps a report grid and lights 11 icons" | sfx=tick | est="12:41.3-12:48.3 (7 s)"]]
DAYS minus DAYS fixed it, and a library-wide search found eleven more reports with the same pattern.

[[T05 migration_path | id=S48 | text="Fleet operator (synthetic): the saved query" | from="Work order list" | to="BIRT report fails" | steps="Where parameter carrying a public saved query with NVL" | motion="from card left; the query chip travels with an NVL tag in red; to card flashes; a second lane from Report Administration runs green" | est="12:48.3-13:03.2 (15 s)"]]

**NARRATION:** A fleet operator's report ran perfectly from Report Administration and failed from the work order list.
[[+ step=2 | text="Public saved query with NVL" | motion="NVL tag pulses"]]
The report's own SQL was clean, but the where parameter carried a public saved query that still used NVL.
[[KT kinetic | id=X08 | text="Saved queries: on the checklist." | sfx=tick | motion="words punch in; blue underline sweep" | est="13:03.2-13:06.5 (3 s)"]]
Converting saved queries is now on their checklist.

[[T15 challenger | id=S49 | text="So what is the one habit worth keeping from all three?" | who=[SPANISH CHALLENGER] | voice="Gemini Leda (provisional)" | motion="challenger avatar chip slides in with speech bubble; kinetic question text; music dips" | est="13:06.5-13:11.5 (5 s)"]]

**[SPANISH CHALLENGER]:** So what is the one habit worth keeping from all three?

[[T03 pip | id=S50 | text="It ran is not proof" | pip=Mei | main="Result comparison panel: old output vs new output, key-by-key diff lines, mismatches highlighted" | motion="Mei PiP slides in; diff lines draw; mismatches pulse" | est="13:11.5-13:22.6 (11 s)"]]

**NARRATION:** Never accept that it ran as proof.
[[+ step=2 | text="Caught by comparing results" | motion="diff lines settle"]]
Every one of those reports ran, and each defect was caught by comparing results, not by reading error logs.

---

## 11. Close

[[CW chapter_wipe | id=S51 | text="Close" | chapter=11 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="13:22.6-13:23.2 (1 s)"]]

[[T13 checklist | id=S52 | text="Three takeaways" | items="Portable SQL, not compatibility flags; Fix saved queries as well as reports; Diff every report on a frozen snapshot" | motion="takeaways tick in as spoken; progress ring fills" | sfx=tick | est="13:23.2-13:32.3 (9 s)"]]

**NARRATION:** Three takeaways close this episode.
Use portable SQL,
[[+ step=2 | text="Portable SQL, not flags" | motion="takeaway 1 ticks"]]
not compatibility flags.
[[+ step=3 | text="Fix saved queries too" | motion="takeaway 2 ticks"]]
Fix the saved queries as well as the reports.
And
[[KT kinetic | id=X06 | text="Diff on a frozen snapshot." | sfx=tick | motion="words punch in; blue underline sweep" | est="13:32.3-13:37.3 (5 s)"]]
diff every report on a frozen snapshot before business users see it.
[[T03 pip | id=X07 | text="Full cookbook: 24 constructs side by side" | pip=Mei | main="Article card on scaitechs.com: the cookbook table with 24 constructs, three dialect columns" | motion="Mei PiP slides in; article card slides up; counter 24 ticks" | est="13:37.3-13:45.1 (8 s)"]]
The article on the topic page at scaitechs.com has the full cookbook, with all twenty-four constructs side by side.

[[EC end_card | id=S53 | text="Flavio Negri, Director and Chief Architect, SCAITECHS LTD" | contact="info@scaitechs.com; UK landline (house end card)" | pointers="Moving to Maximo Application Suite 9.2 series; full cookbook article on scaitechs.com" | disclaimer="General information only, not professional advice. SCAITECHS LTD accepts no responsibility for errors, calculations, information or advice. All companies, people, sites and figures are synthetic. IBM Maximo, Maximo Application Suite and Cognos are IBM products; Eclipse BIRT is an Eclipse Foundation project." | ai_notice="Mei is an AI-generated presenter. The voice is synthetic." | motion="end card elements slide in staggered" | beats=1.5;3.0;4.5 | est="13:45.1-14:15.8 (31 s)"]]

**NARRATION:** This video gives general information only, not professional advice.
[[+ step=2]]
SCAITECHS LTD accepts no responsibility for errors, calculations, information or advice.
All companies, people, sites and figures are synthetic.
[[+ step=3]]
IBM Maximo, Maximo Application Suite and Cognos are IBM products, and Eclipse BIRT is an Eclipse Foundation project.
[[+ step=4]]
The presenter and voice are AI-generated, so always validate with the vendor's documentation and your own testing.
[[+ step=5]]
Thanks for watching, and see you in the next episode.

## Data payloads (YAML, keyed by scene id)

Every code window is illustrative and synthetic, built only from constructs the narration names. Table and column names are Maximo-style examples. Have the Gemini technical review confirm every window before render.

```yaml
data:
  S05:   # T08 counter
    counters:
      - {label: "Custom maintenance and inventory reports (Northmere Water, synthetic)", value: "400", unit: ""}
  N01:   # T12 shell, illustrative
    caption: "Illustrative, confirm for your release"
    code: |
      # DB2 registry setting for the ORACLE compatibility profile (illustrative)
      db2set DB2_COMPATIBILITY_VECTOR=ORA
      db2stop
      db2start
      # key features apply only to databases created AFTER this point
      CREATE DATABASE <dbname> ...
    highlight_order: [2, 5]
    note: "Not for an existing Maximo Manage database: rewrite in portable SQL instead"
  S10:   # T06 matrix
    columns: [Source, "Compatibility mode on DB2", "When it applies", Verdict]
    rows:
      - [ORACLE, "Compatibility vector, ORACLE profile", "Only when the database is first created", "Not the fix"]
      - ["SQL SERVER", "None (no SQL SERVER mode)", "-", "ISNULL, TOP, GETDATE, + break"]
      - [Both, "Portable SQL", "Always", "Rewrite once, survive the next upgrade"]
  S12:   # T12 three dialects
    columns: [ORACLE, "SQL SERVER", DB2]
    code:
      ORACLE: "NVL(wo.actlabcost, 0)"
      SQL SERVER: "ISNULL(wo.actlabcost, 0)"
      DB2: "COALESCE(wo.actlabcost, 0)"
    extra: "COALESCE(CAST(wo.wopriority AS VARCHAR(10)), 'none')   -- compatible types"
  S13:   # T11 DECODE vs CASE
    wrong: "CASE wo.status WHEN NULL THEN 'No status' ELSE wo.status END   -- never matches"
    right: "CASE WHEN wo.status IS NULL THEN 'No status' ELSE wo.status END"
    oracle_original: "DECODE(wo.status, NULL, 'No status', wo.status)"
  N03:   # T07 concatenation with a NULL part
    columns: ["Input", "ORACLE", "DB2"]
    rows:
      - ["NULL || ' ' || 'Smith'", "' Smith' (empty string is NULL, ignored)", "NULL"]
  S14:   # T12 COALESCE and LOCATE
    caption: "Illustrative, confirm for your release"
    code: |
      COALESCE(p.firstname, '') || ' ' || COALESCE(p.lastname, '') AS person_name
      -- find text: argument order
      LOCATE('PUMP', a.description)        -- DB2: search string first
      CHARINDEX('PUMP', a.description)     -- SQL SERVER: search string first
      INSTR(a.description, 'PUMP')         -- ORACLE: search string second
    highlight_order: [1, 3, 5]
  S18:   # T12 date arithmetic
    columns: [ORACLE, "SQL SERVER", DB2]
    rows:
      - ["SYSDATE", "GETDATE()", "CURRENT TIMESTAMP"]
      - ["SYSDATE + 30", "DATEADD(day, 30, GETDATE())", "CURRENT TIMESTAMP + 30 DAYS"]
      - ["SYSDATE + 0.5", "DATEADD(hour, 12, GETDATE())", "CURRENT TIMESTAMP + 12 HOURS"]
      - ["TRUNC(SYSDATE) - wo.reportdate", "DATEDIFF(day, wo.reportdate, GETDATE())", "DAYS(CURRENT TIMESTAMP) - DAYS(wo.reportdate)"]
  N04:   # T08 packed duration
    counters:
      - {label: "True age", value: "45", unit: "days"}
      - {label: "CURRENT DATE - reportdate on DB2", value: "115", unit: "", colour: red, decode: "1 month, 15 days"}
  S21:   # T03 main
    code: "TIMESTAMP('2026-03-02-08.00.00') - TIMESTAMP('2026-03-01-08.00.00')   -- returns 1000000 (1 day, packed)"
  N05:   # T07 ON vs WHERE
    caption: "Illustrative, confirm for your release"
    left_sql: |
      FROM workorder wo
      LEFT OUTER JOIN locations l
        ON l.location = wo.location AND l.siteid = wo.siteid
    right_sql: |
      FROM workorder wo
      LEFT OUTER JOIN locations l ON l.location = wo.location
      WHERE l.siteid = wo.siteid      -- turns the outer join into an inner join
    note: "Rows shown as icons; no row counts are claimed"
  S24:   # T12 limits and latest per asset
    caption: "Illustrative, confirm for your release"
    code: |
      SELECT wo.wonum, wo.reportdate
      FROM   workorder wo
      ORDER BY wo.reportdate DESC
      FETCH FIRST 500 ROWS ONLY;

      WITH ranked AS (
        SELECT m.assetnum, m.metername, m.reading, m.readingdate,
               ROW_NUMBER() OVER (PARTITION BY m.siteid, m.assetnum, m.metername
                                  ORDER BY m.readingdate DESC) AS rn
        FROM   meterreading m )
      SELECT * FROM ranked WHERE rn = 1;
    highlight_order: [4, 8, 11]
  S25:   # T04 hierarchy
    left: "Recursive CTE with a depth guard (e.g. WHERE depth < 20)"
    right: "JOIN locancestor la ON la.location = l.location AND la.siteid = l.siteid"
    note: "ASSETANCESTOR: same pattern for assets"
  X13:   # T12 aliases and bindings
    caption: "Illustrative, confirm for your release"
    code: |
      SELECT wo.wonum, wo.description AS wo_desc,
             a.description AS asset_desc, l.description AS loc_desc
      ...
      row["wo_desc"]    = maximoDataSet.getString("wo_desc");
      row["asset_desc"] = maximoDataSet.getString("asset_desc");
      row["loc_desc"]   = maximoDataSet.getString("loc_desc");
    highlight_order: [1, 2, 4, 5, 6]
  S33:   # T12 diff, synthetic work order cost report
    caption: "Illustrative, confirm for your release"
    before: |
      SELECT wo.wonum,
             NVL(wo.actlabcost, 0) + NVL(wo.actmatcost, 0) AS cost,
             DECODE(wo.status, 'COMP', 'Complete', 'Open') AS state,
             TRUNC(SYSDATE) - wo.reportdate AS age,
             l.description
      FROM   workorder wo, locations l
      WHERE  wo.location = l.location(+)
        AND  wo.siteid = l.siteid(+)
        AND  wo.reportdate >= SYSDATE - 90
        AND  ROWNUM <= 500
      ORDER BY wo.reportdate DESC
    after: |
      SELECT wo.wonum,
             COALESCE(wo.actlabcost, 0) + COALESCE(wo.actmatcost, 0) AS cost,
             CASE WHEN wo.status = 'COMP' THEN 'Complete' ELSE 'Open' END AS state,
             DAYS(CURRENT TIMESTAMP) - DAYS(wo.reportdate) AS age_days,
             l.description AS loc_desc
      FROM   workorder wo
      LEFT OUTER JOIN locations l
             ON l.location = wo.location AND l.siteid = wo.siteid
      WHERE  wo.reportdate >= CURRENT TIMESTAMP - 90 DAYS
      ORDER BY wo.reportdate DESC
      FETCH FIRST 500 ROWS ONLY
  S34:   # T08
    counters:
      - {label: "Before: first 500 found, then sorted", value: "500", unit: "rows", colour: slate}
      - {label: "After: the 500 most recent", value: "500", unit: "rows", colour: blue}
  S36:   # T04 layers
    layers: ["Connection: same data source name, pointed at DB2", "Framework model: dates, precision, relationships, determinants", "Native SQL: rewrite, or model query subjects", "Packages and reports: same prompts, compare totals"]
  S39:   # T06 inventory mock-up (placeholders)
    columns: ["Report design / Cognos specification", Owner, "Last run", Consumers]
    rows:
      - ["<report_a>.rptdesign", "<owner>", "<date>", "<team>"]
      - ["<report_b> (Cognos)", "<owner>", "<date>", "<team>"]
  N06:   # T09 donut (only the spoken fraction)
    retired_share: "a third or more"
    classes: [{name: Green, meaning: portable}, {name: Amber, meaning: "mechanical rewrite"}, {name: Red, meaning: "logic change"}]
  S43:   # T09 programme dashboard mock-up
    tiles:
      - {label: "Reports retired", value: "<weekly>"}
      - {label: "Converted per week", value: "<weekly>"}
      - {label: "Zero diff at first attempt", target: "80% after the first batch"}
      - {label: "Open diffs older than", threshold: "5 working days"}
  S46:   # T09 index bars (spoken -7%)
    bars: [{label: "Before rehearsal", value: 100, unit: "index"}, {label: "After first DB2 rehearsal", value: 93, unit: "index", note: "-7%"}]
  S47:   # T08
    counters: [{label: "Real age", value: "45", unit: "days"}, {label: "Shown", value: "115", unit: "", colour: red}]
  X05:   # T08
    counters: [{label: "More reports with the same pattern", value: "11", unit: ""}]
```

## Short (2 to 3 min) and reel (40 to 60 s) cut plans from this scene plan

- **Short** (follow MAS92_Ep02_ShortReel_v1 narration), presenter Mei: S01 hook / S04 Mei split with lower third / X02 three ways a report breaks / S12 null replacement window / N03 concatenation / S18 date arithmetic / N04 45 vs 115 / S33 before-and-after diff (pip=Mei) / S40 production line / S52 takeaways / end card.
- **Reel** (9:16, Mei on screen most of the time): hook "It ran. It looked fine. Wrong rows." / N04 counter 45 days shown as 115 / KT "Diff on a frozen snapshot." / call to the full video.

## Self-check against Visual Standard v3 (generated by j09_validate.py)

| # | Rule (Visual Standard v3, long format) | Required | This file | Result |
|---|---|---|---|---|
| 1 | Narration identical to source (turns, order, words) | 0 differences | 44/44 turns, 0 differences | PASS |
| 2 | Speaker labels use presenter / [FRENCH or SPANISH CHALLENGER] | 0 | 0 legacy labels | PASS |
| 3 | Runtime (long 10 to 14.5 min) | 10:00 to 14:30 | 14:15.8 | PASS |
| 4 | Max seconds with no visual change | <= 12 s | 8.3 s (at 10:07.7) | PASS |
| 5 | Max static seconds in first 30 s | <= 4 s | 1.6 s | PASS |
| 6 | Hook: first visual + spoken line within 5 s | T01 at 0 s, speech < 5 s | T01 at 0.0 s; speech at 0.0 s | PASS |
| 7 | Title slide within 5 to 8 s of start, max 4 s | start <= 8 s, <= 4 s | 0:04.5 1.6 s | PASS |
| 8 | Animated diagrams that build (T04, T05, T10) | >= 4 | 5 | PASS |
| 9 | Animated charts or counters (T08, T09) | >= 3 | 8 | PASS |
| 10 | Photos or B-roll (licence-safe) | >= 6 | 12 | PASS |
| 11 | Code / SQL highlight panels (T12) | >= 2 | 7 | PASS |
| 12 | Comparison tables or matrices (T06, T07) | >= 2 | 4 | PASS |
| 13 | Timeline or process animations (T14) | >= 1 | 2 | PASS |
| 14 | Kinetic typography key points (KT) | >= 6 | 6 | PASS |
| 15 | Picture-in-picture presenter moments | >= 3 | 6 | PASS |
| 16 | Challenger question cards (T15) | >= 2 | 6 | PASS |
| 17 | Distinct layout templates (T01-T15) | >= 8 | 14 (T01, T02, T03, T04, T05, T06, T07, T08, T09, T11, T12, T13, T14, T15) | PASS |
| 18 | Same template twice in a row (chapter wipes ignored) | 0 | 0 | PASS |
| 19 | Largest template share of runtime | < 25% | T12 16.5% | PASS |
| 20 | Visual changes per minute (worst minute) | >= 6 | 10 (average 14) | PASS |
| 21 | Max gap between pattern interrupts | <= 75 s | 47 s | PASS |
| 22 | Every scene on screen at least 1.5 s (no zero-length scenes) | 0 | 0 short | PASS |
| 23 | Kinetic typography scenes max 6 s | 0 | 0 over | PASS |
| 24 | Kinetic typography max 6 words on screen | 0 | 0 over | PASS |
| 25 | Full-bleed photo / B-roll per chapter (close excluded) | every content chapter | 10/10 chapters | PASS |
| 26 | Lint: product names in full, DB names in capitals | clean | clean | PASS |
| 27 | Lint: no retired names or unapproved challenger names | none | none | PASS |

Overall: **PASS** (27/27 rules). Estimated runtime 14:15.8 (145 words a minute plus reading holds; the factory's word timestamps replace these estimates). Scenes: 74. Template share of runtime: T12 16.5%, PH 14.0%, T03 9.2%, T08 9.1%, T04 6.7%, T05 5.6%, T09 5.4%, T06 4.8%, T07 4.5%, T11 4.3%, T13 4.3%, EC 3.6%, T15 3.3%, T14 2.6%, KT 2.4%, T02 2.1%, CW 0.8%, T01 0.5%, TS 0.2%.

### Notes on this file
- **Presenter on screen:** the R01 script has no presenter lines, so Mei appears in the open split (S04, with the lower third), picture-in-picture (S07, S16, S21, S30, S50, X07) and as the voice-over. No self-introduction is spoken in this episode, so the Ada/Mei name issue of the other files does not arise here.
- **Code windows** are illustrative and synthetic (placeholders such as `<dbname>`, `<report_a>`). N01 shows the DB2 registry variable for the ORACLE profile only to explain why it is not the fix. Have the Gemini technical review confirm every window before render, as the script review line asks.
- **Figures:** only spoken figures are used (400 reports, 45 days shown as 115, 1000000 for one day, 500 rows, 7%, eleven more reports, 80%, five working days, 24 constructs). Charts without spoken values (N06, S43) show shapes and thresholds, not invented numbers. S46 uses an index of 100 to 93 to draw the spoken minus 7 per cent.
- **Derived scenes:** 0.

### Changes in v3.1 (peer review P4, 2026-12-21)
- DB2 compatibility lines changed with script v2.2 (creation-time wording per IBM; "No SQL SERVER mode" card)
- S24 latest reading partitioned by site, asset and meter
- Code windows N01, S14, N05, S24, X13, S33 labelled "Illustrative, confirm for your release"
- Re-validated with j09_validate.py, presenter Mei: 27/27 PASS, estimated runtime 14:15.8.
