# IBM Maximo 7.6.1.2 to MRI Evolution Migration Guide, Episode 5: Reconciliation Framework and Checks. Narration = captions.
# Source: EVOM Episode 5 article v3.0 and long-video script v2.0 (scaitechs.com, Insights).
# Presenter-free narration; challenger questions are spoken by the narrator and shown as a card. Synthetic examples only.
import series_cafm_extra as cx
from series_cafm_extra import title_sec, end_sec
from series_evom import meta, cards

cx.SERIES["EVOM"]["label"] = "IBM Maximo 7.6.1.2 to MRI Evolution Migration Guide"
cx.TITLES["EVOM"][7] = "Archiving the Data Left Behind and Retiring IBM Maximo 7.6.1.2"


def q(text, anchor):
    return cards("A Question We Often Hear", [(text, "", anchor, "amber")], cols=1, start=anchor)


EP = meta(5, "How to prove an IBM Maximo 7.6.1.2 to MRI Evolution migration worked: why row counts lie, one ledger with five equations, reconciliation in three directions, "
             "a twelve-check catalogue, SQL patterns on the Maximo side, auditable evidence without database access, the load exception register and the sign-off checklist.")
EP.update({"name": "EVOM_Ep05_v2.0", "narration": "EVOM_Ep05_Narration_v2.0", "version": "2.0", "date": "20 December 2026",
           "source": "EVOM Episode 5 article v3.0 'Reconciliation Framework and Checks' and long-video script v2.0 (scaitechs.com, Insights)"})
