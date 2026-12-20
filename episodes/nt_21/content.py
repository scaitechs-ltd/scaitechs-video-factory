# SCAITECHS Academy, Reporting and Analytics, Topic 21: Migrating BIRT Reports to Power BI and SQL Server Reporting Services.
# Source: NT21 long-video script v1.0 and article v1.0 (Drive NEW_TOPICS_Dec2026). Narration = captions.
# Presenter-free narration (house v2 pattern). Synthetic examples only. Consolidation and service-limit lines
# (SSRS 2022 last version, support to 11 January 2033, Power BI Report Server from SQL Server 2025) to confirm on Microsoft Learn.
import series
import series_cafm_extra as cx

CODE = "NT21"
TOPIC = 21
TRACK = "Reporting and Analytics"
TITLE = "Migrating BIRT Reports to Power BI and SQL Server Reporting Services"
NEXT = "Topic 22: SFG20, the UK Planned Maintenance Standard, in CAFM and EAM Systems"
NEXT_SPOKEN = "Next in the Academy, topic twenty-two: SFG20, the UK planned maintenance standard, in CAFM and EAM systems."
AREA = "3 - Data, Analytics and Reporting"
THEME = "powerbi"
SLUG = "insights-academy-nt21-birt-to-power-bi-and-ssrs"

cx.SERIES[CODE] = {"label": "SCAITECHS Academy: " + TRACK, "count": 1, "presenter": "F3", "folder": "nt"}  # female house voice
cx.TITLES[CODE] = {1: TITLE}

PRE = [
    (r"\bSQL S(?:erver|ERVER)\b", '<sub alias="sequel server">SQL SERVER</sub>'),  # v1.1: Kokoro read "SQL Server" letter by letter (Gemini review)
    (r"\bMicrosoft 365\b", '<sub alias="Microsoft three six five">Microsoft 365</sub>'),
    (r"\bREPORTUSAGELOG\b", '<sub alias="report usage log">REPORTUSAGELOG</sub>'),
    (r"\bDAX\b", '<sub alias="dax">DAX</sub>'),
    (r"\bSSRS\b", '<sub alias="S S R S">SSRS</sub>'),
    (r"\bRDL\b", '<sub alias="R D L">RDL</sub>'),
    (r"\bPBIX\b", '<sub alias="P B I X">PBIX</sub>'),
    (r"\bIIF\b", '<sub alias="I I F">IIF</sub>'),
    (r"\bF64\b", '<sub alias="F sixty-four">F64</sub>'),
    (r"\bP1\b", '<sub alias="P one">P1</sub>'),
    (r"\bPDFs\b", '<sub alias="P D Fs">PDFs</sub>'),
    (r"\bPDF\b", '<sub alias="P D F">PDF</sub>'),
    (r"\bSQL\b(?! SERVER| Server)", '<sub alias="sequel">SQL</sub>'),
]
if not getattr(series, "_ntF21_extended", False):
    series.SUBS[:0] = PRE
    series._ntF21_extended = True


def N(t, b="", at=None, s=None):
    d = {"t": t}
    if b: d["b"] = b
    if at: d["at"] = at
    if s: d["s"] = s
    return d


def cards(heading, items, cols=None, **k):
    v = {"kind": "cards", "heading": heading, "items": [N(*it) for it in items]}
    if cols: v["cols"] = cols
    v.update(k)
    return v


def ask(q, at, **k):
    return cards("A Question We Often Hear", [(q, "", at, "amber")], cols=1, **k)


