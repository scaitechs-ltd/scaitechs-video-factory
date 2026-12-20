# Episode 2 content (remake v2.0): Moving BIRT and Cognos Reports to DB2: A SQL Dialect Cookbook for ORACLE and SQL SERVER.
# Source: Article E02 v2.0 "A SQL Dialect Cookbook for BIRT Data Sets and Cognos Reports: ORACLE and SQL SERVER to DB2" (scaitechs.com).
# Narration = captions. Presenter-free version: presenter lines are narration; viewer questions are spoken by the narrator and shown as cards.
# Every scenario is synthetic.
from series_mas92_extra import add_disclaimer, ep_meta, title_sec, end_sec

TITLE = "Moving BIRT and Cognos Reports to DB2: A SQL Dialect Cookbook for ORACLE and SQL SERVER"
EP = ep_meta(2, "Article E02 'A SQL Dialect Cookbook for BIRT Data Sets and Cognos Reports: ORACLE and SQL SERVER to DB2' v2.0 (scaitechs.com)",
             version="2.0", narration="2.0")
EP["title"] = TITLE
EP["date"] = "20 December 2026"
EP["series_line"] = "Moving to Maximo Application Suite 9.2, Episode 2."

T = title_sec(2)
T["narration"] = ("Moving to Maximo Application Suite 9.2. Episode two: moving your BIRT and Cognos reports "
                  "from ORACLE and SQL SERVER to DB2.")
T["visual"]["title"] = TITLE
T["visual"]["kicker"] = "Moving to Maximo Application Suite 9.2 · Episode 2"

E = end_sec("10", 2,
  "Thanks for watching. The voice in this video is synthetic, and every example is synthetic. "
  "Validate every report with your own testing.",
  title=TITLE)
E["visual"]["subtitle"] = "Read the full cookbook at www.scaitechs.com/guides"
E["visual"]["next"] = "Next: Episode 3, Maximo Application Suite 9.2 on OpenShift with DB2 · Also: Episode 1, ORACLE to DB2 pitfalls"


def row3(name, ora, sqls, db2, a_ora, a_sqls, a_db2, s_db2="green"):
    """One cookbook construct as three cards: ORACLE | SQL SERVER | DB2."""
    return [{"t": f"ORACLE · {name}", "b": ora, "s": "red", "at": a_ora},
            {"t": f"SQL SERVER · {name}", "b": sqls, "at": a_sqls},
            {"t": f"DB2 · {name}", "b": db2, "s": s_db2, "at": a_db2}]


