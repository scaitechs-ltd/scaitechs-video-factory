---
clearance: public
title: SUP_Ep05 long-video script v2.2
episode: SUP_Ep05
source_article: Worked Example: A Six-Week Hypercare Plan After a CAFM Go-Live, article v2.0
author: Flavio Negri
review: R01 conversion; lessons count fixed (v2.0 said six lessons but listed four; v2.1 lists six, all drawn from events in the episode); lengthened with the day-in-week-one detail, reconciliation method and exit evidence. Gemini, please check the metrics (85 to 9 tickets, 48 to 70 per cent, 40 to 2 errors, 1,120 schedules, 41 articles) against article v2.0 and the Microsoft Power BI refresh statement against Microsoft Learn.
version: v2.2
supersedes: SUP_Ep05_Script_v2.1.md | 1-NskA0yVwMiWIe3x84v-2YVmz6wV3X7o
date: 2026-12-21
changes_p2: "spoken episode number removed (episode five / episode two) - house rule, no episode numbers in public content | Go-Live capitalised where used as a noun"
---
# Worked Example: A Six-Week Hypercare Plan After an MRI Evolution Go-Live, with Microsoft Power BI Reporting

WORDS: 1819

## 01 From principles to a plan
BAR: From principles to a plan
NARRATION:
I'm Ada, an AI-generated presenter, and you are watching Support and Hypercare. In an earlier video we set out the principles of hypercare. Today we turn them into a plan, week by week, for one synthetic Go-Live. Abstract advice like monitor the interfaces is easy to agree with and easy to skip. A table that says who runs which check at a quarter to eight, and what turns it red, is much harder to ignore.
Our synthetic organisation, which we'll call Organisation D, is a facilities management company moving a hundred and twenty sites in four regions onto MRI Evolution. It's migrating thirty-eight thousand assets, nine thousand four hundred planned maintenance schedules and a year of task history, with two hundred and forty mobile engineers, and reporting moving to Microsoft Power BI. Go-Live is a Monday at the start of a month. That gives a full week before the first weekend, and almost a full month of live data before the first month-end.
SCREEN: cards
HEADING: Organisation D, synthetic
- Scope | 120 sites, 4 regions, 38,000 assets | a hundred and twenty sites in four regions
- Schedules | 9,400 planned maintenance schedules migrated | nine thousand four hundred planned maintenance schedules
- Go-Live | Monday, first working day of the month | Go-Live is a Monday

## 02 Exit criteria signed early
BAR: Exit criteria signed early
NARRATION:
The plan runs for six weeks, so it covers the first month-end. It has four exit criteria. There must be no open priority one or priority two incident for ten working days. Interface errors must be below tolerance for two weeks. The first month-end must be issued and reconciled. And the knowledge base and runbooks must be accepted by the steady-state team.
The service owner signed those criteria three weeks before Go-Live. Deferred enhancements were out of scope, on a separate backlog with its own owner. That signature is what turns the exit decision in week six into a matter of evidence, not opinion. Without it, the exit meeting becomes a negotiation, and hypercare quietly extends because nobody can say what done looks like.
SCREEN: check
HEADING: Four exit criteria
- No P1 or P2 | None open for ten working days | for ten working days
- Interfaces | Errors below tolerance for two weeks | below tolerance for two weeks
- Month-end | First month-end issued and reconciled | issued and reconciled
- Signed early | Service owner signs three weeks before Go-Live | three weeks before Go-Live

## 03 A team that follows the risk
BAR: Staff to the risk
NARRATION:
Look at the shape of the team. The reporting lead ramps up towards month-end, when the contract pack is at risk. The functional and technical leads ramp down after it. And the steady-state support lead is there from day one, at half time, then full time for the last two weeks. Staffing should follow the risk, not stay flat.
QUESTION: Why keep the data migration lead, when the migration is finished?
The migration is finished on paper. But the first two weeks are when migrated-data questions arrive fastest, and only the person who wrote the mappings can answer them in minutes instead of days. Keep that person for at least the first fortnight, and release them once the questions slow down.
SCREEN: flow
HEADING: Staffing shape over six weeks
- Reporting lead | Ramps up towards month-end | ramps up towards month-end
- Steady-state lead | Half time from day one, full time later | there from day one
- Migration lead | Kept while data questions arrive fastest | the person who wrote the mappings

