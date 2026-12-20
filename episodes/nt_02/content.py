# Academy new topic NT02: Two-Step Migration, Maximo 7.6 from SQL SERVER to ORACLE, then to Maximo Application Suite 9.2 on ORACLE.
# Source: NT02 article v1.0 and long-video script v1.0 (Drive NEW_TOPICS_Dec2026). Narration = captions.
# Presenter-free narration; challenger questions are spoken by the narrator and shown as a card. Synthetic examples only.
import nt_helpers as nt
from series_evom import cards

CODE, NT, N = "NTMAX", 2, 1
TITLE = "Two-Step Migration: Maximo 7.6 From SQL SERVER to ORACLE, Then to Maximo Application Suite 9.2 on ORACLE"
nt.register(CODE, "IBM Maximo and Maximo Application Suite", N, TITLE)
THEME, AREA = "maximo", 2
FIRST_LINE = f"SCAITECHS Academy, IBM Maximo and Maximo Application Suite: {TITLE}."
RELATED = ("Related: the two-step migration from ORACLE to DB2, and the contract mobilisation and data gathering topics, "
           "in the SCAITECHS Academy at www.scaitechs.com.")


def q(text, anchor):
    return cards("A Question We Often Hear", [(text, "", anchor, "amber")], cols=1, start=anchor)


EP = nt.meta(CODE, NT, N, "",
             "Why converting a Maximo 7.6.1 database from SQL SERVER to ORACLE should come before the upgrade to Maximo Application Suite 9.2: "
             "three routes, identical software, empty strings and NULL, case and date traps, function rewrites, sequences and database properties, "
             "the upgrade on ORACLE and a sign-off checklist.",
             "https://www.scaitechs.com/insights",
             "#IBMMaximo #MaximoApplicationSuite #ORACLE #SQLSERVER #DataMigration #AssetManagement")
