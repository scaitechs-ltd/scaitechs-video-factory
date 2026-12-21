---
clearance: public
title: NT21 scene-cue script v3.1 (Visual Standard v3, presenter Mei)
source: NT21_Migrating_BIRT_to_Power_BI_and_SSRS_Script_v1.1.md (Drive 1sE29MSmibip39RRqpVRUbXZyhkULVImH), script v1.1 from peer review P4 on 2026-12-21; narration identical to it word for word
fact_reference: NT21_Migrating_BIRT_to_Power_BI_and_SSRS_Article_v1.1.md (Drive 13ItWxuIQ_q5mKgPMnnOxcpoxlf4SGFcC, folder 1MJpNQhyRrmR1da2oG3XFPI7BXL-o7g2F): mapping tables, SQL, expressions, synthetic inventory
standard: SCAITECHS Video Visual Standard v3.0 (Google Doc 1BIXWjKjfh6n6vQV9igEocVCNI_J-6vxtkxPTyZ2a8DI)
job: Job Queue D3 (day run 21 Dec 2026), Cues_Mei_v1
author: Flavio Negri
version: v3.1
supersedes: NT21_SceneCues_v3.0.md (Cues_Mei_v1)
peer_review: PeerReview_Mei_v1 (three independent reviews: facts, house style and confidentiality, video quality)
review: "v3.1 after peer review P4 (2026-12-21): narration follows NT21_Migrating_BIRT_to_Power_BI_and_SSRS_Script_v1.1.md word for word (presenter Mei, no episode or topic numbers spoken); code windows labelled Illustrative, confirm for your release; re-validated with j09_validate.py presenter Mei, 27/27. v3.0 history: hand-authored data-visual pass over the J09 pre-pass."
---

# Migrating BIRT Reports to Power BI and SQL Server Reporting Services

**Episode file:** NT21. **Source format:** v2 (NARRATION / MEI / CHALLENGER lines with ON SCREEN briefs). **Series on screen:** Reporting and Analytics (no episode or topic numbers on screen).
**Presenter:** Mei, the Academy's AI presenter for data, analytics and reporting (AI-generated, labelled as AI on screen). Lower third on her first appearance: line 1 "Mei, AI presenter, SCAITECHS Academy", line 2 "DATA, ANALYTICS AND REPORTING", plus the AI-presenter label. **Voice:** Mei, Gemini Aoede (Gemini Flash TTS, free tier), as in the NT21 short and reel file; her on-camera lines and the NARRATION voice-over are the same voice. Any "Voice: Antonia" or "[ADA ON SCREEN]" line in the source header is history only.
**Challengers:** [FRENCH CHALLENGER] (young French man, provisional voice Gemini Puck) and [SPANISH CHALLENGER] (young Spanish woman, provisional voice Gemini Leda). Names not approved: placeholders only. First challenger in this file: [FRENCH CHALLENGER]; the two then alternate.
**Accent colour:** Microsoft Power BI dark yellow #C99A06 (light #E6BE3A) as the accent; BIRT and Maximo items in IBM blue #1F5FBF; SQL SERVER and neutral items in slate #8A99AD. Neutrals: deep navy #0B1726, off-white #F5F7FA, mid grey #6B7785. Technology tokens where items are compared: DB2 = IBM blue #1F5FBF, ORACLE = #C62828, SQL SERVER and items with no area colour = slate #8A99AD, Microsoft Power BI = #C99A06, MRI Evolution = #1B5E3A. Fonts Inter / JetBrains Mono (code min 28 px). Icons Lucide, 2 px line.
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

[[T01 hook_burst | id=S01 | text="Rebuild, don't convert." | broll="Full-bleed B-roll: archive shelves of document boxes, slow dolly, no labels readable" | kw="archive shelves boxes; document archive aisle" | src="Pexels or Pixabay video" | motion="B-roll dolly from frame 1; words punch in; a BIRT file icon morphs into an RDL file icon at 2.4 s" | beats=0.8;1.6;2.4;3.2;4.0 | sfx=whoosh | est="0:00.0-0:01.6 (2 s)"]]

**NARRATION:** Reporting and analytics.
[[TS title_slide | id=S02 | text="Migrating BIRT Reports to Microsoft Power BI and SQL Server Reporting Services" | series="Reporting and Analytics" | brief="House-style title slide, Power BI dark yellow accent; series banner Reporting and Analytics (no topic number on screen); SCAITECHS logo" | motion="house-style title slide; elements slide in staggered 0.1 s" | beats=1.2;2.4 | est="0:01.6-0:03.3 (2 s)"]]
Migrating Burt reports to
[[KT kinetic | id=S03 | text="Rebuilt in Microsoft reporting" | motion="words punch in; yellow underline sweep" | beats=1.0 | est="0:03.3-0:06.6 (3 s)"]]
Power B I and sequel server reporting services.

---

## 1. Why move, and what not to move

[[CW chapter_wipe | id=S04 | text="Chapter 1 - Why move, and what not to move" | chapter=1 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="0:06.6-0:07.2 (1 s)"]]

[[T02 presenter | id=S05 | text="Mei, AI presenter" | slot=[MEI ON SCREEN] | layout=split, Mei left, head fully in frame | staging="Mei standing close to her desk, tablet in hand; camera zooms from full body to close-up" | lower_third="Line 1: Mei, AI presenter, SCAITECHS Academy; line 2: DATA, ANALYTICS AND REPORTING; AI-presenter label (4 s)" | photo="Right half: five reason icons build in a column as spoken" | src="own render" | motion="lower third slides in at 0.5 s; reason icons pop one by one" | beats=1.5;3.0;4.5;6.0;7.5;9.0;10.5;12.0;13.5;15.0;16.5;18.0;19.5;21.0;22.5;24.0;25.5;27.0;28.5;30.0 | est="0:07.2-0:24.6 (17 s)"]]

