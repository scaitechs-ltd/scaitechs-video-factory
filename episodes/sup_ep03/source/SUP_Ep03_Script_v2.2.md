---
clearance: public
title: SUP_Ep03 long-video script v2.2
episode: SUP_Ep03
source_article: SUP_Ep03_Article_v2.1 (Worked Example: Month-End Report Failure, v2.1)
author: Flavio Negri
review: R01 conversion; refresh-notification line corrected to Microsoft Learn (owner notified by default, other recipients can be added); 44% to 41% gap now traced to 146 completions awaiting supervisor approval. Gemini, check the arithmetic (1,784/4,350 = 41.0%; 1,930/4,350 = 44.4%; 4,095/4,350 = 94.1%) and the Microsoft Power BI refresh statement.
version: v2.2
supersedes: SUP_Ep03_Script_v2.1.md | 1hZxcd8KNvXz5jgBGonBqFGPsARNju6F2
date: 2026-12-21
changes_p2: "'in episode one' replaced by a reference to the level one to level three support video | stray ',.' punctuation in the opening line fixed | 'sequel server' written as SQL SERVER (pronunciation table keeps the spoken form) | episode number removed from the title line"
---
# Worked Example: Month-End Report Failure in MRI Evolution and Microsoft Power BI

WORDS: 2015

## 01 The morning it is due
BAR: The morning it is due
NARRATION:
Month-end is when a CAF M platform is judged by people who never log into it. Contract managers, finance teams and customers see the system only through its reports. If those numbers are wrong on the day they are due, every screen working perfectly does not help.

Here is our synthetic setting. A fictional facilities management provider, Organisation B, uses MRI Evolution for helpdesk and task management across a multi-site contract. On the third working day of each month it sends a Microsoft Power BI contract report to its customer. The headline measure is tasks completed within target. On the morning it is due, the contract manager opens the dashboard and sees forty-one per cent, against a usual range of ninety-two to ninety-six. The customer review meeting is at ten o'clock the next morning.
QUESTION: So is that a P one, with the customer about to see it?
It is a P two. The platform works and engineers are working normally, but a key contractual deliverable is failing on its due date, with no acceptable workaround. That is exactly the example we used to define P two in the video on level one to level three support.
SCREEN: cards
HEADING: Organisation B, working day 3
- Headline measure | Tasks completed within target, usual range 92 to 96% | tasks completed within target
- The figure | 41% on the due date, review meeting next morning | sees forty-one per cent
- Priority | P2: key deliverable failing, platform otherwise working | It is a P two

## 02 Protect the deadline
BAR: Protect the deadline
NARRATION:
On a due date, support has two jobs pulling in opposite directions: find the real cause, and get a correct report out on time. A good P two response separates them in the first hour.

On the deadline track, the contract manager sends a holding message of three sentences. One figure is being validated against the source system, the report will follow this afternoon, and nothing is needed from the customer. It says nothing about causes, because none is known yet. On the diagnosis track, level two and level three work on the cause without any pressure to publish a guess. And a decision point is agreed for one o'clock, when the service owner chooses between releasing a reconciled report or releasing it with that measure clearly marked as under review.

That decision point prevents the worst outcome of all: a rushed number at eleven that has to be corrected again at four.
QUESTION: Doesn't a holding message make us look as if we have lost control?
It does the opposite, because a short, calm message before the customer notices shows that you check your own work. What damages trust is a second correction in the same week.
SCREEN: flow
HEADING: Two tracks, one decision point
- Deadline track | Three-sentence holding message, no causes guessed | sends a holding message
- Diagnosis track | Levels 2 and 3 find the cause without pressure | work on the cause
- Decision at 13:00 | Release reconciled, or mark the measure under review | a decision point

## 03 Level one in thirty-five minutes
BAR: Level 1: 35 minutes
NARRATION:
Level one did four useful things in thirty-five minutes. It ruled out the obvious: the refresh history showed a successful scheduled refresh at fourteen minutes past two, so this was not a refresh failure. It collected evidence into an evidence log: a screenshot of the measure with the filters visible, the refresh history entry, and last month's issued report at ninety-four point six per cent. It asked about recent changes, and the contract manager mentioned a new task category added in MRI Evolution two weeks earlier for a new service line. And it routed the ticket to level two, with level three reporting alerted, and that new category in the very first line.

QUESTION: Why does the first line of the ticket matter so much?
Because the next person reads the first line and decides where to look. A new category two weeks ago points straight at the cause. The evidence log also becomes the appendix of the root cause note.
SCREEN: check
HEADING: Level 1 triage
- Ruled out refresh | Scheduled refresh succeeded at 02:14 | ruled out the obvious
- Evidence log | Screenshot, refresh entry, last month's report | collected evidence into an evidence log
- Recent change | New task category two weeks earlier | asked about recent changes
- Routed with context | Level 2, Level 3 alerted, category first | routed the ticket to level two

