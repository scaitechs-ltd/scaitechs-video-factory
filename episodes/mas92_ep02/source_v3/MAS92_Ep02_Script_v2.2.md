---
clearance: public
title: MAS92_Ep02 long-video script v2.2
episode: MAS92_Ep02
version: v2.2
supersedes: MAS92_Ep02_Script_v2.1.md | 1YFFB0MojTtNklsa80y1UZGlTgPNhawnt
presenter: Mei (Area 3, voice-over only; no self-introduction in this script)
source_article: Article E02 v2.0, A SQL Dialect Cookbook for BIRT Data Sets and Cognos Reports: ORACLE and SQL SERVER to DB2
author: Flavio Negri
date: 2026-12-21
review: "Peer review P4 (facts vs IBM DB2 and Maximo documentation accessed 21 December 2026; house style; video quality). Three-dialect code windows labelled illustrative, confirm for your release."
---
# Moving BIRT and Cognos Reports to DB2: A SQL Dialect Cookbook for ORACLE and SQL SERVER

WORDS: 2004

## 01 Why reports break quietly
BAR: Why reports break quietly
NARRATION:
Reports rarely fail a database move because of page margins or chart colours. They fail inside the SQL, and the worst ones do not fail at all, because they run, they look fine, and they return the wrong rows.

Picture a synthetic utility we will call Northmere Water, with four hundred custom maintenance and inventory reports written over a decade against ORACLE or SQL SERVER. When it consolidates onto DB2 on the way to Maximo Manage in Maximo Application Suite 9.2, dozens of queries either refuse to compile, or quietly drop work orders, miss a status, or turn a label into nothing at all. The ones that refuse to compile are the lucky ones, because somebody notices them on the first test run.
QUESTION: Can't AI just translate the whole report library for us?
It can draft the translations and save weeks of typing. But keep client data and schemas out of public models, have a person review every rewrite, and prove each report against real results before anyone signs it off. In this episode we build the cookbook those reviewers need, and then the production line that gets four hundred reports across on time.
SCREEN: cards
HEADING: Three ways a report breaks
- Won't compile | The noisy failure that testing finds early | refuse to compile
- Wrong rows | Runs cleanly but drops or adds records | quietly drop work orders
- Blank labels | Text joined to NULL becomes nothing | turn a label into nothing at all

## 02 Compatibility mode is not the answer
BAR: Compatibility mode
NARRATION:
The first question is always the same: can DB2 simply pretend to be ORACLE? There is a compatibility setting, the DB2 compatibility vector, and with the ORACLE profile it switches on ROWNUM, DUAL, CONNECT BY, ORACLE data types and ORACLE-style dates.

The catch is that the most important parts only apply when the database is first created. You cannot switch them on later, because a new setting only affects newly created databases. Retrofitting a standard Maximo Manage database with instance-wide ORACLE behaviour would change how every table handles dates and empty strings, which is exactly the kind of change nobody can test fully.

For SQL SERVER reports the picture is simpler, because DB2 has no SQL SERVER compatibility mode. ISNULL, TOP, GETDATE and plus-sign concatenation simply break. So check the database settings once with your DBA, record the answer, and then rewrite every data set in clean, portable SQL. Reports written that way survive the next upgrade too, and they read the same whichever database the next team inherits.
SCREEN: cards
HEADING: Why flags are not the fix
- Creation-time only | Key ORACLE features apply only when the database is created | only apply when the database is first created
- No SQL SERVER mode | ISNULL, TOP and GETDATE have no DB2 switch | DB2 has no SQL SERVER compatibility mode
- Portable SQL | Rewrite once, survive the next upgrade too | survive the next upgrade too

## 03 Nulls, CASE and strings
BAR: Nulls, CASE and strings
NARRATION:
Here is the cookbook, three columns at a time, starting with null replacement. ORACLE uses NVL, SQL SERVER uses ISNULL, and on DB2 you use COALESCE. Watch the types, because DB2 wants compatible types across every argument, so cast a number to text explicitly when you mix them.

