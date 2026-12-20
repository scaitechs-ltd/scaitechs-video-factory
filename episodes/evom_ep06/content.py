# IBM Maximo 7.6.1.2 to MRI Evolution Migration Guide, Episode 6: Issues, Pitfalls and Lessons Learned. Narration = captions.
# Source: EVOM Episode 6 article v3.0 and long-video script v2.0 (scaitechs.com, Insights).
# Presenter-free narration; challenger questions are spoken by the narrator and shown as a card.
# Every lesson is a generic industry pattern; every example is synthetic.
import series_cafm_extra as cx
from series_cafm_extra import title_sec, end_sec
from series_evom import meta, cards

cx.SERIES["EVOM"]["label"] = "IBM Maximo 7.6.1.2 to MRI Evolution Migration Guide"
cx.TITLES["EVOM"][7] = "Archiving the Data Left Behind and Retiring IBM Maximo 7.6.1.2"


def q(text, anchor):
    return cards("A Question We Often Hear", [(text, "", anchor, "amber")], cols=1, start=anchor)


EP = meta(6, "The issues that recur when moving from IBM Maximo 7.6.1.2 to MRI Evolution, and how to spot each one early: load and mapping failures, "
             "the day-one planned maintenance flood, spreadsheets, characters and zeros, hierarchies, frequencies and time, people and process, "
             "twelve lessons with a triage model, and a pre-cutover checklist.")
EP.update({"name": "EVOM_Ep06_v2.0", "narration": "EVOM_Ep06_Narration_v2.0", "version": "2.0", "date": "20 December 2026",
           "source": "EVOM Episode 6 article v3.0 'Issues, Pitfalls and Lessons Learned' and long-video script v2.0 (scaitechs.com, Insights)"})
