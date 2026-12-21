---
clearance: public
title: NT20 scene-cue script v3.1 (Visual Standard v3, presenter Mei)
source: NT20_Cognos_vs_Power_BI_Script_v1.1.md (Drive 1ONzUnGiFqlVEnghx3n-mu5v6lVa0yPIQ), script v1.1 from peer review P4 on 2026-12-21; narration identical to it word for word
fact_reference: NT20_Cognos_vs_Power_BI_Article_v1.0.md (Drive 15eCcNRoNQrpya9p_2hslQO2uCx95d6Ra); no English v1.1 exists in folder 1MJpNQhyRrmR1da2oG3XFPI7BXL-o7g2F (only a French v1.1)
standard: SCAITECHS Video Visual Standard v3.0 (Google Doc 1BIXWjKjfh6n6vQV9igEocVCNI_J-6vxtkxPTyZ2a8DI)
job: Job Queue D3 (day run 21 Dec 2026), Cues_Mei_v1
author: Flavio Negri
version: v3.1
supersedes: NT20_SceneCues_v3.0.md (Cues_Mei_v1)
peer_review: PeerReview_Mei_v1 (three independent reviews: facts, house style and confidentiality, video quality)
review: "v3.1 after peer review P4 (2026-12-21): narration follows NT20_Cognos_vs_Power_BI_Script_v1.1.md word for word (presenter Mei, no episode or topic numbers spoken); code windows labelled Illustrative, confirm for your release; re-validated with j09_validate.py presenter Mei, 27/27. v3.0 history: hand-authored data-visual pass over the J09 pre-pass."
---

# Cognos vs Power BI: Choosing a Reporting Platform for Maximo and CAFM

**Episode file:** NT20. **Source format:** v2 (NARRATION / MEI / CHALLENGER lines with ON SCREEN briefs). **Series on screen:** Reporting and Analytics (no episode or topic numbers on screen).
**Presenter:** Mei, the Academy's AI presenter for data, analytics and reporting (AI-generated, labelled as AI on screen). Lower third on her first appearance: line 1 "Mei, AI presenter, SCAITECHS Academy", line 2 "DATA, ANALYTICS AND REPORTING", plus the AI-presenter label. **Voice:** Mei, Gemini Aoede (Gemini Flash TTS, free tier), as in the NT20 short and reel file; her on-camera lines and the NARRATION voice-over are the same voice. Any "Voice: Antonia" or "[ADA ON SCREEN]" line in the source header is history only.
**Challengers:** [FRENCH CHALLENGER] (young French man, provisional voice Gemini Puck) and [SPANISH CHALLENGER] (young Spanish woman, provisional voice Gemini Leda). Names not approved: placeholders only. First challenger in this file: [SPANISH CHALLENGER]; the two then alternate.
**Accent colour:** IBM Maximo blue #1F5FBF (light #5B8FE0) as the area accent; IBM Cognos Analytics items in blue and Microsoft Power BI items in Power BI dark yellow #C99A06 (light #E6BE3A) wherever the two are compared. Neutrals: deep navy #0B1726, off-white #F5F7FA, mid grey #6B7785. Technology tokens where items are compared: DB2 = IBM blue #1F5FBF, ORACLE = #C62828, SQL SERVER and items with no area colour = slate #8A99AD, Microsoft Power BI = #C99A06, MRI Evolution = #1B5E3A. Fonts Inter / JetBrains Mono (code min 28 px). Icons Lucide, 2 px line.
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

[[T01 hook_burst | id=S01 | text="Cognos or Microsoft Power BI?" | broll="Full-bleed B-roll: facilities control room with wall screens out of focus, slow push-in" | kw="control room screens; operations room dashboards blurred" | src="Pexels or Pixabay video" | motion="B-roll push-in from frame 1; two product names punch in from left (blue) and right (yellow); a question mark pops between them" | beats=0.8;1.6;2.4;3.2;4.0 | sfx=whoosh | est="0:00.0-0:01.6 (2 s)"]]

**NARRATION:** Reporting and analytics.
[[TS title_slide | id=S02 | text="Cognos vs Power BI: Choosing a Reporting Platform for Maximo and CAFM" | series="Reporting and Analytics" | brief="House-style title slide, Maximo blue with a yellow Power BI token; series banner Reporting and Analytics (no topic number on screen); SCAITECHS logo" | motion="house-style title slide; elements slide in staggered 0.1 s" | beats=1.2;2.4 | est="0:01.6-0:03.7 (2 s)"]]
Cognos versus Power B I:
[[KT kinetic | id=S03 | text="For Maximo and CAFM" | motion="words punch in one by one; blue underline sweep" | beats=1.0;2.0;3.0 | est="0:03.7-0:07.0 (3 s)"]]
choosing a reporting platform for Maximo and caff-em.

---

## 1. The question behind the question

[[CW chapter_wipe | id=S04 | text="Chapter 1 - The question behind the question" | chapter=1 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="0:07.0-0:07.6 (1 s)"]]

[[T02 presenter | id=S05 | text="Mei, AI presenter" | slot=[MEI ON SCREEN] | layout=split, Mei left, head fully in frame | staging="Mei standing close to her desk, tablet in hand; camera zooms from full body to close-up" | lower_third="Line 1: Mei, AI presenter, SCAITECHS Academy; line 2: DATA, ANALYTICS AND REPORTING; AI-presenter label (4 s)" | photo="Right half: two identical mini bar charts side by side, labelled IBM Cognos Analytics (blue) and Microsoft Power BI (yellow)" | src="own render" | motion="lower third slides in at 0.5 s; camera push starts at 2.0 s; the two mini charts build in sync with the spoken words" | beats=0.5;2.0;3.5;5.0;6.5;8.0;9.5;11.0;12.5;14.0 | est="0:07.6-0:25.0 (17 s)"]]

**MEI:** I'm Mei, the Academy's AI presenter for data, analytics and reporting.
[[+ step=2 | text="Cognos or Power BI?" | motion="both product chips pop"]]
When a maintenance team asks "Cognos
[[+ step=3 | text="Not about charts" | motion="chips dim"]]
or Power B I?", it's rarely asking about charts.
[[+ step=4 | text="Both draw a bar chart" | motion="both mini charts grow"]]
Both draw a bar chart.
[[+ step=5 | text="Both filter by site" | motion="site slicer pops on both"]]
Both filter by site.
[[+ step=6 | text="Both export to PDF" | motion="PDF icon pops on both"]]
Both export to P D F.

[[T13 checklist | id=S06 | text="The real questions" | items="Where does the data live?; Who owns the model?; How do reports reach people?; Five-year cost?; Which skills can we hire?" | motion="five question cards appear one by one as spoken; progress ring fills" | beats=1.5;3.0;4.5;6.0;7.5;9.0;10.5;12.0;13.5;15.0;16.5;18.0;19.5;21.0;22.5;24.0;25.5;27.0;28.5;30.0 | hold=1.5 | est="0:25.0-0:32.7 (8 s)"]]

