# IBM Maximo 7.6 to MRI Evolution Migration Guide, Episode 5: Reconciliation Framework and Checks.
from series_cafm_extra import title_sec, end_sec
from series_evom import meta, cards

EP = meta(5, "Five ledger equations, reconciling in both directions, a twelve-point check catalogue, the SQL patterns behind it, checks on the MRI Evolution side, and the load exception register.")
EP["sections"] = [
 title_sec("EVOM", 5),
 {"id": "01", "chapter": "The Ledger Equations", "bar": "Five equations", "narration":
  "Reconciliation rests on five equations, checked per object, per scope unit and per dry run, by count and, for financial objects, by value. "
  "E1: the source total equals what is in scope plus what is excluded by rule. "
  "E2: what is in scope equals what is extracted plus what a quality gate rejected. "
  "E3: what is extracted equals what is loaded plus the load exceptions. "
  "E4: what is loaded equals what is verified in the target plus the defects found after the load. "
  "And E5: everything in the source at freeze is archived, each record tagged with its bucket. "
  "Every equation must close with zero unexplained variance.",
  "visual": cards("Five Equations", [
     ("E1", "Source = In scope + Excluded", "E1: the source total", "blue"),
     ("E2", "In scope = Extracted + Rejected", "E2: what is in scope"),
     ("E3", "Extracted = Loaded + Exceptions", "E3: what is extracted"),
     ("E4", "Loaded = Verified + Defects", "E4: what is loaded"),
     ("E5", "Source at freeze = Archived", "And E5", "green")], cols=3)},
 {"id": "02", "chapter": "Both Directions", "bar": "Both directions", "narration":
  "Reconcile in both directions. "
  "Source to target: did every in-scope record arrive with the right content? Join the extract to a target export on the preserved Maximo code. "
  "Target to source: did anything arrive that should not, or arrive twice? Look for target records with no Maximo code, or with a code used twice. "
  "And exclusion to archive: is every excluded record in the archive?",
  "visual": {"kind": "flow", "heading": "Three Directions of Proof", "nodes": [
     {"t": "Source to target", "b": "Everything arrived, correctly", "s": "blue", "at": "Source to target"},
     {"t": "Target to source", "b": "Nothing extra, nothing twice", "at": "Target to source"},
     {"t": "Exclusion to archive", "b": "Every excluded record kept", "s": "green", "at": "exclusion to archive"}]}},
 {"id": "03", "chapter": "The Check Catalogue", "bar": "Check catalogue", "narration":
  "The check catalogue turns that into twelve tests. "
  "Counts per object and scope unit. Status distributions. Financial totals for open purchase orders and invoices, equal to the penny. "
  "Field fingerprints on every mapped field. Building and location counts per level, and every asset in its expected place. "
  "Attribute coverage. Planned maintenance schedules, with no burst of overdue work in the first run. "
  "No reference pointing to a dummy or missing record, and no Maximo code loaded twice. "
  "Then the people tests: engineers can see and action their work, and the agreed management reports give the same totals on both sides.",
  "visual": {"kind": "check", "heading": "Twelve Checks", "items": [
     {"t": "Counts and status distributions", "at": "Counts per object"},
     {"t": "Financial totals to the penny", "at": "equal to the penny"},
     {"t": "Field fingerprints", "at": "Field fingerprints"},
     {"t": "Hierarchy and asset placement", "at": "Building and location counts"},
     {"t": "Attributes and PPM schedules", "at": "Attribute coverage"},
     {"t": "No dummy references, no duplicates", "at": "No reference pointing to a dummy"},
     {"t": "User and report parity", "at": "the people tests"}]}},
 {"id": "04", "chapter": "SQL Patterns", "bar": "SQL patterns", "narration":
  "On the IBM Maximo 7.6 side, three SQL patterns do most of the work. The full code is in the article. "
  "First, a view that puts every work order in a bucket: excluded as history, excluded by status, or in scope. Status synonyms can exist at global, organisation and site level, so the view always picks the most specific one. Because the extract and the ledger both read the same view, they cannot drift apart. "
  "Second, an insert that writes the keys of every excluded record into the exclusion register. "
  "Third, the outstanding value of open purchase orders, by site and currency, filtered on the internal status, and guarded against lines received above their cost. "
  "Every query labels its own result set, so the output can be read without opening the script.",
  "visual": cards("Three SQL Patterns", [
     ("Bucket view", "Most specific status synonym; one source of truth", "a view that puts every work order in a bucket", "blue"),
     ("Excluded keys", "Into the exclusion register", "an insert that writes the keys"),
     ("Open PO value", "By site and currency, over-receipt guarded", "the outstanding value of open purchase orders", "green")])},
 {"id": "05", "chapter": "The MRI Evolution Side", "bar": "Target checks", "narration":
  "On the MRI Evolution side, run the same counts and totals directly where read access exists. Where it does not, reconcile from the target's own exports, list views or reports saved as CSV or Excel and loaded into the staging area. "
  "Record which method you used. Auditors accept export-based reconciliation when the export can be reproduced and its parameters are recorded.",
  "visual": cards("Reconciling the Target", [
     ("Direct queries", "Where read access exists", "run the same counts and totals directly", "blue"),
     ("Exports", "CSV or Excel into staging", "reconcile from the target's own exports"),
     ("Record the method", "Reproducible, with parameters", "Record which method you used", "green")])},
 {"id": "06", "chapter": "The Load Exception Register", "bar": "Exceptions", "narration":
  "Finally, the load exception register. Every failed record gets an entry: the wave and file, the record key, the error, the root cause, the resolution, the outcome and a named owner. "
  "For example, an asset rejected because its asset type was missing turns out to be a classification with no value mapping. The mapping is added, the record is reloaded, and the entry is closed. "
  "A summary of this register is the answer to the board's question about errors during the migration.",
  "visual": {"kind": "flow", "heading": "One Exception, Closed", "nodes": [
     {"t": "Error", "b": "Asset type not found", "s": "red", "at": "an asset rejected"},
     {"t": "Root cause", "b": "A classification with no mapping", "at": "a classification with no value mapping"},
     {"t": "Resolution", "b": "Mapping added, record reloaded", "at": "The mapping is added"},
     {"t": "Outcome", "b": "Closed, with an owner", "s": "green", "at": "the entry is closed"}]}},
 end_sec("EVOM", 5),
]
