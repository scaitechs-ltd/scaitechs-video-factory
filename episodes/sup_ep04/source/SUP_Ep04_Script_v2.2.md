---
clearance: public
title: SUP_Ep04 long-video script v2.2
episode: SUP_Ep04
source_article: SUP_Ep04_Article_v2.1 (Worked Example: Escalating a Data Corruption Issue, v2.1)
author: Flavio Negri
review: R01 conversion; IBM support line now refers to IBM Maximo 7.6.1.x (date unchanged, 30 September 2025); Organisation C recast from a public sector estates team to an invented property services company. Gemini, check the A_ASSET columns (EAUDITUSERNAME, EAUDITTIMESTAMP), the arithmetic (21 + 17 = 38 buildings; 612 of 1,940) and the IBM 7.6.1.x support date.
version: v2.2
supersedes: SUP_Ep04_Script_v2.1.md | 1yTd9wwgGYg2fefxRg1V_W9BwZiMoSB4q
date: 2026-12-21
changes_p2: "factual precision: IBM's paid extended and sustained support applies from release 7.6.1.3 (IBM end-of-support page), so Organisation C on 7.6.1.2 is not implied to qualify | 'sequel server' written as SQL SERVER (pronunciation table keeps the spoken form) | episode number removed from the title line | Go-Live capitalised where used as a noun"
---
# Worked Example: Escalating a Data Corruption Issue in IBM Maximo 7.6.1.2 from Level 1 to Level 3

WORDS: 2017

## 01 Just five wrong records
BAR: Just five wrong records
NARRATION:
Some of the most damaging incidents in enterprise asset management start as the smallest tickets. A planner notices five assets in the wrong building, offers to fix them by hand, and moves on. If it really is five records, that is the end of it. If it is not, five hand fixes hide a pattern that is still running every night, and the damage surfaces weeks later as maintenance done in the wrong place.

Here is our synthetic setting. A fictional property services company, which we call Organisation C, runs IBM Maximo seven point six point one point two on SQL SERVER for asset and planned maintenance management across a hundred and forty buildings it manages. Every night at two o'clock, a load brings in asset updates from a separate condition survey system: condition scores, attributes, and occasionally a location change, when a surveyor finds an asset somewhere other than the register says.

One more fact frames this story. IBM's end of support announcement states that regular base support for IBM Maximo seven point six point one point x ended on the thirtieth of September twenty twenty-five, with paid extended and sustained support options, from release seven point six point one point three, for customers planning an upgrade. Teams still on this release rely more and more on their own knowledge to find and fix problems like this one.
SCREEN: cards
HEADING: Organisation C (fictional)
- Platform | IBM Maximo 7.6.1.2 on SQL SERVER, 140 buildings | a hundred and forty buildings
- Nightly load | Survey updates at 02:00, including location changes | a load brings in asset updates
- Support status | Base support for 7.6.1.x ended 30 September 2025 | regular base support for IBM Maximo

## 02 Level one: route, do not fix
BAR: Level 1: route, don't fix
NARRATION:
The ticket arrives as a P four: five assets in the wrong building, with a workaround available. Level one collects the five asset numbers and opens each record's history. All five were changed by the same overnight load, under the integration user.

The knowledge base has a clear rule: location changes made by an automated process go to level two. So the ticket is routed, not fixed by hand. Level one also captures what level two will need straight away: the asset numbers, the change time and the name of the process.
QUESTION: It is only five records, so wouldn't fixing them by hand have been quicker?
Quicker today, yes, but the ticket would have closed as resolved, and the load would have run again that night. That routing decision is the most important moment in the whole story.

Is five records ever genuinely just five records? Yes, it is, when a person made the change. The question is never how many, but who or what made it. If the answer is a process and not a person, route it.
SCREEN: check
HEADING: Level 1 decision
- Check history | All five changed by the integration user | opens each record's history
- Knowledge base rule | Automated location changes go to Level 2 | go to level two
- Route, not fix | Capture assets, change time and process name | the ticket is routed, not fixed by hand

## 03 Level two: scale and priority
BAR: Level 2: scale and priority
NARRATION:
Level two confirms the change came from the integration user, not a person. One query in the application, filtering assets changed by that user in the last load window, finds about six hundred assets moved, across thirty-eight buildings. Then level two checks the records downstream. Preventive maintenance had already generated work orders against the wrong buildings for the following week.

So the priority goes up to P two, and the reason is written on the ticket: a systematic location change by the nightly load, about six hundred assets, future work orders affected, and the load runs again tonight. The priority was P four at ten past nine and P two by half past eleven.

