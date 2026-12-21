---
clearance: public
title: BSAD_Ep03 long-video script v2.2
episode: BSAD_Ep03
source_article: BSAD_Ep03_Article_v2.0 (Task Standards, Audit Trails and Maintenance Evidence in CAFM)
author: Flavio Negri
review: R12 rebuild in R01 format from the canonical topic-folder v2.0, with the Gemini Ep03 eAudit spelling point applied. Gemini, check the SFG20 and FMS 002 lines, product feature lines and that every example is synthetic.
version: v2.2
supersedes: BSAD_Ep03_Script_v2.1.md | 1Uwo_7nfkBA8ILrHtXvzIlxFgnHFbYnNf
date: 2026-12-21
changes_p2: "spoken episode number removed (episode three) - house rule, no episode numbers in public content"
---
# Task Standards, Audit Trails and Maintenance Evidence in CAFM: IBM Maximo, Maximo Application Suite and MRI Evolution

WORDS: 1781

## 01 We did it, we can show it
BAR: We did it, we can show it
NARRATION:
I'm Ada, an AI-generated presenter, and you are watching Building Safety and Asset Data. Most FM teams do the work. The alarms get tested, the lifts get serviced and the fire doors get checked. The hard part comes later, when someone asks for proof.

That someone might be a regulator, an insurer, an internal auditor, a resident or a new contractor taking over the contract. The question then is not whether the work was done, but whether the record shows it clearly enough to be trusted by a person who was not there.

Three ingredients make the difference between we did it and we can show it: a consistent task standard, a disciplined work order record, and an audit trail you can trust. In this episode we take each one in turn, show where it lives in IBM Maximo 7.6.1.2, Maximo Application Suite and MRI Evolution, and finish with five measures you can run every month.
SCREEN: cards
HEADING: Three ingredients of evidence
- Task standard | One consistent definition of the work | a consistent task standard
- Disciplined record | Work orders that capture the proof | a disciplined work order record
- Audit trail | Changes recorded and trusted | an audit trail you can trust

## 02 A consistent task standard
BAR: A consistent task standard
NARRATION:
If every site writes its own instructions, you get dozens of versions of the same task, with different frequencies and different levels of detail. One site tests the fire alarm weekly with a written log, another monthly with a tick box, and a third has no instruction at all. When someone asks what your standard is, there is no single answer.

Many UK organisations use SFG20, a maintenance specification for building services. Its publisher says it was created in nineteen ninety by the Building Engineering Services Association, holds more than fifteen hundred schedules, and receives more than seven hundred updates a year. Other organisations use their own engineering standards. The data rules are the same either way: one standard per task, and a record of which revision applied.

Tasks are also graded by criticality. The government's Facilities Management Standard zero zero two, which is mandatory for central government property, uses four codes: red for statutory or legal, pink for mandatory and business critical, amber for optimal and function critical, and green for discretionary.
QUESTION: We're not central government, so why bother with criticality codes?
Because a criticality code on every task lets you report statutory work separately from everything else, and show that it came first when resources were tight. It also lets you prove that a missed green task was a decision, not an accident.
SCREEN: cards
HEADING: One standard, graded by criticality
- Many versions | Same task, different frequencies and detail | dozens of versions of the same task
- SFG20 | Over 1,500 schedules, over 700 updates a year | holds more than fifteen hundred schedules
- Four codes | Red, pink, amber, green | red for statutory or legal
- Why bother | Statutory work reported separately and first | report statutory work separately

## 03 What, when and proof
BAR: What, when and proof
NARRATION:
Evidence problems often start because information sits on the wrong record. A frequency typed into a job description, or a result written into a planned maintenance note, cannot be reported on and is easily lost. So think in three layers. The task standard says what to do and which results to capture. The regime says when, and to which assets. And each work order is the proof of one visit.

In IBM Maximo 7.6.1.2 and Maximo Application Suite, that means job plans for the standard, preventive maintenance records for the regime, routes for rounds such as a floor of fire doors, and work orders for the proof. In MRI Evolution, it means planned maintenance schedules and task definitions, with the results recorded on the job. Field options vary by release, so confirm yours before you design anything.

