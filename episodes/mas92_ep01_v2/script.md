# Moving Maximo 7.6.1.2 from ORACLE to DB2: The Pitfalls That Break Go-Live

**Series:** Moving to Maximo Application Suite 9.2, Episode 1 (version 2.0)
**Source:** Guide 01 v2.0, "Moving Maximo 7.6 from ORACLE to DB2 on Azure" (sections 5.5, 7A, 7B, 12A)
**Target length:** 13 min 30 s (hard cap 15 min). Narration about 1,950 words at 145 words a minute.
**Voice:** Antonia, calm British female, no background noise. Same voice over slides when no presenter is on screen.
**Theme:** IBM Maximo blue. Chapter bar at the bottom of every frame.
**Presenter:** Ada (AI-generated presenter, labelled as AI on screen). Challenger avatar asks the questions marked CHALLENGER.

## Pronunciation and text rules for this script

| Write / show | Say | Note |
|---|---|---|
| SCAITECHS | "Sky Tecks" (final S) | Never the first words of the narration. |
| DB2 | "D B two" | Always capitals on screen; never "Db2", never "DB2u". |
| ORACLE | "Oracle" | Capitals on screen. |
| SQL | "sequel" | |
| MAXSEQUENCE | "max sequence" | |
| MAXATTRIBUTE | "max attribute" | |
| MAXRELATIONSHIP | "max relationship" | |
| CONNECT BY | "connect by" | |
| COALESCE | "co-a-LESS" | |
| RUNSTATS | "run stats" | |
| HADR | "H A D R" | |
| Go-Live | "go live" | Never "go leave". |
| Maximo 7.6.1.2 | "Maximo seven point six point one point two" | Never bare "7.6" in titles. |
| Maximo Application Suite 9.2 | "Maximo Application Suite nine point two" | Never "MAS" in titles or narration. |

## Chapter plan

| # | Chapter (chapter bar label) | Start | Length |
|---|---|---|---|
| 0 | Title and series banner | 0:00 | 0:12 |
| 1 | Why this move goes wrong | 0:12 | 1:05 |
| 2 | Step one: same version, new database | 1:17 | 1:40 |
| 3 | NULL, empty strings and missing engineers | 2:57 | 1:20 |
| 4 | Dates: the silent killer | 4:17 | 1:50 |
| 5 | Joins, hierarchies and row limits | 6:07 | 1:30 |
| 6 | Locks, statistics and page sizes | 7:37 | 1:45 |
| 7 | Inside Maximo: where ORACLE SQL hides | 9:22 | 2:00 |
| 8 | The go-live morning checklist | 11:22 | 1:20 |
| 9 | Close and end card | 12:42 | 0:48 |
| | **Total** | | **13:30** |

---

## 0. Title and series banner (0:00 to 0:12)

**ON SCREEN:** House-style title slide. Series banner: "Moving to Maximo Application Suite 9.2, Episode 1". Title: "Moving Maximo 7.6.1.2 from ORACLE to DB2: The Pitfalls That Break Go-Live". Board in the London room shows the SCAITECHS logo and the topic title.

**NARRATION:** Moving to Maximo Application Suite nine point two. Episode one: moving Maximo seven point six point one point two from Oracle to D B two, and the pitfalls that break go-live.

---

## 1. Why this move goes wrong (0:12 to 1:17)

**[ADA ON SCREEN]** Ada standing close to her desk, tablet in hand; camera zooms from full body to close-up; AI presenter label in the corner.

**ADA:** I'm Ada, an AI-generated presenter. Here's the uncomfortable truth about database moves. The data copy almost never fails. What fails is everything around it: a report that quietly drops a hundred people, an escalation that stops escalating, a search box that errors on the first morning.

**ON SCREEN:** Three icons appear one by one: report with missing rows, clock with a cross, search box with an error.

**NARRATION:** Maximo itself is written to run on both Oracle and D B two. The trouble sits in the SQL people wrote by hand over the years and stored as data: saved queries, conditions, relationships, scripts and reports. Today we'll find it, before it finds you.

**CHALLENGER:** So if Maximo supports both, why not just copy the tables across and switch the connection?

**ADA:** Because the copy succeeds, and the problems arrive weeks later, one ticket at a time. Let's see why.

