# IBM Maximo 7.6.1.2 to MRI Evolution Migration Guide, Episode 7: Archiving the Data Left Behind and Retiring IBM Maximo 7.6.1.2. Narration = captions.
# Source: EVOM Episode 7 article v3.0 and long-video script v2.0 (scaitechs.com, Insights).
# Presenter-free narration; challenger questions are spoken by the narrator and shown as a card. Synthetic examples only.
# IBM lifecycle dates as published by IBM; retention wording is not legal advice.
import series_cafm_extra as cx
from series_cafm_extra import title_sec, end_sec
from series_evom import meta, cards

cx.SERIES["EVOM"]["label"] = "IBM Maximo 7.6.1.2 to MRI Evolution Migration Guide"
cx.TITLES["EVOM"][7] = "Archiving the Data Left Behind and Retiring IBM Maximo 7.6.1.2"


def q(text, anchor):
    return cards("A Question We Often Hear", [(text, "", anchor, "amber")], cols=1, start=anchor)


EP = meta(7, "What to do with the IBM Maximo 7.6.1.2 data that does not move to MRI Evolution, and how to switch the old platform off safely: archive scope by object family, "
             "choosing the archive platform, an eight-step build from freeze to governance, closing the archive equation by count, value and hash sample, "
             "the decommissioning runbook and a retirement checklist.")
EP.update({"name": "EVOM_Ep07_v2.0", "narration": "EVOM_Ep07_Narration_v2.0", "version": "2.0", "date": "20 December 2026",
           "source": "EVOM Episode 7 article v3.0 'Archiving the Data Left Behind and Retiring IBM Maximo 7.6.1.2' and long-video script v2.0 (scaitechs.com, Insights)"})
