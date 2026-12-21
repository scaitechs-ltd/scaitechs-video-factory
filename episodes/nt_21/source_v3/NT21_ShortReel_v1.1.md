---
clearance: public
title: NT21 short and reel scripts v1.1
episode: NT21
presenter: Mei
voice: Gemini Aoede (Gemini Flash TTS, free tier)
source_script: NT21_Migrating_BIRT_to_Power_BI_and_SSRS_Script_v1.1.md | 1sE29MSmibip39RRqpVRUbXZyhkULVImH
source_mode: new
version: v1.1
supersedes: NT21_ShortReel_v1.md (J07_SHORTS_REELS_v1)
author: Flavio Negri
date: 2026-12-21
end_card_disclaimer: General information only, not professional advice. SCAITECHS LTD accepts no responsibility for errors, calculations, information or advice. All companies, people, sites and figures are synthetic.
challengers: none in these cut-downs; if added, write [FRENCH CHALLENGER] or [SPANISH CHALLENGER] only
---
# Migrating BIRT Reports to Power BI and SQL Server Reporting Services

## SHORT
PRESENTER: Mei
HOOK: There is no faithful converter, so rebuild your BIRT reports, guided by the originals.
NARRATION:
I'm Mei, the Academy's AI presenter for data, analytics and reporting. BIRT reports inside Maximo work, but there are good reasons to move many of them to Microsoft tools, and good reasons to leave some alone. A work pack printed from the user's current list, with barcodes and signatures, is very hard to beat in BIRT. And there is no tool that converts Maximo report designs faithfully, so plan a rebuild guided by the original.
There are four Microsoft destinations, from Power BI interactive reports to paginated reports. Microsoft has said that SQL Server Reporting Services 2022 is the last version, so confirm the support dates and write your reports as RDL, which runs on the report servers and, with some limits, in the Power BI service. Custom fonts are one of those limits, which matters because many BIRT reports print barcodes with a font.
The biggest functional loss is the where parameter. In Maximo, a list report inherits the user's current query, so for each report you must decide how the selection arrives, usually through parameters for site, status, dates and crew. The second loss is quieter and more dangerous, because BIRT data sets usually inherit site restrictions from the Maximo session. Rebuild that security on purpose, and test it as each role, not as an administrator.
Never migrate a report nobody runs. Use the report usage log, name an owner for each report, and classify everything before you write a query.
When translating, collapse per-row child queries into one joined dataset. In one synthetic asset register, two hundred small queries became one, and fourteen minutes became under one.
Then reconcile old and new against the same frozen data, key by key, and switch the old report off after one or two cycles.
In the full video I go through the targets, the translation traps and three synthetic scenarios.
SCREEN: flow
HEADING: Rebuild, do not convert
- Selection | Parameters replace the inherited query | how the selection arrives
- Security | Rebuilt and tested per role | test it as each role
- Switch off | Old report retired after parallel run | switch the old report off

## REEL
PRESENTER: Mei
HOOK: The new report worked perfectly, and showed every site to everyone.
NARRATION:
I'm Mei, and this is the first problem to check when BIRT reports move to Power BI or paginated reports. In Maximo, a BIRT data set usually inherits site restrictions from the user's session, so people only see their own sites without anyone designing it. Microsoft tools do not inherit that. Rebuild a report faithfully, test it as an administrator, and it looks perfect, while every user can now see every site. So design the security on purpose, with row-level security or a user-to-site mapping, and test it as each role. I cover the full migration method in the full video, so watch that next.
SCREEN: check
HEADING: Security does not migrate
- Inherited | Sites restricted by the Maximo session | inherits site restrictions
- Rebuilt | Row-level security, tested per role | test it as each role

## PRONUNCIATION
TERM | spoken as
Mei | May
SCAITECHS | Sky Tecks
SQL SERVER | sequel server
SQL | sequel
Power BI | Power B I
BIRT | burt
AI | A I
RDL | R D L
SQL Server Reporting Services | sequel server reporting services

## CHANGES (peer review P4, 2026-12-21)
- Source script moved to NT21_Migrating_BIRT_to_Power_BI_and_SSRS_Script_v1.1.md
- Microsoft product title kept in title case: SQL Server Reporting Services
- Reel: presenter no longer claims personal experience
