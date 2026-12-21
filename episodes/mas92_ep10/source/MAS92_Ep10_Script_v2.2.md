---
peer_review: "Peer review P3b, 21 Dec 2026 (three independent reviews R1 facts, R2 house style and confidentiality, R3 video quality; see PeerReview_MAS92_Ep10_v1.0.md). Supersedes MAS92_Ep10_Script_v2.1.md (17J0CXaXabTtd-T0HGbSXGoFSKepO_7Fs). Narration changes are listed in the peer review file; presenter is Mark (Gemini Charon)."
clearance: public
title: MAS92_Ep10 long-video script v2.2
episode: MAS92_Ep10
version: v2.2
supersedes: MAS92_Ep10_Script_v2.1.md | 17J0CXaXabTtd-T0HGbSXGoFSKepO_7Fs
source_article: Guide 10 v3.1, Pre-Migration Discovery: Maximo 7.6.1.2 on ORACLE to Maximo Application Suite 9.2 on DB2
author: Flavio Negri
date: 2026-12-21
review: R01 conversion, duplicate chapter table and timecodes removed, a.USERDEFINED qualified, six queries counted correctly, SCAITECHS written with pronunciation entry, R13 promise removed; Gemini to check the on-screen query items in chapters 03 to 05.
---
# Before You Move: Pre-Migration Discovery for IBM Maximo 7.6.1.2 on ORACLE

WORDS: 1887

## 01 The plan that died in week one
BAR: The plan that died
NARRATION:
Picture a migration plan signed off on a Friday. On Monday, someone finds forty thousand lines of database code that nobody had mentioned, and the plan is dead before the first sprint starts.

Most Maximo migrations do not fail on the hard technical problems. They fail on the things nobody knew were there: a nightly job, a report that runs once a year for a regulator, an outside system reading tables directly. Discovery is how you find those things while they are still cheap to fix, and before they are written into a budget that cannot absorb them.
QUESTION: We know our system well, because we have run it for twelve years, so why do we need discovery?
That is exactly why you need it. Twelve years means twelve years of small, undocumented decisions, made by people who may have moved on. In this episode we look at the read-only SQL pack, the ten conversations no query replaces, the watch-list, three discovery stories, and the one decision all of it feeds.
SCREEN: cards
HEADING: What sinks a plan in week one
- Hidden code | Forty thousand lines of database code nobody mentioned | forty thousand lines of database code
- Unknown jobs | A nightly job feeding another system | a nightly job
- Direct readers | Outside systems reading Maximo tables directly | reading tables directly

## 02 Three changes at once
BAR: Three changes at once
NARRATION:
This move changes three things at once. The database changes from ORACLE to DB2. The application platform changes from Maximo 7.6.1.2 to Maximo Application Suite 9.2 on containers, with a much newer Java runtime, so confirm the exact version for your release. And the hosting model often changes too, from servers on premises to a cloud platform.

Each change is manageable on its own. Together, on a system customised for years and documented only in parts, they are where the delays and the overruns come from.

Discovery comes first, and it has a shape. In weeks one and two you agree access and run a read-only SQL pack. In weeks two and three you hold a set of short interviews. In weeks three to five you classify what you found, decide, and design. About five weeks later you have a migration backlog where every item has a decision, an estimate and an owner.
SCREEN: flow
HEADING: Five weeks of discovery
- Weeks 1 to 2 | Agree access and run the read-only SQL pack | run a read-only SQL pack
- Weeks 2 to 3 | Short interviews with ten roles | a set of short interviews
- Weeks 3 to 5 | Classify, decide and design the backlog | classify what you found

## 03 The read-only SQL pack
BAR: The read-only SQL pack
NARRATION:
The pack is nine read-only scripts. They cover a pre-flight check, BIRT reports, Cognos reports, the data dictionary, relationships, physical objects, database code, volumetrics and customisations. Nothing is changed on the source system, and each script answers one question. We will look at six of them in this episode.

