---
clearance: public
title: NT23 short and reel scripts v1.1
episode: NT23
presenter: Mei
voice: Gemini Aoede (Gemini Flash TTS, free tier)
source_script: NT23_Script_v1.1.md | 1moxFVRewqOlpO9c2tb3KB4OfOIOPUgXN
source_mode: adapted from R01 SHORT/REEL
version: v1.1
supersedes: NT23_ShortReel_v1.md (J07_SHORTS_REELS_v1)
author: Flavio Negri
date: 2026-12-21
end_card_disclaimer: General information only, not professional advice. SCAITECHS LTD accepts no responsibility for errors, calculations, information or advice. All companies, people, sites and figures are synthetic.
challengers: none in these cut-downs; if added, write [FRENCH CHALLENGER] or [SPANISH CHALLENGER] only
---
# From Start Centers to Microsoft Power BI: Moving IBM Maximo Operational Dashboards

## SHORT
PRESENTER: Mei
HOOK: Your Start Center already gives you two things Power BI does not.
NARRATION:
I'm Mei, the Academy's AI presenter for data, analytics and reporting. Many Maximo estates want to move their Start Center dashboards to Microsoft Power BI. It is a fair idea, but moving everything is a downgrade, because Start Centers do two things Power BI does not do natively. They are inside the transaction, so a supervisor clicks a row and the work order opens. And they inherit Maximo security, because a result set runs as the logged-in user.
So decide portlet by portlet, not template by template. If people act on the rows, keep the portlet in Maximo. If someone needs a trend, a comparison or a cross-system view, or the readers never log in to Maximo, move the measure to Power BI. If a portlet is used both ways, split it into a lean action list in Maximo and the count and trend in Power BI. And retire the duplicates, the broken queries and the portlets nobody has opened in months.
The hard part is not Power BI. It is agreeing what overdue means, once. Write a measure definition card, map statuses through the synonym domain so local synonyms are included, and turn the definition into a read-only reference query that becomes the test oracle. Keep that definition in version control, with one named owner who signs it.
On the Power BI side, use a reporting copy, not production. Build dynamic row-level security from Maximo site authorisations and test it as a real Viewer, because row-level security does not apply to workspace editors. Add a link back to Maximo on every detail table, and start a daily snapshot on day one, because history cannot be recreated.
Finally, reconcile at work order level, never only on totals, and run in parallel through a month end before you switch off a portlet. In one synthetic estate, the first comparison showed four hundred and twelve overdue in Power BI against three hundred and eighty-nine in the old KPI, and the key-level check explained every difference.
In the full video I walk through the method, the reference query and the reconciliation.
SCREEN: cards
HEADING: Start Centers to Power BI
- Keep action lists | Supervisors act on rows inside Maximo | keep the portlet in Maximo
- One definition | A reference query as the test oracle | agreeing what overdue means, once
- Test as a Viewer | Row-level security skips workspace editors | test it as a real Viewer

## REEL
PRESENTER: Mei
HOOK: Moving every Start Center to Power BI is a downgrade.
NARRATION:
I'm Mei, and this is the first thing to know before moving Start Centers to Power BI. Start Centers do two things Power BI does not do natively. A supervisor clicks a row and the work order opens, and every result set runs with the user's own Maximo security. So decide portlet by portlet. Action lists stay in Maximo, while counts, trends and cross-system views move to Power BI. Agree one definition of overdue, test Power BI against it at work order level, and start a daily snapshot on day one, because history cannot be recreated later. Every example I use is synthetic. I cover the whole method in the full video, so watch that next.
SCREEN: cards
HEADING: Decide per portlet
- Stay in Maximo | Action lists people work from | Action lists stay in Maximo
- Move to Power BI | Counts, trends and cross-system views | cross-system views move to Power BI

## PRONUNCIATION
TERM | spoken as
SCAITECHS | Sky Tecks
AI | A I
IBM | I B M
Power BI | Power B I
Microsoft Power BI | Microsoft Power B I
KPI | K P I

## CHANGES (peer review P4, 2026-12-21)
- Reel: presenter no longer claims personal experience
- Source script moved to NT23_Script_v1.1.md
