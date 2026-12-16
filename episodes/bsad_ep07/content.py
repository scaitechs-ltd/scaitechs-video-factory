# Building Safety and Asset Data, Episode 7: Worked Example, Asset Register Verification During an FM Mobilisation.
# Source of truth: scaitechs.com article "Asset Register Verification During an FM Contract Mobilisation in MRI Evolution" (illustrative scenario). Synthetic only.
from series_cafm_extra import ep_meta, title_sec, end_sec, synthetic_sec

EP = ep_meta("BSAD", 7, "Article 'Asset Register Verification During an FM Contract Mobilisation in MRI Evolution' (scaitechs.com, Insights, illustrative scenario)")
EP["summary"] = "A synthetic worked example: an FM provider verifies a spreadsheet handover register for 85 buildings during a twelve-week mobilisation into MRI Evolution, with risk-based site surveys."
EP["article_url"] = "https://www.scaitechs.com/insights-scenario-mobilisation-asset-verification"
EP["tags"] = "#Mobilisation #AssetRegister #MRIEvolution #CAFM #FacilitiesManagement #WorkedExample"
EP["sections"] = [
 title_sec("BSAD", 7),
 synthetic_sec("synthetic scenario",
  "This worked example is a synthetic scenario, built for teaching. It does not describe any real organisation, building, person or engagement."),

 {"id": "02", "chapter": "The Situation", "narration":
  "An FM provider has won a five-year hard FM contract covering 85 buildings. Two mixed-use towers, over 18 metres with flats above commercial floors, are treated as higher-risk buildings, with the property owner as principal accountable person. "
  "The provider runs MRI Evolution, and the outgoing provider hands over the register as a set of spreadsheets: inconsistent, partly out of date, and using a different classification scheme. "
  "Mobilisation lasts twelve weeks, planned maintenance starts on day one, and the owner expects the records to support its golden thread information for the towers. "
  "Site surveys can cover every safety-critical asset in the towers, but only a sample elsewhere.",
  "visual": {"kind": "cards", "heading": "The situation", "cols": 2, "items": [
     {"t": "85 buildings", "b": "Five-year hard FM contract", "s": "navy", "at": "covering 85 buildings"},
     {"t": "2 higher-risk towers", "b": "Owner is principal accountable person", "s": "red", "at": "Two mixed-use towers"},
     {"t": "Spreadsheet handover", "b": "Inconsistent and partly out of date", "s": "amber", "at": "as a set of spreadsheets"},
     {"t": "Twelve weeks", "b": "Planned maintenance from day one", "s": "blue", "at": "Mobilisation lasts twelve weeks"}]}},

 {"id": "03", "chapter": "Profile and Map", "bar": "Profile and map", "narration":
  "Step one: combine every spreadsheet into one staging set and profile it. The synthetic profile shows 24,870 rows, 1,120 with no building reference, 1,940 distinct free-text asset types, "
  "3,405 rows with identical description, building and floor, and 6,210 rows whose last service is older than 24 months. "
  "Step two: map the 1,940 types to the provider's standard classes, each with a task standard reference and criticality code. Unmapped types go to engineers for review. "
  "Step three: build the location structure first, from drawings and the owner's records, down to spaces in the towers.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "cards", "heading": "Handover profile (synthetic)", "cols": 3, "end": "Step two", "items": [
       {"t": "24,870", "b": "Rows received", "s": "navy", "at": "24,870 rows"},
       {"t": "1,120", "b": "No building reference", "s": "red", "at": "1,120 with no building reference"},
       {"t": "1,940", "b": "Free-text asset types", "s": "amber", "at": "1,940 distinct"},
       {"t": "3,405", "b": "Probable duplicates", "s": "amber", "at": "3,405 rows"},
       {"t": "6,210", "b": "Last service over 24 months", "s": "red", "at": "6,210 rows"}]},
     {"kind": "flow", "heading": "Map, then build locations", "start": "Step two", "nodes": [
       {"t": "Map types to classes", "b": "Task standard and criticality per class", "at": "map the 1,940 types"},
       {"t": "Engineer review", "b": "For unmapped types", "at": "Unmapped types go to engineers"},
       {"t": "Locations first", "b": "Down to spaces in the towers", "s": "blue", "at": "build the location structure first"}]}]}},

 {"id": "04", "chapter": "Verify by Risk", "bar": "Verify by risk", "narration":
  "Step four: verify on site by risk. Every safety-critical asset in the two towers is checked for existence, location, identity and condition. A 10% random sample is checked across the other 83 buildings. "
  "In the synthetic survey, of 1,260 tower assets, 1,031 were found as recorded, about 82%, with 96 in the wrong location, 58 not found, and 75 found but missing from the register. "
  "In the sample elsewhere, 87% were found as recorded.",
  "visual": {"kind": "cards", "heading": "Survey results (synthetic)", "items": [
     {"t": "Towers: 100% surveyed", "b": "1,260 safety-critical assets", "s": "navy", "at": "Every safety-critical asset"},
     {"t": "About 82% as recorded", "b": "96 misplaced · 58 not found · 75 unrecorded", "s": "amber", "at": "1,031 were found as recorded"},
     {"t": "Elsewhere: 10% sample", "b": "87% as recorded", "s": "blue", "at": "87% were found as recorded"}]}},

 {"id": "05", "chapter": "Load, Plan and Share", "bar": "Load and share", "narration":
  "Step five: load in waves, the towers first, with a reconciliation after every wave. "
  "Step six: generate planned maintenance per class from the task standard, rather than copying the outgoing provider's schedules, with statutory flags reviewed by the engineering lead. "
  "Step seven: set day-one rules: mandatory results on statutory jobs, a linked follow-on job for every failed inspection, and certificates attached. "
  "Step eight: agree information sharing, with a monthly extract and Microsoft Power BI summary for the owner's golden thread information on the towers.",
  "visual": {"kind": "flow", "heading": "Steps 5 to 8", "nodes": [
     {"t": "5. Load in waves", "b": "Towers first · reconcile each wave", "at": "load in waves"},
     {"t": "6. PPM from the standard", "b": "Not copied from the old provider", "s": "blue", "at": "generate planned maintenance"},
     {"t": "7. Day-one rules", "b": "Results · follow-ons · certificates", "at": "set day-one rules"},
     {"t": "8. Share with the owner", "b": "Monthly extract and Power BI summary", "s": "green", "at": "agree information sharing"}]}},

 {"id": "06", "chapter": "Outcome and Lessons", "bar": "Outcome and lessons", "narration":
  "On day one, in this synthetic example, every asset has a valid location, every tower safety-critical asset has been verified, 1,940 free-text types have become 210 standard classes, and every statutory task carries a criticality code. "
  "The tower data quality score rises from 61 to 96. "
  "The lessons: never take a handover register at face value, so profile it in week one. Build locations before assets. Survey effort should follow risk. "
  "Generate planned maintenance from a standard. And agree early what the property owner needs for its own duties.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "cards", "heading": "Day one in MRI Evolution (synthetic)", "cols": 2, "end": "The lessons", "items": [
       {"t": "100%", "b": "Assets with a valid location", "s": "green", "at": "every asset has a valid location"},
       {"t": "100%", "b": "Tower safety-critical assets verified", "s": "green", "at": "every tower safety-critical asset"},
       {"t": "1,940 to 210", "b": "Free-text types to standard classes", "s": "blue", "at": "have become 210 standard classes"},
       {"t": "61 to 96", "b": "Tower data quality score", "s": "green", "at": "rises from 61 to 96"}]},
     {"kind": "check", "heading": "Lessons", "start": "The lessons", "items": [
       {"t": "Profile the handover in week one", "at": "profile it in week one"},
       {"t": "Locations before assets", "at": "Build locations before assets"},
       {"t": "Survey effort follows risk", "at": "Survey effort should follow risk"},
       {"t": "PPM from a standard", "at": "Generate planned maintenance from a standard"},
       {"t": "Agree the owner's needs early", "at": "what the property owner needs"}]}]}},

 end_sec("BSAD", 7),
]
