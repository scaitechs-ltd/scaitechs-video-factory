# Two Moves Again: Maximo 7.6.1.x From SQL SERVER to ORACLE, Then Maximo Application Suite 9.2: narration

Presenter: Mark (AI-generated presenter; the AI-disclosure line follows the hook). Read at about 150 words a minute.
Spoken words: 1810. Estimated runtime with chapter wipes, holds and the 20-second end card: 12:36.
Generated from scenecues.md (single source of truth: the narration there is word for word the same). Speaker labels: MARK = on camera or picture-in-picture; NARRATION = Mark's voice-over; CHALLENGER = viewer-question voice (placeholder name).
Written house style (DB2, ORACLE, SQL SERVER) is spoken through the engine's SSML substitutions.

## Part 1 (273 words, about 1.8 min)

### 0. Hook

**NARRATION:** On SQL SERVER, an empty string is a value. On ORACLE, an empty string is nothing at all. It's NULL. Move a Maximo database across and the saved query your planners run every morning returns zero rows. No error. Just zero.

### 0B. Roadmap

**MARK:** I'm Mark, an AI-generated presenter. This is the move people underestimate, because both are mainstream databases and Maximo supports both. Here's what we'll cover: whether to move at all, the five SQL SERVER habits that break on ORACLE, the plumbing nobody remembers, how to rehearse and reconcile, and what step two looks like when you upgrade on ORACLE.

### 1. Why move at all

**NARRATION:** First, the honest part. Maximo Manage in Maximo Application Suite 9.2 still supports SQL SERVER. Nobody is forcing you off it. So this is a business choice. Reasons that hold up: the company standard is ORACLE, an ORACLE team and licence already exist, or the SQL SERVER skills are leaving. A reason that doesn't hold up: "ORACLE is faster". Maybe, for your workload. Prove it with a test, or leave it out of the business case. And count the cost honestly: a second database licence during the overlap, retraining for whoever supports Maximo at night, new backup and monitoring tooling, and every report developer who knows T-SQL by heart. If the sums still work, move.

**CHALLENGER:** Why not change the database during the upgrade, and save a whole project?

**MARK:** Because the upgrade keeps the database family fixed, and because you want one cause for every defect. Step one: same Maximo, SQL SERVER to ORACLE, nothing else changes. Step two: upgrade on ORACLE. If a report total moves on Monday, you know which step moved it.

## Part 2 (308 words, about 2.1 min)

### 2. Empty strings

**NARRATION:** Habit one: empty strings. Over years, interfaces and imports on SQL SERVER write empty strings into Maximo columns. SQL SERVER keeps them as values. ORACLE turns every one of them into NULL. That causes two failures. Loud: a required column holding an empty string can't be loaded, because NULL isn't allowed there. The load stops at three in the morning. Quiet: queries that compare a column to empty string return nothing. And here's the twist that surprises even experienced DBAs. With the usual settings on SQL SERVER, joining a string to NULL gives NULL, so the whole label disappears. On ORACLE, joining a string to NULL just ignores the NULL. A report that showed a blank description for years suddenly shows half a description. Nobody files a defect, because it looks plausible. So run a profile before the load. For every character column in the Maximo schema, count rows where the value is an empty string. Then decide, column by column: convert to NULL on purpose, put in a real default, or fix the interface that keeps writing blanks. The script is in the article.

### 3. Case

**NARRATION:** Habit two: case. Most SQL SERVER Maximo databases use a case-insensitive collation. Status equals lower-case "appr" finds every approved work order. On ORACLE, text comparisons are case-sensitive by default. Same clause, zero rows. Maximo's own generated searches cope. Hand-written where clauses, report data sets and integration queries often relied on the collation without anybody knowing. Fix the literal to the case Maximo stores. Wrapping every column in UPPER works, but it can stop the database using normal indexes on big tables, and your Monday becomes slow instead of wrong. Keep UPPER for free-text searches, like descriptions, and correct the literals everywhere else. Sort order changes too: a case-insensitive list puts "pump" next to "Pump". On ORACLE, capitals sort first unless you ask otherwise.

## Part 3 (432 words, about 2.9 min)

### 4. Dialect

**NARRATION:** Habit three: functions. ISNULL becomes NVL or COALESCE. GETDATE becomes SYSDATE. Plus for joining strings becomes two vertical bars. TOP ten becomes FETCH FIRST ten ROWS ONLY. Habit four is subtle: dates. DATEDIFF in days counts midnights crossed. SYSDATE minus thirty measures exactly thirty times twenty-four hours. For a report it rarely matters. For a service level in calendar days, it can. Take a real saved query: open work older than thirty days, written with DATEDIFF and GETDATE. The word-for-word translation works but can't use the index on the report date. The better form keeps the column bare and does the arithmetic on the constant side: report date earlier than SYSDATE minus thirty. Nearly the same answer, usually with far fewer reads. Agree the business definition, then test with records reported just before and just after midnight. Habit five: LEN ignores trailing spaces, and ORACLE's LENGTH counts them. So a validation that checked for eight characters can start rejecting codes that passed for years. And where does all this SQL live? Not in code you can grep. It lives as data: saved queries, relationship where clauses, conditions, escalations, workflow conditions, data restrictions, KPIs, Start Center result sets, report data sets and automation scripts. It moves with the data copy and fails only when somebody uses it. So build the inventory before you build anything else. Search those tables for ISNULL, GETDATE, DATEADD, DATEDIFF, TOP, square brackets and the plus sign between strings. Give every hit an owner, translate it, and run it on the ORACLE rehearsal database with the result count next to the old one.

