# SCAITECHS Academy new topic NT16: Gathering Maximo Master Data and Metadata. Narration = captions.
# Source: NT16 (A16) article v1.0 and long-video script v1.0 (Drive NEW_TOPICS_Dec2026). Presenter-free narration:
# presenter and challenger lines are spoken by the narrator; challenger questions shown as cards. Column names are Maximo 7.6.1.x. Synthetic examples only.
import series
import series_cafm_extra as cx
from series_evom import cards

CODE = "NT16"
AREA = "Area 1 - CAFM / EAM (Ada)"
THEME = "maximo"
TRACK = "Contract Mobilisation and Data Gathering"
TITLE = "Gathering Maximo Master Data and Metadata: MAXOBJECT, MAXATTRIBUTE, MAXRELATIONSHIP, QUERY and ACTION"
cx.SERIES[CODE] = {"label": TRACK, "count": 1, "presenter": "auto", "folder": "nt"}
cx.TITLES[CODE] = {1: TITLE}
_PRE = [(r"\bMAXOBJECTCFG\b", '<sub alias="max object config">MAXOBJECTCFG</sub>'),
        (r"\bMAXUSER\b", '<sub alias="max user">MAXUSER</sub>'),
        (r"\bQUERY table\b", '<sub alias="query table">QUERY table</sub>'),
        (r"\bACTION table\b", '<sub alias="action table">ACTION table</sub>'),
        (r"\bSQL\b(?! [Ss][Ee][Rr][Vv][Ee][Rr])", '<sub alias="sequel">SQL</sub>')]
if not getattr(series, "_nt16_extended", False):
    series.SUBS[:0] = _PRE; series._nt16_extended = True


def q(text, anchor):
    return cards("A Question We Often Hear", [(text, "", anchor, "amber")], cols=1, start=anchor)


EP = cx.ep_meta(CODE, 1, "NT16 article v1.0 'Gathering Maximo Master Data and Metadata' and long-video script v1.0 (SCAITECHS Academy)", version="1.0")
EP.update({"name": "NT16_v1.0", "narration": "NT16_Narration_v1.0", "date": "20 December 2026",
           "series_line": f"SCAITECHS Academy · {TRACK}.",
           "summary": "How to read an inherited IBM Maximo 7.6.1.x system through its own metadata before mobilisation: MAXOBJECT, MAXATTRIBUTE, "
                      "MAXRELATIONSHIP, the QUERY and ACTION tables, master data profiling and a ten-tab data gathering workbook, with SQL for DB2, ORACLE and SQL SERVER.",
           "article_url": "https://www.scaitechs.com/insights",
           "tags": "#IBMMaximo #MaximoApplicationSuite #Mobilisation #DataMigration #MxLoader #AssetManagement"})