EP["sections"] = [
 T,

 {"id": "01", "chapter": "Why Reports Break Quietly", "bar": "Why reports break", "narration":
  "Reports rarely fail a database move because of page margins or chart colours. They fail inside the SQL. "
  "And the worst ones don't fail at all. They run, they look fine, and they return the wrong rows. "
  "Picture a utility with four hundred custom maintenance and inventory reports, written over a decade. "
  "When it consolidates onto DB2 on the way to Maximo Manage 9.2, dozens of queries either refuse to compile, "
  "or quietly drop work orders, miss a status, or turn a label into nothing at all. "
  "A question we often hear: can't AI just translate the whole library for us? "
  "It can draft the translations and save weeks of typing. But keep client data and schemas out of public models, "
  "have a person review every rewrite, and prove each report against real results. Let's build the cookbook.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "cards", "heading": "Synthetic library: 400 custom reports, ten years old", "end": "A question we often hear", "items": [
       {"t": "Won't compile", "b": "Dozens of queries refuse to run", "s": "red", "at": "refuse to compile"},
       {"t": "Wrong rows", "b": "Work orders dropped, a status missed", "s": "red", "at": "quietly drop work orders"},
       {"t": "Blank labels", "b": "A label turns into nothing at all", "s": "amber", "at": "turn a label into nothing"}]},
     {"kind": "cards", "heading": "A question we often hear: can AI translate it all?", "start": "A question we often hear", "cols": 2, "items": [
       {"t": "Yes, as a draft", "b": "Saves weeks of typing", "s": "green", "at": "It can draft the translations"},
       {"t": "No client data in public models", "b": "Keep data and schemas out", "s": "red", "at": "keep client data and schemas out"},
       {"t": "A person reviews every rewrite", "s": "navy", "at": "have a person review"},
       {"t": "Prove every report", "b": "Against real results", "s": "amber", "at": "prove each report"}]}]}},

 {"id": "02", "chapter": "Compatibility Mode Is Not the Answer", "bar": "Compatibility mode", "narration":
  "The first question is always the same. Can't DB2 just pretend to be ORACLE? "
  "There is a compatibility setting, and with the ORACLE profile it switches on ROWNUM, DUAL, CONNECT BY, ORACLE data types and ORACLE-style dates. "
  "But the most important parts only apply when the database is first created. "
  "You can't switch them on later, and IBM advises against changing the setting afterwards. "
  "Retrofitting a standard Maximo Manage database with instance-wide ORACLE behaviour changes how every table handles dates and empty strings. "
  "And for SQL SERVER reports there's no compatibility mode at all. ISNULL, TOP, GETDATE and plus-sign concatenation simply break. "
  "So check the database settings once with your DBA, then rewrite every data set in clean, portable SQL. "
  "Reports written that way survive the next upgrade too.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "cards", "heading": "DB2_COMPATIBILITY_VECTOR=ORA", "end": "And for SQL SERVER reports", "cols": 2, "items": [
       {"t": "What the ORACLE profile switches on", "b": "ROWNUM · DUAL · CONNECT BY · VARCHAR2 · NUMBER · ORACLE DATE", "s": "blue", "at": "There is a compatibility setting"},
       {"t": "Set at database creation only", "b": "The key parts can't be switched on later", "s": "amber", "at": "only apply when the database is first created"},
       {"t": "IBM advises against changing it", "b": "Not after creation", "s": "red", "at": "IBM advises against"},
       {"t": "Instance-wide behaviour", "b": "Changes how every table handles dates and empty strings", "s": "red", "at": "instance-wide ORACLE behaviour"}]},
     {"kind": "cards", "heading": "And for SQL SERVER?", "start": "And for SQL SERVER reports", "items": [
       {"t": "No T-SQL compatibility mode", "b": "ISNULL · TOP · GETDATE() · a + b: all break", "s": "red", "at": "no compatibility mode at all"},
       {"t": "Check once with your DBA", "b": "The database settings", "s": "navy", "at": "check the database settings once"},
       {"t": "Portable SQL", "b": "Survives the next upgrade too", "s": "green", "at": "clean, portable SQL"}]}]}},

 {"id": "03", "chapter": "The Cookbook: Nulls, CASE and Strings", "bar": "Nulls, CASE and strings", "narration":
  "Here is the cookbook, three columns at a time. Null replacement first. NVL on ORACLE, ISNULL on SQL SERVER, and on DB2, COALESCE. "
  "Watch the types: DB2 wants compatible types across every argument, so cast a number to text explicitly when you mix them. "
  "DECODE becomes a CASE expression. One trap: DECODE treats two NULLs as equal. "
  "A simple CASE that says when NULL never matches, because NULL equals NULL is unknown. Always use the searched form, when status is NULL. "
  "Concatenation. SQL SERVER uses a plus sign; DB2 uses the double pipe. And on ORACLE, an empty string is NULL and is quietly ignored. "
  "On DB2, anything joined to NULL becomes NULL. Wrap every nullable column in COALESCE before you join it. "
  "Finding text: LOCATE takes the search string first, like CHARINDEX, but the reverse of ORACLE's INSTR. An easy one to miss. "
  "A question we often hear: and a status filter that worked fine on SQL SERVER? "
  "SQL SERVER databases are often case-insensitive, so comp in lower case matched COMP. DB2 is case-sensitive by default. "
  "Normalise user text with UPPER on both sides, and remember that wrapping an indexed column in UPPER can stop the index being used.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "cards", "heading": "Nulls and CASE", "end": "Concatenation.", "cols": 3, "items":
       row3("null", "NVL(w.actlabcost, 0)", "ISNULL(w.actlabcost, 0)", "COALESCE(w.actlabcost, 0)\nCast when types mix",
            "NVL on ORACLE", "ISNULL on SQL SERVER", "on DB2, COALESCE") +
       row3("CASE", "DECODE(w.status, NULL, 'Missing', w.status)", "✗ CASE w.status WHEN NULL ... never matches",
            "✓ CASE WHEN w.status IS NULL THEN 'Missing' ... END",
            "DECODE becomes a CASE expression", "A simple CASE", "Always use the searched form")},
     {"kind": "cards", "heading": "Strings", "start": "Concatenation.", "end": "A question we often hear", "cols": 3, "items":
       row3("concat", "a.assetnum || ' - ' || a.description\n'' is NULL, ignored", "a.assetnum + ' - ' + a.description",
            "COALESCE(a.assetnum,'') || ' - ' || COALESCE(a.description,'')",
            "an empty string is NULL and is quietly ignored", "SQL SERVER uses a plus sign", "Wrap every nullable column") +
       row3("find", "INSTR(s, 'x')", "CHARINDEX('x', s)", "LOCATE('x', s)\nSearch string first",
            "reverse of ORACLE's INSTR", "like CHARINDEX", "LOCATE takes the search string first", "amber")},
     {"kind": "cards", "heading": "A question we often hear: the status filter", "start": "A question we often hear", "items": [
       {"t": "SQL SERVER", "b": "Often case-insensitive: 'comp' matched 'COMP'", "at": "often case-insensitive"},
       {"t": "DB2", "b": "Case-sensitive by default", "s": "red", "at": "DB2 is case-sensitive by default"},
       {"t": "UPPER on both sides", "b": "But UPPER on an indexed column can stop the index being used", "s": "amber", "at": "Normalise user text"}]}]}},

 {"id": "04", "chapter": "Dates, Joins and Row Limits", "bar": "Dates, joins, row limits", "narration":
  "Dates cause the most silent drift. SYSDATE and GETDATE become current timestamp. "
  "Adding days or hours uses labelled durations, written out: plus thirty days, plus twelve hours. "
  "ORACLE's fractional days, like plus nought point five, must become plus twelve hours. "
  "For whole days between two dates, use DAYS of one minus DAYS of the other. "
  "Subtracting dates directly on DB2 returns a packed duration, not a count of days. Keep that one in mind; it comes back in chapter eight. "
  "Outer joins. Rewrite ORACLE's plus sign as a standard left outer join, and watch where the filter lands. "
  "A filter on the optional table belongs in the on clause. Put it in the where clause and your outer join silently becomes an inner join. "
  "Row limits move to fetch first, at the very end, after the order by. "
  "For the latest meter reading per asset, use row number in a CTE. "
  "Hierarchies written with CONNECT BY become a recursive CTE with a depth guard, or a simple join to the LOCANCESTOR table.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "cards", "heading": "Dates", "end": "Outer joins.", "cols": 3, "items":
       row3("now / add", "SYSDATE\nd + 30   ·   d + 12/24", "GETDATE()\nDATEADD(day, 30, d)", "CURRENT TIMESTAMP\nd + 30 DAYS   ·   d + 12 HOURS",
            "SYSDATE and GETDATE", "SYSDATE and GETDATE", "labelled durations") +
       row3("days between", "TRUNC(d2) - TRUNC(d1)", "DATEDIFF(day, d1, d2)", "DAYS(d2) - DAYS(d1)\nNot d2 - d1: that is a duration",
            "For whole days between two dates", "For whole days between two dates", "use DAYS of one minus DAYS", "amber")},
     {"kind": "code2", "heading": "Outer joins: where the filter lands", "start": "Outer joins.", "end": "Row limits move to fetch first",
      "left": {"title": "ORACLE", "rows": [
        {"t": "w.location = l.location(+)\nAND l.siteid(+) = 'NORTH'", "s": "blue", "at": "Rewrite ORACLE's plus sign"}]},
      "right": {"title": "DB2", "rows": [
        {"t": "✗  LEFT OUTER JOIN locations l ON ...\n    WHERE l.siteid = 'NORTH'", "b": "Silently becomes an inner join", "s": "red", "at": "Put it in the where clause"},
        {"t": "✓  LEFT OUTER JOIN locations l\n    ON l.location = w.location AND l.siteid = 'NORTH'", "b": "Filter on the optional table in the ON clause", "s": "green", "at": "belongs in the on clause"}]}},
     {"kind": "code2", "heading": "Row limits and hierarchies", "start": "Row limits move to fetch first",
      "left": {"title": "ORACLE / SQL SERVER", "rows": [
        {"t": "WHERE ROWNUM <= 10   ·   SELECT TOP 10", "at": "Row limits move to fetch first"},
        {"t": "Latest reading per asset", "at": "latest meter reading"},
        {"t": "START WITH ... CONNECT BY PRIOR", "at": "Hierarchies written with CONNECT BY"}]},
      "right": {"title": "DB2", "rows": [
        {"t": "ORDER BY reportdate DESC\nFETCH FIRST 10 ROWS ONLY", "s": "green", "at": "after the order by"},
        {"t": "ROW_NUMBER() OVER (PARTITION BY assetnum\nORDER BY readingdate DESC) in a CTE", "s": "green", "at": "use row number in a CTE"},
        {"t": "Recursive CTE with a depth guard, or JOIN LOCANCESTOR", "s": "green", "at": "a recursive CTE with a depth guard"}]}}]}},

 {"id": "05", "chapter": "Inside a Maximo BIRT Report", "bar": "Inside a BIRT report", "narration":
  "Now the part most cookbooks miss. In a Maximo BIRT report, the SQL usually isn't sitting in a plain data set. "
  "It lives in a scripted data set, written as JavaScript. "
  "The statement is built as a text string in the open method, often from several pieces, and read row by row in the fetch method. "
  "So search the report design file for select, then read the whole open method, not just the first line. "
  "Here's a real-shaped example, fully synthetic. A work order cost report on ORACLE. NVL for costs. DECODE for the status. "
  "Truncated SYSDATE minus report date for age. Plus-sign joins to locations. And ROWNUM five hundred, before the order by. "
  "After: COALESCE, a searched CASE, DAYS minus DAYS for a true age, a left outer join with the site match kept in the on clause, "
  "and minus ninety days, labelled. Every calculated column gets its own alias, so the fetch bindings match what the DB2 driver returns. "
  "A question we often hear: why does the alias matter if the query runs? "
  "Because the DB2 JDBC driver returns the base column name and the alias separately. "
  "Work order, asset and location all have a description column. Without unique aliases, the bindings collide, and the report errors or shows the wrong field. "
  "One more change worth telling the report owner about. The old version cut five hundred rows, then sorted them. "
  "The new one returns the five hundred most recent, as the title always promised. The output changes, and that's the fix. "
  "Where a report hard-codes SYSDATE, prefer the Maximo report library's platform-neutral helpers, after checking the method names in your release.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "flow", "heading": "Anatomy of a Maximo BIRT report design", "end": "Here's a real-shaped example", "nodes": [
       {"t": "Scripted data set", "b": "Written as JavaScript", "at": "It lives in a scripted data set"},
       {"t": "open method", "b": "Builds sqlText, often from several pieces; adds the where parameter", "s": "amber", "at": "in the open method"},
       {"t": "fetch method", "b": "Reads row by row, binds output columns", "at": "read row by row in the fetch method"},
       {"t": "Search the design file", "b": "Find select, then read the whole open method", "s": "green", "at": "search the report design file"}]},
     {"kind": "code2", "heading": "Synthetic work order cost report", "start": "Here's a real-shaped example", "end": "A question we often hear",
      "left": {"title": "BEFORE: ORACLE", "rows": [
        {"t": "nvl(w.actlabcost, 0)", "s": "red", "at": "NVL for costs"},
        {"t": "decode(w.status, ...)", "s": "red", "at": "DECODE for the status"},
        {"t": "trunc(sysdate) - trunc(w.reportdate)", "s": "red", "at": "Truncated SYSDATE"},
        {"t": "w.location = l.location(+)", "s": "red", "at": "Plus-sign joins"},
        {"t": "rownum <= 500 ... order by", "s": "red", "at": "ROWNUM five hundred"}]},
      "right": {"title": "AFTER: DB2", "rows": [
        {"t": "coalesce(w.actlabcost, 0) as labcost", "s": "green", "at": "After: COALESCE"},
        {"t": "case when ... end as statusdesc", "s": "green", "at": "a searched CASE"},
        {"t": "days(current timestamp) - days(w.reportdate) as agedays", "s": "green", "at": "DAYS minus DAYS for a true age"},
        {"t": "left outer join locations l on ... and l.siteid = w.siteid", "s": "green", "at": "site match kept in the on clause"},
        {"t": "order by w.reportdate desc fetch first 500 rows only", "s": "green", "at": "minus ninety days, labelled"}]},
      "note": "Every calculated column gets its own alias"},
     {"kind": "cards", "heading": "A question we often hear: why the alias?", "start": "A question we often hear", "cols": 2, "items": [
       {"t": "DB2 JDBC driver", "b": "Returns the base column name and the alias separately", "s": "navy", "at": "returns the base column name"},
       {"t": "Colliding descriptions", "b": "Work order, asset and location: errors or the wrong field", "s": "red", "at": "the bindings collide"},
       {"t": "Old: 500 arbitrary rows. New: the 500 most recent", "b": "The output changes, and that's the fix", "s": "amber", "at": "The old version cut five hundred rows"},
       {"t": "Platform-neutral helpers", "b": "From the report library; check method names for your release", "s": "green", "at": "platform-neutral helpers"}]}]}},

 {"id": "06", "chapter": "Cognos: Four Layers to Move", "bar": "Cognos", "narration":
  "If your Maximo data also feeds Cognos Analytics, the move touches four layers. First, the data source connection. "
  "Create the DB2 connection with the same data source name, so packages and reports keep finding it, and test the sign-on and schema. "
  "Second, the framework model. Recheck the metadata against DB2, confirm date versus timestamp and decimal precision, and re-verify relationships and determinants. "
  "Third, native SQL and pass-through query subjects. These carry ORACLE dialect, so rewrite them with the cookbook. "
  "Better still, use model query subjects, and let Cognos generate the right dialect for whatever database it's connected to. "
  "Fourth, republish the packages, then run every report with the same prompt values on both databases and compare the totals. "
  "Data modules follow the same pattern: repoint the connection, reload the metadata, and retest the date calculations.",
  "visual": {"kind": "check", "heading": "Cognos Analytics: four layers to move", "items": [
     {"t": "1. Data source connection: same name, test sign-on and schema", "at": "First, the data source connection"},
     {"t": "2. Framework model: dates, decimals, relationships, determinants", "at": "Second, the framework model"},
     {"t": "3. Native SQL query subjects: rewrite, or use model query subjects", "s": "amber", "at": "Third, native SQL"},
     {"t": "4. Republish packages, compare totals with the same prompts", "at": "Fourth, republish the packages"},
     {"t": "Data modules: repoint, reload, retest dates", "s": "blue", "at": "Data modules follow the same pattern"}]}},

 {"id": "07", "chapter": "The Library Workflow", "bar": "Library workflow", "narration":
  "Converting one report is easy. Converting four hundred on time needs a production line. "
  "Inventory every report design and Cognos specification, with owner, last run date and consumers. "
  "Then retire before you convert. Reports nobody has run in twelve months, and nobody needs for audit, go first. "
  "In most libraries that removes a third of the work or more. "
  "Classify the rest: green is portable, amber is a mechanical rewrite, red is a logic change, like hierarchies, date maths, or ROWNUM before order by. "
  "Convert in batches by application area, with one reviewer per batch. "
  "Then diff every converted report against the original on a frozen snapshot. Row counts, missing keys, column values, and NULL against empty string. "
  "Sign off with the owner on totals and a few spot-checked records. "
  "A question we often hear: how do I know if the programme is on track? Four measures. Reports retired. Reports converted per week. "
  "The share with a zero diff at first attempt, aiming for eighty per cent after the first batch. And open diffs older than five working days.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "flow", "heading": "A production line for the report library", "end": "A question we often hear", "w": 300, "nodes": [
       {"t": "Inventory", "b": "Owner, last run, consumers", "at": "Inventory every report design"},
       {"t": "Retire", "b": "Not run in 12 months, not needed for audit", "s": "green", "at": "retire before you convert"},
       {"t": "Classify", "b": "Green portable · amber mechanical · red logic", "s": "amber", "at": "Classify the rest"},
       {"t": "Convert", "b": "Batches by area, one reviewer each", "at": "Convert in batches"},
       {"t": "Diff", "b": "Rows, keys, values, NULL against empty string", "s": "blue", "at": "diff every converted report"},
       {"t": "Sign off", "b": "Totals and spot checks with the owner", "s": "green", "at": "Sign off with the owner"}]},
     {"kind": "cards", "heading": "A question we often hear: are we on track?", "start": "A question we often hear", "cols": 2, "items": [
       {"t": "Reports retired", "at": "Reports retired"},
       {"t": "Converted per week", "at": "Reports converted per week"},
       {"t": "Zero diff at first attempt", "b": "Target 80% or more after the first batch", "s": "green", "at": "zero diff at first attempt"},
       {"t": "Open diffs older than 5 days", "s": "amber", "at": "open diffs older than five"}]}]}},

 {"id": "08", "chapter": "Three Synthetic Scenarios", "bar": "Three scenarios", "narration":
  "Three stories. All invented, all very familiar. None of them produced an error. "
  "A water utility's monthly cost report showed labour costs down seven per cent. "
  "The site filter had moved into the where clause, turning the outer join into an inner join and dropping every work order without a location. "
  "The result-set diff caught it in minutes. "
  "An estates team's ageing report got every open job's age wrong. Current date minus a date returns a packed duration on DB2, "
  "so a job forty-five days old showed as one hundred and fifteen. DAYS minus DAYS fixed it, and a library-wide search found eleven more. "
  "A fleet operator's report ran perfectly from report administration and failed from the work order list. "
  "The report's own SQL was clean. The where parameter carried a public saved query that still used NVL. "
  "Converting saved queries is now on their checklist. "
  "A question we often hear: so what's the one habit to keep? Never accept it ran as proof. Every one of those reports ran. "
  "Each defect was caught by comparing results, not by reading error logs.",
  "visual": {"kind": "cards", "heading": "Three synthetic scenarios, no errors", "cols": 2, "items": [
     {"t": "Water utility: labour costs down 7%", "b": "Site filter in WHERE turned the outer join inner", "s": "red", "at": "A water utility"},
     {"t": "Estates team: every job's age wrong", "b": "45 days showed as 115; DAYS minus DAYS fixed it", "s": "red", "at": "An estates team"},
     {"t": "Fleet operator: fails from the list", "b": "The where parameter carried a saved query with NVL", "s": "red", "at": "A fleet operator"},
     {"t": "The habit: never accept \"it ran\"", "b": "Compare results, not error logs", "s": "green", "at": "Never accept it ran as proof"}]}},

 {"id": "09", "chapter": "Close", "narration":
  "Portable SQL, not compatibility flags. Fix the saved queries as well as the reports. "
  "And diff every report on a frozen snapshot before business users see it. "
  "The full cookbook, with all twenty-four constructs side by side, is at www.scaitechs.com. "
  "Subscribers can download the quick-reference table from the members' area.",
  "visual": {"kind": "cards", "heading": "Three takeaways", "items": [
     {"t": "Portable SQL", "b": "Not compatibility flags", "s": "blue", "at": "Portable SQL"},
     {"t": "Fix the saved queries too", "s": "amber", "at": "Fix the saved queries"},
     {"t": "Diff every report", "b": "On a frozen snapshot", "s": "green", "at": "diff every report on a frozen snapshot"}]}},

 E,
]
add_disclaimer(EP)