**MEI:** I'm Mei, the Academy's AI presenter for data, analytics and reporting.
[[+ step=2 | text="BIRT reports work" | motion="BIRT icon pops"]]
Burt reports inside Maximo work.
[[+ step=3 | text="So why move?" | motion="question mark"]]
So why move them?
[[+ step=4 | text="Microsoft corporate standard" | motion="reason 1 icon"]]
Usually for five reasons: a Microsoft corporate standard,
[[+ step=5 | text="New or changing source systems" | motion="reason 2 icon"]]
new or changing source systems,
[[+ step=6 | text="Scarce BIRT skills; load on the live database" | motion="reasons 3 and 4"]]
scarce Burt skills, load on the live database,
[[PH photo | id=X01 | text="Retesting everything at every upgrade" | photo="Full-bleed: tester at a desk with printed report pages spread out, face not shown" | kw="reviewing printed reports desk; paperwork review hands" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 107%; caption slides in; reason 5 icon pops" | est="0:24.6-0:28.3 (4 s)"]]
and the cost of retesting everything at every upgrade.

[[T04 architecture | id=S06 | text="Move what benefits" | brief="Five reason icons; then one icon stays highlighted: Operational documents. A work pack thumbnail with barcode and signature box stays in BIRT" | motion="icons dim except Operational documents, which glows; work pack thumbnail slides in" | beats=1.5;3.0;4.5;6.0;7.5;9.0;10.5;12.0;13.5;15.0;16.5;18.0;19.5;21.0;22.5;24.0;25.5;27.0;28.5;30.0 | hold=1.5 | est="0:28.3-0:47.2 (19 s)"]]

**NARRATION:** But there are good reasons not to move some
[[+ step=2 | motion="Operational documents icon glows"]]
reports.
A work pack printed from the user's current list, with barcodes
[[+ step=3 | text="Barcodes and signatures: hard to beat in BIRT" | motion="work pack thumbnail slides in"]]
and signatures, is very hard to beat in Burt.
[[+ step=4 | text="Move what benefits; leave the rest" | motion="other icons get arrows to Microsoft targets"]]
A good migration moves what benefits, and leaves the rest alone.

[[T15 challenger | id=S07 | text="Isn't there a converter? BIRT file in, Microsoft report out?" | who=[FRENCH CHALLENGER] | voice="Gemini Puck (provisional)" | motion="challenger avatar chip slides in with speech bubble; kinetic question text; music dips" | est="0:47.2-0:51.7 (5 s)"]]

**[FRENCH CHALLENGER]:** Isn't there a converter?
Burt file in, Microsoft report out?

[[T02 presenter | id=S08 | text="No faithful converter" | slot=[MEI ON SCREEN] | layout=full frame | motion="gentle push-in; keyword chips build" | est="0:51.7-1:06.2 (14 s)"]]

**MEI:** Not one that converts Maximo report designs with fidelity, as far as we know.
[[+ step=2 | text="Rebuild, guided by the original" | motion="chip 1"]]
Plan a rebuild guided by the original.
[[+ step=3 | text="A conversion keeps every old problem" | motion="chip 2 in red"]]
And that's good news, because a straight conversion would keep every old problem.

---

## 2. Four Microsoft targets

[[CW chapter_wipe | id=S09 | text="Chapter 2 - Four Microsoft targets" | chapter=2 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="1:06.2-1:06.8 (1 s)"]]

[[T06 matrix | id=S10 | text="Four Microsoft targets" | brief="Target / what it is / best for (YAML S10)" | motion="grid builds row by row as each target is named; Best-for column highlights yellow" | hold=1.5 | est="1:06.8-1:26.5 (20 s)"]]

**NARRATION:** There are four destinations.
Microsoft Power B I interactive reports, for dashboards and trends.
[[+ step=2 | text="Paginated in the Power BI service" | motion="row 2 builds"]]
Paginated reports in the Power B I service, for pixel-precise documents.
Sequel server reporting services on premises.
[[+ step=3 | text="Power BI Report Server: both kinds, on premises" | motion="rows 3 and 4 build"]]
And Power B I Report Server, which hosts both kinds on premises.

[[T14 timeline | id=S11 | text="Plan around the consolidation" | brief="Source line: Microsoft Learn, Reporting Services consolidation FAQ" | motion="line draws (linear); milestones pop as named: SSRS 2022 last version; support to 11 January 2033; SQL Server 2025: Power BI Report Server is the on-premises reporting product" | beats=1.5;3.0 | est="1:26.5-1:49.6 (23 s)"]]

**NARRATION:** Now the part you must plan around.
Microsoft says S S R S twenty twenty-two is the last version,
[[+ step=2 | text="Support to 11 January 2033" | motion="milestone 2 pops"]]
supported until the eleventh of January twenty thirty-three.
[[+ step=3 | text="SQL Server 2025: Power BI Report Server" | motion="milestone 3 pops"]]
From sequel server twenty twenty-five, Power B I Report Server becomes the default on-premises reporting product,
[[+ step=4 | text="Existing RDL: stated fully compatible" | motion="RDL badge pops on milestone 3"]]
and existing R D L reports are stated to be fully compatible.

[[PH photo | id=S12 | text="Write reports as RDL" | photo="Full-bleed: on-premises server room with a single rack lit, no logos" | kw="server rack lit; small server room" | src="Pexels, Pixabay or Unsplash" | motion="slow push-in; caption builds: RDL runs on both servers and in the Power BI service" | est="1:49.6-2:11.5 (22 s)"]]

**NARRATION:** So the practical rule is simple.
Write your reports as R D L, which runs on both servers and,
[[+ step=2 | text="Runs on both servers; service with limits" | motion="caption line 2"]]
with some limits, in the Power B I service.
[[+ step=3 | text="New on-premises server: Power BI Report Server" | motion="caption line 3"]]
And if you need a new on-premises server, plan for Power B I Report Server rather than a new S
[[+ step=4 | motion="caption settles; server icon highlights"]]
S R S estate.

[[T15 challenger | id=S13 | text="What limits in the Power BI service?" | who=[SPANISH CHALLENGER] | voice="Gemini Leda (provisional)" | motion="challenger avatar chip slides in with speech bubble; kinetic question text; music dips" | est="2:11.5-2:15.2 (4 s)"]]

**[SPANISH CHALLENGER]:** What limits in the Power B I service?

[[T13 checklist | id=S14 | text="Not yet supported in the Power BI service" | items="Shared data sources (.rds); Shared datasets (.rsd); Linked reports; Custom fonts; Custom assemblies" | motion="items appear one by one with an amber not-yet badge; Custom fonts pulses" | hold=1.5 | est="2:15.2-2:34.1 (19 s)"]]

**NARRATION:** Microsoft lists shared data sources, shared datasets, linked reports, custom fonts and custom assemblies as not yet supported.
[[+ step=2 | text="Barcode fonts!" | motion="Custom fonts pulses"]]
Custom fonts matter more than you'd think, because many Burt reports print barcodes with a font.
[[+ step=3 | text="Check the current list" | motion="refresh icon pops"]]
Check the current list when you plan.

[[T07 comparison | id=N01 | text="Paginated reports: who needs what" | brief="Licence rows (YAML N01), per Microsoft guidance; confirm for your agreement" | motion="rows reveal as spoken; free-viewer row gets an amber confirm stamp" | est="2:34.1-2:50.2 (16 s)"]]
**NARRATION:** Licensing matters too.
Microsoft's guidance says you can create paginated reports without a paid licence,
[[+ step=5 | text="Shared workspaces: Pro or PPU" | motion="row 2 reveals"]]
but publishing to shared workspaces needs Pro or Premium Per User,
[[+ step=6 | text="Free viewers: F64 or P1 and above" | motion="row 3 reveals with an amber confirm stamp"]]
and free viewers need F sixty-four or P one capacity
and above.
[[T11 pitfall | id=S15 | text="Promising a date before licences are confirmed" | fix="Fix: confirm for your own agreement first" | motion="warning icon shakes once; calendar card flips to yellow Fix" | est="2:50.2-2:55.2 (5 s)"]]
Confirm it for your own agreement before you promise anyone a date.

---

## 3. What you lose: the where clause and security

[[CW chapter_wipe | id=S16 | text="Chapter 3 - What you lose: the where clause and security" | chapter=3 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="2:55.2-2:55.8 (1 s)"]]

[[T04 architecture | id=S17 | text="The biggest loss: the where parameter" | brief="Maximo list with a query applied; arrow labelled params[where] into a BIRT report; the same arrow broken in front of an RDL report" | motion="list draws; arrow flows into BIRT; second arrow breaks with a short crack in front of RDL" | hold=1.5 | est="2:55.8-3:08.9 (13 s)"]]

**NARRATION:** The biggest functional loss is the where parameter.
In Maximo, a Burt list report inherits the user's current query.
[[+ step=2 | text="A Microsoft report knows nothing of the list" | motion="arrow breaks"]]
A Microsoft report knows nothing about that list.

[[T13 checklist | id=N02 | text="How does the selection arrive?" | items="Parameters: site, status, dates, crew; IDs in a web address: print what I see; Or keep it in BIRT" | motion="three options appear one by one as spoken" | est="3:08.9-3:22.9 (14 s)"]]
**NARRATION:** So for each report, decide how the selection arrives.
[[+ step=3 | text="Parameters: site, status, dates, crew" | motion="option 1 ticks"]]
Parameters for the common filters: site, status, dates, crew.
[[+ step=4 | text="IDs passed in a web address" | motion="option 2 ticks"]]
A list of identifiers passed in a web address, for "print what I'm looking at".
[[KT kinetic | id=X20 | text="Or keep it in BIRT." | sfx=tick | motion="words punch in; blue underline sweep" | hold=1.5 | est="3:22.9-3:26.9 (4 s)"]]
Or keep the report in Burt.

[[T11 pitfall | id=S18 | text="Service account = every site, every user" | fix="Fix: row-level security, or a user-to-site mapping table" | motion="warning icon shakes once; red card; flips to Fix in S19" | est="3:26.9-3:36.0 (9 s)"]]

**NARRATION:** The second loss is quieter, and more dangerous.
[[+ step=2 | text="BIRT: inherits site restrictions" | motion="blue shield appears on the BIRT side"]]
Burt data sets in standard patterns inherit site restrictions from the Maximo session.
[[PH photo | id=X02 | text="An RDL report connects with a service account" | photo="Full-bleed: ring of many keys on a desk, shallow focus" | kw="bunch of keys desk; keyring close up" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 107%; caption slides in" | est="3:36.0-3:40.6 (5 s)"]]
An R D L report usually connects with a service account.
[[T07 comparison | id=X03 | text="Who sees which site?" | left="BIRT: inherits the user's site restrictions" | right="RDL with a service account: every site" | motion="columns slide in; right column fills with every site chip in red" | est="3:40.6-3:44.3 (4 s)"]]
Unless you design otherwise, every user sees every site.

[[T12 code | id=S19 | text="User-to-site mapping in every dataset" | lang=SQL | motion="SQL types in; JOIN to security_user_site highlights; @UserLogin highlights with note mapped to =User!UserID" | illustrative=true | hold=1.5 | label="Illustrative, confirm for your release" | est="3:44.3-4:03.1 (19 s)"]]

**NARRATION:** Fix it with row-level security in a Power B I semantic model,
[[+ step=2 | text="Or a user-to-site mapping table" | motion="JOIN line highlights"]]
or with a user-to-site mapping table joined in every dataset,
or, at the simplest, with separate folders per audience.
[[+ step=3 | text="Test as each role, not as an administrator" | motion="role chips: planner, contractor, admin crossed"]]
Then test it as each role, not as an administrator.

[[T15 challenger | id=S20 | text="And personal data? Work orders are full of names and phone numbers." | who=[FRENCH CHALLENGER] | voice="Gemini Puck (provisional)" | motion="challenger avatar chip slides in with speech bubble; kinetic question text; music dips" | est="4:03.1-4:08.5 (5 s)"]]

**[FRENCH CHALLENGER]:** And personal data?
Work orders are full of names and phone numbers.

[[T03 pip | id=S21 | text="Every subscription distributes data" | pip=Mei | main="Column picker: work order columns listed; name, phone and address columns strike through unless the report needs them" | motion="Mei PiP slides in; columns strike through one by one" | est="4:08.5-4:17.6 (9 s)"]]

**NARRATION:** Then every subscription is a data distribution decision.
[[+ step=2 | text="Only the columns a report needs" | motion="remaining columns tick"]]
Decide which columns a report really needs, and leave the rest in Maximo.

---

## 4. Inventory and classify

[[CW chapter_wipe | id=S22 | text="Chapter 4 - Inventory and classify" | chapter=4 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="4:17.6-4:18.2 (1 s)"]]

[[T12 code | id=S23 | text="Never migrate a report nobody runs" | lang=SQL | motion="register query types, then the usage query on REPORTUSAGELOG; runs, distinct users and last run highlight; note: column names vary by release, check first" | illustrative=true | hold=1.5 | label="Illustrative, confirm for your release" | est="4:18.2-4:28.8 (11 s)"]]

**NARRATION:** Never migrate a report nobody runs.
[[+ step=2 | text="Register, plus the usage log" | motion="second query types"]]
Maximo keeps a register of reports and, where logging is on, a report usage log.
[[T08 metric | id=X18 | text="12 months of runs, users, last run" | motion="counter ticks 0 to 12 months; three mini tiles: runs, distinct users, last run" | sfx=tick | est="4:28.8-4:33.8 (5 s)"]]
Count runs, distinct users and the last run date over twelve months,
[[T04 architecture | id=X19 | text="Register minus usage = never run" | brief="Two sets: report register and usage log; the register-only part lights red and is labelled no runs at all" | motion="two circles draw; overlap shades; register-only part lights red" | hold=1.5 | est="4:33.8-4:40.6 (7 s)"]]
and join to the register to find reports with no runs at all.

[[T09 chart | id=S24 | text="A few reports carry almost every run" | motion="horizontal bars grow per report (synthetic): 18,400 down to 0; top bar yellow; the zero bar flashes Retire" | illustrative=true | hold=1.5 | est="4:40.6-4:49.2 (9 s)"]]

**NARRATION:** In most estates we see, a small fraction of reports accounts for most of the runs.
[[KT kinetic | id=X15 | text="Owner, purpose, audience: by hand." | sfx=tick | motion="words punch in; yellow underline sweep" | est="4:49.2-4:54.5 (5 s)"]]
Add an owner, a purpose and an audience to each one by hand.

[[T06 matrix | id=S25 | text="Classify, then pick the target" | brief="Class / signals / target (YAML S25)" | motion="grid builds row by row as each class is named; Target column highlights yellow" | est="4:54.5-5:00.7 (6 s)"]]

**NARRATION:** Then classify.
Operational documents stay in Burt, or become paginated reports with web-address parameters.
[[PH photo | id=X04 | text="Lists and packs: paginated reports" | photo="Full-bleed: printed multi-page report packs fanned on a desk, nothing readable" | kw="printed reports fanned; documents desk" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns pan; caption slides in" | est="5:00.7-5:04.0 (3 s)"]]
Formatted lists and distribution packs become paginated reports.
[[T07 comparison | id=X05 | text="Analytical vs extract" | left="Analytical: Microsoft Power BI interactive on a semantic model" | right="Extract: often retire" | motion="columns slide in; right cell shows the quote I just export it to Excel, then a Retire stamp" | est="5:04.0-5:16.5 (12 s)"]]
Analytical reports become Power B I interactive reports on a semantic model.
[[+ step=4 | text="I just export it to Excel" | motion="quote chip, then Retire stamp"]]
Extracts often turn out to be "I just export it to Excel", and many of those can retire.

[[T15 challenger | id=S26 | text="Who decides the classification?" | who=[SPANISH CHALLENGER] | voice="Gemini Leda (provisional)" | motion="challenger avatar chip slides in with speech bubble; kinetic question text; music dips" | est="5:16.5-5:18.5 (2 s)"]]

**[SPANISH CHALLENGER]:** Who decides the classification?

[[T02 presenter | id=S27 | text="The owner decides, with you" | slot=[MEI ON SCREEN] | layout=full frame | motion="gentle push-in; keyword types under Mei" | est="5:18.5-5:27.6 (9 s)"]]

**MEI:** The report owner, with you.
[[+ step=2 | text="Agree it before the first query" | motion="handshake icon"]]
Agree it before you write a single query, and the whole plan stops being an argument.

---

## 5. Translating data sets and expressions

[[CW chapter_wipe | id=S28 | text="Chapter 5 - Translating data sets and expressions" | chapter=5 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="5:27.6-5:28.2 (1 s)"]]

[[T12 code | id=S29 | text="From string to declared parameters" | lang=JavaScript and SQL | motion="split editor: left BIRT open script with params[where] highlighted red; right RDL dataset with @Site, @Status, @DateFrom, @DateTo highlighted yellow" | illustrative=true | label="Illustrative, confirm for your release" | est="5:28.2-5:51.8 (24 s)"]]

**NARRATION:** A Burt data set usually builds sequel as a string and glues on the where clause.
[[+ step=2 | text="RDL: declared parameters" | motion="right pane highlights"]]
In R D L, replace the string with declared parameters.
[[+ step=3 | text="Safer, and plans are reused" | motion="shield and recycle icons pop"]]
They protect against injection and let the database reuse plans.
[[+ step=4 | text="DB2 or ORACLE: positional parameters" | motion="positional variant (?) slides in under the right pane"]]
For D B two or Oracle through some providers, parameters are positional question marks, mapped in order.
[[+ step=5 | text="Test that early" | motion="tick"]]
Test that early.

[[T04 architecture | id=S30 | text="Collapse child queries into one" | brief="200 small child-query nodes collapse into one joined dataset node" | motion="200 dots swarm, then merge into one dataset node; run-time chip appears" | est="5:51.8-6:02.1 (10 s)"]]

**NARRATION:** Collapse per-row child queries into one joined dataset, then group in the table.
[[+ step=2 | text="200 queries became one" | motion="dots merge"]]
In a synthetic asset register, two hundred small queries became one,
[[T08 metric | id=X16 | text="14 minutes to under 1" | motion="before counter 14 min, after counter under 1 min ticks down; delta arrow animates; note: synthetic, on a reporting replica" | sfx=tick | illustrative=true | est="6:02.1-6:07.5 (5 s)"]]
and fourteen minutes became under one, on a reporting replica instead of production.

[[T07 comparison | id=S31 | text="Expressions, three ways" | brief="Expression table: BIRT JavaScript / RDL expression / DAX for on-time flag, day difference, name concatenation, null handling (YAML S31)" | motion="three columns slide in; rows reveal as named" | est="6:07.5-6:15.3 (8 s)"]]

**NARRATION:** Computed columns translate to R D L expressions, or to dax if the report becomes interactive.
Two traps.
[[PH photo | id=X06 | text="DateDiff counts boundaries crossed" | photo="Full-bleed: wall clock near midnight, shallow focus" | kw="wall clock midnight; clock close up" | src="Pexels, Pixabay or Unsplash" | motion="slow push-in; second hand sweeps past 12; caption slides in" | est="6:15.3-6:21.9 (7 s)"]]
Date difference in R D L counts boundaries crossed, which may not match the old function.
[[T14 timeline | id=X07 | text="Test across midnight and month ends" | motion="timeline draws 30 Sep 23:59 to 1 Oct 00:01; boundary marker pops; label: 1 boundary crossed" | illustrative=true | est="6:21.9-6:24.4 (2 s)"]]
Test across midnight and month ends.

[[T12 code | id=S32 | text="IIF evaluates both branches" | lang=RDL expression | motion="naive expression types with a red cross; the guarded expression types under it with a yellow tick" | illustrative=true | label="Illustrative, confirm for your release" | est="6:24.4-6:36.8 (12 s)"]]

**NARRATION:** And I I F evaluates both branches.
A percentage guarded by I I F can still divide by zero.
[[+ step=2 | text="Guard the denominator, or compute in SQL" | motion="guarded expression types"]]
Guard the denominator too, or calculate the ratio in sequel.

[[T13 checklist | id=S33 | text="Then the layout" | items="Page size and margins; Header and footer with data as of; Repeated column headers; PDF and Excel export tested" | motion="items tick in as spoken; a page preview updates beside the list" | sfx=tick | est="6:36.8-6:58.7 (22 s)"]]

**NARRATION:** Then the layout.
Set page size and margins first, or blank pages appear in every P D F.
[[+ step=2 | text="Parameters and data as of in the header" | motion="header updates on the preview"]]
Put the parameters used and the "data as of" time in the header.
Repeat column headers on every page.
[[+ step=3 | text="Test the Excel export separately" | motion="Excel export item ticks"]]
And test the Excel export separately, because it often needs different grouping to be usable.

[[T15 challenger | id=S34 | text="Where should the business logic live, then?" | who=[FRENCH CHALLENGER] | voice="Gemini Puck (provisional)" | motion="challenger avatar chip slides in with speech bubble; kinetic question text; music dips" | est="6:58.7-7:02.0 (3 s)"]]

**[FRENCH CHALLENGER]:** Where should the business logic live, then?

[[T03 pip | id=S35 | text="Logic lives in the data layer" | pip=Mei | main="A reporting view block absorbs four chips: status synonyms, null handling, time zones, task filters; three report icons read from it" | motion="Mei PiP slides in; chips drop into the view; report icons connect" | est="7:02.0-7:11.5 (10 s)"]]

**NARRATION:** In the data layer, not in report expressions.
[[+ step=2 | text="Synonyms, nulls, time zones, task filters" | motion="chips drop into the view"]]
Status synonyms, null handling, time zones and task filters belong in a reporting view,
[[KT kinetic | id=X14 | text="Tested once. Reused everywhere." | sfx=tick | motion="words punch in; yellow underline sweep" | est="7:11.5-7:14.4 (3 s)"]]
tested once and reused by every report.

---

## 6. Reconcile, deploy, switch off

[[CW chapter_wipe | id=S36 | text="Chapter 6 - Reconcile, deploy, switch off" | chapter=6 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="7:14.4-7:15.0 (1 s)"]]

[[T12 code | id=S37 | text="A report that opens isn't a report that's right" | lang=SQL | motion="reconciliation query types; only_in_birt and only_in_new lines highlight in turn" | illustrative=true | label="Illustrative, confirm for your release" | est="7:15.0-7:28.3 (13 s)"]]

**NARRATION:** A report that opens isn't a report that's right.
[[+ step=2 | text="Same frozen data, both exported" | motion="two output files appear"]]
Run old and new against the same frozen data, export both,
[[+ step=3 | text="Compare keys, not just totals" | motion="key-by-key diff lines draw"]]
and compare keys: work order by work order, not just totals.

[[T06 matrix | id=S38 | text="Five causes of nearly every difference" | brief="Symptom / likely cause / fix (YAML S38)" | motion="grid builds row by row as each cause is named" | est="7:28.3-7:43.6 (15 s)"]]

**NARRATION:** Nearly every difference comes from five causes.
A status synonym missed.
A time zone or date boundary.
[[+ step=2 | text="Names lost to NULL concatenation" | motion="row 3 highlights"]]
Names lost to null concatenation, which on D B two turns the whole name null.
Child tasks counted twice.
[[PH photo | id=X13 | text="Or averages of averages" | photo="Full-bleed: calculator and printed figures on a desk, top-down, numbers not readable" | kw="calculator desk top view; accounting desk" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns 100 to 106%; caption slides in" | est="7:43.6-7:48.5 (5 s)"]]
Or averages of averages.
Explain each one, and get the owner's sign-off.

[[T02 presenter | id=S39 | text="The step teams skip" | slot=[MEI ON SCREEN] | layout=full frame | staging="Mei seated at the meeting table; board with logo and topic title in focus behind her" | motion="gentle push-in" | est="7:48.5-7:56.8 (8 s)"]]

**MEI:** And here's the step teams skip.
A migrated report is finished only when the old one is switched off.

[[T14 timeline | id=S40 | text="Parallel window, then switch off" | motion="line draws (linear): cycle 1, cycle 2 with both versions labelled; week-three usage check; deregister; archive design with sample outputs; register of what replaced what" | beats=1.5;3.0 | est="7:56.8-8:24.1 (27 s)"]]

**NARRATION:** Agree a parallel window, one or two cycles.
Label both versions.
[[+ step=2 | text="Still run in week three? Something is missing" | motion="usage line for the old report"]]
Watch usage of the old one; if people still run it in week three, something's missing.
[[+ step=3 | text="Deregister, archive, register what replaced what" | motion="milestones 3 and 4 pop"]]
Then deregister the Burt report, archive the design with sample outputs, and keep a register of what replaced what.
[[+ step=4 | text="Six months later: ten seconds, not a meeting" | motion="stopwatch chip"]]
When someone asks for the old report six months later, the answer takes ten seconds instead of a meeting.

---

## 7. Three synthetic scenarios

[[CW chapter_wipe | id=S41 | text="Chapter 7 - Three synthetic scenarios" | chapter=7 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="8:24.1-8:24.7 (1 s)"]]

[[T09 chart | id=S42 | text="Rail depot (synthetic): 22 of 75 used" | motion="bars grow: custom reports 75 (slate), in regular use 22 (yellow); then a split bar for the 22: work packs stay, 8 trend reports to 1, 9 lists to paginated, 3 retire" | illustrative=true | est="8:24.7-8:39.2 (14 s)"]]

**NARRATION:** A synthetic rail depot finds twenty-two of seventy-five custom reports in regular use.
Work packs stay in Burt.
[[+ step=2 | text="8 trend reports to 1 Power BI report" | motion="split bar segment 2"]]
Eight trend reports become one Power B I report.
Nine lists become paginated reports.
Three retire.

[[T03 pip | id=S43 | text="Hospital estates (synthetic): stay on premises" | pip=Mei | main="Scenario card: RDL on Power BI Report Server, not a new SQL Server Reporting Services estate" | motion="Mei PiP slides in; scenario card builds" | est="8:39.2-8:43.3 (4 s)"]]

**NARRATION:** A synthetic hospital estates team must stay on premises.
[[T08 metric | id=X17 | text="30 reports rebuilt as RDL" | motion="counter ticks 0 to 30; server badge: Power BI Report Server" | sfx=tick | illustrative=true | est="8:43.3-8:51.6 (8 s)"]]
It rebuilds thirty reports as R D L, but hosts them on Power B I Report Server instead of adding
[[KT kinetic | id=X12 | text="Power BI Report Server instead." | sfx=tick | motion="words punch in; yellow underline sweep" | est="8:51.6-8:56.5 (5 s)"]]
to its old server.
The consolidation changed the server, not the format.

[[PH photo | id=S44 | text="Logistics group (synthetic): migrate to the warehouse" | tag="Synthetic example" | photo="Full-bleed: logistics warehouse with racking, no people identifiable, no logos" | kw="logistics warehouse racking; distribution centre aisle" | src="Pexels, Pixabay or Unsplash" | motion="Ken Burns pan; scenario card builds" | est="8:56.5-9:11.0 (14 s)"]]

**NARRATION:** A synthetic logistics group is leaving Maximo over eighteen months.
[[+ step=2 | text="Common dimensions; 15 reports rebuilt" | motion="counter 15"]]
It builds a warehouse with common dimensions and rebuilds fifteen reports on it.
[[+ step=3 | text="Old schema = migrate twice" | motion="red loop icon"]]
Point new reports at the old schema, and you migrate twice.

---

## 8. Migration checklist

[[CW chapter_wipe | id=S45 | text="Chapter 8 - Migration checklist" | chapter=8 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="9:11.0-9:11.6 (1 s)"]]

[[T02 presenter | id=S46 | text="The checklist for every wave" | slot=[MEI ON SCREEN] | layout=full frame | staging="Mei at the table, tablet raised, presenting the list" | motion="gentle push-in" | est="9:11.6-9:14.5 (3 s)"]]

**MEI:** Here's the checklist for every wave.

[[T13 checklist | id=S47 | text="Every wave" | items="Usage extracted, owners named; Every report classified; Target server and licences confirmed; Replica or warehouse in place; Selection method decided; Security tested per role; Synonyms, nulls, dates, time zones in the data layer" | motion="items tick in as spoken; progress ring fills" | sfx=tick | est="9:14.5-9:30.2 (16 s)"]]

**NARRATION:** Usage extracted and owners named.
Every report classified.
Target server and licences confirmed.
A replica or warehouse in place.
[[+ step=2 | text="Selection method decided" | motion="items 5 to 7 tick"]]
Selection method decided.
Security tested per role.
Synonyms, nulls, dates and time zones handled in the data layer.
[[PH photo | id=X08 | text="Child queries collapsed" | photo="Full-bleed: tidy desk with a laptop and a single printed page, top-down" | kw="tidy desk laptop top view; minimal desk" | src="Pexels, Pixabay or Unsplash" | motion="slow top-down pan; caption slides in" | est="9:30.2-9:36.8 (7 s)"]]
Child queries collapsed.
Layout checked for page size, fonts and exports.
Reconciled at the lowest grain.
[[T05 migration_path | id=X09 | text="Close the loop" | from="BIRT report: deregistered, design archived" | to="New report: in source control" | steps="Register of what replaced what" | motion="from card greys out with an archive stamp; to card slides in with a source-control badge" | est="9:36.8-9:41.4 (5 s)"]]
Source control for every report.
And the old one switched off.

---

## 9. Close and end card

[[CW chapter_wipe | id=S48 | text="Close" | chapter=9 | sfx=whoosh | motion="0.6 s area-colour wipe with chapter number and title; chapter bar updates" | hold=0.6 | est="9:41.4-9:42.0 (1 s)"]]

[[T13 checklist | id=S49 | text="Three takeaways" | items="Rebuild, don't convert; Design the selection and the security; Switch the old one off" | motion="takeaways tick in on the spoken words; progress ring fills" | sfx=tick | hold=1.5 | est="9:42.0-9:50.5 (9 s)"]]

**NARRATION:** Rebuild, don't convert.
Design the selection and the security, because Microsoft won't inherit them from Maximo.
[[KT kinetic | id=X10 | text="And switch the old report off" | sfx=tick | motion="words punch in; a switch icon flips off" | est="9:50.5-9:53.0 (2 s)"]]
And switch the old report off.
[[T03 pip | id=X11 | text="Every query and expression: scaitechs.com" | pip=Mei | main="Article card: full article with every query and expression, scaitechs.com" | motion="Mei PiP slides in; article card slides up" | est="9:53.0-9:58.8 (6 s)"]]
The full article, with every query and expression, is on the Sky Tecks website.

[[EC end_card | id=S50 | text="Flavio Negri, Director and Chief Architect, SCAITECHS LTD" | contact="info@scaitechs.com; UK landline (house end card)" | pointers="BIRT vs Cognos in Maximo; Cognos vs Microsoft Power BI" | disclaimer="Indicative information only. Examples are synthetic. Validate with vendor documentation and your own testing. SCAITECHS LTD accepts no responsibility for errors, calculations, information or advice. IBM Maximo, Maximo Application Suite and IBM Cognos Analytics are IBM products; Eclipse BIRT is an Eclipse Foundation project; Microsoft Power BI and SQL Server Reporting Services are Microsoft products; SCAITECHS LTD is independent of these vendors." | ai_notice="Mei is an AI-generated presenter. The voice is synthetic." | motion="end card elements slide in staggered" | beats=1.5;3.0;4.5 | est="9:58.8-10:09.5 (11 s)"]]

**NARRATION:** Thanks for watching.
The presenter and voice in this video are AI-generated.
[[+ step=2]]
Examples are synthetic; always validate with the vendor's documentation and your own testing.

## Data payloads (YAML, keyed by scene id)

All code and figures are synthetic, from NT21_Migrating_BIRT_to_Power_BI_and_SSRS_Article_v1.1 or spoken in the script. SQL and expressions are illustrative: test them in your own environment. REPORT and REPORTUSAGELOG column names: confirm for your release.

```yaml
data:
  S10:   # T06 four targets (article)
    columns: [Target, "What it is", "Best for"]
    rows:
      - ["Power BI interactive report (PBIX)", "Semantic model plus interactive visuals", "Dashboards, trends, exploration"]
      - ["Paginated report (RDL) in the Power BI service", "Pixel-precise, authored in Power BI Report Builder", "Printed or PDF documents, lists, bursts by parameter"]
      - ["SQL Server Reporting Services", "On-premises report server for RDL", "Existing estates; on-premises documents"]
      - ["Power BI Report Server", "On-premises server for RDL and Power BI reports", "On-premises organisations wanting both"]
  S11:   # T14 consolidation timeline
    milestones:
      - {label: "SSRS 2022: last version"}
      - {label: "Support to 11 January 2033"}
      - {label: "SQL Server 2025: Power BI Report Server is the on-premises reporting product"}
    source: "Microsoft Learn, Reporting Services consolidation FAQ (to confirm at planning time)"
  N01:   # T07 paginated licensing (Microsoft guidance)
    columns: ["Action", "Licence"]
    rows:
      - ["Create paginated reports", "No paid licence needed"]
      - ["Publish to shared workspaces", "Pro or Premium Per User"]
      - ["Free viewers", "F64 or P1 capacity and above (confirm for your agreement)"]
  S19:   # T12 dataset with user-to-site mapping (article)
    caption: "Illustrative, confirm for your release"
    code: |
      -- Synthetic dataset query with a user-to-site mapping table (SQL SERVER syntax)
      SELECT f.wo_number, f.description, f.status, f.site_code, f.target_completion
      FROM   rpt.fact_workorder AS f
      JOIN   rpt.security_user_site AS s
             ON s.site_code = f.site_code
      WHERE  s.user_login = @UserLogin           -- mapped to =User!UserID in the report
        AND  f.site_code IN (@Site)
        AND  f.target_completion >= @DateFrom
        AND  f.target_completion <  DATEADD(day, 1, @DateTo);
    highlight_order: [4, 6]
  S23:   # T12 register and usage (article)
    caption: "Illustrative, confirm for your release"
    code: |
      -- Report register (DB2 / ORACLE / SQL SERVER)
      SELECT r.reportname, r.appname, r.description
      FROM   report r
      ORDER BY r.appname, r.reportname;

      -- Usage in the last 12 months (DB2 syntax)
      SELECT u.reportname,
             COUNT(*)                 AS runs,
             COUNT(DISTINCT u.userid) AS distinct_users,
             MAX(u.enddate)           AS last_run
      FROM   reportusagelog u
      WHERE  u.enddate >= CURRENT TIMESTAMP - 12 MONTHS
      GROUP BY u.reportname
      ORDER BY runs DESC;
    highlight_order: [8, 9, 10, 12]
    note: "Column names vary by release. Check first."
  S24:   # T09 runs per report (synthetic inventory, article)
    title: "Runs in 12 months, per report (synthetic)"
    bars:
      - {label: wo_pack_custom, value: 18400, colour: yellow, tag: "Keep in BIRT"}
      - {label: po_print_custom, value: 5200, tag: "Keep in BIRT or paginated"}
      - {label: pm_compliance_site, value: 640, tag: "Power BI interactive"}
      - {label: backlog_trend_3y, value: 210, tag: "Power BI interactive"}
      - {label: contractor_monthly, value: 120, tag: "Paginated with subscriptions"}
      - {label: asset_register_full, value: 48, tag: "Paginated report"}
      - {label: labour_util_old, value: 0, colour: red, tag: "Retire"}
    scale: log
  S25:   # T06 classification (article)
    columns: [Class, Signals, Target]
    rows:
      - ["Operational document", "Printed from a record or list; barcodes; signatures", "Keep in BIRT, or paginated with URL parameters"]
      - ["Formatted list", "Many pages, PDF or Excel export, parameters", "Paginated report"]
      - ["Distribution pack", "Same layout for many recipients", "Paginated report with subscriptions"]
      - [Analytical, "Trends, comparisons, drill-down", "Power BI interactive on a semantic model"]
      - [Extract, "I only export it to Excel", "Warehouse view or scheduled export; often retire"]
      - [Unused, "No runs in 12 months", "Retire (archive the design)"]
  S29:   # T12 side-by-side (article)
    caption: "Illustrative, confirm for your release"
    left: |
      // BIRT open script (synthetic, simplified)
      var sqlText = "select wo.wonum, wo.description, wo.status, wo.siteid, wo.targcompdate "
                  + "from workorder wo where " + params["where"]
                  + " and wo.worktype = 'PM' and wo.istask = 0";
      maximoDataSet.setQuery(sqlText);
    right: |
      -- RDL dataset query (SQL SERVER)
      SELECT wo.wonum, wo.description, wo.status, wo.siteid, wo.targcompdate
      FROM   dbo.workorder AS wo
      WHERE  wo.worktype = 'PM' AND wo.istask = 0
        AND  wo.siteid IN (@Site)
        AND  wo.status IN (@Status)
        AND  wo.targcompdate >= @DateFrom
        AND  wo.targcompdate <  DATEADD(day, 1, @DateTo);
    positional_variant: |
      -- DB2 via a provider using positional parameters
      AND  wo.siteid = ?  AND wo.targcompdate >= ?  AND wo.targcompdate < CAST(? AS TIMESTAMP) + 1 DAY
  X16:   # T08 before / after
    counters:
      - {label: "Before: 200 child queries", value: "14", unit: "min", colour: slate}
      - {label: "After: one joined dataset, on a replica", value: "< 1", unit: "min", colour: yellow}
  S31:   # T07 expressions (article)
    columns: ["BIRT (JavaScript)", "RDL expression", "DAX"]
    rows:
      - ['row["actfinish"] <= row["targcompdate"] ? "On time" : "Late"', '=IIF(Fields!actfinish.Value <= Fields!targcompdate.Value, "On time", "Late")', 'IF([Actual Finish] <= [Target Completion], "On time", "Late")']
      - ['BirtDateTime.diffDay(row["reportdate"], row["actfinish"])', '=DateDiff("d", Fields!reportdate.Value, Fields!actfinish.Value)', 'DATEDIFF([Reported], [Actual Finish], DAY)']
      - ['row["firstname"] + " " + row["lastname"]', '=Trim(Fields!firstname.Value & " " & Fields!lastname.Value)', 'TRIM([First Name] & " " & [Last Name])']
      - ['row["cost"] == null ? 0 : row["cost"]', '=IIF(IsNothing(Fields!cost.Value), 0, Fields!cost.Value)', 'COALESCE([Cost], 0)']
  S32:   # T12 IIF (article)
    caption: "Illustrative, confirm for your release"
    wrong: '=IIF(Fields!due.Value = 0, 0, Fields!ontime.Value / Fields!due.Value)'
    right: |
      =IIF(Fields!due.Value = 0, Nothing,
           Fields!ontime.Value / IIF(Fields!due.Value = 0, 1, Fields!due.Value))
  S37:   # T12 reconciliation (article)
    caption: "Illustrative, confirm for your release"
    code: |
      -- Synthetic reconciliation: keys present in one output and not the other
      SELECT 'only_in_birt' AS side, b.wonum FROM recon_birt_output b
      WHERE NOT EXISTS (SELECT 1 FROM recon_new_output n WHERE n.wonum = b.wonum)
      UNION ALL
      SELECT 'only_in_new', n.wonum FROM recon_new_output n
      WHERE NOT EXISTS (SELECT 1 FROM recon_birt_output b WHERE b.wonum = n.wonum);
    highlight_order: [2, 5]
  S38:   # T06 differences (article)
    columns: [Symptom, "Likely cause", Fix]
    rows:
      - ["Fewer rows", "Status synonym missed", "Map synonyms in the view"]
      - ["Rows shift months", "Time zone or date boundary", "Agree a reporting time zone; half-open ranges"]
      - ["Names missing", "NULL concatenation (on DB2, NULL plus text gives NULL)", "COALESCE each part"]
      - ["Totals higher", "Child tasks counted", "Filter istask = 0"]
      - ["Percentages differ", "Averages of averages", "Ratios from summed numerators and denominators"]
  S42:   # T09 rail depot (spoken figures)
    bars:
      - {label: "Custom reports", value: 75, colour: slate}
      - {label: "In regular use", value: 22, colour: yellow}
    split_of_used: ["Work packs stay in BIRT", "8 trend reports -> 1 Power BI report", "9 lists -> paginated", "3 retire"]
  X17:   # T08
    counters:
      - {label: "Reports rebuilt as RDL on Power BI Report Server", value: "30", unit: ""}
```

## Short (2 to 3 min) and reel (40 to 60 s) cut plans from this scene plan

- **Short** (follow NT21_ShortReel_v1 narration), presenter Mei: S01 hook / S05 Mei split with lower third / S10 four targets / S11 consolidation timeline / S17 broken where parameter / S18 service-account pitfall / S24 runs-per-report chart / S29 string-to-parameters code (pip=Mei) / X16 14 minutes to under 1 / S38 five causes / S49 takeaways / end card.
- **Reel** (9:16, Mei on screen most of the time): hook "Rebuild, don't convert." / S18 "Service account = every site, every user" / X16 counter 14 min to under 1 / call to the full video.

## Self-check against Visual Standard v3 (generated by j09_validate.py)

| # | Rule (Visual Standard v3, long format) | Required | This file | Result |
|---|---|---|---|---|
| 1 | Narration identical to source (turns, order, words) | 0 differences | 40/40 turns, 0 differences | PASS |
| 2 | Speaker labels use presenter / [FRENCH or SPANISH CHALLENGER] | 0 | 0 legacy labels | PASS |
| 3 | Runtime (long 10 to 14.5 min) | 10:00 to 14:30 | 10:09.5 | PASS |
| 4 | Max seconds with no visual change | <= 12 s | 9.8 s (at 2:55.8) | PASS |
| 5 | Max static seconds in first 30 s | <= 4 s | 3.7 s | PASS |
| 6 | Hook: first visual + spoken line within 5 s | T01 at 0 s, speech < 5 s | T01 at 0.0 s; speech at 0.0 s | PASS |
| 7 | Title slide within 5 to 8 s of start, max 4 s | start <= 8 s, <= 4 s | 0:01.6 1.7 s | PASS |
| 8 | Animated diagrams that build (T04, T05, T10) | >= 4 | 5 | PASS |
| 9 | Animated charts or counters (T08, T09) | >= 3 | 5 | PASS |
| 10 | Photos or B-roll (licence-safe) | >= 6 | 10 | PASS |
| 11 | Code / SQL highlight panels (T12) | >= 2 | 5 | PASS |
| 12 | Comparison tables or matrices (T06, T07) | >= 2 | 7 | PASS |
| 13 | Timeline or process animations (T14) | >= 1 | 3 | PASS |
| 14 | Kinetic typography key points (KT) | >= 6 | 6 | PASS |
| 15 | Picture-in-picture presenter moments | >= 3 | 4 | PASS |
| 16 | Challenger question cards (T15) | >= 2 | 5 | PASS |
| 17 | Distinct layout templates (T01-T15) | >= 8 | 14 (T01, T02, T03, T04, T05, T06, T07, T08, T09, T11, T12, T13, T14, T15) | PASS |
| 18 | Same template twice in a row (chapter wipes ignored) | 0 | 0 | PASS |
| 19 | Largest template share of runtime | < 25% | T13 13.0% | PASS |
| 20 | Visual changes per minute (worst minute) | >= 6 | 10 (average 15) | PASS |
| 21 | Max gap between pattern interrupts | <= 75 s | 29 s | PASS |
| 22 | Every scene on screen at least 1.5 s (no zero-length scenes) | 0 | 0 short | PASS |
| 23 | Kinetic typography scenes max 6 s | 0 | 0 over | PASS |
| 24 | Kinetic typography max 6 words on screen | 0 | 0 over | PASS |
| 25 | Full-bleed photo / B-roll per chapter (close excluded) | every content chapter | 8/8 chapters | PASS |
| 26 | Lint: product names in full, DB names in capitals | clean | clean | PASS |
| 27 | Lint: no retired names or unapproved challenger names | none | none | PASS |

Overall: **PASS** (27/27 rules). Estimated runtime 10:09.5 (145 words a minute plus reading holds; the factory's word timestamps replace these estimates). Scenes: 72. Template share of runtime: T13 13.0%, T12 12.9%, PH 10.9%, T14 8.7%, T02 8.2%, T04 8.1%, T06 6.7%, T07 6.6%, T03 4.7%, KT 3.8%, T09 3.8%, T08 3.1%, T15 3.1%, T11 2.3%, EC 1.8%, CW 0.9%, T05 0.7%, T01 0.4%, TS 0.3%.

### Notes on this file
- **Spoken self-introduction:** resolved in v3.1: Mei says "I'm Mei, the Academy's AI presenter for data, analytics and reporting." (script and scene plan changed together; narration identical).
- **Spoken product names:** the narration says "Burt" (BIRT) and "sequel server" as pronunciation spellings; every on-screen text uses BIRT and SQL Server Reporting Services (product) or SQL SERVER (database), per article v1.1's naming rule.
- **Episode and topic numbers:** resolved in v3.1: removed from the spoken lines; nothing on screen shows an episode or topic number.
- **Microsoft consolidation statements** (SSRS 2022 last release, support to 11 January 2033, Power BI Report Server from SQL Server 2025) and service limits are shown as in the source, with the Microsoft Learn source line; reconfirm at planning time, as the article v1.1 asks.
- **Derived scenes:** 0.

### Changes in v3.1 (peer review P4, 2026-12-21)
- Mei's self-introduction and the topic-number line changed with script v1.1
- Microsoft Power BI named in full in chapter 2
- S29 DB2 positional variant: parameter marker cast before the labelled duration (CAST(? AS TIMESTAMP) + 1 DAY)
- End-card disclaimer gains the vendor line
- Code windows S19, S23, S29, S32, S37 labelled "Illustrative, confirm for your release"
- Re-validated with j09_validate.py, presenter Mei: 27/27 PASS, estimated runtime 10:09.5.
