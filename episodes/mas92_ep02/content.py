# Episode 2 content: Migrating BIRT and Cognos Reports to Maximo Application Suite 9.2.
# Source of truth: Guide02_BIRT_Maximo76_to_MAS92_v1.2 (scaitechs.com, Guides).
# Narration = captions. Items the guide marks "to be verified" are left out or phrased as "confirm with IBM".
from series_mas92_extra import add_disclaimer, ep_meta, title_sec, end_sec, fits_visual

EP = ep_meta(2, "Guide 02 'Migrating BIRT and Cognos Reports to Maximo Application Suite 9.2' v1.2 (scaitechs.com, Guides)", version="1.2", narration="1.1")
EP["sections"] = [
 title_sec(2),

 {"id": "01", "chapter": "Hook", "narration":
  "Most Maximo 7.6 estates carry hundreds of custom reports. Some run every day and drive statutory returns. Many have not been run for a year or more. "
  "The move to Maximo Application Suite 9.2 changes the reporting engine, the Java version and the runtime, and sometimes the database as well. "
  "Reporting is often treated as an afterthought. This episode shows how to treat it as a workstream of its own.",
  "visual": {"kind": "cards", "heading": "A report estate is a migration of its own", "items": [
     {"t": "Critical reports", "b": "Daily runs, statutory returns", "s": "navy", "at": "Some run every day"},
     {"t": "Dormant reports", "b": "Not run for a year or more", "s": "amber", "at": "Many have not been run"},
     {"t": "Everything around them changes", "b": "Engine, Java, runtime, perhaps the database", "s": "blue", "at": "changes the reporting engine"}]}},

 {"id": "02", "chapter": "Where This Episode Fits", "bar": "Where it fits", "narration":
  "Here is where this episode fits. On the left is on-premises Maximo 7.6, with its BIRT and Cognos Analytics reports. "
  "In the middle is the migration path, where reports are triaged, migrated and tested. On the right is Maximo Application Suite 9.2, where reports run in containers. "
  "This episode covers the reports: what stays, what changes, and how to move them with evidence.",
  "visual": fits_visual(1, "This episode: reports", "BIRT and Cognos Analytics · inventory · triage · remediation · output comparison · sign-off",
                        "On the left is on-premises Maximo 7.6", "In the middle is the migration path", "On the right is Maximo Application Suite 9.2", "This episode covers the reports")},

 {"id": "03", "chapter": "What Stays and What Changes", "bar": "What stays, what changes", "narration":
  "Good news first. BIRT is still the native reporting engine in Maximo Manage 9.2. "
  "Reports are still registered in Report Administration and stored in the database, and libraries are still imported before the designs that use them. "
  "Designs are still XML files, and well-built reports on SQL data sets usually survive unchanged. "
  "Now the changes. Maximo 7.6 reports were built with the BIRT 4.3.1 designer, and IBM states that BIRT moves to version 4.21 with the Java 25 move in 9.2. "
  "Reports run in containerised server bundles on Red Hat OpenShift, not on a server you can log into. "
  "Pod file systems do not persist, so anything written to local disk is lost. "
  "And Cognos Analytics 12 is integrated as a standalone installation, under your own licence.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "cards", "heading": "What stays the same", "end": "Now the changes", "items": [
       {"t": "BIRT is native", "b": "Still the reporting engine in Manage 9.2", "s": "green", "at": "BIRT is still the native"},
       {"t": "Report Administration", "b": "Metadata in the database; libraries before designs", "s": "green", "at": "Reports are still registered"},
       {"t": "XML designs", "b": "SQL data set reports usually survive", "s": "green", "at": "Designs are still XML files"}]},
     {"kind": "cards", "heading": "What changes", "start": "Now the changes", "items": [
       {"t": "BIRT 4.3.1 to 4.21", "b": "With the Java 25 move in 9.2, per IBM", "s": "amber", "at": "BIRT 4.3.1 designer"},
       {"t": "Server bundles", "b": "Containers on Red Hat OpenShift", "s": "blue", "at": "Reports run in containerised"},
       {"t": "No local disk", "b": "Pod file systems do not persist", "s": "red", "at": "Pod file systems do not persist"},
       {"t": "Cognos Analytics 12", "b": "Stand-alone, under your own licence", "s": "amber", "at": "Cognos Analytics 12 is integrated"}]}]}},

 {"id": "04", "chapter": "Inventory and Triage", "narration":
  "Start with the inventory. On day one, export every report design, library and resource to source control, before anyone opens them in a newer designer. "
  "Turn on report usage logging now, if it is off. Even three months of data improves the triage. "
  "Then put every report in one of five buckets. "
  "Retire: not run in twelve months, with no schedule and no owner who objects. "
  "Replace with standard: a lightly changed copy of an IBM report. "
  "Lift and shift: SQL data sets only, no scripts and no external resources. "
  "Remediate: scripted data sets, Oracle-specific SQL on a database move, images by path, or embedded Java. "
  "Rebuild or move: business-critical reports that are undocumented, or better served by another tool. "
  "Agree the retirement rule with the business before you show them the list. Retiring unused reports is the biggest saving available.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "cards", "heading": "Inventory first", "end": "Then put every report", "cols": 2, "items": [
       {"t": "Export everything on day one", "b": "Designs, libraries, resources into source control", "s": "navy", "at": "export every report design"},
       {"t": "Usage logging on", "b": "Even three months of data helps", "at": "Turn on report usage logging"}]},
     {"kind": "cards", "heading": "Five triage buckets", "start": "Then put every report", "cols": 5, "items": [
       {"t": "Retire", "b": "Not run in twelve months, no owner objects", "s": "green", "at": "Retire: not run"},
       {"t": "Replace with standard", "b": "Use the current IBM report", "at": "Replace with standard"},
       {"t": "Lift and shift", "b": "SQL data sets only", "at": "Lift and shift"},
       {"t": "Remediate", "b": "Scripts, Oracle SQL, images by path, Java", "s": "amber", "at": "Remediate: scripted"},
       {"t": "Rebuild or move", "b": "Undocumented or better elsewhere", "s": "red", "at": "Rebuild or move"}]}]}},

 {"id": "05", "chapter": "Rating Impact and Effort", "bar": "Impact and effort", "narration":
  "To size the work, rate each report on three axes, each scored from one to three. "
  "Complexity: from a single SQL data set to scripted data sets and Java calls. "
  "Usage and criticality: from a few runs a year to statutory, customer-facing or scheduled. "
  "Dependencies: from none to external files, custom Java or database-specific SQL. "
  "Multiply the three. The product gives a T-shirt size. A score of one or two is extra small, about a quarter of a day. "
  "A score of twenty-seven is extra large, five to ten days, and a candidate for a rebuild. "
  "Treat these bands as a starting point, and recalibrate them after the first ten reports.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "flow", "heading": "Three axes, multiplied", "end": "Multiply the three", "nodes": [
       {"t": "Complexity", "b": "1 to 3: single SQL data set ... scripts and Java", "at": "Complexity: from"},
       {"t": "Usage and criticality", "b": "1 to 3: rare internal use ... statutory or scheduled", "at": "Usage and criticality"},
       {"t": "Dependencies", "b": "1 to 3: none ... files, Java, database-specific SQL", "at": "Dependencies: from none"}]},
     {"kind": "cards", "heading": "From score to T-shirt size", "start": "Multiply the three", "cols": 3, "items": [
       {"t": "XS: score 1 to 2", "b": "About 0.25 day", "s": "green", "at": "A score of one or two"},
       {"t": "XL: score 27", "b": "5 to 10 days; consider a rebuild", "s": "red", "at": "A score of twenty-seven"},
       {"t": "Recalibrate", "b": "After the first ten reports", "s": "navy", "at": "recalibrate them"}]}]}},

 {"id": "06", "chapter": "SQL Dialect: Oracle to DB2", "bar": "SQL dialect", "narration":
  "If the database moves from Oracle to DB2, the SQL inside reports moves too. "
  "The common rewrites are well known: COALESCE instead of NVL, CASE instead of DECODE, ANSI joins instead of the Oracle outer join marker, and FETCH FIRST instead of ROWNUM. "
  "The dangerous differences are the silent ones. Empty strings, NULL handling in concatenation and outer joins can return different results without any error. "
  "So prefer ANSI SQL everywhere: it runs on both databases and keeps options open. "
  "Format dates and numbers in BIRT, not in SQL. "
  "And on DB2, long analytical queries can hold locks that Oracle readers never take. "
  "Use uncommitted read where dirty reads are acceptable for reporting, or a read-only reporting copy.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "window", "title": "Synthetic report query: Oracle to DB2", "end": "So prefer ANSI SQL", "rows": [
       {"t": "NVL  →  COALESCE", "b": "Portable null handling", "at": "COALESCE instead of NVL"},
       {"t": "DECODE  →  CASE", "b": "Standard conditional logic", "at": "CASE instead of DECODE"},
       {"t": "(+) outer join  →  ANSI LEFT JOIN", "b": "Explicit join syntax", "at": "ANSI joins instead"},
       {"t": "ROWNUM  →  FETCH FIRST", "b": "Row limiting", "at": "FETCH FIRST instead of ROWNUM"}],
      "side": [
       {"t": "Silent differences", "b": "Empty strings, NULL concatenation, outer joins: no error, different results", "s": "red", "at": "The dangerous differences"}],
      "note": "Mock-up, synthetic example"},
     {"kind": "cards", "heading": "Habits that keep reports portable", "start": "So prefer ANSI SQL", "items": [
       {"t": "ANSI SQL everywhere", "b": "Runs on both databases", "s": "green", "at": "So prefer ANSI SQL"},
       {"t": "Format in BIRT", "b": "Not in SQL format masks", "at": "Format dates and numbers"},
       {"t": "Mind DB2 locking", "b": "Uncommitted read, or a reporting copy", "s": "amber", "at": "long analytical queries"}]}]}},

 {"id": "06b", "chapter": "Tooling That Saves Weeks", "bar": "Tooling", "narration":
  "Tooling saves weeks on a large estate. Because report designs are XML, a short script can scan every file. "
  "It lists each data set, extracts its SQL, detects scripts and flags Oracle-specific patterns and absolute file paths. "
  "Load the result straight into the triage sheet, and sort it by Oracle patterns and script usage. That sorted list is your effort map. "
  "Open-source SQL converters can handle many Oracle constructs automatically, but use them for a first pass only. "
  "The empty-string, NULL and outer join behaviour still needs a human review, and every converted query must be proved by output comparison.",
  "visual": {"kind": "flow", "heading": "Scan, sort, convert, prove", "nodes": [
     {"t": "Scan the XML", "b": "Data sets, SQL, scripts, Oracle patterns, file paths", "at": "a short script can scan every file"},
     {"t": "Effort map", "b": "Triage sheet sorted by patterns and scripts", "s": "blue", "at": "That sorted list is your effort map"},
     {"t": "First-pass conversion", "b": "Open-source SQL converters", "at": "Open-source SQL converters"},
     {"t": "Human review and proof", "b": "Empty strings, NULLs, outer joins; output comparison", "s": "amber", "at": "still needs a human review"}]}},

 {"id": "07", "chapter": "The New Runtime", "narration":
  "The runtime brings its own changes. Use a dedicated report server bundle, so long-running reports do not slow interactive users. "
  "Check the Red Hat OpenShift route timeout for that bundle. A router timeout shorter than the Maximo report timeout ends long reports early. "
  "Replace logos and images referenced by file path with embedded images. "
  "Recompile any custom Java that reports call, because Java versions have moved on. "
  "And inventory every scheduled and emailed report. These are the reports most likely to stop without anyone noticing, so monitor the queue and email delivery during hypercare.",
  "visual": {"kind": "cards", "heading": "The new runtime", "cols": 3, "items": [
     {"t": "Dedicated report bundle", "b": "Long reports do not slow users", "s": "blue", "at": "dedicated report server bundle"},
     {"t": "Route timeout", "b": "Must exceed the report timeout", "s": "amber", "at": "route timeout"},
     {"t": "Images by path", "b": "Embed them instead", "at": "Replace logos and images"},
     {"t": "Custom Java", "b": "Recompile for the new Java", "s": "amber", "at": "Recompile any custom Java"},
     {"t": "Scheduled and emailed", "b": "Most likely to stop silently: monitor", "s": "red", "at": "inventory every scheduled"}]}},

 {"id": "08", "chapter": "Cognos Analytics", "narration":
  "Cognos Analytics is a separate decision. From Maximo Manage 9.0 you can integrate an existing standalone Cognos Analytics 12 installation, under your own licence. "
  "Confirm the entitlement and the deployment option before design. "
  "If the database also moves to DB2, every Cognos data source, package and native SQL query has to be re-pointed and retested. "
  "Suite identity brings a namespace change, and content can lose its ownership and permissions. "
  "Reassign schedules to service accounts before importing archives into the new environment. "
  "Group deployment archives by business area, so each can be migrated, tested and signed off on its own. "
  "And where a BIRT report and a Cognos report duplicate each other, keep one.",
  "visual": {"kind": "cards", "heading": "Cognos Analytics alongside the move", "cols": 3, "items": [
     {"t": "Stand-alone Cognos Analytics 12", "b": "From Manage 9.0, under your own licence", "s": "blue", "at": "From Maximo Manage 9.0"},
     {"t": "Entitlement first", "b": "Confirm before design", "s": "amber", "at": "Confirm the entitlement"},
     {"t": "Re-point to DB2", "b": "Data sources, packages, native SQL", "s": "amber", "at": "every Cognos data source"},
     {"t": "Namespace change", "b": "Ownership and permissions at risk", "s": "red", "at": "namespace change"},
     {"t": "Service accounts", "b": "Own schedules before import", "at": "Reassign schedules"},
     {"t": "Archives by business area", "b": "Migrate and sign off one at a time", "s": "green", "at": "Group deployment archives"}]}},

 {"id": "09", "chapter": "Testing and Sign-Off", "bar": "Testing", "narration":
  "Testing is where reporting projects are won or lost. Build an output comparison harness before remediation starts. "
  "Run each report on the old and new systems, and compare the outputs automatically. "
  "Always compare restored copies from the same point in time. Comparing live systems wastes days on false differences. "
  "Treat time zones as a test case, and run date-parameter reports around midnight UTC. "
  "Record sign-off per report, with evidence, in the same sheet as the triage. "
  "The harness then becomes the regression pack for every future Manage update.",
  "visual": {"kind": "flow", "heading": "Output comparison, then sign-off", "nodes": [
     {"t": "Harness first", "b": "Before remediation starts", "at": "Build an output comparison harness"},
     {"t": "Old versus new", "b": "Same report, outputs compared", "at": "Run each report on the old"},
     {"t": "Same point in time", "b": "Restored copies, not live systems", "s": "amber", "at": "Always compare restored copies"},
     {"t": "Sign-off with evidence", "b": "Per report, in the triage sheet", "s": "green", "at": "Record sign-off per report"},
     {"t": "Regression pack", "b": "For every future Manage update", "s": "navy", "at": "becomes the regression pack"}]}},

 {"id": "10", "chapter": "Top Risks", "narration":
  "The top risks follow from all this. Silent data differences after the move to DB2. Scripted data sets or custom Java that fail on the new Java and BIRT versions. "
  "Scheduled reports that stop unnoticed. Security grants lost after the identity change. "
  "Cognos content that loses ownership. And scope creep from reports that nobody uses.",
  "visual": {"kind": "cards", "heading": "Top risks", "cols": 3, "items": [
     {"t": "Silent data differences", "b": "Compare every in-scope output", "s": "red", "at": "Silent data differences"},
     {"t": "Scripts and Java fail", "b": "Scan early; convert to SQL data sets", "s": "red", "at": "Scripted data sets or custom Java"},
     {"t": "Schedules stop", "b": "Monitor during hypercare", "s": "red", "at": "Scheduled reports that stop"},
     {"t": "Grants lost", "b": "Compare report grants before and after", "s": "amber", "at": "Security grants lost"},
     {"t": "Cognos ownership", "b": "Namespace mapping plan", "s": "amber", "at": "Cognos content that loses"},
     {"t": "Scope creep", "b": "Usage-based retirement", "s": "amber", "at": "scope creep"}]}},

 {"id": "11", "chapter": "Checklist", "narration":
  "Here is a short checklist. All report designs exported to source control. Usage data available, and the retirement list agreed. "
  "Every report rated, sized and placed in a bucket. Oracle-specific SQL converted, and custom Java recompiled or removed. "
  "Cognos data sources re-pointed, and namespace ownership reassigned. Output comparison run for every in-scope report. "
  "And sign-off recorded per report, with evidence.",
  "visual": {"kind": "check", "heading": "Checklist", "items": [
     {"t": "Designs exported to source control", "at": "All report designs exported"},
     {"t": "Usage data; retirement list agreed", "at": "Usage data available"},
     {"t": "Every report rated, sized and bucketed", "at": "Every report rated"},
     {"t": "Oracle SQL converted; Java recompiled", "at": "Oracle-specific SQL converted"},
     {"t": "Cognos re-pointed; ownership reassigned", "at": "Cognos data sources re-pointed"},
     {"t": "Output comparison for every report", "at": "Output comparison run"},
     {"t": "Sign-off per report, with evidence", "at": "sign-off recorded per report"}]}},

 end_sec("12", 2,
  "Read the full guide, with sample inventory SQL, the impact model and a worked example, at www.scaitechs.com, in Guides. "
  "Next in the series, episode three: Maximo Application Suite 9.2 on OpenShift with DB2. Subscribe to follow the series. Thanks for watching.",
  title="Migrating BIRT and Cognos Reports"),
]

# sequential section ids
for _k, _s in enumerate(EP["sections"]):
    _s["id"] = f"{_k:02d}"
add_disclaimer(EP)
