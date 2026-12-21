---
clearance: public
title: NT20 short and reel scripts v1.1
episode: NT20
presenter: Mei
voice: Gemini Aoede (Gemini Flash TTS, free tier)
source_script: NT20_Cognos_vs_Power_BI_Script_v1.1.md | 1ONzUnGiFqlVEnghx3n-mu5v6lVa0yPIQ
source_mode: new
version: v1.1
supersedes: NT20_ShortReel_v1.md (J07_SHORTS_REELS_v1)
author: Flavio Negri
date: 2026-12-21
end_card_disclaimer: General information only, not professional advice. SCAITECHS LTD accepts no responsibility for errors, calculations, information or advice. All companies, people, sites and figures are synthetic.
challengers: none in these cut-downs; if added, write [FRENCH CHALLENGER] or [SPANISH CHALLENGER] only
---
# Cognos vs Power BI: Choosing a Reporting Platform for Maximo and CAFM

## SHORT
PRESENTER: Mei
HOOK: Cognos or Power BI is rarely a question about charts.
NARRATION:
I'm Mei, the Academy's AI presenter for data, analytics and reporting. When a maintenance team asks whether to use IBM Cognos Analytics or Microsoft Power BI, it is rarely asking about charts. The real questions are where the data lives, who builds and owns the model, how reports reach hundreds of people, what licences cost over five years, and which skills you can hire and keep.
IBM positions Cognos Analytics as the enterprise reporting companion to Maximo, with precise authored reports, a governed model, and mature scheduling and bursting. Power BI brings interactive reports, paginated reports for print-ready output, and licensing per user or per capacity. Check the current licensing rules for free viewers before you count anyone as free.
Whichever tool you choose, do not mirror the EAM schema. A Maximo work order carries well over a hundred attributes, so build a thin reporting view owned by the database team, and import from a replica or a warehouse rather than the live system.
Then write the definitions down before any tool opens. In a synthetic dashboard for planned maintenance compliance, reactive response and backlog, each definition becomes a measure in Power BI or a calculation in Cognos. Reconcile at the lowest grain, work order by work order, because two wrong numbers can average out to the right one.
The PDF problem is where the platforms differ most. Cognos treats scheduled, burst, paginated output as a core feature, while Power BI splits interactive and paginated reports. If more than a third of your estate is a PDF to a distribution list, weight that heavily.
Never compare list prices alone. One synthetic organisation counted Power BI as free, then found that four hundred frontline viewers needed capacity.
Build the warehouse and the metric dictionary first, so the tool decision becomes reversible.
In the full video I go through the dashboard built both ways and three synthetic scenarios.
SCREEN: check
HEADING: Decide on data, not demos
- Reporting view | Thin, owned, never the raw schema | do not mirror the EAM schema
- Definitions | Written before any tool opens | write the definitions down
- Distribution | Weight the PDF workload | The PDF problem

## REEL
PRESENTER: Mei
HOOK: Power BI was free, until four hundred viewers needed capacity.
NARRATION:
I'm Mei, and this is the reporting cost to check first. In one synthetic organisation, the team counted Microsoft Power BI as free, because its Microsoft licences already included Pro for office staff. Then it planned to share maintenance dashboards with four hundred frontline viewers who had no paid licence. Free viewers need suitable capacity, so the cheap option suddenly needed a capacity budget. Never compare list prices alone. Build a five-year view of authors, viewers, hosting, connectivity and skills, and check current licensing for your tenant. I compare Cognos and Power BI properly in the full video, so watch that next.
SCREEN: cards
HEADING: Count every viewer
- Viewers | Four hundred without a paid licence | four hundred frontline viewers
- Five years | Authors, viewers, hosting, skills | a five-year view

## PRONUNCIATION
TERM | spoken as
Mei | May
SCAITECHS | Sky Tecks
EAM | E A M
Microsoft Power BI | Microsoft Power B I
Power BI | Power B I
Cognos | cog-noss
AI | A I
IBM | I B M
Cognos Analytics | cog-noss analytics
PDF | P D F

## CHANGES (peer review P4, 2026-12-21)
- Source script moved to NT20_Cognos_vs_Power_BI_Script_v1.1.md
- IBM Cognos Analytics named in full on first mention
- Reel: presenter no longer claims personal experience