DECODE becomes a CASE expression, and there is one trap here. DECODE treats two NULLs as equal, but a simple CASE that says when NULL never matches, because NULL equals NULL is unknown. Always use the searched form, case when status is NULL.

Concatenation differs as well, because SQL SERVER uses a plus sign, while DB2 uses the double pipe. On ORACLE, an empty string is NULL and is quietly ignored when you join text, but on DB2 anything joined to NULL becomes NULL. Wrap every nullable column in COALESCE before you join it.

Finding text is an easy one to miss. LOCATE on DB2 takes the search string first, like CHARINDEX on SQL SERVER, but the reverse of INSTR on ORACLE.
QUESTION: And what about a status filter that worked fine on SQL SERVER?
SQL SERVER databases are often case-insensitive, so comp in lower case matched COMP. DB2 is case-sensitive by default, so normalise user text with UPPER on both sides, and remember that wrapping an indexed column in UPPER can stop the index being used.
SCREEN: code2
HEADING: Three dialects, one portable answer
- Null replacement | NVL and ISNULL become COALESCE with compatible types | on DB2 you use COALESCE
- DECODE | Use the searched form: CASE WHEN status IS NULL | Always use the searched form
- Find text | LOCATE takes the search string first, unlike INSTR | the reverse of INSTR on ORACLE

## 04 Dates and durations
BAR: Dates and durations
NARRATION:
Dates cause the most silent drift in any report library. SYSDATE and GETDATE both become CURRENT TIMESTAMP. Adding days or hours uses labelled durations, written out in full, such as plus thirty DAYS or plus twelve HOURS. Fractional days in ORACLE, like plus nought point five, must become plus twelve HOURS, and DATEADD on SQL SERVER becomes the same labelled form.

For whole days between two dates, use the DAYS function on each date and subtract one result from the other. Subtracting dates directly on DB2 returns a packed date duration, not a count of days. A job forty-five days old, for example, can come back as one hundred and fifteen, meaning one month and fifteen days. Keep that one in mind, because it comes back in the scenarios later.
QUESTION: Does the same problem affect timestamps as well as dates?
It does, and it is even less obvious there. Timestamp minus timestamp returns a packed value of years, months, days, hours, minutes and seconds, so one day comes back as one million. Any report that compares that result with a plain number of days is wrong. The rule for the whole library is that date arithmetic always uses labelled durations or the DAYS function, never bare subtraction.
SCREEN: code2
HEADING: Date arithmetic across dialects
- Now | SYSDATE and GETDATE become CURRENT TIMESTAMP | become CURRENT TIMESTAMP
- Add time | Plus 30 DAYS or plus 12 HOURS, labelled | written out in full
- Days between | DAYS(d2) - DAYS(d1), never bare subtraction | a packed date duration

## 05 Joins and row limits
BAR: Joins and row limits
NARRATION:
Outer joins need care in both directions. Rewrite the ORACLE plus sign as a standard LEFT OUTER JOIN, and then watch where the filter lands. A filter on the optional table belongs in the ON clause. Put it in the WHERE clause instead, and your outer join silently becomes an inner join, dropping every row that had no match.

Row limits move to FETCH FIRST, placed at the very end, after the ORDER BY. ROWNUM on ORACLE and TOP on SQL SERVER both become FETCH FIRST n ROWS ONLY. For the latest meter reading per asset, use ROW_NUMBER in a CTE, partitioned by asset and ordered by reading date descending, and keep the first row of each partition.

Hierarchies written with CONNECT BY become a recursive CTE with a depth guard, so a loop in the data cannot run forever. For locations, a simpler route is usually a join to the LOCANCESTOR table, which already holds every parent of every location. The same pattern works for assets with ASSETANCESTOR, and it gives the same answer on every database.
SCREEN: code2
HEADING: Joins, limits and hierarchies
- Outer join filter | Optional-table filter goes in ON, not WHERE | belongs in the ON clause
- Row limit | ORDER BY, then FETCH FIRST n ROWS ONLY | after the ORDER BY
- Latest per asset | ROW_NUMBER in a CTE, keep row one | use ROW_NUMBER in a CTE

