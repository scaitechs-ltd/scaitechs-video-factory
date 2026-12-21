---
clearance: public
title: MAS92_Ep01 long-video script v2.3
episode: MAS92_Ep01
version: v2.3
supersedes: MAS92_Ep01_Script_v2.2.md | 1aOaFllSnmB5RYC_RgwYc9eLD2fUBtbCB
source_article: Guide 01 v2.2, Moving Maximo 7.6.1.2 from ORACLE to DB2 on Azure (sections 5.5, 7A, 7B, 12A)
author: Flavio Negri
date: 2026-12-20
review: R01 conversion, R11 lead-ins joined, R13 subscriber-download promise removed, DB2 timestamp-duration example corrected; Gemini to check the duration arithmetic in chapter 05 and the stored-SQL table list in chapter 08.
---
# Moving IBM Maximo 7.6.1.2 from ORACLE to DB2: The Pitfalls That Break Go-Live

WORDS: 2034

## 01 Why this move goes wrong
BAR: Why this move goes wrong
NARRATION:
Here is the uncomfortable truth about moving a Maximo database from ORACLE to DB2: the data copy almost never fails. What fails is everything around it, such as a report that quietly drops a hundred people, an escalation that stops escalating, or a search box that errors on the very first morning.

Maximo itself is written to run on both ORACLE and DB2, and the standard application code does not care which one sits underneath. The trouble sits in the SQL that people wrote by hand over the years and stored as data inside Maximo: saved queries, conditions, relationship where clauses, automation scripts and report data sets. In this episode we find that SQL before it finds you.
QUESTION: If Maximo supports both databases, why not just copy the tables across and switch the connection?
Because the copy succeeds, and the problems arrive weeks later, one ticket at a time. Let's see why, one step at a time.
SCREEN: cards
HEADING: Three failures that never raise an error
- Missing people | A workload report silently drops technicians after the move | quietly drops a hundred people
- Dead escalation | Date logic translated word for word misfires without warning | an escalation that stops escalating
- Broken search | Text search fails on the first morning after go-live | a search box that errors

## 02 Same version, new database
BAR: Same version, new database
NARRATION:
IBM is clear on one point: you cannot upgrade an ORACLE-based Maximo into a DB2-based Maximo Manage in the same step. The platform change is a separate move. Most teams we see choose to do it first, on the same release, and upgrade to Maximo Application Suite 9.2 afterwards. Changing one thing at a time keeps every defect easy to explain, because when something breaks you know which change caused it.

The precondition everyone underestimates is identical software on both sides. That means the same base release, the same fix pack, the same interim fixes, the same industry solutions and add-ons, and the same customisation archive. A target built from a slightly newer fix pack can carry a different attribute definition, and the move then fails on a column nobody touched.

Prove it rather than assume it. Compare the installed product versions on both systems, then compare the metadata tables, MAXOBJECT, MAXATTRIBUTE and MAXRELATIONSHIP, row by row. Every difference is explained or fixed before the first load.
SCREEN: check
HEADING: Identical software on both sides
- Same release and fix pack | Base release, fix pack and interim fixes must match exactly | the same fix pack
- Same add-ons | Industry solutions, add-ons and customisation archive identical | the same customisation archive
- Compare metadata | MAXOBJECT, MAXATTRIBUTE and MAXRELATIONSHIP compared row by row | compare the metadata tables

## 03 Twelve steps, three rehearsals
BAR: Twelve steps, 3 rehearsals
NARRATION:
The runbook has twelve steps, and the order matters. First, freeze configuration, so nobody changes an application design or a domain while you are moving it. Next, build the DB2 database to IBM's guidance and let Maximo create the empty schema itself; never translate ORACLE table definitions by hand. Then apply the same customisations, compare the metadata, and move the data.

