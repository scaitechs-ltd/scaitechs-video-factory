---
title: NT_21 scene cues v4.0 (Visual Standard v3 engine, rewrite of 22 Dec 2026)
clearance: public
source: narration.md in this folder (narration below is identical, word for word)
author: Flavio Negri
presenter: Mei (AI-generated presenter, labelled as AI on screen)
method: "Written from the compact source with tools/build.py; est times at 150 wpm; checked with the pre-gate in this folder's review.md. Engine gate tools/gate_v3.py runs only after narration is recorded and rendered."
---

# Migrating BIRT Reports to Power BI and SQL Server Reporting Services: The Security You Lose Without Noticing

**Series:** Reporting and analytics. No episode numbers on screen. **Presenter:** Mei (AI-generated, labelled on screen; no face until Flavio decides on faces). **Challenger:** placeholder voice `[CHALLENGER]`, name not approved.
**Accent colour:** Maximo blue #1F5FBF, Microsoft report yellow #F2C811 (outline only, no logos), exposure red #D32F2F. **Episode identity (must differ from siblings):** "a site map with fourteen pins; hero diagram = the security bridge: Maximo site authorisations flowing into a mapping table that filters every Microsoft report". **Opening:** "cold open as before and after: yesterday's report with one site, then a split slide where today's shows fourteen red pins"
**Structure (own to this episode, see ../VARIETY.md):** opening type Before / after; hero visual: the security bridge: site authorisations flowing through a mapping table into every Microsoft report; chapter card: map pin: a pin drops onto a map and the camera zooms to the chapter number; intro title, presenter, kinetic 'N stops', roadmap; chapter openers APQKQPA (P photo, K kinetic then photo, Q presenter PiP over photo, A presenter then photo), close: checklist recap slide, then PiP over a photo plate for the article, then end card.
**Format:** 16:9 master 1920x1080, long format. Product names in full; DB2, ORACLE, SQL SERVER in capitals on screen; Microsoft product names as Microsoft writes them ("SQL Server Reporting Services": open house-style decision for Flavio).

## How to read this file

- Same conventions as MAS92_Ep00_SceneCues_v3.1: cues in `[[...]]` on their own line, stripped before TTS; a scene lasts until the next scene cue; `[[+ ...]]` is a build step aligned to the next word; data payloads in the YAML block at the end, keyed by scene id.
- Asset policy: Pexels, Pixabay or Unsplash only, logged in assets/manifest.csv; no logos, no recognisable people, no real client sites, no AI images imitating product screens. Simulated product screens are drawn by the engine and labelled "Simulated screen". Every scenario number carries the tag "Synthetic example".
- Every scene carries `family=drawn|photo|slide` (addendum 22 Dec 01:40): drawn = new v3 engine scenes; photo = real stock photo or B-roll with slow Ken Burns, with a `stock` search query and a drawn `fallback`; slide = version-1-style multi-box slide, animated (boxes enter one by one, highlight moves, boxes slide or scale). Never more than two scenes in a row from one family; chapter wipes are furniture and not counted.
- `est` is an estimate at 150 words a minute; the engine re-times every scene against the recorded narration.

## Notes for the illustrator and the render

- Fixes applied: SSRS 2022 is the last version, supported to 11 Jan 2033; from SQL Server 2025, Power BI Report Server is available with all paid editions without Software Assurance (2022 and earlier: Enterprise + SA); RDL fully compatible (Microsoft Learn, Reporting Services consolidation FAQ, checked 22 Dec 2026). No line implies new SSRS releases.
- OPEN HOUSE-STYLE DECISION for Flavio: Microsoft's product name "SQL Server Reporting Services" is kept as Microsoft writes it (title, narration, screen). The database itself is written SQL SERVER. If Flavio decides the caps rule applies inside product names, change to "SQL SERVER Reporting Services" in all four reporting episodes at once.
- Hook follows the peer review brief ("every user may suddenly see every site"), shown at minute 0, not at 3:10 as in version 1.
- Shorts and reels (short/, reel/) must be re-cut from this script later.
- Inventory arithmetic: 31 + 18 + 26 + 15 = 90.

---

## 0. Hook

