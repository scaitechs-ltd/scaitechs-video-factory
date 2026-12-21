---
clearance: public
title: BSAD_Ep06 long-video script v2.2
episode: BSAD_Ep06
source_article: BSAD_Ep06_Article_v2.0 (Worked Example: Golden Thread Data for Twelve High-Rise Blocks)
author: Flavio Negri
review: R12 rebuild in R01 format from the canonical topic-folder v2.0; GeminiTech Ep06 points reviewed and rejected with evidence (see CHANGES). Gemini, check the fire door check frequencies, the door arithmetic, product feature lines and that Saltmere Homes and all figures read as synthetic.
version: v2.2
supersedes: BSAD_Ep06_Script_v2.1.md | 1KglzXRaMrdHNz36Nvp0Vg0eIWYKTND3h
date: 2026-12-21
changes_p2: "spoken episode number removed (episode six) - house rule, no episode numbers in public content | Go-Live capitalised where used as a noun"
---
# Worked Example: Golden Thread Data for Twelve High-Rise Blocks in IBM Maximo 7.6.1.2 and Maximo Application Suite 9.2

WORDS: 1774

## 01 The trial request
BAR: The trial request
NARRATION:
I'm Ada, an AI-generated presenter, and you are watching Building Safety and Asset Data, with a worked example. Today we follow a fictional housing provider, Saltmere Homes, from one awkward question to records it can produce in under an hour.

Saltmere manages about seven thousand four hundred homes. Twelve of its blocks are between eight and seventeen storeys, so all twelve are higher-risk buildings. Maintenance runs in IBM Maximo 7.6.1.2, and an upgrade to Maximo Application Suite 9.2 is planned for next year.

The board asked a simple question: would our records stand up to a request from the regulator, or from a resident? So the team ran a trial. They tried to produce the full maintenance history of the fire doors on floor nine of Block four. It took three people four days, and the answer still had gaps.
QUESTION: Four days for one floor, so what went wrong?
Five separate things went wrong at once. Eight doors shared one asset record. Inspections were closed with no result. Repairs were not linked to the failures that caused them. Certificates lived in a separate document library. And nobody could see who had changed what, or when.
SCREEN: cards
HEADING: Saltmere Homes, synthetic
- Estate | About 7,400 homes; twelve blocks of 8-17 storeys | Twelve of its blocks
- Trial | Floor nine of Block four, all fire doors | the fire doors on floor nine of Block four
- Result | Three people, four days, still gaps | It took three people four days
- Five causes | Shared records, no results, unlinked repairs | Eight doors shared one asset record

## 02 The rules, as at December 2026
BAR: The rules, December 2026
NARRATION:
Let's start with the rules that apply. In England, every occupied higher-risk building has accountable persons and one principal accountable person. They must assess and manage building safety risks, mainly fire spread and structural failure. They must keep golden thread information digitally, and provide it on request to the regulator, to other accountable persons and to residents. The Building Safety Regulator has been a standalone body since the twenty-seventh of January twenty twenty-six.

Fire safety law adds specific checks. In multi-occupied residential buildings with storeys over eleven metres, communal fire doors are checked every quarter, and flat entrance doors every year, on a best-endeavours basis.
QUESTION: So if a resident asks for this information, how fast do we have to answer?
Check the regulations and your legal adviser for the exact rules that apply to you. The practical point is simpler: if it takes four days to find, you are not in control of it.

And one more point that matters for the whole episode. Maximo does not discharge any of those duties, because people do. But Maximo can hold the evidence that the duties were carried out, and our job is to make that evidence findable in minutes.
SCREEN: cards
HEADING: As at December 2026, England
- Duty holders | Accountable persons and one principal | one principal accountable person
- Golden thread | Kept digitally, provided on request | provide it on request
- Fire doors | Communal quarterly, flat entrance yearly | communal fire doors are checked every quarter
- Maximo's role | Holds the evidence; people hold the duty | Maximo can hold the evidence

## 03 Constraints and plan
BAR: Constraints and plan
NARRATION:
The constraints on the team were tight. There was no budget for new software. An upgrade was already fixed for next year, so every change had to survive it. Only standard product features could be used, with no custom code. And the maintenance contractor could not be asked for major process changes in the middle of its contract.

