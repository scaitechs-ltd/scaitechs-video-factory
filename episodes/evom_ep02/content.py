# IBM Maximo 7.6 to MRI Evolution Migration Guide, Episode 2: Scope, Business Criteria and the Exclusion Register.
from series_cafm_extra import title_sec, end_sec
from series_evom import meta, cards

EP = meta(2, "How to write selection rules that the business understands, the database can run and auditors can verify; typical criteria per object; the exclusion register; tie-break rules; phased scope; and data quality gates.")
EP["sections"] = [
 title_sec("EVOM", 2),
 {"id": "01", "chapter": "Typical Business Criteria", "bar": "Business criteria", "narration":
  "Start with the business criteria. Locations, buildings and assets usually move when they are active or operating and inside the scope; decommissioned or disposed ones stay behind. "
  "Work orders move when they are still open: waiting, approved, in progress or on hold. Completed, closed and cancelled work stays behind, and so does anything flagged as history. "
  "Tasks follow their parent work order. "
  "Purchase orders move when approved, in progress or partly received, using the current revision only. Invoices move when they are entered, approved or awaiting payment. "
  "And master data follows references, not status: anything referenced by a migrated record moves with it. "
  "Always test statuses through their internal values, never the names a client has configured.",
  "visual": cards("Typical Criteria", [
     ("Locations and assets", "Active or operating, in scope", "Locations, buildings and assets", "blue"),
     ("Work orders", "Open work only; tasks follow the parent", "Work orders move when they are still open"),
     ("Purchase orders and invoices", "Open, current revision only", "Purchase orders move when approved"),
     ("Master data", "Follows references, not status", "master data follows references", "green")], cols=2)},
 {"id": "02", "chapter": "The Exclusion Register", "bar": "Exclusion register", "narration":
  "Every rule goes into an exclusion register. It holds one row per rule: an identifier with a version, a plain English statement approved by the data owner, the exact SQL condition stored as text, the child objects excluded with it, and where the excluded data ends up in the archive. "
  "Each time the rules run, the register also stores the keys of every excluded record. "
  "That is the important part. Without keys, excluded is just an assertion. With keys, it is evidence.",
  "visual": cards("One Row per Rule", [
     ("Rule ID and version", "", "an identifier with a version"),
     ("Business statement", "Approved by the data owner", "a plain English statement"),
     ("Technical condition", "The exact SQL, stored as text", "the exact SQL condition"),
     ("Cascade and destination", "Children excluded; archive location", "the child objects excluded with it"),
     ("Excluded keys", "Evidence, not an assertion", "With keys, it is evidence", "green")], cols=2)},
 {"id": "03", "chapter": "Cascades and Conflicts", "bar": "Tie-break rules", "narration":
  "Rules interact. An open work order on an inactive asset, or an active preventive maintenance record pointing to a disposed location, is caught by two rules that disagree. "
  "So every dry run produces a conflict report, and each class of conflict is settled with the business before the next run. Three tie-breaks are common. "
  "Open work wins: the asset and location come too, flagged for review. "
  "Master data follows references, whatever its status. "
  "And completeness wins over tidiness: a partly received purchase order moves with its outstanding lines, never silently dropped.",
  "visual": cards("Common Tie-Breaks", [
     ("Open work wins", "Asset and location come too, flagged", "Open work wins", "blue"),
     ("Master data follows references", "Whatever its status", "Master data follows references, whatever"),
     ("Completeness wins over tidiness", "Outstanding lines are never dropped", "completeness wins over tidiness", "green")])},
 {"id": "04", "chapter": "Design for Phased Scope", "bar": "Phased scope", "narration":
  "Many facilities management programmes move in phases, by contract, customer or region, rather than all at once. "
  "So give every selection rule a scope parameter, such as organisation, site, region or contract. "
  "A later phase can then be extracted on its own, without re-running the main migration, and each phase gets its own ledger stating exactly which criteria its totals reflect.",
  "visual": {"kind": "flow", "heading": "Parameterised Scope", "nodes": [
     {"t": "Scope parameter", "b": "Organisation, site, region or contract", "s": "blue", "at": "a scope parameter"},
     {"t": "Independent phase", "b": "No re-run of the main migration", "at": "A later phase can then be extracted"},
     {"t": "Own ledger per phase", "b": "Totals state their criteria", "s": "green", "at": "its own ledger"}]}},
 {"id": "05", "chapter": "Data Quality Gates", "bar": "Quality gates", "narration":
  "Before any load, run the data quality gates. "
  "Mandatory fields: an asset with no description or type is fixed, defaulted or rejected. "
  "Referential: an asset in an out-of-scope location brings the location in, or is rejected. "
  "Formats: postcodes, phone numbers and email addresses are cleansed. "
  "Domain mapping: a Maximo value with no mapped MRI Evolution value extends the mapping table, or is rejected. "
  "Duplicates: the same building held twice is merged before the load. "
  "Every gate writes to an error log with the rule, the record, the action and who approved it, because the number of errors caught before the migration is one of the first questions every steering board asks.",
  "visual": {"kind": "check", "heading": "Data Quality Gates", "items": [
     {"t": "Mandatory fields", "at": "Mandatory fields"},
     {"t": "Referential integrity", "at": "Referential: an asset"},
     {"t": "Formats cleansed", "at": "Formats: postcodes"},
     {"t": "Domain values mapped", "at": "Domain mapping"},
     {"t": "Duplicates merged", "at": "Duplicates: the same building"},
     {"t": "Every action logged", "at": "Every gate writes to an error log"}]}},
 end_sec("EVOM", 2),
]