After the load come the steps that people forget. Reset the sequences, restore the database-specific system properties, fix the stored SQL, refresh the statistics, and run the Integrity Checker until it reports clean. Then reconcile with the business, using totals they already trust, such as open work orders by site. Finally, rehearse the whole sequence at least three times.
QUESTION: Three full rehearsals sounds like overkill, so why not just one?
The first rehearsal finds the problems. The second rehearsal proves that the fixes work. The third rehearsal proves the timing, end to end, with the people who will actually run the cutover. Skip one, and you discover the real timing on the cutover weekend, with the business waiting.
SCREEN: flow
HEADING: The twelve-step runbook
- Build clean | Let Maximo create the empty DB2 schema itself | let Maximo create the empty schema itself
- After the load | Sequences, properties, stored SQL, statistics, Integrity Checker | Reset the sequences
- Rehearse three times | Find problems, prove fixes, prove timing | The third rehearsal proves the timing

## 04 NULL and missing engineers
BAR: NULL and missing engineers
NARRATION:
The first trap is that on ORACLE an empty string is treated as NULL, while on DB2 an empty string is a real value, and NULL behaves differently when you join text together. On ORACLE, joining a first name to a missing last name with the double pipe still gives you the first name. On DB2, the whole result becomes NULL, and the person disappears from the label, the list or the report.

In one synthetic example, a utilities company we will call Harbourline Water ran its first rehearsal, and its workload report lost a hundred and forty of nine hundred technicians, and nothing errored. The fix itself was simple: wrap each part in COALESCE, and trim the result. Finding it was the hard part, and it was found only because the team compared report totals between the old and the new systems.
QUESTION: How do I find every place that does this?
Search every stored SQL fragment and every report design for the double pipe, and for comparisons with an empty string, such as a column equal to two single quotes. On ORACLE those never match, and on DB2 they suddenly do. We will list where those fragments live in chapter eight.
SCREEN: code2
HEADING: Joining names when the last name is missing
- ORACLE | First name joined to NULL last name keeps the first name | still gives you the first name
- DB2 | The same expression returns NULL; the person disappears | the whole result becomes NULL
- Fix | TRIM around COALESCE of each part, then concatenate | wrap each part in COALESCE

## 05 Dates, the silent killer
BAR: Dates, the silent killer
NARRATION:
Dates cause more silent errors than anything else, because wrong date logic usually returns rows, only the wrong ones. SYSDATE becomes CURRENT TIMESTAMP, truncating SYSDATE to the day becomes CURRENT DATE, and adding a day becomes plus one DAY, written out as a labelled duration.

One translation is not straightforward at all. On ORACLE, subtracting two dates gives you a number of days. On DB2, subtracting two timestamps gives you a timestamp duration, which is a packed number of years, months, days, hours, minutes and seconds. A difference of one minute comes back as one hundred, and a difference of one day comes back as one million.

So an escalation that flags work orders open for more than thirty days, translated word for word, compares thirty with those packed numbers. Anything older than about half a minute passes the test, so the escalation fires on almost every open work order, and nobody can see why. The safe form moves the arithmetic to the other side: report date earlier than CURRENT TIMESTAMP minus thirty DAYS, which is also faster because it can use the index. For a true count of days, subtract DAYS of one date from DAYS of the other.
QUESTION: What about time zones, when the old and new servers sit in different places?
Agree them before the first rehearsal, because if the old server ran on UK time and the new database runs on UTC, every record created after go-live is an hour apart in summer, so test a record created at half past midnight on the night the clocks change.
SCREEN: code2
HEADING: Thirty days in two dialects
- ORACLE | SYSDATE minus reportdate greater than 30 counts whole days | a number of days
- DB2 trap | Timestamp minus timestamp returns a packed duration, not days | a timestamp duration
- Safe form | reportdate < CURRENT TIMESTAMP - 30 DAYS | report date earlier than CURRENT TIMESTAMP

## 06 Joins, trees and row limits
BAR: Joins, trees and row limits
NARRATION:
Older where clauses still use the ORACLE plus sign for outer joins. DB2 accepts it today, with restrictions, but rewrite it to the standard LEFT OUTER JOIN whenever you touch the statement.

Hierarchies come next, and they need more thought. CONNECT BY on ORACLE walks parents and children. On DB2 you would need a compatibility setting we do not recommend for the Maximo database, or a recursive query. For locations and assets there is a better answer already inside Maximo, which is the ancestor tables. LOCANCESTOR and ASSETANCESTOR hold every parent of every record, so everything under building B1 becomes a simple join on any database.