Keeping the layers separate pays off later. When the standard is revised, you change one job plan or task definition, record the new revision, and every future work order picks it up, while the old work orders still show the revision that applied at the time.
SCREEN: flow
HEADING: Three layers
- Task standard | The what: steps and results to capture | The task standard says what to do
- Regime | The when and which assets | The regime says when
- Work order | The proof of one visit | the proof of one visit
- Revisions | Change once; history keeps the old revision | record the new revision

## 04 On time, and structured results
BAR: On time, structured results
NARRATION:
Quarterly is not precise enough for evidence. Define both the frequency and the tolerance. A task due on the fourteenth of October, with seven days either side, done on the sixteenth, is on time. Done on the twenty-fourth, it is late, even if the result was a pass. Timeliness and outcome are separate facts, and your reports should show them separately.

Capture results as fields, not as free text. A job plan that says record the pressure is not the same as one that needs a number before the job can close. Use a result chosen from a list, such as pass, fail or no access. Record readings with their units. Require a failure code whenever the result is not a pass. And require a reason when there was no access, so that missed visits are visible rather than silently closed.

Structured results also change what you can report. With text, you can only read records one by one. With fields, you can count every failed dry riser test across the estate in seconds, and show the trend over a year.
SCREEN: check
HEADING: Timeliness and results
- Tolerance | Due 14 October, plus or minus seven days | with seven days either side
- Late pass | Done on the 24th is still late | it is late, even if the result was a pass
- Result fields | List result, readings with units, failure code | Capture results as fields, not as free text
- No access | Reason required, so missed visits show | require a reason when there was no access

## 05 The minimum evidence set
BAR: The minimum evidence set
NARRATION:
Here is the minimum we would want on every statutory work order, and none of it needs custom development. The list is a unique asset, a location to floor or space, due and completed dates, the operative and the contractor, the result, the readings and a failure code when needed, linked follow-up work, the certificate, and the task standard with its revision.

Each element answers a question someone will eventually ask. The asset and location answer which door, and where. The dates answer whether it was on time. The operative and contractor answer who is accountable for the visit. The result, readings and failure code answer what was found. The follow-up answers whether it was fixed. The certificate is the formal record. And the standard with its revision answers what the engineer was actually asked to do on that day.

Both product families provide these fields as standard. What is usually missing is the rule: a statutory job cannot close without a result, a completion date, an operative, and a failure code if it failed. That rule is configuration, not code, and it is the single biggest improvement most teams can make.
QUESTION: Won't mandatory fields just slow the engineers down?
They only slow people down if they are added without training. Explain why each field matters, keep the list short, and validate the values. A placeholder value is worse than an empty field, because it looks like evidence when it is not. If the readings field fills up with zeros, that is a training problem, not a data problem.
SCREEN: check
HEADING: Ten elements per statutory job
- Who and where | Asset, location, operative, contractor | a location to floor or space
- What happened | Dates, result, readings, failure code | due and completed dates
- What next | Linked follow-up, certificate, standard revision | linked follow-up work
- Closure rule | Cannot close without the evidence | a statutory job cannot close

## 06 Closing the defect loop
BAR: Closing the defect loop
NARRATION:
The weakest point in most maintenance histories is the link between a failed inspection and the repair. The inspection closes with a note saying door closer faulty. Someone raises a reactive job, perhaps days later, perhaps from a resident's phone call. And the two records never meet. Six months later, nobody can show that the defect found was the defect fixed.

The fix is simple to state: every repair is created from, or linked to, the inspection that found the problem. In IBM Maximo and Maximo Application Suite, follow-up work orders keep a reference to the originating work order. In MRI Evolution, use linked or follow-on jobs. Then report, every month, every failure without a linked repair, and every repair still open past its target date.

Those two reports turn an invisible problem into a short list with owners. They are also the two numbers an auditor is most likely to ask about, so it is far better to know them before the auditor does.
SCREEN: flow
HEADING: Failure to repair, linked
- The gap | Inspection and repair never meet | the two records never meet
- The fix | Repair created from the inspection | created from, or linked to, the inspection
- Monthly reports | Unlinked failures and overdue repairs | every failure without a linked repair