EP["sections"] = [
 title_sec("EVOM", 6),
 {"id": "01", "chapter": "Not Just a Data Move", "bar": "Not just a data move", "narration":
  "Most migration problems aren't new. They're the same dozen issues, arriving in a different order. "
  "Today we'll name them, and show how to spot each one before it reaches your users. "
  "Maximo is a general enterprise asset management platform, with deep purchasing, inventory and classification. "
  "MRI Evolution is a CAFM platform, centred on buildings, help desk, planned maintenance and service delivery. "
  "So moving between them is a remodelling exercise as well as a data move. Structures that are natural in one are approximations in the other. "
  "Almost every recurring issue falls into one of four families. Model mismatch. Data quality. Load mechanics. And people and process. "
  "Every issue in this episode is a generic industry pattern, and every example is synthetic.",
  "visual": {"kind": "cards", "heading": "Four Families of Issues", "cols": 2, "items": [
     {"t": "Model mismatch", "b": "EAM structures approximated in a CAFM model", "s": "blue", "at": "Model mismatch"},
     {"t": "Data quality", "b": "", "at": "Data quality."},
     {"t": "Load mechanics", "b": "", "at": "Load mechanics"},
     {"t": "People and process", "b": "", "s": "amber", "at": "And people and process"}]}},
 {"id": "02", "chapter": "Load and Mapping Failures", "bar": "Load and mapping", "narration":
  "Start with the failures you see during loads. The loader rejects records for unknown references. "
  "Usually, reference data was loaded in the wrong order, or is missing in one environment. Load in waves, and make a reference parity check an entry criterion for every wave. "
  "Asset attributes go missing, because some classification attributes have no target field. "
  "Check attribute coverage, and agree for each one: map it, move it to a notes field by rule, or archive it. "
  "Buildings appear twice, because the same building was held under different codes or sites. "
  "Find candidates with a simple query on normalised descriptions, and merge them in the source before the load. "
  "One detail catches people out: Maximo has no built-in building type. Buildings are usually operating locations, identified by classification or by their place in the hierarchy. "
  "Agree that rule first. "
  "And financial totals don't match. The usual suspects are purchase order revisions, partial receipts, tax, currency and rounding. "
  "Agree those rules before the first financial check. "
  "Two more belong in this family. Attachments arrive without their links, because documents were copied but the records they belong to were not. "
  "Build a manifest of every link, and decide per document type whether it migrates or goes to the archive. "
  "And jobs arrive with the wrong supplier or trade, because a many-to-one mapping had no default rule. Review every mapping with its data owner. "
  "A question we often hear: which of these hurts most after go-live? "
  "None of them. The one that hurts most is the next one.",
  "visual": {"kind": "multi", "scenes": [
     cards("Load and Mapping Failures", [
       ("Unknown references", "Load in waves; parity check per wave", "rejects records for unknown references", "red"),
       ("Missing attributes", "Map, note by rule, or archive", "Asset attributes go missing"),
       ("Duplicate buildings", "Merge in the source; agree the building rule", "Buildings appear twice", "amber"),
       ("Financial totals differ", "Revisions · receipts · tax · currency · rounding", "financial totals don't match"),
       ("Attachments without links", "A manifest of every link", "Attachments arrive without their links"),
       ("Wrong supplier or trade", "Review every mapping with its owner", "jobs arrive with the wrong supplier")],
       cols=3, end="A question we often hear"),
     q("Which of these hurts most after go-live?", "A question we often hear")]}},
 {"id": "03", "chapter": "The Day-One Flood", "bar": "Day-one flood", "narration":
  "Planned maintenance generates a flood of overdue tasks on the first morning. "
  "It happens when last-done and next-due dates aren't carried, or when schedules were already overdue in the old system. "
  "In a synthetic retail chain example, schedules moved with their frequencies and last completion dates, but not their next due dates. "
  "The target calculated them from the last completion. Many schedules hadn't been completed for months because of an old backlog. "
  "The first generation run created several thousand overdue tasks, and the help desk spent a week closing them. "
  "One query on the source predicts it. Count active schedules with no next date, schedules overdue by more than thirty days, and schedules that have never run. "
  "Then decide, with the planning lead, schedule by schedule: reset the due date, create one catch-up task, or deactivate it. "
  "A question we often hear: couldn't we just switch planned maintenance off for the first week? "
  "You could, but statutory inspections don't pause for a migration. Pilot the generation two weeks early instead, and look at what it produces for the first four weeks.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "window", "title": "Flood-risk query on the source (synthetic)", "end": "A question we often hear", "rows": [
       {"t": "Synthetic: a retail chain", "b": "Next due dates not carried; several thousand overdue tasks on Monday", "s": "red", "at": "a synthetic retail chain"},
       {"t": "No next date", "b": "Active schedules with no next date", "at": "Count active schedules with no next date"},
       {"t": "Overdue more than 30 days", "b": "Already overdue in the old system", "s": "amber", "at": "overdue by more than thirty days"},
       {"t": "Never run", "b": "Schedules that have never run", "at": "schedules that have never run"}],
      "side": [{"t": "Decide schedule by schedule", "b": "Reset · one catch-up task · deactivate", "s": "green", "at": "schedule by schedule"}]},
     q("Couldn't we just switch planned maintenance off for the first week?", "A question we often hear")]}},
 {"id": "04", "chapter": "Spreadsheets, Characters and Zeros", "bar": "Spreadsheets and characters", "narration":
  "Spreadsheets are the quietest source of damage. Open a load file, save it, and leading zeros disappear. "
  "Long numeric codes turn into scientific notation. Codes that look like dates become dates. "
  "In a synthetic example, a planner added asset types by hand in a spreadsheet. Saving it changed about one asset code in eight. The load succeeded. "
  "Reconciliation found hundreds of assets that matched nothing in the source. "
  "The fix was simple and permanent: mapping tables live in the staging database, files are generated and validated by script, and nobody edits a load file by hand. "
  "Characters are next. Accented names, currency symbols, curly quotes pasted from email, and line breaks inside descriptions. "
  "They're not wrong in the source. They break when a file is saved in the wrong encoding, or split on the wrong delimiter. "
  "Use UTF-8 end to end, and test the risky records on purpose. "
  "And check text length. If a target field is shorter than the Maximo long description, agree a truncation rule, with a pointer to the full text in the archive.",
  "visual": {"kind": "cards", "heading": "Spreadsheets, Characters and Zeros", "cols": 3, "items": [
     {"t": "000417 → 417", "b": "Leading zeros disappear", "s": "red", "at": "leading zeros disappear"},
     {"t": "1.23457E+16", "b": "Long codes in scientific notation", "s": "red", "at": "scientific notation"},
     {"t": "Synthetic: one code in eight changed", "b": "Hand-edited spreadsheet; the load still succeeded", "s": "amber", "at": "a planner added asset types by hand"},
     {"t": "Generated files only", "b": "Mapping tables in staging; nobody edits a load file", "s": "green", "at": "The fix was simple and permanent"},
     {"t": "UTF-8 end to end", "b": "Accents, symbols, curly quotes, line breaks", "s": "blue", "at": "Use UTF-8 end to end"},
     {"t": "Text length", "b": "A truncation rule, full text in the archive", "at": "check text length"}]}},
 {"id": "05", "chapter": "Hierarchies, Frequencies and Time", "bar": "Hierarchies and time", "narration":
  "Model mismatch shows up most in hierarchies. Maximo location systems can be deeper or shallower than a building, floor and room model. "
  "Agree the level mapping before anyone builds a template, then reconcile per target level. "
  "Frequencies need an explicit unit mapping, and meter-based schedules need their own treatment. "
  "A schedule driven by running hours isn't a monthly schedule, whatever the spreadsheet says. "
  "Then time. If the source and target store different time zones, or summer time is applied twice, every date moves by an hour for half the year. "
  "Test a record created just after midnight on the night the clocks change. "
  "A question we often hear: how do we catch wrong value mappings, like the wrong trade on a job? "
  "Look at the distribution of every mapped value, and especially at the catch-all values. A large \"other\" bucket is a mapping nobody finished.",
  "visual": {"kind": "multi", "scenes": [
     cards("Hierarchies, Frequencies and Time", [
       ("Hierarchy levels", "Map levels to building, floor, room; reconcile per level", "Model mismatch shows up most in hierarchies", "blue"),
       ("Frequency units", "Explicit unit map; meter-based schedules apart", "Frequencies need an explicit unit mapping"),
       ("Time zones and summer time", "Test the night the clocks change", "Then time.", "amber")],
       end="A question we often hear"),
     cards("A Question We Often Hear", [
       ("How do we catch wrong value mappings?", "", "A question we often hear", "amber"),
       ("Check every distribution", "A large 'other' bucket is unfinished mapping", "Look at the distribution", "green")],
       cols=1, start="A question we often hear")]}},
 {"id": "06", "chapter": "People and Process", "bar": "People and process", "narration":
  "Some of the hardest issues aren't technical at all. They're about who decided, who owns it, and whether anyone told the users. "
  "Source and target teams disagree on totals, because they keep separate spreadsheets with different cut-off times. Use one reconciliation area, with snapshots at agreed times. "
  "Access to the hosted target is limited. Agree exports in the contract, and pre-approve read-only queries. "
  "Data changes during the freeze, because someone works in the old system just this once. Combine a technical freeze with a business freeze calendar. "
  "And the cutover overruns, because nobody timed it end to end. "
  "In a synthetic college estate example, the asset owner, the outsourced CAFM provider and the migration partner each assumed someone else was cleansing supplier records. "
  "The first dry run loaded duplicates nobody approved. A RACI per object and per step, signed before mapping starts, would have prevented it. "
  "Users report missing records after go-live, when the records were excluded on purpose. "
  "Publish the scope rules before go-live, and keep the exclusion register searchable.",
  "visual": {"kind": "window", "title": "People and process issues (synthetic)", "rows": [
     {"t": "Teams disagree on totals", "b": "One reconciliation area, agreed snapshots", "at": "Source and target teams disagree"},
     {"t": "Limited target access", "b": "Exports in the contract; pre-approved queries", "at": "Access to the hosted target is limited"},
     {"t": "Changes during the freeze · cutover overruns", "b": "Business freeze calendar; time it end to end", "s": "amber", "at": "Data changes during the freeze"},
     {"t": "Synthetic: a college estate", "b": "Three organisations, no owner for supplier cleansing", "s": "red", "at": "a synthetic college estate"},
     {"t": "Missing records after go-live", "b": "Publish scope rules; searchable exclusion register", "s": "green", "at": "Users report missing records"}],
   "side": [{"t": "A signed RACI", "b": "Per object and per step, before mapping", "s": "green", "at": "A RACI per object"}]}},
 {"id": "07", "chapter": "Twelve Lessons", "bar": "Twelve lessons", "narration":
  "Twelve lessons recur. Get the target data dictionary and loader templates for your exact version before mapping starts. "
  "Build the staging and reconciliation area first. Keep exclusion keys, not just counts. Preserve the Maximo code on every migrated record. "
  "Pilot planned maintenance generation before go-live. Tell users about the scope rules. Archive and validate history before the old licence ends. "
  "Agree financial rules before the first financial check. Never let a spreadsheet touch a load file. "
  "Rehearse the cutover with a stopwatch: the first rehearsal finds problems, the second proves the fixes, the third proves the timing. "
  "Treat every mapping as a decision with an owner. And plan hypercare as part of the migration, with daily triage for the first month. "
  "A question we often hear: how do we decide what blocks go-live? "
  "Three questions. Does it stop statutory or safety-critical work? Then it blocks. Does it change a financial total? Then it's major. Otherwise, fix it in hypercare.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "check", "heading": "Twelve Lessons", "end": "A question we often hear", "items": [
       {"t": "Target dictionary and templates first", "at": "Get the target data dictionary"},
       {"t": "Staging and reconciliation first", "at": "Build the staging and reconciliation area first"},
       {"t": "Exclusion keys, not counts", "at": "Keep exclusion keys"},
       {"t": "Preserve the Maximo code", "at": "Preserve the Maximo code"},
       {"t": "Pilot PPM generation", "at": "Pilot planned maintenance generation"},
       {"t": "Tell users the scope rules", "at": "Tell users about the scope rules"},
       {"t": "Archive before the licence ends", "at": "Archive and validate history"},
       {"t": "Financial rules agreed early", "at": "Agree financial rules"},
       {"t": "No spreadsheet on a load file", "at": "Never let a spreadsheet touch"},
       {"t": "Three timed rehearsals", "at": "Rehearse the cutover with a stopwatch"},
       {"t": "Every mapping has an owner", "at": "Treat every mapping as a decision"},
       {"t": "Hypercare with daily triage", "at": "plan hypercare"}]},
     cards("A Question We Often Hear", [
       ("How do we decide what blocks go-live?", "", "A question we often hear", "amber"),
       ("Stops statutory or safety work?", "Blocking", "Then it blocks", "red"),
       ("Changes a financial total?", "Major", "Then it's major", "amber"),
       ("Otherwise", "Minor: fix in hypercare", "fix it in hypercare", "green")],
       cols=2, start="A question we often hear")]}},
 {"id": "08", "chapter": "Pre-Cutover Checklist", "bar": "Checklist", "narration":
  "Here's the short list we'd want ticked before cutover. "
  "Reference parity in every environment. Overdue schedules decided one by one. Duplicate buildings merged. Financial rules agreed. Scope rules published. "
  "UTF-8 end to end, and no hand-edited load files. Hierarchy levels, frequency units and time zones agreed. "
  "A signed RACI, a decision log and a freeze calendar. A timed rehearsal. And a hypercare team ready on day one. "
  "A question we often hear: and if we're already late? "
  "Then cut scope, not checks. A smaller, reconciled go-live beats a bigger one that nobody can prove.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "check", "heading": "Pre-Cutover Checklist", "end": "A question we often hear", "items": [
       {"t": "Reference parity everywhere", "at": "Reference parity in every environment"},
       {"t": "Overdue schedules decided", "at": "Overdue schedules decided"},
       {"t": "Duplicate buildings merged", "at": "Duplicate buildings merged"},
       {"t": "Financial and scope rules", "at": "Financial rules agreed"},
       {"t": "UTF-8, no hand-edited files", "at": "UTF-8 end to end, and no hand-edited"},
       {"t": "Levels, units and time zones", "at": "Hierarchy levels, frequency units"},
       {"t": "RACI, decision log, freeze calendar", "at": "A signed RACI"},
       {"t": "Timed rehearsal · hypercare ready", "at": "A timed rehearsal"}]},
     cards("A Question We Often Hear", [
       ("And if we're already late?", "", "A question we often hear", "amber"),
       ("Cut scope, not checks", "A smaller, reconciled go-live", "Then cut scope, not checks", "green")],
       cols=1, start="A question we often hear")]}},
 {"id": "09", "chapter": "Three Takeaways", "bar": "Takeaways", "narration":
  "Remodel, don't copy. Predict day one from the source data. And give every decision an owner. "
  "The voice in this video is synthetic, every example is invented, and the lessons are generic industry patterns.",
  "visual": {"kind": "check", "heading": "Three Takeaways", "items": [
     {"t": "Remodel, don't copy", "at": "Remodel, don't copy"},
     {"t": "Predict day one from the source", "at": "Predict day one"},
     {"t": "Every decision has an owner", "at": "give every decision an owner"}]}},
 end_sec("EVOM", 6, "with the early-warning queries"),
]
