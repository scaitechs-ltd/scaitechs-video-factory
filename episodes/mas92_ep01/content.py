# Episode 1 content (remake v2.2): Moving Maximo 7.6.1.2 from ORACLE to DB2: The Pitfalls That Break Go-Live.
# Source: Guide 01 v2.2 "Moving Maximo 7.6.1.2 from ORACLE to DB2 on Azure" (scaitechs.com, Guides), sections 5.5, 7A, 7B and 12A.
# Narration = captions. Presenter-free version: presenter lines are narration; viewer questions are spoken by the narrator and shown as cards.
# Every scenario is synthetic.
from series_mas92_extra import add_disclaimer, ep_meta, title_sec, end_sec

TITLE = "Moving Maximo 7.6.1.2 from ORACLE to DB2: The Pitfalls That Break Go-Live"
EP = ep_meta(1, "Guide 01 'Moving Maximo 7.6.1.2 from ORACLE to DB2 on Azure' v2.2 (scaitechs.com, Guides)", version="2.2", narration="2.2")
EP["title"] = TITLE
EP["date"] = "20 December 2026"
EP["series_line"] = "Moving to Maximo Application Suite 9.2, Episode 1."

T = title_sec(1)
T["narration"] = ("Moving to Maximo Application Suite 9.2. Episode one: moving Maximo 7.6.1.2 from ORACLE to DB2, "
                  "and the pitfalls that break Go-Live.")
T["visual"]["title"] = TITLE
T["visual"]["kicker"] = "Moving to Maximo Application Suite 9.2 · Episode 1"

E = end_sec("10", 1,
  "Thanks for watching. The voice in this video is synthetic, and every example is synthetic. "
  "Validate every change with your own testing.",
  title=TITLE)
E["visual"]["next"] = "Next: Episode 10, Pre-Migration Discovery · Also on the channel: Episode 2, BIRT and Cognos reports"