EP["sections"] = [
 title_sec("EVOM", 7),
 {"id": "01", "chapter": "The Data That Stays Behind", "bar": "Data left behind", "narration":
  "After a selective migration, most of your Maximo data doesn't move. It stays behind. And it still matters. "
  "Closed and cancelled work orders. Completed purchase orders and paid invoices. Inactive assets and locations. Labour and material transactions, and years of attachments. "
  "That data is evidence for warranty claims, statutory compliance, insurance, audits and disputes. "
  "Timing matters. IBM lists base support for the 7.6.1 release as ending in September 2025, with extended or sustained support running to September 2030. "
  "What that means for you depends on your contract. "
  "In practice, the cost of running the old platform is what sets the retirement date, so the archive has to be ready before that date, not started after it. "
  "A question we often hear: can't we just keep the old system running, read-only? "
  "For a few months, as a bridge. Not for years. You'd keep paying the licence, the servers and the security patching you're trying to end.",
  "visual": {"kind": "multi", "scenes": [
     cards("The Data That Stays Behind", [
       ("Migrated to MRI Evolution", "The tip of the iceberg", "most of your Maximo data doesn't move", "green"),
       ("Left behind", "Closed work · paid invoices · inactive assets · attachments", "Closed and cancelled work orders", "blue"),
       ("Still evidence", "Warranty · compliance · insurance · audits · disputes", "That data is evidence"),
       ("Support timeline", "Base support ended Sep 2025; extended or sustained to Sep 2030. Check your own contract.", "Timing matters", "amber")],
       cols=2, end="A question we often hear"),
     q("Can't we just keep the old system running, read-only?", "A question we often hear")]}},
 {"id": "02", "chapter": "What Goes into the Archive", "bar": "What to archive", "narration":
  "The archive holds everything in Maximo at the final freeze. Not just what you left behind, but a copy of the migrated records too, as they were at cut-over. "
  "That's how equation E5 from episode five closes. Every record at freeze is archived, and tagged with its bucket: migrated, excluded, rejected, or load exception. "
  "In a synthetic museum group example, only the excluded records were archived. "
  "Two years later an insurer asked for the full maintenance history of a fire suppression system. "
  "Half was in the archive, half had moved to the new platform with a new reference, and nobody could join them reliably. "
  "So plan by object family. Work history. Assets and locations. Planned maintenance. Purchasing and finance. Inventory and contracts. Attachments. "
  "And two families people forget: the metadata that explains the codes, and the status and audit history that shows who changed what. "
  "Then personal data. Labour records, user accounts and free text contain it. Under UK GDPR, keep it no longer than you need it. "
  "Decide table by table whether the archive needs it, and whether to minimise it.",
  "visual": {"kind": "multi", "scenes": [
     cards("E5: Source Total at Freeze = Archived", [
       ("Everything at the final freeze", "Including a copy of the migrated records", "everything in Maximo at the final freeze", "blue"),
       ("Tagged with its bucket", "Migrated · excluded · rejected · load exception", "tagged with its bucket", "green"),
       ("Synthetic: a museum group", "The archive that knew only half the story", "a synthetic museum group", "red")],
       end="So plan by object family"),
     cards("Plan by Object Family", [
       ("Work history", "", "Work history."),
       ("Assets and locations", "", "Assets and locations."),
       ("Planned maintenance", "", "Planned maintenance."),
       ("Purchasing, finance, inventory, contracts", "", "Purchasing and finance."),
       ("Attachments", "", "Attachments."),
       ("Metadata and audit history", "Often forgotten", "two families people forget", "amber"),
       ("Personal data", "UK GDPR: minimise, decide table by table", "Then personal data", "amber")],
       cols=4, start="So plan by object family")]}},
 {"id": "03", "chapter": "Choosing the Platform", "bar": "Archive platform", "narration":
  "There are five common platform options. A lakehouse such as Databricks, with Delta Lake on cloud storage: cheap at any volume, open formats, and easy to join with other data. "
  "Microsoft Fabric or Azure Synapse: close to Power BI, with capacity to govern. "
  "A read-only Azure SQL or SQL SERVER database: simple, and your existing reports can be reused. "
  "A full read-only copy of Maximo: familiar screens, but the highest running cost and patching burden. "
  "And a commercial application-retirement product, with retention and legal hold built in, at a licence cost. "
  "If you already run a lakehouse or Fabric capacity, archive there: the extra cost is low. "
  "If volumes are moderate and the team thinks in SQL, a read-only database is simplest. "
  "Use a retirement product when several legacy systems must go under strict retention rules. And keep a read-only Maximo only as a short, dated bridge. "
  "A question we often hear: which one would you choose? "
  "The one your organisation can still run in ten years, with open formats you can leave.",
  "visual": {"kind": "multi", "scenes": [
     cards("Five Archive Platforms", [
       ("Lakehouse (Databricks)", "Cheap at any volume, open formats", "A lakehouse such as Databricks", "green"),
       ("Fabric or Synapse", "Close to Power BI", "Microsoft Fabric or Azure Synapse"),
       ("Read-only Azure SQL or SQL SERVER", "Simple; reuse reports", "A read-only Azure SQL", "blue"),
       ("Read-only Maximo copy", "Highest running cost; bridge only", "A full read-only copy of Maximo", "amber"),
       ("Retirement product", "Retention and legal hold built in; licence cost", "a commercial application-retirement product"),
       ("Decision guide", "Use what you run · SQL for moderate volumes · product for many systems", "If you already run a lakehouse", "green")],
       cols=3, end="A question we often hear"),
     q("Which one would you choose?", "A question we often hear")]}},
 {"id": "04", "chapter": "Freeze, Inventory, Land", "bar": "Freeze, inventory, land", "narration":
  "The build has eight steps. Step one: freeze. After the final cut-over, make Maximo read-only. "
  "Remove update rights except for a small break-glass group, switch off escalations, cron tasks and integrations, and record the freeze time. "
  "That time is the \"as at\" time of the whole archive. "
  "Step two: inventory and export. Start from the database catalogue, not from a list in someone's head, and cross-check against Maximo's own object metadata, so custom tables aren't missed. "
  "One warning: catalogue row counts are estimates. For evidence, always count. "
  "Step three: land the raw exports exactly as delivered, never edited, with a manifest of row counts and checksums for every file. "
  "That raw zone is your original. Everything else is derived from it.",
  "visual": {"kind": "flow", "heading": "Steps One to Three", "nodes": [
     {"t": "1. Freeze", "b": "Read-only; escalations, cron tasks and integrations off; freeze time recorded", "s": "blue", "at": "Step one: freeze"},
     {"t": "2. Inventory and export", "b": "Database catalogue cross-checked with object metadata", "at": "Step two: inventory and export"},
     {"t": "Count, don't estimate", "b": "Catalogue row counts are estimates", "s": "amber", "at": "catalogue row counts are estimates"},
     {"t": "3. Land the raw exports", "b": "Never edited; row counts and SHA-256 checksums", "s": "green", "at": "Step three: land the raw exports"}]}},
 {"id": "05", "chapter": "Buckets, Views and Attachments", "bar": "Buckets and attachments", "narration":
  "Step four: build conformed tables keyed on Maximo keys, and add the bucket from the reconciliation ledger. "
  "The bucket tells any future reader whether this record also lives in MRI Evolution. "
  "If any record comes out not classified, the ledger and the archive disagree. Fix that before sign-off. "
  "Step five: publish business views. Raw Maximo tables are hard to read. A work history view that shows the status code next to its meaning stays readable after Maximo is gone. "
  "In a synthetic logistics park example, the tables were exported, but not the synonym domains. Auditors couldn't tell completed work from cancelled work. "
  "Export the metadata, every time. "
  "Step six: attachments and reports. Attachment links live in the doc links table, with the owner table and the internal ID of the owner record. "
  "The document details live in the doc info table. Export the files and the links, check every link has a file and every file has a link, "
  "and keep the internal IDs as well as the business keys. Then re-point the reports people still need, and test each one against Maximo before Maximo goes. "
  "A question we often hear: do we really need every attachment? Some are just old photos. "
  "Decide by document type, not file by file. Certificates and inspection reports stay for as long as their records. Duplicates and drafts can follow your records policy.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "window", "title": "Archive build, steps four to six (synthetic)", "end": "A question we often hear", "rows": [
       {"t": "4. Conformed tables with the bucket", "b": "Not classified must be zero", "s": "blue", "at": "Step four"},
       {"t": "5. Business views", "b": "Status code next to its meaning", "s": "green", "at": "Step five"},
       {"t": "Synthetic: a logistics park", "b": "No synonym domains exported; statuses nobody could read", "s": "red", "at": "a synthetic logistics park"},
       {"t": "6. Attachments and reports", "b": "Every link has a file, every file a link; reports re-pointed and tested", "s": "green", "at": "Step six"}],
      "side": [{"t": "Export the metadata", "b": "Every time", "s": "amber", "at": "Export the metadata"}]},
     q("Do we really need every attachment? Some are just old photos.", "A question we often hear")]}},
 {"id": "06", "chapter": "Closing E5", "bar": "Closing E5", "narration":
  "Step seven is the proof. Nobody switches anything off until E5 closes. "
  "Close it three ways. By count, table by table, Maximo at freeze against the archive. By value, for financial objects, by currency and year, to the penny. "
  "And by a hash sample: take a random one per cent of records, fingerprint them on both sides, and compare. "
  "Then the data owners and records management sign it off, with the evidence attached. "
  "Step eight: governance. A retention schedule per object family. Legal hold for records under dispute. Read-only roles, with personal data restricted. "
  "Audit logging of who queried what. Immutable storage for the raw zone. And the documentation that explains it all. "
  "A question we often hear: how long do we keep it? "
  "That's a records and legal decision, not a technical one. Agree it per object family with your records manager, and let the platform enforce it.",
  "visual": {"kind": "multi", "scenes": [
     cards("Step Seven: Close E5", [
       ("By count", "Table by table, freeze against archive", "By count", "blue"),
       ("By value", "Financial objects, by currency and year", "By value", "blue"),
       ("By hash sample", "A random one per cent, fingerprinted both sides", "by a hash sample", "green")],
       end="Step eight: governance"),
     {"kind": "check", "heading": "Step Eight: Governance", "start": "Step eight: governance", "end": "A question we often hear", "items": [
       {"t": "Retention schedule per object family", "at": "A retention schedule"},
       {"t": "Legal hold", "at": "Legal hold"},
       {"t": "Read-only roles, personal data restricted", "at": "Read-only roles"},
       {"t": "Audit logging", "at": "Audit logging"},
       {"t": "Immutable raw zone", "at": "Immutable storage"},
       {"t": "Documentation", "at": "the documentation that explains it all"}]},
     q("How long do we keep it?", "A question we often hear")]}},
 {"id": "07", "chapter": "Switching It Off", "bar": "Switching it off", "narration":
  "Now the licence. The archive is signed off, and the reports are accepted. Take a final full backup, encrypted, and keep it under the retention policy. "
  "Test the restore once, in an isolated environment. Keep the encryption keys and the restore instructions for as long as the backup: a backup nobody can decrypt isn't a backup. "
  "Disable and remove integrations, and confirm with every partner system. Disable user accounts, revoke service accounts and certificates. "
  "Shut the servers down, and remove them after an agreed quiet period. End the licence and support contracts in line with their notice periods. "
  "And file a decommissioning certificate with the programme closure report. "
  "In a synthetic hospital charity example, the old application was switched off in spring, but the notice window for the support renewal was missed. "
  "They paid for another year of a platform that was already off. Start the retirement plan from the contract dates, and work backwards. "
  "A question we often hear: what if someone needs Maximo back after it's gone? "
  "That's what the tested restore is for. You rebuild from the backup in an isolated environment, answer the question, and switch it off again. "
  "And here's the reward. Because every migrated record kept its Maximo code, a building's full history from the archive can sit next to its current tasks in MRI Evolution, "
  "in one Power BI model. Show the cut-over date on every chart, so users see where the two sources meet.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "check", "heading": "Decommissioning Runbook", "end": "A question we often hear", "items": [
       {"t": "Archive signed off, reports accepted", "at": "The archive is signed off"},
       {"t": "Final encrypted backup", "at": "Take a final full backup"},
       {"t": "Restore tested once; keys kept", "at": "Test the restore once"},
       {"t": "Integrations removed", "at": "Disable and remove integrations"},
       {"t": "Accounts and certificates revoked", "at": "Disable user accounts"},
       {"t": "Servers shut down, then removed", "at": "Shut the servers down"},
       {"t": "Licence and support ended on notice", "at": "End the licence and support contracts"},
       {"t": "Decommissioning certificate", "at": "file a decommissioning certificate"},
       {"t": "Synthetic: a hospital charity paid another year", "s": "red", "at": "a synthetic hospital charity"}]},
     cards("A Question We Often Hear", [
       ("What if someone needs Maximo back after it's gone?", "", "A question we often hear", "amber"),
       ("The tested restore", "Rebuild in isolation, answer, switch off again", "That's what the tested restore is for", "green"),
       ("The reward: one Power BI model", "Archive history next to current tasks, joined by the Maximo code", "here's the reward", "blue")],
       cols=1, start="A question we often hear")]}},
 {"id": "08", "chapter": "Retirement Checklist", "bar": "Checklist", "narration":
  "Let's bring it together. Here's what we'd want signed before the servers go dark. "
  "Freeze time recorded, and Maximo read-only. Inventory from the catalogue and the metadata. Raw exports landed with checksums. Every record tagged with its bucket. "
  "Business views with meanings. Attachments and links complete. Reports re-pointed and accepted. E5 closed by count, value and hash sample, and signed. "
  "Retention, legal hold and access controls in place. A final encrypted backup, with a tested restore and safe keys. "
  "Accounts, integrations and servers retired. And contract notices sent in time.",
  "visual": {"kind": "check", "heading": "Retirement Checklist", "items": [
     {"t": "Freeze time recorded, read-only", "at": "Freeze time recorded"},
     {"t": "Inventory from catalogue and metadata", "at": "Inventory from the catalogue"},
     {"t": "Raw exports with checksums", "at": "Raw exports landed"},
     {"t": "Every record has its bucket", "at": "Every record tagged"},
     {"t": "Business views with meanings", "at": "Business views with meanings"},
     {"t": "Attachments and links complete", "at": "Attachments and links complete"},
     {"t": "Reports re-pointed and accepted", "at": "Reports re-pointed"},
     {"t": "E5 closed and signed", "at": "E5 closed"},
     {"t": "Retention, legal hold, access", "at": "Retention, legal hold and access controls"},
     {"t": "Encrypted backup, tested restore", "at": "A final encrypted backup"},
     {"t": "Accounts, integrations, servers retired", "at": "Accounts, integrations and servers retired"},
     {"t": "Contract notices sent in time", "at": "contract notices sent in time"}]}},
 {"id": "09", "chapter": "Three Takeaways", "bar": "Takeaways", "narration":
  "Archive everything at freeze. Keep the meaning, not just the data. And plan the retirement from the contract dates backwards. "
  "The voice in this video is synthetic, every example is invented, and retention periods here are not legal advice.",
  "visual": {"kind": "check", "heading": "Three Takeaways", "items": [
     {"t": "Archive everything at freeze", "at": "Archive everything at freeze"},
     {"t": "Keep the meaning, not just the data", "at": "Keep the meaning"},
     {"t": "Retire from the contract dates backwards", "at": "plan the retirement from the contract dates"}]}},
 end_sec("EVOM", 7, "with every query"),
]