The plan ran for sixteen weeks: agree the scope and the safety-critical classes, profile the data, fix the hierarchy, split the door sets, resolve duplicates and orphans, configure evidence capture and audit, build the report, and finish with the same trial request, timed again.
QUESTION: Why plan the end test at the very start?
Because a trial request is a test everyone understands. The board does not need a lecture on data quality, completeness percentages or hierarchy rules. It needs to know that the answer now takes minutes, not days, and the same test before and after proves it.
SCREEN: flow
HEADING: Sixteen weeks, four constraints
- Constraints | No new software, survive the upgrade | no budget for new software
- Standard only | No custom code; contractor unchanged | Only standard product features
- The plan | Profile, fix, configure, report, re-test | The plan ran for sixteen weeks

## 04 What the data said
BAR: What the data said
NARRATION:
The team agreed nine safety-critical classes, from fire doors and dampers to dry risers and firefighting lifts, with mandatory fields for each. Then it profiled the data, read-only, on a reporting copy, never on production.

The queries used standard Maximo tables. Assets joined to the location ancestor table found the fire door records per block. Work orders joined to their specifications found inspections with a fail result. And a not-exists check on the originating record found failures with no follow-up work at all.

The numbers told the story. Three blocks had no complete floor levels. Sixteen hundred and ten fire doors were expected, but only nine hundred and ninety-three had their own record. Seventy-one records each stood for a whole set of doors. Thirty-eight safety-critical assets had no location. Almost a quarter of inspections were closed with no result. And a hundred and forty-six failed inspections had no linked repair.

None of this was anyone's fault. The doors were loaded as sets years ago, when nobody asked for evidence per door. Data reflects the questions people asked at the time, and the questions have changed. That framing mattered, because it turned a blame conversation into a plan, and it kept the contractor and the site teams on side for the work that followed.
SCREEN: window
HEADING: Profile on a reporting copy
- Doors | 1,610 expected, 993 individual records | Sixteen hundred and ten fire doors
- Sets | 71 records stood for groups of doors | Seventy-one records each stood
- Evidence | Quarter closed without result; 146 unlinked | a hundred and forty-six failed inspections
- Method | Read-only, never on production | never on production

## 05 Hierarchy first, then split the sets
BAR: Hierarchy, then the sets
NARRATION:
The first fix was the hierarchy, always the hierarchy, because if an asset's location is wrong, nothing else about it can be trusted. Missing floors were added to the three incomplete blocks. Duplicate locations were not deleted. They were made inactive, with a cross-reference to the survivor, so old reports still make sense.

Then the team tackled the door sets. Each grouped record was replaced by one record per door, tagged on site. The arithmetic was nine hundred and ninety-three individual records, plus five hundred and twelve doors from the sets, minus twenty-four duplicates, plus ninety-seven doors found on site. That makes fifteen hundred and seventy-eight, or ninety-eight per cent of the doors expected, and the remaining gap went onto a survey list with a date.
QUESTION: And the old inspection history on the set records, does that disappear?
The history does not disappear, because the set record is decommissioned, not deleted. Its work orders stay on it, and every new door carries a reference back to the set. Anyone asking about floor nine can still see the whole story, before and after the split.
SCREEN: flow
HEADING: From sets to single doors
- Hierarchy | Floors added; duplicates inactive, cross-referenced | Missing floors were added
- Arithmetic | 993 + 512 - 24 + 97 = 1,578 | fifteen hundred and seventy-eight
- Coverage | Ninety-eight per cent of expected doors | ninety-eight per cent of the doors expected
- History kept | Set decommissioned, not deleted | decommissioned, not deleted

## 06 Duplicates, orphans and evidence
BAR: Duplicates and evidence
NARRATION:
Duplicates followed a simple survivor rule: keep the record with the most work history, move open work and planned maintenance across, and decommission the other with a cross-reference. Every decision went into a survivor log, with the rule applied, the records involved and the person who approved it, so the clean-up itself can be audited later. The thirty-eight orphans were matched to survey data and placed in the right location, starting with the dampers and dry riser outlets in the tallest blocks.

Then came evidence capture, using standard configuration only. On safety-critical inspections, a result became required before completion, chosen from a list of pass, fail or no access. Remedial work was raised as follow-up work from the inspection, so the link to the failure is kept automatically. And no access triggers a re-visit, with each attempt recorded. That matters for flat entrance doors, where the duty is best endeavours, because the evidence of each attempt is part of the record.
QUESTION: Won't required fields slow the engineers down?
They only slow people down if you require too much. The rule applies to safety-critical inspection work types only, and reactive jobs, such as a dripping tap, close exactly as before. The contractor's engineers also got a fifteen-minute briefing on why each field matters, and honestly, that briefing did as much as the configuration.
SCREEN: check
HEADING: Evidence capture, standard features
- Survivor rule | Most history wins; others decommissioned | keep the record with the most work history
- Result required | Pass, fail or no access | pass, fail or no access
- Follow-up | Repair raised from the inspection | raised as follow-up work from the inspection
- No access | Re-visit triggered, attempts recorded | no access triggers a re-visit