## 06 Inside a Maximo BIRT report
BAR: Inside a BIRT report
NARRATION:
Now comes the part most cookbooks miss. In a Maximo BIRT report, the SQL usually is not sitting in a plain data set. It lives in a scripted data set, written as JavaScript.

The statement is built as a text string in the open method, often from several pieces, and then read row by row in the fetch method, which binds each output column. On top of that, the where parameter can arrive from the application list, carrying whatever query the user had applied. So search the report design file for select, then read the whole open method, not just the first line, and list every place the string is extended.
QUESTION: Why does the alias matter if the query already runs?
Because the DB2 JDBC driver returns the base column name and the alias separately. Work order, asset and location all have a description column. Without unique aliases, the bindings in the fetch method collide, and the report errors or shows the wrong field. Give every calculated or repeated column its own alias, and make the fetch bindings use exactly those names.
SCREEN: flow
HEADING: Anatomy of a scripted data set
- Open method | Builds the SQL text, often from several pieces | read the whole open method
- Where parameter | Arrives from the application list with the user's query | the where parameter
- Fetch method | Binds output columns by alias, row by row | read row by row in the fetch method

## 07 Before and after, one report
BAR: Before and after
NARRATION:
Here is a real-shaped example, fully synthetic, of a work order cost report on ORACLE. It uses NVL for costs and DECODE for the status. It calculates age as truncated SYSDATE minus report date, uses plus-sign joins to locations, and takes ROWNUM five hundred before the ORDER BY.

After conversion, it uses COALESCE, a searched CASE, and DAYS of CURRENT TIMESTAMP minus DAYS of the report date for a true age. The join becomes a LEFT OUTER JOIN, with the site match kept in the ON clause, and ninety days ago becomes CURRENT TIMESTAMP minus ninety DAYS. Every calculated column gets its own alias, so the fetch bindings match what the DB2 driver returns.

One more change is worth telling the report owner about. The old version cut five hundred rows, then sorted them. The new one returns the five hundred most recent, as the title always promised, so the output changes, and that change is the fix. Where a report hard-codes SYSDATE, prefer the Maximo report library's platform-neutral helpers, and confirm the method names for your release.
SCREEN: code2
HEADING: Work order cost report, before and after
- Age | DAYS minus DAYS instead of truncated SYSDATE subtraction | for a true age
- Location join | LEFT OUTER JOIN with site match in ON | the site match kept in the ON clause
- Last rows | Five hundred most recent, sorted before the limit | the five hundred most recent

## 08 Cognos, four layers to move
BAR: Cognos, four layers
NARRATION:
If your Maximo data also feeds Cognos Analytics, the move touches four layers. The first layer is the data source connection. Create the DB2 connection with the same data source name, so packages and reports keep finding it, and test the sign-on and schema before anything else.

The second layer is the framework model. Recheck the metadata against DB2, confirm date versus timestamp and decimal precision, and re-verify relationships and determinants.

The third layer is native SQL and pass-through query subjects. These carry ORACLE or SQL SERVER dialect, so rewrite them with the cookbook. Better still, replace them with model query subjects, and let Cognos generate the right dialect for whatever database it is connected to.

The fourth layer is the packages and reports themselves. Republish the packages, then run every report with the same prompt values on both databases and compare the totals. Data modules follow the same pattern: repoint the connection, reload the metadata, and retest the date calculations.
SCREEN: flow
HEADING: Four Cognos layers
- Connection | Same data source name, pointed at DB2 | the same data source name
- Framework model | Recheck dates, precision, relationships and determinants | re-verify relationships and determinants
- Native SQL | Rewrite, or replace with model query subjects | model query subjects
- Reports | Same prompts on both databases, compare totals | compare the totals

## 09 The library workflow
BAR: The library workflow
NARRATION:
Converting one report is easy, but converting four hundred on time needs a production line. Start by inventorying every report design and Cognos specification, with its owner, last run date and consumers.

Then retire before you convert. Reports nobody has run in twelve months, and nobody needs for audit, go first, and in most libraries that removes a third of the work or more. Classify the rest into three colours: green is portable, amber is a mechanical rewrite, and red is a logic change, such as hierarchies, date arithmetic, or ROWNUM before ORDER BY. Convert in batches by application area, with one reviewer per batch.