---

## 2. Step one: same version, new database (1:17 to 2:57)

**ON SCREEN:** Two-step route diagram, animated. Left: "Maximo 7.6.1.2 on ORACLE". Middle box lights up: "Step 1: Maximo 7.6.1.2 on DB2". Right, greyed: "Step 2: Maximo Application Suite 9.2 on DB2".

**NARRATION:** IBM is clear on one point. You can't upgrade an Oracle-based Maximo into a D B two based Maximo Manage in the same step. The platform change is a separate move. Most teams we see choose to do it first, on the same release, and upgrade afterwards. One change at a time keeps every defect easy to explain.

**ON SCREEN:** Checklist builds line by line: "Same base release", "Same fix pack", "Same interim fixes", "Same add-ons", "Same customisation archive".

**NARRATION:** The precondition everyone underestimates is identical software on both sides. Same release, same fix pack, same interim fixes, same add-ons. A target built from a slightly newer fix can carry a different attribute definition, and the move then fails on a column nobody touched.

**ON SCREEN:** Twelve-step runbook as a vertical timeline; the steps highlight as they are named.

**NARRATION:** The runbook has twelve steps. Freeze configuration. Build the D B two database to IBM's guidance. Let Maximo create the empty schema itself; never translate Oracle table definitions by hand. Apply the same customisations, compare the metadata, move the data, reset the sequences, restore the database-specific system properties, fix the stored SQL, refresh statistics, run the Integrity Checker, reconcile with the business, and rehearse the whole thing at least three times.

**CHALLENGER:** Three full rehearsals? Isn't that overkill?

**NARRATION:** The first rehearsal finds the problems. The second proves the fixes. The third proves the timing. Skip one and you discover the timing on the cutover weekend.

---

## 3. NULL, empty strings and missing engineers (2:57 to 4:17)

**ON SCREEN:** Side-by-side code panel. Left header "ORACLE", right header "DB2". A results table under each.

**NARRATION:** First trap. On Oracle, an empty string is NULL. On D B two, an empty string is a real value, and NULL behaves differently in concatenation.

**ON SCREEN (left):** `firstname || ' ' || lastname` returns "Sam" when lastname is NULL. **(right):** the same expression returns NULL.

**NARRATION:** On Oracle, joining a first name to a missing last name still gives you the first name. On D B two, the whole result becomes NULL, and the person disappears from the label.

**ON SCREEN:** Synthetic scenario card: "A utilities company: 140 of 900 technicians missing from a workload report. No error."

**NARRATION:** In one synthetic example, a workload report lost a hundred and forty of nine hundred technicians after the first rehearsal. Nothing errored. The fix was simple: wrap each part in COALESCE. Finding it was the hard part, and it was found only because the team compared report totals between the old and new systems.

**ON SCREEN:** Fixed code: `TRIM(COALESCE(firstname,'') || ' ' || COALESCE(lastname,''))`.

**CHALLENGER:** How do I find every place that does this?

**NARRATION:** Search every stored SQL fragment and every report for the double pipe, and for comparisons with an empty string. We'll list where those fragments live in chapter seven.

---

## 4. Dates: the silent killer (4:17 to 6:07)

**ON SCREEN:** Translation table animates in row by row: SYSDATE → CURRENT TIMESTAMP; SYSDATE + 1 → CURRENT TIMESTAMP + 1 DAY; TRUNC(SYSDATE) → CURRENT DATE; TO_CHAR → VARCHAR_FORMAT.

**NARRATION:** Dates cause more silent errors than anything else, because wrong date logic usually returns rows. Just the wrong ones. Most translations are straightforward. Sysdate becomes current timestamp. Adding a day becomes plus one day, written out.

**ON SCREEN:** Warning slide, red border: "On DB2, timestamp minus timestamp is NOT a number of days."

**NARRATION:** One isn't straightforward at all. On Oracle, subtracting two dates gives you a number of days. On D B two, it gives you a timestamp duration: a packed number of years, months, days, hours, minutes and seconds. One day comes back as one hundred, not one.

**ON SCREEN:** Side-by-side. Left: `SYSDATE - reportdate > 30`. Right, with a red cross: `CURRENT TIMESTAMP - reportdate > 30`. Then a green tick on: `reportdate < CURRENT TIMESTAMP - 30 DAYS`.