[[T01 hook_burst | id=S01 | family=drawn | text="One site yesterday. Fourteen today." | broll="Drawn v3 plate (no stock): a tablet on a site desk shows a map with one lit pin; after a cut, all fourteen pins flash red at once" | kw="tablet map desk; supervisor tablet office" | motion="drawn plate push-in from frame 1; words punch in" | beats=0.8;1.8;2.8;3.8 | sfx=whoosh | opening_style="before/after: drawn site map, one pin lit" | est="0:00.0-0:05.2 (5 s)"]]
**MEI:** Yesterday, a supervisor's work report showed one site, the only one they manage.
[[T07 comparison | id=S02 | family=photo | text="Yesterday 1 site. Today 14." | motion="split real photo plate (tablet on a site desk): left shows one pin, right shows fourteen flashing red" | beats=1.0;2.0;3.0;4.0 | stock="tablet map desk office" | fallback="v3 drawn site map with fourteen pins" | est="0:05.2-0:16.8 (12 s)"]]
Today, after the migration to Microsoft, it shows all fourteen, including the contract they're not allowed to see. Nobody changed a single permission, and nobody noticed for three weeks.
[[TS title_slide | id=S03 | family=drawn | text="The security you lose without noticing" | motion="title elements slide in staggered 0.1 s" | beats=1.0;2.0 | series="Reporting and analytics" | subtitle="Migrating BIRT reports to Power BI and SQL Server Reporting Services" | est="0:16.8-0:25.6 (9 s)"]]
So here's how to move BIRT reports to Microsoft's tools without losing the security, the context, or the numbers on the way.

---

## 0B. What you'll get

[[T02 presenter | id=S04 | family=drawn | slot=[MEI ON SCREEN] | lower_third="Mei, AI presenter for data and reporting, SCAITECHS Academy + AI-presenter label (4 s)" | text="Mei, AI-generated presenter" | motion="gentle push-in; AI-presenter label in the corner" | beats=0.5;2.0 | est="0:25.6-0:29.2 (4 s)"]]
**MEI:** I'm Mei, an AI-generated presenter for data and reporting.
[[KT kinetic | id=S05 | family=slide | text="Seven stops." | motion="the number punches in, then breaks into its stops as small chips" | sfx=tick | est="0:29.2-0:30.0 (1 s)"]]
Seven stops.
[[T14 timeline | id=S06 | family=slide | layout="a site map: seven stops are pins that drop in order" | text="Seven stops" | steps="How fourteen sites leaked; What to move, what to keep; Four Microsoft targets; Inventory before rebuild; Security by design; Context and speed; Prove the numbers" | motion="roadmap as a site map: seven stops are pins that drop in order" | beats=0.5;1.5;2.5;3.5;4.5;5.5;6.5 | est="0:30.0-0:50.0 (20 s)"]]
How the fourteen sites leaked. What to move and what to leave in BIRT. The four Microsoft destinations, and the news that changed them. An inventory before any rebuild. Security designed on purpose. Rebuilding the context users rely on. And proving the numbers before anyone switches off the old report.

---

## 1. How fourteen sites leaked

[[CW chapter_wipe | id=S07 | chapter=1 | text="How fourteen sites leaked" | hold=0.6 | sfx=whoosh | motion="0.6 s chapter card, this episode's own design: map pin: a pin drops onto a map and the camera zooms to the chapter number; chapter bar updates"]]
[[T02 presenter | id=S08 | family=drawn | slot=[MEI ON SCREEN] | text="Synthetic example: the work report" | motion="gentle push-in; AI-presenter label in the corner" | beats=0.5;2.0 | layout_hint="presenter opens the chapter to camera; chapter question as a side caption" | est="0:50.6-0:52.2 (2 s)"]]
**MEI:** Here's the synthetic story.
[[PH photo | id=S09 | family=photo | text="Synthetic example: the work report" | photo="Full-bleed: a site supervisor's desk with a printed report and a hard hat, report text unreadable" | kw="supervisor desk hard hat report; site office paperwork" | src="Pexels or Pixabay" | motion="Ken Burns 100 to 106%; 'Synthetic example' tag" | beats=1.5;3.5 | stock="supervisor desk hard hat report" | fallback="v3 drawn illustration of the same subject in line art, accent colour, slow push-in" | est="0:52.2-1:07.4 (15 s)"]]
A contract team rebuilt a popular BIRT work report as a paginated report. Same layout, same columns, same totals on the test site. Everyone signed it off, and the old BIRT report was switched off the same week.
[[T07 comparison | id=S10 | family=slide | text="Where the security used to live" | motion="left: BIRT, the user's list filter and site authorisations flow into the query; right: the new report connects with one service account and reads every site" | beats=1.0;2.5;4.0 | est="1:07.4-1:31.8 (24 s)"]]
What nobody noticed was where the old report's security had lived. In Maximo, a BIRT report run from a list receives the user's current query, and in the standard pattern its data inherits the user's site restrictions. The security came free with the context. The new report connected to the database with a service account, and a service account sees everything.
[[KT kinetic | id=S11 | family=drawn | text="Security came free. Now it doesn't." | motion="words punch in on the spoken word; accent underline draws" | sfx=tick | est="1:31.8-1:36.2 (4 s)"]]
In BIRT, security came free. In the new world, it doesn't.
[[T03 pip | id=S12 | family=drawn | pip=Mei | text="Why testing missed it" | main="three cards: test site only; one tester with all-site access; no second persona" | motion="presenter picture-in-picture lower right; main panel animates" | beats=1.0;2.0;3.0;4.0 | est="1:36.2-1:58.2 (22 s)"]]
And testing missed it for a simple, very common reason. The tester had access to every site, so every site looked right. Nobody logged in as a supervisor with one site. That's the first rule of this episode: test every migrated report as at least two people, one with narrow access and one with wide.