## 07 Audit and documents
BAR: Audit and documents
NARRATION:
Next, the team turned to audit. The standard eAudit feature was switched on in Database Configuration for assets and work orders, and only on the attributes that evidence safety: status, location, actual finish and the result. Every change to those fields now writes a row recording what changed, who changed it, and when.
QUESTION: Why not audit everything, just to be safe?
Because huge audit tables slow the system and bury the signal. Audit what you would need to defend. And remember that audit cannot reconstruct the past, so record the date you switched it on, and state that date whenever you produce evidence.

Documents were the last piece of the evidence. Certificates in the old document library were tagged with the asset or location reference, so each one can be found from the record it proves. New certificates are attached straight to the work order or the asset, with a controlled document type, so nobody has to guess what a file called scan twelve contains. The contractor now uploads the certificate as part of closing the job, rather than sending a batch at the end of the month.
SCREEN: window
HEADING: Audit what you would defend
- eAudit | Assets and work orders, safety attributes | switched on in Database Configuration
- Fields | Status, location, actual finish, result | status, location, actual finish
- Start date | Audit cannot reconstruct the past | audit cannot reconstruct the past
- Certificates | Tagged by asset; controlled document type | with a controlled document type

## 08 Report, score and the second trial
BAR: Report and second trial
NARRATION:
A Microsoft Power BI report, built on a read-only copy, now shows every block on one page: safety-critical completeness, statutory tasks due against done, failures without a repair link, overdue remedial work, and no-access re-visits.

To keep the headline honest, the safety-critical sub-score is a weighted average of five measures you can check. Over the sixteen weeks it rose from about seventy-seven to about ninety-seven, and every one of the five inputs can be traced back to a query anyone can rerun. The rolling measures rise more slowly, because they still include the months before the change. That is expected, and it is worth saying out loud to the board. The new-work figures tell you the process is fixed. The rolling figures tell you how much old evidence is still weak.

In week fifteen, the team repeated the trial request for floor nine of Block four. They produced eight individual doors, each with its inspections, results, linked repairs, certificates and audit trail, plus a note explaining the split. It took forty minutes, instead of four days.
SCREEN: cards
HEADING: Week fifteen re-test
- Report | Five measures per block, read-only copy | Microsoft Power BI report
- Sub-score | About 77 rose to about 97 | from about seventy-seven to about ninety-seven
- Rolling measures | Rise slowly; say so to the board | The rolling measures rise more slowly
- Re-test | Forty minutes instead of four days | forty minutes, instead of four days

## 09 Upgrade and close
BAR: Upgrade and close
NARRATION:
There is one last step, and it is the one most teams forget. Everything was written into the requirements for the upgrade to Maximo Application Suite 9.2: the hierarchy rules, the result domains, the follow-up behaviour, the audit settings and the report. Maximo Manage keeps the same core applications, but every setting is re-tested after the upgrade, and the trial request is repeated there before Go-Live.

That matters because an upgrade is exactly when settings quietly change. A result field that was required can become optional again, an audit flag can be missed in a configuration export, or a report can point at a table that has moved. Writing the settings down as requirements turns them into test cases, and the trial request becomes the final acceptance test for the upgrade as well.

So fix the hierarchy first. Keep one record per door, with the history linked. And switch on audit before you need it. The article on the topic page at scaitechs.com has the full worked example, including the profiling queries and the scoring table. Next in the series: verifying an asset register during an FM mobilisation.

Thank you for watching this episode. The presenter and voice are AI-generated, and Saltmere Homes is invented. This video is general information only, not professional or legal advice, as at December twenty twenty-six. SCAITECHS LTD accepts no responsibility for errors, calculations, information or advice, and all companies, people, sites and figures are synthetic.
SCREEN: check
HEADING: Carry it through the upgrade
- Requirements | Every setting written into the upgrade scope | written into the requirements for the upgrade
- Re-test | Trial request repeated before Go-Live | the trial request is repeated there
- Takeaways | Hierarchy, one door per record, audit early | switch on audit before you need it

