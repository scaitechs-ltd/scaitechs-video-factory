# IBM Maximo 7.6.1.2 to MRI Evolution Migration Guide, Episode 3: Object Mapping and Load Order. Narration = captions.
# Source: EVOM Episode 3 article v3.0 and long-video script v2.0 (scaitechs.com, Insights).
# Presenter-free narration; challenger questions are spoken by the narrator and shown as a card. Synthetic examples only.
# MRI Evolution names on screen are generic descriptions; confirm for your release.
import series_cafm_extra as cx
from series_cafm_extra import title_sec, end_sec
from series_evom import meta, cards

cx.SERIES["EVOM"]["label"] = "IBM Maximo 7.6.1.2 to MRI Evolution Migration Guide"
cx.TITLES["EVOM"][7] = "Archiving the Data Left Behind and Retiring IBM Maximo 7.6.1.2"


def q(text, anchor):
    return cards("A Question We Often Hear", [(text, "", anchor, "amber")], cols=1, start=anchor)


EP = meta(3, "Where each IBM Maximo 7.6.1.2 object lands in MRI Evolution, and in what order: structural and value mapping, site-scoped keys and the legacy reference, "
             "reshaping the location hierarchy around buildings, classifications and attributes, planned maintenance without an overdue flood, work, purchasing and stores, "
             "references between records, and seven load waves with a gate between each.")
EP.update({"name": "EVOM_Ep03_v2.0", "narration": "EVOM_Ep03_Narration_v2.0", "version": "2.0", "date": "20 December 2026",
           "source": "EVOM Episode 3 article v3.0 'Object Mapping and Load Order' and long-video script v2.0 (scaitechs.com, Insights)"})
