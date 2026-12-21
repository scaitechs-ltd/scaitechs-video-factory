---
clearance: public
title: NT19 scene-cue script v3.1 (Visual Standard v3, presenter Mei)
source: NT19_BIRT_vs_Cognos_in_Maximo_Script_v1.1.md (Drive 1v0PUfoImkpVSGzX1ANWp-6f09S1OpdRv), script v1.1 from peer review P4 on 2026-12-21; narration identical to it word for word
fact_reference: NT19_BIRT_vs_Cognos_in_Maximo_Article_v1.1.md (Drive 1YfdEMzXtQzSPjmuwYS5npMYKG-EBmb5I, folder 1MJpNQhyRrmR1da2oG3XFPI7BXL-o7g2F): comparison tables, scripts, SQL and synthetic results
standard: SCAITECHS Video Visual Standard v3.0 (Google Doc 1BIXWjKjfh6n6vQV9igEocVCNI_J-6vxtkxPTyZ2a8DI)
job: Job Queue D3 (day run 21 Dec 2026), Cues_Mei_v1
author: Flavio Negri
version: v3.1
supersedes: NT19_SceneCues_v3.0.md (Cues_Mei_v1)
peer_review: PeerReview_Mei_v1 (three independent reviews: facts, house style and confidentiality, video quality)
review: "v3.1 after peer review P4 (2026-12-21): narration follows NT19_BIRT_vs_Cognos_in_Maximo_Script_v1.1.md word for word (presenter Mei, no episode or topic numbers spoken); code windows labelled Illustrative, confirm for your release; re-validated with j09_validate.py presenter Mei, 27/27. v3.0 history: hand-authored data-visual pass over the J09 pre-pass."
---

# BIRT vs Cognos in Maximo: Which Report Belongs Where

**Episode file:** NT19. **Source format:** v2 (NARRATION / MEI / CHALLENGER lines with ON SCREEN briefs). **Series on screen:** Reporting and Analytics (no episode or topic numbers on screen).
**Presenter:** Mei, the Academy's AI presenter for data, analytics and reporting (AI-generated, labelled as AI on screen). Lower third on her first appearance: line 1 "Mei, AI presenter, SCAITECHS Academy", line 2 "DATA, ANALYTICS AND REPORTING", plus the AI-presenter label. **Voice:** Mei, Gemini Aoede (Gemini Flash TTS, free tier), as in the NT19 short and reel file; her on-camera lines and the NARRATION voice-over are the same voice. Any "Voice: Antonia" or "[ADA ON SCREEN]" line in the source header is history only.
**Challengers:** [FRENCH CHALLENGER] (young French man, provisional voice Gemini Puck) and [SPANISH CHALLENGER] (young Spanish woman, provisional voice Gemini Leda). Names not approved: placeholders only. First challenger in this file: [FRENCH CHALLENGER]; the two then alternate.
**Accent colour:** IBM Maximo blue #1F5FBF (light #5B8FE0) for Maximo and IBM Cognos Analytics; BIRT items in slate #8A99AD where the two are compared. Neutrals: deep navy #0B1726, off-white #F5F7FA, mid grey #6B7785. Technology tokens where items are compared: DB2 = IBM blue #1F5FBF, ORACLE = #C62828, SQL SERVER and items with no area colour = slate #8A99AD, Microsoft Power BI = #C99A06, MRI Evolution = #1B5E3A. Fonts Inter / JetBrains Mono (code min 28 px). Icons Lucide, 2 px line.
**Format:** long, 16:9 master 1920x1080. Short and reel cut plans at the end.

## How to read this file

- Spoken text is unchanged from the source, word for word. Labels: `NARRATION` = Mei's voice-over; presenter lines are spoken by Mei and carry the label `MEI`; challenger questions (`CHALLENGER` / `QUESTION`) become `[FRENCH CHALLENGER]` or `[SPANISH CHALLENGER]`. Where a cue line splits a sentence, the sentence is spoken as one: the split only marks the word that triggers the visual.
- Cues are in double square brackets on their own line and are stripped before TTS (Standard 3.2). A scene cue opens a scene that lasts until the next one; `[[+ step=n]]` is a build step aligned to the first word after it. Keys: `id`; `text` on-screen text (max 7 words a line, max 3 lines); `motion`; `beats`; `hold` (silent reading seconds at scene start); `pip=Mei`; `slot`; `photo` / `broll` with `kw` and `src`; `sfx`; `illustrative=true`; `est` (estimated time, stamped by j09_validate.py at 145 words a minute). Data payloads for charts, tables, report mock-ups, data models and code windows are in the YAML block at the end, keyed by scene id: the renderer reads numbers and code from there, never from prose.
- **Data-presenter visual language:** charts are flat (bars grow from the baseline, lines draw left to right, values printed on marks, a 1-line takeaway title, units, "synthetic" or "illustrative" note). Report mock-ups are generic and drawn from the synthetic data (no product screenshots, no vendor logos). Data models are drawn as star diagrams (fact centre, dimensions around it, one-way filter arrows). Code windows use Shiki with JetBrains Mono, line highlights in narration order; all code and data are synthetic and labelled "illustrative: test in your own environment".
- Numbers on counters and charts are only figures spoken in the script, its ON SCREEN / SCREEN briefs, or the synthetic data of the fact-reference article, labelled "synthetic" or "illustrative" on screen.
- **Asset policy for every photo and B-roll brief (Standard 3.4):** Pexels, Pixabay or Unsplash only (free licences; credit anyway as "Photos: Pexels / Pixabay / Unsplash contributors" in the description). Log URL, author, licence and download date in assets/manifest.csv. No logos or trademarks, no identifiable people in endorsing or sensitive contexts, no real client sites or names, no editorial-only images, no AI images that imitate product screens. Every photo moves (Ken Burns 100 to 108% or a gentle pan).
- Chapter bar on every frame except the title slide, full-frame presenter open and close, and end card. Chapter wipe = 0.6 s accent-colour wipe with whoosh.

---

## 0. Title and series banner

[[T01 hook_burst | id=S01 | text="BIRT or Cognos? Wrong question." | broll="Full-bleed B-roll: meeting room with a whiteboard and laptops, people out of focus, slow push-in" | kw="meeting room whiteboard laptops; office meeting table" | src="Pexels or Pixabay video" | motion="B-roll push-in from frame 1; BIRT or Cognos? punches in; Wrong question. stamps under it" | beats=0.8;1.6;2.4;3.2;4.0 | sfx=whoosh | est="0:00.0-0:01.6 (2 s)"]]

