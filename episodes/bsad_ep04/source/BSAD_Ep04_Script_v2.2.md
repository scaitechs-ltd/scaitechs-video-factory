---
clearance: public
title: BSAD_Ep04 long-video script v2.2
episode: BSAD_Ep04
source_article: BSAD_Ep04_Article_v2.0 (Asset Register Data Quality)
author: Flavio Negri
review: R12 rebuild in R01 format from the canonical topic-folder v2.0; narration deepened from content already in the episode and article. Gemini, check the survey statistics wording (self-reported, trade-press source), the sample-size arithmetic, the FMS 002 lines and that every example is synthetic.
version: v2.2
supersedes: BSAD_Ep04_Script_v2.1.md | 1b_VZFtBCPYxpo-bidY9WrgCmGLV2HX5r
date: 2026-12-21
changes_p2: "spoken episode number removed (episode four) - house rule, no episode numbers in public content"
---
# Asset Register Data Quality: How to Measure It, Fix It and Keep It in IBM Maximo, Maximo Application Suite and MRI Evolution

WORDS: 1770

## 01 Everything starts here
BAR: Everything starts here
NARRATION:
I'm Ada, an AI-generated presenter, and you are watching Building Safety and Asset Data. Every FM contract, every lifecycle plan and every compliance report starts from one list: the asset register.

If the register is wrong, everything built on top of it is wrong too. The planned maintenance programme visits assets that are no longer there and misses the ones that are. The cost forecast prices the wrong equipment. The compliance figures count the wrong population. And for higher-risk buildings, part of the golden thread rests on that same list.

In this episode we look at how to measure the quality of a register honestly, how to fix it in a sensible order, and how to keep it right afterwards, so the clean-up does not have to be repeated every few years. Everything here works the same way whichever CAFM or EAM product you run, because the problems are in the data, not in the software.
SCREEN: cards
HEADING: The register at the base
- One list | Contracts, lifecycle plans and compliance reports | starts from one list
- Wrong register | Everything built on top is wrong too | everything built on top of it is wrong
- This episode | Measure honestly, fix in order, keep it right | how to measure the quality

## 02 The uncomfortable numbers
BAR: The uncomfortable numbers
NARRATION:
The SFG20 State of FM report for twenty twenty-six, based on nearly two hundred professionals, was reported in the trade press in June. Only fifteen per cent said their register was fully accurate. Nearly one in ten had no register at all. Half still kept at least part of it in spreadsheets, fifty-eight per cent used software, and a small minority still used paper. Software users reported about seventy per cent accuracy, against about sixty for spreadsheets or paper.

The update figures are the most telling of all. Monthly updates fell from twenty-two to thirteen per cent, and thirty-eight per cent either do not update their register or do not know how often it is reviewed. A register that is not updated is, by definition, drifting away from the building. Every replaced pump, removed unit and new installation that is not recorded makes it a little less true.
QUESTION: It's a small, self-reported survey, though, isn't it?
It is, so treat it as an indication rather than a measurement. But it matches what most of us see on real projects: registers that are partly right, where nobody is quite sure which part.
SCREEN: cards
HEADING: Self-reported, nearly 200 respondents
- Fully accurate | Only fifteen per cent | Only fifteen per cent said
- No register | Nearly one in ten | Nearly one in ten had no register
- Software vs sheets | About seventy against about sixty per cent | about seventy per cent accuracy
- Updates | Monthly updates fell from 22 to 13 per cent | Monthly updates fell

## 03 Six dimensions
BAR: Six dimensions
NARRATION:
Accurate is really six different properties. Completeness asks whether everything is there, with every mandatory field filled. Accuracy asks whether the record matches what is on site. Uniqueness asks whether each asset appears once and only once. Consistency asks whether the same thing is described the same way everywhere. Timeliness asks whether the record reflects the current state of the building. And hierarchy integrity asks whether every asset sits in a valid location, in a structure that matches the real building.

Splitting quality this way matters, because each dimension has a different cause and a different fix. Duplicates come from migrations and mobilisations, when two sources are loaded on top of each other. Missing fields come from weak entry rules. Inaccuracy comes from having no verification cycle. Poor consistency comes from free text where a list should be. And hierarchy problems come from building changes that nobody recorded, such as a refurbished floor or a merged room. When you know which dimension is failing, you know which team and which process to talk to, instead of launching a general clean-up that fixes symptoms and leaves the causes in place.
SCREEN: cards
HEADING: Six properties, six causes
- Completeness and accuracy | Fields filled; record matches the site | Accuracy asks whether the record matches
- Uniqueness and consistency | Once only; described the same way | each asset appears once and only once
- Timeliness and hierarchy | Current state; valid location structure | hierarchy integrity asks
- Causes | Migrations, weak rules, no verification | each dimension has a different cause