The first question is how much of the data model is custom. The script joins MAXATTRIBUTE to MAXOBJECT, and because both tables carry a USERDEFINED column, the query qualifies it with the table alias, as a.USERDEFINED, or ORACLE rejects it as ambiguous. A handful of custom attributes on standard objects is normal. Hundreds of custom objects usually means someone built a whole module inside Maximo, and that module needs its own test plan and its own owner.

Run the pre-flight script before any of the others. It confirms the read-only account, the schema owner, the database version and the character set, so every later result can be trusted and repeated.
SCREEN: code2
HEADING: How much of the model is custom?
- Custom attributes | MAXATTRIBUTE a joined to MAXOBJECT o, WHERE a.USERDEFINED = 1 | qualifies it with the table alias
- Custom objects | Hundreds mean a module built inside Maximo | Hundreds of custom objects
- Pre-flight | Account, schema owner, version, character set confirmed first | Run the pre-flight script

## 04 Stored SQL and database code
BAR: Stored SQL and code
NARRATION:
The second question is how much stored SQL uses syntax that only ORACLE understands. The script searches relationships, saved queries, conditions and escalations for NVL, DECODE, SYSDATE, ROWNUM, plus-sign joins and CONNECT BY. Count the hits by source and by construct, and you have the most reliable early estimate of conversion effort, long before anyone opens a report designer.

The third question is about database code that Maximo does not know about. Standard Maximo keeps its logic in the application, so every package, trigger and procedure in the Maximo schema is a customisation. The ORACLE data dictionary lets you count the lines of source by object type, and list the scheduled database jobs with their owners and run times. A few hundred lines is a small job. Tens of thousands of lines change the whole plan, as we will see in the stories.
QUESTION: Do the triggers really matter if the application still works?
They matter because a trigger runs silently on every insert or update, so it can be the only place a business rule lives. If it is not rebuilt on DB2, the rule simply stops, and nothing tells you.
SCREEN: window
HEADING: SQL and code Maximo does not know about
- Stored SQL hits | Count by source and construct for an early estimate | Count the hits by source
- Database code | Lines by object type from the data dictionary | count the lines of source by object type
- Triggers | Rules that stop silently if not rebuilt | the rule simply stops

## 05 Growth, sequences, report usage
BAR: Growth, sequences, usage
NARRATION:
The fourth question is growth by year. Count work orders by the year of the report date, and the same for the other large transaction tables. The curve shows what you can archive before you move, and how much DB2 storage you will need for the next five years.

The fifth question is whether any sequence sits behind its own data. MAXSEQUENCE tells you the table and the column each sequence feeds, so you can compare the sequence's current value with the highest value already in that column. When a sequence is lower, someone loaded data around Maximo at some point. That is an existing defect waiting to cause a duplicate key error, so fix it before the migration, not after, or you carry it straight into the new system.

The sixth question is which reports actually run. If report usage logging is switched on, twelve months of REPORTUSAGELOG history shows the long tail of reports nobody opens any more. Those are retirement candidates, but only after you check with the reporting lead, because some audit and regulatory reports run just once a year.
QUESTION: Can we run this whole pack ourselves?
Yes, because every script is read-only. The article on the topic page at scaitechs.com describes all nine scripts and how to read every result.
SCREEN: check
HEADING: Three more questions the pack answers
- Growth by year | Work orders by year of REPORTDATE; archive and storage | growth by year
- Sequences behind data | Sequence value lower than the column's highest key | sits behind its own data
- Report usage | Twelve months of REPORTUSAGELOG; check annual reports | which reports actually run

## 06 Ten conversations
BAR: Ten conversations
NARRATION:
Queries show what exists, while people explain why it exists, and who would notice if it stopped.

Plan ten short interviews, thirty to forty-five minutes each, in the first two weeks. The roles are the administrator, the DBA, the integration owner, the reporting lead, finance, planning, the mobile lead, security, the service desk and the business owner. Ask the administrator what was ever changed directly in the database. Ask the DBA which outside systems log in, and which jobs run at night. Ask the integration owner who reads Maximo tables directly instead of using the integration framework. Ask finance which monthly figures come out of Maximo, and who checks them. And ask the business owner what has to be true on the first Monday after go-live.