## 04 Six checks before half past eight
BAR: Checks before 08:30
NARRATION:
Every morning, before half past eight, the team runs six checks. They look at finance and HR interface errors, and at scheduled jobs, including planned maintenance generation. They compare record counts against the cutover baseline, check the Microsoft Power BI refresh status, compare new tickets against the forecast, and check the subcontractor portal sync. Each check has a written green and a written red, and every red becomes a ticket. A refresh that failed overnight is red, and so is a count that has moved against the baseline with no change to explain it. Writing the thresholds down in advance means the person running the check at a quarter to eight doesn't have to make a judgement call alone.
The refresh check has a story. Microsoft Power BI switches off a scheduled refresh after repeated failures and emails the owner. Here the owner was a project account whose mailbox nobody read. So the team checked refresh history directly every morning, and moving ownership to a monitored service account became a handover action.
SCREEN: check
HEADING: Morning health check
- Interfaces and jobs | Finance and HR errors, PM generation | finance and HR interface errors
- Counts | Record counts against the cutover baseline | against the cutover baseline
- Refresh owner | Unread project mailbox; move to a service account | a project account whose mailbox nobody read

## 05 A day in week one
BAR: A day in week one
NARRATION:
Here's a typical day in week one. The health check at a quarter to eight finds three leavers rejected by the HR feed, and it's a ticket before any user notices. Stand-up is at nine, for fifteen minutes. The fix is approved by half past ten. There's a drop-in session for the helpdesk after lunch, the daily note goes out at half past four, and the steady-state lead reviews the day's tickets at five. The daily note is short on purpose: what was checked, what turned red, what was fixed and what is still open, so the service owner can read it in two minutes.
Week one brought eighty-five tickets, and sixty-two per cent of them were how do I questions. The knowledge base grew from twelve articles to twenty-seven, because every repeated question became an article the same day. And on day three, the service owner agreed a standing rule: data fixes under fifty records, with a tested script and a backup, could be approved by the hypercare lead and reported at the next stand-up.
QUESTION: Isn't a standing approval rule just loosening control?
It's moving control to where the risk is. Small fixes still need a script, a backup and a reconciliation, and big ones still go to the service owner. It just stops a three-record fix waiting a day for a signature.
SCREEN: window
HEADING: Week one
- 07:45 | Health check finds three HR feed rejects | three leavers rejected by the HR feed
- Tickets | 85 in week one, 62 per cent how do I | sixty-two per cent of them
- Standing rule | Under 50 records, scripted, backed up | data fixes under fifty records

## 06 Week two: group by cause
BAR: Week two: group by cause
NARRATION:
In week two, the team stopped treating tickets one at a time and grouped them by cause. That changes the question from who is next in the queue to what is producing these tickets.
Slow task searches turned out to come from an unfiltered default query, and a filtered saved query fixed them for everyone at once. A security review found nine users with administrator rights left over from testing, and those rights were removed the same day. Grouping also showed which how do I questions kept coming back, so the drop-in sessions moved from general questions to the three tasks that caused most calls.
By the end of week two, new tickets were down to fifty-one a week. The fall came from removing causes, not from closing tickets faster.
SCREEN: cards
HEADING: Group tickets by cause
- Slow searches | Unfiltered default query replaced by a saved query | a filtered saved query fixed them
- Security | Nine leftover administrator accounts removed | nine users with administrator rights
- Fewer tickets | 85 down to 51 a week | down to fifty-one a week

## 07 The frequency unit problem
BAR: The frequency unit problem
NARRATION:
Now the most instructive issue of the six weeks, because it passed every check before Go-Live. In one region, planned maintenance wasn't generating properly. The frequency field held the number three in both systems. In the old system the unit was months, implied by the schedule type, but in MRI Evolution the field defaulted to weeks. Every three months became every three weeks. That affected eleven hundred and twenty schedules, in one region only, because only that region used the schedule type where the unit was implicit.
Why did the cutover reconciliation miss it? It counted schedules, and the count was right. It didn't compare next-due dates. A behaviour check would have taken each migrated schedule, compared its next-due date in the old system with the first date generated in MRI Evolution, and flagged any difference of more than a few days. The fix was one scripted correction for all eleven hundred and twenty, tested on a copy, approved, and checked against the old system's next-due dates for a sample of fifty.
QUESTION: So what's the lesson for the next migration?
Reconcile behaviour, not just counts. For planned maintenance, that means next-due dates. For costs, it means open balances. A count that matches only proves the records arrived.
SCREEN: code2
HEADING: Same value, different unit
- Old CAFM | Value 3, unit months, implied by schedule type | the unit was months
- MRI Evolution | Value 3, unit defaulted to weeks | the field defaulted to weeks
- Result | 1,120 schedules wrong in one region | eleven hundred and twenty schedules