## 04 The missing target
BAR: The missing target
NARRATION:
Level two checked the platform first. The new category was set up correctly in MRI Evolution, its tasks were being raised and completed, and most were finished well inside the target the contract manager expected. So the platform was not the problem.

Level three opened the Microsoft Power BI semantic model. The target for each task comes from a lookup table of categories and target hours, maintained by hand by the reporting team, outside the CAF M configuration. The new category was missing from it. Its tasks had no target, and the measure treated no target as not within target.

Here is the principle in one comparison. In the fragile pattern, the measure compares hours taken with a related target and never checks for a blank, so a missing target can turn silently into a fail, or a pass, with no warning. In the robust pattern, a missing target stays blank, the task is left out of the percentage, and it is counted on its own where everyone can see it. How blanks behave depends on your expression and data types, so test your own measures with a category that has no target. Never let a missing reference value turn silently into a pass or a fail.

And notice that the refresh succeeded. A report that refreshes successfully can still be wrong, because the refresh proves the data moved, not that the logic is still right.
SCREEN: code2
HEADING: Fragile versus robust measure
- Fragile | Compares against related target; no blank check | the fragile pattern
- Robust | Blank target stays blank, excluded, counted separately | a missing target stays blank
- Lesson | Successful refresh proves data moved, not logic | can still be wrong

## 05 Read-only queries
BAR: Read-only queries
NARRATION:
Level three confirmed the cause with three read-only queries against the reporting store. The names belong to an invented reporting extract, so adapt them to yours.

The first query rebuilds the headline with separate counts: tasks completed, tasks within target, tasks with no target and completions awaiting approval. It uses a half-open date range, on or after the first day of the month and before the first day of the next, so tasks completed late on the last day are never lost. The article shows the date handling for SQL SERVER, ORACLE and DB2.

The second query lists categories with no matching target. It returned one row: the new category, with two thousand three hundred tasks. The third query, using the same filter, looked for completions still awaiting supervisor approval when the extract ran. It found one hundred and forty-six tasks in existing categories, all completed on the last day of the month. The model scores a task as within target only once a supervisor has approved its completion, and those supervisors had approved them between eight and ten on the due date, well after the two o'clock extract.
SCREEN: window
HEADING: Three read-only queries
- Headline rebuild | Completed, within target, no target, awaiting approval | rebuilds the headline with separate counts
- No-target categories | One row: the new category, 2,300 tasks | categories with no matching target
- Awaiting approval | 146 existing-category tasks completed on the last day | awaiting supervisor approval

## 06 Why 94 became 41
BAR: Why 94 became 41
NARRATION:
Does the explanation account for the size of the error, and not just its direction? That is always worth checking. The month had four thousand three hundred and fifty completed tasks. The existing categories had two thousand and fifty, and nineteen hundred and thirty of them were completed within target: ninety-four point one per cent, which is normal.

Now add the two thousand three hundred tasks in the new category, all scored as failures. Nineteen hundred and thirty out of four thousand three hundred and fifty gives about forty-four per cent. That is the missing target. The remaining three points come from the one hundred and forty-six late-approved completions. At extract time they were not yet approved, so the existing categories showed only seventeen hundred and eighty-four within target. Seventeen hundred and eighty-four out of four thousand three hundred and fifty is forty-one per cent, exactly the figure on the dashboard.
QUESTION: Why bother with the arithmetic if you have already found the cause?
Because managers need to see that the cause explains the whole gap. If the numbers had not closed, there would have been a second problem still hiding, and the corrected report would have been wrong again.
SCREEN: flow
HEADING: From 94% to 41% (synthetic)
- Existing categories | 1,930 of 2,050 within target: 94.1% | ninety-four point one per cent
- Missing target | 2,300 tasks scored as failures: 44.4% | That is the missing target
- Awaiting approval | 146 unapproved completions: 1,784 of 4,350, 41.0% | late-approved completions

## 07 Reconcile, then release
BAR: Reconcile, then release
NARRATION:
The contract manager confirmed the agreed target for the new category in writing, which gave level three the authority to change a lookup that drives a contractual measure. The lookup was updated, an on-demand refresh was run, and the measure showed ninety-four point one per cent: four thousand and ninety-five of four thousand three hundred and fifty.