**NARRATION:** So an escalation that flags work orders open for more than thirty days, translated word for word, compares thirty with a number like one hundred, or one thousand two hundred, and flags almost nothing. No error, no warning. The safe form moves the arithmetic to the other side: report date earlier than now minus thirty days. It's correct, and it's faster, because the database can use the index on the date column.

**CHALLENGER:** What about time zones?

**NARRATION:** Agree them before the first rehearsal. If the old server ran on UK time and the new database runs on UTC, every record created after go-live is an hour apart in summer. Test a record created at half past midnight on the night the clocks change.

---

## 5. Joins, hierarchies and row limits (6:07 to 7:37)

**ON SCREEN:** Side-by-side code: Oracle `(+)` outer join versus ANSI `LEFT OUTER JOIN`.

**NARRATION:** Older where clauses still use Oracle's plus sign for outer joins. D B two accepts it today, with restrictions. Rewrite to the standard left outer join whenever you touch the statement. It reads better and removes a dependency for good.

**ON SCREEN:** Animated location tree: site, building, floors, rooms. Then the LOCANCESTOR table appears beside it with a highlighted join.

**NARRATION:** Hierarchies are next. Oracle's connect by walks parents and children. On D B two you'd need a compatibility setting we don't recommend for the Maximo database, or a recursive query. But for locations and assets, there's a better answer already inside Maximo: the ancestor tables. Loc ancestor and asset ancestor hold every parent of every record, so "everything under building B one" becomes a simple join, on any database.

**ON SCREEN:** `WHERE ROWNUM <= 10` versus `FETCH FIRST 10 ROWS ONLY`.

**NARRATION:** Row limits change too. Rownum becomes fetch first ten rows only. And watch this: an old Oracle query that picks ten rows and then sorts them can legitimately return different rows after conversion. When a user says "the list changed", check this before raising a defect.

**CHALLENGER:** And DECODE, NVL, DUAL?

**NARRATION:** Replace them with portable forms: COALESCE for NVL, CASE for DECODE, and VALUES instead of selecting from dual. One subtle point: DECODE treats two NULLs as equal, and CASE doesn't. Test the NULL inputs.

---

## 6. Locks, statistics and page sizes (7:37 to 9:22)

**[ADA ON SCREEN]** Ada seated at the meeting table; board with logo and topic title in focus behind her.

**ADA:** Now the difference your users will feel first. On Oracle, readers never block writers. On D B two, locks are real, they live in memory, and when the lock list fills, row locks can escalate to a whole table.

**ON SCREEN:** Animated diagram: one month-end report, lock icons multiplying, then a table-lock symbol; user screens turn grey.

**NARRATION:** In a synthetic hospital example, a large month-end report ran at nine on the first morning. Twenty minutes later, screens froze across three sites. The report held locks, they escalated, and the lock timeout was still minus one, which on D B two means wait forever. Users didn't get an error. They just waited.

**ON SCREEN:** Three fixes as cards: "Finite LOCKTIMEOUT", "Monitor lock escalations", "Reports on the HADR standby".

**NARRATION:** Set a finite lock timeout, monitor escalations from day one, and move heavy reports to a read-only standby. IBM's performance guidance also discusses registry settings that reduce lock contention. Test them against your own workload; don't copy them blindly.

**ON SCREEN:** Code panel: `RUNSTATS ON TABLE maximo.workorder WITH DISTRIBUTION AND DETAILED INDEXES ALL;`

**NARRATION:** Second: statistics. A freshly loaded D B two database has none, and the optimiser guesses. The migration looks slow, and people blame the platform. Run stats on every table and index, rebind the packages, and only then start performance testing.

**ON SCREEN:** Page size diagram: 4K, 8K, 16K, 32K pages; a wide work order row overflowing a small page.

**NARRATION:** Third: page sizes. D B two stores a row inside one page. Wide, heavily customised tables need large pages, and adding attributes later can fail if a table already sits near the limit. Check row widths before the move, and leave headroom.

---

## 7. Inside Maximo: where ORACLE SQL hides (9:22 to 11:22)