## SHORT
HOOK: Four days for one floor of fire doors, then forty minutes.
NARRATION:
A fictional housing provider, Saltmere Homes, has twelve high-rise blocks and runs IBM Maximo 7.6.1.2. Its board asked whether its records would stand up to a request from the regulator or a resident. So the team ran a trial: produce the full history of the fire doors on floor nine of Block four. It took three people four days, and the answer still had gaps.

Profiling the data showed why. Sixteen hundred and ten fire doors were expected, but only nine hundred and ninety-three had their own record, and seventy-one records each stood for a whole set of doors. Almost a quarter of inspections closed with no result, and a hundred and forty-six failures had no linked repair.

The fixes used standard features only. The hierarchy came first, with missing floors added. Each door set was replaced by one record per door, with the old set decommissioned, not deleted, so its history stays visible. Thirty-eight orphans were placed using survey data. Safety-critical inspections now need a result before completion: pass, fail or no access. Repairs are raised as follow-up work from the inspection. And eAudit was switched on for the attributes that evidence safety, with the start date recorded, because audit cannot reconstruct the past.

In week fifteen they repeated the trial request. Eight individual doors, each with inspections, results, linked repairs, certificates and audit. It took forty minutes instead of four days. The board got its answer in a form it understood: the same question, asked twice, with the time to answer it cut from days to minutes. And the settings were written into the upgrade requirements, so the result survives the move to Maximo Application Suite 9.2.

The article on the topic page at scaitechs.com has the full worked example. This is general information, not legal advice, and every organisation and number is invented.
SCREEN: flow
HEADING: Saltmere Homes, synthetic
- Before | Four days, three people, gaps | It took three people four days
- Fixes | Hierarchy, one door per record, results, audit | one record per door
- After | Forty minutes in week fifteen | forty minutes instead of four days

## REEL
HOOK: Eight fire doors, one asset record.
NARRATION:
A fictional housing provider tried to produce the history of the fire doors on one floor of a high-rise block. It took three people four days, because eight doors shared one asset record, inspections had no results and repairs were not linked. They fixed the hierarchy, gave every door its own record, made results required, raised repairs from the inspection and switched on eAudit. Fifteen weeks later the same request took forty minutes. The full worked example is on the topic page at scaitechs.com, and this is general information, not legal advice.
SCREEN: cards
HEADING: From days to minutes
- Cause | Eight doors on one asset record | eight doors shared one asset record
- Result | Four days became forty minutes | the same request took forty minutes

## PRONUNCIATION
TERM | spoken as
SCAITECHS | Sky Tecks
FM | F M
IBM Maximo 7.6.1.2 | I B M Maximo seven point six point one point two
Maximo Application Suite 9.2 | Maximo Application Suite nine point two
Maximo Manage | Maximo Manage
eAudit | E audit
Microsoft Power BI | Microsoft Power B I
Saltmere | Salt-meer
scaitechs.com | Sky Tecks dot com

## CHANGES
- R12: canonical topic-folder text 1sdPsGCaIwIpLjnazwd4rhyYi1XfoqSyx (BSAD Ep06 Golden Thread Twelve Blocks/v2); READY copy 19d_A0h-5kgYLqKhbSqTF6B5YOpZ6Zlwf superseded and not used.
- Converted to R01: nine chapters 01-09, one SCREEN each, challenger lines as QUESTION lines, Ada lines folded into narration.
- Narration lengthened to about 1,900 spoken words from content already in the episode: plan stages, survey list for the remaining door gap, document tagging rationale, report contents, settings carried into the upgrade scope.
- GeminiTech Ep06 (1Ts9V_dgYJltxJxe14Crl-UYGifS2jFEl) point 1 REJECTED: "eAudit is object-level only, no attribute-level choice". Evidence: IBM Maximo Database Configuration has an Audit Enabled flag per attribute as well as per object (IBM docs), so auditing chosen attributes is correct; wording kept, now "attributes".
- GeminiTech Ep06 point 2 REJECTED: "BSR not standalone, remains in HSE". Evidence: the Building Safety Regulator became a standalone body on 27 January 2026 (GOV.UK); line kept.
- Spelling "e-audit" changed to eAudit in text, spoken form in PRONUNCIATION (consistent with Gemini Ep03/Ep08 points).
- "Check the regulations and your legal advice" kept as "your legal adviser"; no 1-4 word stand-alone sentences; full R01 disclaimer at close; website line points to the topic page at scaitechs.com.
- Ep05/Ep07 step-numbering defect does not apply to this episode.