**NARRATION:** The real questions are where the data lives,
[[+ step=2 | text="Who owns the model?" | motion="card 2"]]
who builds and owns the model,
[[PH photo | id=X01 | text="How do reports reach hundreds of people?" | photo="Full-bleed: large open-plan office from above, desks and screens, faces not identifiable" | kw="large office from above; open plan office wide" | src="Pexels, Pixabay or Unsplash" | motion="slow top-down pan; caption slides in" | est="0:32.7-0:35.2 (2 s)"]]
how reports reach hundreds of people,
[[T13 checklist | id=X02 | text="The real questions" | items="Five-year cost?; Which skills can we hire?" | motion="question cards 4 and 5 return and tick as spoken" | hold=1.5 | est="0:35.2-0:44.9 (10 s)"]]
what licences cost over five years,
[[+ step=5 | text="Which skills can we hire?" | motion="card 5 ticks"]]
and which skills you can hire
and keep.

**NARRATION:** For Maximo there's a twist.
[[T04 architecture | id=N01 | text="Maintenance sits between two worlds" | brief="Two-sided diagram: IBM side (Maximo, IBM Cognos Analytics as the enterprise reporting companion); Microsoft side (Microsoft 365, finance, HR, board, Microsoft Power BI); maintenance team node in the middle" | motion="IBM side draws in blue; Microsoft side in yellow; maintenance node glows between them" | est="0:44.9-1:02.7 (18 s)"]]
I B M positions Cog-noss Analytics as the enterprise reporting companion to Maximo.
[[+ step=7 | text="Microsoft Power BI: already in the building" | motion="Microsoft side builds"]]
Microsoft Power B I is usually already in the building,
[[+ step=8 | text="Finance, HR, board on Microsoft 365" | motion="three user groups pop on the Microsoft side"]]
because finance, H R and the board use it with Microsoft three six five.
[[+ step=9 | text="Maintenance sits between" | motion="maintenance team node glows in the middle"]]
Maintenance teams sit between the two.

[[T15 challenger | id=S07 | text="So which one wins?" | who=[SPANISH CHALLENGER] | voice="Gemini Leda (provisional)" | motion="challenger avatar chip slides in with speech bubble; kinetic question text; music dips" | est="1:02.7-1:04.8 (2 s)"]]

**[SPANISH CHALLENGER]:** So which one wins?

[[T02 presenter | id=S08 | text="Four things we can measure" | slot=[MEI ON SCREEN] | layout=full frame | motion="gentle push-in; number 4 pops beside Mei" | est="1:04.8-1:10.6 (6 s)"]]

**MEI:** It depends on four things we can actually measure.
Let's go through them.

---

## 2. Two platforms in brief

[[CW chapter_wipe | id=S09 | text="Chapter 2 - Two platforms in brief" | chapter=2 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="1:10.6-1:11.2 (1 s)"]]

[[T07 comparison | id=S10 | text="Two platforms in brief" | left="IBM Cognos Analytics" | right="Microsoft Power BI" | brief="Left column builds now: authored reports, dashboards and stories, packages and data modules, bursting, on premises or cloud (YAML S10)" | motion="left column slides in blue; rows reveal as named; right column waits greyed" | beats=1.0;2.0 | hold=1.5 | est="1:11.2-1:36.6 (25 s)"]]

**NARRATION:** Cognos brings authored reports with precise layout, dashboards and stories,
[[+ step=2 | text="Governed model; mature scheduling" | motion="rows 3 and 4 reveal"]]
a governed model through packages or data modules, and mature scheduling
and bursting.
[[+ step=3 | text="On premises, containers or IBM cloud" | motion="row 5 reveals"]]
It runs on premises, in containers, or as I B M's cloud service.
[[+ step=4 | text="Maximo Manage 9.0: own Cognos Analytics licence (IBM)" | motion="note chip slides in"]]
From Maximo Manage nine point oh, I B M documents that you can use your own licence of Cognos Analytics
[[+ step=5 | text="Cognos Analytics 12" | motion="version badge pops"]]
twelve.

[[T03 pip | id=S11 | text="Microsoft Power BI in brief" | pip=Mei | main="Right column of the S10 table builds in yellow: Desktop, service, paginated reports in Report Builder, Report Server, gateway" | motion="Mei PiP slides in; right column rows reveal as named" | hold=1.5 | est="1:36.6-1:47.2 (11 s)"]]

**NARRATION:** Power B I brings Desktop for models and interactive reports,
[[+ step=2 | text="Paginated reports for print-ready documents" | motion="row 3 reveals"]]
the service for sharing and security, paginated reports for print-ready output,
[[PH photo | id=X03 | text="Report Server on premises; a gateway to your databases" | photo="Full-bleed: on-premises server room with network cabling, no logos" | kw="server room cabling; on premises servers" | src="Pexels, Pixabay or Unsplash" | motion="slow pan; caption slides in" | est="1:47.2-1:53.0 (6 s)"]]
Report Server for on-premises hosting, and a gateway to reach databases inside your network.

[[T06 matrix | id=S12 | text="How Microsoft Power BI is licensed" | brief="Licence matrix (YAML S12): Pro, Premium Per User, Fabric capacity; free viewers on F64 or P1 and above per Microsoft guidance; confirm for your agreement" | motion="grid builds row by row; the free-viewer cell highlights yellow with an amber confirm stamp" | hold=1.5 | est="1:53.0-2:12.7 (20 s)"]]

**NARRATION:** Power B I is licensed per user, with Pro or Premium Per User, or per capacity through Microsoft Fabric.
[[+ step=2 | text="Free viewers: F64 or P1 and above" | motion="cell highlights"]]
Microsoft's guidance says free-licence users can view content only on F sixty-four or P one capacity and above.
[[+ step=3 | text="Confirm for your agreement" | motion="amber stamp lands"]]
Check that against your own agreement.

[[T15 challenger | id=S13 | text="And AI features? Everyone's asking." | who=[FRENCH CHALLENGER] | voice="Gemini Puck (provisional)" | motion="challenger avatar chip slides in with speech bubble; kinetic question text; music dips" | est="2:12.7-2:15.2 (2 s)"]]

**[FRENCH CHALLENGER]:** And AI features?
Everyone's asking.

[[T03 pip | id=S14 | text="AI on a good model, not instead of one" | pip=Mei | main="Two chips: AI assistant in recent IBM Cognos Analytics releases (to confirm); Copilot in Microsoft Power BI (capacity and tenant settings apply)" | motion="Mei PiP slides in; chips pop; a model card slides under both" | est="2:15.2-2:30.5 (15 s)"]]