---

## 2. What to move, and what to keep

[[CW chapter_wipe | id=S13 | chapter=2 | text="What to move, and what to keep" | hold=0.6 | sfx=whoosh | motion="0.6 s chapter card, this episode's own design: map pin: a pin drops onto a map and the camera zooms to the chapter number; chapter bar updates"]]
[[PH photo | id=S14 | family=photo | text="Why move at all?" | photo="Full-bleed: a corporate office floor with standard laptops on every desk, no faces, no logos" | kw="open plan office laptops; corporate office desks" | src="Pexels or Pixabay" | motion="Ken Burns pan" | beats=1.5;3.5 | stock="open plan office laptops" | fallback="v3 drawn illustration of the same subject in line art, accent colour, slow push-in" | est="1:58.8-2:18.0 (19 s)"]]
**MEI:** Teams move off BIRT for good reasons, and it's worth naming yours, because it decides what to move first: a company standard on Microsoft, new source systems, BIRT skills that are hard to hire, load on the live database, and the cost of retesting everything at every upgrade.
[[T04 architecture | id=S15 | family=drawn | text="Move, or keep?" | motion="report cards sort into two lanes as named: keep in BIRT (work packs from the current list, barcodes, signatures); move (trends, cross-site summaries, contractor packs, anything joining other systems)" | beats=1.0;2.0;3.0;4.0 | est="2:18.0-2:50.8 (33 s)"]]
But some reports are better where they are. A work pack printed from the planner's current list, with barcodes and signature boxes, is very hard to beat in BIRT, because the context and the security come with it. Move what benefits: trends, cross-site summaries, contractor packs and anything that joins Maximo with another system. Leave the record documents alone, at least for now. In our experience, the reports people fight hardest to keep in BIRT are exactly these, and they're usually right.
[[T15 challenger | id=S16 | family=drawn | who=[CHALLENGER] | text="Isn't there a converter? BIRT in, Microsoft out?" | motion="question card slides in from the right; words appear with the voice; music dips" | beats=1.5;3.5 | est="2:50.8-2:54.8 (4 s)"]]
**[CHALLENGER]:** Isn't there a converter? BIRT design in, Microsoft report out?
[[KT kinetic | id=S17 | family=photo | text="Plan a rebuild." | kw="open plan office laptops; corporate office desks" | motion="words punch in on the spoken word; accent underline draws" | sfx=tick | stock="open plan office laptops" | fallback="v3 drawn illustration of the same subject in line art, accent colour, slow push-in" | layout_hint="kt_plate: words over a real stock photo plate, slow Ken Burns" | est="2:54.8-2:57.6 (3 s)"]]
**MEI:** Not one we'd trust with Maximo designs.
[[T07 comparison | id=S18 | family=slide | text="Convert, or rebuild?" | motion="left: a converted report carrying old faults as red tags (query per row, unsigned definition, dialect SQL); right: a rebuilt report on views with clean tags" | beats=1.0;2.5;4.0 | est="2:57.6-3:24.4 (27 s)"]]
Plan a rebuild guided by the original. That's better news than it sounds. A one-to-one conversion would carry every old problem across, from the query per row to the definition nobody signed. A rebuild lets you fix them once, on a model that every new report shares. And it forces the question each old report has avoided for years: who owns this, and what is it for?

---

## 3. Four Microsoft targets