Row limits change too, because ROWNUM becomes FETCH FIRST ten ROWS ONLY, placed after the ORDER BY. Watch this: an old ORACLE query that picks ten rows and then sorts them can legitimately return different rows after conversion. When a user says the list changed, check this before raising a defect.
QUESTION: And what about DECODE, NVL and the DUAL table?
Replace them with portable forms: COALESCE for NVL, CASE for DECODE, and SYSIBM.SYSDUMMY1 or a VALUES clause instead of selecting from DUAL. One subtle point is that DECODE treats two NULLs as equal, and a simple CASE does not, so test the NULL inputs every time.
SCREEN: code2
HEADING: Portable joins, trees and limits
- Outer join | Rewrite the plus sign as LEFT OUTER JOIN | the standard LEFT OUTER JOIN
- Hierarchy | Join to LOCANCESTOR or ASSETANCESTOR instead of CONNECT BY | the ancestor tables
- Row limit | ORDER BY first, then FETCH FIRST n ROWS ONLY | placed after the ORDER BY

## 07 Locks, statistics, page sizes
BAR: Locks, statistics, pages
NARRATION:
Now comes the difference your users will feel first. On ORACLE, readers never block writers. On DB2, locks are real, they live in memory, and when the lock list fills, row locks can escalate to a lock on the whole table.

In a synthetic hospital example, a large month-end report ran at nine on the first morning. Twenty minutes later, screens froze across three sites. The report held locks, they escalated, and the lock timeout was still minus one, which on DB2 means wait forever. Users saw no error; they simply waited. Set a finite lock timeout, monitor escalations from day one, and move heavy reports to a read-only HADR standby. IBM's guidance also discusses registry settings that reduce lock contention; test them on your own workload and confirm them for your release.

The second fix is statistics, because a freshly loaded DB2 database has none and the optimiser has to guess. The migration looks slow, and people blame DB2. Run RUNSTATS on every table and index, rebind the packages, and only then start performance testing.

The third fix is page sizes, because DB2 stores a row inside one page. Wide, heavily customised tables need larger pages, and adding attributes later can fail if a table already sits near the limit. Check row widths before the move, and leave headroom.
SCREEN: cards
HEADING: Three fixes users will feel
- Finite lock timeout | Minus one means wait forever; set a finite value | a finite lock timeout
- Fresh statistics | RUNSTATS on every table and index, then rebind | rebind the packages
- Page headroom | Check row widths of wide customised tables before moving | Check row widths before the move

## 08 Where ORACLE SQL hides
BAR: Where ORACLE SQL hides
NARRATION:
Here is where ORACLE SQL hides inside Maximo. It sits in relationship where clauses, conditional expressions, saved queries and start centre KPIs. It also sits in escalation conditions, table domains, security restrictions, cron task parameters, automation scripts and BIRT report data sets. All of it moves as data, so the move succeeds, and the problem waits until someone uses it.

One search on the ORACLE source finds most of it. Look for NVL, DECODE, SYSDATE, ROWNUM, the plus sign in brackets, CONNECT BY, TRUNC and TO_CHAR across MAXRELATIONSHIP, CONDITION, QUERY, KPIMAIN, ESCALATION, AUTOSCRIPT and REPORTDESIGN. Count the hits by table and construct; that is your first real estimate of effort.

Then classify every hit into one of three outcomes: it works unchanged, it needs a rewrite, or it can be retired. Do the rewrites on ORACLE, before the move, using portable SQL that runs on both databases, and test them there. That takes the work off the cutover critical path, and it means the rewritten SQL has already been proven in production before the platform changes.
SCREEN: window
HEADING: Searching the stored SQL
- Where it lives | Relationships, conditions, queries, KPIs, escalations, scripts, reports | All of it moves as data
- What to search | NVL, DECODE, SYSDATE, ROWNUM, CONNECT BY, plus-sign joins | One search on the ORACLE source
- Three outcomes | Works unchanged, rewrite, or retire | it can be retired