But it was not released yet. First came a three-way reconciliation. Check A was a direct count from the reporting store with the corrected lookup. Check B was the Microsoft Power BI measure after the refresh. Check C compared the existing categories with their usual behaviour. A and B matched exactly, C showed that nothing else had moved, and the no-target count was zero. Only then did the report go out.

It went out at three o'clock with a correction note of five plain sentences. The figure has been corrected, a new task category had not yet been added to the report's target table, the category now has the agreed target, all figures have been reconciled with the source system, and a check has been added so this cannot recur unnoticed. The note names no person and blames no system.
SCREEN: check
HEADING: Three-way reconciliation
- A: source count | 4,350 completed, 4,095 within target | a direct count from the reporting store
- B: report measure | Matches A exactly after the refresh | A and B matched exactly
- C: existing categories | 2,050 and 1,930, behaving normally | nothing else had moved
- Correction note | Five plain sentences, no blame | a correction note of five plain sentences

## 08 Root cause and health panel
BAR: Root cause and health panel
NARRATION:
The fix closed the ticket. The root cause actions stop the next one. A five whys analysis shows the change checklist had no reporting step, and nothing in the report showed tasks without a target.

So derive targets from the platform's own configuration where you can; whether your configuration exposes them in a reportable form is something to confirm for your release. Add update reporting lookups to the change checklist for new categories, sites and contracts. Close supervisor approvals for the month by the end of working day one, and run the final refresh after that. And make sure refresh alerts reach a mailbox someone reads. Microsoft Learn says Microsoft Power BI notifies the semantic model owner by default when a scheduled refresh fails, sends an email if the service disables the schedule after repeated failures, and lets you add other recipients. An owner mailbox nobody reads defeats all of that.

Above all, put a small data health panel on the first page of every contract report: tasks with no target, tasks on unknown sites, completions awaiting approval, negative durations, last refresh time and row count against last month. When it is green, the headline is probably right. When it is red, nobody sends the report until someone has looked.
QUESTION: Would the health panel have caught this one?
Mid-month it would have read tasks with no target, eleven hundred and forty and rising, two weeks before the deadline.
SCREEN: cards
HEADING: Actions that stop the next one
- Derive targets | One source of truth in the platform | derive targets from the platform's own configuration
- Close approvals first | Approvals closed by WD1, then final refresh | Close supervisor approvals
- Monitored alerts | Owner notified by default; add other recipients | add other recipients
- Health panel | No-target, awaiting approval, last refresh, row counts | a small data health panel

## 09 The same failure elsewhere
BAR: The same failure elsewhere
NARRATION:
The pattern is not specific to one product. In a synthetic retail chain of two hundred and sixty stores, a relocated store vanished from an S S R S contractor report because its new site code was not in a hard-coded region list inside a stored procedure. Hard-coded lists are lookups too. In a fictional private hospital group on Maximo Application Suite nine point two, urgent response times appeared to double after a clock change, because one date column was in UTC and the other in local time. And in a fictional leisure operator on IBM Maximo seven point six point one point two with SQL SERVER and BIRT, a manually re-run extract appended a month instead of replacing it.

When any report number is wrong, ask the same eight questions in the same order. Did it refresh, and when? Is the row count plausible? Do totals match a direct count from source? Is every reference value matched? Did reference data change this month? Did the report or model change? Are dates and time zones consistent? And is it wrong for everyone, or only for some users? In Organisation B, the fourth question found the cause. Without a sequence, people usually start at the sixth, and read every measure in the model.
SCREEN: cards
HEADING: Same lesson, different tools
- Retail chain, SSRS | Relocated store missing from a hard-coded list | Hard-coded lists are lookups too
- Hospital group | Response times doubled after a clock change | appeared to double after a clock change
- Leisure operator | Re-run extract appended a month | appended a month instead of replacing it
- Eight questions | Same order every time; question 4 found it | the same eight questions

## 10 Three months later
BAR: Three months later
NARRATION:
Three months later, the results showed whether the fix worked. No further corrections were issued in the quarter. The reports went out on the third working day in three months out of three, and the hand-maintained lookups fell from four to two. The health panel went red once at the rehearsal on the twenty-fifth, for a new site, and the problem was fixed before working day one and never reached the customer.

So here are the lessons to keep. A successful refresh can still be wrong. Every hand-maintained lookup needs an owner and a trigger in the change process. Put a health panel on every contract report, make sure the business has closed the month before the final refresh, reconcile before you release a corrected figure, and explain corrections plainly. The article on the topic page at scaitechs.com has the full detail, including the runbook and the lookup register. Next in the series, a worked example of escalating a data corruption issue.