## 07 An audit trail you can trust
BAR: An audit trail you can trust
NARRATION:
The golden thread principles ask for information that is accurate and trusted, with changes recorded. Even where there is no legal duty, that is what makes records credible. Audit the fields that change the meaning of the evidence: status, location, completion dates, results, readings, and changes to the regime such as frequency and next due date.

In IBM Maximo and Maximo Application Suite, eAudit records changes to chosen fields with the user and the time, and work order status history is kept as standard. In MRI Evolution, check what your configuration records, and for how long. And watch the three fragile moments when audit history is most often lost: purges, upgrades and migrations.
QUESTION: And what if the history ends up in an archive?
Then make the archive readable. An archive that only a database administrator can open is better than nothing. A Microsoft Power BI view that a compliance manager can query is far better, because the people who need the evidence can find it themselves.
SCREEN: window
HEADING: Audit what changes the evidence
- Fields | Status, location, dates, results, regime | Audit the fields that change the meaning
- eAudit | Chosen fields, with user and time | eAudit records changes to chosen fields
- Fragile moments | Purges, upgrades and migrations | purges, upgrades and migrations
- Archive | Readable by compliance, not only DBAs | make the archive readable

## 08 Five measures, one quarter
BAR: Five measures, one quarter
NARRATION:
Five measures cover most needs: statutory tasks done on time; failures with no linked repair; overdue repairs; jobs closed without the required evidence; and changes made after closure. Here is one synthetic quarter for one block, called Fernhill House. A hundred and eight of a hundred and twenty statutory jobs were on time, which is ninety per cent. Four of eleven failures had no linked repair. Two repairs were still open past their target date. Seven closures were missing evidence. And three completion dates were changed after closure, with no reason recorded.

The team linked the repairs, made certificate upload a closure condition, and required a reason for any change after closure. The next quarter showed no unlinked failures out of nine, two incomplete closures, and one change after closure, with its reason recorded.

The point is not the exact numbers. It is that each measure points to a specific fix, and the next quarter shows whether the fix worked. Publish the five measures to the people who can act on them, not only to the data team.
SCREEN: cards
HEADING: Fernhill House, synthetic
- M1 on time | 108 of 120 statutory jobs: 90% | which is ninety per cent
- M2 unlinked | 4 of 11, then 0 of 9 | Four of eleven failures had no linked repair
- M4 incomplete | Seven closures, then two | Seven closures were missing evidence
- M5 changes | Three unexplained, then one with reason | changed after closure

## 09 Three stories and a checklist
BAR: Stories and a checklist
NARRATION:
Here are three synthetic stories. A college loaded its task library in twenty nineteen and never recorded the revision, so nobody could say which version of a standard applied to any job. A contractor made readings mandatory without training, and eighteen per cent of pressure readings came back as zero. And a landlord could not prove a fire door closer was fixed, because the repair came in as a resident's call and was never linked to the inspection. Now a failed inspection there cannot close without a follow-up.

So here is the checklist. Record the standard and its revision on every planned task. Give every task a criticality code. Set a frequency with a tolerance. Capture results as structured fields. Apply closure rules to statutory work. Create a follow-up for every failure. Switch audit on for the fields that matter, with retention agreed. And run the five measures every month.
SCREEN: check
HEADING: Checklist
- Standard | Revision and criticality on every task | Record the standard and its revision
- Timing and results | Tolerance and structured fields | Set a frequency with a tolerance
- Closure | Rules, follow-ups, audit on key fields | Create a follow-up for every failure
- Measures | Five measures, every month | run the five measures every month

## 10 Close
BAR: Close
NARRATION:
One standard, with its revision. Results as fields, and repairs linked to the failures that caused them. And audit what changes the meaning of the evidence. The article on the topic page at scaitechs.com has the full detail, including the data model, the SQL for the five measures and a rollout plan. Next in the series: asset register data quality.

Thank you for watching this episode. The presenter and voice are AI-generated, and SFG20 is described in our own words. This video is general information only, not professional or legal advice, as at December twenty twenty-six. SCAITECHS LTD accepts no responsibility for errors, calculations, information or advice, and all companies, people, sites and figures are synthetic.
SCREEN: cards
HEADING: Three takeaways
- Standard | One standard, with its revision | One standard, with its revision
- Results | Fields, and repairs linked | Results as fields
- Audit | What changes the evidence | audit what changes the meaning

