# IBM Maximo 7.6 to MRI Evolution Migration Guide, Episode 6: Issues, Pitfalls and Lessons Learned.
from series_cafm_extra import title_sec, end_sec
from series_evom import meta, cards

EP = meta(6, "The data, mapping, process and organisation issues that recur in cross-platform EAM to CAFM migrations, how to prevent each one, and seven lessons learned.")
EP["sections"] = [
 title_sec("EVOM", 6),
 {"id": "01", "chapter": "Load and Mapping Failures", "bar": "Load failures", "narration":
  "Start with the failures that show up during loads. "
  "The loader rejects records for unknown references: reference data was loaded in the wrong order, or is missing in one environment. Load in waves, and check reference data parity before each wave. "
  "Asset attributes go missing: some classification attributes had no target field. Check attribute coverage, and agree a notes-field or archive rule. "
  "Buildings appear twice: the same building was held under different Maximo codes or sites. Merge duplicates before the load. "
  "And financial totals do not match, because of purchase order revisions, partial receipts, currency or tax. Use the current revision, agree the outstanding-value logic, and keep the currency per line.",
  "visual": cards("Load and Mapping Failures", [
     ("Unknown references", "Waves plus parity checks", "The loader rejects records", "red"),
     ("Lost attributes", "Coverage check; agreed rule", "Asset attributes go missing", "amber"),
     ("Duplicated buildings", "Merge before the load", "Buildings appear twice"),
     ("Totals do not match", "Current revision; agreed logic", "financial totals do not match", "blue")], cols=2)},
 {"id": "02", "chapter": "Day-One Surprises", "bar": "Day one", "narration":
  "Then there are the day-one surprises. "
  "Planned maintenance generates a flood of overdue tasks, because last-done and next-due dates were not carried. Carry them, and run a pilot generation before go-live. "
  "Users report missing records that were in fact excluded on purpose. Publish the scope rules to users before go-live, and keep the exclusion register searchable. "
  "Characters are corrupted in descriptions after a spreadsheet round trip. Use UTF-8 end to end. "
  "And leading zeros disappear from codes. Treat codes as text, and check their length after every manual step.",
  "visual": cards("Day-One Surprises", [
     ("Overdue-work flood", "Carry dates; pilot generation", "a flood of overdue tasks", "red"),
     ("Missing records", "Publish scope rules first", "Users report missing records", "amber"),
     ("Corrupted characters", "UTF-8 end to end", "Characters are corrupted"),
     ("Lost leading zeros", "Codes as text; length checks", "leading zeros disappear", "blue")], cols=2)},
 {"id": "03", "chapter": "Process and Organisation", "bar": "Process issues", "narration":
  "Some issues are about people and process. "
  "Source and target teams disagree on totals, because they keep separate spreadsheets with different cut-off times. Use one reconciliation area, and snapshot both sides at agreed times. "
  "Limited access to the live target blocks checks. Contract for exports, and pre-approve read-only queries. "
  "Scope keeps growing as later phases arrive. Parameterise the extraction, with a ledger per phase. "
  "And different organisations each assume another owns a step. Agree a RACI per object and per step, and treat the shared ledger as the agreement between teams.",
  "visual": cards("Process and Organisation", [
     ("Teams disagree on totals", "One area, agreed snapshots", "Source and target teams disagree", "amber"),
     ("Target access blocked", "Exports and approved queries", "Limited access to the live target"),
     ("Scope keeps growing", "A ledger per phase", "Scope keeps growing"),
     ("Ownership gaps", "A RACI per object and step", "Agree a RACI per object", "green")], cols=2)},
 {"id": "04", "chapter": "Seven Lessons", "bar": "Lessons", "narration":
  "Seven lessons recur. "
  "Get the target data dictionary and loader templates for your exact version before mapping starts. "
  "Build the staging and reconciliation area first; it pays back from the first dry run. "
  "Keep exclusion keys, not just counts. "
  "Preserve the source code on every migrated record. "
  "Pilot planned maintenance generation before go-live. "
  "Tell end users about the scope rules before go-live. "
  "And archive and validate the history before the IBM Maximo 7.6 licence ends.",
  "visual": {"kind": "check", "heading": "Seven Lessons", "items": [
     {"t": "Data dictionary and templates first", "at": "Get the target data dictionary"},
     {"t": "Build the staging area first", "at": "Build the staging and reconciliation area first"},
     {"t": "Keep exclusion keys", "at": "Keep exclusion keys"},
     {"t": "Preserve the source code", "at": "Preserve the source code"},
     {"t": "Pilot PPM generation", "at": "Pilot planned maintenance generation"},
     {"t": "Publish scope rules to users", "at": "Tell end users about the scope rules"},
     {"t": "Archive before the licence ends", "at": "archive and validate the history"}]}},
 end_sec("EVOM", 6),
]