## 08 Weeks three and four: rehearse, then close
BAR: Rehearse, then close
NARRATION:
Week three was the month-end rehearsal: the full Microsoft Power BI contract pack, run on month-to-date data. It found two real problems. A site was missing from the regional breakdown, and a cost measure double-counted tasks with two cost lines. Both were fixed and re-tested by Friday. The team also rehearsed the three-way reconciliation itself, so that on the real day it would take an hour, not a morning.
QUESTION: Would they really have found those problems on the due date anyway?
Yes, and with the customer waiting. A rehearsal in week three gives you five working days to fix structural problems calmly. Skip it, and you find them on working day three.
Week four was the real thing. A final refresh ran after the overnight extract, the data health panel was green, and the team reconciled task counts and costs three ways, across MRI Evolution, Microsoft Power BI and finance. One late purchase order explained the only difference. The contract pack went out on working day three, as planned.
SCREEN: flow
HEADING: Month-end, rehearsed first
- Rehearsal | Week three, on month-to-date data | the month-end rehearsal
- Findings | Missing site, double-counted cost lines | double-counted tasks with two cost lines
- Real month-end | Three-way reconciliation; pack on working day three | reconciled task counts and costs three ways

## 09 Weeks five and six: handover and exit
BAR: Handover and exit
NARRATION:
From week five, the steady-state team handled every new ticket under supervision, and ran the health check themselves. They reviewed the runbooks and rewrote two sections in their own words. The numbers tell the story. New tickets fell from eighty-five in week one to fifty-one, then thirty-two, twenty-four, fourteen and finally nine a week. Level one resolution rose from forty-eight to seventy per cent, and interface errors fell from forty a day to two.
At the exit meeting on the Thursday of week six, each criterion was assessed with evidence. The last priority two incident had closed ten working days earlier. Interface errors had been under tolerance for two weeks. Month-end was issued and reconciled. And the steady-state lead had signed acceptance of forty-one knowledge articles and three runbooks.
QUESTION: And does anything still open just carry on?
It carries on only if it has an owner. Every open issue was fixed, accepted with a workaround and an owner, or transferred with notes. A known issue without an owner and a review date is just a problem that's been forgotten politely.
SCREEN: window
HEADING: Six weeks of synthetic metrics
- New tickets | 85, 51, 32, 24, 14, 9 a week | finally nine a week
- Level one | Resolution 48 to 70 per cent | from forty-eight to seventy per cent
- Exit evidence | 41 articles and 3 runbooks accepted | forty-one knowledge articles and three runbooks

## 10 Six lessons, each with an owner
BAR: Six lessons
NARRATION:
Ahead of the exit, the team drafted the lessons for a one-hour review on the final Friday. There were six lessons, each with an owner and a destination.
The first is to reconcile behaviour, such as next-due dates, and put that into the migration checklist. The second is to agree the standing approval rule for small data fixes before Go-Live, not on day three. The third is to move datasets and scheduled jobs to monitored service accounts at cutover, so that no refresh failure lands in an unread mailbox. The fourth is to ask interface partners for their field limits during design. The fifth is to rehearse month-end on month-to-date data in week three. And the sixth is to remove administrator rights left over from testing before Go-Live, not in week two.
Each lesson went into a template, so the next Go-Live starts with it rather than rediscovering it.
SCREEN: check
HEADING: Six lessons
- Behaviour | Reconcile next-due dates, not just counts | to reconcile behaviour
- Approvals and accounts | Standing rule early; service accounts at cutover | monitored service accounts at cutover
- Design and rehearsal | Interface field limits; month-end rehearsal | rehearse month-end on month-to-date data
- Security | Remove test administrator rights before Go-Live | remove administrator rights left over

## 11 Adapting the template and close
BAR: Adapt, then close
NARRATION:
The template adapts to the business. A synthetic data centre operator moving from IBM Maximo 7.6.1.2 on ORACLE to Maximo Application Suite 9.2 on DB2 added a check for approvals stuck on critical plant. A trust of thirty-five schools treated the first week of term, not the Go-Live date, as week one. And a leisure resort moved its health check to six in the morning, because ride inspections had to sync before the gates opened. The lesson in each case is to know the business's own clock, and make the plan follow it.
To sum up, sign the exit criteria before Go-Live, staff to the risk, and reconcile behaviour, not just counts. This closes the Support and Hypercare series. The article on the topic page at scaitechs.com has the full detail, including the day-in-week-one timeline, the approval table and the exit pack.
This video is general information only, not professional advice. SCAITECHS LTD accepts no responsibility for errors, calculations, information or advice. All companies, people, sites and figures in the examples are synthetic. The presenter and the voice are AI-generated.
SCREEN: cards
HEADING: Three takeaways
- Exit criteria | Signed before Go-Live | sign the exit criteria before Go-Live
- Staffing | Staff to the risk, not flat | staff to the risk
- Reconcile | Behaviour, not just counts | reconcile behaviour, not just counts

