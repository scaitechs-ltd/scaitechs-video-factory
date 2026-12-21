---
episode: MAS92_Ep02
series: Moving to Maximo Application Suite 9.2
source_script: MAS92_Ep02_Script_v2.2.md | 1Fz32qJjMJXv66t4x62cMjcsmW6QkcU84 | v2.2
pack_version: v1.3
supersedes: MAS92_Ep02_Publish_v1.2.md
scene_plan: MAS92_Ep02_SceneCues_v3.1.md | 1JvNL5WYg6JLXMeZD2bA1bS4ly7Fh8fv4
change: episode numbering removed (Flavio decision 20 Dec)
date: 2026-12-21
author: Flavio Negri
clearance: public
---
# MAS92_Ep02 publishing pack

## YouTube title
Moving BIRT and Cognos Reports to DB2: A SQL Dialect Cookbook for ORACLE and SQL SERVER

## YouTube description
The worst reports don't fail: they run and return the wrong rows.
This cookbook shows how to move BIRT data sets and Cognos reports written for ORACLE or SQL SERVER to portable SQL that runs correctly on DB2.

What you will learn:
- Why DB2 compatibility settings are no substitute for portable SQL
- Side-by-side fixes for nulls, CASE, strings, dates, outer joins and row limits
- Where the SQL sits inside a Maximo BIRT report
- The four layers to move in Cognos Analytics on Maximo data
- A library-level workflow that fixes saved queries as well as reports
- How to diff every report on a frozen snapshot before business users see it

Topic page: https://www.scaitechs.com/videos/

Disclaimer: general information only, not professional advice. SCAITECHS LTD accepts no responsibility for errors, calculations, information or advice in this video or the article. Check every step against your own release, licences and vendor documentation.
All companies, people, sites and figures in examples are synthetic.
Presenters are AI-generated.
IBM Maximo, Maximo Application Suite, DB2 and IBM Cognos Analytics are IBM products; Eclipse BIRT is an Eclipse Foundation project; SCAITECHS LTD is independent of these vendors.

## Chapters (provisional, from the scene plan v3.1 est stamps at 145 words a minute; the factory's measured times override these; title card merged into the first chapter because YouTube needs at least 10 s per chapter)
00:00 Why reports break quietly
01:22 Compatibility mode is not the answer
02:34 Nulls, CASE and strings
04:10 Dates and durations
05:38 Joins and row limits
06:54 Inside a Maximo BIRT report
08:11 Before and after, one report
09:27 Cognos, four layers to move
10:35 The library workflow
11:57 Three synthetic scenarios
13:22 Close

## Tags
BIRT, Cognos Analytics, DB2, ORACLE to DB2, SQL SERVER to DB2, Maximo reports, IBM Maximo, Maximo Application Suite 9.2, SQL dialect, report migration, Maximo 7.6.1.2, EAM reporting

## Playlist
Moving to Maximo Application Suite 9.2

## Thumbnail
- Main text: BIRT and Cognos to DB2
- Secondary line: A SQL dialect cookbook for Maximo reports
- Colour theme: Maximo/Maximo Application Suite blue

## Website
- Topic page: Moving to Maximo Application Suite 9.2
- Article slug: moving-birt-and-cognos-reports-to-db2-a-sql-dialect-cookbook-for-oracle-and-sql-server

## LinkedIn post: personal profile (Flavio Negri)
The report that worries me most in a database move is not the one that fails. It is the one that runs and returns the wrong rows.

This episode is a cookbook for moving BIRT data sets and Cognos reports from ORACLE and SQL SERVER to DB2: nulls, CASE, strings, dates, outer joins and row limits side by side, plus where the SQL actually lives inside a Maximo BIRT report.

My one rule: never accept "it ran" as proof. Diff every report on a frozen snapshot before business users see it.

Reel: {{REEL_URL}}
Full video and cookbook: {{VIDEO_PAGE_URL}}

#IBMMaximo #BIRT #Cognos #DB2 #Reporting

## LinkedIn post: company page (SCAITECHS LTD)
When Maximo moves to DB2, reports rarely crash. More often they run and return different totals.

This episode of our series is a practical SQL dialect cookbook for BIRT and Cognos Analytics: why compatibility settings are not the answer, the constructs that change between ORACLE, SQL SERVER and DB2, a library-level workflow for fixing reports and saved queries, and three synthetic scenarios.

Reel: {{REEL_URL}}
Video and cookbook: {{VIDEO_PAGE_URL}}

#IBMMaximo #BIRT #CognosAnalytics #DB2 #MaximoApplicationSuite

## Checks
- character counts: title 87 / description 1041 / personal post 591 / company post 518
- tags: 12 tags, 181 characters; chapters: 12
- confidentiality: PASS
- QA v1.1 (independent QA, 20 Dec 2026): source moved to newest script MAS92_Ep02_Script_v2.1.md (created after v1); chapters re-estimated from its chapter plan; numbers and claims re-checked against it
- peer review P4 (2026-12-21): vendor line added; chapters re-timed from the scene plan v3.1; title 87 characters, description 1220 characters (YouTube limits 100 / 5,000)