A priority that changes is not a failure of triage. A priority that changes without a written reason is.
SCREEN: flow
HEADING: How the priority moved
- 09:10 P4 | Five assets, workaround available | P four at ten past nine
- 11:30 P2 | About 600 assets, future work orders wrong | the priority goes up to P two
- Written reason | Systematic, operational impact, recurs tonight | the reason is written on the ticket

## 04 Contain before you fix
BAR: Contain before you fix
NARRATION:
Should level two have stopped the load straight away? Pausing an interface has its own cost, so the decision belongs to the service owner, on a recommendation from level two, with the reason recorded in the decision log. Level two flagged it, and the service owner decided by quarter past twelve.

Three questions decide it: will the load run again before a fix is ready, is the damage growing with each run, and does anything urgent depend on tonight's data? Here the answers were yes, yes and no, so the load was paused.

If a load can run in a safe mode, for example condition scores only with no location changes, prefer that to a full pause, and agree how any backlog will be replayed in order. That decision at quarter past twelve is what kept the whole incident to two working days, because every night the load ran, the extent would have grown.
QUESTION: Who actually has the authority to pause an interface?
The service owner, every time. Support recommends, the owner decides, and the decision log records why.
SCREEN: check
HEADING: Three containment questions
- Runs again? | Before a fix is ready: yes | will the load run again
- Damage growing? | With each run: yes | is the damage growing
- Urgent dependency? | On tonight's data: no, so pause | does anything urgent depend

## 05 Level three: the partial match
BAR: Level 3: the partial match
NARRATION:
Level three finds the root cause. The survey system had changed its building reference format, adding a leading zero, so a synthetic code like B zero seven became B zero zero seven. The load matched building references with a partial match, so some new references now matched a different building whose code contained the same characters.

Here is the difference in one comparison. In the fragile version, any location whose code contains the reference can match, and the first one wins. A format change silently changes which building matches, and records that match nothing are skipped without a word. In the robust version, only an exact match on a normalised code within the right site is accepted. A format change then produces no match at all, and the record goes to an exception file for someone to review.
QUESTION: Why would anyone write a partial match in the first place?
Usually for convenience, because the codes did not quite line up on day one, so someone used like. It works perfectly, until the day the source changes its format. The leading zero did not cause this incident on its own. It exposed a load that guessed instead of stopping.
SCREEN: code2
HEADING: Fragile versus robust match
- Fragile | LIKE on the building reference, first match wins | the first one wins
- Robust | Exact normalised key, scoped by site | an exact match on a normalised code
- No match | Goes to an exception file for review | goes to an exception file

## 06 Measuring the exact extent
BAR: Measuring the exact extent
NARRATION:
Measuring the extent precisely is what turns a correction from guesswork into a controlled change. Level three used two independent sources.

The first was audit records. Organisation C had switched on Maximo's electronic audit for the asset location. That writes each change to an audit table, A underscore asset, with the user and the time of the change. Bruno Portaluri's Maximo blog has a clear walk-through of setting this up. Check the columns and audit behaviour in your own release. The second source was the previous night's backup, restored to a non-production copy, which gives each asset's location before the load.

Join the two with a read-only query and you get the exact list: asset, old location, new location and change time. A second read-only query finds the preventive maintenance work orders that inherited the wrong location. Run both on the copy and cross-check against the planners' own list.

The load updated nineteen hundred and forty assets that night, and six hundred and twelve had their location changed, in twenty-one buildings that lost assets and seventeen that wrongly gained them. There were a hundred and forty-seven future work orders, and none had started. One more row matters most. Before reversing anything, level three asked the survey team whether any of those moves were real. None were, and if some had been, they would have been left alone.
SCREEN: window
HEADING: Extent table (synthetic)
- Location changed | 612 of 1,940 assets updated that night | six hundred and twelve had their location changed
- Buildings | 21 lost assets, 17 wrongly gained them | twenty-one buildings that lost assets
- Work orders | 147 future PM work orders, none started | a hundred and forty-seven future work orders
- Legitimate moves | Zero, confirmed by the survey team | whether any of those moves were real

## 07 Pause, correct, reconcile
BAR: Pause, correct, reconcile
NARRATION:
Now the fix, in the right order, and the first step is not the correction but stopping the damage. The nightly load was already paused. The correction was prepared from the audit trail and the backup, tested on a copy of production, and checked against the extent list. A backup of the affected rows was taken, the change was approved and run, and the hundred and forty-seven work orders were cancelled with a recorded reason and regenerated against the right buildings. Then asset counts per building were reconciled, and all hundred and forty matched.
QUESTION: Did they just run an update statement on the database?
No, because for a few hundred assets, the safer default is the application route: re-send the correct locations through a supported mechanism, such as an inbound integration or M X loader, the tool by Bruno Portaluri. The application applies its business rules and keeps related data and history consistent. The database was used only to build the list and prove the result. If you ever do choose a direct update, follow the vendor's guidance, test it exhaustively, and make sure every related table the application normally maintains stays consistent.

