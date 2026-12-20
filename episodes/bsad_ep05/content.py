# Building Safety and Asset Data, Episode 5: Keeping Asset Data Accurate Through Migrations and Business as Usual. Narration = captions.
# Source: BSAD Episode 5 article v2.0 and long-video script v2.0 (scaitechs.com, Insights).
# Presenter-free narration; challenger questions are spoken by the narrator and shown as a card. Synthetic examples only.
from series_cafm_extra import ep_meta, title_sec, end_sec


def q(text, anchor, extra=None):
    items = [{"t": "A question we often hear", "b": text, "s": "amber", "at": anchor}] + (extra or [])
    return {"kind": "cards", "heading": "A Question We Often Hear", "cols": 1 if not extra else len(items), "start": anchor, "items": items}


EP = ep_meta("BSAD", 5, "BSAD Episode 5 article v2.0 'Keeping Asset Data Accurate Through Migrations and Business as Usual' and long-video script v2.0 (scaitechs.com, Insights)",
             version="2.0", narration="2.0")
EP["date"] = "20 December 2026"
EP["summary"] = ("Two ways asset data goes wrong, sudden and slow, and one set of tools for both: profiling, the target data standard, history and cleansing, "
                 "reconciliation in three layers, signed acceptance criteria, the first ninety days, business-as-usual controls, and the handover pack.")