### 5. Moving the data

**NARRATION:** The data copy itself is the easy part, but it has three settings to get right before the first row moves. First, create the ORACLE database with a Unicode character set. Second, use character length semantics, so a forty-character column holds forty characters, even when some of them are accented letters that take two bytes. Get that wrong and a French supplier name or a Welsh place name fails the load. Third, write down how every SQL SERVER type maps to an ORACLE type, once, and use the same mapping in every rehearsal. And remember that attachments usually live on a file share, not in the database. The document links move with the data, but the files and their paths must move too, or every attachment opens to an error. As for tooling: an ETL product, ORACLE's own migration tools, or bulk export and load scripts all work. What matters is the order: freeze, export, load in dependency order, enable constraints and indexes, then collect statistics.

## Part 4 (438 words, about 2.9 min)

### 6. The plumbing

**NARRATION:** Now the plumbing that nobody remembers until the first rehearsal. One: Maximo stores database-specific settings in its own system properties. They tell it which function to use for nulls and for upper case when it builds SQL. Copy them from SQL SERVER and the ORACLE Maximo builds SQL SERVER syntax, with errors in apparently random places. Capture them from the clean ORACLE install and exclude them from the copy. Two: sequences. Every ORACLE sequence must restart above the highest value already in its column, after the final load. Script it from the sequence list Maximo keeps, and keep the output as evidence. Three: identical software. Same Maximo release, fix pack, interim fixes, add-ons and customisations on both sides, or the load fails on columns nobody touched. In a synthetic mid-sized estate, the first rehearsal found forty-one columns holding empty strings, sixty-three case-dependent clauses and a hundred and eighteen dialect fixes. Most of them never raised an error in the data copy itself.

### 7. Rehearse and reconcile

**NARRATION:** Plan two rehearsals as a minimum and three as the norm. The first finds problems. The second proves the fixes. The third proves the timing, end to end, with the people who'll do it for real. Then reconcile business answers, not only row counts: open work by site, stock value by storeroom, assets by status, open purchase order value. Run the same plain SQL on both engines and compare cell by cell. Add one check that only this route needs: after the load, count NULLs in the columns your profile flagged, and confirm the number equals the empty strings you found on SQL SERVER plus the NULLs that were already there. If it doesn't, something converted that you didn't plan.

**CHALLENGER:** The row counts match. Isn't that enough?

**MARK:** Row counts prove that nothing vanished. They don't prove that nothing changed. A status, a date or a blank can change in every row and the count still matches.

**NARRATION:** The cutover weekend follows the timings of your third rehearsal, not your hopes: freeze on Friday evening, load complete on Saturday morning, sequences and checks before lunch, reconciliation in the afternoon, a go or no-go at seven. Rollback is simple while SQL SERVER is untouched, so keep it untouched until the business owner signs the totals. And one check belongs in every rehearsal: everything else that talks to the database. Interfaces with their own drivers and connection strings, stored procedures someone wrote for an export, a reporting tool that reads Maximo tables directly. List them from the database's own login records over a full month, not from memory. The connection nobody listed is the one that fails on Monday morning.

## Part 5 (359 words, about 2.4 min)

### 8. Step two on ORACLE

**NARRATION:** After a month end on ORACLE, step two is a plain upgrade. Maximo moves to containers on OpenShift, and Manage connects to your ORACLE database. From the April twenty twenty-six release, Manage runs on Java 25 only, so custom Java is rebuilt and retested. Users and security move under suite administration. And ask your DBA one question early: which session-level tweaks did we add to make Maximo fast on ORACLE? Practitioners report that some session settings applied at connection time in 7.6 don't survive into 9.2. Find yours in discovery, not in performance testing. Then plan step two the usual way: Integrity Checker clean, customisation archive rebuilt, rehearsal on a fresh copy of ORACLE production, and encryption keys stored on the day of activation.

### 9. A worked example

**NARRATION:** A synthetic example. An invented logistics business runs Maximo 7.6.1.3 on SQL SERVER, about three hundred users, nine integrations, sixty reports. Discovery takes six weeks. Building step one, eight. Three rehearsals, six. Live through a month end, six. Step two, twelve. Hypercare, four. Forty-two weeks. The best ninety minutes they spent: the empty-string profile. It found forty-one columns and two interfaces writing blanks every night. They fixed the interfaces first, cleaned the data on SQL SERVER, and the cutover load ran without a single constraint error. Their one real defect came from somewhere else: a KPI on a Start Center used plus to join two strings. It showed a number on SQL SERVER and an error on ORACLE. It was found in the second rehearsal, because the test script said: open every Start Center as a real user from each security group, not as the administrator.

### 10. Close

**MARK:** To recap. Decide with reasons that hold up. Profile empty strings before the load. Fix case-dependent literals. Translate the dialect where SQL hides as data. Don't copy the database properties, reset the sequences, keep the software identical. Reconcile business answers. Then upgrade on ORACLE. Next time: the same business rule written three ways. Forty lines of Java and a rebuild, or six lines of script that are live in a minute. Which one survives Java 25? The full article, with the scripts, is on our website.

**NARRATION:** Thanks for watching.