**NARRATION:** Reporting and analytics.
[[TS title_slide | id=S02 | text="BIRT vs Cognos in Maximo: Which Report Belongs Where" | series="Reporting and Analytics" | brief="House-style title slide, Maximo blue; series banner Reporting and Analytics (no topic number on screen); SCAITECHS logo" | motion="house-style title slide; elements slide in staggered 0.1 s" | beats=1.2;2.4 | est="0:01.6-0:05.4 (4 s)"]]
Burt versus Cognos in Maximo: which report belongs where.

---

## 1. The meeting everyone has

[[CW chapter_wipe | id=S03 | text="Chapter 1 - The meeting everyone has" | chapter=1 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="0:05.4-0:06.0 (1 s)"]]

[[T02 presenter | id=S04 | text="Mei, AI presenter" | slot=[MEI ON SCREEN] | layout=split, Mei left, head fully in frame | staging="Mei standing close to her desk, tablet in hand; camera zooms from full body to close-up" | lower_third="Line 1: Mei, AI presenter, SCAITECHS Academy; line 2: DATA, ANALYTICS AND REPORTING; AI-presenter label (4 s)" | photo="Right half: three speech-bubble cards build as the three people speak (dashboard; hundreds of reports; Cognos nobody uses)" | src="own render" | motion="lower third slides in at 0.5 s; speech bubbles pop on the right half as spoken" | beats=0.5;2.0;4.5 | est="0:06.0-0:25.8 (20 s)"]]

**MEI:** I'm Mei, the Academy's AI presenter for data, analytics and reporting.
[[+ step=2 | text="Every programme has this meeting" | motion="meeting-table icon pops"]]
Every Maximo programme has this meeting.
[[+ step=3 | text="A proper dashboard" | motion="bubble 1 pops"]]
Someone wants a proper dashboard.
[[+ step=4 | text="Hundreds of reports already" | motion="bubble 2 pops"]]
Someone else says Maximo already ships with hundreds of
[[+ step=5 | motion="a report-stack counter flickers up in bubble 2"]]
reports.
[[+ step=6 | text="Cognos, bought years ago" | motion="bubble 3 pops"]]
And a third person remembers the company bought Cognos
[[+ step=7 | text="...and nobody uses it" | motion="bubble 3 greys out"]]
years ago, and nobody uses it.

[[KT kinetic | id=X18 | text="Not rivals. Different jobs." | motion="words punch in; blue underline sweep" | hold=1.6 | est="0:25.8-0:27.4 (2 s)"]]
[[T04 architecture | id=S05 | text="Which job?" | brief="Whiteboard: BIRT or Cognos? written, crossed out, replaced with Which job? Then a two-zone diagram: inside the Maximo boundary, BIRT engine prints a work pack at 07:00; beside it, IBM Cognos Analytics serves months of history across sites and contractors" | motion="whiteboard text writes and crosses out; diagram nodes draw as named; active node glows" | beats=1.5;3.0 | est="0:27.4-0:52.6 (25 s)"]]

**NARRATION:** The honest answer is that the two tools were
[[+ step=2 | text="Which job?" | motion="BIRT or Cognos? crossed out; Which job? written"]]
never meant to compete.
[[+ step=3 | text="BIRT: inside Maximo" | motion="Maximo boundary draws; BIRT engine node glows"]]
Burt is the operational engine inside Maximo.
[[+ step=4 | text="Work pack at 07:00" | motion="work pack PDF pops with a 07:00 clock"]]
It prints the work pack a planner needs at seven in the morning.
[[+ step=5 | text="IBM Cognos Analytics: beside Maximo" | motion="Cognos node draws outside the boundary"]]
I B M Cog-noss Analytics is an enterprise B I platform beside Maximo.
[[+ step=6 | text="Months of history, sites, contractors" | motion="trend line icon draws from the Cognos node"]]
It serves managers and analysts who want months of history across sites and contractors.