Next, diff every converted report against the original on a frozen snapshot, checking row counts, missing keys, column values, and NULL against empty string. Sign off with the owner on totals and a few spot-checked records.
QUESTION: How do I know whether the programme is on track?
Watch four measures every week: reports retired, reports converted per week, the share with a zero diff at first attempt, aiming for eighty per cent after the first batch, and open diffs older than five working days.
SCREEN: flow
HEADING: The report production line
- Retire first | Not run in twelve months, not needed for audit | retire before you convert
- Classify | Green portable, amber mechanical, red logic change | red is a logic change
- Diff | Compare against the original on a frozen snapshot | on a frozen snapshot
- Measure | Zero diff at first attempt, eighty per cent target | aiming for eighty per cent

## 10 Three synthetic scenarios
BAR: Three synthetic scenarios
NARRATION:
Here are three stories, all invented and all very familiar, and none of them produced an error.

A water utility's monthly cost report showed labour costs down seven per cent after the first DB2 rehearsal. The site filter had moved into the WHERE clause, turning the outer join into an inner join and dropping every work order without a location. The result-set diff caught it in minutes.

An estates team's ageing report got every open job's age wrong. Current date minus a date returns a packed duration on DB2, so a job forty-five days old showed as one hundred and fifteen. DAYS minus DAYS fixed it, and a library-wide search found eleven more reports with the same pattern.

A fleet operator's report ran perfectly from Report Administration and failed from the work order list. The report's own SQL was clean, but the where parameter carried a public saved query that still used NVL. Converting saved queries is now on their checklist.
QUESTION: So what is the one habit worth keeping from all three?
Never accept that it ran as proof. Every one of those reports ran, and each defect was caught by comparing results, not by reading error logs.
SCREEN: cards
HEADING: Three invented scenarios
- Water utility | Filter in WHERE turned outer join into inner join | labour costs down seven per cent
- Estates team | Date minus date showed 115 for 45 days | every open job's age wrong
- Fleet operator | Saved query with NVL arrived through the where parameter | a public saved query

## 11 Close
BAR: Close
NARRATION:
Three takeaways close this episode. Use portable SQL, not compatibility flags. Fix the saved queries as well as the reports. And diff every report on a frozen snapshot before business users see it. The article on the topic page at scaitechs.com has the full cookbook, with all twenty-four constructs side by side.

This video gives general information only, not professional advice. SCAITECHS LTD accepts no responsibility for errors, calculations, information or advice. All companies, people, sites and figures are synthetic. IBM Maximo, Maximo Application Suite and Cognos are IBM products, and Eclipse BIRT is an Eclipse Foundation project. The presenter and voice are AI-generated, so always validate with the vendor's documentation and your own testing. Thanks for watching, and see you in the next episode.
SCREEN: cards
HEADING: Three takeaways
- Portable SQL | Rewrite once instead of relying on flags | not compatibility flags
- Saved queries | They reach reports through the where parameter | Fix the saved queries
- Frozen snapshot | Diff every report before business users see it | diff every report on a frozen snapshot

## SHORT
HOOK: The most dangerous report after a DB2 move is the one that runs.
NARRATION:
When Maximo reports move from ORACLE or SQL SERVER to DB2, the ones that fail to compile are the easy ones. The dangerous ones run, look fine, and return the wrong rows, and nobody notices until a manager questions a monthly figure.

The first trap is outer joins. When you rewrite the ORACLE plus sign as a LEFT OUTER JOIN, a filter on the optional table belongs in the ON clause. Put it in the WHERE clause and the outer join silently becomes an inner join. In one synthetic example, a monthly cost report showed labour costs down seven per cent, because every work order without a location had vanished, and a result-set diff found the cause in minutes.

The second trap is dates. On DB2, current date minus a date returns a packed duration, not a count of days, so a job forty-five days old showed as one hundred and fifteen. The fix is the DAYS function on each date, subtracted one from the other, and a library-wide search found eleven more reports with the same pattern.