EP["sections"] = [
 T,

 {"id": "01", "chapter": "Why This Move Goes Wrong", "bar": "Why it goes wrong", "narration":
  "Here's the uncomfortable truth about database moves. The data copy almost never fails. "
  "What fails is everything around it: a report that quietly drops a hundred people, an escalation that stops escalating, a search box that errors on the first morning. "
  "Maximo itself is written to run on both ORACLE and DB2. The trouble sits in the SQL people wrote by hand over the years and stored as data: "
  "saved queries, conditions, relationships, scripts and reports. Today we'll find it, before it finds you. "
  "A question we often hear: if Maximo supports both, why not just copy the tables across and switch the connection? "
  "Because the copy succeeds, and the problems arrive weeks later, one ticket at a time. Let's see why.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "cards", "heading": "The copy works. Everything around it fails.", "end": "Maximo itself is written", "items": [
       {"t": "Missing rows", "b": "A report quietly drops a hundred people", "s": "red", "at": "a report that quietly drops"},
       {"t": "Silent escalation", "b": "It simply stops escalating", "s": "amber", "at": "an escalation that stops"},
       {"t": "Search errors", "b": "On the first morning", "s": "red", "at": "a search box that errors"}]},
     {"kind": "cards", "heading": "Where the trouble sits", "start": "Maximo itself is written", "cols": 2, "items": [
       {"t": "Maximo runs on both", "b": "ORACLE and DB2", "s": "green", "at": "Maximo itself is written"},
       {"t": "SQL stored as data", "b": "Saved queries, conditions, relationships, scripts, reports", "s": "amber", "at": "The trouble sits in the SQL"},
       {"t": "A question we often hear", "b": "Why not just copy the tables and switch the connection?", "s": "navy", "at": "A question we often hear"},
       {"t": "The answer", "b": "The copy succeeds; problems arrive weeks later, one ticket at a time", "s": "red", "at": "Because the copy succeeds"}]}]}},

 {"id": "02", "chapter": "Step One: Same Version, New Database", "bar": "Same version first", "narration":
  "IBM is clear on one point. You can't upgrade an ORACLE-based Maximo into a DB2-based Maximo Manage in the same step. "
  "The platform change is a separate move. Most teams we see choose to do it first, on the same release, and upgrade afterwards. "
  "One change at a time keeps every defect easy to explain. "
  "The precondition everyone underestimates is identical software on both sides. Same release, same fix pack, same interim fixes, same add-ons. "
  "A target built from a slightly newer fix can carry a different attribute definition, and the move then fails on a column nobody touched. "
  "The runbook has twelve steps. Freeze configuration. Build the DB2 database to IBM's guidance. "
  "Let Maximo create the empty schema itself; never translate ORACLE table definitions by hand. "
  "Apply the same customisations, compare the metadata, move the data, reset the sequences, restore the database-specific system properties, "
  "fix the stored SQL, refresh statistics, run the Integrity Checker, reconcile with the business, and rehearse the whole thing at least three times. "
  "A question we often hear: three full rehearsals, isn't that overkill? "
  "The first rehearsal finds the problems. The second proves the fixes. The third proves the timing. "
  "Skip one and you discover the timing on the cutover weekend.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "flow", "heading": "Two steps, one change at a time", "end": "The precondition everyone underestimates", "nodes": [
       {"t": "Maximo 7.6.1.2 on ORACLE", "b": "Where you are today", "at": "You can't upgrade an ORACLE-based Maximo"},
       {"t": "Step 1: Maximo 7.6.1.2 on DB2", "b": "Same release, new database", "s": "blue", "at": "The platform change is a separate move"},
       {"t": "Step 2: Maximo Application Suite 9.2 on DB2", "b": "Upgrade afterwards", "at": "upgrade afterwards"}]},
     {"kind": "check", "heading": "Identical software on both sides", "start": "The precondition everyone underestimates", "end": "The runbook has twelve steps", "items": [
       {"t": "Same base release", "at": "Same release"},
       {"t": "Same fix pack", "at": "same fix pack"},
       {"t": "Same interim fixes", "at": "same interim fixes"},
       {"t": "Same add-ons", "at": "same add-ons"},
       {"t": "Same customisation archive", "s": "amber", "at": "a slightly newer fix"}]},
     {"kind": "flow", "heading": "The twelve-step runbook", "start": "The runbook has twelve steps", "end": "A question we often hear", "w": 300, "nodes": [
       {"t": "1. Freeze configuration", "at": "Freeze configuration"},
       {"t": "2. Build DB2", "b": "To IBM's guidance", "at": "Build the DB2 database"},
       {"t": "3. Empty schema", "b": "Created by Maximo, never translated", "at": "Let Maximo create the empty schema"},
       {"t": "4. Same customisations", "at": "Apply the same customisations"},
       {"t": "5. Compare metadata", "at": "compare the metadata"},
       {"t": "6. Move the data", "at": "move the data"},
       {"t": "7. Reset sequences", "s": "amber", "at": "reset the sequences"},
       {"t": "8. Restore DB properties", "s": "amber", "at": "restore the database-specific"},
       {"t": "9. Fix stored SQL", "at": "fix the stored SQL"},
       {"t": "10. Refresh statistics", "at": "refresh statistics"},
       {"t": "11. Integrity Checker", "at": "run the Integrity Checker"},
       {"t": "12. Reconcile and rehearse", "s": "green", "at": "reconcile with the business"}]},
     {"kind": "cards", "heading": "Three full rehearsals?", "start": "A question we often hear", "items": [
       {"t": "Rehearsal 1", "b": "Finds the problems", "s": "amber", "at": "The first rehearsal finds"},
       {"t": "Rehearsal 2", "b": "Proves the fixes", "s": "blue", "at": "The second proves"},
       {"t": "Rehearsal 3", "b": "Proves the timing", "s": "green", "at": "The third proves"}]}]}},

 {"id": "03", "chapter": "NULL, Empty Strings and Missing Engineers", "bar": "NULL and empty strings", "narration":
  "The first trap is that on ORACLE, an empty string is NULL. On DB2, an empty string is a real value, and NULL behaves differently in concatenation. "
  "On ORACLE, joining a first name to a missing last name still gives you the first name. "
  "On DB2, the whole result becomes NULL, and the person disappears from the label. "
  "In one synthetic example, a workload report lost a hundred and forty of nine hundred technicians after the first rehearsal. Nothing errored. "
  "The fix was simple: wrap each part in COALESCE. Finding it was the hard part, "
  "and it was found only because the team compared report totals between the old and new systems. "
  "A question we often hear: how do I find every place that does this? "
  "Search every stored SQL fragment and every report for the double pipe, and for comparisons with an empty string. "
  "We'll list where those fragments live in chapter seven.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "code2", "heading": "Same expression, different answer", "end": "In one synthetic example",
      "left": {"title": "ORACLE", "rows": [
        {"t": "'' IS NULL", "b": "An empty string is NULL", "at": "On ORACLE, an empty string is NULL"},
        {"t": "firstname || ' ' || lastname", "b": "lastname is NULL  →  'Sam '", "s": "green", "at": "still gives you the first name"}]},
      "right": {"title": "DB2", "rows": [
        {"t": "'' IS NOT NULL", "b": "An empty string is a real value", "at": "On DB2, an empty string is a real value"},
        {"t": "firstname || ' ' || lastname", "b": "lastname is NULL  →  NULL: the person disappears", "s": "red", "at": "the whole result becomes NULL"}]}},
     {"kind": "cards", "heading": "Synthetic example: the missing technicians", "start": "In one synthetic example", "end": "A question we often hear", "items": [
       {"t": "140 of 900 missing", "b": "Workload report, first rehearsal. No error.", "s": "red", "at": "lost a hundred and forty"},
       {"t": "The fix", "b": "TRIM(COALESCE(firstname,'') || ' ' || COALESCE(lastname,''))", "s": "green", "at": "wrap each part in COALESCE"},
       {"t": "How it was found", "b": "Report totals compared, old against new", "s": "navy", "at": "compared report totals"}]},
     {"kind": "cards", "heading": "A question we often hear", "start": "A question we often hear", "cols": 2, "items": [
       {"t": "How do I find every place?", "b": "Every stored SQL fragment, every report", "s": "navy", "at": "how do I find every place"},
       {"t": "Search for", "b": "The double pipe  ||  and comparisons with ''", "s": "amber", "at": "for the double pipe"}]}]}},

 {"id": "04", "chapter": "Dates: The Silent Killer", "bar": "Dates", "narration":
  "Dates cause more silent errors than anything else, because wrong date logic usually returns rows. Just the wrong ones. "
  "Most translations are straightforward. Sysdate becomes current timestamp. Adding a day becomes plus one day, written out. "
  "One isn't straightforward at all. On ORACLE, subtracting two dates gives you a number of days. "
  "On DB2, it gives you a timestamp duration: a packed number of years, months, days, hours, minutes and seconds. One day comes back as one hundred, not one. "
  "So an escalation that flags work orders open for more than thirty days, translated word for word, compares thirty with a number like one hundred, "
  "or one thousand two hundred, and flags almost nothing. No error, no warning. "
  "The safe form moves the arithmetic to the other side: report date earlier than now minus thirty days. "
  "It's correct, and it's faster, because the database can use the index on the date column. "
  "A question we often hear: what about time zones? Agree them before the first rehearsal. "
  "If the old server ran on UK time and the new database runs on UTC, every record created after Go-Live is an hour apart in summer. "
  "Test a record created at half past midnight on the night the clocks change.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "code2", "heading": "Date translations", "end": "One isn't straightforward",
      "left": {"title": "ORACLE", "rows": [
        {"t": "SYSDATE", "at": "Sysdate becomes current timestamp"},
        {"t": "SYSDATE + 1", "at": "Adding a day"},
        {"t": "TRUNC(SYSDATE)", "at": "written out"},
        {"t": "TO_CHAR(...)", "at": "written out"}]},
      "right": {"title": "DB2", "rows": [
        {"t": "CURRENT TIMESTAMP", "s": "green", "at": "Sysdate becomes current timestamp"},
        {"t": "CURRENT TIMESTAMP + 1 DAY", "s": "green", "at": "Adding a day"},
        {"t": "CURRENT DATE", "s": "green", "at": "written out"},
        {"t": "VARCHAR_FORMAT(...)", "s": "green", "at": "written out"}]},
      "note": "Wrong date logic still returns rows. Just the wrong ones."},
     {"kind": "code2", "heading": "On DB2, timestamp minus timestamp is NOT a number of days", "start": "One isn't straightforward", "end": "A question we often hear",
      "left": {"title": "ORACLE", "rows": [
        {"t": "SYSDATE - reportdate > 30", "b": "Date minus date = days", "s": "blue", "at": "On ORACLE, subtracting two dates"}]},
      "right": {"title": "DB2", "rows": [
        {"t": "CURRENT TIMESTAMP - reportdate", "b": "A packed duration: one day comes back as 100", "s": "amber", "at": "a timestamp duration"},
        {"t": "✗  CURRENT TIMESTAMP - reportdate > 30", "b": "Word for word: flags almost nothing, no error", "s": "red", "at": "translated word for word"},
        {"t": "✓  reportdate < CURRENT TIMESTAMP - 30 DAYS", "b": "Correct, and uses the index on the date", "s": "green", "at": "The safe form moves the arithmetic"}]}},
     {"kind": "cards", "heading": "A question we often hear: time zones", "start": "A question we often hear", "items": [
       {"t": "Agree them first", "b": "Before the first rehearsal", "s": "navy", "at": "Agree them before"},
       {"t": "UK time against UTC", "b": "An hour apart in summer after Go-Live", "s": "amber", "at": "If the old server ran on UK time"},
       {"t": "Test the clock change", "b": "A record created at 00:30 on that night", "s": "green", "at": "half past midnight"}]}]}},

 {"id": "05", "chapter": "Joins, Hierarchies and Row Limits", "bar": "Joins and hierarchies", "narration":
  "Older where clauses still use ORACLE's plus sign for outer joins. DB2 accepts it today, with restrictions. "
  "Rewrite to the standard left outer join whenever you touch the statement. It reads better and removes a dependency for good. "
  "Hierarchies are next. ORACLE's connect by walks parents and children. "
  "On DB2 you'd need a compatibility setting we don't recommend for the Maximo database, or a recursive query. "
  "But for locations and assets, there's a better answer already inside Maximo: the ancestor tables. "
  "LOCANCESTOR and ASSETANCESTOR hold every parent of every record, so everything under building B one becomes a simple join, on any database. "
  "Row limits change too. Rownum becomes fetch first ten rows only. "
  "And watch this: an old ORACLE query that picks ten rows and then sorts them can legitimately return different rows after conversion. "
  "When a user says the list changed, check this before raising a defect. "
  "A question we often hear: and DECODE, NVL, DUAL? Replace them with portable forms: "
  "COALESCE for NVL, CASE for DECODE, and VALUES instead of selecting from dual. "
  "One subtle point: DECODE treats two NULLs as equal, and CASE doesn't. Test the NULL inputs.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "code2", "heading": "Outer joins and hierarchies", "end": "Row limits change too",
      "left": {"title": "ORACLE", "rows": [
        {"t": "WHERE a.id = b.id(+)", "b": "Accepted by DB2 today, with restrictions", "s": "amber", "at": "plus sign for outer joins"},
        {"t": "START WITH ... CONNECT BY PRIOR ...", "b": "Compatibility setting (not recommended) or a recursive query", "s": "red", "at": "connect by walks parents"}]},
      "right": {"title": "DB2 (and any database)", "rows": [
        {"t": "a LEFT OUTER JOIN b ON a.id = b.id", "b": "Rewrite whenever you touch the statement", "s": "green", "at": "Rewrite to the standard left outer join"},
        {"t": "JOIN LOCANCESTOR / ASSETANCESTOR", "b": "Every parent of every record: a simple join", "s": "green", "at": "the ancestor tables"}]}},
     {"kind": "code2", "heading": "Row limits and ORACLE functions", "start": "Row limits change too",
      "left": {"title": "ORACLE", "rows": [
        {"t": "WHERE ROWNUM <= 10", "b": "Pick then sort: the list can change", "s": "amber", "at": "Rownum becomes fetch first"},
        {"t": "NVL(a, b)", "at": "COALESCE for NVL"},
        {"t": "DECODE(x, ...)", "b": "Two NULLs treated as equal", "s": "red", "at": "DECODE treats two NULLs"},
        {"t": "SELECT ... FROM DUAL", "at": "instead of selecting from dual"}]},
      "right": {"title": "DB2", "rows": [
        {"t": "FETCH FIRST 10 ROWS ONLY", "s": "green", "at": "Rownum becomes fetch first"},
        {"t": "COALESCE(a, b)", "s": "green", "at": "COALESCE for NVL"},
        {"t": "CASE WHEN ... END", "b": "Test the NULL inputs", "s": "green", "at": "Test the NULL inputs"},
        {"t": "VALUES ...", "s": "green", "at": "instead of selecting from dual"}]}}]}},

 {"id": "06", "chapter": "Locks, Statistics and Page Sizes", "bar": "Locks and statistics", "narration":
  "Now the difference your users will feel first. On ORACLE, readers never block writers. "
  "On DB2, locks are real, they live in memory, and when the lock list fills, row locks can escalate to a whole table. "
  "In a synthetic hospital example, a large month-end report ran at nine on the first morning. Twenty minutes later, screens froze across three sites. "
  "The report held locks, they escalated, and the lock timeout was still minus one, which on DB2 means wait forever. "
  "Users didn't get an error. They just waited. "
  "Set a finite lock timeout, monitor escalations from day one, and move heavy reports to a read-only standby. "
  "IBM's performance guidance also discusses registry settings that reduce lock contention. Test them against your own workload; don't copy them blindly. "
  "The second fix is statistics, because a freshly loaded DB2 database has none, and the optimiser guesses. The migration looks slow, and people blame the platform. "
  "Run stats on every table and index, rebind the packages, and only then start performance testing. "
  "The third fix is page sizes, because DB2 stores a row inside one page. Wide, heavily customised tables need large pages, "
  "and adding attributes later can fail if a table already sits near the limit. Check row widths before the move, and leave headroom.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "cards", "heading": "Synthetic example: frozen screens on the first morning", "end": "Set a finite lock timeout", "cols": 2, "items": [
       {"t": "ORACLE", "b": "Readers never block writers", "s": "blue", "at": "readers never block writers"},
       {"t": "DB2", "b": "Locks live in memory and can escalate to a whole table", "s": "amber", "at": "locks are real"},
       {"t": "09:00 month-end report", "b": "09:20 screens froze across three sites", "s": "red", "at": "Twenty minutes later"},
       {"t": "Lock timeout of minus one", "b": "On DB2: wait forever. No error.", "s": "red", "at": "the lock timeout was still minus one"}]},
     {"kind": "cards", "heading": "Three fixes", "start": "Set a finite lock timeout", "end": "The second fix is statistics", "items": [
       {"t": "Finite LOCKTIMEOUT", "s": "green", "at": "Set a finite lock timeout"},
       {"t": "Monitor lock escalations", "b": "From day one", "s": "green", "at": "monitor escalations"},
       {"t": "Reports on the HADR standby", "b": "Read-only", "s": "green", "at": "move heavy reports"}],
      "note": "Registry settings from IBM's performance guidance: test against your own workload"},
     {"kind": "cards", "heading": "Statistics and page sizes", "start": "The second fix is statistics", "cols": 2, "items": [
       {"t": "No statistics after the load", "b": "The optimiser guesses; the platform gets the blame", "s": "amber", "at": "A freshly loaded DB2 database has none"},
       {"t": "RUNSTATS, then rebind", "b": "RUNSTATS ON TABLE maximo.workorder WITH DISTRIBUTION AND DETAILED INDEXES ALL", "s": "green", "at": "Run stats on every table"},
       {"t": "One row, one page", "b": "4K · 8K · 16K · 32K pages", "s": "amber", "at": "DB2 stores a row inside one page"},
       {"t": "Check row widths", "b": "Before the move, and leave headroom", "s": "green", "at": "Check row widths"}]}]}},

 {"id": "07", "chapter": "Inside Maximo: Where ORACLE SQL Hides", "bar": "Where ORACLE SQL hides", "narration":
  "Here's where ORACLE SQL hides inside Maximo. Relationship where clauses. Conditional expressions. Saved queries and start centre KPIs. "
  "Escalation conditions, table domains, security restrictions, cron task parameters, automation scripts, and BIRT report data sets. "
  "All of it moves as data, so the move succeeds, and the problem waits until someone uses it. "
  "One search on the ORACLE source finds most of it. Classify every hit: works unchanged, rewrite, or retire. "
  "Do the rewrites on ORACLE, before the move, and test them there. That takes the work off the cutover critical path. "
  "A question we often hear: what about the sequences? "
  "MAXSEQUENCE lists every sequence and the table it feeds. After the load, every sequence must restart above the highest value already used. "
  "In one synthetic example, the reset ran before the final delta load. The first service request on Go-Live morning failed with a duplicate key. "
  "The rule: reset sequences as the very last data step, add a safety margin, and keep the evidence. "
  "One more that catches experienced teams. Maximo keeps database-specific system properties, the mxe.db family, in its own tables. "
  "Copy them from ORACLE and DB2 receives ORACLE settings. Export them from a clean DB2 install before the load, and restore them after. "
  "And check every attribute with search type text. On ORACLE it used ORACLE Text. "
  "On DB2 it needs text search set up, or a switch to wildcard search. Otherwise the description search fails on the first morning.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "cards", "heading": "Where ORACLE SQL hides inside Maximo", "end": "One search on the ORACLE source", "cols": 3, "items": [
       {"t": "MAXRELATIONSHIP", "b": "Relationship where clauses", "at": "Relationship where clauses"},
       {"t": "CONDITION", "b": "Conditional expressions", "at": "Conditional expressions"},
       {"t": "QUERY · KPIMAIN", "b": "Saved queries, start centre KPIs", "at": "Saved queries and start centre KPIs"},
       {"t": "ESCALATION", "b": "Escalation conditions", "at": "Escalation conditions"},
       {"t": "Domains, security, cron tasks", "b": "Table domains, restrictions, parameters", "at": "table domains"},
       {"t": "AUTOSCRIPT · REPORTDESIGN", "b": "Automation scripts, BIRT data sets", "at": "automation scripts, and BIRT"}]},
     {"kind": "window", "title": "One search on the ORACLE source", "start": "One search on the ORACLE source", "end": "A question we often hear", "rows": [
       {"t": "NVL\\(  |  DECODE\\(  |  SYSDATE  |  ROWNUM  |  \\(\\+\\)  |  CONNECT BY", "s": "blue", "at": "One search on the ORACLE source"},
       {"t": "Works unchanged", "s": "green", "at": "works unchanged"},
       {"t": "Rewrite: on ORACLE, before the move", "s": "amber", "at": "Do the rewrites on ORACLE"},
       {"t": "Retire", "at": "or retire"}],
      "side": [{"t": "Off the critical path", "b": "Tested before cutover", "s": "green", "at": "cutover critical path"}]},
     {"kind": "cards", "heading": "Sequences, properties and text search", "start": "A question we often hear", "cols": 3, "items": [
       {"t": "Synthetic: duplicate key at 06:02", "b": "Sequence reset ran before the final delta", "s": "red", "at": "the reset ran before the final delta"},
       {"t": "Reset sequences last", "b": "Above the highest value, with a margin, with evidence", "s": "green", "at": "reset sequences as the very last data step"},
       {"t": "mxe.db properties", "b": "Copied from ORACLE: wrong settings", "s": "red", "at": "Copy them from ORACLE"},
       {"t": "Clean DB2 properties", "b": "Export from a clean install, restore after the load", "s": "green", "at": "Export them from a clean DB2 install"},
       {"t": "Search type text", "b": "ORACLE Text on the old side", "s": "amber", "at": "search type text"},
       {"t": "Text search or wildcard", "b": "Or the description search fails on day one", "s": "green", "at": "needs text search set up"}]}]}},

 {"id": "08", "chapter": "The Go-Live Morning Checklist", "bar": "Checklist", "narration":
  "Let's bring it together. Here's the checklist we'd want signed before anyone switches the connection. "
  "Identical software on both sides. Every stored SQL fragment searched and classified. Concatenations checked for NULL. "
  "Date arithmetic rewritten with labelled durations. Hierarchies moved to ancestor tables. Search type text handled. "
  "Lock timeout and escalation monitoring agreed. Row widths checked. Statistics refreshed and packages rebound. "
  "Sequences reset after the final delta. Database properties restored from a clean install. Integrity Checker clean. "
  "And every custom report compared on totals, not just opened. "
  "A question we often hear: if I had to pick one habit? Compare business answers, not row counts. "
  "None of the failures we looked at today produced an error during the move. "
  "Every one was caught by asking the old and new systems the same business question.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "check", "heading": "Signed before anyone switches the connection", "end": "A question we often hear", "items": [
       {"t": "Identical software on both sides", "at": "Identical software"},
       {"t": "Stored SQL searched and classified", "at": "Every stored SQL fragment searched"},
       {"t": "Concatenations checked for NULL", "at": "Concatenations checked"},
       {"t": "Date arithmetic with labelled durations", "at": "Date arithmetic rewritten"},
       {"t": "Hierarchies on ancestor tables", "at": "Hierarchies moved"},
       {"t": "Search type text handled", "at": "Search type text handled"},
       {"t": "Lock timeout and escalation monitoring", "at": "Lock timeout and escalation"},
       {"t": "Row widths checked", "at": "Row widths checked"},
       {"t": "Statistics refreshed, packages rebound", "at": "Statistics refreshed"},
       {"t": "Sequences reset after the final delta", "at": "Sequences reset after"},
       {"t": "Properties from a clean install", "at": "Database properties restored"},
       {"t": "Integrity Checker clean", "at": "Integrity Checker clean"},
       {"t": "Custom reports compared on totals", "at": "every custom report compared"}]},
     {"kind": "cards", "heading": "If you pick one habit", "start": "A question we often hear", "cols": 2, "items": [
       {"t": "Compare business answers", "b": "Not row counts", "s": "green", "at": "Compare business answers"},
       {"t": "No errors during the move", "b": "Every failure caught by asking the same business question", "s": "navy", "at": "None of the failures"}]}]}},

 {"id": "09", "chapter": "Close", "narration":
  "Same version first. Find the SQL stored as data. Reconcile business answers, not just rows. "
  "The full guide, with every side-by-side example from this video, is at www.scaitechs.com, in Guides. "
  "Subscribers can download the search scripts and the sequence reset procedure from the members' area. "
  "Next in the series: discovery, before you move to Maximo Application Suite 9.2.",
  "visual": {"kind": "cards", "heading": "Three takeaways", "items": [
     {"t": "Same version first", "s": "blue", "at": "Same version first"},
     {"t": "Find the SQL stored as data", "s": "amber", "at": "Find the SQL stored as data"},
     {"t": "Reconcile business answers", "b": "Not just rows", "s": "green", "at": "Reconcile business answers"}]}},

 E,
]
add_disclaimer(EP)