## 04 A public reference
BAR: A public reference
NARRATION:
For a published structure, the government's Facilities Management Standard zero zero two on asset data is worth reading, even if it does not bind you. It is mandatory for central government property. It defines twenty-seven core fields in five groups, a hierarchy from site to building, floor, space and asset, condition ratings based on a British Standard scale, and criticality codes aligned to SFG20.

Just as useful is what it expects you to do with the data. It expects an initial verification of the register, rotating sample surveys after that, a change log, and regular data quality checks. In other words, a register is not a one-off deliverable. It is something you look after, on a cycle, with evidence that you did.
SCREEN: window
HEADING: FMS 002 in brief
- Core fields | Twenty-seven fields in five groups | twenty-seven core fields in five groups
- Hierarchy | Site, building, floor, space, asset | from site to building, floor, space and asset
- Routine | Verification, samples, change log, checks | rotating sample surveys

## 05 Desk checks
BAR: Desk checks
NARRATION:
Start with checks you can run against the data every month, without leaving the office. Look for records missing mandatory fields. Look for probable duplicates: the same serial number, or the same class, location and description. Look for values outside the agreed lists. Look for assets that have not been verified within the agreed cycle. And look for assets sitting in inactive or missing locations.

One check catches more than you would expect: an in-scope residential block with no fire doors recorded at all. That is not a data quality score, it is a gap, and it should go straight to the owner with a date for resolution. The in-scope flag itself must come from your compliance lead, not be worked out by the CAFM system from a height field.
QUESTION: How many duplicates does a duplicate group count as?
A group of three records holds two surplus duplicates, so count the surplus, not the groups, or your uniqueness score will look better than it is. And check locations too, because two rooms with the same name under the same floor are a duplicate as well.
SCREEN: check
HEADING: Five monthly desk checks
- Missing and duplicate | Mandatory gaps; same serial or class and place | missing mandatory fields
- Off-list and stale | Values off the list; not verified in cycle | outside the agreed lists
- Orphans | Assets in inactive or missing locations | inactive or missing locations
- The gap check | In-scope block with no fire doors | with no fire doors recorded at all

## 06 How big a sample?
BAR: How big a sample?
NARRATION:
Desk checks cannot tell you whether a boiler is really where the register says it is. For that, you have to go and look, at a sample.

To estimate accuracy within five points either way, at ninety-five per cent confidence, a common rule needs about two hundred and ninety-two records from a register of twelve hundred, about three hundred and twenty-three from a register of two thousand, and about three hundred and eighty-four from a very large register. That is often more than a team can survey at once. So either survey in rotating batches until the whole register is covered, or accept a wider margin, and say so clearly in the report.

Rotating batches work well in practice. Divide the register into four or five groups, survey one group each quarter, and start with the safety-critical classes in the highest-risk buildings. Over a year or so the whole register is covered, and each batch gives you a fresh accuracy figure to compare with the last one.

If fifty-one of sixty sampled doors match the register, that is eighty-five per cent, plus or minus about nine points. That is enough to act on, but not enough to claim precision. The sample must also be genuinely random, drawn from the register by row, not chosen by whichever buildings are easiest to reach.
SCREEN: window
HEADING: Sample sizes at 95 per cent
- 2,000 records | About 323 for plus or minus five points | about three hundred and twenty-three
- Too many | Rotate batches or accept a wider margin | survey in rotating batches
- Small sample | 51 of 60: 85%, plus or minus 9 | plus or minus about nine points
- Random | By row, not by convenience | genuinely random

## 07 The score that hides
BAR: The score that hides
NARRATION:
Turn each check into a percentage and weight the dimensions to get a single score. Here is a synthetic housing provider's fire door class, with twelve hundred records. Completeness is ninety-two, accuracy eighty-five, uniqueness ninety-seven, consistency ninety-five, timeliness seventy and hierarchy ninety-eight. Weighted, the class scores eighty-eight point nine. The whole register, with the same weights, scores ninety-five point one.

