---
clearance: public
title: EVO_Ep08 short and reel scripts v1.1
episode: EVO_Ep08
presenter: Mei
voice: Gemini Aoede (Gemini Flash TTS, free tier)
source_script: EVO_Ep08_Script_v2.1.md | 1Rb70j1EZZJ2NLe1wF6jWQGKpTq3nifRb
source_mode: new
version: v1.1
supersedes: EVO_Ep08_ShortReel_v1.md (J07_SHORTS_REELS_v1)
author: Flavio Negri
date: 2026-12-21
end_card_disclaimer: General information only, not professional advice. SCAITECHS LTD accepts no responsibility for errors, calculations, information or advice. All companies, people, sites and figures are synthetic. SCAITECHS LTD is not affiliated with MRI Software.
challengers: none in these cut-downs; if added, write [FRENCH CHALLENGER] or [SPANISH CHALLENGER] only
---
# A Microsoft Power BI Technician Dashboard for MRI Evolution Users

## SHORT
PRESENTER: Mei
HOOK: Validate your measures by hand before any engineer sees the dashboard.
NARRATION:
I'm Mei, the Academy's AI presenter for data, analytics and reporting. A mobile app is built for doing one job at a time, but engineers and supervisors also ask questions across many jobs. A Microsoft Power BI technician dashboard can answer them, alongside the app and never instead of it, and one rule comes first: the dashboard is read-only.
Check the built-in options before you build anything. MRI Software's public material on MRI Evolution version seven mentions MRI Agora Insights dashboards and the MRI Agora assistant, so if they meet your engineers' needs within your licence, use them.
If you do build, start from questions and definitions. Our synthetic team of thirty-eight engineers produced seven questions in workshops, and every measure was defined on one page before anyone opened Power BI Desktop. For example, overdue means open, with the target date before today.
Then plan the data route and the refresh arithmetic. Public listings describe grid exports and documented web services, and Microsoft documents a limited number of scheduled refreshes a day on shared capacity. That is fine for planning, but not for emergencies.
Use a star-shaped model, with one jobs fact table at one row per job. Keep the measures short, and work every answer out by hand on a small frozen set of eleven synthetic jobs before publishing. Remember that today and now run on UTC in the Power BI service, so a report opened just after midnight in summer can still think it is yesterday.
Row-level security filters the engineers table to the person signed in, and the relationship carries that filter to their jobs. Test every role before publishing, and remember that it applies to viewers only. Show team averages from a small pre-aggregated table, so no engineer sees a named colleague's figures.
Put the most important visuals at the top of each phone page.
In the full video I go through the model, the measures and the four-week pilot.
SCREEN: flow
HEADING: A dashboard engineers trust
- Definitions | One page before any visual | defined on one page
- Validate | Hand-check eleven synthetic jobs | work every answer out by hand
- Security | Row-level, tested per role | Row-level security filters

## REEL
PRESENTER: Mei
HOOK: At half past midnight, your report still thinks it is yesterday.
NARRATION:
I'm Mei, and this is a report problem that catches many Microsoft Power BI dashboards for field teams. In the Power BI service, today and now run on UTC. In British summer time, a report opened at half past midnight still thinks it is yesterday. Overdue counts and due today lists quietly shift, and an engineer starting an early shift sees the wrong work. So convert timestamps to local time in staging, and test your measures by hand against a small frozen set of jobs before anyone relies on them. I cover the full technician dashboard in the full video, so watch that next.
SCREEN: code2
HEADING: UTC or local time?
- Service | Today and now run on UTC | run on UTC
- Staging | Convert to local time first | convert timestamps to local time

## PRONUNCIATION
TERM | spoken as
Mei | May
SCAITECHS | Sky Tecks
Microsoft Power BI | Microsoft Power B I
Power BI | Power B I
AI | A I
MRI Evolution | M R I Evolution
MRI Software | M R I Software
Power BI Desktop | power B I desktop
UTC | U T C

## CHANGES (peer review P4, 2026-12-21)
- MRI Agora assistant named as MRI's public material names it
- Reel: presenter no longer claims personal experience; time-zone fix aligned to the long script (convert in staging)
- Source script moved to EVO_Ep08_Script_v2.1.md