Communication ran alongside, and planners got a four-sentence notice the same afternoon: which buildings were affected, do not issue next week's planned work for them until it is regenerated, reactive work is unaffected, and confirmation will follow by six the next evening. From first report to corrected data took two working days, and no maintenance was done in the wrong place.
SCREEN: flow
HEADING: The correction, in order
- Contain | Load paused with the owner's agreement | stopping the damage
- Application route | Integration or MxLoader, rules and history kept | the safer default is the application route
- Regenerate | 147 work orders cancelled and regenerated | cancelled with a recorded reason
- Reconcile | Counts per building, 140 of 140 match | all hundred and forty matched

## 08 Loads that fail safely
BAR: Loads that fail safely
NARRATION:
The deeper lesson is about design. A five whys analysis put the root cause in the process, not the data: the partial match was never reviewed after Go-Live, the load had no volume threshold and no exception route, and nobody had agreed with the survey system owner to announce format changes.

A load that meets something unexpected should stop or set it aside, not guess. Use exact matching on a normalised key, scoped by site. Send unmatched records to an exception file that someone reviews. Let the load change only the fields it owns, keep audit on every field it changes, and give each interface a dedicated integration user, so history shows exactly which process made a change.

And one simple rule would have turned this whole incident into a non-event. If a run would change the location of more than twenty assets, stop and alert. The load would have stopped at two in the morning, and someone would have looked at it over coffee.

Level three also wrote a five-line root cause note: the symptom, the leading zero and the partial match, the extent, the fix, and recommendations with owners. It went into the knowledge base, where the next analyst who sees an odd location change will find it. Three months later the survey system changed format again, and this time it was announced, tested and absorbed with no incident at all.
SCREEN: cards
HEADING: Designing loads that fail safely
- Exact matching | Normalised key scoped by site, exceptions reviewed | exact matching on a normalised key
- Volume threshold | Over 20 location changes stops and alerts | more than twenty assets, stop and alert
- Dedicated identity | One integration user per interface | a dedicated integration user
- Root cause note | Five lines, kept in the knowledge base | a five-line root cause note

## 09 The same pattern elsewhere
BAR: The same pattern elsewhere
NARRATION:
The pattern repeats across platforms and databases. At a synthetic highways contractor on IBM Maximo seven point six point one point two with ORACLE, a telematics feed quietly switched one batch of readings from miles to metres, and usage-based maintenance fired early on thirty-one vehicles.

In a fictional private hospital group on MRI Evolution, an HR sync matched on name and date of birth after an export dropped the employee number, and merged eighty-four requesters. Job updates went to the wrong people, so it was a data incident and a personal data incident at the same time.

And at a fictional telecoms tower operator on Maximo Application Suite nine point two with DB2, a bulk decommissioning script used the wrong list and closed twelve live sites. Tidy-up scripts are automated processes too. Every one of these began as a small, odd-looking ticket.
QUESTION: So what is the one question level one should always ask?
Who, or what, made this change? That single question is what saved Organisation C a week of maintenance in the wrong buildings.
SCREEN: cards
HEADING: Same pattern, other platforms
- Highways contractor | Miles became metres; PMs fired early on 31 vehicles | switched one batch of readings from miles to metres
- Hospital group | HR sync merged 84 requesters | merged eighty-four requesters
- Tower operator | Script closed 12 live sites | closed twelve live sites

## 10 Close
BAR: Close
NARRATION:
So here are the lessons to keep. Five wrong records is a symptom. Ask what process made the change, and route it if the answer is not a person. Re-assess the priority as the impact becomes clear, and write the reason down. Pause what is still causing damage. Measure the extent from audit records and a backup, read-only and on a copy, and confirm legitimate changes with the data owner. Correct through the application route, reconcile, and then redesign the load so that it stops and asks the next time it meets something it does not recognise. The pattern is the same on IBM Maximo seven point six point one point two, Maximo Application Suite nine point two or MRI Evolution, and on SQL SERVER, ORACLE or DB2.

The article on the topic page at scaitechs.com has the full detail, including the evidence and decision log, the read-only queries for all three databases, the correction package and the safe-load design table. Next in the series, a worked example of a six-week hypercare plan.