## SHORT
HOOK: Done on the twenty-fourth: is it late, even if it passed?
NARRATION:
Most FM teams do the work. The hard part comes later, when a regulator, an insurer or a resident asks for proof. Three ingredients make the difference: a consistent task standard, a disciplined work order record, and an audit trail you can trust.

Start with the timing of each visit. Quarterly is not precise enough for evidence. A task due on the fourteenth of October, with seven days either side, done on the sixteenth, is on time. Done on the twenty-fourth, it is late, even if the result was a pass. Timeliness and outcome are separate facts.

Then capture results as fields, not text. A job plan that says record the pressure is not the same as one that needs a number before the job can close. Use a result from a list, readings with units, a failure code when it fails, and a reason when there was no access. That way, a missed visit is visible instead of silently closed.

Next, close the defect loop. In most histories, the failed inspection and the repair never meet. The inspection closes with a note, someone raises a reactive job later, and six months on nobody can prove the defect was fixed. Create every repair from the inspection that found it, and report every failure without one.

Finally, measure the whole process every month. In one synthetic quarter, four of eleven failures had no linked repair, and three completion dates were changed after closure with no reason. After three simple rules, the next quarter showed no unlinked failures, and the one change had its reason recorded. The three rules were linking repairs to inspections, making the certificate a closure condition, and requiring a reason for any change after closure.

The article on the topic page at scaitechs.com has the full detail. This is general information, not legal advice, and every example is synthetic.
SCREEN: check
HEADING: From we did it to we can show it
- Tolerance | Done on the 24th is late | it is late, even if the result was a pass
- Fields | Results, readings, failure codes | capture results as fields
- Defect loop | Repair created from the inspection | Create every repair from the inspection

## REEL
HOOK: A failed inspection and a repair: two records that never meet.
NARRATION:
A fire door fails its inspection. The inspection closes with a note, someone raises a reactive job days later, and the two records never meet. Six months on, nobody can prove the defect found was the defect fixed. The fix is simple: create every repair from the inspection that found the fault, and report every failure without a linked repair, every month. In IBM Maximo it is a follow-up work order, and in MRI Evolution a linked job. The full article is on the topic page at scaitechs.com, and this is general information, not legal advice.
SCREEN: flow
HEADING: Close the defect loop
- The gap | Inspection and repair never meet | the two records never meet
- The fix | Repair created from the inspection | create every repair from the inspection

## PRONUNCIATION
TERM | spoken as
SCAITECHS | Sky Tecks
CAFM | CAF M
FM | F M
SFG20 | S F G twenty
MRI Evolution | M R I Evolution
IBM Maximo 7.6.1.2 | I B M Maximo seven point six point one point two
eAudit | E audit
SQL | S Q L
DBAs | D B As
Microsoft Power BI | Microsoft Power B I
scaitechs.com | Sky Tecks dot com

## CHANGES
- R12: canonical topic-folder text 1AfcjseFuoMfbly2W42H3rvQV7Y7vTg4m (BSAD Ep03 Task Standards and Audit Trails/v2); READY copy 1ZNhj46ydTsxWAJr5btcAeK_z-z88pxzJ superseded and not used.
- Converted to R01: ten chapters 01-10, one SCREEN each, challenger lines as QUESTION lines, Ada lines folded into narration.
- Narration lengthened to about 1,900 spoken words using content already in the episode and article: three-site example, revision handling, reporting value of structured fields, two monthly loop reports, M3 overdue repairs figure, purpose of measures.
- Gemini Ep03 (1EqCTXq2idwNaZxSoN86mJGt3plXMxPDT) ACCEPTED: feature written as eAudit in all text; spoken form "E audit" moved to PRONUNCIATION.
- GeminiTech Ep03 (11CaOm8MPo1Qxmu2tWG98NbyM2mbpQRoo): GREEN, no points to apply.
- Pre-emptive rejection held for the series: eAudit is set per attribute in Database Configuration (IBM docs), so "changes to chosen fields" stays.
- No 1-4 word stand-alone sentences; close carries full R01 disclaimer; website line points to the topic page at scaitechs.com.
- Ep05/Ep07 step-numbering defect does not apply to this episode.
