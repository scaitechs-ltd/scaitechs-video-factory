# IBM Maximo 7.6.1.2 to MRI Evolution Migration Guide, Episode 1: Series Overview. Narration = captions.
# Source: EVOM Episode 1 article v3.0 and long-video script v2.0 (scaitechs.com, Insights).
# Presenter-free narration; challenger questions are spoken by the narrator and shown as a card. Synthetic examples only.
import series_cafm_extra as cx
from series_cafm_extra import title_sec, end_sec
from series_evom import meta, cards

cx.SERIES["EVOM"]["label"] = "IBM Maximo 7.6.1.2 to MRI Evolution Migration Guide"
cx.TITLES["EVOM"][7] = "Archiving the Data Left Behind and Retiring IBM Maximo 7.6.1.2"


def q(text, anchor):
    return cards("A Question We Often Hear", [(text, "", anchor, "amber")], cols=1, start=anchor)


EP = meta(1, "Why moving from IBM Maximo 7.6.1.2 to MRI Evolution is a replacement rather than an upgrade: upgrade versus replacement, "
             "EAM versus CAFM, the typical object scope, why most data stays behind, six principles and the scope ledger, profiling the source, "
             "and planning for thin public information on the target.")
EP.update({"name": "EVOM_Ep01_v2.0", "narration": "EVOM_Ep01_Narration_v2.0", "version": "2.0", "date": "20 December 2026",
           "source": "EVOM Episode 1 article v3.0 'Series Overview: Why This Migration Is Different' and long-video script v2.0 (scaitechs.com, Insights)"})