**NARRATION:** Both now offer AI assistance: an assistant in recent Cognos releases,
[[+ step=2 | text="Copilot: capacity and tenant settings" | motion="chip 2 detail"]]
and Copilot in Power B I, with capacity and tenant settings.
[[+ step=3 | text="Accelerator, never a substitute" | motion="model card slides under both chips"]]
Treat both as accelerators on a good model, never as a substitute for one.

---

## 3. Getting to the EAM data

[[CW chapter_wipe | id=S15 | text="Chapter 3 - Getting to the EAM data" | chapter=3 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="2:30.5-2:31.1 (1 s)"]]

[[T05 migration_path | id=S16 | text="Report from a replica, not production" | from="EAM database (DB2, ORACLE, SQL SERVER)" | to="IBM Cognos Analytics and Microsoft Power BI" | steps="Reporting replica; Warehouse" | motion="from card left with three DB tokens; chevrons appear; token travels; a direct arrow from both tools to production draws and gets a red X" | beats=1.5;3.0 | hold=1.5 | est="2:31.1-2:49.9 (19 s)"]]

**NARRATION:** Maximo and most caff-em systems keep their data in D B two, Oracle or sequel server.
[[+ step=2 | text="Both can query it directly" | motion="direct arrow draws"]]
Both tools can query that directly.
Neither should, at scale.
[[+ step=3 | text="Every click = a query on production" | motion="red X lands on the direct arrow"]]
Every dashboard click on a live transactional schema is a query your users pay for.

[[T07 comparison | id=N02 | text="Import vs DirectQuery" | left="Import: copied into an in-memory model, refreshed on a schedule" | right="DirectQuery: every visual queries the source" | motion="columns slide in; rows reveal; Import gets a safe-default badge for EAM" | est="2:49.9-3:07.7 (18 s)"]]
**NARRATION:** Power B I offers import, where data is copied into an in-memory model
[[+ step=5 | text="DirectQuery: every visual queries the source" | motion="right column reveals"]]
and refreshed on a schedule, and direct query, where every visual queries the source.
[[+ step=6 | text="EAM: import from a replica or warehouse" | motion="safe-default badge pops on Import"]]
For E A M, import from a replica or a warehouse is the safe default.

[[T04 architecture | id=S17 | text="Model a star, not the EAM schema" | brief="Star schema: Fact Work Order in the centre; Dim Asset, Dim Location, Dim Date, Dim Vendor around it; Fact WO Status Change beside it (YAML S17)" | motion="fact draws first; dimensions pop around it; one-way arrows animate; status-change fact slides in beside" | hold=1.5 | est="3:07.7-3:14.6 (7 s)"]]

**NARRATION:** And whichever tool you choose, don't mirror the E A M schema.
[[T08 metric | id=X17 | text="A work order: 100+ attributes" | motion="counter ticks 0 to 100+ over 1.0 s; attribute chips spill out of a work order card" | sfx=tick | est="3:14.6-3:22.5 (8 s)"]]
A Maximo work order carries well over a hundred attributes, with status history, labour and costs in other tables.
[[PH photo | id=X04 | text="Present a star" | photo="Full-bleed: architectural ceiling with beams radiating from a centre point, looking up" | kw="radial ceiling beams; architecture ceiling looking up" | src="Pexels, Pixabay or Unsplash" | motion="slow rotation 2 degrees and zoom; caption slides in; star-schema outline overlays faintly" | est="3:22.5-3:30.3 (8 s)"]]
Present a star: a work order fact, a status change fact, and dimensions for asset, location, date and vendor.

[[T12 code | id=S18 | text="A thin reporting view, owned by the database team" | lang=SQL | motion="SQL view types in; status-flag CASE lines highlight; COALESCE cost roll-up highlights" | illustrative=true | label="Illustrative, confirm for your release" | est="3:30.3-3:46.9 (17 s)"]]

**NARRATION:** A thin reporting view, owned by the database team, protects both tools from schema detail.
[[+ step=2 | text="Status synonyms" | motion="status CASE line highlights"]]
And remember that status values can be synonyms.
[[+ step=3 | text="Map them in the view" | motion="mapping arrow draws"]]
Map them in the view, or a site using its own "complete" status quietly drops out.

[[T15 challenger | id=S19 | text="What about backlog last month? The view only shows today." | who=[SPANISH CHALLENGER] | voice="Gemini Leda (provisional)" | motion="challenger avatar chip slides in with speech bubble; kinetic question text; music dips" | est="3:46.9-3:51.4 (5 s)"]]

**[SPANISH CHALLENGER]:** What about backlog last month?
The view only shows today.

[[T03 pip | id=S20 | text="Snapshot nightly. Print the as-of time." | pip=Mei | main="Nightly snapshot table builds row by row (snapshot date, WO key, site, status, is open); an as-of stamp prints on a report page" | motion="Mei PiP slides in; rows append with a moon icon; stamp lands" | label="Illustrative, confirm for your release" | est="3:51.4-4:12.5 (21 s)"]]

**NARRATION:** Exactly.
Current status can't tell you what was open at the end of last month.
[[+ step=2 | text="Nightly snapshot or status-change fact" | motion="rows append"]]
Build a nightly snapshot table, or a status change fact from the status history,
[[+ step=3 | text="As of: on every page" | motion="stamp lands"]]
and print the "as of" time on every page.
[[+ step=4 | text="Disputes about refresh times" | motion="two clocks show different times, then align"]]
Many disputes about numbers turn out to be disputes about refresh time.

---

## 4. One dashboard, two builds

[[CW chapter_wipe | id=S21 | text="Chapter 4 - One dashboard, two builds" | chapter=4 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="4:12.5-4:13.1 (1 s)"]]

[[T09 chart | id=S22 | text="One dashboard, two builds" | brief="Requirement (synthetic): monthly facilities dashboard: PPM compliance, reactive response, backlog, by region and contractor; contractor PDFs. Dashboard mock-up uses the article's synthetic East and West values." | motion="dashboard mock-up assembles: PPM compliance bars by region and month grow, backlog line draws; a PDF icon per contractor pops last" | beats=1.5;3.0 | illustrative=true | est="4:13.1-4:24.7 (12 s)"]]

**NARRATION:** Let's build one synthetic dashboard both ways.
Planned maintenance compliance, reactive response and backlog, by region and contractor,
[[+ step=2 | text="Monthly PDF per contractor" | motion="PDF icons pop"]]
with a monthly P D F for every contractor.

[[T07 comparison | id=S23 | text="Definitions first, signed off" | brief="Definitions table (YAML S23): PPM due, PPM on time, compliance %, reactive attended in target, backlog" | motion="table slides in; rows reveal as named; signature line draws at the bottom" | est="4:24.7-4:37.9 (13 s)"]]