[[CW chapter_wipe | id=S19 | chapter=3 | text="Four Microsoft targets" | hold=0.6 | sfx=whoosh | motion="0.6 s chapter card, this episode's own design: map pin: a pin drops onto a map and the camera zooms to the chapter number; chapter bar updates"]]
[[T03 pip | id=S20 | family=photo | pip=Mei | text="Four destinations" | kw="departure board airport; flight information board" | main="real stock photo plate, full-bleed, slow Ken Burns: Full-bleed: an airport departures board with four lines lit, destinations abstract, no airline names" | motion="presenter picture-in-picture lower right; main panel animates" | beats=1.0;2.5;4.0 | stock="departure board airport" | fallback="v3 drawn illustration of the same subject in line art, accent colour, slow push-in" | layout_hint="presenter PiP lower left over the photo; chapter question as a caption" | est="3:25.0-3:28.6 (4 s)"]]
**MEI:** There are four places a BIRT report can land.
[[T04 architecture | id=S21 | family=drawn | text="Four destinations" | motion="four blocks build as named: Power BI interactive; paginated reports in the Power BI service; SQL Server Reporting Services on premises; Power BI Report Server on premises, hosting both kinds" | beats=1.0;2.0;3.0;4.0 | est="3:28.6-3:45.0 (16 s)"]]
Interactive Power BI reports, for dashboards and trends. Paginated reports in the Power BI service, for pixel-precise documents. SQL Server Reporting Services, on your own servers. And Power BI Report Server, also on premises, which hosts both interactive and paginated reports.
[[T05 migration_path | id=S22 | family=drawn | text="The news that changed the map" | steps="SQL SERVER 2022: SSRS 2022, the last version; Supported to 11 January 2033; SQL SERVER 2025: Power BI Report Server is the default; Paid editions, no Software Assurance needed" | motion="timeline token travels; the SSRS block fades to grey at 2033; the Report Server block lights" | beats=1.0;2.0;3.0;4.0 | est="3:45.0-4:31.0 (46 s)"]]
Now the news. Microsoft says SQL Server Reporting Services twenty twenty-two is the last version, supported until the eleventh of January twenty thirty-three. From sequel server twenty twenty-five, Power BI Report Server becomes the default on-premises reporting tool, in Microsoft's words, available with all paid editions, including licences without Software Assurance. For twenty twenty-two and earlier, Report Server still needs Enterprise edition with Software Assurance. So the on-premises answer now depends on which sequel server version you're licensed for, and that's a question for your licensing team before it's a question for your report writers. Nothing stops working in twenty thirty-three by surprise, but a migration you start today should land somewhere with a future.
[[KT kinetic | id=S23 | family=photo | text="Report definitions carry across." | motion="words punch in on the spoken word; accent underline draws" | sfx=tick | stock="Report definitions carry across." | fallback="v3 drawn illustration of the same subject in line art, accent colour, slow push-in" | layout_hint="kt_plate: words over a real stock photo plate, slow Ken Burns" | est="4:31.0-4:33.4 (2 s)"]]
And one piece of good news.
[[T03 pip | id=S24 | family=drawn | pip=Mei | text="RDL travels" | main="RDL file icon moves from an SSRS server to a Report Server; a 'fully compatible' tick lands" | motion="presenter picture-in-picture lower right; main panel animates" | beats=1.0;2.0;3.0;4.0 | est="4:33.4-4:48.6 (15 s)"]]
Microsoft states that existing report definition files are fully compatible with Power BI Report Server. So if you rebuild BIRT as paginated reports today, they have somewhere to go after twenty thirty-three, on premises or in the service.

---

## 4. Inventory before rebuild

[[CW chapter_wipe | id=S25 | chapter=4 | text="Inventory before rebuild" | hold=0.6 | sfx=whoosh | motion="0.6 s chapter card, this episode's own design: map pin: a pin drops onto a map and the camera zooms to the chapter number; chapter bar updates"]]
[[KT kinetic | id=S26 | family=slide | text="Read the designs, not the titles" | motion="chapter question punches in word by word; accent underline draws" | sfx=tick | est="4:49.2-4:52.4 (3 s)"]]
**MEI:** Before you rebuild anything, read what you have.
[[PH photo | id=S27 | family=photo | text="Read the designs, not the titles" | photo="Full-bleed: a magnifying glass over printed lines of code on a desk" | kw="magnifying glass code printout; reviewing code paper" | src="Pexels or Pixabay" | motion="Ken Burns 100 to 108%" | beats=1.5;3.5 | stock="magnifying glass code printout" | fallback="v3 drawn illustration of the same subject in line art, accent colour, slow push-in" | est="4:52.4-4:57.2 (5 s)"]]
A BIRT design is an XML file, so it can be scanned.
[[T12 code | id=S28 | family=slide | text="What to pull from each design" | motion="inventory table types row by row; scripted data set and child query flags turn amber" | beats=1.0;2.5;4.0 | label="Illustrative inventory columns" | lang="text" | est="4:57.2-5:30.8 (34 s)"]]
For each report, record its data sets and their SQL, its parameters, whether it uses scripted data sets, whether it runs a child query per row, which application launches it, and how often it ran last year. Usage tells you what to retire, and the design tells you what each rebuild will cost. A small script can read every design file in an afternoon and fill most of this table, which is far more reliable than asking people which reports they think they use.
[[T09 chart | id=S29 | family=drawn | text="Synthetic example: ninety custom reports" | motion="stacked bar splits: retire 31; keep in BIRT 18; paginated 26; Power BI interactive 15" | beats=1.0;2.0;3.0;4.0 | illustrative=true | tag="Synthetic example" | est="5:30.8-5:50.0 (19 s)"]]
In a synthetic inventory of ninety custom reports, done during a move to Maximo Application Suite, thirty-one hadn't run in a year and were retired. Eighteen were record documents and stayed in BIRT. Twenty-six became paginated reports, and fifteen became interactive Power BI reports on a shared model.
[[T11 risk_heatmap | id=S30 | family=drawn | text="Rebuild effort by trait" | motion="grid fills: scripted data set high; child query per row medium; database-specific SQL medium; simple list low" | beats=1.0;2.0;3.0;4.0 | est="5:50.0-6:21.2 (31 s)"]]
Score each one, so the plan has a cost before anyone starts building. Scripted data sets with logic in JavaScript are the most expensive to rebuild. Child queries per row and database-specific SQL are medium. A simple list on one object is cheap. And move the SQL out of the reports and into views on a replica, owned by the database team, so the new reports don't carry D B two or Oracle dialect into the Microsoft world.