EP["sections"] = [
 title_sec("EVOM", 5),
 {"id": "01", "chapter": "Why Row Counts Lie", "bar": "Why counts lie", "narration":
  "Here's a number that means nothing: ten thousand rows out, ten thousand rows in. It looks like success. "
  "It can hide two hundred wrong records, balanced by two hundred duplicates. "
  "A move from Maximo 7.6.1.2 to MRI Evolution is almost always selective. Years of closed work, paid invoices and inactive assets stay behind. "
  "So reconciliation has to prove three things at once. Everything in scope arrived, with the right content. "
  "Nothing out of scope arrived, and nothing arrived twice. And everything left behind is accounted for, by rule. "
  "A question we often hear: isn't that just three different counts? "
  "It's one ledger, where every record has exactly one destination. Then the totals close by construction, and any difference has a name and an owner.",
  "visual": {"kind": "multi", "scenes": [
     cards("Why Row Counts Lie", [
       ("Source 10,000 = Target 10,000", "Looks like success", "ten thousand rows out", "blue"),
       ("200 missing + 200 duplicates", "Hidden by a balanced count", "two hundred wrong records", "red"),
       ("Prove three things", "Everything in scope arrived · nothing extra · everything left behind accounted for", "prove three things at once", "green")],
       end="A question we often hear"),
     q("Isn't that just three different counts?", "A question we often hear")]}},
 {"id": "02", "chapter": "Five Ledger Equations", "bar": "Five equations", "narration":
  "The ledger rests on five equations, checked per object, per scope unit and per dry run. Financial objects are checked by count and by value. "
  "E1: the source total equals what is in scope plus what is excluded by rule. "
  "E2: what is in scope equals what was extracted plus what a quality gate rejected. "
  "E3: what was extracted equals what was loaded plus the load exceptions. "
  "E4: what was loaded equals what is verified in the target plus the defects found after loading. "
  "And E5: everything in Maximo at the final freeze is archived, each record tagged with its bucket. "
  "Here's a synthetic example. A university campus has about forty-eight thousand work orders. Most are history or closed. Just over two thousand are in scope. "
  "Fourteen fail a quality gate, nine fail the load, and two load with the wrong status. "
  "Every equation closes, so the dry run passes the ledger, and the steering group can see exactly which twenty-five records need action, and who owns them. "
  "Keep the ledger in a small table in the staging area, not in spreadsheets. One column matters more than it looks: the evidence reference. "
  "It says which query or which export produced each number. That's what turns a number into audit evidence. "
  "A question we often hear: and if an equation doesn't close? "
  "Variance is allowed. Unexplained variance is not. Every difference gets a reason, an owner and a date.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "check", "heading": "Five Ledger Equations", "end": "Here's a synthetic example", "items": [
       {"t": "E1  Source = in scope + excluded by rule", "at": "E1:"},
       {"t": "E2  In scope = extracted + rejected by a gate", "at": "E2:"},
       {"t": "E3  Extracted = loaded + load exceptions", "at": "E3:"},
       {"t": "E4  Loaded = verified + post-load defects", "at": "E4:"},
       {"t": "E5  Everything at final freeze is archived, by bucket", "at": "And E5:"}]},
     cards("Synthetic Example: a University Campus", [
       ("About 48,000 work orders", "Just over 2,000 in scope", "A university campus", "blue"),
       ("14 + 9 + 2", "Gate rejects · load failures · wrong status", "Fourteen fail a quality gate", "amber"),
       ("25 records, each with an owner", "Every equation closes", "Every equation closes", "green"),
       ("Evidence reference column", "Which query or export produced each number", "the evidence reference", "green")],
       cols=2, start="Here's a synthetic example", end="A question we often hear"),
     q("And if an equation doesn't close?", "A question we often hear")]}},
 {"id": "03", "chapter": "Three Directions", "bar": "Three directions", "narration":
  "Reconcile in three directions. Source to target: did every in-scope record arrive, with the right content? "
  "Target to source: did anything arrive that shouldn't, or arrive twice? And exclusion to archive: is every excluded record in the archive? "
  "All three directions depend on one decision: keep the original Maximo code on every migrated record. "
  "Agree which MRI Evolution field holds it for each object, make it mandatory in the load templates, and never let anyone edit it after go-live. "
  "With that key, missing records, records without a code, and codes loaded twice are each one short query.",
  "visual": {"kind": "flow", "heading": "Reconcile in Three Directions", "nodes": [
     {"t": "Source → Target", "b": "Every in-scope record arrived, right content", "s": "blue", "at": "Source to target"},
     {"t": "Target → Source", "b": "Nothing extra, nothing twice", "at": "Target to source"},
     {"t": "Excluded → Archive", "b": "Every excluded record archived", "at": "exclusion to archive"},
     {"t": "The Maximo code", "b": "Mandatory, never edited after go-live", "s": "green", "at": "keep the original Maximo code"}]}},
 {"id": "04", "chapter": "The Check Catalogue", "bar": "Check catalogue", "narration":
  "The check catalogue turns the equations into twelve tests a steering group can follow. Counts per object and scope unit. Status distributions, after mapping. "
  "Open purchase order and invoice values, equal to the penny. Field fingerprints on every mapped field. Location counts per building and per level. "
  "Every asset in its expected place. Attribute coverage. Planned maintenance schedules, with no burst of overdue work in the first run. "
  "No reference pointing to a dummy or missing record. No Maximo code loaded twice. "
  "Then the people tests: engineers can see and action their work, and the agreed management reports give the same totals on both sides. "
  "Automate the first ten from the very first dry run. Add the user tests once the target configuration is stable. "
  "And on the cutover weekend, run counts, financial values, orphans and duplicates first. They're fast, and they decide go or no-go. "
  "A question we often hear: why fingerprints, if the counts already match? "
  "Because a count proves a record exists. A fingerprint proves what's inside it.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "check", "heading": "Twelve Checks", "end": "Automate the first ten", "items": [
       {"t": "Counts per object and scope unit", "at": "Counts per object"},
       {"t": "Status distributions", "at": "Status distributions"},
       {"t": "Financial values to the penny", "at": "equal to the penny"},
       {"t": "Field fingerprints", "at": "Field fingerprints"},
       {"t": "Locations per building and level", "at": "Location counts per building"},
       {"t": "Assets in place · attribute coverage", "at": "Every asset in its expected place"},
       {"t": "No overdue burst in PPM", "at": "Planned maintenance schedules"},
       {"t": "No orphans · no duplicates", "at": "No reference pointing"},
       {"t": "People tests: engineers and reports", "at": "the people tests"}]},
     cards("When to Run Them", [
       ("Every dry run", "The first ten, automated", "Automate the first ten", "blue"),
       ("Once configuration is stable", "The user tests", "Add the user tests"),
       ("Cutover weekend first", "Counts · values · orphans · duplicates", "on the cutover weekend", "green")],
       start="Automate the first ten", end="A question we often hear"),
     q("Why fingerprints, if the counts already match?", "A question we often hear")]}},
 {"id": "05", "chapter": "SQL on the Maximo Side", "bar": "SQL on Maximo", "narration":
  "On the Maximo side, three patterns do most of the work. First, a view that puts every work order in a bucket: excluded as history, excluded by status, or in scope. "
  "Status synonyms can exist at global, organisation and site level, so the view always picks the most specific one before testing the internal value. "
  "Because the extract and the ledger both read this same view, they can't drift apart. "
  "Second, an insert that writes the key of every excluded record into the exclusion register. Keys, not counts. "
  "Keys let you prove the archive is complete, and answer the first user who asks where their job has gone. "
  "Third, the outstanding value of open purchase orders, by site and currency. Join lines to the current revision only, or values are counted twice. "
  "Filter on the internal status as well as the history flag. And guard against lines received above their cost, which would otherwise subtract value. "
  "In one synthetic case, a housing association found a difference of thirty-seven pence. "
  "The source held line costs to four decimal places, and the target rounded each line before summing. The fix was a written rule: round per line, then sum. "
  "Agree rounding, tax and currency rules before the first financial check, not after it fails. "
  "A question we often hear: does this SQL work on DB2 and ORACLE too? "
  "The patterns are written for SQL SERVER. The article has a translation table for DB2 and ORACLE. "
  "Watch the null trap: on ORACLE an empty string is null, so wrap every field before you concatenate or hash it.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "window", "title": "SQL SERVER patterns on a read-only copy (synthetic)", "end": "A question we often hear", "rows": [
       {"t": "1. Bucket view", "b": "History · excluded by status · in scope; most specific synonym first", "s": "blue", "at": "a view that puts every work order in a bucket"},
       {"t": "2. Exclusion keys insert", "b": "Keys, not counts", "s": "green", "at": "an insert that writes the key"},
       {"t": "3. Open purchase order value", "b": "Current revision · internal status and history flag · over-receipt guard", "at": "the outstanding value of open purchase orders"},
       {"t": "Synthetic: a housing association", "b": "A difference of 0.37: round per line, then sum", "s": "amber", "at": "a housing association"}],
      "side": [{"t": "Extract and ledger share one view", "b": "They can't drift apart", "at": "they can't drift apart"},
               {"t": "Agree rounding, tax and currency", "b": "Before the first financial check", "s": "amber", "at": "Agree rounding"}]},
     cards("A Question We Often Hear", [
       ("Does this SQL work on DB2 and ORACLE too?", "", "A question we often hear", "amber"),
       ("Translation table in the article", "Written for SQL SERVER", "The patterns are written for SQL SERVER", "blue"),
       ("The null trap on ORACLE", "Empty string is null: wrap before concatenating or hashing", "Watch the null trap", "red")],
       cols=1, start="A question we often hear")]}},
 {"id": "06", "chapter": "No Database Access? Still Auditable", "bar": "No database access", "narration":
  "Now the side you often can't query. MRI Evolution is commonly delivered as a hosted service, so direct database access isn't something to assume. "
  "Where read access exists, run the same counts and totals directly. Where it doesn't, reconcile from the target's own exports. "
  "List views and reports can be exported as CSV or Excel, then loaded into the staging area and checked with the same queries. "
  "The key is reproducibility. For every export, record the screen or report, its filters and columns, who ran it and when, the row count and a file checksum. "
  "Save the view definition itself, so the same export can be produced again in the next dry run. "
  "In a synthetic ferry port example, the team had no database access at all. They built twelve saved views, one per check, exported them after every dry run, and kept a manifest. "
  "Internal audit accepted it, because every number in the sign-off pack could be regenerated from a named, stored export.",
  "visual": {"kind": "window", "title": "Export manifest (synthetic)", "rows": [
     {"t": "Direct read-only query", "b": "Where read access exists", "s": "blue", "at": "Where read access exists"},
     {"t": "Saved list view or report export", "b": "CSV or Excel, into staging, same queries", "at": "reconcile from the target's own exports"},
     {"t": "Manifest per export", "b": "Screen · filters · columns · who and when · row count · checksum", "s": "green", "at": "For every export, record"},
     {"t": "Save the view definition", "b": "The same export again next dry run", "at": "Save the view definition"},
     {"t": "Synthetic: a ferry port", "b": "Twelve saved views, one per check; audit accepted", "s": "amber", "at": "a synthetic ferry port"}],
   "side": [{"t": "Reproducibility", "b": "Every number regenerated from a stored export", "s": "green", "at": "The key is reproducibility"}]}},
 {"id": "07", "chapter": "The Load Exception Register", "bar": "Load exceptions", "narration":
  "Every record that fails to load gets an entry in the load exception register. The run, wave and file. The record key. "
  "The error, the root cause, the severity, the resolution, the outcome and a named owner. "
  "For example, an asset rejected because its type is missing turns out to be a classification with no value mapping. "
  "The mapping is added, the record is reloaded, and the entry is closed. "
  "One rule keeps the ledger honest. If an exception is closed as \"excluded by a new rule\", that rule gets a number and is applied in the next dry run, so equation one still closes. "
  "In a synthetic leisure trust example, counts matched perfectly. Fingerprints didn't. "
  "A re-run batch had loaded a hundred and fifty-five duplicates, and the same number of records with line breaks had been rejected into a log nobody read. "
  "Two faults, one balanced count.",
  "visual": {"kind": "flow", "heading": "Load Exception Life Cycle", "band": {"t": "Synthetic: a leisure trust · counts matched, 310 fingerprints did not", "at": "a synthetic leisure trust"}, "nodes": [
     {"t": "Open", "b": "Run · wave · file · key · error · owner", "s": "blue", "at": "gets an entry in the load exception register"},
     {"t": "Analysed", "b": "Root cause: no value mapping", "at": "turns out to be a classification"},
     {"t": "Fix agreed", "b": "Mapping added", "at": "The mapping is added"},
     {"t": "Retested", "b": "Record reloaded", "at": "the record is reloaded"},
     {"t": "Closed", "b": "A new rule gets a number", "s": "green", "at": "One rule keeps the ledger honest"}]}},
 {"id": "08", "chapter": "Sign-Off Checklist", "bar": "Checklist", "narration":
  "Let's bring it together. Here's what we'd want signed before the cutover. "
  "Scope rules numbered and approved. Bucket views shared by the extract and the ledger. Exclusion keys stored. The Maximo code mandatory on every target object. "
  "Status mappings keyed on internal values. Rounding, tax and currency rules agreed. An export manifest for every target export. "
  "A load exception register with owners. Checks automated from the first dry run. And a sign-off model agreed with the steering group before anyone needs it. "
  "A question we often hear: if I could only keep one habit? "
  "Keep the keys. Every check in this episode depends on knowing exactly which record went where.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "check", "heading": "Sign-Off Checklist", "end": "A question we often hear", "items": [
       {"t": "Scope rules numbered and approved", "at": "Scope rules numbered"},
       {"t": "Shared bucket views", "at": "Bucket views shared"},
       {"t": "Exclusion keys stored", "at": "Exclusion keys stored"},
       {"t": "Maximo code mandatory", "at": "The Maximo code mandatory"},
       {"t": "Status maps on internal values", "at": "Status mappings keyed"},
       {"t": "Rounding, tax and currency agreed", "at": "Rounding, tax and currency rules agreed"},
       {"t": "Export manifest", "at": "An export manifest"},
       {"t": "Load exception register with owners", "at": "A load exception register with owners"},
       {"t": "Checks automated · sign-off model agreed", "at": "Checks automated"}]},
     cards("A Question We Often Hear", [
       ("If I could only keep one habit?", "", "A question we often hear", "amber"),
       ("Keep the keys", "Every check depends on which record went where", "Keep the keys", "green")],
       cols=1, start="A question we often hear")]}},
 {"id": "09", "chapter": "Three Takeaways", "bar": "Takeaways", "narration":
  "One ledger, five equations. Keys, not counts. And evidence anyone can reproduce. "
  "The voice in this video is synthetic, and every example is invented.",
  "visual": {"kind": "check", "heading": "Three Takeaways", "items": [
     {"t": "One ledger, five equations", "at": "One ledger, five equations"},
     {"t": "Keys, not counts", "at": "Keys, not counts"},
     {"t": "Reproducible evidence", "at": "evidence anyone can reproduce"}]}},
 end_sec("EVOM", 5, "with every query from this video and the DB2 and ORACLE translations"),
]
