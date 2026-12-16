# IBM Maximo 7.6 to MRI Evolution Migration Guide, Episode 7: Archiving the Data Left Behind and Retiring IBM Maximo 7.6.
from series_cafm_extra import title_sec, end_sec
from series_evom import meta, cards

EP = meta(7, "What goes into the archive after a selective migration, the platform options from Databricks to a read-only copy, eight build steps, joining history with current MRI Evolution data, ending the licence, and the pitfalls to avoid.")
EP["sections"] = [
 title_sec("EVOM", 7),
 {"id": "01", "chapter": "What Goes Into the Archive", "bar": "What to archive", "narration":
  "After a selective migration, most IBM Maximo 7.6 data stays behind: closed and cancelled work orders, completed purchase orders, paid and cancelled invoices, inactive assets and locations, historical transactions and attachments. "
  "The archive must also hold a copy of the migrated records as they were at cut-over. That way history and current data can be joined later, and equation E5 closes: everything in the source at freeze is archived, tagged with its bucket.",
  "visual": cards("What Goes In", [
     ("Everything left behind", "Closed, completed, paid, inactive", "most IBM Maximo 7.6 data stays behind", "amber"),
     ("Migrated records at cut-over", "So history can be joined", "a copy of the migrated records", "blue"),
     ("E5 closes", "Source at freeze = Archived", "equation E5 closes", "green")])},
 {"id": "02", "chapter": "Platform Options", "bar": "Platforms", "narration":
  "There are five platform options. "
  "Databricks, with Delta Lake on cloud storage: cheap storage for any volume, with SQL and Python access, but it needs views and access control for business users. "
  "Microsoft Fabric or Azure Synapse, well integrated with Power BI, with capacity to govern. "
  "A read-only Azure SQL or SQL SERVER database: simple, and existing reports can be reused, but cost grows with size. "
  "A full read-only copy of IBM Maximo 7.6: familiar screens, but the licence and infrastructure carry on, so it is the most expensive. "
  "And a commercial application retirement product, with retention and legal hold built in, at a licence cost.",
  "visual": cards("Five Archive Platforms", [
     ("Databricks", "Cheapest storage at scale", "Databricks, with Delta Lake", "green"),
     ("Fabric or Synapse", "Power BI integration", "Microsoft Fabric or Azure Synapse"),
     ("Read-only SQL database", "Simple; cost grows with size", "A read-only Azure SQL"),
     ("Read-only Maximo copy", "Familiar; most expensive", "A full read-only copy", "red"),
     ("Retirement product", "Retention built in; licence cost", "a commercial application retirement product")], cols=3)},
 {"id": "03", "chapter": "Eight Build Steps", "bar": "Build steps", "narration":
  "Build the archive in eight steps. "
  "Freeze IBM Maximo 7.6 as read-only after the final cut-over. "
  "Export every table you must retain, with metadata and attachments. "
  "Land the raw exports unchanged, with checksums and row counts. "
  "Build conformed tables keyed on Maximo keys, adding each record's bucket. "
  "Publish business views: asset, location, work order, purchase order and invoice history. "
  "Re-point the reports people still need, and test them against the old system. "
  "Close equation E5 by count, value and hash sample, and get sign-off. "
  "Then apply retention, legal hold, access roles and audit logging.",
  "visual": {"kind": "check", "heading": "Eight Steps", "items": [
     {"t": "Freeze read-only", "at": "Freeze IBM Maximo 7.6"},
     {"t": "Export tables, metadata, attachments", "at": "Export every table"},
     {"t": "Land raw with checksums", "at": "Land the raw exports"},
     {"t": "Conform on Maximo keys", "at": "Build conformed tables"},
     {"t": "Publish business views", "at": "Publish business views"},
     {"t": "Re-point and test reports", "at": "Re-point the reports"},
     {"t": "Close E5 and sign off", "at": "Close equation E5"},
     {"t": "Retention, hold, access, audit", "at": "apply retention"}]}},
 {"id": "04", "chapter": "History Meets Current Data", "bar": "Join history", "narration":
  "Because every migrated record keeps its original Maximo code, the archive can be more useful than the old system ever was. "
  "A building's full maintenance history from the archive can sit next to its current tasks and planned maintenance from MRI Evolution, in one Power BI model.",
  "visual": {"kind": "flow", "heading": "History Meets Current Data", "nodes": [
     {"t": "Archive history", "b": "Years of work and assets", "s": "blue", "at": "full maintenance history"},
     {"t": "Original Maximo code", "b": "The join key", "s": "navy", "at": "keeps its original Maximo code"},
     {"t": "MRI Evolution today", "b": "Current tasks and PPMs", "at": "its current tasks"},
     {"t": "One Power BI model", "s": "green", "at": "one Power BI model"}]}},
 {"id": "05", "chapter": "Ending the Licence", "bar": "Ending the licence", "narration":
  "To end the licence: get the archive signed off by data owners and records management; keep a final encrypted backup under the retention policy, and test the restore once; retire integrations, accounts, certificates and servers, and end contracts in line with their notice periods; and file a decommissioning certificate. "
  "Watch for four pitfalls. Exporting only the excluded records, then finding you need the history of migrated ones too. Losing the meaning of statuses, so export the synonym domains. Forgetting attachments, or the links that tie them to records. And reaching the licence end date before the archive is validated. "
  "Build the archive alongside the migration, not after it.",
  "visual": {"kind": "multi", "scenes": [
     cards("Ending the Licence", [
       ("Sign-off", "Data owners and records management", "get the archive signed off", "blue"),
       ("Final backup", "Encrypted; restore tested once", "keep a final encrypted backup"),
       ("Retire everything", "Integrations, accounts, servers, contracts", "retire integrations"),
       ("Decommissioning certificate", "", "file a decommissioning certificate", "green")], cols=2, end="Watch for four pitfalls"),
     cards("Four Pitfalls", [
       ("Only excluded records exported", "", "Exporting only the excluded records", "red"),
       ("Status meaning lost", "Export the synonym domains", "Losing the meaning of statuses", "amber"),
       ("Attachments forgotten", "", "Forgetting attachments", "amber"),
       ("Licence ends first", "Build the archive alongside", "reaching the licence end date", "red")], cols=2, start="Watch for four pitfalls")]}},
 end_sec("EVOM", 7),
]