---

## 5. Security by design

[[CW chapter_wipe | id=S31 | chapter=5 | text="Security by design" | hold=0.6 | sfx=whoosh | motion="0.6 s chapter card, this episode's own design: map pin: a pin drops onto a map and the camera zooms to the chapter number; chapter bar updates"]]
[[T03 pip | id=S32 | family=photo | pip=Mei | text="Design it, don't inherit it" | kw="key cabinet hooks; office key box" | main="real stock photo plate, full-bleed, slow Ken Burns: Full-bleed: a key cabinet with labelled hooks, a few keys missing, soft light" | motion="presenter picture-in-picture lower right; main panel animates" | beats=1.0;2.5;4.0 | stock="key cabinet hooks" | fallback="v3 drawn illustration of the same subject in line art, accent colour, slow push-in" | layout_hint="presenter PiP lower left over the photo; chapter question as a caption" | est="6:21.8-6:32.2 (10 s)"]]
**MEI:** Back to the fourteen sites. In the Microsoft world, security has to be designed. The cleanest way is to bring Maximo's own authorisations with the data.
[[T04 architecture | id=S33 | family=drawn | text="The security bridge" | motion="Maximo users, groups and site authorisations flow into a mapping table of login and site; the table filters every report: row-level security in Power BI, a dataset filter in paginated reports" | beats=1.0;2.0;3.0;4.0;5.0 | est="6:32.2-7:03.4 (31 s)"]]
Extract, every night, which login may see which site, from Maximo's users, security groups and site authorisations, including groups that are authorised for all sites. Load it into a mapping table beside the data. Don't rebuild Maximo's security by hand in another tool, because two lists of who can see what will disagree within a month. Then every report filters through it: row-level security in Power BI models, and a filter on the signed-in user in paginated reports.
[[KT kinetic | id=S34 | family=photo | text="One table filters everything." | motion="words punch in on the spoken word; accent underline draws" | sfx=tick | stock="One table filters everything." | fallback="v3 drawn illustration of the same subject in line art, accent colour, slow push-in" | layout_hint="kt_plate: words over a real stock photo plate, slow Ken Burns" | est="7:03.4-7:06.2 (3 s)"]]
One table, maintained by Maximo's own administration.
[[T03 pip | id=S35 | family=drawn | pip=Mei | text="Lose a site, lose it everywhere" | main="timeline: a supervisor loses site 7 in Maximo at 15:00; the nightly mapping runs; next morning site 7 disappears from every report" | motion="presenter picture-in-picture lower right; main panel animates" | beats=1.0;2.0;3.0;4.0 | est="7:06.2-7:27.4 (21 s)"]]
So a supervisor who loses a site in Maximo loses it in every Microsoft report the next morning, with no second list to update and nobody to forget it. Check the mapping table itself every week: logins with no sites at all, and logins with every site, are the two rows worth reading.
[[T12 code | id=S36 | family=slide | text="Who may see which site" | motion="query types; the all-sites branch highlights; result rows show login and site" | beats=1.0;2.5;4.0 | label="Illustrative, read-only; confirm on your release" | lang="sql" | est="7:27.4-7:37.8 (10 s)"]]
The query is short. Join users to their groups, groups to their site authorisations, and add every site for groups flagged as authorised for all sites.
[[T15 challenger | id=S37 | family=drawn | who=[CHALLENGER] | text="Can't we just give each site its own report?" | motion="question card slides in from the right; words appear with the voice; music dips" | beats=1.5;3.5 | est="7:37.8-7:41.0 (3 s)"]]
**[CHALLENGER]:** Can't we just publish one report per site?
[[KT kinetic | id=S38 | family=photo | text="Fourteen copies, fourteen drifts." | motion="words punch in on the spoken word; accent underline draws" | sfx=tick | stock="Fourteen copies, fourteen drifts." | fallback="v3 drawn illustration of the same subject in line art, accent colour, slow push-in" | layout_hint="kt_plate: words over a real stock photo plate, slow Ken Burns" | est="7:41.0-7:44.2 (3 s)"]]
**MEI:** Then you maintain fourteen copies, and they drift.
[[T03 pip | id=S39 | family=drawn | pip=Mei | text="Copies drift" | main="fourteen identical report icons slowly changing colour one by one" | motion="presenter picture-in-picture lower right; main panel animates" | beats=1.0;2.0;3.0;4.0 | est="7:44.2-8:04.2 (20 s)"]]
And you still haven't secured the regional managers, who need several sites but not all of them. Within a year, one site's copy has a fix the others don't, and the regional total no longer matches the sum of the sites. One report, one mapping table, tested as two people.
[[T10 pitfall | id=S40 | family=slide | text="Two more leaks: workspace roles and parameters" | motion="card: a contributor badge sees all fourteen sites; card shakes; flips to 'viewers through an app; filter on the built-in user ID, not a parameter'" | beats=1.5;3.5 | est="8:04.2-8:39.4 (35 s)"]]
[[+ step=2 | text="Admin, member, contributor: no filter"]]
[[+ step=3 | text="Viewer role or an app"]]
[[+ step=4 | text="Built-in user ID, not a parameter"]]
Two more leaks to close while you're here. In Power BI, row-level security only filters people who view. Anyone with an admin, member or contributor role on the workspace can edit the model, so the filter doesn't apply to them. The supervisor you made a contributor to help with testing sees all fourteen sites again. Give readers the viewer role, or share through an app. And in paginated reports, filter on the built-in user ID, never on a parameter, because a parameter is something the user can change.