## SHORT
HOOK: The number three passed every check, and broke eleven hundred schedules.
NARRATION:
After a synthetic Go-Live onto MRI Evolution, one region's planned maintenance stopped generating properly. The frequency field held the number three in both systems. In the old system the unit was months, implied by the schedule type. In MRI Evolution the field defaulted to weeks. So every three months became every three weeks, across eleven hundred and twenty schedules, in the one region that used that schedule type.
Why did nobody notice before Go-Live? The cutover reconciliation counted schedules, and the count was right. It didn't compare next-due dates. A count that matches only proves the records arrived. It doesn't prove they behave the same way.
The fix was one scripted correction for all eleven hundred and twenty schedules, tested on a copy, approved, and checked against the old system's next-due dates for a sample of fifty.
That incident was found and fixed inside a six-week hypercare plan that was built to catch exactly this kind of problem early. The exit criteria were signed by the service owner three weeks before Go-Live. Six health checks ran before half past eight every morning, and every red became a ticket. Staffing followed the risk, with the reporting lead ramping up towards month-end and the steady-state lead there from day one. Month-end was rehearsed in week three on month-to-date data, which found a missing site and a double-counted cost measure, so the real contract pack went out on working day three as planned. By week six, new tickets had fallen from eighty-five to nine a week, and level one resolution had risen from forty-eight to seventy per cent.
The lesson went into the migration checklist: reconcile behaviour, not just counts. For planned maintenance, compare next-due dates. For costs, compare open balances. The article on the topic page at scaitechs.com has the full plan, and the scenario is synthetic.
SCREEN: code2
HEADING: Same value, different unit
- Old system | Three, in months | the unit was months
- MRI Evolution | Three, defaulted to weeks | the field defaulted to weeks
- Lesson | Reconcile behaviour, not just counts | reconcile behaviour, not just counts

## REEL
HOOK: Is three in months or in weeks?
NARRATION:
During a synthetic Go-Live onto MRI Evolution, planned maintenance in one region went wrong. The frequency field said three in both systems, but the old system meant months and the new one defaulted to weeks. Eleven hundred and twenty schedules moved from every three months to every three weeks. The cutover reconciliation missed it because it counted schedules, and the count was right. It never compared next-due dates. So when you migrate, reconcile behaviour, not just counts. Compare next-due dates for planned maintenance and open balances for costs, before Go-Live and not after it.
SCREEN: code2
HEADING: Three what?
- Old system | Three months, implied by schedule type | the old system meant months
- New system | Defaulted to weeks | the new one defaulted to weeks

## PRONUNCIATION
TERM | spoken as
SCAITECHS | Sky Tecks
scaitechs.com | Sky Tecks dot com
MRI Evolution | M R I Evolution
Microsoft Power BI | Microsoft Power B I
CAFM | CAF M
HR | H R
PM | P M
P1, P2 | P one, P two
IBM Maximo 7.6.1.2 | I B M Maximo seven point six point one point two
Maximo Application Suite 9.2 | Maximo Application Suite nine point two
ORACLE | ORR-uh-kul
DB2 | D B two
07:45 | quarter to eight

## CHANGES
- Lessons count fixed: v2.0 announced six lessons but listed four. v2.1 lists six, all taken from events already in the episode: reconcile behaviour; standing approval rule before Go-Live; service accounts at cutover; interface field limits during design; month-end rehearsal in week three (chapter 08); removing test administrator rights before Go-Live (week-two security review).
- Converted to R01 format: eleven chapters with BAR, NARRATION, QUESTION lines and one SCREEN each; SHORT and REEL added.
- Lengthened from about 1,450 to about 1819 spoken words: scenario scale spoken (38,000 assets, 9,400 schedules, 240 engineers), exit criteria read in full, a separate week-two chapter (grouping by cause, 51 tickets), and the exit evidence moved into chapter 09.
- No subscriber download promise was present; the close points to the article on the topic page at scaitechs.com.
- Close now carries the full disclaimer; stand-alone one to four word sentences removed.