Reported alone, ninety-five point one would hide that nearly one fire door in three had not been verified on site within a year. So score safety-critical classes separately, and show timeliness as its own line rather than burying it inside an average.
QUESTION: Who should choose the weights for each dimension?
The data owner chooses them, together with the compliance lead. Write them down, keep them stable, and change them only with a recorded note, or the trend over time means nothing.
SCREEN: cards
HEADING: Fire doors versus the whole register
- Fire door class | Weighted score 88.9 | scores eighty-eight point nine
- Whole register | Weighted score 95.1 | scores ninety-five point one
- Hidden problem | Timeliness 70: a third not verified | had not been verified on site
- Rule | Score safety-critical classes separately | score safety-critical classes separately

## 08 Fix it: sequence and survivor rule
BAR: Fix it: the survivor rule
NARRATION:
Fixing a register is a project first, and then a routine. Agree the data standard first, or every fix is just an opinion. Fix the hierarchy before the assets, because assets hang from locations. Resolve duplicates with a written rule. Start with safety-critical classes in the highest-risk buildings. Verify on site where the desk cannot. And log every change, so the clean-up itself is auditable.

For duplicates, keep the record with the most work order history, then the one with active planned maintenance, then the one verified most recently. Retire the others, never delete them, and keep a cross-reference, because certificates and old reports still point to the old numbers.

In IBM Maximo 7.6.1.2, Maximo Application Suite and MRI Evolution, standard tools can do this work without custom code. Whatever tool you use, always dry-run a bulk load in a test environment and reconcile the counts before you touch production.

The log matters more than people expect. For every record changed, retired or merged, write down what changed, why, under which rule and who approved it. When someone later asks why an asset number disappeared, the answer is a lookup, not an investigation.
SCREEN: flow
HEADING: The order of the fix
- Standard first | Or every fix is an opinion | Agree the data standard first
- Hierarchy then assets | Assets hang from locations | Fix the hierarchy before the assets
- Survivor rule | History, then active PM, then latest verification | the most work order history
- Retire, never delete | Keep a cross-reference to old numbers | Retire the others, never delete them

## 09 Keep it right
BAR: Keep it right
NARRATION:
A register cleaned once and then left alone drifts back within a year or two. Keeping it right takes four things. A named owner for the register, and for each major asset class. Rules at the point of entry: mandatory fields, valid lists and duplicate warnings. Changes triggered by the work itself, so that when an engineer replaces or finds an asset, the job updates the register. And a rhythm: the same checks every month, samples on a rolling cycle, and scores reported to the owners.

Treat every migration or mobilisation as the moment of truth. The data is being extracted and loaded anyway, so that is the cheapest time to check it. Reconcile counts, hierarchy, key values and duplicates before Go-Live, and agree the acceptance thresholds before the first trial load.

Owners need three things to make this work: the monthly scores, the authority to change the data standard, and a small amount of protected time each month to act on what the scores show. Without those, ownership is just a name on an organisation chart.
SCREEN: check
HEADING: Four things that keep it right
- Owners | Register owner and class owners | A named owner for the register
- Entry rules | Mandatory fields, lists, duplicate warnings | Rules at the point of entry
- Work-driven | The job updates the register | the job updates the register
- Rhythm | Monthly checks, rolling samples, scores | the same checks every month

## 10 Stories, checklist and close
BAR: Stories, checklist, close
NARRATION:
Here are three synthetic stories. A university reported ninety-seven per cent completeness overall, but emergency lighting stood at eighty-one per cent when it was scored on its own. An FM provider loaded two sources on top of each other and created twenty-three hundred duplicate groups, and the survivor rule kept the history intact. And a housing association added three fields to its fire door inspection, so that replacements update the register at closure. Its timeliness score rose from sixty-four to ninety-one per cent in a year.

So, score by class and report the margin. Retire records, do not delete them. And let the work keep the register right. The article on the topic page at scaitechs.com has the full detail, including the SQL checks, the reconciliation table and a twelve-week plan. Next in the series: keeping asset data accurate through migrations and business as usual.

Thank you for watching this episode. The presenter and voice are AI-generated. This video is general information only, not professional or legal advice, as at December twenty twenty-six. SCAITECHS LTD accepts no responsibility for errors, calculations, information or advice, and all companies, people, sites and figures are synthetic.
SCREEN: cards
HEADING: Three stories, three lessons
- University | Emergency lighting 81% hidden in 97% | emergency lighting stood at eighty-one
- FM provider | 2,300 duplicate groups; history kept | twenty-three hundred duplicate groups
- Housing association | Timeliness 64 to 91 per cent | from sixty-four to ninety-one per cent