---

## 6. Context, parameters and speed

[[CW chapter_wipe | id=S41 | chapter=6 | text="Context, parameters and speed" | hold=0.6 | sfx=whoosh | motion="0.6 s chapter card, this episode's own design: map pin: a pin drops onto a map and the camera zooms to the chapter number; chapter bar updates"]]
[[PH photo | id=S42 | family=photo | text="The planner's habit" | photo="Full-bleed: a planner's desk with two monitors and a keyboard, screens showing abstract lists, no faces" | kw="planner desk two monitors; office workstation lists" | src="Pexels or Pixabay" | motion="Ken Burns 100 to 106%" | beats=1.5;3.5 | stock="planner desk two monitors" | fallback="v3 drawn illustration of the same subject in line art, accent colour, slow push-in" | est="8:40.0-8:58.0 (18 s)"]]
**MEI:** Security isn't the only thing BIRT gave you for free. It also gave you context. A user stood on a record, or a filtered list, pressed a button, and got the right report. Users built habits on that, and they'll notice the day it disappears.
[[T04 architecture | id=S43 | family=drawn | text="Rebuilding context" | motion="a Maximo record card shows a link; the link opens a paginated report with the record key passed as a parameter; a second path shows a list filter passed as site and date parameters" | beats=1.0;2.0;3.0;4.0 | est="8:58.0-9:36.4 (38 s)"]]
You can rebuild most of it. For a single record, add a link from the Maximo record to the new report, passing the record's key as a parameter. For lists, translate the common filters into explicit parameters, such as site, status, date range and owner group, instead of a free-form where clause. It's less flexible, and that's healthy, because every parameter can now be tested, documented and secured. Ask the planners which five filters they use every week. In most teams, five parameters cover almost every real use, and the rest were never used at all.
[[KT kinetic | id=S44 | family=photo | text="Parameters you can test." | kw="planner desk two monitors; office workstation lists" | motion="words punch in on the spoken word; accent underline draws" | sfx=tick | stock="planner desk two monitors" | fallback="v3 drawn illustration of the same subject in line art, accent colour, slow push-in" | layout_hint="kt_plate: words over a real stock photo plate, slow Ken Burns" | est="9:36.4-9:40.0 (4 s)"]]
Free text is hard to test. Parameters are easy.
[[T09 chart | id=S45 | family=drawn | text="Synthetic example: month-end run time" | motion="bars: BIRT on the live database 94 seconds at month end; paginated report on a replica view 7 seconds; live database load bar drops to near zero" | beats=1.0;2.5;4.0 | illustrative=true | tag="Synthetic example" | est="9:40.0-10:04.0 (24 s)"]]
And speed changes too. Because the new reports read views on a replica, the month-end crush leaves production alone. In a synthetic example, the slowest contractor pack went from about a minute and a half on the live database to seven seconds on the replica, and planners stopped complaining that saving a job took forever on the first working day.
[[T10 pitfall | id=S46 | family=slide | text="The replica that was a day old" | motion="card: 'report shows yesterday's status'; card shakes; flips to 'print the as-of time; agree the latency per report'" | beats=1.5;3.5 | est="10:04.0-10:21.2 (17 s)"]]
One trade-off to agree in writing. A replica or warehouse is minutes or hours behind production. That's fine for a monthly trend, and wrong for a pick list. Print the as-of time on every page, and agree the acceptable delay report by report.

---

## 7. Prove the numbers