The third trap is hiding outside the report. A report ran perfectly from Report Administration and failed from the work order list, because the where parameter carried a public saved query that still used NVL. So convert the saved queries as well as the reports, and test every report from the places users actually launch it, not only from Report Administration.

Compatibility flags will not save you either, because the important ORACLE features only apply when the database is first created, and DB2 has no SQL SERVER compatibility mode. Rewrite in portable SQL, diff every report on a frozen snapshot, and never accept that it ran as proof. The article on the topic page at scaitechs.com has the full cookbook. General information only, and every example here is synthetic.
SCREEN: cards
HEADING: Reports that run and still lie
- Outer join | Optional-table filter belongs in ON, not WHERE | belongs in the ON clause
- Dates | Use DAYS minus DAYS for a day count | a packed duration
- Saved queries | They arrive through the where parameter | the where parameter

## REEL
HOOK: Your report ran, and it is still wrong.
NARRATION:
Here is a DB2 report trap that never raises an error. You rewrite the ORACLE plus sign as a LEFT OUTER JOIN, and you leave the site filter in the WHERE clause. That one line silently turns the outer join into an inner join, and every work order without a location disappears. In one synthetic example, labour costs dropped seven per cent overnight, and nobody saw an error. The fix is to move the filter on the optional table into the ON clause. The habit that catches it is to diff every report on a frozen snapshot and never accept that it ran as proof. The full cookbook is on the topic page at scaitechs.com.
SCREEN: code2
HEADING: WHERE versus ON
- Wrong | Site filter in WHERE turns the join inner | turns the outer join into an inner join
- Right | Site filter inside the ON clause | into the ON clause

## PRONUNCIATION
TERM | spoken as
SCAITECHS | Sky Tecks
scaitechs.com | Sky Tecks dot com
DB2 | D B two
ORACLE | or-uh-kul
SQL SERVER | sequel server
SQL | sequel
BIRT | burt
Cognos | COG-noss
COALESCE | co-a-LESS
DECODE | dee-code
NVL | N V L
ISNULL | is null
GETDATE | get date
DATEADD | date add
INSTR | in string
CHARINDEX | char index
ROWNUM | row num
ROW_NUMBER | row number
CTE | C T E
JDBC | J D B C
DBA | D B A
T-SQL | T sequel
LOCANCESTOR | loc ancestor
ASSETANCESTOR | asset ancestor
Maximo Application Suite 9.2 | Maximo Application Suite nine point two
go-live | go live

## CHANGES
- Converted from the v2.0 production layout to R01 format: 11 chapters, one SCREEN per chapter, presenter slots and timecode table removed.
- Title confirmed as "Moving BIRT and Cognos Reports to DB2: A SQL Dialect Cookbook for ORACLE and SQL SERVER".
- R13: removed the subscriber download promise for the quick-reference table; the close now points to the article on the topic page at scaitechs.com.
- R11: short lead-ins joined to the following sentence (for example "Concatenation differs as well, because...", "The first layer is the data source connection"); no stand-alone phrases of 1 to 4 words.
- Lengthened from the article: timestamp duration note (one day = 1,000,000), DATEADD mapping, ROW_NUMBER partition detail, recursive CTE depth guard, ASSETANCESTOR, where-parameter path in the BIRT anatomy, fetch bindings using the aliases; before-and-after report split into its own chapter.
- Cognos chapter restructured as four named layers; SQL SERVER pass-through subjects included with ORACLE.
- Synthetic organisation name (Northmere Water) added; vendor ownership line kept in the close; disclaimer aligned to R01.
- Report library helper method names left as "confirm for your release".
- Added SHORT, REEL and PRONUNCIATION blocks.
- v2.2 (2026-12-21, peer review P4): DB2 compatibility sentence aligned to IBM documentation (a new DB2_COMPATIBILITY_VECTOR setting only affects newly created databases; the page gives no explicit advice against changing it); "no compatibility mode at all" made precise as "DB2 has no SQL SERVER compatibility mode" (DB2 does have a separate Sybase profile); code windows labelled "Illustrative, confirm for your release" in scene plan v3.1; latest-reading example partitioned per site, asset and meter.
