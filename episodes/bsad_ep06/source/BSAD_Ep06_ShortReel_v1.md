---
clearance: public
title: BSAD_Ep06 short and reel scripts v1.0
episode: BSAD_Ep06
presenter: Ada
voice: open decision for slide narration (on-camera HeyGen voice, never cloned)
source_script: BSAD_Ep06_Script_v2.1.md | 1KglzXRaMrdHNz36Nvp0Vg0eIWYKTND3h
source_mode: adapted from R01 SHORT/REEL
version: v1.0
author: Flavio Negri
date: 2026-12-20
end_card_disclaimer: General information only, not professional advice. SCAITECHS LTD accepts no responsibility for errors, calculations, information or advice. All companies, people, sites and figures are synthetic.
challengers: none in these cut-downs; if added, write [FRENCH CHALLENGER] or [SPANISH CHALLENGER] only
---
# Worked Example: Golden Thread Data for Twelve High-Rise Blocks in IBM Maximo 7.6.1.2 and Maximo Application Suite 9.2

## SHORT
PRESENTER: Ada
HOOK: Four days for one floor of fire doors, then forty minutes.
NARRATION:
I'm Ada, the Academy's AI presenter for CAFM and EAM operations. A fictional housing provider, Saltmere Homes, has twelve high-rise blocks and runs IBM Maximo 7.6.1.2. Its board asked whether its records would stand up to a request from the regulator or a resident. So the team ran a trial: produce the full history of the fire doors on floor nine of Block four. It took three people four days, and the answer still had gaps.

Profiling the data showed why. Sixteen hundred and ten fire doors were expected, but only nine hundred and ninety-three had their own record, and seventy-one records each stood for a whole set of doors. Almost a quarter of inspections closed with no result, and a hundred and forty-six failures had no linked repair.

The fixes used standard features only. The hierarchy came first, with missing floors added. Each door set was replaced by one record per door, with the old set decommissioned, not deleted, so its history stays visible. Thirty-eight orphans were placed using survey data. Safety-critical inspections now need a result before completion: pass, fail or no access. Repairs are raised as follow-up work from the inspection. And eAudit was switched on for the attributes that evidence safety, with the start date recorded, because audit cannot reconstruct the past.

In week fifteen they repeated the trial request. Eight individual doors, each with inspections, results, linked repairs, certificates and audit. It took forty minutes instead of four days. The board got its answer in a form it understood: the same question, asked twice, with the time to answer it cut from days to minutes. And the settings were written into the upgrade requirements, so the result survives the move to Maximo Application Suite 9.2.

The article on the topic page at scaitechs.com has the full worked example. This is general information, not legal advice, and every organisation and number is invented.

That is the short version, and in the full video I go through every step with a synthetic worked example.
SCREEN: flow
HEADING: Saltmere Homes, synthetic
- Before | Four days, three people, gaps | It took three people four days
- Fixes | Hierarchy, one door per record, results, audit | one record per door
- After | Forty minutes in week fifteen | forty minutes instead of four days

## REEL
PRESENTER: Ada
HOOK: Eight fire doors, one asset record.
NARRATION:
I'm Ada, and this is the point I would check first. A fictional housing provider tried to produce the history of the fire doors on one floor of a high-rise block. It took three people four days, because eight doors shared one asset record, inspections had no results and repairs were not linked. They fixed the hierarchy, gave every door its own record, made results required, raised repairs from the inspection and switched on eAudit. Fifteen weeks later the same request took forty minutes. The full worked example is on the topic page at scaitechs.com, and this is general information, not legal advice.
I cover the rest in the full video, so watch that next.
SCREEN: cards
HEADING: From days to minutes
- Cause | Eight doors on one asset record | eight doors shared one asset record
- Result | Four days became forty minutes | the same request took forty minutes

## PRONUNCIATION
TERM | spoken as
CAFM | caff-em
EAM | E A M
Maximo 7.6.1.2 | Maximo seven point six point one point two
Maximo Application Suite 9 | Maximo Application Suite nine
AI | A I
IBM | I B M
SCAITECHS | Sky Tecks
FM | F M
IBM Maximo 7.6.1.2 | I B M Maximo seven point six point one point two
Maximo Application Suite 9.2 | Maximo Application Suite nine point two
Maximo Manage | Maximo Manage
eAudit | E audit
Microsoft Power BI | Microsoft Power B I
Saltmere | Salt-meer
scaitechs.com | Sky Tecks dot com