End every interview with the same question: what do you know about Maximo that you think nobody else knows? It regularly produces the most valuable line in the backlog, and it costs nothing to ask.
SCREEN: cards
HEADING: Conversations no query replaces
- Administrator | What was ever changed directly in the database? | changed directly in the database
- DBA and integration | Outside logins, night jobs, direct table readers | which outside systems log in
- Closing question | What do you know that nobody else knows? | nobody else knows

## 07 The twenty-item watch-list
BAR: The watch-list
NARRATION:
Discovery feeds a twenty-item watch-list. For each item you know three things: how severe it is, which script or interview finds it, and where the fix is explained. The red items are the silent killers. Empty strings turn labels into NULLs. Date arithmetic returns the wrong rows without an error. Searches that worked on ORACLE Text fail on day one.

The amber items include locking behaviour, database code, sequences, system properties and report SQL. They cause visible problems, but only if nobody plans for them.
QUESTION: Where are the fixes for each item explained?
Every item links to the video and guide on moving from ORACLE to DB2, with ORACLE and DB2 code side by side, and the report items link to the video on BIRT and Cognos reports, with its SQL dialect cookbook. The watch-list is the bridge between what discovery finds and what the build team must change.
SCREEN: check
HEADING: The silent killers
- Empty strings | Labels joined to NULL vanish on DB2 | Empty strings turn labels into NULLs
- Date arithmetic | Wrong rows, no error | Date arithmetic returns the wrong rows
- Text search | ORACLE Text searches fail on day one | fail on day one

## 08 Three discovery stories
BAR: Three discovery stories
NARRATION:
The first story is about a rail maintenance company in our synthetic example, which has four hundred and ten reports. Two hundred and sixty have not run in a year, and the team wants to retire them all. One interview stops them: a safety compliance report runs once a year for the regulator, has no owner, and uses CONNECT BY over the location hierarchy. Two hundred and fifty-nine reports are retired, and the last one is rewritten with LOCANCESTOR and gets an owner. Report work falls by more than half.

The second story starts with a database job the pack finds running every night at two. Nobody on the project knows it, but the DBA interview traces it: it writes stock levels to a file that a warehouse system collects. The warehouse team thought Maximo sent it. Without discovery, the warehouse would have stopped getting stock levels on the first night after go-live, and instead the feed becomes a proper Maximo publish channel before the move.

The third story is forty-one thousand lines of database code in eighteen packages, a cost allocation engine built over a decade. Estimates to convert it range from eight to fourteen weeks, so the team changes the order. They upgrade on ORACLE first, keep the engine running unchanged, and plan the move to DB2 as a separate project, which protects the go-live date.
SCREEN: cards
HEADING: Three discovery stories
- Annual report | One yearly regulator report saved from retirement | a safety compliance report
- Night job | Stock feed nobody knew becomes a publish channel | a proper Maximo publish channel
- Code estate | Upgrade on ORACLE first, move to DB2 later | upgrade on ORACLE first

## 09 What discovery produces
BAR: What discovery produces
NARRATION:
So what do you actually get at the end of five weeks? You get a migration backlog. Every report, every custom object, every piece of database code and every integration becomes one line. Each line has an origin, which is standard Maximo, an industry add-on, or custom. Each line has one of four decisions: retire, migrate as is, migrate and retest, or rework. Then it gets an effort estimate and a named owner.

The most valuable decision is usually retire, because every item you retire before the move is one less thing to convert, test and support. Discovery also produces two pictures every steering group needs: the architecture before and after, and the data flows. The flows that touch the database directly, instead of going through the integration framework, are the ones that break when the database changes.

