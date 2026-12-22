---
clearance: public
title: NT23 scene-cue script v3.1 (Visual Standard v3)
source: NT23_Script_v1.1.md (Drive 1moxFVRewqOlpO9c2tb3KB4OfOIOPUgXN), script v1.1 from peer review P4 on 2026-12-21; narration identical to it word for word
standard: SCAITECHS Video Visual Standard v3.0 (Google Doc 1BIXWjKjfh6n6vQV9igEocVCNI_J-6vxtkxPTyZ2a8DI)
job: Job Queue D4, day run 21 Dec 2026 (J09 tools)
version: v3.1
supersedes: NT23_SceneCues_v3.0.md (Cues_Mei_v1)
peer_review: PeerReview_Mei_v1 (three independent reviews: facts, house style and confidentiality, video quality)
author: Flavio Negri
date: 2026-12-21
method: "Rule-based cue pre-pass (gen_cues.py + enforce.py), then every scene hand-curated by Claude into concrete visuals (diagrams, flows, code windows with synthetic data, charts, matrices, licence-safe photo briefs). Validated by j09_validate.py. New file; the source script is not changed. The Gemini visual rubric and Claude frame check still apply before render."
review: "v3.1 after peer review P4 (2026-12-21): narration follows NT23_Script_v1.1.md word for word (presenter Mei, no episode or topic numbers spoken); code windows labelled Illustrative, confirm for your release; re-validated with j09_validate.py presenter Mei, 27/27. v3.0 history: hand-authored data-visual pass over the J09 pre-pass."
---

# From Start Centers to Microsoft Power BI: Moving IBM Maximo Operational Dashboards

**Working code:** NT23 (file reference only; never shown on screen or spoken). **Source format:** R01 (paragraph narration, one SCREEN per chapter with word-for-word anchors).
**Area:** Area 3, Data, Analytics and Reporting. **Presenter:** Mei (AI-generated presenter, labelled as AI on screen). **Narration voice:** Mei, Gemini Aoede (Gemini Flash TTS, free tier); Mei's on-camera lines use the same voice.
**Challengers:** [FRENCH CHALLENGER] (young French man, provisional voice Gemini Puck) and [SPANISH CHALLENGER] (young Spanish woman, provisional voice Gemini Leda). Names not approved. The first challenger follows the source script's placeholder; the two then alternate. Questions are read in the challenger voice with a question card.
**Accent colour:** Power BI dark yellow #B8860B (light #E0B03A) for everything on the Power BI side; IBM Maximo blue #1F5FBF (light #5B8FE0) for everything inside Maximo. Technology tokens where dialects are compared: DB2 = Maximo blue, ORACLE = #C62828, SQL SERVER = slate #8A99AD. Neutrals: deep navy #0B1726, off-white #F5F7FA, mid grey #6B7785. Fonts Inter / JetBrains Mono. Icons Lucide, 2 px line.
**Format:** long, 16:9 master 1920x1080. Short and reel narration are in NT23_ShortReel_v1.md (same folder); cut plans at the end of this file.

## How to read this file

- Spoken text is unchanged from the source, word for word. `NARRATION` = Mei's voice-over; challenger questions (`QUESTION` in the source) become `[FRENCH CHALLENGER]` or `[SPANISH CHALLENGER]`. A paragraph may continue over several lines where a cue marks the trigger word; it is spoken as one.
- Cues are in double square brackets on their own line and are stripped before TTS (Standard 3.2). A scene cue opens a scene that lasts until the next one; `[[+ step=n | text=...]]` is a build step on the next word, and its `text` is the on-screen label it adds. Keys: `id`, `text` (on-screen text), `brief` (what the frame shows), `items`, `motion`, `beats`, `hold`, `pip`, `slot`, `photo` / `broll`, `kw`, `src`, `sfx`, `illustrative=true`, `est` (estimated time at 145 words a minute plus reading holds, stamped by the validator). Data payloads for charts, matrices and code windows are in the YAML block at the end, keyed by scene id.
- Numbers on counters and charts are only figures spoken in the script or its synthetic example, labelled "illustrative" or "synthetic" on screen. Code windows use synthetic names and values only, and say "confirm for your release" where the script does.
- **Asset policy for every photo and B-roll brief (Standard 3.4):** Pexels, Pixabay or Unsplash only (free licences; credit anyway in the description). Log URL, author, licence and download date in assets/manifest.csv. No logos or trademarks, no identifiable people in endorsing or sensitive contexts, no real client sites or names, no editorial-only images, no AI images that imitate product screens. Every photo moves (Ken Burns or gentle pan).
- Chapter bar on every frame except the title slide, full-frame presenter open and close, and end card. No episode numbers anywhere on screen.

---

## 1. The Start Center story

[[T01 hook_burst | id=S01 | text="Ten years of Start Centers" | beats=0.8;1.6;2.4;3.2;4.0 | sfx=whoosh | broll="Full-bleed B-roll: slow pan across an office wall of monitors with blurred dashboards, no readable interface, no logos" | kw="office monitors blurred dashboards; control room screens blurred" | src="Pexels or Pixabay video" | motion="B-roll push-in from frame 1; tiles multiply across the frame as the words punch in; a blue Maximo tile morphs into a dark-yellow Power BI tile at 2.4 s" | est="0:00.0-0:03.7 (4 s)"]]