**NARRATION:** First, definitions, written down and signed off before any tool opens.
What counts as due.
[[+ step=2 | text="What counts as on time" | motion="row 2 highlights"]]
What counts as on time.
Whether cancelled work is excluded.
Everything after that just implements them.

[[T12 code | id=S24 | text="Each definition becomes a DAX measure" | lang=DAX | motion="DAX window slides in; PPM Due types; USERELATIONSHIP line highlights yellow; PPM Compliance % with DIVIDE types below" | illustrative=true | label="Illustrative, confirm for your release" | est="4:37.9-4:56.5 (19 s)"]]

**NARRATION:** In Power B I, each definition becomes a dax measure.
Look at use relationship.
[[+ step=2 | text="Reported, target, actual finish" | motion="three date chips pop beside the code"]]
A work order has several dates: reported, target and actual finish.
[[+ step=3 | text="USERELATIONSHIP picks the date" | motion="line highlights yellow"]]
Only one can drive the date table at a time, so every measure must say which date it means.

[[T03 pip | id=S25 | text="Row-level security per contractor" | pip=Mei | main="DAX window: contractor role filter with USERPRINCIPALNAME against a synthetic vendor mapping table (YAML S25)" | motion="Mei PiP slides in; filter types; USERPRINCIPALNAME highlights" | illustrative=true | label="Illustrative, confirm for your release" | est="4:56.5-5:06.4 (10 s)"]]