This video is general information only, not professional advice. SCAITECHS LTD accepts no responsibility for errors, calculations, information or advice. All companies, people, sites and figures in it are synthetic. The presenter and voice are AI-generated.
SCREEN: check
HEADING: Three takeaways
- Refresh is not truth | A successful refresh can still be wrong | A successful refresh can still be wrong
- Own every lookup | Owner and trigger in the change process | needs an owner and a trigger
- Health panel | On every contract report, red stops release | Put a health panel on every contract report

## SHORT
HOOK: Forty-one per cent, on the morning the report is due.
NARRATION:
Forty-one per cent, on the morning the contract report is due, when the usual figure is ninety-four. That is what a contract manager at a fictional facilities management provider sees on the third working day. The platform is MRI Evolution, the report is in Microsoft Power BI, and the customer review is the next morning.

The first surprise is that the overnight refresh succeeded. A report that refreshes successfully can still be wrong, because the refresh proves the data moved, not that the logic is still right.

The cause was a new task category, added two weeks earlier. The report took its targets from a lookup table maintained by hand, and nobody had added the new category to it. Two thousand three hundred tasks had no target, and the measure counted no target as a failure. That alone took the headline from ninety-four to forty-four per cent. The last three points came from one hundred and forty-six completions still awaiting supervisor approval when the extract ran. Always check that your explanation closes the whole gap, not just its direction.

The team did not rush a number out. A short holding message went to the customer, the cause was fixed with the contract manager's written approval, and a three-way reconciliation proved the report matched the source before it was released with a plain correction note. From first call to issued report took just over six hours, all on the due date.

Then came the real fix. Never let a missing reference value turn silently into a pass or a fail. Put a data health panel on every contract report, showing tasks with no target and completions awaiting approval. And send refresh alerts to a mailbox someone actually reads. Microsoft Power BI notifies the owner by default, and you can add other recipients.

The article on the topic page at scaitechs.com has the full worked example, and all figures in it are synthetic.
SCREEN: cards
HEADING: Month-end report failure
- Refresh succeeded | The logic was still wrong | can still be wrong
- Missing target | 2,300 tasks scored as failures | Two thousand three hundred tasks had no target
- Health panel | No-target and awaiting-approval counts on page one | Put a data health panel on every contract report

## REEL
HOOK: The refresh succeeded, and the report was still wrong.
NARRATION:
The refresh succeeded, and the month-end report was still wrong. A contract report in Microsoft Power BI showed forty-one per cent instead of the usual ninety-four. A new task category had never been added to a hand-maintained target lookup, so two thousand three hundred tasks were scored as failures. Completions still awaiting supervisor approval took off the last three points. The fix is not just updating the lookup. Put a data health panel on every contract report, with a count of tasks that have no target, and make sure refresh alerts reach a mailbox someone reads. The full worked example is on the topic page at scaitechs.com.
SCREEN: check
HEADING: Before you send it
- No-target count | Missing lookups show up before the deadline | tasks that have no target
- Health panel | On page one of every contract report | Put a data health panel on every contract report

## PRONUNCIATION
TERM | spoken as
SCAITECHS | Sky Tecks
CAFM | CAF M
SSRS | S S R S
SQL SERVER | sequel server
DB2 | D B two
P2 | P two
WD1, WD3 | working day one, working day three
UTC | U T C
BIRT | birt
IBM Maximo 7.6.1.2 | IBM Maximo seven point six point one point two
Maximo Application Suite 9.2 | Maximo Application Suite nine point two

## CHANGES
- Converted to R01 format: ten chapters with BAR, NARRATION, QUESTION lines and one SCREEN per chapter with verbatim anchors; SHORT and REEL written out in full instead of cut plans; presenter and challenger cues folded into narration and QUESTION lines.
- Factual fix: the refresh line no longer says Microsoft Power BI tells only the owner. It now follows Microsoft Learn: the semantic model owner is notified by default, an email is sent if the schedule is disabled after repeated failures, and other recipients can be added.
- Arithmetic sharpened to match article v2.1: the drop from 44% to 41% is traced to 146 completions awaiting supervisor approval at extract time (1,784 of 4,350 = 41.0%), replacing "a few late completions"; the approvals close-off by WD1 and an "awaiting approval" health indicator were added.
- Deepened from article v2.1: evidence log, read-only queries with SQL SERVER, ORACLE and DB2 date handling, five whys, correction note wording, "three months later" results and the eight-question sequence.
- Confidentiality: the hospital estates scenario is now a fictional private hospital group and the leisure trust a fictional leisure operator, so no public bodies appear as clients; Maximo version given in full as IBM Maximo 7.6.1.2.
- Website reference now points to the article on the topic page at scaitechs.com; full disclaimer added to the close.