EP["sections"] = [
 title_sec("EVOM", 1),
 {"id": "01", "chapter": "Not an Upgrade", "bar": "Not an upgrade", "narration":
  "If you've upgraded Maximo before, you might think you know what's coming. You don't. "
  "Moving from IBM Maximo to MRI Evolution is not an upgrade. It's a change of product, of data model, of vendor, and very often of organisation. "
  "In an upgrade, everything in the database moves by default. In a replacement, nothing does. "
  "Every record has to be selected, transformed, mapped to a different structure, given a new key, and loaded in the right order. "
  "And most clients don't want everything. Finished work, closed orders and disposed assets usually stay behind. "
  "A question we often hear: so it's just a bigger upgrade, with more mapping? "
  "No. The effort moves. In an upgrade you spend your time on the software. Here you spend it on selection, mapping and evidence. The bytes are the easy part.",
  "visual": {"kind": "multi", "scenes": [
     cards("Upgrade or Replacement?", [
       ("Upgrade", "The whole database moves as one block", "everything in the database moves by default", "blue"),
       ("Replacement", "Select · transform · map · re-key · load", "In a replacement, nothing does", "amber"),
       ("Most data stays behind", "Finished work · closed orders · disposed assets", "Finished work, closed orders", "green")],
       end="A question we often hear"),
     q("So it's just a bigger upgrade, with more mapping?", "A question we often hear")]}},
 {"id": "02", "chapter": "Upgrade Versus Replacement", "bar": "Upgrade vs replacement", "narration":
  "Let's put the two side by side. In an upgrade, the data model is the same, extended. Here it's a different set of entities and relationships. "
  "In an upgrade, keys like the work order number and the asset number survive. Here the target assigns its own, so the Maximo key has to travel as a reference. "
  "Status values are translated through a value map. History usually stays behind and goes to an archive. "
  "Configuration doesn't migrate at all. Workflows, escalations and reports are redesigned in the new product. Plan that as a design stream, not as part of the data move. "
  "And the end state is different. For a while you run two systems. Then you need an archive, and only then can you switch Maximo off. "
  "Row counts and spot checks might be enough for an upgrade. For a replacement, you need a ledger for every object and every rule.",
  "visual": {"kind": "window", "title": "Upgrade to Maximo Application Suite  vs  Replacement by MRI Evolution", "rows": [
     {"t": "Data model", "b": "Same, extended  |  Different entities and relationships", "at": "the data model is the same"},
     {"t": "Keys", "b": "Survive  |  Target assigns its own; Maximo key travels as a reference", "at": "keys like the work order number"},
     {"t": "Status values and history", "b": "Kept  |  Value map; history to the archive", "at": "Status values are translated"},
     {"t": "Configuration", "b": "Upgraded  |  Workflows, escalations and reports redesigned, not moved", "s": "amber", "at": "Configuration doesn't migrate"},
     {"t": "End state and reconciliation", "b": "One system, counts  |  Two systems, archive, a ledger per object and rule", "s": "green", "at": "the end state is different"}],
   "side": [{"t": "Plan a design stream", "b": "Not part of the data move", "at": "Plan that as a design stream"},
            {"t": "A ledger per object and rule", "b": "Counts are not enough", "s": "green", "at": "you need a ledger"}]}},
 {"id": "03", "chapter": "Two Philosophies: EAM and CAFM", "bar": "EAM and CAFM", "narration":
  "The two products start from different places. Maximo is an enterprise asset management system. "
  "It's organised around organisations and sites, with every place held in one locations table and the hierarchy held separately. "
  "MRI Evolution is a computer-aided facilities management system, a CAFM. It's organised around buildings, contracts and the service desk. "
  "That difference creates the single most important mapping decision in the whole programme: which Maximo locations become buildings? "
  "Almost every record in the target hangs from a building. Get that rule wrong, and everything below it moves too. "
  "The service desk and contract side of MRI Evolution often has no direct Maximo equivalent. Clients, contracts and service levels are usually configured fresh, not migrated. "
  "A question we often hear: can't we just treat every top-level location as a building? "
  "Sometimes. But many estates mix buildings, plant rooms and whole sites at the same level. Write the rule down, test it on real data, and review the exceptions, not the whole estate.",
  "visual": {"kind": "multi", "scenes": [
     cards("Two Philosophies", [
       ("IBM Maximo: EAM", "Organisations and sites · one locations table · separate hierarchy", "Maximo is an enterprise asset management system", "blue"),
       ("MRI Evolution: CAFM", "Buildings · contracts · service desk", "computer-aided facilities management", "green"),
       ("Which locations become buildings?", "The most important mapping decision", "which Maximo locations become buildings", "amber"),
       ("Configured fresh", "Clients, contracts and service levels", "configured fresh, not migrated")], cols=2,
       end="A question we often hear"),
     q("Can't we just treat every top-level location as a building?", "A question we often hear")]}},
 {"id": "04", "chapter": "The Typical Scope", "bar": "Typical scope", "narration":
  "Here's the typical scope. Building-level locations become buildings. Lower locations become locations inside them. "
  "Assets keep their identity, but classifications usually become the most debated mapping, because many Maximo classes collapse into one asset type. "
  "Crafts and labour become trades and engineers, and they must exist before any task or schedule loads. Items and balances become parts and stock, at a cut-off date. "
  "Preventive maintenance records and job plans become PPM schedules and task instructions. And only open work, open purchase orders and unpaid invoices normally move. "
  "Two things are forgotten in almost every first plan: long descriptions, where engineers keep access notes and hazards, and attachments, with their file paths and volumes. "
  "Put both in scope discussions from day one. "
  "And planned maintenance needs its history, even when the work orders stay behind. In a synthetic example, a private hospital group loaded its schedules without last-done dates. "
  "On the first morning, the target generated every visit as overdue, and engineers' devices filled with thousands of tasks. "
  "The load was rolled back and repeated with last-done and next-due dates carried across from Maximo.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "flow", "heading": "From IBM Maximo to MRI Evolution", "end": "Two things are forgotten", "note": "Target names are generic. Confirm for your release.", "nodes": [
       {"t": "Locations", "b": "Buildings, then locations inside them", "s": "blue", "at": "Building-level locations become buildings"},
       {"t": "Assets and classes", "b": "Many classes, one asset type", "at": "classifications usually become"},
       {"t": "Crafts and labour", "b": "Trades and engineers, loaded early", "at": "Crafts and labour become trades"},
       {"t": "Items and PMs", "b": "Parts and stock · PPM schedules", "at": "Items and balances"},
       {"t": "Open transactions only", "b": "Work · purchase orders · unpaid invoices", "s": "green", "at": "only open work"}]},
     cards("Often Forgotten", [
       ("Long descriptions", "Access notes and hazards", "long descriptions", "amber"),
       ("Attachments", "File paths and volumes", "and attachments", "amber"),
       ("Synthetic: a private hospital group", "Every PPM visit overdue on day one, without last-done dates", "a private hospital group", "red")],
       start="Two things are forgotten")]}},
 {"id": "05", "chapter": "Most Data Stays Behind", "bar": "Most data stays behind", "narration":
  "Here's a synthetic example, with invented numbers. A source with one million work orders. Eighteen thousand are open and migrate. "
  "Nearly all the rest are excluded by rule, and a small number are rejected for data quality reasons. "
  "So fewer than two in every hundred work orders move. And yet every one of the other ninety-eight must still be accounted for. "
  "That's what makes this migration different: the hard questions come at the end. What moved? What was left behind, and why? And where is the rest now? "
  "A question we often hear: if it's not moving, why do we care so much about it? "
  "Because auditors, warranty claims and legal questions don't stop on go-live day. If you can't show where a record went, you can't switch Maximo off.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "flow", "heading": "Synthetic Example: One Million Work Orders", "end": "A question we often hear", "nodes": [
       {"t": "1,000,000", "b": "Work orders at source", "s": "blue", "at": "one million work orders"},
       {"t": "18,000 migrate", "b": "Open work only", "s": "green", "at": "Eighteen thousand are open"},
       {"t": "Excluded by rule", "b": "Nearly all the rest, to the archive", "at": "excluded by rule"},
       {"t": "Rejected", "b": "Data quality, with a reason", "s": "amber", "at": "rejected for data quality"},
       {"t": "Every record accounted for", "b": "What moved · what stayed · where it lives", "s": "green", "at": "must still be accounted for"}]},
     q("If it's not moving, why do we care so much about it?", "A question we often hear")]}},
 {"id": "06", "chapter": "Six Principles and the Ledger", "bar": "Six principles", "narration":
  "Six principles keep this kind of migration under control. "
  "One: no orphan records. Every record in scope ends migrated, excluded by a named rule, rejected with a reason, or archived. "
  "Two: business rules first. Every exclusion is a business decision with an owner, then a technical rule, never the reverse. "
  "Three: traceability. The original Maximo key travels with every migrated record. "
  "Four: dependency order. Reference data, then parties, structure, assets, stores, planned maintenance, and transactions last. "
  "Five: reconcile in both directions. Did everything arrive, and did anything appear that shouldn't? "
  "And six: archive before decommissioning. "
  "Principle one can be written as one line. In scope at source equals migrated, plus excluded, plus rejected. "
  "Store that balance per object, per dry run, and check it with one query. If the query returns any rows at all, something is unexplained. "
  "A question we often hear: isn't this a lot of ceremony for a data load? "
  "It's what lets you answer a steering board in minutes instead of weeks. And it's the only way to prove the archive is complete.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "check", "heading": "Six Principles", "end": "Principle one can be written", "items": [
       {"t": "No orphan records", "at": "no orphan records"},
       {"t": "Business rules first", "at": "business rules first"},
       {"t": "Traceability: the Maximo key travels", "at": "Three: traceability"},
       {"t": "Load in dependency order", "at": "Four: dependency order"},
       {"t": "Reconcile in both directions", "at": "reconcile in both directions"},
       {"t": "Archive before decommissioning", "at": "archive before decommissioning"}]},
     cards("The Scope Ledger", [
       ("In scope = migrated + excluded + rejected", "Per object, per dry run", "In scope at source equals", "blue"),
       ("One query, empty result", "Any row means something is unexplained", "check it with one query", "green")],
       start="Principle one can be written", end="A question we often hear"),
     q("Isn't this a lot of ceremony for a data load?", "A question we often hear")]}},
 {"id": "07", "chapter": "Profile Before You Map", "bar": "Profile first", "narration":
  "Before anyone designs a mapping, profile the source, on a read-only copy, never on production. Start with work orders by internal status. "
  "Clients rename statuses over the years, but Maximo keeps the fixed internal value in the synonym domain table, in the max value column. "
  "Always profile, and later select, on that internal value. "
  "Then look at the shape of the location hierarchy, site by site, to see how deep it goes. And count unclassified assets. "
  "Every one of them needs an asset type in the target, and somebody has to decide which. That number is one of the best early predictors of mapping effort. "
  "Here's why profiling matters. In one synthetic example, a university estates team decided to move every work order, so that nothing would be lost. "
  "The pilot load of fifty thousand closed work orders took most of a weekend, and the target treated them as live work. Service reports showed a backlog that didn't exist. "
  "The team reset: open work only in the live system, history in a read-only archive, and a ledger proving every closed work order was there.",
  "visual": {"kind": "window", "title": "Profiling on a read-only copy (synthetic)", "rows": [
     {"t": "Work orders by internal status", "b": "Join to the synonym domain table on the max value column; exclude tasks", "s": "blue", "at": "work orders by internal status"},
     {"t": "Location hierarchy depth", "b": "Per site, how deep the tree goes", "at": "the shape of the location hierarchy"},
     {"t": "Unclassified assets", "b": "Each one needs an asset type decision", "s": "amber", "at": "count unclassified assets"},
     {"t": "Synthetic: a university estates team", "b": "50,000 closed work orders loaded as live tasks", "s": "red", "at": "a university estates team"},
     {"t": "The reset", "b": "Open work live · history archived · ledger proves it", "s": "green", "at": "The team reset"}],
   "side": [{"t": "Never on production", "b": "Read-only copy", "s": "amber", "at": "never on production"},
            {"t": "Internal values", "b": "Not displayed names", "at": "Always profile"}]}},
 {"id": "08", "chapter": "Plan for Thin Public Information", "bar": "Plan discovery", "narration":
  "One practical warning. MRI publishes limited technical detail about the internal data model and load tooling of MRI Evolution. "
  "The public government listing confirms import as CSV and XML, exports from any grid, web services, and a full export at the end of a contract. "
  "Everything else comes from your vendor or provider, for your exact release. "
  "So treat target discovery as a work package. Get the data dictionary and loader templates early. Prove the load route with a pilot of synthetic records. "
  "And agree how you'll read the target back for reconciliation, before you design it. "
  "A question we often hear: what happens if we skip that and assume we'll have database access? "
  "In another synthetic example, a port operator planned its reconciliation on direct SQL against the target. "
  "In the first dry run it found that its hosted service offered no direct database access. "
  "Two dry runs fell back to manual sampling, until scheduled exports were agreed. Settle the read-back route first.",
  "visual": {"kind": "multi", "scenes": [
     cards("Plan Discovery on the Target", [
       ("What the public listing confirms", "CSV and XML import · grid exports · web services · end-of-contract export", "The public government listing confirms", "blue"),
       ("What you must get from your vendor", "Data dictionary · loader templates · validation rules · read-back route", "Everything else comes from your vendor", "amber"),
       ("A work package", "Pilot with synthetic records; agree the read-back route", "treat target discovery as a work package", "green")],
       end="A question we often hear"),
     cards("A Question We Often Hear", [
       ("What if we assume we'll have database access?", "", "A question we often hear", "amber"),
       ("Synthetic: a port operator", "No direct database access in its hosted service", "a port operator", "red")],
       cols=1, start="A question we often hear")]}},
 {"id": "09", "chapter": "Three Takeaways", "bar": "Takeaways", "narration":
  "Let's bring it together. Three ideas to take away from this episode. "
  "It's a replacement, not an upgrade, so plan by object and by rule. Account for every record, including the ones you leave behind. "
  "And decide your buildings first, because everything else hangs from them. "
  "The voice in this video is synthetic, and every example is invented.",
  "visual": {"kind": "check", "heading": "Three Takeaways", "items": [
     {"t": "A replacement, not an upgrade", "at": "a replacement, not an upgrade"},
     {"t": "Account for every record", "at": "Account for every record"},
     {"t": "Buildings first", "at": "decide your buildings first"}]}},
 end_sec("EVOM", 1, "with the mapping tables and profiling queries"),
]