## SHORT
HOOK: Ninety-five per cent accurate, and a third of the fire doors never checked.
NARRATION:
Every FM contract, lifecycle plan and compliance report starts from one list, the asset register. And in a trade survey of nearly two hundred professionals, only fifteen per cent said their register was fully accurate. It is a small, self-reported survey, but it matches what most of us see.

Accurate is really six properties: completeness, accuracy, uniqueness, consistency, timeliness and hierarchy integrity. Each one has a different cause. Duplicates usually come from migrations. Missing fields come from weak entry rules. Inaccuracy comes from never checking the register against what is actually on site.

Here is the trap that catches most teams. A synthetic housing provider weighted the six dimensions into one score. The whole register scored ninety-five point one, which looks excellent. But its fire door class, twelve hundred records, scored eighty-eight point nine, and its timeliness score was only seventy per cent. Nearly one fire door in three had not been verified on site within a year. One headline number hid the class that matters most.

So score safety-critical classes separately, and show timeliness as its own line. Count surplus duplicates, not groups. Sample on site at random, and report the margin, because fifty-one of sixty doors matching is eighty-five per cent, plus or minus about nine points. And when you fix duplicates, retire the extra records, never delete them, and keep a cross-reference, because certificates still point to the old numbers.

Then keep the register right after the clean-up. Name an owner for the register and for each major class. Put rules at the point of entry, such as mandatory fields and duplicate warnings. And let the work update the register, so that when an engineer replaces an asset, the job records it.

The article on the topic page at scaitechs.com has the full detail. This is general information, not legal advice, and every example is synthetic.
SCREEN: cards
HEADING: The score that hides
- Whole register | 95.1, looks excellent | The whole register scored ninety-five point one
- Fire doors | 88.9, timeliness 70 | scored eighty-eight point nine
- Fix | Score by class, report the margin | score safety-critical classes separately

## REEL
HOOK: Your register scores ninety-five. Are your fire doors fine?
NARRATION:
A synthetic housing provider scored its whole asset register at ninety-five point one. Looks excellent, until you score the fire door class on its own: eighty-eight point nine, with timeliness at seventy. Nearly one fire door in three had not been verified on site within a year, and the headline number hid it. So score safety-critical classes separately, show timeliness as its own line, and report the sampling margin honestly. So score each safety-critical class on its own instead. The full article is on the topic page at scaitechs.com, and this is general information, not legal advice.
SCREEN: cards
HEADING: One number hides
- Headline | Whole register at 95.1 | scored its whole asset register
- Reality | Fire doors 88.9, timeliness 70 | timeliness at seventy

## PRONUNCIATION
TERM | spoken as
SCAITECHS | Sky Tecks
CAFM | CAF M
FM | F M
SFG20 | S F G twenty
MRI Evolution | M R I Evolution
IBM Maximo 7.6.1.2 | I B M Maximo seven point six point one point two
PM | P M
SQL | S Q L
scaitechs.com | Sky Tecks dot com

## CHANGES
- R12: canonical topic-folder text 1OWcGTPAZ2KVPmxn5avBIDebr4safzIi0 (BSAD Ep04 Asset Register Data Quality/v2); READY copy 11Bw0DpNjKj_-9tO6ny8wa1a4Kfd24JkL superseded and not used.
- Converted to R01: ten chapters 01-10, one SCREEN each, challenger lines as QUESTION lines, Ada lines folded into narration.
- Narration lengthened to about 1,900 spoken words from content already in the episode: consequences of a wrong register, full survey figures from the on-screen card, consistency cause, FMS 002 routine, all three sample-size rows, full fire-door scorecard values, dry-run advice.
- "Whole register 95.1 hid one fire door in three" kept; wording made "nearly one in three" to match timeliness 70.
- No Gemini review supplied for Ep04. Series rejections held (BSR standalone since 27 Jan 2026, GOV.UK).
- No 1-4 word stand-alone sentences ("Score by class. Report the margin." merged); full R01 disclaimer added at close; website line points to the topic page at scaitechs.com.
- Ep05/Ep07 step-numbering defect does not apply to this episode.