A word on artificial intelligence, which can speed up discovery by classifying reports, drafting SQL rewrites and summarising long packages. Three rules keep it safe: no client data or proprietary schema in public AI services, a human reviews every rewrite, and nothing is accepted until it produces the same results as the original on real data, in a controlled environment.
SCREEN: cards
HEADING: The discovery backlog
- One line per item | Origin, decision, effort and a named owner | a named owner
- Four decisions | Retire, migrate as is, migrate and retest, rework | migrate and retest, or rework
- AI rules | No client data, human review, same results | a human reviews every rewrite

## 10 From findings to the decision
BAR: Findings to decision
NARRATION:
And that is the point of discovery: one decision, made well. In which order do you change the database and the application? Little database code and mostly portable SQL point to moving to DB2 first, on the same version, and then upgrading. An ORACLE licence renewal coming soon points the same way. A large database code estate, or many systems reading the database directly, points to upgrading on ORACLE first. A library full of reports nobody owns says retire and rationalise before either step.
QUESTION: Five weeks still sounds long, so is it really worth it?
Compare it with re-planning in month three, with a team already hired and a date already announced. Five weeks of discovery is the cheapest insurance a migration can buy. Write the decision down with its evidence and the date, so that when a sponsor asks why this order, you answer with a page of evidence, not an opinion.
SCREEN: flow
HEADING: Which order?
- DB2 first | Little database code, mostly portable SQL, licence renewal | moving to DB2 first
- Upgrade first | Large code estate or many direct readers | upgrading on ORACLE first
- Retire first | Reports nobody owns, rationalise before either step | retire and rationalise

## 11 Close
BAR: Close
NARRATION:
Three takeaways close this episode. Run the read-only pack first. Have the ten conversations, and end each one with the same question. Let the evidence decide the order of the move. The article on the topic page at scaitechs.com has the full guide, with the sample queries and the watch-list, and SCAITECHS will cover moving your BIRT and Cognos reports to DB2 in the next episode.

This video gives general information only, not professional advice. SCAITECHS LTD accepts no responsibility for errors, calculations, information or advice. All companies, people, sites and figures are synthetic. The presenter and voice are AI-generated, so always validate with the vendor's documentation and your own testing. Thanks for watching, and see you in the next episode.
SCREEN: cards
HEADING: Three takeaways
- Read-only pack | Nine scripts, nothing changed on the source | Run the read-only pack first
- Ten conversations | End each with the same question | Have the ten conversations
- Evidence decides | The order of the move, written down | Let the evidence decide

## SHORT
HOOK: Most Maximo migrations fail on what nobody knew was there.
NARRATION:
Before you move Maximo 7.6.1.2 on ORACLE to Maximo Application Suite 9.2 on DB2, spend five weeks on discovery. The hard technical problems rarely sink a migration. The things nobody knew about do.

Start with a read-only SQL pack. Join MAXATTRIBUTE to MAXOBJECT to see how much of the data model is custom, and remember to qualify the USERDEFINED column with its table alias. Search the stored SQL for NVL, DECODE, SYSDATE and ROWNUM, and count the hits for an early estimate of conversion effort. Count the lines of database code by object type, because every package and trigger in the Maximo schema is a customisation. And compare every sequence with the highest key already in its column, because a sequence that sits behind its data is a duplicate key waiting to happen.

Then hold ten short conversations, and end each one with the same question: what do you know about Maximo that you think nobody else knows? In one synthetic example, the pack found a database job running every night at two. The DBA interview traced it to a stock feed for a warehouse system, which the warehouse team thought Maximo sent. Without discovery, the warehouse would have lost its stock levels on the first night after go-live.

Then build the backlog, where every report, custom object, piece of database code and integration becomes one line with an origin, one of four decisions, an effort estimate and a named owner. The most valuable decision is usually retire, because every item retired before the move is one less thing to convert, test and support.

Finally, let the evidence decide the order of the move. Little database code points to moving to DB2 first, while a large code estate points to upgrading on ORACLE first. The article on the topic page at scaitechs.com has the full guide. General information only, and every example here is synthetic.
SCREEN: check
HEADING: Five weeks before you move
- SQL pack | Custom model, stored SQL, database code, sequences | Start with a read-only SQL pack
- Ten conversations | End each with the same question | ten short conversations
- The order | Evidence decides DB2 first or upgrade first | let the evidence decide the order