EP["sections"] = [
 title_sec("EVOM", 3),
 {"id": "01", "chapter": "Two Layers of Mapping", "bar": "Two layers of mapping", "narration":
  "You've decided what moves. Now you need to decide where each piece lands in MRI Evolution, and in what order. "
  "Let's start with the one habit that keeps every mapping under control: two layers, kept apart. "
  "Structural mapping says which Maximo table and column feeds which MRI Evolution entity and field, and with what transformation. "
  "Value mapping says which Maximo code becomes which target code: statuses, priorities, crafts, classifications and units. "
  "Keep the value maps as tables in the staging database, owned by the business and versioned. "
  "A value map buried inside a script can't be reviewed by the people who own the data. A table can be exported, reviewed, signed and joined. "
  "A question we often hear: isn't a lookup table just a CASE statement with extra steps? "
  "Technically, yes. Organisationally, no. The business can't sign a CASE statement. They can sign a table.",
  "visual": {"kind": "multi", "scenes": [
     cards("Two Layers, Kept Apart", [
       ("Structural mapping", "Maximo table and column → MRI Evolution entity and field", "Structural mapping says", "blue"),
       ("Value mapping", "Statuses · priorities · crafts · classifications · units", "Value mapping says"),
       ("Value maps as tables", "Owned by the business, versioned, signed", "Keep the value maps as tables", "green")],
       end="A question we often hear"),
     q("Isn't a lookup table just a CASE statement with extra steps?", "A question we often hear")]}},
 {"id": "02", "chapter": "Keys and Traceability", "bar": "Keys and traceability", "narration":
  "Here's a detail that catches experienced teams. Most Maximo business keys are unique within a site, not across the database. "
  "A location code, an asset number and a work order number are unique together with the site. A purchase order number is unique with the site and the revision. "
  "So build a legacy reference from the site and the business key, and load it onto every migrated record, in a field users can search. "
  "The target assigns its own identifiers. The legacy reference is how support teams trace any record back to Maximo, long after go-live. "
  "In a synthetic theatre group, four sites each had a location called plant room one. "
  "The first load used the location code alone, and all four merged into a single target location, with assets from four cities in one room. "
  "A uniqueness gate in staging now catches that before any load. "
  "One more rule: never build target keys from Maximo's internal numeric identifiers. They mean nothing to users, and they differ between copies of the source.",
  "visual": {"kind": "window", "title": "Site-scoped keys (synthetic)", "rows": [
     {"t": "Location · asset · work order", "b": "Unique together with the site", "s": "blue", "at": "unique together with the site"},
     {"t": "Purchase order", "b": "Unique with the site and the revision", "at": "A purchase order number is unique"},
     {"t": "Legacy reference: SITE01/ASSET/10045", "b": "Loaded on every migrated record, searchable", "s": "green", "at": "build a legacy reference"},
     {"t": "Synthetic: a theatre group", "b": "Four 'plant room one' locations merged into one", "s": "red", "at": "a synthetic theatre group"},
     {"t": "Uniqueness gate in staging", "b": "Caught before any load", "s": "green", "at": "A uniqueness gate"}],
   "side": [{"t": "Never internal numeric IDs", "b": "Meaningless to users; differ between copies", "s": "amber", "at": "never build target keys"}]}},
 {"id": "03", "chapter": "Buildings First: Reshaping the Hierarchy", "bar": "Buildings first", "narration":
  "Maximo keeps every place in one locations table, and the parent and child links in the hierarchy table, per location system. "
  "MRI Evolution separates buildings from the locations inside them. So the reshape has three steps. "
  "First, choose the primary location system for each site. Second, apply a written building rule. "
  "For example: a location is a building if its classification is in the building class list. "
  "Third, walk down the tree and assign every lower location to its nearest building ancestor. "
  "A recursive query does the walk in one pass. It carries the building down the tree as it goes, and anything left without a building is listed as an exception for review. "
  "If your copy keeps the location ancestor table current, a simple join gives the same answer without recursion. "
  "The rule matters more than the query. Write it down, run it, and let the estates owner review the exceptions, not the whole estate. "
  "In one synthetic example, a few hundred exceptions took a single afternoon.",
  "visual": {"kind": "flow", "heading": "Reshaping the Hierarchy", "note": "Target names are generic. Confirm for your release.", "nodes": [
     {"t": "1. Primary system", "b": "One location system per site", "s": "blue", "at": "choose the primary location system"},
     {"t": "2. Building rule", "b": "Written, e.g. classification in the building class list", "at": "apply a written building rule"},
     {"t": "3. Nearest building", "b": "Every lower location to its nearest building ancestor", "at": "walk down the tree"},
     {"t": "Recursive query", "b": "One pass; exceptions listed for review", "at": "A recursive query does the walk"},
     {"t": "Review exceptions", "b": "Not the whole estate", "s": "green", "at": "review the exceptions"}]}},
 {"id": "04", "chapter": "Assets and Classifications", "bar": "Assets and classes", "narration":
  "Classifications are usually the most debated mapping, because they're many to one. Several Maximo classes become one asset type in the target. "
  "And every attribute needs one of four outcomes. "
  "Map it, when a compatible target field exists. Merge it, when several attributes form one field, like make and model. "
  "Keep it as a note, when engineers need it but there's no field. Or archive only, when nobody needs it day to day. "
  "Asset specifications are stored one row per attribute, so you pivot them into one row per asset for the load. "
  "Watch string joins. On SQL SERVER, joining two strings with a plus sign returns nothing if either is missing. Use concat with a separator, or coalesce each part. "
  "A question we often hear: how do you stop the classification workshop running for weeks? "
  "Bring data, not opinions. A list of every class with its asset count and attribute usage settles most arguments in a day.",
  "visual": {"kind": "multi", "scenes": [
     cards("Four Outcomes per Attribute", [
       ("Map", "A compatible target field exists", "Map it, when", "blue"),
       ("Merge", "Several attributes form one field: make and model", "Merge it, when"),
       ("Note", "Engineers need it, no field", "Keep it as a note"),
       ("Archive only", "Nobody needs it day to day", "Or archive only"),
       ("Pivot specifications", "One row per attribute → one row per asset", "you pivot them into one row per asset", "green"),
       ("SQL SERVER string joins", "+ returns NULL if either side is NULL: use CONCAT_WS or COALESCE", "Watch string joins", "amber")],
       cols=3, end="A question we often hear"),
     q("How do you stop the classification workshop running for weeks?", "A question we often hear")]}},
 {"id": "05", "chapter": "Planned Maintenance Without a Flood", "bar": "Planned maintenance", "narration":
  "Planned maintenance is where a mapping looks right on paper and goes wrong on the first morning. Frequency and unit map to the schedule frequency. "
  "Job plans and their tasks become task instructions. "
  "Preventive maintenance sequences, where a bigger job replaces a smaller one every few visits, often need a visit pattern or several schedules. "
  "And routes are often rebuilt rather than migrated. "
  "Above all, carry the last-done and next-due dates. Without them, the target assumes every schedule has never been done and generates every visit as overdue. "
  "Check the overdue list at cut-off too. Some schedules really are overdue in Maximo, and the planner should know each one by name before go-live, rather than discover them on a dashboard. "
  "Then test generation on a pilot before the full load: three months of visits, compared with the Maximo forecast. "
  "In a synthetic stadium, that test caught seasonal schedules generating visits all through the closed season, before any engineer saw them.",
  "visual": {"kind": "cards", "heading": "Planned Maintenance Mapping", "cols": 3, "items": [
     {"t": "Frequency and unit", "b": "→ schedule frequency", "s": "blue", "at": "Frequency and unit map"},
     {"t": "Job plans and tasks", "b": "→ task instructions", "at": "Job plans and their tasks"},
     {"t": "Sequences and routes", "b": "Visit patterns; routes often rebuilt", "at": "Preventive maintenance sequences"},
     {"t": "Carry last-done and next-due", "b": "Or every visit is overdue", "s": "red", "at": "carry the last-done and next-due dates"},
     {"t": "Check the overdue list", "b": "Known by name before go-live", "s": "amber", "at": "Check the overdue list"},
     {"t": "Pilot generation", "b": "Three months vs the Maximo forecast", "s": "green", "at": "test generation on a pilot"}]}},
 {"id": "06", "chapter": "Work, Purchasing and Stores", "bar": "Work, purchasing, stores", "narration":
  "Open work orders become tasks. Status goes through the value map from its internal value. Priority goes through a map too, and agree what priority one means on both sides. "
  "Asset and location become references to records already loaded. And don't forget long descriptions. "
  "They sit in a separate table, and they're where engineers keep access notes and hazards. "
  "For purchasing, use the current revision only, and move the outstanding quantity and value on each line. Received and paid history goes to the archive. "
  "For stores, load opening balances per storeroom and bin at the cut-off, and reconcile both quantity and value. "
  "A question we often hear: what about work logs, planned labour and materials on the open work orders? "
  "Decide per item, and write the decision down. They can travel as structured lines, if the target supports them for your release. "
  "They can travel as a short summary note on the task. Or they can stay in the archive, linked by the legacy reference. "
  "Most programmes choose a summary note for logs, and structured lines only for materials still to be issued.",
  "visual": {"kind": "multi", "scenes": [
     cards("Work, Purchasing and Stores", [
       ("Open work orders → tasks", "Status and priority through value maps", "Open work orders become tasks", "blue"),
       ("Long descriptions", "Access notes and hazards, in a separate table", "don't forget long descriptions", "amber"),
       ("Purchasing", "Current revision · outstanding quantity and value", "For purchasing", "green"),
       ("Stores", "Opening balances per storeroom and bin at cut-off", "For stores")],
       cols=2, end="A question we often hear"),
     cards("A Question We Often Hear", [
       ("What about work logs, planned labour and materials?", "", "A question we often hear", "amber"),
       ("Decide per item", "Structured lines · summary note · archive", "Decide per item", "green")],
       cols=1, start="A question we often hear")]}},
 {"id": "07", "chapter": "References Between Records", "bar": "References", "narration":
  "In MRI Evolution, a task points to its building, location, asset, trade and client through identifiers the target manages itself. "
  "They can differ between test, user acceptance testing and live. "
  "So agree with your provider how references are resolved: by code at load time, or in two passes, loading parents, exporting their identifiers, and resolving children in staging. "
  "A question we often hear: can we save time by reusing the test load files in live? "
  "Never. Rebuild the load files for each environment, and run a reference check before each load. A file built for test carries test's identifiers. "
  "In live, at best it's rejected. At worst, it loads and points to the wrong records, and nobody notices until an engineer is sent to the wrong building.",
  "visual": {"kind": "multi", "scenes": [
     cards("References Between Records", [
       ("Target-managed identifiers", "Building · location · asset · trade · client", "identifiers the target manages itself", "blue"),
       ("Differ per environment", "Test · user acceptance · live", "They can differ between test", "amber"),
       ("Agree the resolution route", "By code at load time, or two passes", "agree with your provider how references are resolved", "green")],
       end="A question we often hear"),
     q("Can we save time by reusing the test load files in live?", "A question we often hear")]}},
 {"id": "08", "chapter": "Seven Waves", "bar": "Seven waves", "narration":
  "Now the load order, in seven waves. One: reference data, such as value lists, statuses, priorities, trades and asset types. "
  "Two: parties, meaning clients, suppliers and engineers. Three: structure, buildings first, then locations level by level. "
  "Four: assets, with their data fields and meters. Five: stores, with opening balances at the cut-off. "
  "Six: planned maintenance, task instructions and schedules with their last-done dates. And seven: open transactions, so tasks, purchase orders and invoices. "
  "Between every wave, run a check before starting the next. After wave three, for example: is there any location whose building didn't arrive in the target export? "
  "A missing reference found after wave three costs minutes. Found in wave seven, it costs a reload. "
  "In a synthetic airport retail estate, the team loaded open tasks before the last batch of locations, to save an evening. "
  "Two hundred tasks were rejected and had to be fixed by hand. The wave order isn't a suggestion.",
  "visual": {"kind": "check", "heading": "Seven Waves, a Gate Between Each", "items": [
     {"t": "1. Reference data", "at": "One: reference data"},
     {"t": "2. Parties", "at": "Two: parties"},
     {"t": "3. Structure: buildings first", "at": "Three: structure"},
     {"t": "4. Assets", "at": "Four: assets"},
     {"t": "5. Stores", "at": "Five: stores"},
     {"t": "6. Planned maintenance", "at": "Six: planned maintenance"},
     {"t": "7. Open transactions", "at": "And seven: open transactions"},
     {"t": "Check before the next wave", "s": "amber", "at": "Between every wave"},
     {"t": "Synthetic: an airport retail estate, 200 rejects", "s": "red", "at": "a synthetic airport retail estate"}]}},
 {"id": "09", "chapter": "Three Takeaways", "bar": "Takeaways", "narration":
  "Let's bring it together. Three ideas to take away. "
  "Keep structural and value mapping apart, with value maps owned by the business. Decide your buildings first, and reshape everything below them. "
  "And load in waves, with a check at every gate. "
  "The voice in this video is synthetic, and every example is invented.",
  "visual": {"kind": "check", "heading": "Three Takeaways", "items": [
     {"t": "Two layers, kept apart", "at": "Keep structural and value mapping apart"},
     {"t": "Buildings first", "at": "Decide your buildings first"},
     {"t": "Waves with gates", "at": "load in waves"}]}},
 end_sec("EVOM", 3, "with every side-by-side mapping table and query"),
]