[[CW chapter_wipe | id=S47 | chapter=7 | text="Prove the numbers" | hold=0.6 | sfx=whoosh | motion="0.6 s chapter card, this episode's own design: map pin: a pin drops onto a map and the camera zooms to the chapter number; chapter bar updates"]]
[[T02 presenter | id=S48 | family=drawn | slot=[MEI ON SCREEN] | text="Old and new, side by side" | motion="gentle push-in; AI-presenter label in the corner" | beats=0.5;2.0 | layout_hint="presenter opens the chapter to camera; chapter question as a side caption" | est="10:21.8-10:27.0 (5 s)"]]
**MEI:** Finally, never switch off a BIRT report because the new one looks right.
[[PH photo | id=S49 | family=photo | text="Old and new, side by side" | photo="Full-bleed: two printed reports laid side by side on a table with a ruler across them, numbers unreadable" | kw="comparing two documents; side by side papers ruler" | src="Pexels or Pixabay" | motion="Ken Burns pan from left to right" | beats=1.5;3.5 | stock="comparing two documents" | fallback="v3 drawn illustration of the same subject in line art, accent colour, slow push-in" | est="10:27.0-10:27.8 (1 s)"]]
Prove it.
[[T13 checklist | id=S50 | family=slide | text="Reconciliation before cutover" | items="Same parameters, both reports; Totals match; Row lists match, record by record; Two personas tested; Owner signs" | motion="items tick on the spoken word; progress ring fills" | beats=1.0;2.0;3.0;4.0;5.0 | sfx=tick | est="10:27.8-11:05.0 (37 s)"]]
Run the old and new reports with the same parameters, on the same day, against the same copy of the data. Compare the totals, then the row lists, record by record, because matching totals can hide offsetting errors: one missing work order and one counted twice look perfect in a total. Test as two people, narrow and wide. And have the report's business owner sign the comparison. Keep the signed comparison with the report, because the first time a number is challenged after cutover, it's the only thing that settles the argument quickly.
[[T05 migration_path | id=S51 | family=drawn | text="Cut over in waves" | steps="Wave 1: contractor packs; Wave 2: trends and summaries; Wave 3: remaining paginated; BIRT originals archived" | motion="three waves roll left to right; after each, the matching BIRT cards fade to the archive" | beats=1.0;2.0;3.0;4.0 | est="11:05.0-11:35.8 (31 s)"]]
Then cut over in waves, one audience at a time, starting with contractor packs, because they're the reports most likely to leak data across companies, and archive each BIRT original rather than deleting it, so it can come back if a number is questioned. Then set a date to retire the comparison itself. After two clean monthly runs side by side, the BIRT schedule is switched off, so nobody keeps reading the old report out of habit.

---

## 8. Close

[[CW chapter_wipe | id=S52 | chapter=8 | text="Close" | hold=0.6 | sfx=whoosh | motion="0.6 s chapter card, this episode's own design: map pin: a pin drops onto a map and the camera zooms to the chapter number; chapter bar updates"]]
[[T13 checklist | id=S53 | family=slide | text="Four for the migration plan" | motion="version-1-style checklist slide: four boxes enter one by one and tick on the spoken word" | beats=1.0;2.0;3.0;4.0 | sfx=tick | est="11:36.4-12:00.4 (24 s)"]]
**MEI:** Four things to carry into your migration plan. Keep record documents in BIRT, and move what benefits. Plan for twenty thirty-three: SQL Server Reporting Services twenty twenty-two is the last version, and Report Server comes with sequel server twenty twenty-five. Bring Maximo's site authorisations with the data. And reconcile record by record, as two people, before you switch anything off.
[[T03 pip | id=S54 | family=photo | pip=Mei | text="Article: inventory sheet, security mapping SQL, reconciliation checklist" | kw="desk laptop notebook" | main="real stock photo plate (desk with laptop and notebook, slow Ken Burns); article title card over it" | motion="presenter picture-in-picture lower right; main panel animates" | beats=1.0;2.5;4.0 | stock="desk laptop notebook" | fallback="v3 drawn illustration of the same subject in line art, accent colour, slow push-in" | est="12:00.4-12:14.0 (14 s)"]]
The article on the Sky Tecks website has the inventory sheet, the security mapping query and the reconciliation checklist. Next, Start Centers, and why they can't tell you what the backlog was last Tuesday.
[[EC end_card | id=S55 | family=drawn | text="Flavio Negri, Director and Chief Architect, SCAITECHS LTD" | motion="end card elements slide in staggered; music rises after the last word" | beats=1.5;3.5 | disclaimer="General information only. Examples are synthetic. Confirm product lifecycle and licensing with Microsoft and IBM. SCAITECHS LTD accepts no responsibility for errors in calculations, information or advice." | ai_notice="Mei is an AI-generated presenter. The voice is synthetic." | next="From Start Centers to Power BI: what the backlog was last Tuesday" | style="end card in this episode's motif: map pin" | est="12:14.0-12:20.8 (7 s)"]]
**NARRATION:** Thanks for watching. The presenter and voice are AI-generated. Test every migrated report as two different people.

---

## Data payloads (YAML, keyed by scene id)