## 09 Sequences, properties, search
BAR: Sequences and properties
NARRATION:
Sequences are the next place where experienced teams get caught. MAXSEQUENCE lists every sequence and the table and column it feeds. After the load, every sequence must restart above the highest value already used in its table. In one synthetic example, a transport operator ran the reset before the final delta load. The first service request on go-live morning failed with a duplicate key at two minutes past six. The rule is to reset sequences as the very last data step, add a safety margin, and keep the evidence.
QUESTION: What else catches experienced teams on the first morning?
Maximo keeps database-specific system properties, the mxe.db family, in its own tables. Copy them from ORACLE, and DB2 receives ORACLE settings. Export them from a clean DB2 install before the load, and restore them straight after it.

Then check every attribute with a search type of TEXT. On ORACLE it used ORACLE Text. On DB2 it needs text search set up, or a switch to wildcard search for those attributes. Otherwise, as a synthetic university found, the description search fails on the first morning.
SCREEN: cards
HEADING: Last-mile settings
- Sequences last | Reset above the highest used key after the final delta | the very last data step
- Properties | Export mxe.db properties from a clean DB2 install | a clean DB2 install
- Text search | Set up DB2 text search or switch to wildcard | a switch to wildcard search

## 10 The go-live morning checklist
BAR: Go-live checklist
NARRATION:
Let's bring it together into the checklist we would want signed before anyone switches the connection. Identical software sits on both sides. Every stored SQL fragment has been searched and classified. Concatenations have been checked for NULL, and date arithmetic has been rewritten with labelled durations. Hierarchies use the ancestor tables, and search type TEXT is handled. The lock timeout and escalation monitoring are agreed, and row widths are checked. Statistics are refreshed and packages rebound. Sequences are reset after the final delta, and database properties are restored from a clean install. The Integrity Checker is clean, and every custom report has been compared on totals, not just opened.
QUESTION: If I could pick only one habit, which one should it be?
Compare business answers, not row counts. None of the failures we looked at today produced an error during the move. Every one was caught by asking the old and the new systems the same business question, and getting two different answers.
SCREEN: check
HEADING: Signed before switching the connection
- Stored SQL | Searched, classified, NULLs and date arithmetic fixed | Every stored SQL fragment
- Platform | Locks, statistics, row widths, sequences, properties | Statistics are refreshed and packages rebound
- Business | Reports compared on totals, not just opened | Compare business answers, not row counts

## 11 Close
BAR: Close
NARRATION:
Three takeaways stay with you from this episode. Move to the same version first. Find the SQL stored as data. Reconcile business answers, not just rows. The article on the topic page at scaitechs.com has the full detail, with every side-by-side example from this video. Next in the series is discovery, before you move to Maximo Application Suite 9.2.

This video gives general information only, not professional advice. SCAITECHS LTD accepts no responsibility for errors, calculations, information or advice. All companies, people, sites and figures are synthetic. The presenter and voice are AI-generated, so always validate with the vendor's documentation and your own testing. Thanks for watching, and see you in the next episode.
SCREEN: cards
HEADING: Three takeaways
- Same version first | Change the database before the application | Move to the same version first
- SQL stored as data | Search, classify and rewrite before the move | Find the SQL stored as data
- Business answers | Reconcile totals the business already trusts | Reconcile business answers

## SHORT
HOOK: Your ORACLE to DB2 move will succeed, and that is the problem.
NARRATION:
When a Maximo database moves from ORACLE to DB2, the data copy almost never fails. What fails is everything around it, and none of it raises an error on the day.

Start with the way the two databases handle dates. On ORACLE, subtracting two dates gives you a number of days. On DB2, subtracting two timestamps gives you a packed duration, where one minute comes back as one hundred and one day as one million. So an escalation that flags work orders open for more than thirty days, translated word for word, fires on almost every open work order. The safe form moves the arithmetic to the other side: report date earlier than CURRENT TIMESTAMP minus thirty DAYS, which is also faster because it can use the index.

Then look at the sequences that feed every key. After the load, every sequence must restart above the highest value already used. In one synthetic example, the reset ran before the final delta load, and the first service request on go-live morning failed with a duplicate key. Reset sequences as the very last data step, with a safety margin.

Next come the database system properties. Maximo keeps the mxe.db family in its own tables, so copying them from ORACLE gives DB2 the wrong settings. Export them from a clean DB2 install before the load, and restore them afterwards.

Finally, check how names are joined together. On ORACLE, a first name joined to a missing last name still shows the first name. On DB2, the whole label becomes NULL, and people vanish from reports.