EP["article_url"] = "https://www.scaitechs.com/insights-asset-data-migrations-bau"
EP["tags"] = "#DataMigration #AssetData #CAFM #FacilitiesManagement #Maximo #MaximoApplicationSuite #MRIEvolution"
EP["sections"] = [
 title_sec("BSAD", 5),

 {"id": "01", "chapter": "Two Different Problems", "bar": "Two problems", "narration":
  "Asset data goes wrong in two quite different ways. One is sudden, and one is slow. Most organisations handle one of them well and neglect the other. "
  "The sudden problem is a migration, an upgrade or a contract mobilisation. Tens of thousands of records move in a weekend, and the errors arrive all at once. "
  "The slow problem is drift. A pump is swapped on a Friday afternoon and nobody records it. A room is split in two, and the register still shows one. "
  "Each change is small. Over three years, the register stops describing the building. "
  "For higher-risk buildings in England, this matters more than ever. Government guidance says golden thread information must be digital, secure, available when needed, usable, and a single source of truth. "
  "The maintenance system usually holds a large part of that evidence. "
  "A question we often hear: so which problem should we fix first? "
  "Both, with one set of tools. That's the point of this episode. The checks that prove a migration can keep running every month afterwards.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "cards", "heading": "Two ways asset data goes wrong", "end": "For higher-risk buildings", "items": [
       {"t": "Sudden", "b": "Migration · upgrade · mobilisation: errors arrive all at once", "s": "red", "at": "The sudden problem"},
       {"t": "Slow", "b": "Drift: a swapped pump, a split room, nothing recorded", "s": "amber", "at": "The slow problem is drift"},
       {"t": "Three years later", "b": "The register stops describing the building", "s": "navy", "at": "Over three years"}]},
     {"kind": "cards", "heading": "Golden thread information must be", "cols": 5, "start": "For higher-risk buildings", "end": "A question we often hear",
      "note": "Government guidance for higher-risk buildings in England. Check current guidance.", "items": [
       {"t": "Digital", "s": "blue", "at": "must be digital"},
       {"t": "Secure", "s": "blue", "at": "secure"},
       {"t": "Available", "s": "blue", "at": "available when needed"},
       {"t": "Usable", "s": "blue", "at": "usable"},
       {"t": "A single source of truth", "s": "green", "at": "a single source of truth"}]},
     q("So which problem should we fix first?", "A question we often hear",
       [{"t": "Both, with one set of tools", "b": "Migration checks keep running every month", "s": "green", "at": "Both, with one set of tools"}])]}},

 {"id": "02", "chapter": "Profile Before You Map", "bar": "Profile first", "narration":
  "The most common migration mistake is treating data as something loaded near the end. "
  "Data is its own workstream, with a lead who can stop a load, trial loads on the critical path, and a place on the risk register from week one. "
  "Step one is profiling. For every source object, count records by status, site and class. Measure how many mandatory fields are populated. "
  "Find probable duplicates, orphans pointing at parents that don't exist, the value lists really in use, and dates that make no sense, like install dates of the first of January nineteen hundred. "
  "Profiling takes days, not weeks, and it changes the conversation. Instead of we'll migrate the asset register, the project can say: "
  "forty-one thousand two hundred assets, about three thousand one hundred probable duplicates, eighteen hundred with no valid location, and here's the plan for each group. "
  "One technical detail catches people out. On ORACLE, an empty string counts as null. On DB2 and on SQL SERVER, it doesn't. "
  "A profile that only checks for nulls can undercount blanks. Check for both. "
  "And whatever the source, write the profile down. It becomes the baseline every later reconciliation is measured against, and it's the first document the business-as-usual owner will inherit.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "cards", "heading": "Step 1: profile before you map", "cols": 3, "end": "Profiling takes days", "items": [
       {"t": "Counts", "b": "By status, site and class", "s": "blue", "at": "count records by status"},
       {"t": "Field fill", "b": "Mandatory fields populated", "at": "mandatory fields are populated"},
       {"t": "Duplicates", "b": "Probable duplicates", "at": "probable duplicates"},
       {"t": "Orphans", "b": "Parents that don't exist", "s": "amber", "at": "orphans pointing at parents"},
       {"t": "Value lists", "b": "Really in use", "at": "the value lists really in use"},
       {"t": "Date outliers", "b": "01/01/1900 install dates", "s": "red", "at": "dates that make no sense"}]},
     {"kind": "cards", "heading": "A different conversation (synthetic example)", "start": "Profiling takes days", "end": "One technical detail", "items": [
       {"t": "41,200 assets", "b": "In scope", "s": "navy", "at": "forty-one thousand two hundred assets"},
       {"t": "About 3,100", "b": "Probable duplicates", "s": "amber", "at": "about three thousand one hundred"},
       {"t": "1,800", "b": "No valid location", "s": "red", "at": "eighteen hundred with no valid location"}]},
     {"kind": "code2", "heading": "Blanks and nulls", "start": "One technical detail", "note": "Write the profile down: it is the baseline for every reconciliation",
      "left": {"title": "ORACLE", "rows": [
        {"t": "'' is stored as NULL", "s": "amber", "at": "On ORACLE, an empty string counts as null"},
        {"t": "WHERE field IS NULL", "b": "Finds both"}]},
      "right": {"title": "DB2 / SQL SERVER", "rows": [
        {"t": "'' is a value", "s": "amber", "at": "On DB2 and on SQL SERVER"},
        {"t": "WHERE field IS NULL OR TRIM(field) = ''", "b": "Check for both", "s": "green", "at": "Check for both"},
        {"t": "The profile is the baseline", "s": "blue", "at": "write the profile down"}]}}]}},

 {"id": "03", "chapter": "Standard, History and Cleansing", "bar": "Standard and history", "narration":
  "Step two: agree the target data standard with the people who'll own the data afterwards. "
  "Moving from Maximo 7.6.1.2 to Maximo Application Suite 9.2, the core objects carry across, and that tempts a lift and shift. Resist it. "
  "An upgrade is the cheapest moment to retire obsolete classes and statuses, because everyone is already testing. "
  "Between different products, for example into MRI Evolution, map at field level, document every rule, and keep the source key on every target record. "
  "That single habit saves more reconciliation time than any tool. "
  "Step three: decide what happens to history. Full history, a recent window, statutory history only, or an archive in a reporting store. "
  "Take that decision deliberately, with the compliance lead, and do the same for audit history. Audit records can't be recreated later. "
  "A question we often hear: can't we just clean the data in the migration tool? "
  "Some of it, yes. But clean in the source where you can, because the people who know the data still work there. Log every in-transit rule in a rule register, with an owner and an example. "
  "A synthetic example. A university moving into MRI Evolution found that eleven per cent of its assets had an install date of the first of January nineteen hundred. Nobody installed anything that day. "
  "The team mapped those dates to blank, with a flag saying install date unknown, rather than inventing a value. A year later, engineers had filled in most of them during planned visits. "
  "Mark unknowns honestly. A fake date is a defect that looks like data.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "code2", "heading": "Step 2: the target data standard", "end": "Step three",
      "left": {"title": "Maximo 7.6.1.2 to Maximo Application Suite 9.2 (same family)", "rows": [
        {"t": "Core objects carry across", "b": "Tempting: lift and shift", "s": "amber", "at": "the core objects carry across"},
        {"t": "Resist it", "b": "Retire obsolete classes and statuses now", "s": "green", "at": "the cheapest moment"}]},
      "right": {"title": "Any source to MRI Evolution (different product)", "rows": [
        {"t": "Map at field level", "b": "Document every rule", "s": "blue", "at": "map at field level"},
        {"t": "Keep the source key on every record", "s": "green", "at": "keep the source key"}]}},
     {"kind": "cards", "heading": "Step 3: what happens to history?", "cols": 4, "start": "Step three", "end": "A question we often hear",
      "note": "Decide with the compliance lead. Audit records can't be recreated later.", "items": [
       {"t": "Full history", "at": "Full history"},
       {"t": "A recent window", "at": "a recent window"},
       {"t": "Statutory only", "at": "statutory history only"},
       {"t": "Archive store", "b": "A reporting store", "s": "blue", "at": "an archive in a reporting store"}]},
     q("Can't we just clean the data in the migration tool?", "A question we often hear",
       [{"t": "Clean in the source", "b": "Log in-transit rules: owner and example", "s": "green", "at": "clean in the source"}]),
     {"kind": "cards", "heading": "Synthetic: a university moving into MRI Evolution", "start": "A synthetic example", "items": [
       {"t": "11% of install dates", "b": "01/01/1900", "s": "red", "at": "eleven per cent of its assets"},
       {"t": "Mapped to blank", "b": "Flag: install date unknown", "s": "amber", "at": "mapped those dates to blank"},
       {"t": "A year later", "b": "Most filled in on planned visits", "s": "green", "at": "A year later"}]}]}},

 {"id": "04", "chapter": "Reconcile in Three Layers", "bar": "Reconcile", "narration":
  "Step five: reconcile after every trial load, in three layers. Counts: extracted, rejected and loaded, by object, site and status. "
  "Sums and keys: totals of numeric fields, and key by key comparison. And business checks: questions a building manager would ask. "
  "Here's a synthetic example. Nine thousand eight hundred and sixty planned maintenance records extracted. A hundred and forty rejected. Nine thousand seven hundred and twelve loaded. "
  "Do the arithmetic: it should be nine thousand seven hundred and twenty. Eight records vanished. The load tool logged a duplicate key as a warning, not an error. "
  "Without a count check, those eight missing planned tasks would have surfaced months later as missed inspections. "
  "The business checks read like a building manager's checklist. Every building has its fire doors. Every statutory planned task has a next due date. Every open work order points to an active asset. "
  "A question we often hear: and if the counts all pass? "
  "Then you've proved the quantity, not the quality. A load can bring across exactly the right number of wrong records. That's what business checks are for.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "flow", "heading": "Step 5: three layers of reconciliation", "end": "Here's a synthetic example", "nodes": [
       {"t": "Counts", "b": "Extracted · rejected · loaded, by object, site and status", "s": "blue", "at": "Counts: extracted"},
       {"t": "Sums and keys", "b": "Numeric totals · key by key", "at": "Sums and keys"},
       {"t": "Business checks", "b": "Questions a building manager would ask", "s": "green", "at": "And business checks"}]},
     {"kind": "window", "title": "Reconciliation: planned maintenance records (synthetic)", "start": "Here's a synthetic example", "end": "The business checks read", "rows": [
       {"t": "Extracted", "b": "9,860", "at": "Nine thousand eight hundred and sixty"},
       {"t": "Rejected", "b": "140", "s": "amber", "at": "A hundred and forty rejected"},
       {"t": "Loaded", "b": "9,712", "at": "Nine thousand seven hundred and twelve loaded"},
       {"t": "Expected: 9,860 − 140 = 9,720", "b": "8 records missing", "s": "red", "at": "Eight records vanished"}],
      "side": [{"t": "Warning, not error", "b": "Duplicate key logged as a warning", "s": "amber", "at": "logged a duplicate key"},
               {"t": "Months later", "b": "Missed inspections", "s": "red", "at": "missed inspections"}]},
     {"kind": "check", "heading": "Business checks", "start": "The business checks read", "end": "A question we often hear", "items": [
       {"t": "Every building has its fire doors", "at": "Every building has its fire doors"},
       {"t": "Every statutory planned task has a next due date", "at": "Every statutory planned task"},
       {"t": "Every open work order points to an active asset", "at": "Every open work order"}]},
     q("And if the counts all pass?", "A question we often hear",
       [{"t": "Quantity, not quality", "b": "The right number of wrong records", "s": "red", "at": "the right number of wrong records"}])]}},

 {"id": "05", "chapter": "Acceptance and the First Ninety Days", "bar": "Acceptance", "narration":
  "Step six: write acceptance criteria before the first trial load, so nobody can negotiate them down once the results are in. "
  "For example: every safety-critical asset with a valid location and class, at least ninety-nine point five per cent of assets passing mandatory checks, every statutory task with a next due date, and zero unexplained count differences. "
  "Step seven: plan the first ninety days. Daily data checks, then weekly. A fast path for safety-critical fixes. And a formal handover of the checks to the business-as-usual owner. "
  "A question we often hear: ninety-nine point five per cent sounds arbitrary. Where do the numbers come from? "
  "They're illustrative. Set your own with the business owner and the compliance lead. What matters is that they're written down and signed before anyone sees a result. "
  "Expect trial load one to fail. Its job is to find problems. And make the dress rehearsal measure timings, so you know before the cutover weekend whether the load fits the window.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "window", "title": "Acceptance criteria, signed before trial load 1 (illustrative)", "end": "A question we often hear", "rows": [
       {"t": "100% of safety-critical assets", "b": "Valid location and class", "s": "green", "at": "every safety-critical asset with a valid location"},
       {"t": "At least 99.5% of assets", "b": "Pass mandatory checks", "s": "blue", "at": "at least ninety-nine point five"},
       {"t": "100% of statutory tasks", "b": "With a next due date", "at": "every statutory task with a next due date"},
       {"t": "Zero unexplained count differences", "s": "green", "at": "zero unexplained count differences"}],
      "side": [{"t": "Step 7: the first ninety days", "b": "Daily checks, then weekly · fast path for safety-critical fixes", "s": "navy", "at": "plan the first ninety days"},
               {"t": "Formal handover", "b": "The checks move to the business-as-usual owner", "s": "green", "at": "a formal handover of the checks"}]},
     q("Ninety-nine point five per cent sounds arbitrary. Where do the numbers come from?", "A question we often hear",
       [{"t": "Illustrative", "b": "Set your own; written and signed before any result", "s": "green", "at": "They're illustrative"}]),
     {"kind": "flow", "heading": "Trial loads", "start": "Expect trial load one to fail", "nodes": [
       {"t": "Trial load 1", "b": "Expected to fail: finds problems", "s": "amber", "at": "Expect trial load one to fail"},
       {"t": "Trial load 2", "b": "Meets acceptance", "s": "blue", "at": "Its job is to find problems"},
       {"t": "Dress rehearsal", "b": "Measures timings for the cutover window", "s": "green", "at": "make the dress rehearsal measure timings"}]}]}},

 {"id": "06", "chapter": "Business as Usual", "bar": "Business as usual", "narration":
  "Now the slow problem. The cheapest bad record is the one that never gets saved. "
  "Both Maximo and MRI Evolution can enforce rules at entry: required fields, controlled lists, classifications. Confirm the exact options for your release. "
  "Use them carefully. Too many mandatory fields, and operatives type whatever closes the job. The test is simple: for every mandatory field, name the report or decision that uses it. "
  "Let the work update the register. Give engineers short structured outcomes on the mobile job: asset replaced, new asset found, location changed, and not found, which triggers verification, never silent deletion. "
  "Measure every month, by site and class, for example in Microsoft Power BI. In this synthetic score, the headline is ninety-eight. "
  "But inspection results are only ninety-two per cent complete, and that's the measure with the biggest safety impact. Always show the components next to the score. "
  "A question we often hear: who actually owns all this after the project leaves? "
  "Name a register owner and class owners. The fire safety lead owns fire doors and dampers. The lift engineer owns lifts. "
  "And review the data standard once a year, including how your criticality codes line up with a task standard such as SFG20.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "code2", "heading": "Stop bad data at the door", "end": "Let the work update the register",
      "left": {"title": "Poor rule", "rows": [
        {"t": "Comments mandatory on every work order", "s": "red", "at": "Too many mandatory fields"},
        {"t": "Result: 'done'", "b": "Operatives type whatever closes the job", "s": "red", "at": "whatever closes the job"}]},
      "right": {"title": "Good rule", "rows": [
        {"t": "Inspection result mandatory on statutory inspections", "s": "green", "at": "Both Maximo and MRI Evolution can enforce rules"},
        {"t": "Pass · Fail · No access", "s": "green", "at": "Use them carefully"},
        {"t": "Name the report or decision that uses it", "s": "blue", "at": "name the report or decision"}]}},
     {"kind": "cards", "heading": "Let the work update the register", "cols": 4, "start": "Let the work update the register", "end": "Measure every month", "items": [
       {"t": "Asset replaced", "s": "blue", "at": "asset replaced"},
       {"t": "New asset found", "s": "green", "at": "new asset found"},
       {"t": "Location changed", "s": "navy", "at": "location changed"},
       {"t": "Not found", "b": "Triggers verification, never silent deletion", "s": "amber", "at": "and not found"}]},
     {"kind": "window", "title": "Monthly data quality score (synthetic)", "start": "Measure every month", "end": "A question we often hear", "rows": [
       {"t": "Headline score: 98", "b": "24.78 + 19.48 + 20 + 19.92 + 13.8 = 97.98", "s": "green", "at": "the headline is ninety-eight"},
       {"t": "Inspection results complete: 92%", "b": "The biggest safety impact", "s": "amber", "at": "only ninety-two per cent complete"},
       {"t": "Show the components next to the score", "s": "blue", "at": "Always show the components"}],
      "side": [{"t": "By site and class", "b": "For example in Microsoft Power BI", "at": "by site and class"}]},
     q("Who actually owns all this after the project leaves?", "A question we often hear",
       [{"t": "Register and class owners", "b": "Fire safety lead: fire doors and dampers · lift engineer: lifts", "s": "green", "at": "Name a register owner"},
        {"t": "Yearly review", "b": "Criticality aligned with SFG20", "s": "blue", "at": "review the data standard once a year"}])]}},

 {"id": "07", "chapter": "Where the Two Meet", "bar": "Where they meet", "narration":
  "Here's the bridge. A reconciliation check compares source and target. A monthly check compares the register with the data standard. The logic is often the same. "
  "Rewrite the migration's business checks as monthly checks, and the migration evidence becomes the first month of a continuous record. "
  "The handover pack has six parts: the data standard, the profiling queries, the checks, the thresholds, the rule register, and the known exceptions, each with an owner. "
  "Hand it over in a short meeting, and get the owner to sign the list of checks that move. "
  "From that day, accountability for the monthly checks sits with the business, not with a project that has already gone. "
  "One synthetic example: a retail chain finished a refit programme, and planned jobs kept appearing for air-handling units that had been removed. "
  "A monthly check of jobs closed as not found showed the pattern within one quarter. "
  "The lesson: every project that changes a building is a small migration. Hand it over like one.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "code2", "heading": "From migration check to monthly check", "end": "The handover pack",
      "left": {"title": "Migration check", "rows": [
        {"t": "Every building has fire doors loaded", "at": "A reconciliation check compares"},
        {"t": "Every statutory task loaded with a due date", "at": "The logic is often the same"}]},
      "right": {"title": "Monthly check", "rows": [
        {"t": "Every residential building has the expected fire doors by floor", "s": "green", "at": "A monthly check compares"},
        {"t": "Every active statutory task has a future due date or an open job", "s": "green", "at": "the first month of a continuous record"}]}},
     {"kind": "cards", "heading": "The handover pack", "cols": 3, "start": "The handover pack", "end": "One synthetic example", "items": [
       {"t": "Data standard", "s": "blue", "at": "the data standard, the profiling"},
       {"t": "Profiling queries", "at": "the profiling queries"},
       {"t": "Checks", "at": "the checks, the thresholds"},
       {"t": "Thresholds", "at": "the thresholds"},
       {"t": "Rule register", "at": "the rule register"},
       {"t": "Known exceptions", "b": "Each part with an owner", "s": "green", "at": "the known exceptions"}]},
     {"kind": "cards", "heading": "Synthetic: a retail chain after a refit", "start": "One synthetic example", "items": [
       {"t": "Removed air-handling units", "b": "Planned jobs kept appearing", "s": "red", "at": "air-handling units that had been removed"},
       {"t": "Jobs closed as not found", "b": "Pattern found within one quarter", "s": "amber", "at": "jobs closed as not found"},
       {"t": "Every project is a small migration", "b": "Hand it over like one", "s": "green", "at": "every project that changes a building"}]}]}},

 {"id": "08", "chapter": "Three Takeaways", "bar": "Takeaways", "narration":
  "Let's bring it together. Profile before you map. Reconcile in three layers. And hand the same checks to the people who'll run them every month. "
  "The voice in this video is synthetic, and every example is invented.",
  "visual": {"kind": "check", "heading": "Three Takeaways", "items": [
     {"t": "Profile before you map", "at": "Profile before you map"},
     {"t": "Reconcile in three layers", "at": "Reconcile in three layers"},
     {"t": "Hand the checks to the owner", "at": "hand the same checks"}]}},

 end_sec("BSAD", 5, "with the worked tables, three synthetic scenarios and a checklist"),
]