```yaml
data:
  S15: {layers: ["Keep in BIRT: work packs from the current list, barcodes, signatures", "Move: trends, cross-site summaries", "Move: contractor packs", "Move: anything joining another system"]}
  S21: {layers: ["Power BI interactive (service)", "Paginated reports (Power BI service)", "SQL Server Reporting Services (on premises)", "Power BI Report Server (on premises, interactive + paginated)"]}
  S22: {stages: ["SSRS 2022: last version", "Supported to 11 Jan 2033", "SQL SERVER 2025: Power BI Report Server is the default", "All paid editions, no Software Assurance needed (2022 and earlier: Enterprise + SA)"]}
  S28:
    code: |
      report | app | data sets | scripted? | child query per row? | parameters | runs (12 m) | target
      WOPACK | WOTRACK | 3 | yes | yes | where | 4,210 | keep in BIRT
      PMCOMP | PM      | 1 | no  | no  | site, dates | 380 | Power BI
  S29: {bars: [{label: "Retired (no runs in 12 months)", value: 31}, {label: "Kept in BIRT (record documents)", value: 18}, {label: "Paginated", value: 26}, {label: "Power BI interactive", value: 15}], note: "sum 90; synthetic"}
  S30: {risks: [{trait: "Scripted data set (JavaScript logic)", effort: high, level: 5}, {trait: "Child query per row", effort: medium, level: 3}, {trait: "Database-specific SQL", effort: medium, level: 3}, {trait: "Simple list on one object", effort: low, level: 1}]}
  S33: {layers: ["Maximo: users, security groups, site authorisations", "Nightly mapping table: login, site", "Power BI: row-level security", "Paginated: filter on the signed-in user"]}
  S36:
    code: |
      -- read-only: which login may see which site (illustrative; confirm on your release)
      SELECT mu.loginid, sa.siteid
      FROM maxuser mu
      JOIN groupuser gu ON gu.userid = mu.userid
      JOIN siteauth  sa ON sa.groupname = gu.groupname
      UNION
      SELECT mu.loginid, s.siteid
      FROM maxuser mu
      JOIN groupuser gu ON gu.userid = mu.userid
      JOIN maxgroup  g  ON g.groupname = gu.groupname AND g.authallsites = 1
      CROSS JOIN site s
  S43: {layers: ["Record link: key passed as a parameter", "List filters translated to explicit parameters (site, status, dates, owner group)", "Every parameter testable"]}
  S45: {bars: [{label: "BIRT on live database, month end", value: "94 s", colour: red}, {label: "Paginated on replica view", value: "7 s", colour: green}], note: "synthetic"}
  S50: {items: ["Same parameters on both reports", "Totals match", "Row lists match, record by record", "Two personas tested (narrow and wide)", "Business owner signs"]}
  S51: {stages: ["Wave 1: contractor packs", "Wave 2: trends and summaries", "Wave 3: remaining paginated reports", "BIRT originals archived, not deleted"]}
```

## Pre-gate self-check (tools/build.py, before recording)

| Rule | Need | This file | Result |
|---|---|---|---|
| Runtime incl. wipes and 20 s end card | 12:00-14:30 (cap 15:00) | 12:40.8 | PASS |
| Hook scene first, speech in 5 s | hook_burst first | hook_burst | PASS |
| Title slide in intro | >= 1 | 1 | PASS |
| Roadmap (timeline in chapter 0/0B) | True | True | PASS |
| Numbered chapters | >= 3 | 7 | PASS |
| Photo / B-roll with Ken Burns (+hook) | >= 6 | 6 | PASS |
| Building diagrams (architecture / migration_path, >= 3 events) | >= 4 | 6 | PASS |
| Animated charts or counters (chart, metric, checklist, heatmap) | >= 3 | 5 | PASS |
| Kinetic typography | >= 6 | 8 | PASS |
| Challenger cards | >= 2 | 2 | PASS |
| Presenter / PiP moments | >= 2 | 10 | PASS |
| Distinct layout templates | >= 8 | 17 | PASS |
| Same template twice in a row | 0 | 0 | PASS |
| Illustration scenes with motion (photo/B-roll, hook, drawn diagrams) | >= 6 | 12 | PASS |
| Recap (presenter/pip in Close) | True | True | PASS |
| End card with teaser | True | True | PASS |
| Lower thirds | >= 1 | 1 | PASS |
| Longest gap between visual events (est.) | <= 12 s (target 6) | 9.2 s (S22) | PASS |
| Mean time between visual changes (est.) | <= 6 s | 4.2 s | PASS |
| Kinetic scenes <= 6 words and <= 6 s | 0 over | 0 | PASS |
| YAML payload parses | True | True | PASS |
| Addendum: photo/B-roll scenes (family photo) | >= 8 | 14 | PASS |
| Addendum: version-1-style animated slides (family slide) | >= 6 | 11 | PASS |
| Addendum: never more than 2 scenes in a row from one family | 0 runs of 3 | 0 | PASS |

The engine gate (tools/gate_v3.py) can only run on shots.json after narration is recorded and rendered; this table predicts it from the cues.
