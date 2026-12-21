---
episode: NT21
series: Reporting and Analytics
source_script: NT21_Migrating_BIRT_to_Power_BI_and_SSRS_Script_v1.1.md | 1sE29MSmibip39RRqpVRUbXZyhkULVImH | v1.1
pack_version: v1.1
supersedes: NT21_Publish_v1.md
scene_plan: NT21_SceneCues_v3.1.md | 1fiG8kUovjy3QTlyI4aeCdgJjuciZmYW6
date: 2026-12-21
author: Flavio Negri
clearance: public
---
# NT21 publishing pack

## YouTube title
Migrating Maximo BIRT Reports to Power BI and SQL Server Reporting Services

## YouTube description
How to move Maximo BIRT reports to Power BI, paginated reports, SQL Server Reporting Services and Power BI Report Server: what to move, what to leave, and how to rebuild without losing selection or security.
All data, SQL and scenarios are synthetic.

What you will learn
- The four Microsoft targets and what the Reporting Services consolidation means
- Replacing the Maximo where clause and site security in RDL reports
- Inventory and classify reports from usage before migrating any
- Translating data sets and expressions, including IIF and date traps
- Reconciling at the lowest grain and switching the old report off

Topic page: https://www.scaitechs.com/videos/

Disclaimer: general information only, not professional advice. SCAITECHS LTD accepts no responsibility for errors, calculations, information or advice in this video or the article. Check every step against your own release, licences and vendor documentation.
All companies, people, sites and figures in examples are synthetic.
Presenters are AI-generated.
IBM Maximo, Maximo Application Suite and IBM Cognos Analytics are IBM products; Eclipse BIRT is an Eclipse Foundation project; Microsoft Power BI and SQL Server Reporting Services are Microsoft products; SCAITECHS LTD is independent of these vendors.

## Chapters (provisional, from the scene plan v3.1 est stamps at 145 words a minute; the factory's measured times override these; title card merged into the first chapter because YouTube needs at least 10 s per chapter)
00:00 Why move, and what not to move
01:06 Four Microsoft targets
02:55 What you lose: the where clause and security
04:17 Inventory and classify
05:27 Translating data sets and expressions
07:14 Reconcile, deploy, switch off
08:24 Three synthetic scenarios
09:11 Migration checklist
09:41 Close and end card

## Tags
BIRT, Power BI, SSRS, SQL Server Reporting Services, Power BI Report Server, paginated reports, RDL, IBM Maximo, Maximo Application Suite, report migration, row-level security, DAX, EAM reporting

## Playlist
Reporting and Analytics

## Thumbnail
- Main text: BIRT to Power BI
- Secondary line: Rebuild, do not convert: selection and security
- Colour theme: Power BI dark yellow

## Website
- Topic page: Reporting and Analytics
- Article slug: migrating-birt-reports-to-power-bi-and-ssrs

## LinkedIn post: personal profile (Flavio Negri)
There is no faithful one-click converter from Maximo BIRT designs to Microsoft reports. Plan a rebuild, and treat that as good news: a straight conversion would keep every old problem.

My one concrete takeaway: a BIRT report inherits the user's site restrictions; an RDL report on a service account does not. Unless you design security, every user sees every site. Test it as each role, never as an administrator.

The new episode covers the four Microsoft targets, usage-based inventory, expression traps, reconciliation and switching the old report off. Synthetic examples only.

Reel: {{REEL_URL}}
Video and article: {{VIDEO_PAGE_URL}}

#PowerBI #IBMMaximo #BIRT #Reporting

## LinkedIn post: company page (SCAITECHS LTD)
New in SCAITECHS Academy: migrating Maximo BIRT reports to Power BI and SQL Server Reporting Services.

We cover the four Microsoft targets and the Reporting Services consolidation, how to replace the Maximo where clause and site security, inventory and classification from usage data, translating data sets and expressions, reconciliation at the lowest grain, and retiring the original report. Three synthetic scenarios and a wave checklist close the episode.

Watch the reel: {{REEL_URL}}
Video and full article: {{VIDEO_PAGE_URL}}

Examples are synthetic. General information only.

#PowerBI #ReportMigration #EAM #Maximo

## Checks
- character counts: title 75 / description 1027 / personal post 677 / company post 624 (tags 13, 195 characters)
- confidentiality: PASS (synthetic examples only; no clients, employers, sites, contracts, report codes or engagement dates)
- peer review P4 (2026-12-21): vendor line added; Microsoft product title SQL Server Reporting Services in title case in the title, description, tags and company post; chapters re-timed from the scene plan v3.1; title 75 characters, description 1278 characters (YouTube limits 100 / 5,000)
