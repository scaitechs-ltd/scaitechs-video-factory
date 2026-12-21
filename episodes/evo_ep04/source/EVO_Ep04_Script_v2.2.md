---
peer_review: PeerReview_EVO_Ep04_v1.0 (21 Dec 2026, Team account peer-review worker P1): v2.2 supersedes v2.1; changes listed in the peer-review file
clearance: public
title: EVO_Ep04 long-video script v2.2
episode: EVO_Ep04
version: v2.2
supersedes: EVO_Ep04_Script_v2.0.md | 1bs5Bdkzt4Ab0DgVx-o0Pg5qbBniFoB87
source_article: EVO_Ep04_Article_v2.0, Planned Preventive Maintenance in MRI Evolution: The Three Layers
author: Flavio Negri
date: 2026-12-20
review: R01 conversion; Gemini EVO_Ep04 v2.0 points applied (MRI Software's user guide and product page, no bare vendor acronym); lengthened with the control-total arithmetic, stagger method and monthly check already in the article. Gemini, please check the arithmetic (400 a year, about 800 dormant, 240 to 80 hours, 33-day gap, 372 versus 310) and the vendor wording against the MRI Evolution online user guide.
---
# Planned Preventive Maintenance in MRI Evolution: The Three Layers of Instruction Sets, Schedules and Generated Work

WORDS: 1853

## 01 Why PPM goes wrong
BAR: Why PPM goes wrong
NARRATION:
I'm Ada, an AI-generated presenter, and welcome to MRI Evolution Deep Dives. Planned maintenance is where a CAFM platform earns its keep. Done well, it keeps buildings safe and legal. Done badly, it sends engineers on duplicate visits, misses statutory checks, and leaves managers unable to prove anything to an auditor.
Most of those failures have the same root cause. Three different things, which change at different speeds, get mixed together. Separate them, and PPM becomes manageable.
QUESTION: Isn't PPM just a list of tasks with dates?
That list is the generated work, and it's only the last layer. Underneath it sit two more: what each type of asset needs, and which actual assets get it. In this episode we'll take the three layers apart, map them to MRI Evolution, and finish with the checks that prove compliance.
SCREEN: cards
HEADING: When planned maintenance fails
- Duplicate visits | Two engineers at the same door | sends engineers on duplicate visits
- Missed statutory checks | A missed date nobody saw | misses statutory checks
- No proof | Managers cannot show what was done | unable to prove anything

## 02 Three layers, three speeds
BAR: Three layers, three speeds
NARRATION:
Layer one is the task library: what must be done to a type of asset, and how often. It changes when a standard or regulation changes, and a technical lead owns it. Layer two is the schedules: which actual assets get which tasks, from when, and by whom. It changes when assets are added, removed or re-contracted, and the CAFM administrator owns it. Layer three is the generated work: what's due this period, and who'll do it. It changes every planning cycle, and the planners own it.
Keep the layers apart and a change in a standard is one edit in layer one, which flows down to every schedule that uses it. Mix them, and the same change becomes hundreds of edits to copied schedules, and some of them always get missed. The missed ones are rarely obvious, because the copies still generate work, just to the old standard.
SCREEN: flow
HEADING: Three layers, three owners
- Task library | Changes with standards; technical lead | Layer one is the task library
- Schedules | Changes with assets; CAFM administrator | Layer two is the schedules
- Generated work | Changes every cycle; planners | Layer three is the generated work

## 03 How the layers map to MRI Evolution
BAR: Mapping to MRI Evolution
NARRATION:
MRI Software's public user guide for MRI Evolution maps neatly onto the layers. Layer one is the instruction set. When you select one on a PPM, it fills the code, priority, compliance, discipline and estimates.
Layer two is the PPM itself, which the guide calls a frequency-based work instance, set on an asset. Building and location fill in from the asset. Period and frequency work together, so six-monthly is period six, frequency monthly. You choose the contract, optionally a resource, and the last issued date drives the next issue date.
Layer three is dormant and issued work. Dormant tasks are built for planning, as many years ahead as the contract setting says. Issuing moves them to active tasks, assigns resources, and generates permits and mobile audits. Auto issue can do that on a template, or a number of days in advance.
And MRI Software's product page describes locking SLA targets, tasks and PPM schedules so they can't be edited, cancelled or deprioritised. Features vary by build, so confirm for your release.
SCREEN: window
HEADING: The layers in MRI Evolution
- Layer one | Instruction set fills code, priority, compliance, estimates | Layer one is the instruction set
- Layer two | PPM on an asset: period, frequency, contract | a frequency-based work instance
- Layer three | Dormant, issued, auto issue | Layer three is dormant and issued work
- Controls | Locking SLA targets, tasks and PPM schedules | locking SLA targets, tasks and PPM schedules

## 04 Layer one: instruction sets
BAR: Instruction sets
NARRATION:
A good instruction set tells a competent engineer exactly what to check and record. Each step is a single action with an expected result. Readings are captured as data, not buried in free text. Statutory steps are clearly marked, safety prerequisites come first, and the governing standard is referenced, so an auditor can trace it.
Name them to a standard: discipline, asset type, frequency and variant. A gas boiler's annual service and an emergency light's monthly functional test then sort and filter cleanly, in every report and every check. Just as important, control the variants. If every site has its own slightly edited boiler service, one change in the standard means editing all of them. Keep one controlled set per asset type and frequency, with local notes held separately. When the standard changes, the owner edits one instruction set, and every schedule that uses it follows that one change.
If you use SFG20, its partner page describes reviewing and approving updates before applying them. Whatever the source, name one owner who decides each update and applies it once.
SCREEN: code2
HEADING: Naming and controlling instruction sets
- Naming pattern | Discipline, asset type, frequency, variant | discipline, asset type, frequency and variant
- One controlled set | Per asset type and frequency; local notes apart | one controlled set per asset type
- Update owner | One person decides and applies each update | name one owner

## 05 Layer two: schedules on assets
BAR: Schedules on assets
NARRATION:
Hold schedules on the asset, not the room. A schedule on a room loses the asset's history, and it weakens compliance evidence, because nobody can show which boiler or which light was actually serviced.
Frequencies need a standard as well. Pick one representation for each interval, such as always twelve monthly for annual and never a mix of twelve monthly and one yearly, so every report and every check can rely on it. A quarterly task is always period three, frequency monthly, and a weekly task is always period one, frequency weekly.
QUESTION: And who actually does the work on each schedule?
The deliverer must match reality: in-house, subcontractor or specialist, on the right contract. The guide recommends naming a resource on the PPM only when the same resource always does it. Otherwise leave it to issue time. Lock statutory schedules, and log every unlock, with the reason and the person.
SCREEN: check
HEADING: Schedule rules
- On the asset | Never on the room | Hold schedules on the asset
- Standard frequencies | One representation per interval | Pick one representation for each interval
- Locked | Statutory schedules locked, every unlock logged | log every unlock

## 06 Staggering the load
BAR: Stagger the load
NARRATION:
The next step is to stagger the load. Take a synthetic site with a hundred and twenty quarterly tasks of two hours each. Putting them all in the first month of the quarter means a peak of two hundred and forty hours, then two idle months. Spread them forty a month, and the peak falls to eighty hours. It's the same annual work at a third of the peak.
You do it by moving the last issued date for a third of the assets to month two, and a third to month three. Choose the thirds by building or by route, not at random, so an engineer still visits one building once a month rather than three times. Then check the result in the dormant work for the next year, month by month, before anyone issues it.
A flat profile matters for more than planners. Subcontractors price peaks, and a contract that has to staff for two hundred and forty hours in one month will charge for it in the other two.
SCREEN: window
HEADING: Same work, a third of the peak
- Bunched | 120 tasks in month one: 240 hours | a peak of two hundred and forty hours
- Staggered | 40 a month: 80 hours | the peak falls to eighty hours
- How | Move last issued date for a third of assets | moving the last issued date

## 07 Fixed or shiftable
BAR: Fixed or shiftable
NARRATION:
When a task is done early or late, should the next one move? With a fixed pattern, it doesn't. With a shiftable PPM, the guide says the next date is calculated from the actual completion. Its example is due on the fifteenth, done on the thirteenth, and next due on the thirteenth of the following month.
Here's why that difference matters. A monthly check must never exceed a month between visits. On a fixed pattern, done early on the thirteenth of January and next due on the fifteenth of February, the gap is thirty-three days. That's a breach, and the system would show both tasks as on time. Shiftable keeps the gap within a month.
QUESTION: So is shiftable always the better choice?
It isn't, and the reason is drift. For a regime measured against calendar windows, shiftable can drift later and later through the year. Decide per regime which rule the standard actually requires, record it on the instruction set, and test the behaviour on one family of assets before using it widely.
SCREEN: flow
HEADING: The 33-day gap
- Fixed | Done 13 January, next 15 February: 33 days | the gap is thirty-three days
- Shiftable | Next date from actual completion | calculated from the actual completion
- Decide per regime | Record the rule on the instruction set | Decide per regime

## 08 Layer three: the control total
BAR: The control total
NARRATION:
Now the layer everyone sees. The question isn't whether the system generates work. It's whether anyone checks what it generated before engineers drive to site.
Start with a control total. In this synthetic building, four boilers serviced annually give four tasks. Six air handling units, quarterly, give twenty-four. Twenty emergency lights tested monthly give two hundred and forty, plus twenty annual duration tests. A weekly fire alarm test gives fifty-two, and thirty mixing valves at six-monthly give sixty. Altogether, the schedules add up to four hundred tasks a year.
If the contract builds dormant PPMs two years ahead, expect about eight hundred dormant records. Count them straight after loading. A big gap means missing schedules, wrong frequencies or suspended months, and it's far cheaper to find that in the dormant layer than on site. Work the difference back to the schedules. If the count is low by about twenty-four a year, look for the air handling units first, because one missing quarterly schedule per unit explains it exactly. If it is high, look for copies. Keep the control total with the contract, and update it whenever assets are added or removed, so next year's comparison starts from the right number.
SCREEN: code2
HEADING: Synthetic control total
- Emergency lighting | 20 × 12 + 20 annual = 260 | plus twenty annual duration tests
- Total | 4 + 24 + 260 + 52 + 60 = 400 a year | four hundred tasks a year
- Dormant | Two years ahead: about 800 | about eight hundred dormant records

## 09 The monthly generation check
BAR: Monthly generation check
NARRATION:
Then, every month, run the same routine. Count what's due by site and discipline. Compare it with last year and last month, with a tolerance such as ten per cent. Check the exceptions: PPMs on inactive assets, statutory assets with no PPM, and duplicates. Issue, and then record what you found, with the explanation for every difference outside tolerance. That record is what an auditor will ask for.
In one synthetic example, a site showed three hundred and seventy-two PPMs due instead of the usual three hundred and ten. That's sixty-two more, or twenty per cent, which is outside a ten per cent tolerance. A bulk copy had duplicated sixty-two emergency lighting checks. The count caught sixty-two wasted visits before they happened.
QUESTION: If I only start one habit, which should it be?
Make it the monthly generation check, where you count, compare and explain. It catches duplicates, gaps and drift before your engineers or your auditor do.
SCREEN: check
HEADING: Count, compare, explain
- Count | Due by site and discipline | Count what's due by site and discipline
- Compare | Last year and last month, ten per cent tolerance | a tolerance such as ten per cent
- Exceptions | Inactive assets, missing statutory PPMs, duplicates | statutory assets with no PPM
- Synthetic case | 372 versus 310: 62 duplicates | sixty-two wasted visits

## 10 Proving compliance
BAR: Proving compliance
NARRATION:
Compliance isn't only doing the work. It's showing it was done, on time, to the right standard, by a competent person. Define five measures once: statutory compliance, overdue statutory tasks, coverage of statutory assets, remedial closure, and evidence completeness. And write down how dropped and suspended PPMs count, because a dropped statutory task isn't compliant without a documented reason.
Each measure needs a written definition, a data source and an owner, agreed before the first report, so that nobody argues about the method in front of a client. Remedials are the weak link. In one synthetic example, a university's fire door inspections showed a hundred per cent on time. An audit then found dozens of defects written in inspection notes, with no follow-up task. Raise remedials as linked tasks from the inspection, and report remedial closure next to PPM compliance.
QUESTION: And what actually counts as evidence?
Readings captured as data, mobile audits completed, and the certificate attached to the task or the asset. A task closed with no readings is a claim, not proof.
SCREEN: cards
HEADING: Five measures
- Statutory compliance | On time, defined once | statutory compliance, overdue statutory tasks
- Remedial closure | Linked tasks from the inspection | Raise remedials as linked tasks
- Evidence | Readings, audits and certificates attached | a claim, not proof

## 11 Checklist and close
BAR: Checklist and close
NARRATION:
Here's the checklist we'd want signed before the next planning cycle. For layer one, instruction sets are named and controlled, with an update owner. For layer two, schedules sit on assets, frequencies are standard, fixed or shiftable is chosen per regime, deliverers are correct, statutory schedules are locked, the load is staggered, and control totals are known. For layer three, the dormant horizon is understood, and the monthly count, compare and exceptions check is running. For compliance, measures are defined, remedials linked and evidence complete.
The article on the topic page at scaitechs.com has the naming standard, the workload arithmetic and the compliance measures. Next in the series: a case study of a synthetic university setting up planned maintenance in MRI Evolution.
This video is general information only, not professional or legal advice. SCAITECHS LTD accepts no responsibility for errors, calculations, information or advice. All companies, people, sites and figures in the examples are synthetic. Confirm statutory requirements with the relevant standards and competent persons, and validate with MRI Software's documentation. MRI Evolution is a product of MRI Software, SCAITECHS LTD is independent of it, and the presenter and voice are AI-generated.
SCREEN: check
HEADING: The PPM checklist
- Layer one | Named, controlled, one update owner | instruction sets are named and controlled
- Layer two | On assets, standard, locked, staggered | schedules sit on assets
- Layer three | Monthly count, compare and exceptions | the dormant horizon is understood

## SHORT
HOOK: Done early on the thirteenth, next on the fifteenth: that's a breach.
NARRATION:
Planned maintenance in MRI Evolution works best when you keep three layers apart. The first is the task library, or instruction sets, which change when standards change. The second is the schedules on actual assets, which change when assets change. The third is the generated work, which changes every planning cycle. Mix them, and one change to a standard becomes hundreds of edits to copied schedules, and some of those edits always get missed, which is how sites end up working to an old standard without knowing it.
Now a detail that catches people out. A monthly statutory check must never exceed a month between visits. On a fixed pattern, if a task is done early on the thirteenth of January and the next is due on the fifteenth of February, the gap is thirty-three days. That's a breach, even though both tasks look on time. MRI Software's user guide describes shiftable PPMs, where the next date is calculated from the actual completion. But shiftable can drift against calendar windows, so decide per regime which rule your standard requires.
Then check what the system generates. In a synthetic building, the schedules add up to four hundred tasks a year, so two years of dormant work should be about eight hundred records, so count them straight after loading. Every month, count what's due, compare it with last month and last year, and check the exceptions. In one synthetic site, three hundred and seventy-two PPMs were due instead of three hundred and ten, because a bulk copy had duplicated sixty-two emergency lighting checks. The count caught them before anyone drove to site. And keep schedules on the asset, not the room, so the evidence shows which boiler or which light was actually serviced, with readings captured as data and the certificate attached.
The article on the topic page at scaitechs.com has the full detail, and every example is synthetic.
SCREEN: flow
HEADING: Three layers, one check
- Three layers | Instruction sets, schedules, generated work | keep three layers apart
- 33 days | Fixed pattern done early creates a breach | the gap is thirty-three days
- Monthly check | 372 versus 310 caught 62 duplicates | caught them before anyone drove to site

## REEL
HOOK: Thirty-three days between monthly checks is a breach.
NARRATION:
Here's a planned maintenance trap in MRI Evolution. A monthly statutory check is due on the fifteenth of January, and the engineer does it early, on the thirteenth. On a fixed pattern, the next one is still due on the fifteenth of February. That leaves thirty-three days between visits, and a monthly check must never exceed a month. A shiftable PPM calculates the next date from the actual completion, which closes the gap, but it can drift against calendar windows. Decide per regime which rule your standard requires, and record it on the instruction set.
SCREEN: flow
HEADING: Fixed or shiftable?
- Fixed | Next date stays on the fifteenth | still due on the fifteenth of February
- Shiftable | Next date from actual completion | calculates the next date from the actual completion

## PRONUNCIATION
TERM | spoken as
SCAITECHS | Sky Tecks
scaitechs.com | Sky Tecks dot com
MRI Evolution | M R I Evolution
MRI Software | M R I Software
PPM, PPMs | P P M, P P Ms
CAFM | CAF M
SFG20 | S F G twenty
SLA | S L A

## CHANGES
- Gemini EVO_Ep04 v2.0 review applied: both bare vendor-acronym possessives now read "MRI Software's" (user guide and product page), and the user guide is named as the guide for MRI Evolution.
- Converted to R01 format: eleven chapters with BAR, NARRATION, QUESTION lines and one SCREEN each; SHORT and REEL added.
- Lengthened from 1,366 to about 1853 spoken words with material already in the episode and article: owners per layer, naming and frequency rules, a separate stagger chapter (choosing thirds by building or route), the control-total arithmetic spoken line by line, and a separate monthly generation check chapter with the 62 equals 20 per cent check.
- No new vendor facts; build-dependent features say confirm for your release.
- Close now carries the full disclaimer and names episode five as next; stand-alone one to four word sentences removed.
