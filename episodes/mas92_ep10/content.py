# Episode 10 content: Pre-Migration Discovery: Maximo 7.6 on Oracle to Maximo Application Suite 9.2 on DB2.
# Source of truth: Guide10_PreMigration_Discovery_Oracle_Maximo76_to_MAS92_Db2 v2.0 (scaitechs.com, Guides).
# Narration = captions. Synthetic examples only; no client names. Scripts are described, never read aloud.
from series_mas92_extra import add_disclaimer, end_sec, fits_visual, SERIES_LABEL, SUBTITLE

TITLE = "Pre-Migration Discovery: Maximo 7.6 on Oracle to Maximo Application Suite 9.2 on DB2"
EP = {"name": "MAS92_Ep10_v1.0", "narration": "MAS92_Ep10_Narration_v1.0", "version": "1.0", "date": "14 December 2026",
      "title": TITLE, "series_line": f"{SERIES_LABEL}, Episode 10 (extension).",
      "source": "Guide 10 'Pre-Migration Discovery: Maximo 7.6 on Oracle to Maximo Application Suite 9.2 on DB2' v2.0 (scaitechs.com, Guides)", "hold": 20.0}
EP["sections"] = [
 {"id": "00", "chapter": "Title", "narration": "Moving to Maximo Application Suite 9.2, episode ten: Pre-Migration Discovery, from Maximo 7.6 on Oracle to Maximo Application Suite 9.2 on DB2.",
  "visual": {"kind": "title", "kicker": f"{SERIES_LABEL} · Episode 10", "title": "Pre-Migration Discovery: Maximo 7.6 on Oracle to MAS 9.2 on DB2", "subtitle": SUBTITLE},
  "notes": "Title card (house style)."},

 {"id": "01", "chapter": "Hook", "narration":
  "Most Maximo 7.6 estates on Oracle have been customised for a decade or more, and the documentation rarely keeps up. "
  "Reports run in BIRT and Cognos, logic hides in PL/SQL packages and triggers, and nobody is quite sure which fields are standard. "
  "Before anyone designs the move to Maximo Application Suite 9.2 on DB2, you need evidence. This episode shows how to collect it, read-only, in about two weeks.",
  "visual": {"kind": "cards", "heading": "Evidence before design", "items": [
     {"t": "Years of customisation", "b": "Documentation rarely keeps up", "s": "amber", "at": "customised for a decade"},
     {"t": "Hidden logic", "b": "Reports, PL/SQL packages, triggers", "s": "red", "at": "logic hides in PL/SQL"},
     {"t": "Read-only discovery", "b": "About two weeks of evidence", "s": "green", "at": "collect it, read-only"}]}},

 {"id": "02", "chapter": "Where This Episode Fits", "bar": "Where it fits", "narration":
  "Here is where this episode fits. On the left is on-premises Maximo 7.6, with its Oracle database, reports, scripts and integrations. "
  "In the middle is the migration path. On the right is Maximo Application Suite 9.2 on DB2. "
  "This episode works entirely on the left: it measures the source before any design decision is made.",
  "visual": fits_visual(0, "This episode: discovery of the source", "Reports · data dictionary · Oracle objects · PL/SQL · volumes · customisations",
                        "On the left is on-premises Maximo 7.6", "In the middle is the migration path", "On the right is Maximo Application Suite 9.2", "This episode works entirely on the left")},

 {"id": "03", "chapter": "Why Discovery Comes First", "bar": "Why discovery first", "narration":
  "Three things change at once: the database, the application platform and often the hosting. "
  "IBM's upgrade guidance is clear that the database platform does not change inside the upgrade itself, so the move from Oracle to DB2 is its own step. "
  "The risks are predictable. Oracle-only SQL in relationships and reports. Empty strings that Oracle stores as NULL and DB2 does not. "
  "Indexes, views and code created directly in Oracle that Maximo knows nothing about. And custom Java built for an older runtime.",
  "visual": {"kind": "cards", "heading": "The predictable risks", "cols": 2, "items": [
     {"t": "Database move is its own step", "b": "Not part of the upgrade itself", "s": "navy", "at": "its own step"},
     {"t": "Oracle-only SQL", "b": "Relationships, conditions, reports", "s": "red", "at": "Oracle-only SQL"},
     {"t": "Empty string versus NULL", "b": "Silent differences after the move", "s": "red", "at": "Empty strings"},
     {"t": "Objects outside Maximo", "b": "Indexes, views, code, jobs", "s": "amber", "at": "Maximo knows nothing about"},
     {"t": "Custom Java", "b": "Built for an older runtime", "s": "amber", "at": "custom Java"}]}},

 {"id": "04", "chapter": "The Discovery Pack", "narration":
  "The answer is a discovery pack: ten read-only SQL scripts, run as the Maximo schema owner on a restored copy of production. "
  "Script zero zero is the pre-flight check. It confirms the Oracle release, the character set, every installed product and add-on, and that every column the pack needs exists in your fix pack. "
  "A run-all script then writes one output file per script. "
  "The scripts are not read out in this video. Subscribers can download the full pack, with the diagrams and a sample of every output, from www.scaitechs.com.",
  "visual": {"kind": "flow", "heading": "Ten read-only scripts", "nodes": [
     {"t": "Restored copy", "b": "Schema owner, read-only", "at": "restored copy of production"},
     {"t": "00 Pre-flight", "b": "Versions, add-ons, column check", "s": "blue", "at": "pre-flight check"},
     {"t": "01 to 08", "b": "One output file per script", "at": "one output file per script"},
     {"t": "Download", "b": "Subscribers: scaitechs.com", "s": "green", "at": "Subscribers can download"}]}},

 {"id": "05", "chapter": "Reports: Scripts 01 and 02", "bar": "Reports", "narration":
  "Script zero one inventories every BIRT report: description, application, standard or custom, executions in the last twelve months, last run, schedules, and the security groups that can run it. "
  "It also flags reports whose SQL uses Oracle-only syntax. The expected outcome is a report register, already sorted into migrate, review and retirement candidates. "
  "Script zero two does the same for Cognos. Cognos definitions live outside Maximo, in the content store and the audit database, so request access to both on day one.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "cards", "heading": "Script 01: BIRT register", "end": "Script zero two", "items": [
       {"t": "Usage and security", "b": "Runs, last run, schedules, groups", "s": "blue", "at": "executions in the last twelve months"},
       {"t": "Oracle SQL flag", "b": "DB2 rewrite candidates", "s": "amber", "at": "Oracle-only syntax"},
       {"t": "Disposition", "b": "Migrate, review, retire", "s": "green", "at": "report register"}]},
     {"kind": "cards", "heading": "Script 02: Cognos", "start": "Script zero two", "items": [
       {"t": "Outside Maximo", "b": "Content store and audit database", "s": "amber", "at": "content store"},
       {"t": "Access on day one", "b": "Request both early", "s": "red", "at": "request access to both"}]}]}},

 {"id": "06", "chapter": "Data Dictionary and Relationships", "bar": "Data dictionary", "narration":
  "Script zero three snapshots the whole data dictionary and classifies every object and attribute as standard, add-on or custom. "
  "It uses the user-defined flags, the industry solution prefixes and, best of all, a comparison with a clean installation of the same fix pack. "
  "Script zero four lists every logical relationship and scans every place Maximo stores SQL text, flagging Oracle-only functions such as NVL, DECODE and ROWNUM. "
  "The outcome is a data dictionary with an origin for every field, and a rewrite list for DB2.",
  "visual": {"kind": "cards", "heading": "Scripts 03 and 04", "cols": 2, "items": [
     {"t": "Standard, add-on or custom", "b": "For every object and attribute", "s": "blue", "at": "standard, add-on or custom"},
     {"t": "Baseline comparison", "b": "Clean install, same fix pack", "s": "green", "at": "clean installation"},
     {"t": "Stored SQL scan", "b": "Relationships, conditions, queries", "s": "amber", "at": "scans every place"},
     {"t": "DB2 rewrite list", "b": "NVL, DECODE, ROWNUM and more", "s": "red", "at": "rewrite list for DB2"}]}},

 {"id": "07", "chapter": "Database Objects and Code", "bar": "Objects and code", "narration":
  "Script zero five reconciles what physically exists in Oracle with what Maximo knows about. "
  "Any index, view, synonym or database link that Maximo does not know will not be recreated on DB2, and function-based or Oracle Text indexes need a redesign. "
  "Script zero six inventories PL/SQL packages, procedures, triggers, sequences and scheduled jobs, and scores each one for conversion complexity. "
  "If some code has already been converted, by hand or with AI, it goes into a tracker with a reviewer, test evidence and a result comparison against Oracle.",
  "visual": {"kind": "flow", "heading": "Scripts 05 and 06", "nodes": [
     {"t": "Physical versus logical", "b": "Oracle objects vs Maximo metadata", "at": "reconciles what physically exists"},
     {"t": "Redesign list", "b": "Function-based and Text indexes", "s": "amber", "at": "need a redesign"},
     {"t": "Code inventory", "b": "Packages, triggers, sequences, jobs", "s": "blue", "at": "inventories PL/SQL packages"},
     {"t": "Conversion tracker", "b": "Reviewer, tests, result comparison", "s": "green", "at": "goes into a tracker"}]}},

 {"id": "08", "chapter": "Volumes and Customisations", "bar": "Volumes and customisations", "narration":
  "Script zero seven measures volumes: the largest tables with their indexes and large objects, growth by year, attachments, and the audit and log tables worth archiving first. "
  "Script zero eight inventories the customisations that decide compatibility: Java classes, automation scripts, workflows, escalations, cron tasks, integrations, properties and security. "
  "It ends with a one-page scorecard, and each item gets a first-pass category: portable, review, rework, or retire.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "cards", "heading": "Script 07: volumes", "end": "Script zero eight", "items": [
       {"t": "Largest tables", "b": "Tables, indexes, large objects", "s": "blue", "at": "the largest tables"},
       {"t": "Growth by year", "b": "Sizing and migration window", "at": "growth by year"},
       {"t": "Archive first", "b": "Audit and log tables", "s": "green", "at": "worth archiving first"}]},
     {"kind": "cards", "heading": "Script 08: customisations", "start": "Script zero eight", "cols": 4, "items": [
       {"t": "Portable", "b": "Retest", "s": "green", "at": "portable"},
       {"t": "Review", "b": "Check syntax and behaviour", "s": "blue", "at": "review"},
       {"t": "Rework", "b": "Rebuild or redesign", "s": "amber", "at": "rework"},
       {"t": "Retire", "b": "Remove before migration", "s": "red", "at": "or retire"}]}]}},

 {"id": "09", "chapter": "Classification and Disposition", "bar": "Disposition", "narration":
  "Every item then goes through the same decision tree. Has it been used in the last twelve months? If not, and no owner objects, retire it. "
  "Does it match the standard baseline? Then it moves with the platform and only needs a regression test. "
  "If it is custom, does it contain Oracle-only SQL, custom Java, PL/SQL, files or messaging? If yes, it is rework. If not, it is review. "
  "Retiring before you migrate is the biggest saving available.",
  "visual": {"kind": "flow", "heading": "Disposition decision tree", "nodes": [
     {"t": "Used in twelve months?", "b": "No owner objects: retire", "s": "red", "at": "Has it been used"},
     {"t": "Matches baseline?", "b": "Portable: regression test", "s": "green", "at": "match the standard baseline"},
     {"t": "Oracle SQL, Java, PL/SQL?", "b": "Yes: rework. No: review", "s": "amber", "at": "If yes, it is rework"},
     {"t": "Retire first", "b": "Biggest saving", "s": "navy", "at": "biggest saving"}]}},

 {"id": "10", "chapter": "Oracle to DB2 Watch-List", "bar": "Watch-list", "narration":
  "Keep a short watch-list for the database move. COALESCE instead of NVL, CASE instead of DECODE, FETCH FIRST instead of ROWNUM, and ANSI joins instead of the Oracle outer join marker. "
  "Recursive queries replace CONNECT BY. Sequences must restart above the migrated values. "
  "And agree a data rule for empty strings early, because those differences return results without any error.",
  "visual": {"kind": "window", "title": "Synthetic examples: Oracle to DB2", "rows": [
     {"t": "NVL  →  COALESCE", "b": "Portable null handling", "at": "COALESCE instead of NVL"},
     {"t": "DECODE  →  CASE", "b": "Standard conditional logic", "at": "CASE instead of DECODE"},
     {"t": "ROWNUM  →  FETCH FIRST", "b": "Row limiting", "at": "FETCH FIRST instead of ROWNUM"},
     {"t": "CONNECT BY  →  recursive query", "b": "Hierarchies", "at": "Recursive queries replace"}],
   "side": [{"t": "Empty strings", "b": "Agree a data rule early", "s": "red", "at": "agree a data rule"}],
   "note": "Mock-up, synthetic example"}},

 {"id": "11", "chapter": "Lessons From Public Sources", "bar": "Lessons", "narration":
  "Public sources repeat the same lessons. Community reports describe a converted database that upgraded cleanly but then failed on encryption settings, so test sign-in and encrypted properties early. "
  "Reports run through integrations may not appear in the usage log, so confirm with owners before retiring them. "
  "Missing text indexes have stopped upgrade runs. And published case studies, from utilities to public-sector estates, all started with an assessment that classified every customisation before the upgrade.",
  "visual": {"kind": "cards", "heading": "Lessons from public sources", "cols": 2, "items": [
     {"t": "Encryption settings", "b": "Test sign-in and encrypted properties early", "s": "red", "at": "failed on encryption settings"},
     {"t": "Usage log gaps", "b": "Confirm with owners before retiring", "s": "amber", "at": "may not appear in the usage log"},
     {"t": "Text indexes", "b": "Inventory them before the run", "s": "amber", "at": "Missing text indexes"},
     {"t": "Assessment first", "b": "Every published case started here", "s": "green", "at": "started with an assessment"}]}},

 {"id": "12", "chapter": "Using AI Safely", "bar": "AI, safely", "narration":
  "AI can shorten this work considerably. Use it to summarise each package and script for the workshops, to produce a first-pass conversion of Oracle SQL, and to find duplicate reports. "
  "But treat every output as a draft. Keep production data and credentials out of public tools, review every conversion for NULL and empty-string behaviour, and prove it by comparing results on the same restored data.",
  "visual": {"kind": "cards", "heading": "AI as a draft, proved by evidence", "cols": 3, "items": [
     {"t": "Summarise", "b": "Packages and scripts for workshops", "s": "blue", "at": "summarise each package"},
     {"t": "First-pass conversion", "b": "Oracle SQL to DB2 or ANSI", "s": "blue", "at": "first-pass conversion"},
     {"t": "Find duplicates", "b": "Reports and scripts", "at": "find duplicate reports"},
     {"t": "No production data", "b": "Out of public tools", "s": "red", "at": "Keep production data"},
     {"t": "Human review", "b": "NULL and empty strings", "s": "amber", "at": "review every conversion"},
     {"t": "Prove it", "b": "Same restored data", "s": "green", "at": "prove it by comparing"}]}},

 {"id": "13", "chapter": "Plan of Action", "bar": "Plan", "narration":
  "The plan runs in five phases. Mobilise in week one, with read-only access and the Cognos databases. Automated discovery in weeks one and two. "
  "Analysis and classification in weeks two and three. Disposition workshops with owners in weeks three and four. "
  "Then the migration design and roadmap in weeks four and five, with an estimate built on evidence rather than recollection.",
  "visual": {"kind": "flow", "heading": "Five phases, about five weeks", "nodes": [
     {"t": "Mobilise", "b": "Week 1: access", "at": "Mobilise in week one"},
     {"t": "Discovery", "b": "Weeks 1-2: scripts", "s": "blue", "at": "Automated discovery"},
     {"t": "Analysis", "b": "Weeks 2-3: classify", "at": "Analysis and classification"},
     {"t": "Workshops", "b": "Weeks 3-4: decide", "s": "amber", "at": "Disposition workshops"},
     {"t": "Design", "b": "Weeks 4-5: roadmap", "s": "green", "at": "migration design and roadmap"}]}},

 {"id": "14", "chapter": "Checklist", "narration":
  "Here is a short checklist. Pre-flight run, with no missing columns and no pending configuration changes. All scripts run on a restored copy. "
  "Cognos content store and audit data collected. Every item classified against a baseline. "
  "Every item given a disposition and an owner. Converted code tracked with test evidence. And the design signed off before execution starts.",
  "visual": {"kind": "check", "heading": "Checklist", "items": [
     {"t": "Pre-flight clean", "at": "Pre-flight run"},
     {"t": "All scripts on a restored copy", "at": "All scripts run"},
     {"t": "Cognos content and audit collected", "at": "Cognos content store"},
     {"t": "Classified against a baseline", "at": "classified against a baseline"},
     {"t": "Disposition and owner for every item", "at": "disposition and an owner"},
     {"t": "Converted code with test evidence", "at": "Converted code tracked"},
     {"t": "Design signed off", "at": "design signed off"}]}},

 end_sec("15", 9,
  "Read the full guide, with the diagrams and sample outputs, at www.scaitechs.com, in Guides. Subscribers can download the complete discovery pack there. "
  "Related guides cover the same journey from SQL Server, and staying on Oracle. Subscribe to follow the series. Thanks for watching.",
  title="Pre-Migration Discovery"),
]
for _k, _s in enumerate(EP["sections"]):
    _s["id"] = f"{_k:02d}"
add_disclaimer(EP)