**NARRATION:** Row-level security limits each contractor to their own rows.
[[+ step=2 | text="Paginated report on the same model" | motion="PDF icon attaches to the model"]]
The contractor P D Fs come from a paginated report on the same model,
[[PH photo | id=X05 | text="Contractor PDFs: paginated report plus subscription" | photo="Full-bleed: printed report packs in envelopes on a desk, no names readable" | kw="envelopes documents desk; mail stack office" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 106%; caption slides in" | est="5:06.4-5:09.3 (3 s)"]]
with a vendor parameter and a subscription.

[[T12 code | id=S26 | text="The same definitions in Cognos" | lang=Cognos expression | motion="expression panel slides in; flag calculations type; total ( ... ) / nullif ( total ( ... ), 0 ) highlights blue; burst icon pops" | illustrative=true | label="Illustrative, confirm for your release" | est="5:09.3-5:24.6 (15 s)"]]

**NARRATION:** In Cognos, the same definitions become calculations in a data module.
Data security restricts contractor users.
[[+ step=2 | text="Burst by vendor" | motion="burst icon fans out envelopes"]]
And the P D Fs come from an authored report burst by vendor,
[[+ step=3 | text="First-class in Cognos" | motion="badge pops"]]
which Cognos treats as a first-class feature.

[[T15 challenger | id=S27 | text="What if the two builds give different numbers?" | who=[FRENCH CHALLENGER] | voice="Gemini Puck (provisional)" | motion="challenger avatar chip slides in with speech bubble; kinetic question text; music dips" | est="5:24.6-5:28.3 (4 s)"]]

**[FRENCH CHALLENGER]:** What if the two builds give different numbers?

[[T02 presenter | id=S28 | text="Check the definition, not the tool" | slot=[MEI ON SCREEN] | layout=full frame | motion="gentle push-in; keyword types under Mei" | est="5:28.3-5:41.1 (13 s)"]]

**MEI:** Then check the definition, not the tool.
Which date drove the month?
Were cancelled jobs excluded?
[[+ step=2 | text="Were child tasks counted?" | motion="question chip pops"]]
Were child tasks counted?
In our experience the tool is almost never the cause.

[[T06 matrix | id=S29 | text="Reconcile at the lowest grain" | brief="Synthetic reconciliation table (YAML S29): region, month, PPM due, on time, compliance, backlog" | motion="grid builds row by row; a magnifier drills from a region row into single work orders" | illustrative=true | est="5:41.1-5:48.1 (7 s)"]]

**NARRATION:** And reconcile at the lowest grain, work order by work order, not just the headline percentage.
[[KT kinetic | id=X16 | text="Two wrong numbers can average right." | sfx=tick | motion="words punch in; red underline under wrong, blue under right" | est="5:48.1-5:52.7 (5 s)"]]
Two wrong numbers can easily average out to the right one.

---

## 5. The PDF problem

[[CW chapter_wipe | id=S30 | text="Chapter 5 - The PDF problem" | chapter=5 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="5:52.7-5:53.3 (1 s)"]]

[[T08 metric | id=S31 | text="200 PDFs a month" | brief="Pile of documents: contractor packs, statutory inspection summaries, asset registers" | motion="document pile builds; counter ticks 0 to 200 over 1.2 s" | sfx=tick | illustrative=true | est="5:53.3-6:04.9 (12 s)"]]

**NARRATION:** E A M reporting has a long tail of documents that must be printed, emailed or archived.
[[+ step=2 | text="Where the platforms differ most" | motion="pile splits into two lanes"]]
This is where the two platforms differ most in practice.

[[T07 comparison | id=N03 | text="Where the platforms differ most" | left="IBM Cognos Analytics: scheduled, burst, paginated output is a core feature" | right="Microsoft Power BI: interactive in Desktop, paginated in Report Builder" | motion="columns slide in; rows reveal as named; subscription row last" | est="6:04.9-6:21.8 (17 s)"]]
**NARRATION:** Cognos treats scheduled, burst, paginated output as a core feature.
[[+ step=4 | text="Power BI: Desktop vs paginated" | motion="right column splits in two"]]
Power B I splits the world: interactive reports in Desktop, paginated reports in Report Builder.
[[+ step=5 | text="Subscriptions: some features depend on capacity" | motion="amber note pops"]]
Both are delivered by subscriptions, and some subscription features depend on your licence or capacity.

[[T09 chart | id=S32 | text="Is a third of your estate PDF to a list?" | motion="donut draws; a threshold marker sets at one third; the filled share sweeps toward it and stops on the marker; takeaway types: weigh it heavily" | illustrative=true | hold=0.4 | est="6:21.8-6:23.4 (2 s)"]]

**NARRATION:** Count it.
[[PH photo | id=X06 | text="PDF to a distribution list" | photo="Full-bleed: office printer printing a stack of pages, close-up" | kw="office printer printing pages; printer output close up" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 107%; caption slides in" | est="6:23.4-6:30.9 (7 s)"]]
If more than a third of your current estate is a P D F to a distribution list,
[[T14 timeline | id=X07 | text="Paginated reports from day one" | motion="migration timeline draws (linear): model, reports, paginated reports on day one; a crossed-out afterthought marker sits at the end of the line" | beats=1.5 | est="6:30.9-6:46.6 (16 s)"]]
give that a heavy weight in the decision.
And if you're moving from Cognos to Power B I,
[[+ step=4 | text="Day one, not an afterthought" | motion="day-one milestone pops"]]
plan those reports as paginated reports from day one, not as an afterthought when the first contractor asks where their
[[KT kinetic | id=X15 | text="Where did our pack go?" | sfx=tick | motion="words punch in; question mark pops" | hold=0.8 | est="6:46.6-6:48.2 (2 s)"]]
pack went.

---

## 6. Cost and licensing, honestly

[[CW chapter_wipe | id=S33 | text="Chapter 6 - Cost and licensing, honestly" | chapter=6 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="6:48.2-6:48.8 (1 s)"]]

[[T07 comparison | id=S34 | text="Five-year cost, line by line" | left="IBM Cognos Analytics" | right="Microsoft Power BI" | brief="Five-year cost lines (YAML S34): authors, viewers, hosting, gateway, skills, existing entitlement" | motion="cost lines reveal row by row; no prices shown" | est="6:48.8-6:57.1 (8 s)"]]

**NARRATION:** Never compare list prices alone.
Build a five-year view: authors, viewers, hosting, connectivity, skills, and what you already own.

[[T11 pitfall | id=S35 | text="Free with E5... until 400 viewers need capacity" | fix="Cognos included... but not the roles you planned" | motion="two surprise cards; each shakes once and flips to its catch" | est="6:57.1-7:06.2 (9 s)"]]

**NARRATION:** Two surprises come up again and again.
[[+ step=2 | text="Cognos included... not the roles you planned" | motion="second card flips"]]
An organisation counts Power B I as free because its Microsoft licences include Pro,
[[T08 metric | id=X19 | text="400 frontline viewers without Pro" | motion="counter ticks 0 to 400; viewer icons fill a grid; capacity badge pops" | sfx=tick | illustrative=true | est="7:06.2-7:18.2 (12 s)"]]
then finds that four hundred frontline viewers without Pro need capacity.
[[+ step=4 | text="Cognos included... not the roles planned" | motion="second counter card slides in"]]
Another counts Cognos as included with Maximo, then finds the included roles don't cover the authoring it planned.

[[T15 challenger | id=S36 | text="And skills?" | who=[SPANISH CHALLENGER] | voice="Gemini Leda (provisional)" | motion="challenger avatar chip slides in with speech bubble; kinetic question text; music dips" | hold=0.4 | est="7:18.2-7:19.8 (2 s)"]]

**[SPANISH CHALLENGER]:** And skills?

[[T03 pip | id=S37 | text="Skills are a cost line too" | pip=Mei | main="Skills market bar: Microsoft Power BI broad (wide yellow bar), IBM Cognos Analytics specialist (narrow blue bar)" | motion="Mei PiP slides in; bars grow" | est="7:19.8-7:26.8 (7 s)"]]

**NARRATION:** Power B I skills are broad and easy to hire.
Cognos skills are specialist and established.
[[PH photo | id=X08 | text="One key person = a cost line" | photo="Full-bleed: an empty office chair at a desk with two monitors, monitors off" | kw="empty office chair desk; empty workstation" | src="Pexels, Pixabay or Unsplash" | motion="slow push-in; caption slides in" | est="7:26.8-7:32.6 (6 s)"]]
If losing one key person would stop your reporting, that's a cost line too.

[[T05 migration_path | id=X09 | text="Migration is a rebuild" | from="Cognos estate" | to="Microsoft Power BI" | steps="Model first; Reports; Reconciliation; One audience at a time" | motion="from card left, to card right; no one-click converter badge crosses out; chevrons appear in sequence" | est="7:32.6-7:45.0 (12 s)"]]
**NARRATION:** One more thing about migration.
There's no faithful one-click converter between the two.
[[+ step=4 | text="Model, reports, reconciliation, one audience at a time" | motion="chevrons tick in order"]]
Plan a rebuild: model first, then reports, then reconciliation, and move one audience at a time,
[[KT kinetic | id=X14 | text="One number. One version." | sfx=tick | motion="words punch in; blue underline sweep" | est="7:45.0-7:49.2 (4 s)"]]
so nobody ever sees two versions of the same number.

---

## 7. Three synthetic scenarios

[[CW chapter_wipe | id=S38 | text="Chapter 7 - Three synthetic scenarios" | chapter=7 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="7:49.2-7:49.8 (1 s)"]]

[[PH photo | id=S39 | text="Housing association (synthetic): standardise on Microsoft Power BI" | tag="Synthetic example" | photo="Full-bleed: modern housing estate exterior, no signage" | kw="housing estate exterior; residential apartments modern" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns pan; scenario card builds" | est="7:49.8-8:12.9 (23 s)"]]

**NARRATION:** A synthetic housing association runs a caff-em system for repairs and Maximo for plant.
[[+ step=2 | text="Microsoft 365 everywhere; Dynamics for finance" | motion="chip pops"]]
Everyone uses Microsoft three six five, and finance runs Microsoft Dynamics three six five.
[[+ step=3 | text="One model from a nightly warehouse" | motion="model icon pops"]]
It standardises on Power B I, builds one model from a nightly warehouse,
[[+ step=4 | text="11 Cognos reports rebuilt; Cognos off" | motion="counter 11 ticks; Cognos chip switches off"]]
rebuilds eleven surviving Cognos reports, and switches Cognos off after two months in parallel.

[[T03 pip | id=S40 | text="Airport (synthetic): keep Cognos for distribution" | pip=Mei | main="Scenario card: several hundred burst PDFs a month to committees and insurers; strong Cognos team; Microsoft Power BI for executive dashboards on the same warehouse" | motion="Mei PiP slides in; envelope burst animation; second tool attaches to the warehouse" | est="8:12.9-8:29.5 (17 s)"]]

**NARRATION:** A synthetic airport sends several hundred burst P D Fs a month to contractors,
[[+ step=2 | text="Strong Cognos team" | motion="team badge"]]
committees and insurers, and has a strong Cognos team.
[[+ step=3 | text="Power BI for executives, same warehouse" | motion="yellow tool attaches"]]
It keeps Cognos for distribution, allows Power B I for executive dashboards on the same warehouse,
[[KT kinetic | id=X13 | text="One metric dictionary, enforced." | sfx=tick | motion="words punch in; blue underline sweep" | est="8:29.5-8:31.5 (2 s)"]]
and enforces one metric dictionary.

[[PH photo | id=S41 | text="Pharmaceutical site (synthetic): validation decides" | tag="Synthetic example" | photo="Full-bleed: clean laboratory corridor, no people, no logos" | kw="clean laboratory corridor; pharmaceutical lab empty" | src="Pexels, Pixabay or Unsplash" | motion="slow dolly; scenario card builds" | est="8:31.5-8:48.5 (17 s)"]]

**NARRATION:** A synthetic pharmaceutical site needs maintenance compliance evidence that auditors trust.
[[+ step=2 | text="Controlled paginated outputs, validated" | motion="validation stamp lands"]]
Its compliance reports become controlled paginated outputs, validated once and archived on every run.
[[+ step=3 | text="Analysis in Power BI on a validated warehouse" | motion="yellow chart icon pops"]]
Analysis moves to Power B I on a validated warehouse.
Here validation decides, not visuals.

---

## 8. Decision checklist

[[CW chapter_wipe | id=S42 | text="Chapter 8 - Decision checklist" | chapter=8 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="8:48.5-8:49.1 (1 s)"]]

[[T02 presenter | id=S43 | text="The checklist to sign" | slot=[MEI ON SCREEN] | layout=full frame | staging="Mei at the table, tablet raised, presenting the list" | motion="gentle push-in" | est="8:49.1-8:52.8 (4 s)"]]

**MEI:** Here's the checklist we'd want signed before choosing.

[[T13 checklist | id=S44 | text="Before choosing" | items="Metric dictionary, owned and signed off; Replica or warehouse; Security for personal data and contractor rates" | motion="items tick in as spoken; progress ring fills" | sfx=tick | est="8:52.8-9:10.2 (17 s)"]]

**NARRATION:** A metric dictionary, owned and signed off.
A star schema for E A M data.
[[+ step=2 | text="Replica or warehouse" | motion="item 2 ticks"]]
A replica or warehouse, so production stays quiet.
The interactive versus P D F split, counted.
[[+ step=3 | text="Security for personal data and rates" | motion="item 3 ticks"]]
Security designed for personal data, contractor rates and sensitive locations.
[[T08 metric | id=X18 | text="Licences confirmed over 5 years" | motion="counter ticks 1 to 5 years along a mini bar; document icon pops" | sfx=tick | est="9:10.2-9:13.1 (3 s)"]]
Licences confirmed in writing over five years.
[[PH photo | id=X10 | text="Proof of concept: your data, your hardest definition" | photo="Full-bleed: laptop on a desk with an out-of-focus chart, notebook beside it" | kw="laptop chart blurred desk; data analysis laptop" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 106%; caption slides in" | est="9:13.1-9:20.1 (7 s)"]]
A proof of concept on your own data, with your hardest definition.
Reconciliation at the lowest grain.
[[T14 timeline | id=X11 | text="Two platforms in parallel? An end date." | motion="two parallel lines draw (blue and yellow); the blue line stops at an end-date marker that pops with a tick" | est="9:20.1-9:24.2 (4 s)"]]
And if two platforms run in parallel, an end date.

[[T15 challenger | id=S45 | text="And if we really can't decide?" | who=[FRENCH CHALLENGER] | voice="Gemini Puck (provisional)" | motion="challenger avatar chip slides in with speech bubble; kinetic question text; music dips" | est="9:24.2-9:27.1 (3 s)"]]

**[FRENCH CHALLENGER]:** And if we really can't decide?

[[T02 presenter | id=S46 | text="Warehouse and dictionary first" | slot=[MEI ON SCREEN] | layout=full frame | motion="gentle push-in; two keyword chips build" | est="9:27.1-9:35.0 (8 s)"]]

**MEI:** Build the warehouse and the dictionary first.
Both tools can sit on top, and the decision becomes reversible.
[[KT kinetic | id=X12 | text="The part that lasts." | sfx=tick | motion="words punch in; blue underline sweep" | est="9:35.0-9:37.0 (2 s)"]]
That's the part that lasts.

---

## 9. Close and end card

[[CW chapter_wipe | id=S47 | text="Close" | chapter=9 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="9:37.0-9:37.6 (1 s)"]]

[[T13 checklist | id=S48 | text="Three takeaways" | items="Decide on data, people and distribution; Model once, on a warehouse; Reconcile at the lowest grain" | motion="takeaways tick in on the spoken words; progress ring fills" | sfx=tick | hold=1.5 | est="9:37.6-9:59.8 (22 s)"]]

**NARRATION:** Decide on data, people and distribution, not demos.
Model once, on a warehouse.
Reconcile at the lowest grain.
[[+ step=2 | text="Full article: every DAX and Cognos example" | motion="article card slides up"]]
The full article, with every dax and Cognos example, is on the Sky Tecks website.
[[+ step=3 | text="Next: Migrating BIRT reports" | motion="next chip slides in"]]
Next in the track: migrating Burt reports to Power B I and sequel server reporting services.

[[EC end_card | id=S49 | text="Flavio Negri, Director and Chief Architect, SCAITECHS LTD" | contact="info@scaitechs.com; UK landline (house end card)" | pointers="BIRT vs Cognos in Maximo; Next: Migrating BIRT Reports to Microsoft Power BI and SQL Server Reporting Services" | disclaimer="Indicative information only. Examples are synthetic. Validate with vendor documentation and your own testing. SCAITECHS LTD accepts no responsibility for errors, calculations, information or advice. IBM Maximo, Maximo Application Suite and IBM Cognos Analytics are IBM products; Eclipse BIRT is an Eclipse Foundation project; Microsoft Power BI and SQL Server Reporting Services are Microsoft products; SCAITECHS LTD is independent of these vendors." | ai_notice="Mei is an AI-generated presenter. The voice is synthetic." | motion="end card elements slide in staggered" | beats=1.5;3.0;4.5 | est="9:59.8-10:10.6 (11 s)"]]

**NARRATION:** Thanks for watching.
The presenter and voice in this video are AI-generated.
[[+ step=2]]
Examples are synthetic; always validate with the vendor's documentation and your own testing.

## Data payloads (YAML, keyed by scene id)

All code and figures are synthetic, from NT20_Cognos_vs_Power_BI_Article_v1.0 or spoken in the script. DAX, SQL and Cognos expressions are illustrative: test them in your own environment. No prices are shown anywhere.

```yaml
data:
  S10:   # T07 two platforms (left column now, right column in S11)
    columns: ["IBM Cognos Analytics", "Microsoft Power BI"]
    rows:
      - ["Authored reports, precise layout", "Desktop: models and interactive reports"]
      - ["Dashboards and stories", "Service: sharing and security"]
      - ["Packages and data modules", "Paginated reports in Report Builder"]
      - ["Mature scheduling and bursting", "Report Server on premises"]
      - ["On premises, containers or IBM cloud", "Gateway to databases inside your network"]
  S12:   # T06 licence matrix
    columns: ["Licence", "Model", "Free viewers?"]
    rows:
      - [Pro, "Per user", "No"]
      - ["Premium Per User", "Per user", "No"]
      - ["Fabric capacity", "Capacity", "On F64 or P1 and above (Microsoft guidance; confirm for your agreement)"]
  S16:   # T05 data route
    from: "EAM database: DB2, ORACLE, SQL SERVER"
    steps: ["Reporting replica", "Warehouse"]
    to: ["IBM Cognos Analytics", "Microsoft Power BI"]
    crossed: "Direct queries from both tools to production"
  N02:   # T07 import vs DirectQuery
    columns: ["Import", "DirectQuery"]
    rows:
      - ["Data", "Copied into an in-memory model", "Stays in the source"]
      - ["Freshness", "Scheduled refresh", "Every visual queries the source"]
      - ["EAM default", "Yes, from a replica or warehouse", "Only on a replica"]
  S17:   # T04 star schema (article)
    fact: {name: "Fact Work Order", grain: "one row per work order"}
    dimensions: ["Dim Asset", "Dim Location", "Dim Date", "Dim Vendor"]
    side_fact: {name: "Fact WO Status Change", grain: "one row per status change"}
  X17:   # T08
    counters:
      - {label: "Attributes on a Maximo work order", value: "100+", unit: ""}
  S18:   # T12 reporting view (article, abridged)
    caption: "Illustrative, confirm for your release"
    code: |
      -- Synthetic reporting view: one row per non-task work order
      CREATE VIEW rpt_fact_workorder AS
      SELECT wo.workorderid AS wo_key,
             wo.wonum       AS wo_number,
             wo.siteid      AS site_code,
             wo.worktype    AS work_type,
             wo.status      AS status,
             wo.targcompdate AS target_completion,
             wo.actfinish   AS actual_finish,
             COALESCE(wo.actlabcost, 0) + COALESCE(wo.actmatcost, 0)
               + COALESCE(wo.actservcost, 0) AS actual_cost,
             CASE WHEN wo.status IN (SELECT sd.value FROM synonymdomain sd
                                     WHERE sd.domainid = 'WOSTATUS' AND sd.maxvalue IN ('COMP','CLOSE'))
                  THEN 1 ELSE 0 END AS is_complete,     -- synonyms mapped to internal values
             CASE WHEN wo.status IN (SELECT sd.value FROM synonymdomain sd
                                     WHERE sd.domainid = 'WOSTATUS' AND sd.maxvalue = 'CAN')
                  THEN 1 ELSE 0 END AS is_cancelled
      FROM   workorder wo
      WHERE  wo.istask = 0;
    highlight_order: [10, 12, 13]
  S20:   # T03 main: snapshot load (article)
    caption: "Illustrative, confirm for your release"
    code: |
      INSERT INTO rpt_fact_wo_snapshot (snapshot_date, wo_key, site_code, status, is_open)
      SELECT CURRENT DATE, f.wo_key, f.site_code, f.status, 1
      FROM   rpt_fact_workorder f
      WHERE  f.is_complete = 0 AND f.is_cancelled = 0 AND f.status NOT IN ('WAPPR');
      -- CURRENT DATE is DB2 syntax; CAST(GETDATE() AS date) on SQL SERVER; TRUNC(SYSDATE) on ORACLE
  S22:   # T09 dashboard mock-up (synthetic values from the article)
    title: "PPM compliance by region (synthetic)"
    bars:
      - {label: "East 2026-10", value: 85.9, unit: "%"}
      - {label: "West 2026-10", value: 81.1, unit: "%"}
      - {label: "East 2026-11", value: 88.1, unit: "%"}
      - {label: "West 2026-11", value: 84.9, unit: "%"}
    line: {name: "Backlog at month end", points: [1240, 870, 1190, 905]}
  S23:   # T07 definitions (article)
    columns: [Metric, "Definition (synthetic)"]
    rows:
      - ["PPM due", "Non-task PM work orders, target completion in the period, excluding cancelled"]
      - ["PPM on time", "PPM due with actual finish on or before target completion"]
      - ["PPM compliance %", "PPM on time / PPM due"]
      - ["Reactive attended in target", "First in-progress status within the priority's response target"]
      - ["Backlog", "Open, non-task, approved or later, at period end"]
  S24:   # T12 DAX (article)
    caption: "Illustrative, confirm for your release"
    code: |
      PPM Due =
      CALCULATE (
          COUNTROWS ( 'Fact Work Order' ),
          'Fact Work Order'[Work Type] = "PM",
          'Fact Work Order'[Is Task] = 0,
          'Fact Work Order'[Status] <> "CAN",
          USERELATIONSHIP ( 'Fact Work Order'[Target Date Key], 'Dim Date'[Date Key] )
      )

      PPM Compliance % =
      DIVIDE ( [PPM On Time], [PPM Due] )
    highlight_order: [7, 11]
  S25:   # T03 main: DAX RLS (article)
    caption: "Illustrative, confirm for your release"
    code: |
      -- Role "Contractor" filter on Dim Vendor (synthetic mapping table)
      'Dim Vendor'[Vendor Key]
          IN CALCULATETABLE (
              VALUES ( 'Security Vendor Map'[Vendor Key] ),
              'Security Vendor Map'[User Principal] = USERPRINCIPALNAME ()
          )
    highlight_order: [5]
  S26:   # T12 Cognos expressions (article)
    caption: "Illustrative, confirm for your release"
    code: |
      PPM Due:
        if ( [Work Type] = 'PM' and [Is Task] = 0 and [Status] <> 'CAN' ) then (1) else (0)

      PPM On Time:
        if ( [PPM Due] = 1 and [Actual Finish] is not null
             and [Actual Finish] <= [Target Completion] ) then (1) else (0)

      PPM Compliance %:
        total ( [PPM On Time] ) / nullif ( total ( [PPM Due] ), 0 )
    highlight_order: [9]
  S29:   # T06 reconciliation (article)
    columns: [Region, Month, "PPM due", "On time", Compliance, "Backlog at end"]
    rows:
      - [East, "2026-10", 410, 352, "85.9%", "1,240"]
      - [West, "2026-10", 296, 240, "81.1%", 870]
      - [East, "2026-11", 388, 342, "88.1%", "1,190"]
      - [West, "2026-11", 305, 259, "84.9%", 905]
  S31:   # T08
    counters:
      - {label: "PDFs a month (synthetic)", value: "200", unit: ""}
  N03:   # T07 PDFs
    columns: ["IBM Cognos Analytics", "Microsoft Power BI"]
    rows:
      - ["Scheduled, burst, paginated output: core feature", "Interactive in Desktop; paginated in Report Builder"]
      - ["Subscriptions", "Subscriptions; some features depend on capacity"]
  S32:   # T09 donut (threshold only, no estate figure invented)
    title: "Share of the estate that is PDF to a list"
    threshold: 0.333
    fill_to_threshold: true
    label: "More than a third? Weigh it heavily."
  S34:   # T07 five-year cost lines (article, no prices)
    columns: ["Cost line", "IBM Cognos Analytics", "Microsoft Power BI"]
    rows:
      - ["Authors", "Per role or capacity (check IBM agreement)", "Pro or PPU per author"]
      - ["Viewers", "Per role or capacity", "Pro or PPU per viewer, or capacity (F64+ for free viewers)"]
      - ["Hosting", "Servers or containers, content store, or IBM cloud", "Service; capacity if used; Report Server on premises"]
      - ["Gateway", "Data server connections", "On-premises data gateway"]
      - ["Skills", "Specialist rates", "Broad market"]
      - ["Existing entitlement", "May be in IBM agreements (verify)", "Often in Microsoft 365 E5 (Pro included)"]
  X19:   # T08
    counters:
      - {label: "Frontline viewers without Pro", value: "400", unit: ""}
  X18:   # T08
    counters:
      - {label: "Licences confirmed in writing over", value: "5", unit: "years"}
```

## Short (2 to 3 min) and reel (40 to 60 s) cut plans from this scene plan

- **Short** (follow NT20_ShortReel_v1 narration), presenter Mei: S01 hook / S05 Mei split with lower third / S06 five question cards / S16 replica route / S17 star schema / S24 DAX window (pip=Mei) / S26 Cognos expressions / S29 reconciliation grid / S31 200 PDFs counter / S35 two surprises / S48 takeaways / end card.
- **Reel** (9:16, Mei on screen most of the time): hook "Cognos or Microsoft Power BI?" / KT "Not about charts." / X19 counter 400 viewers without Pro / S29 grid zoom "reconcile at the lowest grain" / call to the full video.

## Self-check against Visual Standard v3 (generated by j09_validate.py)

| # | Rule (Visual Standard v3, long format) | Required | This file | Result |
|---|---|---|---|---|
| 1 | Narration identical to source (turns, order, words) | 0 differences | 42/42 turns, 0 differences | PASS |
| 2 | Speaker labels use presenter / [FRENCH or SPANISH CHALLENGER] | 0 | 0 legacy labels | PASS |
| 3 | Runtime (long 10 to 14.5 min) | 10:00 to 14:30 | 10:10.6 | PASS |
| 4 | Max seconds with no visual change | <= 12 s | 9.8 s (at 1:53.0) | PASS |
| 5 | Max static seconds in first 30 s | <= 4 s | 2.5 s | PASS |
| 6 | Hook: first visual + spoken line within 5 s | T01 at 0 s, speech < 5 s | T01 at 0.0 s; speech at 0.0 s | PASS |
| 7 | Title slide within 5 to 8 s of start, max 4 s | start <= 8 s, <= 4 s | 0:01.6 2.1 s | PASS |
| 8 | Animated diagrams that build (T04, T05, T10) | >= 4 | 4 | PASS |
| 9 | Animated charts or counters (T08, T09) | >= 3 | 6 | PASS |
| 10 | Photos or B-roll (licence-safe) | >= 6 | 11 | PASS |
| 11 | Code / SQL highlight panels (T12) | >= 2 | 3 | PASS |
| 12 | Comparison tables or matrices (T06, T07) | >= 2 | 7 | PASS |
| 13 | Timeline or process animations (T14) | >= 1 | 2 | PASS |
| 14 | Kinetic typography key points (KT) | >= 6 | 6 | PASS |
| 15 | Picture-in-picture presenter moments | >= 3 | 6 | PASS |
| 16 | Challenger question cards (T15) | >= 2 | 6 | PASS |
| 17 | Distinct layout templates (T01-T15) | >= 8 | 14 (T01, T02, T03, T04, T05, T06, T07, T08, T09, T11, T12, T13, T14, T15) | PASS |
| 18 | Same template twice in a row (chapter wipes ignored) | 0 | 0 | PASS |
| 19 | Largest template share of runtime | < 25% | T07 13.4% | PASS |
| 20 | Visual changes per minute (worst minute) | >= 6 | 10 (average 15) | PASS |
| 21 | Max gap between pattern interrupts | <= 75 s | 43 s | PASS |
| 22 | Every scene on screen at least 1.5 s (no zero-length scenes) | 0 | 0 short | PASS |
| 23 | Kinetic typography scenes max 6 s | 0 | 0 over | PASS |
| 24 | Kinetic typography max 6 words on screen | 0 | 0 over | PASS |
| 25 | Full-bleed photo / B-roll per chapter (close excluded) | every content chapter | 8/8 chapters | PASS |
| 26 | Lint: product names in full, DB names in capitals | clean | clean | PASS |
| 27 | Lint: no retired names or unapproved challenger names | none | none | PASS |

Overall: **PASS** (27/27 rules). Estimated runtime 10:10.6 (145 words a minute plus reading holds; the factory's word timestamps replace these estimates). Scenes: 71. Template share of runtime: T07 13.5%, T03 13.2%, PH 12.8%, T13 9.4%, T12 8.3%, T02 7.4%, T08 5.7%, T05 5.1%, T06 4.4%, T04 4.1%, T14 3.3%, KT 2.9%, T15 2.8%, T09 2.2%, EC 1.8%, T11 1.5%, CW 0.9%, T01 0.4%, TS 0.3%.

### Notes on this file
- **Spoken self-introduction:** resolved in v3.1: Mei says "I'm Mei, the Academy's AI presenter for data, analytics and reporting." (script and scene plan changed together; narration identical).
- **Source and fact reference:** J07 notes that the reviewed render was v1.1 but no v1.1 script exists in Drive; v1.0 is used. The corrected-articles folder has no English v1.1 for NT20 (only a French v1.1), so the English v1.0 article is the fact reference.
- **Episode and topic numbers:** resolved in v3.1: removed from the spoken lines; nothing on screen shows an episode or topic number.
- **Licensing statements** (free viewers on F64 or P1 and above; Cognos Analytics 12 own licence from Maximo Manage 9.0) carry "confirm for your agreement" stamps, as the source does. No prices are shown.
- **Derived scenes:** 0. S32 shows only the one-third threshold the narration names; no estate share is invented.

### Changes in v3.1 (peer review P4, 2026-12-21)
- Mei's self-introduction and the topic-number line changed with script v1.1
- Microsoft Dynamics 365 named in full
- S18 reporting view maps status synonyms through SYNONYMDOMAIN (matches the narration's own warning); S24 DAX uses = (Power BI Desktop measure syntax)
- End-card disclaimer gains the vendor line
- Code windows S18, S20, S24, S25, S26 labelled "Illustrative, confirm for your release"
- Re-validated with j09_validate.py, presenter Mei: 27/27 PASS, estimated runtime 10:10.6.