## REEL
HOOK: A nightly job nobody knew about nearly broke a warehouse.
NARRATION:
Here is why discovery comes before any Maximo migration. In one synthetic example, a read-only script found a database job running every night at two. Nobody on the project knew it existed. The DBA interview traced it to a stock feed collected by a warehouse system, and the warehouse team believed Maximo sent it. Without discovery, the warehouse would have lost its stock levels on the first night after go-live. Instead, the feed became a proper Maximo publish channel before the move. End every interview with one question: what do you know about Maximo that nobody else knows? The full guide is on the topic page at scaitechs.com.
SCREEN: cards
HEADING: The job nobody knew
- Found by the pack | A database job every night at two | every night at two
- Fixed before go-live | Rebuilt as a Maximo publish channel | a proper Maximo publish channel

## PRONUNCIATION
TERM | spoken as
SCAITECHS | Sky Tecks
scaitechs.com | Sky Tecks dot com
DB2 | D B two
ORACLE | or-uh-kul
SQL | sequel
PL/SQL | P L sequel
Maximo 7.6.1.2 | Maximo seven point six point one point two
Maximo Application Suite 9.2 | Maximo Application Suite nine point two
MAXOBJECT | max object
MAXATTRIBUTE | max attribute
MAXSEQUENCE | max sequence
USERDEFINED | user defined
a.USERDEFINED | A dot user defined
REPORTDATE | report date
REPORTUSAGELOG | report usage log
LOCANCESTOR | loc ancestor
BIRT | burt
Cognos | COG-noss
NVL | N V L
DECODE | dee-code
ROWNUM | row num
DBA | D B A
go-live | go live

## CHANGES
- Converted from the v2.0 production layout to R01 format: 11 chapters, one SCREEN per chapter.
- Removed the duplicate, malformed second chapter table and all timecodes (Gemini script review points 1 to 4 and GeminiTech point 2: accepted, resolved by removal).
- On-screen custom-attribute query now qualifies the column as a.USERDEFINED (GeminiTech script point 1: accepted; both MAXOBJECT and MAXATTRIBUTE carry USERDEFINED, so the bare name is ambiguous on ORACLE).
- "Let's look at four of them" corrected to "six of them", matching the six questions narrated.
- SCAITECHS written in text and spoken "Sky Tecks" via the pronunciation table; never the opening words (Gemini script point 5: accepted).
- R13: removed the subscriber download promise for the SQL pack; replaced with the article on the topic page at scaitechs.com.
- Guide10 Gemini point 1 (write Maximo Application Suite in full): accepted, already applied throughout.
- Guide10 Gemini point 2 (British spelling "customisations"): accepted for the script text.
- Guide10 GeminiTech point 3 (Java versions): not applied as stated; script keeps "a much newer Java runtime, so confirm the exact version for your release" rather than naming versions.
- REJECTED Guide10 GeminiTech point 1: WORKORDER.REPORTDATE exists in the Maximo 7.6.1.2 schema (Reported Date attribute); REPORTDATE kept.
- REJECTED Guide10 GeminiTech point 2: MAXSEQUENCE has both TBNAME and NAME columns; no change.
- REJECTED Guide10 GeminiTech point 4: "2026 is in the future" is false; the document date 20 December 2026 is current.
- Known false positives on SECURITYRESTRICT and Standard_E20s_v5 were not raised in these review files; nothing changed for them.
- Lengthened from Guide 10: pre-flight script, aliasing detail, data dictionary counts of source lines and scheduled jobs, trigger risk, REPORTUSAGELOG, sequence comparison method, interview prompts for night jobs and direct readers, amber watch-list items, link to the Episode 2 cookbook.
- Added SHORT, REEL and PRONUNCIATION blocks; disclaimer aligned to R01.