**NARRATION:** Every Maximo estate has a Start Center story.
[[TS title_slide | id=S02 | text="From Start Centers to Microsoft Power BI" | brief="House-style title slide (made by the factory): series banner, title, subtitle, SCAITECHS logo; no episode number" | beats=1.2;2.4 | motion="house-style title slide; elements slide in staggered 0.1 s" | hold=3.5 | series="Data, Analytics and Reporting" | subtitle="Moving IBM Maximo operational dashboards" | est="0:03.7-0:07.2 (3 s)"]]
[[CW chapter_wipe | id=S03 | text="Chapter 1 - The Start Center story" | chapter=1 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="0:07.2-0:07.8 (1 s)"]]
[[T02 presenter | id=S04 | text="Every estate has a Start Center story" | slot=[MEI ON SCREEN] | layout=split with photo | lower_third="Mei, AI presenter, SCAITECHS Academy + AI-presenter label (4 s)" | photo="Right half: maintenance planner's desk with two monitors, screens out of focus, face not shown" | kw="planner desk monitors; office desk dual monitors" | src="Pexels, Pixabay or Unsplash" | motion="Mei split left; on the right a schematic Start Center template builds tile by tile, then multiplies into a crowded wall of templates" | est="0:07.8-0:31.8 (24 s)"]]
In the first year somebody builds a tidy template
[[+ step=2 | text="Result set: overdue work orders"]]
for supervisors: a result set of overdue work orders,
[[+ step=3 | text="KPI gauge: PM compliance"]]
a KPI gauge for preventive maintenance compliance,
[[+ step=4 | text="Inbox, favourite applications"]]
an inbox, and a few favourite applications.
[[+ step=5 | text="Ten years later: 30 templates"]]
Ten years later there are thirty templates,
[[+ step=6 | text="100 result set portlets"]]
a hundred result set portlets,
[[+ step=7 | text="KPIs nobody remembers"]]
KPIs that nobody remembers creating,
[[+ step=8 | text="The Monday export"]]
and a planning manager who exports a result set
[[PH photo | id=X01 | text="The Monday spreadsheet" | photo="Full-bleed: laptop with a generic spreadsheet on screen, shallow focus" | kw="spreadsheet on laptop screen; spreadsheet laptop desk" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 108% or gentle pan; caption slides in lower left" | est="0:31.8-0:33.9 (2 s)"]]
to a spreadsheet every Monday,
[[T03 pip | id=X02 | brief="beside Mei: icon chain builds: result set -> spreadsheet -> workbook -> chart -> email to the operations director" | pip=Mei | motion="presenter PiP slides in lower right (22 to 28% width, head never cropped); main visual keeps building" | est="0:33.9-0:39.3 (5 s)"]]
pastes it into a workbook
[[+ step=11 | text="Chart to the operations director"]]
and sends a chart to the operations director.

[[T04 architecture | id=S05 | text="Which portlets move, which stay" | brief="Method map: a portlet card in the centre; three arrows build as named: 'which move', 'which stay', 'how to rebuild'; they converge on a badge 'numbers agree on day one, and keep agreeing'." | items="Templates grow: Thirty templates and a hundred result set portlets; Forgotten KPIs: Measures nobody remembers creating; The Monday spreadsheet: Exported, pasted and emailed every week" | motion="nodes draw on one by one; connectors animate as flowing dashed lines; active node glows as narration names it" | est="0:39.3-1:06.6 (27 s)"]]

**NARRATION:** By then the organisation usually owns Microsoft Power BI, and someone asks why the maintenance dashboards still live inside Maximo.
[[+ step=2 | text="Not everything moves"]]
The question is fair, but the answer is not to move everything.
[[+ step=3 | text="Which portlets move"]]
This video gives a practical method to decide which portlets move,
[[+ step=4 | text="Which stay, how to rebuild"]]
which stay, and how to rebuild the ones that move
[[+ step=5 | text="Numbers agree on day one"]]
so that the numbers agree on the first day and keep agreeing.

---

## 2. What a Start Center does well

[[CW chapter_wipe | id=S06 | text="Chapter 2 - What Start Centers do well" | chapter=2 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="1:06.6-1:07.2 (1 s)"]]

[[PH photo | id=S07 | text="The landing page after login" | photo="Full-bleed: person logging in at an office workstation, hands and keyboard only, screen out of focus" | kw="hands keyboard login office; office workstation typing" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 108% or gentle pan; caption slides in lower left" | est="1:07.2-1:17.5 (10 s)"]]

**NARRATION:** A Start Center is the landing page a Maximo user sees after logging in.
[[+ step=2 | text="Template assigned by security group"]]
It is built from a template assigned through security groups,
[[T04 architecture | id=N01 | text="Anatomy of a Start Center" | brief="Schematic wireframe (not a product screenshot): a template grid of portlets labelled Result set, KPI graph, KPI list, Inbox, Bulletin board, Favourite applications, Report list; a 'security group' tag assigns the template." | motion="grid frame draws; portlet tiles drop in one by one as named; security-group tag slides onto the frame" | est="1:17.5-1:26.6 (9 s)"]]
and each template is a layout of portlets: result sets,
[[+ step=4 | text="KPIs, inbox, bulletins, favourites, reports"]]
KPI graphs and lists, inboxes, bulletin boards, favourite applications and report lists.

[[T13 checklist | id=S08 | text="Two things Start Centers give for free" | brief="check screen, heading 'Two things Start Centers give for free': Inside the transaction: Click a row and the work order opens; Inherited security: Saved queries run as the logged-in user; Not native in Power BI: Links and row-level security must be designed" | items="Inside the transaction: Click a row and the work order opens; Inherited security: Saved queries run as the logged-in user; Not native in Power BI: Links and row-level security must be designed" | motion="items appear one by one; under item one a schematic result-set row is clicked and a work order card opens; under item two a padlock icon labelled 'runs as the logged-in user'" | hold=1.5 | est="1:26.6-1:56.2 (30 s)"]]

**NARRATION:** Two features of Start Centers matter most for any migration decision.
First,
[[+ step=2 | text="Inside the transaction"]]
they are inside the transaction.
A supervisor clicks a row in a result set and the work order opens,
[[+ step=3 | text="Change, route or assign"]]
ready to change, route or assign.
Second,
[[+ step=4 | text="Inherited security"]]
they inherit Maximo security.
A result set runs the saved query in the context of the logged-in user,
[[+ step=5 | text="Site, organisation and data restrictions"]]
so site, organisation and data restrictions apply without anyone designing them.

[[T15 challenger | id=S09 | text="Can Power BI simply replace Start Centers?" | who=[SPANISH CHALLENGER] | voice="Gemini Leda (provisional)" | motion="challenger avatar chip slides in with speech bubble; kinetic question text; music dips" | est="1:56.2-1:59.9 (4 s)"]]

**[SPANISH CHALLENGER]:** So can Power BI simply replace Start Centers?

[[T03 pip | id=S10 | text="Not natively" | main="beside Mei: two chips build: 'Link to the record: a URL, designed' and 'Row-level security: designed and maintained'; then an amber 'straight replacement = downgrade' stamp" | pip=Mei | motion="presenter PiP slides in lower right (22 to 28% width, head never cropped); main visual keeps building" | est="1:59.9-2:16.0 (16 s)"]]

**NARRATION:** Not natively.
Power BI can link to a record with a URL
[[+ step=2 | text="Both must be designed and maintained"]]
and apply row-level security, but both must be designed and maintained.
[[+ step=3 | text="Otherwise: a downgrade"]]
Anyone who promises a straight replacement without addressing these two points is promising a downgrade.

---

## 3. What Start Centers do badly

[[CW chapter_wipe | id=S11 | text="Chapter 3 - What Start Centers do badly" | chapter=3 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="2:16.0-2:16.6 (1 s)"]]

[[PH photo | id=S12 | text="Every portlet queries at login" | photo="Full-bleed: hourglass on a desk beside a laptop, shallow focus" | kw="hourglass laptop desk; waiting hourglass office" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 108% or gentle pan; caption slides in lower left" | est="2:16.6-2:27.8 (11 s)"]]

**NARRATION:** Start Centers also have well-known weaknesses, and these usually drive the conversation.
Performance comes first.
[[+ step=2 | text="Every portlet runs its query at load"]]
Every database-backed portlet runs its query when the Start Center loads.
[[T08 metric | id=N02 | text="1 or 2 result set portlets per template" | brief="IBM Start Center performance guidance as a counter tile: '1-2 result set portlets per template' (from the script); second tile 'live KPIs: delays and database load'; third tile 'KPI values from a cron-refreshed table'." | sfx=tick | motion="counter ticks to '1-2' with ease-out; second and third tiles slide in as named" | est="2:27.8-2:47.3 (19 s)"]]
IBM's own guidance on Start Center performance recommends no more than one
[[+ step=4]]
or two result set portlets per template, warns that live KPIs
[[+ step=5 | text="Delays and database load"]]
which query on every load cause delays and database load,
[[+ step=6 | text="KPI values from a cron-refreshed table"]]
and suggests reading KPI values from a table refreshed by a cron task instead.

[[T11 pitfall | id=S13 | text="Why the conversation starts" | brief="Pitfall cards flip from red 'Weakness' to dark-yellow 'In Power BI': No history -> daily snapshot; Maximo only -> cross-system model; lists, gauges, simple bars -> richer visuals; executives cannot see it -> published app; unclear ownership -> one owner per measure." | items="Load at login: One or two result set portlets per template, says IBM; No history: A result set shows only the state now; Maximo only: No finance, supplier or sensor data alongside; Unclear ownership: Several versions of overdue, none official" | motion="warning icon shakes once per card; each card flips from red to dark yellow as the next weakness is named" | est="2:47.3-3:22.0 (35 s)"]]

**NARRATION:** Then there is no history.
[[+ step=2 | text="No history"]]
A result set shows the state now, so it cannot tell you whether the backlog is growing.
[[+ step=3 | text="No cross-system view"]]
There is no cross-system view, because
[[+ step=4 | text="Maximo only"]]
a Start Center sees Maximo only.
Visuals are limited to lists, gauges and simple bars.
[[+ step=5 | text="Executives cannot see it"]]
Executives who never log in to Maximo cannot see them at all, hence the Monday spreadsheet.
[[+ step=6 | text="Edited by local administrators"]]
And ownership is unclear, because templates are often edited by local administrators and
[[+ step=7 | text="Unclear ownership"]]
nobody can say which version of overdue is the official one.

---

## 4. Keep, move, split or retire

[[CW chapter_wipe | id=S14 | text="Chapter 4 - Keep, move, split or retire" | chapter=4 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="3:22.0-3:22.6 (1 s)"]]

[[T04 architecture | id=S15 | text="Three questions per portlet" | brief="Decision tree: 'Portlet' -> Q1 'Does the user act on the rows?' yes -> KEEP in Maximo; Q2 'Trend, comparison or cross-system view?' yes -> MOVE to Power BI; Q3 'Do the readers use Maximo daily?' no -> MOVE. Keep = Maximo blue, Move = dark yellow." | items="Keep: Action lists, inboxes, approvals stay in Maximo; Move: KPI gauges and counting lists go to Power BI; Split: Action list in Maximo, count and trend in Power BI; Retire: Unused, duplicate or broken portlets are removed" | illustrative=true | motion="tree draws top-down; each question node glows as asked; outcome leaves pop in their colour" | est="3:22.6-3:56.1 (34 s)"]]

**NARRATION:** The useful unit of decision is the portlet, not the template.
For each portlet, ask three questions.
[[+ step=2 | text="Q1: act on the rows?"]]
Does the user act on the rows?
If supervisors open records from the list to work them,
[[+ step=3 | text="Keep in Maximo"]]
it is an action list, and it stays in Maximo.
Does anyone need trend, comparison or a cross-system view?
[[+ step=4 | text="Q2: trend or cross-system?"]]
Then
[[+ step=5 | text="Move to Power BI"]]
the measure belongs in Power BI.
And who reads it?
[[+ step=6 | text="Q3: readers outside Maximo? Move"]]
If the main audience does not use Maximo daily, the measure belongs in Power BI too.

[[PH photo | id=S16 | text="Four outcomes" | photo="Full-bleed: sticky notes sorted into four columns on a glass wall, hands only" | kw="sticky notes four columns; kanban wall sticky notes" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 108% or gentle pan; caption slides in lower left" | est="3:56.1-4:02.3 (6 s)"]]

**NARRATION:** That gives four outcomes.
Keep covers inboxes, assignments, my open work orders and approvals.
[[T06 matrix | id=N03 | text="Keep, move, split or retire" | brief="Outcome matrix: rows Keep / Move / Split / Retire; columns Typical portlets, Where it lives. Keep: inboxes, assignments, my open work orders, approvals (Maximo). Move: KPI gauges for compliance, backlog, mean time to repair; counting result sets; weekly exports (Power BI). Split: overdue preventive work (action list in Maximo, count and trend in Power BI, same definition). Retire: unopened, duplicate or broken portlets (removed). Data in the YAML block." | motion="grid builds row by row as each outcome is named; the Split row shows both colours side by side" | est="4:02.3-4:31.7 (29 s)"]]
Move covers KPI gauges for compliance, backlog and mean time to repair,
[[+ step=3 | text="Counting result sets, weekly exports"]]
counting result sets, and anything exported weekly to a spreadsheet.
[[+ step=4 | text="Split: used both ways"]]
Split is for a portlet used both ways, such as overdue preventive work:
[[+ step=5 | text="Action list stays in Maximo"]]
a lean action list stays in Maximo for supervisors, and the count,
[[+ step=6 | text="Count and trend in Power BI"]]
trend and comparison move to Power BI, both reading the same definition.
[[+ step=7 | text="Retire: unopened, duplicate, broken"]]
Retire covers portlets nobody has opened in months, duplicates and broken queries.

---

## 5. Inventory the estate

[[CW chapter_wipe | id=S17 | text="Chapter 5 - Inventory the estate" | chapter=5 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="4:31.7-4:32.3 (1 s)"]]

[[T04 architecture | id=S18 | text="Ask the metadata first" | photo="Full-bleed: university campus buildings at dusk, no signage" | kw="university campus buildings; empty lecture hall" | src="Pexels, Pixabay or Unsplash" | motion="centre node draws; spokes draw one by one as each object is named; database chips slide in together" | brief="Metadata diagram: MAXATTRIBUTE in the centre; spokes to SCTEMPLATE, SCCONFIG, RSCONFIG, KPIMAIN and QUERY, each with a dashed outline 'confirm for your release'; three database chips under it, DB2 / ORACLE / SQL SERVER, joined by 'same query'." | est="4:32.3-4:49.6 (17 s)"]]

**NARRATION:** You cannot decide portlet by portlet without a list of portlets.
[[+ step=2 | text="Configuration held in Maximo tables"]]
The Start Center configuration is held in Maximo tables, but table
[[+ step=3 | text="Names differ by release"]]
and column names differ slightly between releases and configurations.
The safe approach is to ask Maximo's own metadata first.
[[T12 code | id=N04 | text="MAXATTRIBUTE first" | brief="Editor panel: read-only query on MAXATTRIBUTE for SCTEMPLATE, SCCONFIG, RSCONFIG, KPIMAIN and QUERY (persistent attributes); 'same on DB2, ORACLE and SQL SERVER' badge. Code in the YAML block." | illustrative=true | motion="editor panel slides in; the query types in; each object name highlights as spoken" | label="Illustrative, confirm for your release" | est="4:49.6-5:03.3 (14 s)"]]
A read-only query on MAXATTRIBUTE, for objects such as SCTEMPLATE,
[[+ step=5 | text="SCCONFIG, RSCONFIG, KPIMAIN, QUERY"]]
SCCONFIG, RSCONFIG, KPIMAIN and QUERY, lists the persistent attributes in your database,
[[+ step=6 | text="Same on DB2, ORACLE, SQL SERVER"]]
and it is the same on DB2, ORACLE and SQL SERVER.
[[PH photo | id=X03 | text="No rows? Confirm for your release" | photo="Full-bleed: printed spreadsheet with highlighted rows and a pen, top-down" | kw="printed spreadsheet highlighter; spreadsheet paper pen" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 108% or gentle pan; caption slides in lower left" | est="5:03.3-5:10.3 (7 s)"]]
If an object returns no rows, your release stores that part elsewhere, so confirm for your release.

[[T12 code | id=S19 | text="Ask the metadata first" | brief="Editor panel: the QUERY table read for result set portlets (APP, CLAUSENAME, OWNER, ISPUBLIC, CLAUSE), then a synthetic inventory sheet slides in with one row per portlet: template, portlet, saved query, decision, definition owner. Code and rows in the YAML block." | items="Discover: MAXATTRIBUTE lists Start Center and KPI attributes; Saved queries: QUERY holds application, owner and where clause; Inventory sheet: One row per portlet, with decision and owner" | illustrative=true | pip=Mei | motion="editor panel slides in; query types in; CLAUSE column highlights; inventory sheet slides up and its rows drop in" | label="Illustrative, confirm for your release" | est="5:10.3-5:35.1 (25 s)"]]

**NARRATION:** Result set portlets point at saved queries, which
[[+ step=2 | text="Saved queries"]]
live in the QUERY table with the application, the query name,
[[+ step=3 | text="Owner, public flag, where clause"]]
the owner, the public flag and the where clause text.
[[+ step=4 | text="Export the full clause text"]]
Export the full clause text, because it is the definition you will translate.
Then build one inventory sheet,
[[+ step=5 | text="Inventory sheet: one row per portlet"]]
with one row per portlet, recording the decision and the definition owner.

---

## 6. One definition per measure

[[CW chapter_wipe | id=S20 | text="Chapter 6 - One definition per measure" | chapter=6 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="5:35.1-5:35.7 (1 s)"]]

[[PH photo | id=S21 | text="What does overdue mean?" | photo="Full-bleed: several different measuring tapes and rulers laid side by side on a table" | kw="measuring tapes rulers table; different rulers" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 108% or gentle pan; caption slides in lower left" | est="5:35.7-5:44.8 (9 s)"]]

**NARRATION:** The hardest part of this work is not Power BI.
[[+ step=2 | text="Agree what overdue means, once"]]
It is getting the business to agree what overdue means, once.
[[T07 comparison | id=N05 | text="Four versions of overdue" | brief="Four columns, one per version: 'Target completion date' / 'Scheduled finish' / 'KPI: excludes waiting for approval' / 'Spreadsheet: excludes low-priority corrective work'; a different number placeholder '?' on each and a small 'defender' avatar icon under each (no faces)." | motion="columns slide in one by one as named; question-mark numbers flicker; defender icons pop" | est="5:44.8-6:06.8 (22 s)"]]
In a typical estate the inventory reveals three or four versions of the same idea.
[[+ step=4]]
One result set uses the target completion date, another uses the scheduled finish,
[[+ step=5]]
a KPI excludes work orders waiting for approval, and a spreadsheet excludes low-priority corrective work.
[[+ step=6 | text="Each has a defender"]]
Each gives a different number, and each has a defender.

[[T13 checklist | id=S22 | text="The measure definition card" | brief="Measure definition card: fields tick as named: definition (plain English), grain, status logic, date logic, exclusions, owner, sources replaced. Then the warning strip 'Status synonyms'." | items="Plain English: One sentence the owner signs; Status logic: Map local synonyms to internal values; Owner: One named owner per measure" | motion="card slides in; each field ticks as spoken; the status-logic field pulses amber at the warning" | hold=1.5 | est="6:06.8-6:24.4 (18 s)"]]

**NARRATION:** So write a measure definition card for every measure that moves:
[[+ step=2 | text="Definition, grain, status, dates"]]
the plain-English definition, the grain, the status logic, the date logic,
[[+ step=3 | text="Exclusions, owner, sources replaced"]]
the exclusions, the owner, and the old sources it replaces.
Status synonyms deserve a special warning.
[[T06 matrix | id=N06 | text="Status synonyms" | brief="Synonym table (synthetic values): rows WOSTATUS value -> internal value: COMP -> COMP; FINISHED -> COMP (local synonym, highlighted); CLOSE -> CLOSE; CAN -> CAN. A query testing status = 'COMP' misses the FINISHED row (red outline). Data in the YAML block." | motion="grid builds row by row; the FINISHED row flashes red, then a 'map through SYNONYMDOMAIN' arrow fixes it" | est="6:24.4-6:40.9 (17 s)"]]
Maximo lets organisations define their own status values that map to an internal value.
[[+ step=5 | text="status = 'COMP' misses FINISHED"]]
A query that tests the status for COMP misses a local synonym such as FINISHED whose internal value is COMP.
[[+ step=6 | text="Always map through the synonym domain"]]
Always map through the synonym domain.

[[T15 challenger | id=S23 | text="Why not let each team keep its own overdue?" | who=[FRENCH CHALLENGER] | voice="Gemini Puck (provisional)" | motion="challenger avatar chip slides in with speech bubble; kinetic question text; music dips" | est="6:40.9-6:46.3 (5 s)"]]

**[FRENCH CHALLENGER]:** Why not just let each team keep its own version of overdue?

[[T03 pip | id=S24 | text="One definition, one owner, signed" | main="beside Mei: two tiles in two tools showing different numbers fade out; one signed definition card slides in with an owner stamp" | pip=Mei | motion="presenter PiP slides in lower right (22 to 28% width, head never cropped); main visual keeps building" | est="6:46.3-6:56.6 (10 s)"]]

**NARRATION:** Because two numbers for the same measure, in two tools, is exactly how trust in a dashboard is lost.
[[+ step=2 | text="One definition, one owner, signed"]]
One definition, one owner, signed.

---

## 7. The reference query

[[CW chapter_wipe | id=S25 | text="Chapter 7 - The reference query" | chapter=7 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="6:56.6-6:57.2 (1 s)"]]

[[PH photo | id=S26 | text="The reference query is the test oracle" | photo="Full-bleed: laptop with a code editor out of focus, shallow depth, no readable text" | kw="laptop code blurred; developer desk laptop" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 108% or gentle pan; caption slides in lower left" | est="6:57.2-7:07.6 (10 s)"]]

**NARRATION:** Write the agreed definition as a read-only reference query, keep it in version control,
[[+ step=2 | text="Test oracle for Power BI"]]
and use it as the test oracle for Power BI.
[[T05 migration_path | id=N07 | text="How the reference query is built" | brief="Query path: WORKORDER -> join SYNONYMDOMAIN on the work order status domain -> filter chips pop in order: not a task, not history, work type PM, internal status not COMP, CLOSE or CAN -> result 'overdue PM by site'." | motion="WORKORDER card slides in left; join chevron to SYNONYMDOMAIN; filter chevrons appear in sequence; result card lands right" | est="7:07.6-7:22.9 (15 s)"]]
For overdue preventive work orders by site, the query joins WORKORDER to SYNONYMDOMAIN on the work order status domain,
[[+ step=4 | text="Not a task, not history, PM only"]]
excludes tasks and history records, keeps the PM work type,
and excludes internal statuses complete, closed and cancelled.

[[T12 code | id=S27 | text="Start of today, three dialects" | brief="Editor panel: the overdue preventive work reference query (synthetic, read-only); the date line swaps through three dialect tabs DB2 / ORACLE / SQL SERVER as each is named; 'start of today, server clock' badge. Code in the YAML block." | items="DB2: targcompdate < TIMESTAMP(CURRENT DATE); ORACLE: targcompdate < TRUNC(SYSDATE); SQL SERVER: GETDATE cast to date, then to datetime2; Check: Distinct work orders, work types, time zones" | illustrative=true | motion="editor panel slides in; query types in; dialect tabs switch with the date line highlighted; badge pops at the end" | label="Illustrative, confirm for your release" | est="7:22.9-7:45.6 (23 s)"]]

**NARRATION:** Only the date test changes between dialects.
On DB2, the target completion date is compared with
[[+ step=2 | text="DB2: TIMESTAMP(CURRENT DATE)"]]
TIMESTAMP of CURRENT DATE.
On ORACLE, it is compared with
[[+ step=3 | text="ORACLE: TRUNC(SYSDATE)"]]
TRUNC of SYSDATE.
On SQL SERVER, GETDATE is
[[+ step=4 | text="SQL SERVER: GETDATE() cast to date"]]
cast to a date and back to datetime2.
[[+ step=5 | text="Start of today, server clock"]]
All three mean the start of today, on the database server's clock.

[[T13 checklist | id=S28 | text="Check three details" | brief="Three checks tick as named: 'COUNT(DISTINCT wonum): synonyms at several levels'; 'PM is a convention, not a rule'; 'Time zones: which today? Write it on the card'." | motion="items appear one by one; tick draws on as each is spoken; progress ring fills" | est="7:45.6-8:09.2 (24 s)"]]

**NARRATION:** Check three details.
[[+ step=2 | text="Synonyms at several levels"]]
The synonym join can return more than one row per work order if a status is defined at several levels,
[[+ step=3 | text="Count distinct work orders"]]
so compare with a count of distinct work orders.
PM is a common work type convention, not a rule.
[[+ step=4 | text="Time zones: which today?"]]
And if sites span time zones, decide whether today means the site's local date,
[[KT kinetic | id=X16 | text="Write it on the card" | sfx=tick | motion="words punch in and stack; area-colour underline sweep" | est="8:09.2-8:11.7 (2 s)"]]
and write it on the card.

---

## 8. Design the Power BI side

[[CW chapter_wipe | id=S29 | text="Chapter 8 - Design the Power BI side" | chapter=8 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="8:11.7-8:12.3 (1 s)"]]

[[T06 matrix | id=S30 | text="Four ways to feed Power BI" | brief="Option matrix: rows Reporting copy / Reporting warehouse / Direct query on production / Maximo APIs; columns Fits, Production load, Notes. Reporting copy highlighted as 'most estates'. Stamp: 'Maximo Application Suite: database access may be restricted, confirm your hosting model'. Data in the YAML block." | motion="grid builds row by row; the direct-query row gets a red load icon; the reporting-copy row highlights; stamp drops in last" | est="8:12.3-8:47.9 (36 s)"]]

**NARRATION:** There are four realistic ways to feed Power BI from Maximo.
[[+ step=2 | text="Reporting copy: most estates"]]
A read replica or reporting copy suits most estates and puts no load on production.
[[+ step=3 | text="Warehouse: cross-system and history"]]
A reporting warehouse suits cross-system dashboards and history.
[[+ step=4 | text="Direct query: very small only"]]
Direct query on production suits very small estates only, because it brings back the load problem you were trying to
[[+ step=5 | text="APIs: small volumes, cloud"]]
remove.
And Maximo APIs suit small volumes or cloud estates without database access.
[[+ step=6 | text="Confirm your hosting model"]]
For Maximo Application Suite estates, direct database access may be restricted, so confirm what your hosting model allows.

[[T04 architecture | id=S31 | text="From Maximo to Power BI" | brief="Data flow: Maximo production -> reporting copy -> source views (open and overdue flags from the reference query) -> Power BI scheduled import (several times a day) -> model. Maximo blue on the left, dark yellow on the right." | items="Source: Reporting copy, not production; Refresh: Scheduled import, several times a day; Flags: Open and overdue calculated in the source view; Snapshot: Daily backlog history from day one" | pip=Mei | motion="nodes draw left to right; data packets travel the connectors; the source-view node glows at 'flags'" | est="8:47.9-8:53.6 (6 s)"]]

**NARRATION:** For operational dashboards,
[[+ step=2 | text="Scheduled import, several times a day"]]
scheduled import refreshed several times a day is usually enough,
[[PH photo | id=X04 | text="The current minute is already in Maximo" | photo="Full-bleed: maintenance supervisor holding a tablet in a plant room, face not shown" | kw="supervisor tablet plant room; engineer tablet maintenance" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 108% or gentle pan; caption slides in lower left" | est="8:53.6-8:57.8 (4 s)"]]
because supervisors who need the current minute already have Maximo.
[[T04 architecture | id=X05 | brief="Star model builds: fact Work order in the centre; dimensions Site, Asset, Location, Date; a User-to-site security table linked to Site; a Daily snapshot table beside the fact. Flags column 'is_open / is_overdue' marked 'from the source view, not DAX'." | motion="nodes draw on one by one; connectors animate as flowing dashed lines; active node glows as narration names it" | text="Keep the model small" | est="8:57.8-9:15.6 (18 s)"]]
Keep the model small: a work order fact table, site,
[[+ step=5 | text="Dimensions, security table, snapshot"]]
asset, location and date dimensions, a user-to-site security table, and a daily snapshot table.
[[+ step=6 | text="Flags in the source view"]]
Calculate the open and overdue flags in the source view, using the reference query logic,
[[+ step=7 | text="Not in DAX"]]
rather than in DAX.

[[T09 chart | id=S32 | text="The backlog as it was, each day" | brief="Line chart draws day by day: 'open backlog' from the daily snapshot table (illustrative shape, no values on the axis), then a 'today' marker; caption 'Start Centers show only the state now'." | motion="line draws left to right; a single 'now' dot appears at the right edge first, then the history fills in behind it" | illustrative=true | est="9:15.6-9:23.8 (8 s)"]]

**NARRATION:** The snapshot table is what Start Centers could never give you: the backlog as it was on each day.
[[KT kinetic | id=X15 | text="History cannot be recreated" | sfx=tick | motion="words punch in and stack; area-colour underline sweep" | est="9:23.8-9:28.8 (5 s)"]]
Start it as early as possible, because history cannot be recreated later.

---

## 9. Security and the link back

[[CW chapter_wipe | id=S33 | text="Chapter 9 - Security and the link back" | chapter=9 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="9:28.8-9:29.4 (1 s)"]]

[[PH photo | id=S34 | text="Site access does not travel" | photo="Full-bleed: office door badge reader close-up, no logos" | kw="badge reader door access; security access card reader" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 108% or gentle pan; caption slides in lower left" | est="9:29.4-9:38.5 (9 s)"]]

**NARRATION:** A Start Center result set respects the user's site access.
[[+ step=2 | text="Power BI: only if designed"]]
A Power BI report does not, unless you design it to.
[[T12 code | id=N08 | text="Dynamic row-level security" | brief="Editor panel, DAX role filter on a synthetic UserSite table: [UserPrincipalName] = USERPRINCIPALNAME(); relationship UserSite[SiteID] -> Site[SiteID] -> Work order. Role strip underneath: Viewer = filtered; Admin, Member, Contributor = not filtered. Code in the YAML block." | illustrative=true | motion="editor panel slides in; the DAX line types in and highlights; role strip builds; the three editor roles get a grey 'not filtered' tag" | label="Illustrative, confirm for your release" | est="9:38.5-9:53.8 (15 s)"]]
Microsoft documents dynamic row-level security with a rule that compares a user-mapping table with USERPRINCIPALNAME,
[[+ step=4 | text="Applies to Viewer"]]
and notes that row-level security applies to users with the Viewer role in the workspace,
[[+ step=5 | text="Not Admin, Member or Contributor"]]
not to Admin, Member or Contributor roles.

[[T13 checklist | id=S35 | text="Rebuild what Start Centers gave for free" | brief="Checklist with a mini mapping grid (synthetic): Maximo user id -> Microsoft Entra sign-in -> site, e.g. 'PLANNER01 -> planner01@example.com -> SITE-A'; then 'Publish to an app', 'Viewer access only', 'Test as a real reader'." | items="Row-level security: Built from Maximo site authorisations on each refresh; Test as a Viewer: Editors bypass the rule, so owner tests mislead; Link back: URL column opens the record in Maximo" | motion="items tick as spoken; the mapping grid rows drop in under item one; the 'messiest part' row pulses amber" | hold=1.5 | est="9:53.8-10:21.3 (28 s)"]]

**NARRATION:** In practice,
[[+ step=2 | text="User-to-site table from Maximo security"]]
build the user-to-site table from Maximo's own security configuration on each refresh,
[[+ step=3 | text="Mapped to Power BI sign-in names"]]
mapped to the sign-in names Power BI uses.
[[+ step=4 | text="Maximo user id -> Entra sign-in"]]
That mapping between Maximo user identifiers and Microsoft Entra sign-in names is often the messiest part,
[[+ step=5 | text="Agree it early"]]
so agree it early.
Publish to an app, give readers Viewer access only, and
[[+ step=6 | text="Test as a real Viewer"]]
test as real reader accounts, never as the workspace owner.

[[T04 architecture | id=S36 | text="The link back to Maximo" | brief="Flow: Power BI detail table row -> URL column -> the work order opens in Maximo, padlock 'the user's own security applies'. Two URL cards: 'IBM Maximo 7.6.1.x' and 'Maximo Application Suite': host name and path differ, 'confirm for your release'." | motion="row highlights; URL cell glows; arrow travels to a Maximo work order card; the two URL cards slide in side by side" | est="10:21.3-10:40.0 (19 s)"]]

**NARRATION:** Then give back the thing supervisors miss most.
[[+ step=2 | text="URL column on every detail table"]]
Add a URL column to every detail table that opens the work order in Maximo,
[[+ step=3 | text="The user's own security applies"]]
where the user's own security applies.
[[+ step=4 | text="Host name and path differ"]]
Confirm the URL pattern for your release, because in Maximo Application Suite the host name
[[KT kinetic | id=X14 | text="Confirm the URL pattern" | sfx=tick | motion="words punch in and stack; area-colour underline sweep" | est="10:40.0-10:42.8 (3 s)"]]
and path differ from IBM Maximo 7.6.1.x.

---

## 10. Reconcile, then switch

[[CW chapter_wipe | id=S37 | text="Chapter 10 - Reconcile, then switch" | chapter=10 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="10:42.8-10:43.4 (1 s)"]]

[[T13 checklist | id=S38 | text="Before anyone switches" | brief="Checklist: frozen-time clock icon over 'refresh both sides at a known time'; then 'reference query on the same copy'; then 'compare by site, then by work order key'; then 'explain every difference'." | items="Frozen point: Refresh both sides at a known time; Key level: Compare by site, then by work order key; Parallel run: Two to four weeks, including a month end" | motion="items appear one by one; tick draws on as each is spoken; progress ring fills" | hold=1.5 | est="10:43.4-11:07.3 (24 s)"]]

**NARRATION:** A dashboard that disagrees with the Start Center on the first morning will not be trusted again.
So
[[+ step=2 | text="Frozen point in time"]]
reconcile on a frozen point in time.
Refresh the reporting copy and Power BI at a known time,
[[+ step=3 | text="By site, then by work order key"]]
run the reference query against the same copy, compare by site
and then by work order key,
[[KT kinetic | id=X13 | text="Never only on totals" | sfx=tick | motion="words punch in and stack; area-colour underline sweep" | est="11:07.3-11:11.8 (5 s)"]]
never only on totals, and record an explanation for every difference.

[[T06 matrix | id=S39 | text="The causes repeat" | brief="Diagnosis matrix: Symptom -> Cause. 'Higher by a handful per site' -> tasks or history records not excluded; 'Lower' -> status synonyms tested by value; 'Off by a day's worth' -> date boundary or time zone; 'Changes during the day' -> live Maximo compared with an older copy. Data in the YAML block." | motion="grid builds row by row as each symptom is named; cause cells highlight" | est="11:11.8-11:20.5 (9 s)"]]

**NARRATION:** The causes repeat.
[[+ step=2 | text="Higher: tasks or history included"]]
If Power BI is higher by a handful per site, tasks or history records were not excluded.
[[PH photo | id=X06 | text="Lower? Synonyms tested by value" | photo="Full-bleed: magnifying glass over printed figures on a desk" | kw="magnifying glass documents; audit papers magnifier" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 108% or gentle pan; caption slides in lower left" | est="11:20.5-11:24.6 (4 s)"]]
If it is lower, status synonyms were tested by value.
[[T06 matrix | id=X07 | brief="Diagnosis matrix returns: the time-zone and older-copy rows highlight in turn" | motion="grid builds row by row; ticks, crosses and warning icons pop per cell with stagger; key column highlights" | est="11:24.6-11:39.1 (14 s)"]]
If it is off by a day's worth, the date boundary or the time zone is wrong.
[[+ step=5 | text="Changes during the day: older copy"]]
And a difference that changes during the day means you are comparing live Maximo with an older copy.

[[T14 timeline | id=S40 | text="Parallel run: 2 to 4 weeks" | brief="Timeline strip: 'reconciled' start marker -> parallel run of 2 to 4 weeks with portlet and Power BI page side by side -> one month end ringed -> owner sign-off tick per measure -> 'portlet removed from the template' end marker." | motion="line draws left to right; milestones pop as named; now marker slides to the removal point" | est="11:39.1-11:55.7 (17 s)"]]

**NARRATION:** Then run in parallel.
[[+ step=2 | text="Side by side, 2 to 4 weeks"]]
Keep the portlet and the Power BI page side by side for two to four weeks,
[[+ step=3 | text="One month end, owner signs off"]]
including one month end, with the owner signing off each measure.
Only then remove the portlet from the template.

---

## 11. A synthetic example

[[CW chapter_wipe | id=S41 | text="Chapter 11 - A synthetic example" | chapter=11 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="11:55.7-11:56.3 (1 s)"]]

[[T09 chart | id=S42 | text="Calderbrook decisions (synthetic)" | brief="Profile chip: invented organisation, IBM Maximo 7.6.1.2 on ORACLE, 3 sites, about 160 users, planning Maximo Application Suite 9.2; inventory counters 14 templates, 71 result set portlets, 26 KPIs; then a bar chart of decisions: Keep 29, Move 17, Split 8, Retire 17 (total 71). Data in the YAML block." | illustrative=true | motion="profile chip slides in; counters tick up; bars grow from baseline in outcome colours" | est="11:56.3-12:19.4 (23 s)"]]

**NARRATION:** Here is a synthetic example.
[[+ step=2 | text="Invented: 3 sites, ORACLE"]]
Calderbrook Asset Services is an invented maintenance organisation running IBM Maximo 7.6.1.2 on ORACLE across three sites,
[[+ step=3 | text="About 160 users"]]
with around 160 users, planning Maximo Application Suite 9.2.
[[+ step=4 | text="14 templates, 71 portlets, 26 KPIs"]]
The inventory found 14 templates, 71 result set portlets and 26 KPIs.
[[+ step=5 | text="29 Keep, 17 Move, 8 Split, 17 Retire"]]
The decisions were 29 Keep, 17 Move, eight Split and 17 Retire.

[[T13 checklist | id=S43 | text="The chosen definition of overdue PM" | brief="Definition card ticks as named: target completion date; internal status not complete, closed or cancelled; waiting-for-approval work included; reason 'still a compliance risk'; owner: planning manager." | illustrative=true | motion="items appear one by one; tick draws on as each is spoken; progress ring fills" | est="12:19.4-12:36.4 (17 s)"]]

**NARRATION:** The inventory also found four versions of overdue PM.
[[+ step=2 | text="Target completion date; not COMP"]]
The planning manager chose target completion date, internal status not complete,
[[+ step=3 | text="Waiting for approval included"]]
closed or cancelled, and work waiting for approval included, because unapproved preventive work past its target is still a compliance
[[PH photo | id=X08 | text="Still a compliance risk" | photo="Full-bleed: clipboard with a blank inspection checklist on a plant-room surface" | kw="clipboard checklist inspection; compliance checklist clipboard" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 108% or gentle pan; caption slides in lower left" | hold=1.2 | est="12:36.4-12:38.0 (2 s)"]]
risk.

[[T09 chart | id=S44 | text="First comparison, explained" | brief="Waterfall chart (synthetic): Power BI 412 -> minus 19 tasks wrongly included -> 393; old KPI 389; the remaining 4 = work orders in a local on-hold status the old KPI excluded by value. Data in the YAML block." | items="Decisions: 29 Keep, 17 Move, eight Split, 17 Retire; First comparison: 412 in Power BI against 389 in the KPI; After the fix: 393 against 389, every difference explained" | pip=Mei | motion="first bar grows to 412; a red step drops 19; the 393 bar lands beside the 389 bar; the 4-gap bracket labels itself" | hold=1.5 | illustrative=true | est="12:38.0-12:58.1 (20 s)"]]

**NARRATION:** On the first comparison,
[[+ step=2 | text="412 against 389"]]
Power BI showed 412 overdue against 389 in the old KPI.
[[+ step=3 | text="19 tasks wrongly included"]]
The key-level check found 19 tasks wrongly included and four work orders in a local on-hold status that the old
[[+ step=4 | text="4 on hold, excluded by value"]]
KPI excluded by value.
After the fix, it was
[[KT kinetic | id=X11 | text="393 against 389, fully explained" | sfx=tick | motion="words punch in and stack; area-colour underline sweep" | est="12:58.1-13:00.2 (2 s)"]]
393 against 389, fully explained.
[[T09 chart | id=X12 | brief="Chart changes to a twelve-week backlog trend line (illustrative shape, no values) titled 'New for the operations director'; the Monday spreadsheet icon is crossed out" | motion="bars grow from baseline / line draws left to right; highlight moves to the key mark; takeaway title types in" | est="13:00.2-13:08.0 (8 s)"]]
The Monday spreadsheet stopped, and the operations director now reads a twelve-week backlog trend that did not exist before.

---

## 12. Close

[[CW chapter_wipe | id=S45 | text="Close" | chapter=12 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="13:08.0-13:08.6 (1 s)"]]

[[T13 checklist | id=S46 | text="Three things to remember" | brief="cards screen, heading 'Three things to remember': Decide per portlet: Keep, move, split or retire; One definition: Reference query as the test oracle; Snapshot on day one: Trends need history you cannot recreate" | items="Decide per portlet: Keep, move, split or retire; One definition: Reference query as the test oracle; Snapshot on day one: Trends need history you cannot recreate" | motion="takeaway cards appear one by one; tick draws on each; progress ring fills" | est="13:08.6-13:44.2 (36 s)"]]

**NARRATION:** To sum up,
[[+ step=2 | text="Decide per portlet"]]
decide portlet by portlet, not template by template: keep, move, split or retire.
[[+ step=3 | text="Action lists stay in Maximo"]]
Action lists stay in Maximo, while counts, trends and cross-system views move to Microsoft Power BI.
[[+ step=4 | text="One definition"]]
Agree one definition per measure, write it as a reference query,
[[+ step=5 | text="Test at work order level"]]
and test Power BI against it at work order level.
[[+ step=6 | text="Row-level security, test as Viewer"]]
Rebuild security deliberately with dynamic row-level security, and test as a real Viewer.
[[+ step=7 | text="Snapshot on day one"]]
Start a daily snapshot on day one, because trends are the main thing Start Centers could never give you.
[[T04 architecture | id=S47 | text="Go deeper" | brief="Topic map: this video in the centre; a 'Moving to Maximo Application Suite' programme ring around it with 'decide dashboards inside the programme' and 'check kept saved queries for dialects'; related video cards build as named: 'Migrating Maximo BIRT Reports to Power BI and SQL Server Reporting Services', 'Cognos vs Power BI', 'BIRT vs Cognos'. Titles only, no episode numbers." | motion="nodes draw on one by one; connectors animate as flowing dashed lines; active node glows as narration names it" | est="13:44.2-14:08.2 (24 s)"]]
And run in parallel through a month end before you switch off a portlet.

[[+ step=2 | text="Decide inside the programme"]]
**NARRATION:** If you are also moving to Maximo Application Suite, take the dashboard decision inside that programme,
[[+ step=3 | text="Check kept queries for dialects"]]
and remember that every kept saved query must be checked for dialect issues if the database changes.
[[+ step=4 | text="Related videos"]]
Related videos cover Migrating Maximo BIRT Reports to Power BI
[[KT kinetic | id=X09 | text="BIRT, Cognos, Power BI" | sfx=tick | motion="words punch in and stack; area-colour underline sweep" | est="14:08.2-14:13.6 (5 s)"]]
and SQL Server Reporting Services, Cognos vs Power BI, and BIRT vs Cognos.
[[T04 architecture | id=X10 | brief="Topic map returns: the scaitechs.com topic page card lands with 'queries, model, checklist'" | motion="nodes draw on one by one; connectors animate as flowing dashed lines; active node glows as narration names it" | est="14:13.6-14:20.6 (7 s)"]]
The full article on the topic page at scaitechs.com has the queries, the model and the checklist.

[[EC end_card | id=S48 | text="Flavio Negri, Director and Chief Architect, SCAITECHS LTD" | motion="end card elements slide in staggered; disclaimer and AI-presenter label" | brief="End card (house style): scaitechs.com topic page link, subscribe, related video tiles" | disclaimer="General information only, not professional advice. Examples are synthetic. SCAITECHS LTD accepts no responsibility for errors, calculations, information or advice. IBM Maximo, Maximo Application Suite and IBM Cognos Analytics are IBM products; Eclipse BIRT is an Eclipse Foundation project; Microsoft Power BI and SQL Server Reporting Services are Microsoft products; SCAITECHS LTD is independent of these vendors." | ai_notice="Mei is an AI-generated presenter. The voice is synthetic." | beats=1.5;3.0;4.5 | est="14:20.6-14:28.9 (8 s)"]]

**NARRATION:** The presenter and voice in this video are AI-generated.
This is general information only, and every example is synthetic.

## Data payloads (YAML, keyed by scene id)

```yaml
data:
  N02:   # T08 counter (S12 step 3), from the script (IBM guidance as quoted)
    counters:
      - {label: "Result set portlets per template (IBM guidance)", value: "1-2"}
    tiles: ["Live KPIs: delays and database load", "Read KPI values from a cron-refreshed table"]
  N03:   # T06 outcome matrix (S16 step 2), from the script
    columns: ["Typical portlets", "Where it lives"]
    rows:
      - {row: Keep, "Typical portlets": "inboxes, assignments, my open work orders, approvals", "Where it lives": "Maximo"}
      - {row: Move, "Typical portlets": "KPI gauges (compliance, backlog, mean time to repair), counting result sets, weekly spreadsheet exports", "Where it lives": "Power BI"}
      - {row: Split, "Typical portlets": "overdue preventive work", "Where it lives": "lean action list in Maximo + count and trend in Power BI, same definition"}
      - {row: Retire, "Typical portlets": "not opened in months, duplicates, broken queries", "Where it lives": "removed"}
  N04:   # T12 (S18 step 4), read-only, identical on DB2 / ORACLE / SQL SERVER; confirm object names for your release
    caption: "Illustrative, confirm for your release"
    language: sql
    code: |
      SELECT objectname, attributename, maxtype, length
        FROM maxattribute
       WHERE objectname IN ('SCTEMPLATE', 'SCCONFIG', 'RSCONFIG', 'KPIMAIN', 'QUERY')
         AND persistent = 1
       ORDER BY objectname, attributeno;
      -- no rows for an object? your release stores that part elsewhere: confirm for your release
    highlight_order: [3, 4]
  S19:   # T12 + synthetic inventory sheet
    caption: "Illustrative, confirm for your release"
    language: sql
    code: |
      SELECT app, clausename, owner, ispublic, clause
        FROM query
       WHERE app = 'WOTRACK'
       ORDER BY clausename;
      -- export the full CLAUSE text: it is the definition you will translate
    inventory_sheet:   # synthetic rows
      columns: [Template, Portlet, "Saved query", Decision, "Definition owner"]
      rows:
        - ["SUPERVISOR-A", "Overdue PM", "OVERDUE_PM_SITE", Split, "Planning manager"]
        - ["SUPERVISOR-A", "My assignments", "MY_ASSIGN", Keep, "Operations lead"]
        - ["MANAGER-B", "PM compliance gauge", "(KPI) PMCOMP", Move, "Planning manager"]
        - ["LEGACY-C", "Old backlog list", "BACKLOG_OLD", Retire, "-"]
  N05:   # T07 (S21 step 3), from the script
    columns: ["Version 1", "Version 2", "Version 3", "Version 4"]
    rows:
      - ["Source", "result set", "result set", "KPI", "spreadsheet"]
      - ["Date logic", "target completion date", "scheduled finish", "-", "-"]
      - ["Exclusion", "-", "-", "work waiting for approval", "low-priority corrective work"]
      - ["Number", "?", "?", "?", "?"]
  N06:   # T06 synonym table (S22 step 4), synthetic values
    columns: ["Status value (WOSTATUS)", "Internal value", "Caught by status = 'COMP'?"]
    rows:
      - ["COMP", "COMP", "yes"]
      - ["FINISHED (local synonym)", "COMP", "NO", highlight: red]
      - ["CLOSE", "CLOSE", "-"]
      - ["CAN", "CAN", "-"]
  S27:   # T12 reference query, synthetic, read-only; tabs swap the date line per dialect
    caption: "Illustrative, confirm for your release"
    language: sql
    code: |
      SELECT wo.siteid, COUNT(DISTINCT wo.wonum) AS overdue_pm
        FROM workorder wo
        JOIN synonymdomain sd
          ON sd.domainid = 'WOSTATUS' AND sd.value = wo.status
       WHERE wo.istask = 0
         AND wo.historyflag = 0
         AND wo.worktype = 'PM'
         AND sd.maxvalue NOT IN ('COMP', 'CLOSE', 'CAN')
         AND wo.targcompdate < TIMESTAMP(CURRENT DATE)          -- DB2
       GROUP BY wo.siteid;
    dialect_tabs:
      DB2: "AND wo.targcompdate < TIMESTAMP(CURRENT DATE)"
      ORACLE: "AND wo.targcompdate < TRUNC(SYSDATE)"
      SQL SERVER: "AND wo.targcompdate < CAST(CAST(GETDATE() AS date) AS datetime2)"
    badge: "start of today, on the database server's clock"
    note: "COUNT(DISTINCT) because the synonym join can return more than one row per work order"
  S30:   # T06 option matrix, from the script
    columns: ["Fits", "Production load", "Note"]
    rows:
      - {row: "Reporting copy / read replica", Fits: "most estates", "Production load": "none", highlight: true}
      - {row: "Reporting warehouse", Fits: "cross-system dashboards and history", "Production load": "none"}
      - {row: "Direct query on production", Fits: "very small estates only", "Production load": "brings the load problem back"}
      - {row: "Maximo APIs", Fits: "small volumes, cloud estates without database access", "Production load": "low"}
    stamp: "Maximo Application Suite: direct database access may be restricted, confirm your hosting model"
  X05:   # T04 star model, from the script
    fact: "Work order (is_open, is_overdue from the source view)"
    dimensions: [Site, Asset, Location, Date]
    security: "User-to-site table (from Maximo security, each refresh)"
    extra: "Daily snapshot table"
  N08:   # T12 DAX role filter (S34 step 3), synthetic table names
    caption: "Illustrative, confirm for your release"
    language: dax
    code: |
      // Role: Site readers   Table: UserSite
      [UserPrincipalName] = USERPRINCIPALNAME()
      // UserSite[SiteID] -> Site[SiteID] -> 'Work order'[SiteID]
    roles_strip:
      Viewer: "filtered by the rule"
      Admin: "not filtered"
      Member: "not filtered"
      Contributor: "not filtered"
  S35:   # mapping grid, synthetic
    columns: ["Maximo user id", "Microsoft Entra sign-in", "Site"]
    rows:
      - ["PLANNER01", "planner01@example.com", "SITE-A"]
      - ["SUPV02", "supv02@example.com", "SITE-B"]
  S39:   # T06 diagnosis matrix, from the script
    columns: ["Symptom", "Usual cause"]
    rows:
      - ["Power BI higher by a handful per site", "tasks or history records not excluded"]
      - ["Power BI lower", "status synonyms tested by value"]
      - ["Off by a day's worth", "date boundary or time zone"]
      - ["Difference changes during the day", "live Maximo compared with an older copy"]
  S40:   # T08 counter, from the script
    counters:
      - {label: "Parallel run", value: "2-4", unit: "weeks"}
    note: "including one month end; owner signs off each measure"
  S42:   # T09 bar chart, from the synthetic example
    profile: {organisation: "Calderbrook Asset Services (invented)", platform: "IBM Maximo 7.6.1.2 on ORACLE", sites: 3, users: "about 160", target: "Maximo Application Suite 9.2"}
    counters: {templates: 14, result_set_portlets: 71, kpis: 26}
    bars:
      - {label: Keep, value: 29, colour: blue}
      - {label: Move, value: 17, colour: darkyellow}
      - {label: Split, value: 8, colour: split}
      - {label: Retire, value: 17, colour: slate}
  S44:   # T09 waterfall, from the synthetic example
    steps:
      - {label: "Power BI, first comparison", value: 412}
      - {label: "Tasks wrongly included", delta: -19}
      - {label: "Power BI after the fix", value: 393}
      - {label: "Old KPI", value: 389}
    gap: {value: 4, label: "work orders in a local on-hold status, excluded by value in the old KPI"}
```

## Short (2 to 3 min) and reel (40 to 60 s) cut plans from this scene plan

- **Short**, target 2:30, Mei: S01 hook / S04 Mei split (first builds) / S08 two things for free / S15 decision tree / N03 outcome matrix / N06 synonym table / S27 reference query with dialect tabs / N08 row-level security / S44 waterfall / end card S48. Templates T01, T02, T13, T04, T06, T12, T09: 7 distinct; narration from NT23_ShortReel_v1.md (SHORT).
- **Reel**, target 50 s, 9:16, Mei on screen most of the time: T02 Mei with the hook "Moving every Start Center to Power BI is a downgrade." / S08 click-a-row and padlock mini-animations / KT "Decide portlet by portlet" / N03 matrix rows Keep and Move only / S32 snapshot line / end card with the full-video link. Narration from NT23_ShortReel_v1.md (REEL).

## Self-check against Visual Standard v3 (generated by j09_validate.py)

| # | Rule (Visual Standard v3, long format) | Required | This file | Result |
|---|---|---|---|---|
| 1 | Narration identical to source (turns, order, words) | 0 differences | 34/34 turns, 0 differences | PASS |
| 2 | Speaker labels use presenter / [FRENCH or SPANISH CHALLENGER] | 0 | 0 legacy labels | PASS |
| 3 | Runtime (long 10 to 14.5 min) | 10:00 to 14:30 | 14:28.9 | PASS |
| 4 | Max seconds with no visual change | <= 12 s | 9.3 s (at 10:43.5) | PASS |
| 5 | Max static seconds in first 30 s | <= 4 s | 3.7 s | PASS |
| 6 | Hook: first visual + spoken line within 5 s | T01 at 0 s, speech < 5 s | T01 at 0.0 s; speech at 0.0 s | PASS |
| 7 | Title slide within 5 to 8 s of start, max 4 s | start <= 8 s, <= 4 s | 0:03.7 3.5 s | PASS |
| 8 | Animated diagrams that build (T04, T05, T10) | >= 4 | 10 | PASS |
| 9 | Animated charts or counters (T08, T09) | >= 3 | 5 | PASS |
| 10 | Photos or B-roll (licence-safe) | >= 6 | 14 | PASS |
| 11 | Code / SQL highlight panels (T12) | >= 2 | 4 | PASS |
| 12 | Comparison tables or matrices (T06, T07) | >= 2 | 6 | PASS |
| 13 | Timeline or process animations (T14) | >= 1 | 1 | PASS |
| 14 | Kinetic typography key points (KT) | >= 6 | 6 | PASS |
| 15 | Picture-in-picture presenter moments | >= 3 | 6 | PASS |
| 16 | Challenger question cards (T15) | >= 2 | 2 | PASS |
| 17 | Distinct layout templates (T01-T15) | >= 8 | 14 (T01, T02, T03, T04, T05, T06, T07, T08, T09, T11, T12, T13, T14, T15) | PASS |
| 18 | Same template twice in a row (chapter wipes ignored) | 0 | 0 | PASS |
| 19 | Largest template share of runtime | < 25% | T13 20.1% | PASS |
| 20 | Visual changes per minute (worst minute) | >= 6 | 11 (average 13) | PASS |
| 21 | Max gap between pattern interrupts | <= 75 s | 60 s | PASS |
| 22 | Every scene on screen at least 1.5 s (no zero-length scenes) | 0 | 0 short | PASS |
| 23 | Kinetic typography scenes max 6 s | 0 | 0 over | PASS |
| 24 | Kinetic typography max 6 words on screen | 0 | 0 over | PASS |
| 25 | Full-bleed photo / B-roll per chapter (close excluded) | every content chapter | 11/11 chapters | PASS |
| 26 | Lint: product names in full, DB names in capitals | clean | clean | PASS |
| 27 | Lint: no retired names or unapproved challenger names | none | none | PASS |

Overall: **PASS**. Estimated runtime 14:28.9 (145 words a minute plus reading holds; the factory's word timestamps replace these estimates). Scenes: 72. Template share of runtime: T13 20.1%, T04 18.5%, T06 12.0%, T12 8.8%, PH 8.7%, T09 6.8%, T11 4.0%, T03 3.7%, T02 2.8%, KT 2.6%, T07 2.5%, T08 2.2%, T14 1.9%, T05 1.8%, EC 1.0%, T15 1.0%, CW 0.8%, T01 0.4%, TS 0.4%.

### Notes on the self-check
- **Presenter argument:** the validator accepted `Mei` (its speaker pattern includes MEI); the R01 narration uses the `NARRATION` label, so the presenter argument only affects label mapping. No Mark fallback was needed.
- **Spoken hook:** the first spoken line is the script's own ("Every Maximo estate has a Start Center story."), which already works as a hook; the visual hook starts at frame 1.
- **Runtime:** 14:28.9 by the 145 words-a-minute model, close to the 14:30 cap (script WORDS 2020). Do not add reading holds.
- **Code panels:** four (MAXATTRIBUTE, QUERY table with a synthetic inventory sheet, the overdue reference query with DB2 / ORACLE / SQL SERVER date tabs, and the DAX row-level security rule). Table and column names are shown with "confirm for your release", as the script requires; all rows, users and sign-in names are synthetic.
- **Start Center anatomy (N-scene at S07 step 3):** a schematic wireframe drawn by the factory, not a product screenshot, to respect the asset policy.

### Changes in v3.1 (peer review P4, 2026-12-21)
- Related-video title uses the Microsoft product title SQL Server Reporting Services (narration word count unchanged; runtime unchanged at the cap)
- End-card disclaimer gains the vendor line
- Code windows N04, S19, S27, N08 labelled "Illustrative, confirm for your release"
- Re-validated with j09_validate.py, presenter Mei: 27/27 PASS, estimated runtime 14:28.9.