EP["sections"] = [
 nt.title_sec(CODE, N, "IBM Maximo and Maximo Application Suite · SCAITECHS Academy",
              "A two-step migration. Maximo 7.6.1, from SQL SERVER to ORACLE, and then on to Maximo Application Suite 9.2, still on ORACLE."),
 {"id": "01", "chapter": "One Change at a Time", "bar": "One change at a time", "narration":
  "Changing database and upgrading Maximo are both big moves. Doing them in the same weekend means that when a number changes, nobody can say which move changed it. "
  "Plenty of Maximo 7.6.1 systems still run on SQL SERVER. When the organisation's standard is ORACLE, or the ORACLE team and licences are already there, "
  "the upgrade feels like the right moment to switch. It is. But the order matters more than the moment. "
  "Be honest about the alternative, too. Maximo Application Suite 9.2 still supports SQL SERVER. If your estate is healthy and the deadline is tight, staying put removes a whole workstream. "
  "A question we often hear: so moving to ORACLE is optional? Technically, yes. It's a business decision. This video is for teams who've already made it.",
  "visual": {"kind": "multi", "scenes": [
     cards("Two Big Moves", [
       ("New database", "SQL SERVER to ORACLE", "Changing database", "blue"),
       ("New release", "Maximo 7.6.1 to Maximo Application Suite 9.2", "upgrading Maximo", "blue"),
       ("Both in one weekend?", "Which one broke it?", "nobody can say which move changed it", "red")]),
     cards("Move or Stay?", [
       ("Reasons to move", "Corporate standard · skills · licences already held · consolidation", "the organisation's standard is ORACLE", "green"),
       ("Reasons to stay", "Supported version · tight deadline · logic outside Maximo", "Be honest about the alternative", "amber")]),
     q("So moving to ORACLE is optional?", "A question we often hear")]}},
 {"id": "02", "chapter": "Three Routes, One Recommendation", "bar": "Three routes", "narration":
  "There are three possible routes. Route A converts the database first, on the same Maximo release, and upgrades afterwards. "
  "Route B upgrades on SQL SERVER and converts later. Route C does everything in one weekend. "
  "Route C isn't an upgrade path IBM describes, and every defect then has three possible causes. "
  "Route B is reasonable when the upgrade date is fixed and the ORACLE team isn't ready yet. But for most estates, Route A wins. "
  "Here's why. In step one, users test a system they already know, so they spot a wrong total instantly. "
  "The SQL clean-up happens on familiar software. And when the upgrade arrives, the stored SQL is already ORACLE-ready, "
  "so upgrade testing can focus on the new interface, security and operations.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "flow", "heading": "Route A: Convert First, Upgrade Second", "nodes": [
       {"t": "SQL SERVER", "b": "Maximo 7.6.1", "s": "blue", "at": "Route A converts the database first"},
       {"t": "ORACLE", "b": "Same Maximo release", "at": "on the same Maximo release"},
       {"t": "Maximo Application Suite 9.2", "b": "Still on ORACLE", "s": "green", "at": "upgrades afterwards"}]},
     cards("The Other Routes", [
       ("Route B", "Upgrade on SQL SERVER, convert later", "Route B upgrades on SQL SERVER", "amber"),
       ("Route C", "Everything in one weekend: three possible causes per defect", "Route C does everything in one weekend", "red")]),
     cards("Why Route A Wins", [
       ("Familiar software", "Users spot a wrong total instantly", "users test a system they already know", "green"),
       ("SQL fixed before the upgrade", "Clean-up on software people know", "The SQL clean-up happens on familiar software", "green"),
       ("Focused upgrade testing", "Interface, security and operations", "upgrade testing can focus", "green")])]}},
 {"id": "03", "chapter": "Step One: Same Version, New Database", "bar": "Step one", "narration":
  "Step one has a golden rule: identical software on both sides. Same release, fix pack, interim fixes and add-ons. "
  "Let Maximo create the empty ORACLE schema itself, from the same media. Never translate SQL SERVER table definitions by hand. "
  "Agree the ORACLE build early. A Unicode character set, because SQL SERVER already holds Unicode text. "
  "Character length semantics, because Maximo lengths are characters, not bytes; confirm that against the install guide for your fix pack. "
  "ORACLE Text, if any attribute uses text search. And the server time zone, or every new record drifts by an hour in summer. "
  "Then the pattern: empty Maximo, re-apply configuration, compare metadata, load data only, reset sequences, restore properties, gather statistics, "
  "run the Integrity Checker, and reconcile with the business. "
  "Don't skip the metadata comparison. Extract MAXATTRIBUTE from both sides, object by object and attribute by attribute, with type, length, scale and required flag, "
  "and run a straightforward diff. The target should show zero unexplained differences before a single business row moves. "
  "In practice, the differences you find are custom attributes someone added directly in production years ago and never recorded anywhere. "
  "A question we often hear: what about the ROWSTAMP column? Every table has one. Good catch. On SQL SERVER, ROWSTAMP is a database-generated row version. "
  "On ORACLE, it's a number maintained by Maximo's triggers. Don't copy one into the other as if they were the same thing, "
  "and re-baseline any integration that uses ROWSTAMP for delta extracts.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "check", "heading": "Identical Software on Both Sides", "items": [
       {"t": "Same release and fix pack", "at": "Same release, fix pack"},
       {"t": "Same interim fixes and add-ons", "at": "interim fixes and add-ons"},
       {"t": "Empty ORACLE schema created by Maximo itself", "at": "Let Maximo create the empty ORACLE schema itself"},
       {"t": "Never translate table definitions by hand", "at": "Never translate SQL SERVER table definitions by hand"}]},
     cards("The ORACLE Build", [
       ("Unicode character set", "AL32UTF8", "A Unicode character set", "blue"),
       ("Character length semantics", "Confirm for your fix pack", "Character length semantics", "blue"),
       ("ORACLE Text", "If any attribute uses text search", "ORACLE Text, if any attribute", "blue"),
       ("Time zone agreed", "Or records drift an hour in summer", "the server time zone", "amber")], cols=2),
     {"kind": "flow", "heading": "The Load Pattern", "nodes": [
       {"t": "Empty Maximo", "at": "Then the pattern: empty Maximo"},
       {"t": "Configuration and metadata compare", "at": "compare metadata"},
       {"t": "Load data only", "at": "load data only"},
       {"t": "Sequences, properties, statistics", "at": "reset sequences"},
       {"t": "Integrity Checker and reconcile", "s": "green", "at": "run the Integrity Checker"}]},
     {"kind": "code2", "heading": "MAXATTRIBUTE: Source Versus Target", "start": "Don't skip the metadata comparison",
      "left": {"title": "SQL SERVER", "rows": [
        {"t": "objectname, attributename, maxtype, length, scale, required", "at": "Extract MAXATTRIBUTE from both sides"},
        {"t": "ASSET.CUSTREF  ALN  40", "s": "amber", "at": "custom attributes someone added"}]},
      "right": {"title": "ORACLE", "rows": [
        {"t": "Same extract, same columns", "at": "run a straightforward diff"},
        {"t": "Zero unexplained differences", "b": "Before a single business row moves", "s": "green", "at": "zero unexplained differences"}]}},
     q("What about the ROWSTAMP column? Every table has one.", "A question we often hear")]}},
 {"id": "04", "chapter": "Empty Strings Become NULL", "bar": "Empty strings and NULL", "narration":
  "Here's the trap that hits first. On SQL SERVER, an empty string and NULL are different values. On ORACLE, an empty string is NULL. "
  "That has two consequences. First, any required column holding empty strings fails to load. "
  "Second, any stored query that tests equals empty string returns nothing on ORACLE. Ever. No error, just an empty list. "
  "In one synthetic example, a ferry operator lost three thousand four hundred asset rows in the first rehearsal. "
  "An old interface had filled a required custom field with blanks. The team set an agreed default at source, fixed the interface, and the second rehearsal loaded cleanly. "
  "A question we often hear: how do I find these before the rehearsal? Profile the source. "
  "Generate a count of empty strings for every not-null text column, straight from the SQL SERVER catalogue. The article gives you the script.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "code2", "heading": "Empty String Versus NULL", "start": "Here's the trap that hits first",
      "left": {"title": "SQL SERVER", "rows": [
        {"t": "''  and  NULL  are different values", "at": "an empty string and NULL are different values"},
        {"t": "INSERT '' into a NOT NULL column  ✓", "s": "green", "at": "any required column holding empty strings"},
        {"t": "WHERE description = ''  finds rows", "at": "tests equals empty string"}]},
      "right": {"title": "ORACLE", "rows": [
        {"t": "''  IS  NULL", "s": "red", "at": "On ORACLE, an empty string is NULL"},
        {"t": "INSERT '' into a NOT NULL column  ✗", "s": "red", "at": "fails to load"},
        {"t": "WHERE description = ''  finds nothing", "b": "Rewrite as description IS NULL", "s": "red", "at": "returns nothing on ORACLE"}]}},
     cards("Synthetic Scenario: A Ferry Operator", [
       ("Rehearsal one", "3,400 asset rows rejected", "three thousand four hundred asset rows", "red"),
       ("Root cause", "An old interface filled a required field with blanks", "An old interface", "amber"),
       ("Rehearsal two", "Agreed default at source, interface fixed: clean load", "loaded cleanly", "green")]),
     q("How do I find these before the rehearsal?", "A question we often hear")]}},
 {"id": "05", "chapter": "Case, Dates and Functions", "bar": "Case, dates and functions", "narration":
  "The second trap is quieter. Most SQL SERVER Maximo databases ignore case when they compare text. ORACLE doesn't. "
  "A synthetic pharmaceutical calibration query searched for balance. On SQL SERVER it found two hundred and twelve lab balances. "
  "On ORACLE it found thirty-seven, because most descriptions start with a capital B. "
  "The fix: compare in upper case, and add a function-based index if the table is large. Better still, correct literals to the case Maximo actually stores. "
  "The function swaps are mostly mechanical. ISNULL becomes NVL, or better, COALESCE, which works on both. The plus sign for joining text becomes double pipe. "
  "GETDATE becomes SYSDATE. Top ten becomes fetch first ten rows only. And no-lock hints simply go. "
  "Dates need thought, not just translation. DATEDIFF counts midnights crossed. ORACLE date subtraction counts exact twenty-four hour periods. "
  "A synthetic ski resort escalation flagged late lift work a night too late until the team agreed a calendar-day rule and tested at one minute to midnight and one minute past. "
  "So where does all this SQL actually live? In relationships, saved queries, conditions, escalations, table domains, start centre KPIs, cron task parameters, "
  "automation scripts and report designs. Search them all on the source, then classify each hit: works, rewrite, or retire.",
  "visual": {"kind": "multi", "scenes": [
     cards("Case Sensitivity", [
       ("SQL SERVER", "description LIKE '%balance%'  →  212 rows", "two hundred and twelve lab balances", "blue"),
       ("ORACLE", "Same query  →  37 rows", "On ORACLE it found thirty-seven", "red"),
       ("Fix", "Compare in upper case · function-based index · correct literals", "compare in upper case", "green")]),
     {"kind": "code2", "heading": "Function Rewrites", "start": "The function swaps are mostly mechanical",
      "left": {"title": "SQL SERVER", "rows": [
        {"t": "ISNULL(x, 0)", "at": "ISNULL becomes NVL"},
        {"t": "a + b", "at": "The plus sign for joining text"},
        {"t": "GETDATE()", "at": "GETDATE becomes SYSDATE"},
        {"t": "SELECT TOP 10", "at": "Top ten becomes"},
        {"t": "WITH (NOLOCK)", "s": "red", "at": "no-lock hints simply go"}]},
      "right": {"title": "ORACLE", "rows": [
        {"t": "NVL(x, 0)  or  COALESCE(x, 0)", "s": "green", "at": "COALESCE, which works on both"},
        {"t": "a || b", "at": "becomes double pipe"},
        {"t": "SYSDATE", "at": "GETDATE becomes SYSDATE"},
        {"t": "FETCH FIRST 10 ROWS ONLY", "at": "fetch first ten rows only"},
        {"t": "(removed)", "at": "no-lock hints simply go"}]}},
     {"kind": "code2", "heading": "Dates Need Thought", "start": "Dates need thought",
      "left": {"title": "SQL SERVER", "rows": [
        {"t": "DATEDIFF(day, reportdate, GETDATE()) > 30", "b": "Counts midnights crossed", "at": "DATEDIFF counts midnights crossed"}]},
      "right": {"title": "ORACLE", "rows": [
        {"t": "reportdate < SYSDATE - 30", "b": "Exact 24-hour periods: agree a calendar-day rule", "s": "green", "at": "exact twenty-four hour periods"}]}},
     cards("Where Stored SQL Lives", [
       ("Relationships and saved queries", "", "In relationships, saved queries", "blue"),
       ("Conditions and escalations", "", "conditions, escalations", "blue"),
       ("Domains, KPIs and cron tasks", "", "table domains", "blue"),
       ("Scripts and reports", "", "automation scripts and report designs", "blue"),
       ("Classify every hit", "Works · rewrite · retire", "classify each hit", "green")], cols=2)]}},
 {"id": "06", "chapter": "Sequences and System Properties", "bar": "Sequences and properties", "narration":
  "MAXSEQUENCE lists every sequence and the column it feeds. After the final delta load, and only then, restart every ORACLE sequence above the highest value in use, "
  "with a safety margin. Reset too early and the first record on go-live morning fails with a duplicate key. "
  "Now one that catches experienced teams. Maximo keeps database-specific settings in its own tables: the mxe.db properties. "
  "They even tell Maximo which null function to use when it builds SQL. Copy them from SQL SERVER, and ORACLE receives SQL SERVER instructions. "
  "Export them from a clean ORACLE install before the load, and restore them afterwards. "
  "And don't stop at Maximo itself. Look for SQL SERVER agent jobs, linked servers and stored procedures feeding finance. "
  "They're usually forgotten until the first month-end, when the finance interface goes quiet and someone asks why. "
  "List them in week one, give each an owner, and decide whether it moves to ORACLE, moves into Maximo, or retires.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "window", "title": "MAXSEQUENCE", "rows": [
       {"t": "WORKORDERSEQ → WORKORDER.WORKORDERID", "b": "One row per sequence and the column it feeds", "at": "MAXSEQUENCE lists every sequence"},
       {"t": "ALTER SEQUENCE maximo.workorderseq RESTART START WITH <max + 1000>", "s": "green", "at": "restart every ORACLE sequence"},
       {"t": "Only after the final delta load", "s": "amber", "at": "After the final delta load, and only then"},
       {"t": "Too early: duplicate key on go-live morning", "s": "red", "at": "fails with a duplicate key"}]},
     {"kind": "code2", "heading": "Database Properties", "start": "Now one that catches experienced teams",
      "left": {"title": "Copied from SQL SERVER", "rows": [
        {"t": "mxe.db.format.nullvalue = ISNULL", "s": "red", "at": "Copy them from SQL SERVER"}]},
      "right": {"title": "From a clean ORACLE install", "rows": [
        {"t": "mxe.db.format.nullvalue = NVL", "s": "green", "at": "Export them from a clean ORACLE install"}]}},
     cards("Logic Outside Maximo", [
       ("Agent jobs and linked servers", "", "agent jobs, linked servers", "amber"),
       ("Stored procedures feeding finance", "", "stored procedures feeding finance", "amber"),
       ("Week one: list, own, decide", "Move to ORACLE · move into Maximo · retire", "List them in week one", "green")])]}},
 {"id": "07", "chapter": "Step Two: The Upgrade on ORACLE", "bar": "Step two", "narration":
  "Once step one has survived at least one month-end, step two is a standard IBM upgrade. The database stays on ORACLE. "
  "Manage runs in containers on Red Hat OpenShift, points at the same database, and updates the data model during deployment. "
  "Prepare the usual list. Confirm your fix pack is a supported upgrade source. Fix every Integrity Checker error. "
  "Rebuild Java customisations for the newer Java level. Retest reports. Plan users, single sign-on and API keys. "
  "And confirm your ORACLE version on IBM's compatibility report for Maximo Application Suite 9.2. "
  "A question we often hear: how long should we wait between the two steps? Long enough to prove step one under real load. "
  "One full month-end close, one cycle of planned maintenance generation, and the main integrations running cleanly for a few weeks. "
  "In practice that's one to three months. Use the gap well: build the OpenShift platform, run the first upgrade rehearsal on a copy of the new ORACLE database, "
  "and train users on the new interface while their numbers are still familiar. "
  "Here's the pay-off. If a total changes during step two, you already know it isn't the database. That alone saves weeks of argument.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "flow", "heading": "Step Two", "nodes": [
       {"t": "Step one proven", "b": "At least one month-end", "s": "green", "at": "survived at least one month-end"},
       {"t": "Maximo Application Suite 9.2", "b": "Manage on Red Hat OpenShift", "at": "Manage runs in containers"},
       {"t": "Database unchanged", "b": "Still ORACLE", "s": "green", "at": "points at the same database"}]},
     {"kind": "check", "heading": "Upgrade Preparation", "items": [
       {"t": "Upgrade source level confirmed", "at": "supported upgrade source"},
       {"t": "Integrity Checker clean", "at": "Fix every Integrity Checker error"},
       {"t": "Java customisations rebuilt", "at": "Rebuild Java customisations"},
       {"t": "Reports retested", "at": "Retest reports"},
       {"t": "Users, single sign-on and API keys", "at": "Plan users, single sign-on"},
       {"t": "ORACLE version on the compatibility report", "at": "compatibility report"}]},
     q("How long should we wait between the two steps?", "A question we often hear"),
     cards("The Pay-Off", [("If a total changes in step two", "It isn't the database", "you already know it isn't the database", "green")], cols=1)]}},
 {"id": "08", "chapter": "The Sign-Off Checklist", "bar": "Checklist", "narration":
  "Before anyone switches the connection: identical software on both sides. Metadata compared. Empty strings profiled and resolved. "
  "Stored SQL searched and rewritten. Case-sensitive comparisons reviewed. Database properties restored from a clean install. "
  "Sequences reset after the final delta. Text indexes built and statistics gathered. Integrity Checker clean. Integrations re-baselined. And business reconciliation signed. "
  "A question we often hear: if I had to pick one habit? Reconcile business answers, not just rows. Open work by site, stock value by storeroom, calibration due this week. "
  "Ask both systems the same question, and explain every difference in writing.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "check", "heading": "Sign-Off Checklist", "items": [
       {"t": "Identical software on both sides", "at": "identical software on both sides"},
       {"t": "Metadata compared", "at": "Metadata compared"},
       {"t": "Empty strings profiled and resolved", "at": "Empty strings profiled"},
       {"t": "Stored SQL searched and rewritten", "at": "Stored SQL searched"},
       {"t": "Case-sensitive comparisons reviewed", "at": "Case-sensitive comparisons"},
       {"t": "Properties restored from a clean install", "at": "Database properties restored"},
       {"t": "Sequences reset after the final delta", "at": "Sequences reset"},
       {"t": "Text indexes and statistics", "at": "Text indexes built"},
       {"t": "Integrity Checker clean", "at": "Integrity Checker clean"},
       {"t": "Integrations re-baselined", "at": "Integrations re-baselined"},
       {"t": "Business reconciliation signed", "at": "business reconciliation signed"}]},
     cards("Reconcile Business Answers", [
       ("Open work by site", "", "Open work by site", "blue"),
       ("Stock value by storeroom", "", "stock value by storeroom", "blue"),
       ("Calibration due this week", "", "calibration due this week", "blue"),
       ("Explain every difference in writing", "", "explain every difference in writing", "green")], cols=2, start="if I had to pick one habit")]}},
 {"id": "09", "chapter": "Three Takeaways", "bar": "Takeaways", "narration":
  "Convert first, upgrade second. Remember that empty strings and case change meaning. And reconcile business answers. "
  "The full article, with every script and side-by-side example, is on the SCAITECHS website. "
  "The voice in this video is AI-generated. Examples are synthetic; always validate with the vendor's documentation and your own testing.",
  "visual": {"kind": "check", "heading": "Three Takeaways", "items": [
     {"t": "Convert first, upgrade second", "at": "Convert first, upgrade second"},
     {"t": "Empty strings and case change meaning", "at": "empty strings and case change meaning"},
     {"t": "Reconcile business answers", "at": "And reconcile business answers"}]}},
 nt.end_sec(CODE, N,
            "Read the full article, with the profiling scripts, at www.scaitechs.com, in Insights. "
            "Related in the SCAITECHS Academy: the two-step migration from ORACLE to DB2, and the data gathering topics. Thanks for watching.",
            "Related: ORACLE to DB2 two-step migration · data gathering topics"),
]
