---
clearance: public
title: BSAD_Ep05 short and reel scripts v1.1
episode: BSAD_Ep05
presenter: Ada
voice: open decision for slide narration (on-camera HeyGen voice, never cloned)
source_mode: adapted from R01 SHORT/REEL
author: Flavio Negri
end_card_disclaimer: General information only, not professional advice. SCAITECHS LTD accepts no responsibility for errors, calculations, information or advice. All companies, people, sites and figures are synthetic. SCAITECHS LTD is not affiliated with MRI Software.
challengers: none in these cut-downs; if added, write [FRENCH CHALLENGER] or [SPANISH CHALLENGER] only
version: v1.1
supersedes: BSAD_Ep05_ShortReel_v1.md | 1gP36bkUvT1CVBybYyEVZfoP-HFsznpCu
source_script: BSAD_Ep05_Script_v2.2.md (peer review P2; short and reel text unaffected by the long-video narration fixes)
date: 2026-12-21
changes_p2: "Go-Live capitalised in narration and headings"
---
# Keeping Asset Data Accurate Through Migrations and Business as Usual in IBM Maximo, Maximo Application Suite and MRI Evolution

## SHORT
PRESENTER: Ada
HOOK: Asset registers fail in two ways, and most teams guard against one.
NARRATION:
I'm Ada, the Academy's AI presenter for CAFM and EAM operations. Asset registers rarely fail in one dramatic moment. They fail in two quite different ways, and most organisations only guard against one of them. The first is sudden: a migration, upgrade or mobilisation moves thousands of records in a weekend, and duplicates, orphans and lost history arrive all at once. The second is slow: a pump is replaced, a unit is removed, and nobody updates the register. Year by year, it drifts away from the building.

The good news is that the same tools fix both. Start by profiling the source before you write any mapping rule. In a synthetic example, profiling turned we will migrate the register into a precise statement: thirty-eight thousand six hundred assets, nearly three thousand probable duplicates, and fourteen hundred with no valid location. Do not delete the duplicates straight away, because four identical pumps in one plant room may really exist.

Then reconcile every trial load at three layers: counts, sums and keys, and business checks a manager would recognise, such as every in-scope block having its fire doors. Agree measurable thresholds and sign them before the first load, such as every safety-critical asset having a valid location and no duplicate serial numbers, so nobody argues about good enough at two in the morning on cutover weekend.

And then keep those checks running. The profiling queries become monthly checks, the reconciliation becomes a routine, and the thresholds become scorecard targets. Changes are captured by the work itself, so a replaced pump updates the register when the job closes. A synthetic heritage trust stopped measuring after a clean migration, and two years later found fourteen per cent of plant had been replaced without a register update.

The article on the topic page at scaitechs.com has the full detail. This is general information, not legal advice, and every example is synthetic.

That is the short version, and in the full video I go through every step with a synthetic worked example.
SCREEN: flow
HEADING: One toolkit, two problems
- Profile | Know the numbers before mapping | Start by profiling the source
- Reconcile | Three layers, signed thresholds | reconcile every trial load at three
- Keep running | Checks become a monthly routine | keep those checks running

## REEL
PRESENTER: Ada
HOOK: A clean migration, then fourteen per cent of the plant goes missing.
NARRATION:
I'm Ada, and this is the point I would check first. A synthetic heritage trust finished a clean migration of its asset register, celebrated, and stopped measuring. Two years later, a sample survey found that fourteen per cent of the plant in two buildings had been replaced without anyone updating the register. The fix was not another clean-up project. It was a monthly routine and a named owner with thirty minutes a month, reusing the same profiling and reconciliation checks the migration had already built. The full article is on the topic page at scaitechs.com, and this is general information, not legal advice.
I cover the rest in the full video, so watch that next.
SCREEN: cards
HEADING: Drift after Go-Live
- The drift | Fourteen per cent replaced, unrecorded | fourteen per cent of the plant
- The fix | A monthly routine and a named owner | a monthly routine and a named

## PRONUNCIATION
TERM | spoken as
AI | A I
SCAITECHS | Sky Tecks
CAFM | CAF M
EAM | E A M
MRI Evolution | M R I Evolution
IBM Maximo 7.6.1.2 | I B M Maximo seven point six point one point two
Maximo Application Suite 9.2 | Maximo Application Suite nine point two
eAudit | E audit
scaitechs.com | Sky Tecks dot com
