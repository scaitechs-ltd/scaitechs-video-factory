# Building Safety and Asset Data, Episode 5: Keeping Asset Data Accurate Through Migrations and Business as Usual.
# Source of truth: scaitechs.com article of the same title (Insights, v58.10). Narration = captions.
from series_cafm_extra import ep_meta, title_sec, end_sec

EP = ep_meta("BSAD", 5, "Article 'Keeping Asset Data Accurate Through Migrations and Business as Usual' (scaitechs.com, Insights)")
EP["summary"] = "A seven-step data workstream for migrations, upgrades and mobilisations, and the business-as-usual routine that keeps the register accurate afterwards."
EP["article_url"] = "https://www.scaitechs.com/insights-asset-data-migrations-bau"
EP["tags"] = "#DataMigration #AssetData #CAFM #FacilitiesManagement #Maximo #MaximoApplicationSuite #MRIEvolution"
EP["sections"] = [
 title_sec("BSAD", 5),

 {"id": "01", "chapter": "Two Different Problems", "bar": "Two problems", "narration":
  "Asset data goes wrong in two quite different ways. The first is sudden: a migration, an upgrade or a mobilisation moves thousands of records in a weekend, and the errors arrive all at once. "
  "The second is slow: small changes on site are not recorded, and the register drifts away from reality. "
  "Most organisations manage one reasonably well and neglect the other. This episode covers both, starting with migrations.",
  "visual": {"kind": "cards", "heading": "Two ways asset data goes wrong", "items": [
     {"t": "Sudden", "b": "Migrations, upgrades and mobilisations", "s": "red", "at": "The first is sudden"},
     {"t": "Slow", "b": "Unrecorded changes on site", "s": "amber", "at": "The second is slow"}]}},

 {"id": "02", "chapter": "Data Is a Workstream", "bar": "A workstream", "narration":
  "The most common mistake in a CAFM migration is to treat data as something loaded near the end. Data is its own workstream, with design, build, test and acceptance stages, a lead, a plan and a place on the risk register from the first week. "
  "Step one: profile before you map. For each object, find record counts by status, site and class, the share of mandatory fields populated, duplicates, orphans, the value lists actually in use, and date outliers. "
  "It takes days, not weeks, and it changes the conversation. Instead of we will migrate the asset register, the project can say: we will migrate 41,200 assets, of which 3,100 are probable duplicates and 1,800 have no valid location, and here is the plan.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "cards", "heading": "Step 1: profile before you map", "cols": 3, "end": "It takes days, not weeks", "items": [
       {"t": "Counts", "b": "By status, site and class", "at": "record counts by status"},
       {"t": "Field fill", "b": "Mandatory fields populated", "at": "the share of mandatory fields"},
       {"t": "Duplicates", "b": "And near duplicates", "at": "duplicates, orphans"},
       {"t": "Orphans", "b": "No location, no asset", "at": "orphans"},
       {"t": "Value lists", "b": "In use versus intended", "at": "the value lists actually in use"},
       {"t": "Outliers", "b": "Date ranges", "at": "date outliers"}]},
     {"kind": "cards", "heading": "A different conversation (synthetic example)", "start": "It takes days, not weeks", "items": [
       {"t": "41,200 assets", "b": "In scope", "s": "navy", "at": "41,200 assets"},
       {"t": "3,100", "b": "Probable duplicates", "s": "amber", "at": "3,100 are probable duplicates"},
       {"t": "1,800", "b": "No valid location", "s": "red", "at": "1,800 have no valid location"}]}]}},

 {"id": "03", "chapter": "Standard, History and Cleansing", "bar": "Standard and history", "narration":
  "Step two: agree the target data standard with the people who will own the data afterwards. "
  "Moving from Maximo 7.6 to Maximo Application Suite 9.2, the core objects carry across in recognisable form, which tempts a lift and shift. Resist it for the data standard: retire obsolete classes and statuses, and tidy the hierarchy. "
  "Between different products, such as into MRI Evolution, map at field level, document every rule, and keep the source key on the target record. "
  "Step three: decide what to do with history: full history, a recent window, statutory history only, or an archive in a reporting store. Take that decision deliberately, with the compliance lead, and do the same for audit history. "
  "Step four: cleanse in the source where you can, because the people who know the data still work there. Log every in-transit rule.",
  "visual": {"kind": "cards", "heading": "Steps 2 to 4", "items": [
     {"t": "2. Target standard", "b": "Agreed with future owners · keep the source key", "s": "blue", "at": "Step two"},
     {"t": "3. History decision", "b": "Full · window · statutory only · archive", "s": "amber", "at": "Step three"},
     {"t": "4. Cleanse in the source", "b": "Log every in-transit rule", "s": "green", "at": "Step four"}]}},

 {"id": "04", "chapter": "Reconcile and Accept", "bar": "Reconcile and accept", "narration":
  "Step five: reconcile, then reconcile again, after every trial load, in three layers. "
  "Counts: extracted, transformed, rejected and loaded, by object, site and status. Sums and keys: totals of numeric fields, and key-by-key comparison. "
  "Business checks: every building in scope has its fire doors, every statutory planned task has a next due date, every open work order points to an active asset. Rejected records go back to an owner with a reason. "
  "Step six: make acceptance measurable before the first trial load. For example, all safety-critical assets loaded with valid locations, and 99.5% of assets passing mandatory field checks. "
  "Step seven: plan the first ninety days, with daily data checks, a fast path for fixes and a clear handover to the business-as-usual owner.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "flow", "heading": "Step 5: three layers of reconciliation", "end": "Step six", "nodes": [
       {"t": "Counts", "b": "Extracted · rejected · loaded", "at": "Counts: extracted"},
       {"t": "Sums and keys", "b": "Totals and key-by-key", "at": "Sums and keys"},
       {"t": "Business checks", "b": "Fire doors · due dates · active assets", "s": "blue", "at": "Business checks"}]},
     {"kind": "cards", "heading": "Steps 6 and 7", "start": "Step six", "items": [
       {"t": "6. Measurable acceptance", "b": "Agreed before the first trial load", "s": "green", "at": "make acceptance measurable"},
       {"t": "7. The first ninety days", "b": "Daily checks · fast fixes · handover", "s": "blue", "at": "plan the first ninety days"}]}]}},

 {"id": "05", "chapter": "Business as Usual", "narration":
  "Now the slow problem. Stop bad data at the door: required fields, value lists, classifications and status rules in Maximo, and mandatory fields and controlled lists in MRI Evolution. Use them carefully, because too many mandatory fields lead operatives to type whatever closes the job. "
  "Let the work update the register: when an engineer replaces a pump or finds an unrecorded asset, the work order captures it in structured form. "
  "Measure continuously: the same desk checks every month, published by site and asset class in Microsoft Power BI. "
  "Own the data, with a register owner and class owners. And review the data standard itself once a year.",
  "visual": {"kind": "check", "heading": "The business-as-usual routine", "items": [
     {"t": "Stop bad data at the door", "at": "Stop bad data at the door"},
     {"t": "Let the work update the register", "at": "Let the work update the register"},
     {"t": "Measure every month", "at": "Measure continuously"},
     {"t": "Named owners", "at": "Own the data"},
     {"t": "Review the standard yearly", "at": "review the data standard itself"}]}},

 {"id": "06", "chapter": "Where Migrations and BAU Meet", "bar": "Where they meet", "narration":
  "The best migrations leave behind more than clean data. They leave the profiling queries, reconciliation checks and acceptance thresholds as reusable tools. "
  "The same checks that proved the migration can run every month afterwards. That continuity turns a one-off clean-up into a register that stays accurate.",
  "visual": {"kind": "flow", "heading": "From migration to routine", "nodes": [
     {"t": "Migration tools", "b": "Profiling · reconciliation · thresholds", "at": "the profiling queries"},
     {"t": "Monthly checks", "b": "The same checks, reused", "s": "blue", "at": "can run every month"},
     {"t": "A register that stays accurate", "s": "green", "at": "a register that stays accurate"}]}},

 end_sec("BSAD", 5),
]
