---
clearance: public
title: NT19 short and reel scripts v1.1
episode: NT19
presenter: Mei
voice: Gemini Aoede (Gemini Flash TTS, free tier)
source_script: NT19_BIRT_vs_Cognos_in_Maximo_Script_v1.1.md | 1v0PUfoImkpVSGzX1ANWp-6f09S1OpdRv
source_mode: new
version: v1.1
supersedes: NT19_ShortReel_v1.md (J07_SHORTS_REELS_v1)
author: Flavio Negri
date: 2026-12-21
end_card_disclaimer: General information only, not professional advice. SCAITECHS LTD accepts no responsibility for errors, calculations, information or advice. All companies, people, sites and figures are synthetic.
challengers: none in these cut-downs; if added, write [FRENCH CHALLENGER] or [SPANISH CHALLENGER] only
---
# BIRT vs Cognos in Maximo: Which Report Belongs Where

## SHORT
PRESENTER: Mei
HOOK: BIRT for the record, and BI for the trend.
NARRATION:
I'm Mei, the Academy's AI presenter for data, analytics and reporting. Every Maximo programme has the same meeting, where someone asks whether reports belong in BIRT or in IBM Cognos Analytics. The honest answer is that the two tools were never meant to compete. BIRT is the operational engine inside Maximo, while Cognos is a platform beside it, and trouble starts when one tool is forced to do the other's job.
BIRT reports are registered in Report Administration and attached to applications such as Work Order Tracking. When a user runs a report from a list, Maximo passes the current query in, which makes BIRT feel native. The catch is that a BIRT report usually runs against the live database, in the same server that serves your users. Its most common problem is the child query per row, where fifty work orders mean fifty extra queries.
Cognos reads data through a published model, and it shines at governed definitions, scheduling, bursting, dashboards with drill-down, and mixing Maximo with other data, often on a replica. It also brings another platform to patch, license and staff.
Take one synthetic requirement: planned maintenance completion by site and month. In BIRT it is one aggregate query that runs in seconds for one site. When the business asks for all sites, three years, asset classes and contractors with drill-through, model it once in Cognos. Neither works until you agree the definitions, such as whether due means the target completion date or the scheduled finish.
Mature estates use both, with clear ownership. A dashboard tile says thirty-seven late PMs, and a drill-through lists all thirty-seven, each linked back to the record in Maximo.
In one synthetic university, forty of three hundred and ten registered reports accounted for almost every run, so it retired a hundred and eighty.
In the full video I go through the side-by-side builds, five pitfalls and the decision checklist.
SCREEN: code2
HEADING: Which report belongs where
- BIRT | Operational documents on live data | the operational engine inside Maximo
- Cognos | Governed trends on a model | a platform beside it

## REEL
PRESENTER: Mei
HOOK: Fifty work orders, fifty extra queries.
NARRATION:
I'm Mei, and this is a report problem that catches many Maximo estates. A BIRT report lists fifty work orders, and for each one it runs a separate child query to fetch the tasks. That means fifty extra queries, against the live database, in the same server that is serving your users. At month-end, with many people running reports at once, the whole system slows down. The fix is to collapse the child queries into one joined data set and group the results in the table. I cover when a report belongs in BIRT and when it belongs in Cognos in the full video, so watch that next.
SCREEN: code2
HEADING: One query, not fifty
- Per row | Fifty work orders, fifty queries | fifty extra queries
- Joined | One data set, grouped in the table | one joined data set

## PRONUNCIATION
TERM | spoken as
Mei | May
SCAITECHS | Sky Tecks
BIRT | burt
Cognos | cog-noss
AI | A I
Report Administration | report administration
PMs | P Ms

## CHANGES (peer review P4, 2026-12-21)
- Source script moved to NT19_BIRT_vs_Cognos_in_Maximo_Script_v1.1.md
- IBM Cognos Analytics named in full on first mention
- Reel: presenter no longer claims personal experience