EP = {"code": CODE, "n": 1, "name": f"NT{TOPIC}_v1.1", "narration": f"NT{TOPIC}_Narration_v1.1", "version": "1.1",
      "date": "20 December 2026", "title": TITLE, "series_line": f"SCAITECHS Academy, {TRACK}, Topic {TOPIC}.",
      "source": "SCAITECHS Academy new topic NT21, long-video script v1.0 and article v1.0 'Migrating BIRT Reports to Power BI and SSRS' (scaitechs.com, Insights)",
      "hold": 20.0,
      "summary": "How to move Maximo BIRT reports to Microsoft: why move and what to leave in BIRT, the four Microsoft targets and the Reporting "
                 "Services consolidation, what you lose (the where clause and session security), inventory and classification from usage, "
                 "translating data sets and expressions, reconciliation and switch-off, three synthetic scenarios and a wave checklist.",
      "article_url": "https://www.scaitechs.com/" + SLUG,
      "tags": "#BIRT #PowerBI #SSRS #IBMMaximo #ReportMigration #Reporting #AssetManagement"}

EP["sections"] = [
 {"id": "00", "chapter": "Title", "narration": f"{TRACK}, topic twenty-one. Migrating BIRT reports to Power BI and SQL Server Reporting Services.",
  "visual": {"kind": "title", "kicker": f"SCAITECHS Academy · {TRACK} · Topic {TOPIC}", "title": TITLE, "subtitle": cx.SUBTITLE},
  "notes": "Title card (house style): Academy track and topic number, title, company."},

 {"id": "01", "chapter": "Why Move, and What Not to Move", "bar": "Why move", "narration":
  "BIRT reports inside Maximo work. So why move them? Usually for five reasons: a Microsoft corporate standard, new or changing source systems, "
  "scarce BIRT skills, load on the live database, and the cost of retesting everything at every upgrade. "
  "But there are good reasons not to move some reports. A work pack printed from the user's current list, with barcodes and signatures, "
  "is very hard to beat in BIRT. A good migration moves what benefits, and leaves the rest alone. "
  "A question we often hear: isn't there a converter? A BIRT file in, a Microsoft report out? "
  "Not one that converts Maximo report designs faithfully, as far as we know. Plan a rebuild guided by the original. "
  "And that's good news, because a straight conversion would keep every old problem.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "check", "heading": "Five Reasons to Move", "end": "But there are good reasons not to move", "items": [
       N("A Microsoft corporate standard", at="a Microsoft corporate standard"),
       N("New or changing source systems", at="new or changing source systems"),
       N("Scarce BIRT skills", at="scarce BIRT skills"),
       N("Load on the live database", at="load on the live database"),
       N("Retesting at every upgrade", at="the cost of retesting")]},
     cards("Leave Some Reports Alone", [
       ("Operational documents", "Work packs from the user's current list, with barcodes and signatures", "A work pack printed", "amber"),
       ("Move what benefits", "Leave the rest in BIRT", "A good migration moves what benefits", "green")],
       start="But there are good reasons not to move", end="A question we often hear"),
     ask("Isn't there a converter? A BIRT file in, a Microsoft report out?", "A question we often hear", start="A question we often hear",
         end="Plan a rebuild guided"),
     cards("Rebuild, Don't Convert", [
       ("Rebuild guided by the original", "A conversion keeps every old problem", "Plan a rebuild guided", "green")], cols=1,
       start="Plan a rebuild guided")]}},

 {"id": "02", "chapter": "Four Microsoft Targets", "bar": "Four targets", "narration":
  "There are four destinations. Power BI interactive reports, for dashboards and trends. Paginated reports in the Power BI service, for pixel-precise documents. "
  "SQL Server Reporting Services on premises. And Power BI Report Server, which hosts both kinds on premises. "
  "Now the part you must plan around. Microsoft says SSRS 2022 is the last version, supported until the eleventh of January 2033. "
  "From SQL Server 2025, Power BI Report Server becomes the default on-premises reporting product, and existing RDL reports are stated to be fully compatible. "
  "So the practical rule is simple. Write your reports as RDL, which runs on both servers and, with some limits, in the Power BI service. "
  "And if you need a new on-premises server, plan for Power BI Report Server rather than a new SSRS estate. "
  "A question we often hear: what limits in the Power BI service? "
  "Microsoft lists shared data sources, shared datasets, linked reports, custom fonts and custom assemblies as not yet supported. "
  "Custom fonts matter more than you'd think, because many BIRT reports print barcodes with a font. Check the current list when you plan. "
  "Licensing matters too. Microsoft's guidance says you can create paginated reports without a paid licence, "
  "but publishing to shared workspaces needs Pro or Premium Per User, and free viewers need F64 or P1 capacity and above. "
  "Confirm it for your own agreement before you promise anyone a date.",
  "visual": {"kind": "multi", "scenes": [
     cards("Four Microsoft Targets", [
       ("Power BI interactive report", "Dashboards and trends", "Power BI interactive reports", "amber"),
       ("Paginated report in the service", "Pixel-precise documents", "Paginated reports in the Power BI service", "amber"),
       ("SQL Server Reporting Services", "On premises", "SQL Server Reporting Services on premises", "blue"),
       ("Power BI Report Server", "Both kinds, on premises", "And Power BI Report Server", "green")], cols=2,
       end="Now the part you must plan around"),
     {"kind": "flow", "heading": "The Reporting Services Consolidation", "start": "Now the part you must plan around", "end": "A question we often hear",
      "note": "Source: Microsoft Learn, Reporting Services consolidation FAQ. Confirm for your release.", "nodes": [
       N("SSRS 2022", "The last version", "SSRS 2022 is the last version", "amber"),
       N("Support to 11 January 2033", "", "supported until the eleventh of January 2033"),
       N("From SQL Server 2025", "Power BI Report Server by default", "From SQL Server 2025", "blue"),
       N("Write RDL", "Runs on both servers, and in the service with limits", "Write your reports as RDL", "green")]},
     ask("What limits in the Power BI service?", "A question we often hear", start="A question we often hear", end="Microsoft lists shared data sources"),
     {"kind": "window", "title": "Not Yet Supported in the Service, and Licences", "start": "Microsoft lists shared data sources", "rows": [
       N("Shared data sources (.rds) and shared datasets (.rsd)", "", "Microsoft lists shared data sources"),
       N("Linked reports, custom assemblies", "", "linked reports"),
       N("Custom fonts", "Barcode fonts in many BIRT reports", "Custom fonts matter", "red"),
       N("Publishing", "Pro or Premium Per User", "publishing to shared workspaces"),
       N("Free viewers", "F64 or P1 and above. Confirm for your agreement", "free viewers need", "amber")]}]}},

 {"id": "03", "chapter": "What You Lose: the Where Clause and Security", "bar": "What you lose", "narration":
  "The biggest functional loss is the where parameter. In Maximo, a BIRT list report inherits the user's current query. A Microsoft report knows nothing about that list. "
  "So for each report, decide how the selection arrives. Parameters for the common filters: site, status, dates, crew. "
  "A list of identifiers passed in a web address, for print what I'm looking at. Or keep the report in BIRT. "
  "The second loss is quieter, and more dangerous. BIRT data sets in standard patterns inherit site restrictions from the Maximo session. "
  "An RDL report usually connects with a service account. Unless you design otherwise, every user sees every site. "
  "Fix it with row-level security in a Power BI semantic model, or with a user-to-site mapping table joined in every dataset, "
  "or, at the simplest, with separate folders per audience. Then test it as each role, not as an administrator. "
  "A question we often hear: and personal data? Work orders are full of names and phone numbers. "
  "Then every subscription is a data distribution decision. Decide which columns a report really needs, and leave the rest in Maximo.",
  "visual": {"kind": "multi", "scenes": [
     cards("Where Does the Selection Come From?", [
       ("Parameters", "Site · status · dates · crew", "Parameters for the common filters", "blue"),
       ("Identifiers in a web address", "Print what I'm looking at", "A list of identifiers", "blue"),
       ("Keep it in BIRT", "When the list context is the point", "Or keep the report in BIRT", "green")], end="The second loss is quieter"),
     cards("Service Account = Every Site, for Every User", [
       ("BIRT", "Inherits site restrictions from the Maximo session", "inherit site restrictions", "blue"),
       ("RDL", "Usually connects with a service account", "An RDL report usually connects", "red"),
       ("Fix", "Row-level security · user-to-site table · folders per audience", "Fix it with row-level security", "green"),
       ("Test as each role", "Not as an administrator", "test it as each role", "amber")],
       start="The second loss is quieter", end="A question we often hear"),
     ask("And personal data? Work orders are full of names and phone numbers.", "A question we often hear", start="A question we often hear",
         end="Then every subscription"),
     cards("Every Subscription Distributes Data", [
       ("Only the columns the report needs", "Leave the rest in Maximo", "Decide which columns", "green")], cols=1, start="Then every subscription")]}},

 {"id": "04", "chapter": "Inventory and Classify", "bar": "Inventory and classify", "narration":
  "Never migrate a report nobody runs. Maximo keeps a register of reports and, where logging is on, a report usage log. "
  "Count runs, distinct users and the last run date over twelve months, and join to the register to find reports with no runs at all. Column names vary by release, so check them first. "
  "In most estates, a small fraction of reports accounts for most of the runs. Add an owner, a purpose and an audience to each one by hand. "
  "Then classify. Operational documents stay in BIRT, or become paginated reports with web-address parameters. "
  "Formatted lists and distribution packs become paginated reports. Analytical reports become Power BI interactive reports on a semantic model. "
  "Extracts often turn out to be I just export it to Excel, and many of those can retire. "
  "A question we often hear: who decides the classification? "
  "The report owner, with you. Agree it before you write a single query, and the whole plan stops being an argument.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "window", "title": "Synthetic Usage, Twelve Months (REPORTUSAGELOG)", "end": "Then classify", "rows": [
       N("Work pack", "18,400 runs", "Count runs, distinct users", "blue"),
       N("Compliance by site", "640 runs"),
       N("Asset register", "48 runs"),
       N("Old labour report", "0 runs: retire", "reports with no runs at all", "red"),
       N("Owner · purpose · audience", "Added by hand", "Add an owner, a purpose", "green")],
      "side": [N("Column names vary by release", "Check first", "Column names vary by release", "amber")]},
     {"kind": "window", "title": "Classify, Then Target", "start": "Then classify", "end": "A question we often hear", "rows": [
       N("Operational document", "Stay in BIRT · or paginated with web-address parameters", "Operational documents stay in BIRT"),
       N("Formatted list, distribution pack", "Paginated report", "Formatted lists and distribution packs"),
       N("Analytical", "Power BI interactive on a semantic model", "Analytical reports become", "amber"),
       N("Extract", "Often retire", "Extracts often turn out", "green")]},
     ask("Who decides the classification?", "A question we often hear", start="A question we often hear", end="The report owner, with you"),
     cards("Agree It First", [("The report owner, with you", "Before a single query is written", "The report owner, with you", "green")], cols=1,
           start="The report owner, with you")]}},

 {"id": "05", "chapter": "Translating Data Sets and Expressions", "bar": "Data sets and expressions", "narration":
  "A BIRT data set usually builds SQL as a string and glues on the where clause. In RDL, replace the string with declared parameters. "
  "They protect against injection and let the database reuse plans. For DB2 or ORACLE through some providers, parameters are positional question marks, mapped in order. Test that early. "
  "Collapse per-row child queries into one joined dataset, then group in the table. In a synthetic asset register, two hundred small queries became one, "
  "and fourteen minutes became under one, on a reporting replica instead of production. "
  "Computed columns translate to RDL expressions, or to DAX if the report becomes interactive. Two traps. "
  "Date difference in RDL counts boundaries crossed, which may not match the old function. Test across midnight and month ends. "
  "And IIF evaluates both branches. A percentage guarded by IIF can still divide by zero. Guard the denominator too, or calculate the ratio in SQL. "
  "Then the layout. Set page size and margins first, or blank pages appear in every PDF. Put the parameters used and the as-of time in the header. "
  "Repeat column headers on every page. And test the Excel export separately, because it often needs different grouping to be usable. "
  "A question we often hear: where should the business logic live, then? "
  "In the data layer, not in report expressions. Status synonyms, null handling, time zones and task filters belong in a reporting view, tested once and reused by every report.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "code2", "heading": "From a String to Declared Parameters", "end": "Collapse per-row child queries",
      "left": {"title": "BIRT open script", "rows": [
        N("sql = base + \" and \" + params[\"where\"]", "String built at run time", "builds SQL as a string", "red")]},
      "right": {"title": "RDL dataset", "rows": [
        N("WHERE siteid = @Site AND status IN (@Status)", "Declared parameters", "replace the string with declared parameters", "green"),
        N("AND reportdate >= @DateFrom AND reportdate < @DateTo", "Safer, reusable plans", "protect against injection"),
        N("DB2 / ORACLE providers: ? ? ? in order", "Positional, test early", "positional question marks", "amber")]}},
     {"kind": "flow", "heading": "Synthetic Asset Register", "start": "Collapse per-row child queries", "end": "Computed columns translate", "nodes": [
       N("200 child queries", "One per row", "Collapse per-row child queries", "red"),
       N("One joined dataset", "Grouped in the table", "into one joined dataset", "blue"),
       N("14 minutes to under 1", "On a reporting replica", "fourteen minutes became under one", "green")]},
     cards("Two Expression Traps", [
       ("DateDiff counts boundaries", "Test across midnight and month ends", "Date difference in RDL", "amber"),
       ("=IIF(due = 0, 0, ontime / due)", "Both branches are evaluated: guard the denominator", "IIF evaluates both branches", "red")],
       start="Computed columns translate", end="Then the layout"),
     {"kind": "check", "heading": "Layout Checks", "start": "Then the layout", "end": "A question we often hear", "items": [
       N("Page size and margins first", at="Set page size and margins"),
       N("Parameters and as-of time in the header", at="Put the parameters used"),
       N("Column headers repeated", at="Repeat column headers"),
       N("Excel export tested separately", at="test the Excel export")]},
     ask("Where should the business logic live, then?", "A question we often hear", start="A question we often hear", end="In the data layer"),
     cards("In the Data Layer", [("A tested reporting view", "Synonyms · nulls · time zones · task filters", "In the data layer", "green")], cols=1,
           start="In the data layer")]}},

 {"id": "06", "chapter": "Reconcile, Deploy, Switch Off", "bar": "Reconcile and switch off", "narration":
  "A report that opens isn't a report that's right. Run old and new against the same frozen data, export both, and compare keys: work order by work order, not just totals. "
  "Nearly every difference comes from five causes. A status synonym missed. A time zone or date boundary. "
  "Names lost to null concatenation, which on DB2 turns the whole name null. Child tasks counted twice. Or averages of averages. "
  "Explain each one, and get the owner's sign-off. "
  "And here's the step teams skip. A migrated report is finished only when the old one is switched off. "
  "Agree a parallel window, one or two cycles. Label both versions. Watch usage of the old one; if people still run it in week three, something's missing. "
  "Then deregister the BIRT report, archive the design with sample outputs, and keep a register of what replaced what. "
  "When someone asks for the old report six months later, the answer takes ten seconds instead of a meeting.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "window", "title": "Five Causes of Differences", "end": "And here's the step teams skip", "rows": [
       N("Fewer rows", "A status synonym missed", "A status synonym missed"),
       N("Rows shift months", "Time zone or date boundary", "A time zone or date boundary"),
       N("Names missing", "Null concatenation (DB2 makes the whole name null)", "Names lost to null concatenation", "amber"),
       N("Totals higher", "Child tasks counted twice", "Child tasks counted twice"),
       N("Percentages differ", "Averages of averages", "Or averages of averages")],
      "side": [N("Compare keys, not totals", "Same frozen data", "compare keys", "green")]},
     {"kind": "flow", "heading": "Finished Means Switched Off", "start": "And here's the step teams skip", "nodes": [
       N("Parallel window", "One or two cycles, both labelled", "Agree a parallel window", "blue"),
       N("Watch old usage", "Still run in week three? Something's missing", "Watch usage of the old one", "amber"),
       N("Deregister and archive", "Design plus sample outputs", "deregister the BIRT report"),
       N("Replacement register", "What replaced what", "keep a register of what replaced what", "green")]}]}},

 {"id": "07", "chapter": "Three Synthetic Scenarios", "bar": "Three scenarios", "narration":
  "Three scenarios now. They are synthetic, built for teaching. "
  "A rail depot finds twenty-two of seventy-five custom reports in regular use. Work packs stay in BIRT. Eight trend reports become one Power BI report. "
  "Nine lists become paginated reports. Three retire. "
  "A hospital estates team must stay on premises. It rebuilds thirty reports as RDL, but hosts them on Power BI Report Server instead of adding to its old server. "
  "The consolidation changed the server, not the format. "
  "A logistics group is leaving Maximo over eighteen months. It builds a warehouse with common dimensions and rebuilds fifteen reports on it. "
  "Point new reports at the old schema, and you migrate twice.",
  "visual": {"kind": "cards", "heading": "Three Synthetic Scenarios", "cols": 3, "items": [
     N("Rail depot", "22 of 75 reports used: work packs stay, 8 trends become 1 Power BI report, 9 paginated, 3 retire", "A rail depot", "blue"),
     N("Hospital estates", "30 RDL reports on Power BI Report Server, not a new SSRS", "A hospital estates team", "amber"),
     N("Logistics group leaving Maximo", "Rebuild on a warehouse, not the old schema", "A logistics group", "green")]}},

 {"id": "08", "chapter": "Migration Checklist", "bar": "Checklist", "narration":
  "Here's the checklist for every wave. Usage extracted and owners named. Every report classified. Target server and licences confirmed. "
  "A replica or warehouse in place. Selection method decided. Security tested per role. Synonyms, nulls, dates and time zones handled in the data layer. "
  "Child queries collapsed. Layout checked for page size, fonts and exports. Reconciled at the lowest grain. Source control for every report. And the old one switched off.",
  "visual": {"kind": "check", "heading": "Checklist for Every Wave", "items": [
     N("Usage extracted, owners named", at="Usage extracted"),
     N("Every report classified", at="Every report classified"),
     N("Target server and licences confirmed", at="Target server and licences"),
     N("Replica or warehouse", at="A replica or warehouse"),
     N("Selection method decided", at="Selection method decided"),
     N("Security tested per role", at="Security tested per role"),
     N("Logic in the data layer", at="handled in the data layer"),
     N("Child queries collapsed", at="Child queries collapsed"),
     N("Layout: page size, fonts, exports", at="Layout checked"),
     N("Reconciled at the lowest grain", at="Reconciled at the lowest grain"),
     N("Source control", at="Source control"),
     N("Old report switched off", at="the old one switched off")]}},

 {"id": "09", "chapter": "Three Takeaways", "bar": "Takeaways", "narration":
  "Three takeaways. Rebuild, don't convert. Design the selection and the security, because Microsoft won't inherit them from Maximo. "
  "And switch the old report off. The voice in this video is AI-generated, and every example is synthetic. Product dates and limits change, so confirm them with Microsoft.",
  "visual": {"kind": "check", "heading": "Three Takeaways", "items": [
     N("Rebuild, don't convert", at="Rebuild, don't convert"),
     N("Design the selection and the security", at="Design the selection and the security"),
     N("Switch the old report off", at="switch the old report off")]}},

 {"id": "99e", "chapter": "Next", "narration":
  "Read the full article, with every query and expression, at www.scaitechs.com, in Insights. " + NEXT_SPOKEN +
  " Subscribe to follow the Academy. Thanks for watching.",
  "visual": {"kind": "end", "title": TITLE, "subtitle": "Read the full article at www.scaitechs.com/insights", "next": NEXT},
  "notes": "End card: title, article link, next topic, author block (renderer)."},
]