The habit that catches all of these is simple to state: compare business answers, not row counts. Ask the old and the new systems the same business question, and investigate every difference. The article on the topic page at scaitechs.com has the full detail. General information only, and every example here is synthetic.
SCREEN: cards
HEADING: Silent failures after the move
- Dates | Timestamp minus timestamp is a packed duration on DB2 | a packed duration
- Sequences | Reset after the final delta, with a safety margin | the very last data step
- Habit | Ask both systems the same business question | compare business answers, not row counts

## REEL
HOOK: The worst DB2 migration bugs never raise an error.
NARRATION:
Moving Maximo from ORACLE to DB2, the copy almost never fails. The trap is the SQL stored as data. On ORACLE, subtracting two dates gives you days. On DB2, subtracting two timestamps gives a packed duration, where one day comes back as one million. An escalation for work orders open more than thirty days, translated word for word, then fires on almost everything. The safe form is report date earlier than CURRENT TIMESTAMP minus thirty DAYS. The habit that catches it every time is to compare business answers, not row counts. The full article is on the topic page at scaitechs.com, and every example is synthetic.
SCREEN: code2
HEADING: Thirty days, two dialects
- Trap | Timestamp minus timestamp is not a number of days | a packed duration
- Safe form | reportdate < CURRENT TIMESTAMP - 30 DAYS | report date earlier than CURRENT TIMESTAMP

## PRONUNCIATION
TERM | spoken as
SCAITECHS | Sky Tecks
scaitechs.com | Sky Tecks dot com
DB2 | D B two
ORACLE | or-uh-kul
SQL | sequel
Maximo 7.6.1.2 | Maximo seven point six point one point two
Maximo Application Suite 9.2 | Maximo Application Suite nine point two
MAXSEQUENCE | max sequence
MAXOBJECT | max object
MAXATTRIBUTE | max attribute
MAXRELATIONSHIP | max relationship
LOCANCESTOR | loc ancestor
ASSETANCESTOR | asset ancestor
KPIMAIN | K P I main
REPORTDESIGN | report design
AUTOSCRIPT | auto script
SYSIBM.SYSDUMMY1 | sys I B M dot sys dummy one
mxe.db | M X E dot D B
COALESCE | co-a-LESS
DECODE | dee-code
NVL | N V L
ROWNUM | row num
TO_CHAR | to char
RUNSTATS | run stats
HADR | H A D R
UTC | U T C
KPIs | K P Is
go-live | go live

## CHANGES
- Converted from the v2.2 production layout to R01 format: 11 chapters, one SCREEN per chapter, presenter and timecode tables removed.
- R11: joined the short lead-ins to the next sentence ("The first trap is that on ORACLE...", "The second fix is statistics, because...", "The third fix is page sizes, because...", "Hierarchies come next, and they need more thought", "Row limits change too, because..."); no stand-alone phrases of 1 to 4 words remain in narration.
- R13: removed the subscriber download promise; the close now points to the article on the topic page at scaitechs.com.
- Technical correction, chapter 05: v2.2 said one day comes back as one hundred and that the word-for-word escalation flags almost nothing. On DB2 a timestamp duration is packed as years-months-days-hours-minutes-seconds, so one minute is 100 and one day is 1,000,000; the comparison with 30 therefore flags almost everything. Narration, SHORT and REEL corrected; added DAYS() minus DAYS() for real day counts.
- Lengthened to 2,034 spoken words using material already in Guide 01: metadata comparison against MAXOBJECT/MAXATTRIBUTE/MAXRELATIONSHIP, rehearsal timing log, empty-string comparisons, time-zone test, SYSIBM.SYSDUMMY1, hit counting by table and construct, false-positive review, sequence evidence.
- House style: ORACLE/DB2 in capitals, IBM Maximo 7.6.1.2 in the title, product names in full; synthetic organisation names (Harbourline Water) for the examples.
- Kept from v2.2 author note: DB2 accepts the ORACLE plus-sign outer join with restrictions; CONDITION remains the conditional expressions table; KPIMAIN and REPORTDESIGN names.
- Added SHORT, REEL and PRONUNCIATION blocks; disclaimer wording aligned to R01.