[[PH photo | id=S06 | text="One tool forced into the other's job" | photo="Full-bleed: planner's desk with a thick stack of printed reports, top-down, nothing readable" | kw="stack of printed reports desk; paperwork office top view" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 107%; caption slides in; two misuse chips stack" | est="0:52.6-1:09.6 (17 s)"]]

**NARRATION:** Trouble starts when one tool is forced to do the other's job.
[[+ step=2 | text="40-page dashboards in BIRT" | motion="chip 1 slides in red"]]
Burt reports grow into forty-page dashboards that slow the database at month end.
[[+ step=3 | text="Cognos only rebuilding lists" | motion="chip 2 slides in red"]]
Or Cognos is installed and used only to rebuild lists that Burt already printed better.

[[T15 challenger | id=S07 | text="So it's not about which tool is better?" | who=[FRENCH CHALLENGER] | voice="Gemini Puck (provisional)" | motion="challenger avatar chip slides in with speech bubble; kinetic question text; music dips" | est="1:09.6-1:13.3 (4 s)"]]

**[FRENCH CHALLENGER]:** So it's not about which tool is better?

[[T02 presenter | id=S08 | text="Not better. Different." | slot=[MEI ON SCREEN] | layout=full frame | motion="gentle push-in; keyword types under Mei" | est="1:13.3-1:19.9 (7 s)"]]

**MEI:** No.
It's about which job you're doing.
Let's look at how each one actually runs.

---

## 2. BIRT: the report inside Maximo

[[CW chapter_wipe | id=S09 | text="Chapter 2 - BIRT: the report inside Maximo" | chapter=2 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="1:19.9-1:20.5 (1 s)"]]

[[T05 migration_path | id=S10 | text="How a BIRT report runs" | from="Work Order Tracking list (user query applied)" | to="PDF" | steps="Run Reports; BIRT engine in the application server; Maximo database" | motion="from card left, PDF card right; chevrons appear in sequence; a token carries the user query along the path" | beats=1.5;3.0 | est="1:20.5-1:42.4 (22 s)"]]

**NARRATION:** Burt reports are report design files, registered in the Report Administration application
[[+ step=2 | text="Attached to applications" | motion="app chips: Work Order Tracking, Purchase Orders"]]
and attached to applications like Work Order Tracking or Purchase Orders.
[[+ step=3 | text="Maximo 7.6: BIRT 4.3.1 designer" | motion="version badge pops on the engine node"]]
Maximo seven point six used the Burt four point three point one designer.
[[+ step=4 | text="Maximo Manage: 4.8 documented (confirm for your release)" | motion="badge updates"]]
IBM documents a four point eight environment for Maximo Manage.
Check the level for your release.

[[T12 code | id=S11 | text="The where parameter makes BIRT feel native" | lang=JavaScript | motion="editor panel slides in; open script types in; params[where] line highlights blue; then the fetch script slides in underneath" | illustrative=true | label="Illustrative, confirm for your release" | est="1:42.4-2:03.5 (21 s)"]]

**NARRATION:** Here's what makes Burt feel native.
[[+ step=2 | text="params[where] = the user's current query" | motion="line 7 highlights"]]
When a user runs a report from a list, Maximo passes the current query as the where parameter.
[[+ step=3 | text="Added to the data set's own SQL" | motion="string concatenation highlights"]]
The report's scripted data set adds it to its own SQL.
[[+ step=4 | text="Same filter, same sites" | motion="fetch script slides in underneath"]]
So the report shows exactly what the user filtered, with their site and security restrictions.

[[T11 pitfall | id=S12 | text="Runs on the live transactional database" | fix="Fix: keep heavy, analytical reports off the transactional database" | brief="Warning card, red border: Runs on the live transactional database, inside the application server." | motion="warning icon shakes once; red card holds; flips to Fix later" | est="2:03.5-2:13.0 (10 s)"]]

**NARRATION:** And here's the catch.
[[+ step=2 | text="Synchronous, in the application server" | motion="server icon with users around it"]]
A Burt report usually runs synchronously against the live database, in the same server that serves your users.
[[PH photo | id=X01 | text="A bad report affects everyone" | photo="Full-bleed: open-plan office, people at screens out of focus, faces not identifiable" | kw="busy office screens; open plan office workers blurred" | src="Pexels, Pixabay or Unsplash" | motion="slow pan; caption slides in; a spinner icon appears on several screens" | est="2:13.0-2:15.1 (2 s)"]]
A bad report affects everyone.

[[T08 metric | id=S13 | text="One child query per row" | motion="master query bar draws; child query ticks fire one after another while the counter runs from 0 to 5,000 over 1.2 s; label: 5,000 work orders = 5,000 child queries" | sfx=tick | illustrative=true | est="2:15.1-2:26.2 (11 s)"]]

**NARRATION:** The most common problem is the child query per row.
Fifty work orders, fifty extra queries for their tasks.
[[+ step=2 | text="5,000 work orders, 5,000 queries" | motion="counter lands on 5,000"]]
Five thousand work orders, five thousand queries.
[[T12 code | id=N01 | text="Fix: one query for all the children" | lang=SQL | motion="SQL types in; the IN ( current where clause ) line highlights; 5,000 child ticks collapse into one bar" | illustrative=true | label="Illustrative, confirm for your release" | est="2:26.2-2:33.3 (7 s)"]]
The fix is one query for all the children of the current list, joined in the layout.

[[T15 challenger | id=S14 | text="So what is BIRT genuinely best at?" | who=[SPANISH CHALLENGER] | voice="Gemini Leda (provisional)" | motion="challenger avatar chip slides in with speech bubble; kinetic question text; music dips" | est="2:33.3-2:36.6 (3 s)"]]

**[SPANISH CHALLENGER]:** So what is Burt genuinely best at?

[[T03 pip | id=S15 | text="Operational documents" | pip=Mei | main="Three document thumbnails: work pack, permit, pick list; badges: pixel-precise; tied to a record or a list; no extra platform" | motion="Mei PiP slides in; thumbnails drop in; badges pop as spoken" | est="2:36.6-2:49.0 (12 s)"]]

**NARRATION:** Operational documents.
Work packs, permits, pick lists with bins and barcodes, purchase orders, labels.
[[+ step=2 | text="Pixel-precise, tied to a record or list" | motion="badges pop"]]
Pixel-precise printing, tied to a record or a list, with no extra platform to run.

[[T07 comparison | id=S16 | text="Query based report vs designed report" | left="Query based report: authorised users, from the List tab" | right="Designed BIRT report: developer, report design file" | motion="columns slide in; rows reveal; footer types: Useful, not a dashboard" | est="2:49.0-3:07.6 (19 s)"]]

**NARRATION:** Maximo also lets authorised users build query based reports straight from a list, on report object structures.
[[+ step=2 | text="Quick self-service lists" | motion="row 1 reveals"]]
They're handy for quick self-service lists.
[[+ step=3 | text="Limited grouping and formatting" | motion="row 2 reveals; left cell amber"]]
But they're deliberately simple, with limited grouping and formatting, and they run on the same live database.
[[+ step=4 | text="Useful, not a dashboard" | motion="footer types in"]]
Useful, not a dashboard.

---

## 3. Cognos: the platform beside Maximo

[[CW chapter_wipe | id=S17 | text="Chapter 3 - Cognos: the platform beside Maximo" | chapter=3 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="3:07.6-3:08.2 (1 s)"]]

[[T05 migration_path | id=S18 | text="Cognos sits beside Maximo" | from="Maximo report object structures" | to="Reports, dashboards, scheduled bursts" | steps="Integration adapter; Cognos packages" | motion="from card left; chevrons appear; token travels; a second lane labelled Data modules draws underneath" | beats=1.5;3.0 | est="3:08.2-3:27.2 (19 s)"]]

**NARRATION:** Cognos doesn't run inside Maximo.
It reads data through a published model.
[[+ step=2 | text="Report object structures -> packages" | motion="token travels the classic lane"]]
In the classic route, report object structures defined in Maximo are published to Cognos as packages.
[[+ step=3 | text="Newer: data modules" | motion="second lane draws"]]
Newer versions add data modules, which let a modeller assemble a model from tables, files and packages.

[[T14 timeline | id=S19 | text="Entitlement: confirm in writing" | motion="line draws (linear); milestones pop as named: Maximo Manage: Cognos on Cloud Pak for Data (IBM documentation); Maximo Manage 9.0 onwards: your own Cognos Analytics 12 licence; now marker: confirm your entitlement in writing" | beats=1.5;3.0 | est="3:27.2-3:45.4 (18 s)"]]

**NARRATION:** With Maximo Manage, IBM documents Cognos on Cloud Pak for Data and as a stand-alone server.
[[+ step=2 | text="Manage 9.0 onwards: own Cognos Analytics 12 licence" | motion="milestone 2 pops"]]
From Maximo Manage nine point oh, IBM states you can use your own licence of Cognos Analytics twelve.
[[+ step=3 | text="Confirm in writing" | motion="now marker slides; document icon pops"]]
Confirm your own entitlement in writing before assuming anything.

[[T13 checklist | id=S20 | text="Where IBM Cognos Analytics shines" | items="Governed definitions; Scheduling and bursting; Dashboards; Cross-source data" | motion="four tiles light up one by one as spoken; progress ring fills" | sfx=tick | hold=1.5 | est="3:45.4-3:59.7 (14 s)"]]

**NARRATION:** Cognos shines at governed, reusable definitions, scheduling and bursting, dashboards with drill-down,
[[+ step=2 | text="Cross-source data" | motion="tile 4 lights up"]]
and mixing Maximo with finance or telemetry data.
It can also run against a replica, away from production.

[[PH photo | id=X02 | text="Another platform to patch, license and staff" | photo="Full-bleed: server racks with a technician's hands on a patch panel, no faces" | kw="server rack hands cables; data centre technician hands" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 106%; caption slides in" | est="3:59.7-4:07.1 (7 s)"]]
**NARRATION:** The costs are real too.
Another platform to patch and upgrade.
A content store database.
Modelling skills.
[[T07 comparison | id=X03 | text="Who knows the user's list?" | left="BIRT: receives the current list (where parameter)" | right="IBM Cognos Analytics: not by default; parameters must be designed" | motion="columns slide in; left cell ticks blue, right cell shows an amber note" | est="4:07.1-4:11.3 (4 s)"]]
And it doesn't automatically know the user's current Maximo list.

[[T15 challenger | id=S21 | text="Can't business users just build their own reports in Cognos?" | who=[FRENCH CHALLENGER] | voice="Gemini Puck (provisional)" | motion="challenger avatar chip slides in with speech bubble; kinetic question text; music dips" | est="4:11.3-4:15.8 (5 s)"]]

**[FRENCH CHALLENGER]:** Can't business users just build their own reports in Cognos?

[[T03 pip | id=S22 | text="Self-service needs a governed model" | pip=Mei | main="Card: package or data module, with a named owner badge and an upgrade-cycle loop" | motion="Mei PiP slides in; card builds; owner badge pops; loop arrow draws" | est="4:15.8-4:32.8 (17 s)"]]

**NARRATION:** They can, on a governed model.
[[+ step=2 | text="Fast answers, wrong in a dozen ways" | motion="red chips scatter, then are pulled back by the model card"]]
Without one, self-service produces fast answers that are wrong in a dozen different ways.
[[+ step=3 | text="Named owner" | motion="owner badge pops"]]
A good package or data module takes time, and it needs a named owner who keeps it in step with
[[KT kinetic | id=X16 | text="A named owner. Every upgrade." | sfx=tick | motion="words punch in; blue underline sweep" | hold=0.4 | est="4:32.8-4:34.4 (2 s)"]]
every Maximo upgrade.

---

## 4. Side by side

[[CW chapter_wipe | id=S23 | text="Chapter 4 - Side by side" | chapter=4 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="4:34.4-4:35.0 (1 s)"]]

[[T07 comparison | id=S24 | text="Side by side" | left="BIRT in Maximo" | right="IBM Cognos Analytics with Maximo" | brief="Comparison table, rows reveal one by one (YAML S24)" | motion="columns slide in; rows reveal with 0.12 s stagger; key cells highlight as named" | beats=1.0;2.0;3.0 | est="4:35.0-4:47.0 (12 s)"]]

**NARRATION:** Side by side, the pattern is clear.
Burt is operational, embedded, context-aware and runs on live data.
[[+ step=2 | text="IBM Cognos Analytics: analytical, separate, governed" | motion="right column highlights"]]
Cognos is analytical, separate, governed and can be isolated from production.

[[T06 matrix | id=S25 | text="Who is asking?" | brief="Requester / typical ask / better fit (YAML S25), BIRT or Cognos badge per row" | motion="grid builds row by row; badge pops per row; current row glows" | est="4:47.0-5:01.9 (15 s)"]]

**NARRATION:** Another way to decide is to ask who is asking.
The planner wants tomorrow's work packs: Burt.
[[+ step=2 | text="Storeman: pick list with bins: BIRT" | motion="storeman row badge pops"]]
The storeman wants a pick list with bins: Burt.
The maintenance manager wants an eighteen-month backlog trend: Cognos.
[[T03 pip | id=X19 | text="One pack per contractor: bursting" | pip=Mei | main="Burst animation: one monthly report splits into envelopes, one per contractor (synthetic names A, B, C)" | motion="Mei PiP slides in; report card splits into three envelopes that fly to three contractor icons" | est="5:01.9-5:07.7 (6 s)"]]
The contract manager wants every contractor to receive their own monthly pack: Cognos bursting.

[[T15 challenger | id=S26 | text="What about security? Doesn't BIRT just inherit everything?" | who=[SPANISH CHALLENGER] | voice="Gemini Leda (provisional)" | motion="challenger avatar chip slides in with speech bubble; kinetic question text; music dips" | est="5:07.7-5:11.4 (4 s)"]]

**[SPANISH CHALLENGER]:** What about security?
Doesn't Burt just inherit everything?

[[T03 pip | id=S27 | text="BIRT inherits site restrictions" | pip=Mei | main="Security table (YAML S27): BIRT vs Cognos rows for authentication, site restriction, personal data" | motion="Mei PiP slides in; BIRT column builds first" | est="5:11.4-5:19.2 (8 s)"]]

**NARRATION:** In standard patterns it inherits site restrictions.
But a report can still select a field the application hides.
[[PH photo | id=X04 | text="In Cognos, security must be designed" | photo="Full-bleed: close-up of a padlock on a server cabinet door" | kw="padlock server cabinet; security lock rack" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 107%; caption slides in" | est="5:19.2-5:25.9 (7 s)"]]
And in Cognos, security must be designed.
Treat every scheduled burst as a data distribution decision.
[[T11 pitfall | id=X05 | text="Bursts copy personal data" | fix="Fix: decide the columns; every burst explainable" | motion="warning icon shakes once; envelope icons multiply; card flips to blue Fix" | est="5:25.9-5:32.9 (7 s)"]]
Names, phone numbers and addresses travel further in an email attachment than they ever did on screen,
[[KT kinetic | id=X15 | text="Explain every burst." | sfx=tick | motion="words punch in; blue underline sweep" | est="5:32.9-5:37.9 (5 s)"]]
so your data protection officer should be able to explain every burst.

---

## 5. One requirement, two designs

[[CW chapter_wipe | id=S28 | text="Chapter 5 - One requirement, two designs" | chapter=5 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="5:37.9-5:38.5 (1 s)"]]

[[T09 chart | id=S29 | text="PPM completion by site and month" | brief="Requirement: PPM completion by site and month: due, on time, late, still open. Synthetic output from the fact-reference article." | motion="stacked bars grow per site and month (on time blue, late red, still open slate); on-time % labels type above each bar; takeaway title types in" | beats=1.5;3.0 | illustrative=true | est="5:38.5-5:48.8 (10 s)"]]

**NARRATION:** Let's take one synthetic requirement and build it both ways.
[[+ step=2 | text="Due, on time, late, still open" | motion="legend chips pop in order"]]
Planned maintenance completion, by site and month: due, on time, late and still open.

[[T12 code | id=S30 | text="One aggregate query in BIRT" | lang=SQL | motion="SQL types in; CASE lines highlight one by one; YEAR() and MONTH() highlight with note ORACLE: EXTRACT" | illustrative=true | label="Illustrative, confirm for your release" | est="5:48.8-6:07.8 (19 s)"]]

**NARRATION:** In Burt, it's one aggregate query, with case expressions for each bucket, parameterised by site and dates.
[[+ step=2 | text="YEAR() and MONTH()" | motion="lines 3 and 4 highlight"]]
Notice the year and month functions.
They work on D B two and SQL Server, but Oracle needs extract.
[[+ step=3 | text="ORACLE: EXTRACT" | motion="note chip pops in red"]]
Burt SQL is database-specific unless you plan for it.

[[T08 metric | id=X17 | text="One site, 12 months: seconds" | motion="stopwatch counter ticks to a few seconds; mini bar: 1 site, 12 months" | sfx=tick | illustrative=true | est="6:07.8-6:12.3 (5 s)"]]
**NARRATION:** For one site and twelve months, it runs in seconds.
[[PH photo | id=X06 | text="All sites, 3 years, asset class, contractor" | photo="Full-bleed: wide shot of a large industrial site at dusk, no logos" | kw="industrial site dusk wide; factory exterior evening" | src="Pexels, Pixabay or Unsplash" | motion="slow pan; caption builds one dimension at a time" | est="6:12.3-6:19.0 (7 s)"]]
Then the business asks for all sites, three years, by asset class and contractor, with drill-through.
[[T11 pitfall | id=X07 | text="Nested data sets at 09:00 on day one" | fix="Fix: model it once in IBM Cognos Analytics" | motion="warning icon shakes once; nested boxes stack inside a report frame; clock shows 09:00; card flips to Fix" | est="6:19.0-6:26.0 (7 s)"]]
Nested data sets appear, the report runs at nine on the first working day, and users notice.

[[T04 architecture | id=S31 | text="Model it once" | brief="Cognos model diagram: work order query subject with calculated flags (on time, late, still open); relationships to site, asset class and vendor; then a dashboard tile and a burst icon" | motion="work order node draws; flag chips pop; relationship lines draw to site, asset class and vendor; dashboard and burst icons slide in" | beats=1.5;3.0 | est="6:26.0-6:38.8 (13 s)"]]

**NARRATION:** In Cognos, you model it once.
Flags for on time, late and open.
[[+ step=2 | text="Site, asset class, vendor" | motion="relationship lines draw"]]
Relationships to site, asset class and vendor.
Then a dashboard, and a scheduled report burst by contractor.
[[KT kinetic | id=X14 | text="Front-loaded effort. Cheap new views." | sfx=tick | motion="words punch in; blue underline sweep" | est="6:38.8-6:42.5 (4 s)"]]
The effort is front-loaded, and new views are cheap.

[[T15 challenger | id=S32 | text="Which version gives the right answer?" | who=[FRENCH CHALLENGER] | voice="Gemini Puck (provisional)" | motion="challenger avatar chip slides in with speech bubble; kinetic question text; music dips" | est="6:42.5-6:45.4 (3 s)"]]

**[FRENCH CHALLENGER]:** Which version gives the right answer?

[[T06 matrix | id=S33 | text="Agree the definitions first" | brief="Definitions grid (YAML S33): question, option A, option B, why it matters" | motion="grid builds row by row as each question is spoken; chosen option highlights blue" | est="6:45.4-6:59.1 (14 s)"]]

**MEI:** Neither, until you agree the definitions.
Is "due" the target completion date or the scheduled finish?
[[+ step=2 | text="Cancelled PMs?" | motion="row 3 highlights"]]
Are cancelled PMs excluded?
Is there a grace window?
Most Burt-versus-Cognos arguments are really undocumented-definition arguments.

---

## 6. Pitfalls and hybrid patterns

[[CW chapter_wipe | id=S34 | text="Chapter 6 - Pitfalls and hybrid patterns" | chapter=6 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="6:59.1-6:59.7 (1 s)"]]

[[T11 pitfall | id=S35 | text="Five pitfalls" | brief="Five pitfall cards flip over one by one" | motion="cards flip one by one as named, red-tinted; final card flips to Fix: one owner per definition" | est="6:59.7-7:24.9 (25 s)"]]

**NARRATION:** Five pitfalls we see again and again.
The Burt dashboard: twelve charts, twelve queries, on live data.
[[+ step=2 | text="The empty Cognos" | motion="card 1 flips"]]
The empty Cognos: licensed, installed, with no modeller and no owner.
[[+ step=3 | text="Definitions buried in SQL" | motion="card 2 flips"]]
Definitions buried in SQL, so "on time" means three things.
[[+ step=4 | text="Database-specific SQL after a move to DB2" | motion="card 3 flips"]]
Database-specific SQL that breaks quietly after a move to D B two.
[[+ step=5 | text="Two truths" | motion="cards 4 and 5 flip"]]
And two truths: Burt and Cognos showing different backlog numbers.

[[T02 presenter | id=S36 | text="Both tools, clear ownership" | slot=[MEI ON SCREEN] | layout=full frame | staging="Mei seated at the meeting table; board with logo and topic title in focus behind her" | motion="gentle push-in; two keyword chips build" | est="7:24.9-7:33.6 (9 s)"]]

**MEI:** Mature estates usually end up with both tools and clear ownership.
Burt for the record.
[[+ step=2 | text="BI for the trend" | motion="second keyword chip"]]
B I for the trend.

[[T05 migration_path | id=S37 | text="Hybrid: trend to record" | from="Dashboard tile: Late PMs 37" | to="Each work order in Maximo" | steps="Drill-through list (37 rows)" | motion="tile counter ticks to 37; drill-through list unfolds; each row links to a work order card; reporting replica bar slides in beneath both tools" | illustrative=true | est="7:33.6-7:42.7 (9 s)"]]

**NARRATION:** A dashboard tile says thirty-seven late P Ms.
[[+ step=2 | text="37 rows, each linked to Maximo" | motion="rows link out to work order cards"]]
A drill-through lists the thirty-seven, each linked back to the record in Maximo.
[[KT kinetic | id=X12 | text="Read the replica. Quiet production." | sfx=tick | motion="words punch in; blue underline sweep" | est="7:42.7-7:47.2 (5 s)"]]
Both tools read from a reporting replica, so production stays quiet.
[[T07 comparison | id=X13 | text="Agree the latency" | left="Trend: 5 minutes old is fine" | right="Pick list: rarely" | motion="columns slide in; left ticks, right shows amber clock" | est="7:47.2-7:53.8 (7 s)"]]
Agree the latency: five minutes old is fine for a trend, rarely for a pick list.

[[PH photo | id=S38 | text="A simple warehouse, loaded nightly" | photo="Full-bleed: data centre aisle at night, blue status lights" | kw="data centre night; server room blue light" | src="Pexels, Pixabay or Unsplash" | motion="slow dolly; caption builds; small star-schema icon draws in the corner" | est="7:53.8-8:17.8 (24 s)"]]

**NARRATION:** When the questions span years and several systems, go one step further.
[[+ step=2 | text="Work orders, assets, locations, dates, vendors" | motion="dimension chips pop"]]
A simple warehouse, loaded nightly, with work orders, assets, locations,
[[+ step=3 | text="Cheaper than tuning reports" | motion="cost arrow points down"]]
dates and vendors, is cheaper than tuning ever more complex reports on the live schema.
[[+ step=4 | text="Same model, another BI tool later" | motion="second tool icon attaches to the model"]]
And the same model can serve another B I tool later, if your strategy moves to Microsoft Power B I.

---

## 7. Three synthetic scenarios

[[CW chapter_wipe | id=S39 | text="Chapter 7 - Three synthetic scenarios" | chapter=7 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="8:17.8-8:18.4 (1 s)"]]

[[T07 comparison | id=S40 | text="Water utility (synthetic): split by audience" | left="BIRT: work packs and permits" | right="IBM Cognos Analytics: five-year failure trends with telemetry" | motion="columns slide in; audience icons pop: planners left, asset strategy team right" | est="8:18.4-8:33.7 (15 s)"]]

**NARRATION:** A synthetic water utility keeps work packs and permits in Burt, tuned and portable.
[[+ step=2 | text="Five-year trends with telemetry" | motion="right column highlights"]]
Its asset strategy team builds five-year failure trends in Cognos on a replica, joined to telemetry alarms.
[[+ step=3 | text="Split by audience" | motion="audience icons pop"]]
The split follows the audience.

[[T09 chart | id=S41 | text="310 registered, 40 used" | motion="bars grow: registered 310, used 40 (blue), retired 180 (slate); takeaway types: the tool was never the bottleneck" | sfx=tick | illustrative=true | est="8:33.7-8:48.6 (15 s)"]]

**NARRATION:** A synthetic university finds that forty of three hundred and ten registered reports account for almost every run.
[[+ step=2 | text="Retire 180, fix 40, one dashboard" | motion="retired bar grows; dashboard icon pops"]]
It retires a hundred and eighty, fixes the forty, and builds one dashboard with a named owner.
[[KT kinetic | id=X11 | text="The tool was never the bottleneck" | sfx=tick | motion="words punch in and stack; area-colour underline sweep" | est="8:48.6-8:51.1 (2 s)"]]
The tool was never the bottleneck.

[[PH photo | id=S42 | text="Manufacturer (synthetic): keep, replace, retire" | tag="Synthetic example" | photo="Full-bleed: manufacturing floor with machines, no people identifiable, no logos" | kw="manufacturing floor machines; factory production line" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns pan; three stamps land: keep, replace, retire" | est="8:51.1-9:15.9 (25 s)"]]

**NARRATION:** A synthetic manufacturer moving to Maximo Application Suite classifies ninety custom reports: keep, replace or retire.
[[+ step=2 | text="Upgrade = cheapest moment to rationalise" | motion="stamp: keep"]]
An upgrade is the cheapest moment to rationalise, because every report must be tested anyway.
[[+ step=3 | text="Cognos rebuilt on data modules" | motion="stamp: replace"]]
Its old Cognos reports are rebuilt on data modules over a reporting copy,
[[+ step=4 | text="Integration steps confirmed in the first rehearsal" | motion="stamp: retire"]]
and the release-specific integration steps are confirmed in the first rehearsal,
not on go-live weekend.

---

## 8. The decision checklist

[[CW chapter_wipe | id=S43 | text="Chapter 8 - The decision checklist" | chapter=8 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="9:15.9-9:16.5 (1 s)"]]

[[T02 presenter | id=S44 | text="Seven questions" | slot=[MEI ON SCREEN] | layout=full frame | staging="Mei at the table, tablet raised, presenting the list" | motion="gentle push-in; number 7 pops beside Mei" | est="9:16.5-9:19.4 (3 s)"]]

**MEI:** Here's the decision in seven questions.

[[T13 checklist | id=S45 | text="The decision in seven questions" | items="Document tied to a record or list? BIRT; Printed precisely? BIRT or a paginated tool; Trend or comparison? BI" | motion="questions tick in as spoken; the answer badge pops after each" | sfx=tick | est="9:19.4-9:34.7 (15 s)"]]

**NARRATION:** Is it a document tied to a record or a list?
Burt.
Must it be printed precisely?
[[+ step=2 | text="BIRT, or a paginated tool" | motion="answer 2 badge"]]
Burt, or a paginated tool.
Is it a trend or a comparison?
B I.
Does it join other systems?
[[PH photo | id=X08 | text="Joins other systems? BI" | photo="Full-bleed: control room with several screens, faces not identifiable" | kw="control room screens; operations centre monitors" | src="Pexels, Pixabay or Unsplash" | motion="slow pan; caption slides in" | est="9:34.7-9:42.5 (8 s)"]]
B I.
Is it distributed to many recipients?
Cognos bursting.
Does it load production?
Move it to a replica.
[[T06 matrix | id=X09 | text="And is there a named owner?" | brief="Recap grid of the seven questions and their answers (YAML X09); the last row, named owner, pulses" | motion="grid fills in one stroke; last row pulses blue" | est="9:42.5-9:47.1 (5 s)"]]
And is there a named owner?
If not, fix that first.

---

## 9. Close and end card

[[CW chapter_wipe | id=S46 | text="Close" | chapter=9 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="9:47.1-9:47.7 (1 s)"]]

[[T13 checklist | id=S47 | text="Three takeaways" | items="BIRT for the record; BI for the trend; Definitions before tools" | motion="takeaways tick in on the spoken words; progress ring fills" | sfx=tick | est="9:47.7-9:59.3 (12 s)"]]

**NARRATION:** Burt for the record.
B I for the trend.
Definitions before tools.
[[+ step=2 | text="Full article: SQL and tables on scaitechs.com" | motion="article card slides up"]]
The full article, with the SQL and comparison tables, is on the Sky Tecks website.
[[KT kinetic | id=X10 | text="Next: Cognos versus Microsoft Power BI" | sfx=tick | motion="words punch in; blue underline sweep" | est="9:59.3-10:03.0 (4 s)"]]
Next in the track: Cognos versus Power B I.

[[EC end_card | id=S48 | text="Flavio Negri, Director and Chief Architect, SCAITECHS LTD" | contact="info@scaitechs.com; UK landline (house end card)" | pointers="Next: Cognos vs Microsoft Power BI; Migrating BIRT Reports to Microsoft Power BI and SQL Server Reporting Services" | disclaimer="Indicative information only. Examples are synthetic. Validate with vendor documentation and your own testing. SCAITECHS LTD accepts no responsibility for errors, calculations, information or advice. IBM Maximo, Maximo Application Suite and IBM Cognos Analytics are IBM products; Eclipse BIRT is an Eclipse Foundation project; Microsoft Power BI and SQL Server Reporting Services are Microsoft products; SCAITECHS LTD is independent of these vendors." | ai_notice="Mei is an AI-generated presenter. The voice is synthetic." | motion="end card elements slide in staggered" | beats=1.5;3.0;4.5 | est="10:03.0-10:13.7 (11 s)"]]

**NARRATION:** Thanks for watching.
The presenter and voice in this video are AI-generated.
[[+ step=2]]
Examples are synthetic; always validate with the vendor's documentation and your own testing.

## Data payloads (YAML, keyed by scene id)

All code and figures are synthetic and come from NT19_BIRT_vs_Cognos_in_Maximo_Article_v1.1 (or are spoken in the script). Code is illustrative: test it in your own environment.

```yaml
data:
  S11:   # T12 BIRT open and fetch scripts (simplified)
    caption: "Illustrative, confirm for your release"
    code: |
      // open script (simplified)
      maximoDataSet = MXReportDataSetProvider.create(this.getDataSource().getName(), this.getName());
      maximoDataSet.open();
      var sqlText = "select wo.wonum, wo.description, wo.status, wo.siteid, "
                  + "wo.targcompdate, wo.worktype "
                  + "from workorder wo "
                  + "where " + params["where"]
                  + " and wo.istask = 0 and wo.historyflag = 0";
      maximoDataSet.setQuery(sqlText);
    code_2: |
      // fetch script (simplified)
      if (!maximoDataSet.fetch()) return (false);
      row["wonum"]  = maximoDataSet.getString("wonum");
      row["status"] = maximoDataSet.getString("status");
      return (true);
    highlight_order: [7, 10]
  S13:   # T08 counter
    counters:
      - {label: "Work orders on the list", value: "5,000", unit: ""}
      - {label: "Child queries, one per row", value: "5,000", unit: "", colour: red}
  N01:   # T12 one query for all children
    caption: "Illustrative, confirm for your release"
    code: |
      -- One query for all tasks of the selected work orders (synthetic)
      SELECT t.parent AS wonum, t.taskid, t.description, t.status
      FROM   workorder t
      WHERE  t.istask = 1
        AND  t.siteid = ?
        AND  t.parent IN (SELECT wo.wonum FROM workorder wo WHERE <current where clause>)
      ORDER BY t.parent, t.taskid
    highlight_order: [6]
  S16:   # T07
    columns: ["Query based report", "Designed BIRT report"]
    rows:
      - ["Built by", "Authorised users, from the List tab", "Developers with BIRT and Maximo skills"]
      - ["Grouping and formatting", "Limited", "Full, print-precise"]
      - ["Best for", "Quick self-service lists", "Operational documents"]
  S24:   # T07 side by side (article table, abridged to 8 rows)
    columns: [Dimension, "BIRT in Maximo", "IBM Cognos Analytics with Maximo"]
    rows:
      - ["Primary purpose", "Operational, application-embedded reports", "Enterprise BI, analysis, dashboards, distribution"]
      - ["Where it runs", "Inside the Maximo application server", "Separate platform"]
      - ["Data source", "Usually live database via scripted data sets", "Packages, data modules, replicas or warehouses"]
      - ["User's list context", "Yes, via the where parameter", "Not by default"]
      - ["Security", "Inherits site restrictions (standard patterns)", "Needs integration design"]
      - ["Self-service", "Limited (query based reports)", "Strong, if governed"]
      - ["Scheduling and bursting", "Basic", "Mature"]
      - ["Performance risk", "Load on the transactional database", "Can be isolated from production"]
  S25:   # T06 who is asking
    columns: [Requester, "Typical ask", "Better fit"]
    rows:
      - ["Planner or supervisor", "Print tomorrow's work packs for my crew", BIRT]
      - [Storeman, "Pick list with bin and barcode", BIRT]
      - ["Maintenance manager", "Backlog trend by site, last 18 months", "Cognos or another BI tool"]
      - [Finance, "Committed vs actual spend, monthly, by cost centre", "Cognos with finance data"]
      - ["Contract manager", "Each contractor gets their own monthly pack", "Cognos bursting"]
      - [Executive, "One page, five numbers, traffic lights", "Cognos dashboard"]
  S27:   # T03 main: security table
    columns: [Topic, BIRT, Cognos]
    rows:
      - [Authentication, "Maximo session", "Cognos namespace, integrated with Maximo or the corporate directory"]
      - ["Site restriction", "Inherited through standard data set patterns", "Must be modelled"]
      - ["Personal data", "Names, phone numbers, addresses", "Same, plus exports and bursts multiply copies"]
  S29:   # T09 stacked bars (synthetic output from the article)
    title: "PPM completion by site and month (synthetic)"
    categories: ["NORTH 2026-09", "NORTH 2026-10", "SOUTH 2026-09", "SOUTH 2026-10"]
    series:
      - {name: "On time", colour: blue, values: [96, 112, 60, 72]}
      - {name: "Late", colour: red, values: [18, 14, 20, 12]}
      - {name: "Still open", colour: slate, values: [6, 6, 5, 6]}
    labels_on_top: ["80.0%", "84.8%", "70.6%", "80.0%"]
    takeaway: "Due = on time + late + still open"
  S30:   # T12 portable aggregate SQL
    caption: "Illustrative, confirm for your release"
    code: |
      SELECT wo.siteid,
             YEAR(wo.targcompdate)  AS due_year,
             MONTH(wo.targcompdate) AS due_month,
             COUNT(*) AS due_count,
             SUM(CASE WHEN wo.actfinish IS NOT NULL
                       AND wo.actfinish <= wo.targcompdate THEN 1 ELSE 0 END) AS on_time,
             SUM(CASE WHEN wo.actfinish IS NOT NULL
                       AND wo.actfinish >  wo.targcompdate THEN 1 ELSE 0 END) AS late,
             SUM(CASE WHEN wo.actfinish IS NULL THEN 1 ELSE 0 END) AS still_open
      FROM   workorder wo
      WHERE  wo.worktype = 'PM' AND wo.istask = 0
        AND  wo.targcompdate >= ? AND wo.targcompdate < ?
        AND  wo.siteid = ?
      GROUP BY wo.siteid, YEAR(wo.targcompdate), MONTH(wo.targcompdate)
    highlight_order: [5, 7, 9, 2, 3]
    note: "ORACLE: EXTRACT (YEAR FROM ...)"
  X17:   # T08
    counters:
      - {label: "One site, twelve months", value: "seconds", unit: ""}
  S33:   # T06 definitions (article)
    columns: [Question, "Option A", "Option B", "Why it matters"]
    rows:
      - ["Which date is due?", "Target completion date", "Scheduled finish", "Different months for the same work order"]
      - ["What is completed?", "Actual finish filled", "Status COMP or CLOSE", "Cancelled work may have no actual finish"]
      - ["Cancelled PMs?", "Excluded", "Counted as missed", "Moves the percentage by several points"]
      - ["Tolerance", "Same day", "Within a grace window", "Organisations often allow a window"]
      - ["Child tasks", "Excluded (istask = 0)", "Included", "Double counting"]
  S37:   # T05 hybrid
    tile: {label: "Late PMs", value: 37}
    list_rows: 37
    link: "Open the work order in Maximo"
    base: "Reporting replica beneath both tools"
  X13:   # T07 latency
    columns: ["Trend", "Pick list"]
    rows:
      - ["Five minutes old", "fine", "rarely acceptable"]
  S41:   # T09 bars (spoken figures)
    title: "Registered reports vs reports used (synthetic university)"
    bars:
      - {label: "Registered", value: 310, colour: slate}
      - {label: "Used", value: 40, colour: blue}
      - {label: "Retired", value: 180, colour: slate}
  X09:   # T06 recap of the seven questions
    columns: [Question, "Start with"]
    rows:
      - ["Document tied to a record or a list?", BIRT]
      - ["Printed precisely?", "BIRT, or a paginated tool"]
      - ["Trend or comparison?", BI]
      - ["Joins other systems?", BI]
      - ["Many recipients?", "Cognos bursting"]
      - ["Loads production?", "Move it to a replica"]
      - ["Named owner?", "If not, fix that first"]
```

## Short (2 to 3 min) and reel (40 to 60 s) cut plans from this scene plan

- **Short** (follow NT19_ShortReel_v1 narration), presenter Mei: S01 hook / S04 Mei split with lower third / S05 which-job diagram / S10 BIRT request flow / S11 where-parameter code (pip=Mei) / S13 child-query counter / N01 one-query fix / S18 Cognos route / S29 PPM chart / S33 definitions grid / S37 hybrid 37 late PMs / S41 310 vs 40 chart / S47 takeaways / end card.
- **Reel** (9:16, Mei on screen most of the time): hook "BIRT for the record, BI for the trend" (KT) / S13 counter 5,000 child queries / S37 tile 37 late PMs with drill-through / call to the full video.

## Self-check against Visual Standard v3 (generated by j09_validate.py)

| # | Rule (Visual Standard v3, long format) | Required | This file | Result |
|---|---|---|---|---|
| 1 | Narration identical to source (turns, order, words) | 0 differences | 40/40 turns, 0 differences | PASS |
| 2 | Speaker labels use presenter / [FRENCH or SPANISH CHALLENGER] | 0 | 0 legacy labels | PASS |
| 3 | Runtime (long 10 to 14.5 min) | 10:00 to 14:30 | 10:13.7 | PASS |
| 4 | Max seconds with no visual change | <= 12 s | 8.3 s (at 8:09.5) | PASS |
| 5 | Max static seconds in first 30 s | <= 4 s | 3.7 s | PASS |
| 6 | Hook: first visual + spoken line within 5 s | T01 at 0 s, speech < 5 s | T01 at 0.0 s; speech at 0.0 s | PASS |
| 7 | Title slide within 5 to 8 s of start, max 4 s | start <= 8 s, <= 4 s | 0:01.6 3.7 s | PASS |
| 8 | Animated diagrams that build (T04, T05, T10) | >= 4 | 5 | PASS |
| 9 | Animated charts or counters (T08, T09) | >= 3 | 4 | PASS |
| 10 | Photos or B-roll (licence-safe) | >= 6 | 10 | PASS |
| 11 | Code / SQL highlight panels (T12) | >= 2 | 3 | PASS |
| 12 | Comparison tables or matrices (T06, T07) | >= 2 | 8 | PASS |
| 13 | Timeline or process animations (T14) | >= 1 | 1 | PASS |
| 14 | Kinetic typography key points (KT) | >= 6 | 7 | PASS |
| 15 | Picture-in-picture presenter moments | >= 3 | 4 | PASS |
| 16 | Challenger question cards (T15) | >= 2 | 5 | PASS |
| 17 | Distinct layout templates (T01-T15) | >= 8 | 14 (T01, T02, T03, T04, T05, T06, T07, T08, T09, T11, T12, T13, T14, T15) | PASS |
| 18 | Same template twice in a row (chapter wipes ignored) | 0 | 0 | PASS |
| 19 | Largest template share of runtime | < 25% | PH 15.7% | PASS |
| 20 | Visual changes per minute (worst minute) | >= 6 | 11 (average 15) | PASS |
| 21 | Max gap between pattern interrupts | <= 75 s | 38 s | PASS |
| 22 | Every scene on screen at least 1.5 s (no zero-length scenes) | 0 | 0 short | PASS |
| 23 | Kinetic typography scenes max 6 s | 0 | 0 over | PASS |
| 24 | Kinetic typography max 6 words on screen | 0 | 0 over | PASS |
| 25 | Full-bleed photo / B-roll per chapter (close excluded) | every content chapter | 8/8 chapters | PASS |
| 26 | Lint: product names in full, DB names in capitals | clean | clean | PASS |
| 27 | Lint: no retired names or unapproved challenger names | none | none | PASS |

Overall: **PASS** (27/27 rules). Estimated runtime 10:13.7 (145 words a minute plus reading holds; the factory's word timestamps replace these estimates). Scenes: 68. Template share of runtime: PH 15.7%, T07 9.3%, T05 8.2%, T11 8.0%, T12 7.7%, T03 7.0%, T13 6.7%, T04 6.2%, T02 5.8%, T06 5.4%, T09 4.1%, KT 3.7%, T14 3.0%, T15 3.0%, T08 2.6%, EC 1.8%, CW 0.9%, TS 0.6%, T01 0.4%.

### Notes on this file
- **Spoken self-introduction:** resolved in v3.1: Mei says "I'm Mei, the Academy's AI presenter for data, analytics and reporting." (script and scene plan changed together; narration identical).
- **Episode and topic numbers:** resolved in v3.1: removed from the spoken lines; nothing on screen shows an episode or topic number.
- **Fact reference:** release-specific statements (BIRT 4.3.1 for Maximo 7.6, 4.8 documented for Maximo Manage; own Cognos Analytics 12 licence from Maximo Manage 9.0) are shown with "confirm for your release" or "confirm in writing", as the article v1.1 asks.
- **Derived scenes:** 0. Every visual comes from the source ON SCREEN briefs or from the article's tables, scripts, SQL and synthetic results (S29 uses the article's NORTH / SOUTH sample output).

### Changes in v3.1 (peer review P4, 2026-12-21)
- Mei's self-introduction and the topic-number line changed with script v1.1
- Microsoft Power BI named in full in chapter 6
- End-card disclaimer gains the vendor ownership and independence line
- Code windows S11, N01, S30 labelled "Illustrative, confirm for your release"
- Re-validated with j09_validate.py, presenter Mei: 27/27 PASS, estimated runtime 10:13.7.
