# BIRT Reporting in Maximo Application Suite 9.2, Episode 1: Hands-On BIRT Migration.
# Source of truth: scaitechs.com article "Hands-On BIRT Migration from Maximo 7.6 to Maximo Application Suite 9.2" (v1.0, 14 December 2026).
# Narration = captions. Every "With AI" idea and its guardrail from the article is kept.
from series_cafm_extra import ep_meta, title_sec, end_sec
from series_birt import cards

EP = ep_meta("BIRT", 1, "Article 'Hands-On BIRT Migration from Maximo 7.6 to Maximo Application Suite 9.2' (scaitechs.com, Insights)", version="1.0")
EP["date"] = "14 December 2026"
EP["summary"] = ("A practical walk-through of moving Eclipse BIRT reports from IBM Maximo Asset Management 7.6 to IBM Maximo Application Suite 9.2 Manage: "
                 "usage inventory and triage, designer and library set-up, import, images and attachments, security and where-clauses, "
                 "report processing, regression testing and cut-over, with where AI tools help and the guardrails that keep people in charge.")
EP["article_url"] = "https://www.scaitechs.com/insights-birt-migration-maximo-76-to-mas-92"
EP["tags"] = "#Maximo #MaximoApplicationSuite #BIRT #IBMMaximo #Reporting #AI"
EP["sections"] = [
 title_sec("BIRT", 1),

 {"id": "01", "chapter": "Why a Hands-On Guide", "bar": "Why this guide", "narration":
  "You have a Maximo 7.6 system with years of reports in it, some written in-house and some changed by people who have since left. "
  "The upgrade plan says migrate reports, but nobody can tell you how many are still used, which ones depend on custom SQL, or who would notice if one quietly broke. "
  "This episode covers the practical steps for moving Eclipse BIRT reports from IBM Maximo Asset Management 7.6 into Maximo Application Suite 9.2 Manage. "
  "For each step, we show where AI tools help. The guardrail is the same every time: a person reviews the output, client data stays out of public models, and every AI claim is checked against real results.",
  "visual": cards("The Workbench Route", [
     ("Inventory and triage", "Usage, owners, three buckets", "how many are still used", "blue"),
     ("Designer, import and security", "Matching versions, libraries first, where-clauses", "the practical steps"),
     ("Processing, testing, cut-over", "Report bundle, evidence, rollback", "For each step", "navy"),
     ("AI guardrail", "People review · client data out of public models · checked against real results", "The guardrail is the same every time", "green")], cols=2)},

 {"id": "02", "chapter": "Start With an Honest Inventory", "bar": "Inventory", "narration":
  "Start by pulling the usage history. Maximo records report runs in the report usage log table, REPORTUSAGELOG, which Report Administration also reads. "
  "IBM's report performance guide says it stores runtime and, from Maximo 7.6 onwards, a status and message for each run. "
  "Query it for run counts, last run dates, distinct users and average runtime per report, over at least twelve months. "
  "Know the blind spots. An IBM Community discussion reports that runs started through the REST interface did not appear in the log, so never run may not mean never used. Check integration configurations and ask the integration owners before you retire anything. "
  "And because usage data shows what runs, not who would miss it, give every report a named business owner.",
  "visual": cards("An Honest Inventory", [
     ("REPORTUSAGELOG", "Run counts · last run · distinct users · average runtime, twelve months or more", "Start by pulling the usage history", "blue"),
     ("Blind spot: REST runs", "May not appear in the log; ask the integration owners", "Know the blind spots", "amber"),
     ("A named business owner", "For every report", "give every report a named business owner", "green")])},

 {"id": "03", "chapter": "Triage Into Three Buckets", "bar": "Triage", "narration":
  "Then put every report into one of three groups. "
  "Retire: no runs in the review window, no owner, or a duplicate of another report. "
  "Rebuild: still needed, but the design is fragile, relies on deprecated scripting, or would be better as a standard report, a saved query or a dashboard. "
  "Migrate: still needed and technically sound, so it moves with minimal change. "
  "With AI: an assistant can parse a folder of rptdesign files, which Eclipse BIRT stores as XML, and list each report's data sets, tables, parameters, libraries and embedded scripts. That gives you a technical profile next to the usage data in minutes. "
  "Guardrail: run the model on approved infrastructure, strip connection details and any embedded data first, and spot-check the extract against a sample of designs opened in the designer.",
  "visual": {"kind": "flow", "heading": "Triage Into Three Buckets", "nodes": [
     {"t": "Retire", "b": "No runs · no owner · duplicate", "s": "red", "at": "Retire: no runs"},
     {"t": "Rebuild", "b": "Fragile, deprecated scripting, or better as a standard report, saved query or dashboard", "s": "amber", "at": "Rebuild: still needed"},
     {"t": "Migrate", "b": "Needed and sound: minimal change", "s": "green", "at": "Migrate: still needed"}],
   "band": {"t": "With AI: profile the rptdesign XML", "b": "Approved infrastructure · strip connection details and data · spot-check in the designer", "at": "With AI"}}},

 {"id": "04", "chapter": "Read the Legacy Designs", "bar": "Legacy designs", "narration":
  "Before you move a report, open it and note the risks. Look for hard-coded server names or file paths, direct SQL against database-specific functions, and custom Java classes on the classpath. Look too for scripted data sets that use Maximo report scripting, and images on a local or network drive. "
  "Any of these can work on a Maximo 7.6 server and fail inside a Maximo Application Suite pod. "
  "Write a one-paragraph description of each report: purpose, tables, parameters and output. It becomes your test specification. "
  "With AI: a model is good at turning a long XML design into a plain-English summary, and at flagging likely portability problems such as absolute paths or vendor-specific SQL. "
  "Guardrail: treat the summary as a draft. The report owner confirms the business meaning, and a developer confirms every technical flag in the designer.",
  "visual": cards("Fragile Patterns to Find", [
     ("Hard-coded paths and servers", "Absent inside a Maximo Application Suite pod", "hard-coded server names", "amber"),
     ("Database-specific SQL and custom Java", "Functions, classes on the classpath", "direct SQL against database-specific functions", "amber"),
     ("One-paragraph description", "Purpose · tables · parameters · output", "Write a one-paragraph description", "blue"),
     ("With AI: plain-English summary", "A draft: owner and developer confirm", "With AI", "green")], cols=2)},

 {"id": "05", "chapter": "Matching Designer and Shared Libraries", "bar": "Designer set-up", "narration":
  "Match the designer to the runtime. IBM's Java guidance for Maximo Application Suite 9.2 says BIRT in Manage is now version 4.21, expects no functional impact, and recommends testing existing reports. "
  "Check the IBM documentation for your exact Manage release, because designs saved in a newer designer than the runtime can cause problems. "
  "Build one reference workstation against a non-production Manage database, and replicate it for every developer. "
  "Point the designer's resource folder at the shared report libraries taken from the target Manage release, not from Maximo 7.6. Keep everything in source control: that is your rollback point. "
  "With AI: an assistant can write a set-up checklist from your workstation notes, or compare two developers' configuration exports. Guardrail: someone tests the checklist on a clean workstation, and credentials never go into the prompt.",
  "visual": cards("One Reference Workstation", [
     ("BIRT 4.21", "Manage in Maximo Application Suite 9.2; confirm for your exact release", "Match the designer to the runtime", "blue"),
     ("Libraries from the target release", "Shared data source, styles, common elements", "Point the designer's resource folder", "navy"),
     ("Source control", "Designs · libraries · resources: your rollback point", "source control", "green"),
     ("With AI: set-up checklist", "Tested on a clean workstation · no credentials in prompts", "With AI", "amber")], cols=2)},

 {"id": "06", "chapter": "Export, Clean and Import", "bar": "Import", "narration":
  "Get a clean source of truth: designs exist both as files and as database records, so if the two have drifted, decide which is authoritative. "
  "Import libraries before reports, as IBM's documentation says, using Import Report in Report Administration, with an optional resource file for images. "
  "For bulk loads, public guidance on using the legacy command-line import tool against Maximo Application Suite 9.2 Manage is limited, so confirm the supported bulk method with IBM. "
  "The customisation archive delivers code such as Java classes. We found no public IBM confirmation that report designs placed in it are registered automatically, so register designs through Report Administration or an IBM-confirmed method. "
  "With AI: a script written with AI help can check each design before import: libraries exist, no absolute paths, parameter names match. Guardrail: review it like any code, and run it on copies only.",
  "visual": {"kind": "flow", "heading": "Export, Clean and Import", "nodes": [
     {"t": "One source of truth", "b": "Files or database records", "s": "blue", "at": "Get a clean source of truth"},
     {"t": "Libraries first", "b": "Then report designs and resources", "at": "Import libraries before reports"},
     {"t": "Confirm bulk method", "b": "Check with IBM before hundreds of reports", "s": "amber", "at": "For bulk loads"},
     {"t": "Register designs", "b": "Archive carries code; Report Administration registers designs", "s": "navy", "at": "The customisation archive delivers code"}],
   "band": {"t": "With AI: pre-import validation script", "b": "Libraries exist · no absolute paths · parameter names match · reviewed, run on copies", "at": "With AI"}}},

 {"id": "07", "chapter": "Images, Resources and Attachments", "bar": "Resources", "narration":
  "Logos and diagrams referenced from a local path on a Maximo 7.6 server will not exist inside a pod, so import them with the design as report resources. "
  "IBM notes that the Libra Bar Code 128 font is pre-installed on the Manage Liberty server. Any other special font is something to test, not assume. "
  "Attached documents in Manage live on persistent storage, so old attachment paths will change. IBM's Java guidance for Maximo Application Suite 9.2 recommends testing printing with and without attachments, different file formats and duplex printing. "
  "With AI: a model can search designs for every image reference and attachment data set, and produce a checklist per report. Guardrail: confirm each item by running the report in the target environment, not by reading the list.",
  "visual": cards("Images, Fonts and Attachments", [
     ("Images as report resources", "Imported with the design, not on a file system", "import them with the design as report resources", "blue"),
     ("Fonts", "Libra Bar Code 128 pre-installed; test any other", "Libra Bar Code 128"),
     ("Attachments and printing", "New storage paths · with and without attachments · duplex", "Attached documents in Manage", "amber"),
     ("With AI: per-report checklist", "Confirmed by running the report in the target", "With AI", "green")], cols=2)},

 {"id": "08", "chapter": "Security, Where-Clauses and Parameters", "bar": "Security", "narration":
  "Report Administration controls which security groups can run each report and where it appears. Do not assume group names or memberships match after migration, especially if group synchronisation has changed. Map the assignments and review them with each owner. "
  "Respect the where-clause contract. Maximo passes the where-clause for the user's current application query to the report, so users only see records their query and site security allow. Check every migrated report still uses it, and use the Maximo report scripting helper to turn unbound parameters into safe SQL. "
  "And compare record limit settings between the old system and the target workspace. "
  "With AI: an assistant can generate a parameter matrix for each report: empty values, single values, lists, operators, date ranges and boundaries. Guardrail: a person trims it to realistic cases, and test data is masked or synthetic, never production pasted into a public tool.",
  "visual": cards("Keep Security Intact", [
     ("Report and application security", "Map groups and review with owners", "Report Administration controls", "blue"),
     ("The where-clause contract", "Passed by Maximo; safe SQL for unbound parameters", "Respect the where-clause contract", "navy"),
     ("Record limits", "Compare how group limits combine", "Compare record limit settings", "amber"),
     ("With AI: parameter matrix", "Trimmed by a person · masked or synthetic data", "With AI", "green")], cols=2)},

 {"id": "09", "chapter": "Report Processing", "bar": "Report bundle", "narration":
  "Give reports their own processing capacity. IBM's Maximo 7.6 guide recommended a separate BIRT Report Only Server so long reports do not slow user sessions, and Manage follows the same idea with server bundles. "
  "IBM's automation role for BIRT report configuration adds a report bundle, routes the report viewer to it, and sets the queue manager so that only the report bundle runs the report queue. "
  "Size the queue deliberately. The same guide gives a default of five concurrent report jobs per server, and about two per CPU on a dedicated report server. Translate that into CPU and memory limits for the report bundle pods, and test under load. Scheduled reports, run by the REPORTSCHEDULE cron task, belong where the queue manager is enabled, ideally off-peak. "
  "With AI: a model can analyse exported usage log data to suggest schedule windows and spot reports whose runtime has grown. Guardrail: export only aggregate, non-identifying fields, and confirm any change with a controlled load test.",
  "visual": {"kind": "flow", "heading": "Report Bundle Routing", "nodes": [
     {"t": "User sessions", "b": "Interactive bundle stays responsive", "at": "so long reports do not slow user sessions"},
     {"t": "Report viewer route", "b": "Points to the report bundle", "s": "blue", "at": "routes the report viewer"},
     {"t": "Report bundle", "b": "Queue manager on · concurrent runs sized to CPU and memory", "s": "navy", "at": "Size the queue deliberately"},
     {"t": "Scheduled reports", "b": "REPORTSCHEDULE where the queue runs, off-peak", "s": "green", "at": "Scheduled reports, run by"}],
   "band": {"t": "With AI: schedule windows and runtime growth", "b": "Aggregate, non-identifying fields only · confirmed by a load test", "at": "With AI"}}},

 {"id": "10", "chapter": "Regression Test Every Report", "bar": "Regression tests", "narration":
  "Define four pass criteria for every migrated report. Row counts match between Maximo 7.6 and Maximo Application Suite for the same parameters and data. Totals, subtotals and calculated fields match to the agreed precision. Every case in the parameter matrix runs without error and returns the expected rows. And a side-by-side comparison of the PDF output shows no unexpected layout, paging, font or image differences. "
  "Freeze the data: upgrade a copy of the old database into the test environment, and run both systems against matching snapshots. "
  "Then automate the comparison of text, numbers and page images, and flag every difference for a person to accept or reject. "
  "With AI: AI can generate the test cases, write the diff scripts and summarise hundreds of differences into a few patterns. Guardrail: AI does not decide pass or fail. The report owner signs off each report against real outputs, and outputs with personal or operational data stay on approved systems.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "check", "heading": "Pass Criteria per Report", "items": [
       {"t": "Row counts match for the same parameters and data", "at": "Row counts match"},
       {"t": "Totals and calculated fields match to agreed precision", "at": "Totals, subtotals and calculated fields"},
       {"t": "Every parameter case runs and returns the expected rows", "at": "Every case in the parameter matrix"},
       {"t": "PDF side by side: no unexpected layout, paging, font or image change", "at": "side-by-side comparison of the PDF"}],
      "end": "Freeze the data"},
     cards("Prove It With Evidence", [
       ("Freeze the data", "Matching snapshots in both systems", "Freeze the data", "blue"),
       ("Automate the comparison", "Text, numbers and page images; a person accepts or rejects", "automate the comparison"),
       ("With AI: tests and diff summaries", "AI never decides pass or fail; the owner signs off", "With AI", "green")], start="Freeze the data")]}},

 {"id": "11", "chapter": "Cut-Over and Rollback", "bar": "Cut-over", "narration":
  "Run at least one full rehearsal of every step, and time each one. "
  "Then the cut-over sequence. Freeze report changes in Maximo 7.6 and tag the final versions in source control. Deploy libraries, designs and resources to production Manage using the rehearsed method. Apply security and scheduling, and confirm the queue manager is enabled only where intended. Smoke test the most-used reports and the critical scheduled ones. Re-create scheduled reports, checking recipients and frequencies with their owners. "
  "Keep rollback simple: re-import the previous tagged design for one broken report, and keep Maximo 7.6 read-only for an agreed window if the failure is wider. "
  "With AI: an assistant can turn rehearsal notes into a runbook and a post-cut-over checklist. Guardrail: the people who will run it walk it through, and it is corrected from rehearsal timings, not the model's estimates.",
  "visual": {"kind": "flow", "heading": "Cut-Over Sequence", "nodes": [
     {"t": "1 Freeze and tag", "b": "Final versions in source control", "s": "blue", "at": "Freeze report changes"},
     {"t": "2 Deploy", "b": "Libraries, designs, resources", "at": "Deploy libraries, designs and resources"},
     {"t": "3 Security and queue", "b": "Queue manager only where intended", "at": "Apply security and scheduling"},
     {"t": "4 Smoke test", "b": "Most-used and critical scheduled reports", "at": "Smoke test the most-used reports"},
     {"t": "5 Re-create schedules", "b": "Recipients and frequencies with owners", "s": "green", "at": "Re-create scheduled reports"}],
   "band": {"t": "Rollback and runbook", "b": "Re-import tagged design · Maximo 7.6 read-only window · AI runbook walked through by its users", "at": "Keep rollback simple"}}},

 {"id": "12", "chapter": "Bringing It Together", "bar": "Summary", "narration":
  "A BIRT migration goes well when it is treated as a small engineering project. Measure what is really used, retire what is not, match the designer to the Manage runtime, and import in the right order. Keep security and where-clauses intact, give reports their own processing capacity, and prove every report with evidence before cut-over. "
  "AI makes the slow parts faster: reading XML, writing test cases, diffing outputs and documenting reports nobody understood. It does not replace the report owner's sign-off. Keep people in charge, keep client data out of public models, and keep every design under version control, so you can always explain what changed and, if needed, put it back.",
  "visual": cards("A Small Engineering Project", [
     ("Measure and triage", "Retire what is not used", "Measure what is really used", "blue"),
     ("Match, import, secure", "Designer, libraries first, where-clauses", "match the designer"),
     ("Process and prove", "Report bundle, evidence before cut-over", "prove every report with evidence", "navy"),
     ("People in charge", "AI speeds the slow parts; owners sign off", "Keep people in charge", "green")], cols=2)},

 end_sec("BIRT", 1),
]