EP["sections"] = [
 {"id": "00", "chapter": "Title", "narration": f"{TRACK}. How to read a Maximo system through its own metadata: MAXOBJECT, MAXATTRIBUTE, MAXRELATIONSHIP, the QUERY table and the ACTION table.",
  "visual": {"kind": "title", "kicker": f"SCAITECHS Academy · {TRACK}", "title": TITLE, "subtitle": cx.SUBTITLE}},
 {"id": "01", "chapter": "Maximo Describes Itself", "bar": "Maximo describes itself", "narration":
  "When you inherit a Maximo system, the urge is to start fixing things on day one. Don't. First, find out what you've actually inherited. "
  "A Maximo database holds two things. The business data everyone talks about, and a large layer of metadata that describes how that data is structured, "
  "connected, searched and changed. Until you understand the second layer, you can't judge the first. "
  "The good news: Maximo describes itself. Five tables tell you most of what you need, and you can read them with plain SQL, "
  "whether the system runs on DB2, ORACLE or SQL SERVER. "
  "A question we often hear: five tables? That sounds too easy. "
  "Five tables to start. Around them sit domains, sequences, escalations and object structures. But these five give you the map.",
  "visual": {"kind": "multi", "scenes": [
     cards("Two Layers in One Database", [
       ("Business data", "Assets · locations · work · stock", "The business data everyone talks about", "blue"),
       ("Metadata", "Objects · attributes · relationships · queries · actions", "a large layer of metadata", "green")],
       end="The good news"),
     cards("Five Tables Give You the Map", [
       ("MAXOBJECT", "What exists", "Five tables tell you", "blue"), ("MAXATTRIBUTE", "What each object holds", "Five tables tell you"),
       ("MAXRELATIONSHIP", "How it connects", "Five tables tell you"), ("QUERY", "What people search for", "plain SQL"),
       ("ACTION", "What runs on its own", "plain SQL", "green")], cols=2,
       start="The good news", end="A question we often hear"),
     q("Five tables? That sounds too easy.", "A question we often hear")]}},
 {"id": "02", "chapter": "Ground Rules for Day One", "bar": "Ground rules", "narration":
  "Five ground rules. Ask for a read-only account, or a reporting copy; never gather with the schema owner. "
  "If you see something broken, record it. Fixing comes later, under change control. "
  "Minimise personal data. Person, labour and user tables hold names and contact details. For mobilisation you need counts and structure, not people. "
  "Stamp every extract with the environment, the date and the Maximo version. "
  "And version the workbook, because the first run is your baseline, and later runs show what changed. "
  "One more habit pays off later. Agree with the system owner, in writing, what you're allowed to extract and where it will be stored. "
  "It takes ten minutes on day one, and it protects both sides if anyone later asks how the data left the system.",
  "visual": {"kind": "check", "heading": "Five Ground Rules", "items": [
     {"t": "Read-only access, never the schema owner", "at": "Ask for a read-only account"},
     {"t": "Record, don't fix", "at": "record it"},
     {"t": "Minimise personal data", "at": "Minimise personal data"},
     {"t": "Record the source: environment, date, version", "at": "Stamp every extract"},
     {"t": "Version the workbook", "at": "version the workbook"},
     {"t": "Agree extract scope and storage in writing", "at": "Agree with the system owner"}]}},
 {"id": "03", "chapter": "MAXOBJECT: What Exists", "bar": "MAXOBJECT", "narration":
  "MAXOBJECT lists every business object: tables, views and non-persistent objects used only on screens. "
  "The column to watch is user defined. It tells you what the customer created, as opposed to what IBM shipped. "
  "In a synthetic food manufacturer, one summary query showed thirty-eight user-defined objects, and twenty-one of them were real tables. "
  "That single number shaped the migration estimate, because each custom table needs its own mapping, load and reconciliation. "
  "Then check the config twin. MAXOBJECTCFG holds definitions as edited in Database Configuration. "
  "If its changed flag isn't N, someone started a change and never applied it. Find out who, and decide before any upgrade rehearsal. "
  "For row counts, don't count every table by hand. Each database's catalogue gives you a fast estimate, as fresh as the last statistics run. "
  "On DB2, minus one means never analysed. Join those counts back to MAXOBJECT on the entity name, and every table gets two labels: "
  "how big it is, and whether it's standard or custom. Big and custom is where your migration and reporting risk sits.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "window", "title": "MAXOBJECT: same SQL on DB2, ORACLE and SQL SERVER", "end": "Then check the config twin", "rows": [
       {"t": "SELECT objectname, entityname, persistent, isview, userdefined ...", "b": "FROM maxobject ORDER BY userdefined DESC, objectname", "s": "blue", "at": "MAXOBJECT lists every business object"},
       {"t": "Watch: userdefined", "b": "Customer-created versus shipped by IBM", "s": "green", "at": "The column to watch is user defined"},
       {"t": "Synthetic food manufacturer", "b": "1,412 objects · 38 user-defined · 21 real tables", "s": "amber", "at": "a synthetic food manufacturer"}]},
     cards("The Config Twin and Row Counts", [
       ("MAXOBJECTCFG changed flag not N", "A change started and never applied", "If its changed flag isn't N", "amber"),
       ("Catalogue row estimates", "DB2 SYSCAT.TABLES.CARD · ORACLE ALL_TABLES.NUM_ROWS · SQL SERVER partition stats", "Each database's catalogue", "blue"),
       ("Big and custom", "Where the migration and reporting risk sits", "Big and custom", "red")],
       start="Then check the config twin")]}},
 {"id": "04", "chapter": "MAXATTRIBUTE: What Each Object Holds", "bar": "MAXATTRIBUTE", "narration":
  "MAXATTRIBUTE is where the business story lives. Filter for user-defined attributes on standard objects. "
  "That one list shows what the organisation added to Maximo, and therefore what reports, integrations and migrations depend on. "
  "Read each row as a sentence. A required, two-character criticality with a domain means every asset must map to a valid value. "
  "A free-text contract reference means expect inconsistent values. "
  "A floor area on locations means ask which system is the real master for space data. "
  "Metadata also predicts data problems. A required field added years after go-live probably has gaps in old rows. "
  "A text field with \"date\" in its name holds dates in mixed formats. "
  "And an attribute that's shorter than the one it claims to be the same as will truncate values in copies and interfaces. "
  "A question we often hear: does required in the metadata mean the data is actually populated? "
  "No. Required stops new gaps. It doesn't fix old ones. Always profile the data behind the flag.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "window", "title": "Custom attributes read as sentences (synthetic)", "end": "Metadata also predicts", "rows": [
       {"t": "ASSET.XXCRITICALITY", "b": "UPPER, 2, required, domain: every asset needs a valid value", "s": "blue", "at": "two-character criticality"},
       {"t": "WORKORDER.XXCONTRACTREF", "b": "ALN, 20, free text: expect inconsistent values", "s": "amber", "at": "A free-text contract reference"},
       {"t": "LOCATIONS.XXFLOORAREA", "b": "DECIMAL: which system is the master for space?", "at": "A floor area on locations"}]},
     cards("Signals of Data Problems", [
       ("Required, added later", "Gaps in old rows", "A required field added years", "red"),
       ("Text field named date", "Mixed formats", "A text field with", "amber"),
       ("Shorter than its same-as", "Truncation in copies and interfaces", "will truncate values", "amber")],
       start="Metadata also predicts", end="A question we often hear"),
     q("Does required in the metadata mean the data is actually populated?", "A question we often hear")]}},
 {"id": "05", "chapter": "MAXRELATIONSHIP: How It Connects", "bar": "MAXRELATIONSHIP", "narration":
  "MAXRELATIONSHIP holds every named link between objects, with an SQL where clause. "
  "Relationships drive screens, conditions, escalations, reports, and the dot notation in scripts and integrations. "
  "Each where clause is written in the dialect of the database it was created on, so flag that dialect during gathering. "
  "Here's the same rule, open corrective work in the last ninety days, three ways: SYSDATE minus ninety on ORACLE, DATEADD on SQL SERVER, "
  "and current timestamp minus ninety days on DB2. "
  "In a synthetic university estates team, nineteen of forty-seven custom relationships used SQL SERVER syntax. "
  "They were planning a move to DB2, and gathering sized the conversion before the business case was signed. "
  "A question we often hear: how do I tell custom relationships from standard ones? "
  "Most releases have no user-defined flag on relationships. Compare with a clean reference database at the same version, "
  "and use naming conventions where the team kept them.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "window", "title": "One rule, three dialects: open corrective work, last 90 days", "end": "A question we often hear", "rows": [
       {"t": "ORACLE", "b": "reportdate >= SYSDATE - 90", "s": "red", "at": "SYSDATE minus ninety"},
       {"t": "SQL SERVER", "b": "reportdate >= DATEADD(day, -90, GETDATE())", "at": "DATEADD on SQL SERVER"},
       {"t": "DB2", "b": "reportdate >= CURRENT TIMESTAMP - 90 DAYS", "s": "blue", "at": "current timestamp minus ninety days"},
       {"t": "Synthetic university estates team", "b": "19 of 47 custom relationships in SQL SERVER syntax, before a move to DB2", "s": "amber", "at": "nineteen of forty-seven"}],
      "side": [{"t": "Flag the dialect", "b": "During gathering", "s": "green", "at": "flag that dialect"}]},
     q("How do I tell custom relationships from standard ones?", "A question we often hear")]}},
 {"id": "06", "chapter": "QUERY: What People Search For", "bar": "QUERY", "narration":
  "Saved queries are the most underrated source in Maximo. They show what people really search for every day, which is often what the official reports don't answer. "
  "Join the QUERY table to MAXUSER to see whether each owner is still active. "
  "Then look for public queries owned by people who left, near-duplicates that point to a missing standard report, hard-coded sites or dates, and platform-specific SQL. "
  "A synthetic wind farm operator had six hundred and forty saved queries in work order tracking. "
  "Fifty-four public ones still pointed at two sites that had been merged. "
  "Replacing them with eight standard queries cut calls about \"missing work orders\" in the first month. "
  "A question we often hear: should we just delete the private queries of people who've left? "
  "Not straight away. Start centres and KPIs often call saved queries by name, so a tidy-up can break someone's home screen. "
  "A private query that ten leavers each wrote in slightly different ways is telling you something: a standard query or report the business needed and never got. "
  "Record the pattern as a finding, agree an owner, and retire the rest under change control.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "check", "heading": "Reading the Query Register", "end": "A synthetic wind farm operator", "items": [
       {"t": "Owner still active? Join to MAXUSER", "at": "Join the QUERY table to MAXUSER"},
       {"t": "Public queries owned by leavers", "at": "public queries owned by people who left"},
       {"t": "Near-duplicates: a missing standard report", "at": "near-duplicates"},
       {"t": "Hard-coded sites or dates", "at": "hard-coded sites or dates"},
       {"t": "Platform-specific SQL", "at": "platform-specific SQL"}]},
     cards("Synthetic Wind Farm Operator", [
       ("640 saved queries", "In work order tracking", "six hundred and forty saved queries", "blue"),
       ("54 public queries on merged sites", "Wrong results every day", "Fifty-four public ones", "red"),
       ("Replaced by 8 standard queries", "Fewer \"missing work orders\" calls", "Replacing them with eight", "green")],
       start="A synthetic wind farm operator", end="A question we often hear"),
     q("Should we just delete the private queries of people who've left?", "A question we often hear")]}},
 {"id": "07", "chapter": "ACTION: What Runs on Its Own", "bar": "ACTION", "narration":
  "The ACTION table tells you what the system does on its own. Escalations and workflows run actions: change a status, set a value, "
  "call a custom class, or run a group of actions in sequence. "
  "Map each escalation to its actions. In a synthetic example, a wind farm escalation quietly closed preventive work left waiting for material for sixty days. "
  "The backlog figure in board reports was understated for years. Mobilisation flagged it, the figure was restated, and the escalation now notifies planners instead. "
  "Watch set value actions too. A set value that resets priority every night will undo any manual correction your planners make during the day, "
  "and nobody on the floor will know why. "
  "A question we often hear: why does a contract team care about that? "
  "Because your service levels are measured on those numbers. If an action changes them overnight, you need to know before you sign the baseline, not after the first penalty.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "flow", "heading": "Escalation to Action (synthetic)", "end": "Watch set value actions", "nodes": [
       {"t": "Escalation", "b": "Waiting for material, 60 days", "s": "blue", "at": "Map each escalation to its actions"},
       {"t": "ACTION: change status", "b": "Quietly closes preventive work", "s": "red", "at": "quietly closed preventive work"},
       {"t": "Board reports", "b": "Backlog understated for years", "s": "amber", "at": "The backlog figure"},
       {"t": "After mobilisation", "b": "Figure restated; planners notified", "s": "green", "at": "the figure was restated"}]},
     cards("Set Value Actions", [
       ("Priority reset every night", "Undoes the planners' corrections", "resets priority every night", "red")],
       cols=1, start="Watch set value actions", end="A question we often hear"),
     q("Why does a contract team care about that?", "A question we often hear")]}},
 {"id": "08", "chapter": "Master Data and the Workbook", "bar": "The workbook", "narration":
  "With the metadata mapped, profile the master data. Keep it to counts and gaps: assets by site and status, assets with no location, "
  "active preventive maintenance on assets that aren't operating, and items without stock records. "
  "Use the ancestor tables, such as LOCANCESTOR, for hierarchy depth, so the same SQL runs on every database. "
  "And map statuses through the synonym domain first, or one internal status splits into many. "
  "Write each finding in business language first; the table and column names go underneath, for the technical team. "
  "Put it all in one data gathering workbook, ten tabs, from the cover to the findings. "
  "Script every extract so you can run it again at the end of mobilisation. The difference between two runs is a finding in itself: "
  "it shows who's changing configuration, and how fast. "
  "A sensible plan takes ten working days per environment, with a walkthrough with the system owner on day eight and baseline sign-off on day ten. "
  "No database access? Use Database Configuration, the REST interface, or MxLoader, the free Excel tool by Bruno Portaluri, to query the same information.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "check", "heading": "Master Data Profile: Counts and Gaps", "end": "Put it all in one", "items": [
       {"t": "Assets by site and status", "at": "assets by site and status"},
       {"t": "Assets with no location", "at": "assets with no location"},
       {"t": "Active PMs on assets not operating", "at": "active preventive maintenance"},
       {"t": "Hierarchy depth via LOCANCESTOR", "at": "Use the ancestor tables"},
       {"t": "Statuses through the synonym domain", "at": "map statuses through the synonym domain"},
       {"t": "Business language first", "at": "Write each finding in business language"}]},
     {"kind": "flow", "heading": "The Ten-Tab Workbook", "start": "Put it all in one", "end": "A sensible plan", "nodes": [
       {"t": "00 Cover · 01 Objects", "at": "ten tabs"},
       {"t": "02 Custom attributes · 03 Signals", "at": "ten tabs"},
       {"t": "04 Relationships · 05 Queries", "at": "from the cover to the findings"},
       {"t": "06 Actions · 07 Domains", "at": "Script every extract"},
       {"t": "08 Profile · 09 Findings", "s": "green", "at": "The difference between two runs"}]},
     cards("Ten Working Days per Environment", [
       ("Day 8", "Walkthrough with the system owner", "a walkthrough with the system owner", "blue"),
       ("Day 10", "Baseline sign-off", "baseline sign-off on day ten", "green"),
       ("No database access?", "Database Configuration · REST · MxLoader (Bruno Portaluri)", "No database access", "amber")],
       start="A sensible plan")]}},
 {"id": "09", "chapter": "Three Takeaways", "bar": "Takeaways", "narration":
  "Three ideas to take away. Read the metadata first. Profile the data behind every flag. And baseline before you sign. "
  "The voice in this video is synthetic, and every example is invented.",
  "visual": {"kind": "check", "heading": "Three Takeaways", "items": [
     {"t": "Read the metadata first", "at": "Read the metadata first"},
     {"t": "Profile behind every flag", "at": "Profile the data behind every flag"},
     {"t": "Baseline before you sign", "at": "baseline before you sign"}]}},
 {"id": "99e", "chapter": "Next", "narration":
  "Read the full article, with every script in DB2, ORACLE and SQL SERVER forms, at www.scaitechs.com, in the SCAITECHS Academy. "
  "Next: loading Maximo data with MxLoader, and the two-step migration topics. Subscribe to follow the Academy. Thanks for watching.",
  "visual": {"kind": "end", "title": "Gathering Maximo Master Data and Metadata", "subtitle": "Read the full article at www.scaitechs.com", "next": "Loading Maximo Data With MxLoader"}},
]