**ON SCREEN:** Animated "map" of Maximo objects. Each lights up as named: MAXSEQUENCE, MAXOBJECT, MAXATTRIBUTE, MAXRELATIONSHIP, CONDITION, QUERY, KPIs, ESCALATION, AUTOSCRIPT, BIRT REPORTDESIGN, MAXPROPVALUE.

**NARRATION:** Here's where Oracle SQL hides inside Maximo. Relationship where clauses. Conditional expressions. Saved queries and start centre KPIs. Escalation conditions, table domains, security restrictions, cron task parameters, automation scripts, and BIRT report data sets. All of it moves as data, so the move succeeds, and the problem waits until someone uses it.

**ON SCREEN:** Search query on screen, regular expression highlighted: `NVL\( | DECODE\( | SYSDATE | ROWNUM | \(\+\) | CONNECT BY ...`.

**NARRATION:** One search on the Oracle source finds most of it. Classify every hit: works unchanged, rewrite, or retire. Do the rewrites on Oracle, before the move, and test them there. That takes the work off the cutover critical path.

**CHALLENGER:** What about the sequences? I've heard horror stories.

**ON SCREEN:** Scenario card: "A transport operator: duplicate key at 06:02 on go-live morning."

**NARRATION:** Max sequence lists every sequence and the table it feeds. After the load, every sequence must restart above the highest value already used. In one synthetic example, the reset ran before the final delta load. The first service request on go-live morning failed with a duplicate key. The rule: reset sequences as the very last data step, add a safety margin, and keep the evidence.

**ON SCREEN:** Two property lists side by side: "Copied from ORACLE" in red, "From clean DB2 install" in green; mxe.db rows highlighted.

**NARRATION:** One more that catches experienced teams. Maximo keeps database-specific system properties, the mxe dot d b family, in its own tables. Copy them from Oracle and D B two receives Oracle settings. Export them from a clean D B two install before the load, and restore them after.

**ON SCREEN:** Scenario card: "A university: search box errors on day one."

**NARRATION:** And check every attribute with search type text. On Oracle it used Oracle Text. On D B two it needs text search set up, or a switch to wildcard search. Otherwise the description search fails on the first morning.

---

## 8. The go-live morning checklist (11:22 to 12:42)

**[ADA ON SCREEN]** Ada at the table, tablet raised, presenting the list; slides return full screen after two lines.

**ADA:** Let's bring it together. Here's the checklist we'd want signed before anyone switches the connection.

**ON SCREEN:** Checklist ticks one by one, chapter bar shows "Checklist".

**NARRATION:** Identical software on both sides. Every stored SQL fragment searched and classified. Concatenations checked for NULL. Date arithmetic rewritten with labelled durations. Hierarchies moved to ancestor tables. Search type text handled. Lock timeout and escalation monitoring agreed. Row widths checked. Statistics refreshed and packages rebound. Sequences reset after the final delta. Database properties restored from a clean install. Integrity Checker clean. And every custom report compared on totals, not just opened.

**CHALLENGER:** If I had to pick one habit?

**ADA:** Compare business answers, not row counts. None of the five failures we looked at today produced an error during the move. Every one was caught by asking the old and new systems the same business question.

---

## 9. Close and end card (12:42 to 13:30)

**ON SCREEN:** Summary slide with three takeaways: "Same version first", "Find the SQL stored as data", "Reconcile business answers".

**NARRATION:** Same version first. Find the SQL stored as data. Reconcile business answers, not just rows. The full guide, with every side-by-side example from this video, is on the Sky Tecks website. Subscribers can download the search scripts and the sequence reset procedure from the members' area. Next in the series: discovery, before you move to Maximo Application Suite nine point two.

**ON SCREEN:** End card: "Flavio Negri, Director and Chief Architect, SCAITECHS LTD", info@scaitechs.com, UK landline, pointers to Episode 10 (Pre-Migration Discovery) and the BIRT and Cognos episode on the channel and website. Disclaimer: "Indicative information only. Examples are synthetic. Validate with vendor documentation and your own testing. SCAITECHS LTD accepts no responsibility for errors or for decisions based on this content." AI presenter notice: "Ada is an AI-generated presenter. The voice is synthetic."

**NARRATION:** Thanks for watching. The presenter and voice in this video are AI-generated. Examples are synthetic; always validate with the vendor's documentation and your own testing.