This video is general information only, not professional advice. Never correct production data without testing, a backup and approval. SCAITECHS LTD accepts no responsibility for errors, calculations, information or advice. All companies, people, sites and figures in it are synthetic. The presenter and voice are AI-generated.
SCREEN: check
HEADING: Three takeaways
- Ask who changed it | A process, not a person: route it | Ask what process made the change
- Measure extent | Audit records plus backup, read-only on a copy | Measure the extent from audit records
- Fail safely | Stop and ask on anything unexpected | stops and asks the next time

## SHORT
HOOK: Five wrong records can hide six hundred.
NARRATION:
Five wrong records can hide six hundred. A planner at a fictional property services company spots five assets in the wrong building in IBM Maximo. The ticket comes in as a P four, with a workaround, and the obvious move is to fix them by hand and close it before lunch.

Level one does something better. It opens each record's history and asks who made the change. All five were changed by the same overnight load, under the integration user. The knowledge base rule is simple: location changes made by an automated process go to level two. So the ticket is routed, not fixed by hand.

Level two runs one query and finds about six hundred assets moved across thirty-eight buildings, with next week's planned work orders already raised against the wrong places. The priority goes up to P two, with the reason written down, and the service owner pauses the load before it can run again.

Level three finds the cause. The survey system added a leading zero to its building codes, and the load used a partial match, so the new codes matched different buildings. Using audit records and last night's backup, level three measures the exact extent: six hundred and twelve assets and a hundred and forty-seven work orders, none started. The locations are corrected through the application, the work orders regenerated, and every building reconciled.

Then comes the real fix, which is about design. Match on exact keys, send anything unmatched to an exception file, and add a volume threshold. If a run would move more than twenty assets, stop and alert. Ask what process made the change, every time.

Every one of those steps is in the article on the topic page at scaitechs.com, with the read-only queries for SQL SERVER, ORACLE and DB2, and all figures in it are synthetic.
SCREEN: flow
HEADING: From P4 to P2
- Level 1 | Asks who made the change, routes it | asks who made the change
- Level 2 | About 600 assets, priority raised | about six hundred assets moved
- Level 3 | Exact extent from audit and backup | measures the exact extent

## REEL
HOOK: Five wrong records is a symptom.
NARRATION:
Five wrong records is a symptom, not the problem. In a synthetic IBM Maximo example, five assets showed up in the wrong building. The tempting move was to fix them by hand. Instead, level one asked what process made the change, and it was the overnight load. Behind those five were six hundred and twelve assets in thirty-eight buildings, because a source system had added a leading zero and the load used a partial match. The fix that matters is design. Use exact matching, an exception file, and one rule above all: if a run would move more than twenty assets, stop and alert. The full worked example is on the topic page at scaitechs.com.
SCREEN: check
HEADING: One question, one rule
- Ask first | Who or what made the change? | asked what process made the change
- Volume threshold | Over 20 moves in a run: stop and alert | stop and alert

## PRONUNCIATION
TERM | spoken as
SCAITECHS | Sky Tecks
SQL SERVER | sequel server
DB2 | D B two
A_ASSET | A underscore asset
MxLoader | M X loader
PM | P M
P2, P4 | P two, P four
B07, B007 | B zero seven, B zero zero seven
IBM Maximo 7.6.1.2 | IBM Maximo seven point six point one point two
IBM Maximo 7.6.1.x | IBM Maximo seven point six point one point x
Maximo Application Suite 9.2 | Maximo Application Suite nine point two

## CHANGES
- Converted to R01 format: ten chapters with BAR, NARRATION, QUESTION lines and one SCREEN per chapter with verbatim anchors; SHORT and REEL written out in full instead of cut plans; presenter and challenger cues folded into narration and QUESTION lines.
- Factual fix: "IBM's regular base support for Maximo seven point six point one ended" now reads "regular base support for IBM Maximo seven point six point one point x ended", matching IBM's end of support announcement and article v2.1; date unchanged (30 September 2025); paid extended and sustained support options mentioned.
- Confidentiality: Organisation C is no longer a public sector estates team; it is a fictional property services company managing 140 buildings, so no public body appears as a client. The highways depot became a fictional highways contractor for the same reason.
- Deepened from article v2.1: a separate containment chapter (three questions, safe mode, who decides), read-only extent and work order queries on a restored copy, five whys, the application-route correction with MxLoader credited to Bruno Portaluri, and the safe-load design rules.
- Website reference now points to the article on the topic page at scaitechs.com; full disclaimer added to the close.
