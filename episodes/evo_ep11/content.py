# MRI Evolution Deep Dives, Episode 11: Moving Data Into MRI Evolution From Any Source System.
# Source of truth: scaitechs.com article "Moving Data Into MRI Evolution From Any Source System: A Generic Method". Narration = captions.
from series_cafm_extra import ep_meta, title_sec, end_sec

EP = ep_meta("EVO", 11, "Article 'Moving Data Into MRI Evolution From Any Source System: A Generic Method' (scaitechs.com, Insights)")
EP["summary"] = "A generic, platform-neutral eight-step method for loading data into MRI Evolution from spreadsheets, a legacy CAFM product or an enterprise asset management platform."
EP["article_url"] = "https://www.scaitechs.com/insights-mri-evolution-data-loads-any-source"
EP["tags"] = "#MRIEvolution #DataMigration #CAFM #FacilitiesManagement #DataQuality"
EP["sections"] = [
 title_sec("EVO", 11),

 {"id": "01", "chapter": "One Method, Any Source", "bar": "One method", "narration":
  "Whether the source is a set of spreadsheets, an older CAFM product or an enterprise asset management platform, moving data into MRI Evolution follows the same broad method. "
  "The risks are familiar: data that looks complete but is not, structures that do not line up, and a cut-over weekend that runs out of time. "
  "Import formats and supported routes vary by version, edition and hosting. MRI's UK G-Cloud listing describes CSV and XML import, exports and documented web services. Confirm the routes available to you with MRI before designing anything.",
  "visual": {"kind": "flow", "heading": "Any source, one method", "nodes": [
     {"t": "Spreadsheets", "at": "a set of spreadsheets"},
     {"t": "Legacy CAFM", "at": "an older CAFM product"},
     {"t": "EAM platform", "at": "an enterprise asset management platform"},
     {"t": "MRI Evolution", "s": "blue", "at": "into MRI Evolution follows"}],
     "band": {"t": "Confirm the routes first", "b": "Import formats and supported routes vary by version, edition and hosting", "s": "amber", "at": "Confirm the routes available"}}},

 {"id": "02", "chapter": "Scope, Target and Profile", "bar": "Scope and profile", "narration":
  "Step one: decide what to move. Must migrate: the hierarchy, the active register, live PPM schedules, open jobs, contacts and suppliers for live work, and compliance evidence. "
  "Migrate as history, if feasible: closed jobs for a defined period, often two to five years. Archive, do not migrate: very old history and obsolete assets. Get the scope signed off. "
  "Step two: understand the target model, and build a data dictionary of each entity, its mandatory fields, its reference lists and its load order. "
  "Step three: profile the source: counts, completeness, distinct values, duplicates and orphans. Spreadsheets need the most profiling. Legacy CAFM brings years of retired codes. An EAM platform is well structured but modelled for engineering assets, so the main effort is translating classifications and location depth.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "cards", "heading": "Step 1: scope", "end": "Step two", "items": [
       {"t": "Must migrate", "b": "Hierarchy · active assets · live PPM · open jobs · evidence", "s": "blue", "at": "Must migrate"},
       {"t": "As history, if feasible", "b": "Closed jobs, often two to five years", "at": "Migrate as history"},
       {"t": "Archive", "b": "Old history · obsolete assets", "s": "amber", "at": "Archive, do not migrate"}]},
     {"kind": "cards", "heading": "Steps 2 and 3: target and profile", "start": "Step two", "items": [
       {"t": "Target data dictionary", "b": "Entities · mandatory fields · lists · load order", "s": "navy", "at": "build a data dictionary"},
       {"t": "Profile the source", "b": "Counts · completeness · duplicates · orphans", "s": "blue", "at": "profile the source"},
       {"t": "Each source differs", "b": "Spreadsheets · legacy codes · engineering models", "s": "amber", "at": "Spreadsheets need the most profiling"}]}]}},

 {"id": "03", "chapter": "Map, Transform and Cleanse", "bar": "Map and cleanse", "narration":
  "Step four: map and transform, in a single, version-controlled mapping specification the business can read. For each target field, record the source, the rule in plain English, the default, the validation, and the owner who approved it. "
  "Mapping two hundred legacy problem codes to forty new ones is a business decision, not a technical one, so run workshops with the people who use them. "
  "Step five: decide where each fix happens. In the source, when the source stays in use. In staging, for consistent rules, such as GF, Ground and Level 0 becoming Ground Floor. After load, only for a few records needing human judgement, with an owner.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "window", "title": "Mapping specification (mock-up)", "end": "Step five", "rows": [
       {"t": "Source field", "b": "One or more source columns", "at": "record the source"},
       {"t": "Rule in plain English", "b": "Readable by the business", "at": "the rule in plain English"},
       {"t": "Default and validation", "b": "When blank · what is valid", "at": "the default, the validation"},
       {"t": "Approved by", "b": "Named business owner", "s": "blue", "at": "the owner who approved it"}],
      "side": [{"t": "Codes are a business decision", "b": "Two hundred codes to forty, in workshops", "s": "navy", "at": "a business decision, not a technical one"}],
      "note": "Mock-up, synthetic"},
     {"kind": "cards", "heading": "Step 5: where each fix happens", "start": "Step five", "items": [
       {"t": "In the source", "b": "When it stays in use", "at": "In the source"},
       {"t": "In staging", "b": "Consistent rules · GF to Ground Floor", "s": "blue", "at": "In staging"},
       {"t": "After load", "b": "A few records, with an owner", "s": "amber", "at": "After load, only"}]}]}},

 {"id": "04", "chapter": "Load, Reconcile and Cut Over", "bar": "Load and cut over", "narration":
  "Step six: load in dependency order: reference data, the location hierarchy from the top, suppliers and contacts, assets, task content, PPM schedules, open jobs, history, then documents. Test first, then run at least one full rehearsal. "
  "Step seven: reconcile in three layers: counts, so every record is accounted for; rules, such as valid references and no orphans; and business checks, where site managers review their own sites and next month's PPM. Keep the results as evidence. "
  "Step eight: plan the cut-over hour by hour, from freezing the source to switching users, devices and integrations, and always agree a fallback.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "flow", "heading": "Step 6: load order", "w": 280, "end": "Step seven", "nodes": [
       {"t": "Reference data", "at": "reference data"}, {"t": "Locations", "at": "the location hierarchy from the top"},
       {"t": "Suppliers and contacts", "at": "suppliers and contacts"}, {"t": "Assets", "at": "assets, task content"},
       {"t": "Task content", "at": "task content"}, {"t": "PPM schedules", "at": "PPM schedules, open jobs"},
       {"t": "Open jobs", "at": "open jobs, history"}, {"t": "History and documents", "at": "then documents"}]},
     {"kind": "cards", "heading": "Steps 7 and 8", "start": "Step seven", "items": [
       {"t": "Counts", "b": "Every record accounted for", "at": "counts, so every record"},
       {"t": "Rules", "b": "Valid references · no orphans", "at": "rules, such as valid references"},
       {"t": "Business checks", "b": "Site managers review their sites", "s": "blue", "at": "business checks"},
       {"t": "Cut-over and fallback", "b": "Hour by hour, with a fallback", "s": "amber", "at": "plan the cut-over hour by hour"}]}]}},

 {"id": "05", "chapter": "Pitfalls and Summary", "bar": "Pitfalls", "narration":
  "The common pitfalls: underestimating spreadsheets, leaving reference data to the end, no rehearsal, migrating rubbish such as dead schedules, and no sign-off evidence. "
  "The source system changes the detail. The discipline stays the same: agree scope, understand the target, profile, map with business-approved rules, cleanse in the right place, load in order, reconcile at three levels, and rehearse the cut-over.",
  "visual": {"kind": "cards", "heading": "Common pitfalls", "cols": 3, "items": [
     {"t": "Underestimating spreadsheets", "s": "amber", "at": "underestimating spreadsheets"},
     {"t": "Reference data last", "s": "red", "at": "leaving reference data to the end"},
     {"t": "No rehearsal", "s": "red", "at": "no rehearsal"},
     {"t": "Migrating rubbish", "s": "amber", "at": "migrating rubbish"},
     {"t": "No sign-off evidence", "s": "amber", "at": "no sign-off evidence"},
     {"t": "Same discipline, any source", "s": "green", "at": "The discipline stays the same"}]}},

 end_sec("EVO", 11),
]
