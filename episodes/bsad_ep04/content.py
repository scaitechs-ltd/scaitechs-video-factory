# Building Safety and Asset Data, Episode 4: Asset Register Data Quality.
# Source of truth: scaitechs.com article "Asset Register Data Quality: How to Measure It, Fix It and Keep It". Narration = captions.
from series_cafm_extra import ep_meta, title_sec, end_sec

EP = ep_meta("BSAD", 4, "Article 'Asset Register Data Quality: How to Measure It, Fix It and Keep It' (scaitechs.com, Insights)")
EP["summary"] = "Survey figures on asset register accuracy, six data quality dimensions, desk and field checks, how to fix a register and how to keep it accurate."
EP["article_url"] = "https://www.scaitechs.com/insights-asset-register-data-quality"
EP["tags"] = "#AssetRegister #DataQuality #CAFM #FacilitiesManagement #AssetManagement #Maximo #MRIEvolution"
EP["sections"] = [
 title_sec("BSAD", 4),

 {"id": "01", "chapter": "The Uncomfortable Numbers", "bar": "The numbers", "narration":
  "Every FM contract, lifecycle plan and compliance report starts from the asset register. If the register is wrong, everything built on it is wrong too. "
  "Industry surveys suggest accurate registers are still the exception. Trade press coverage of SFG20's State of Facilities Management 2026 report, from nearly 200 built environment professionals, reported that only 15% said their register was 100% accurate. "
  "Nearly one in ten had no register at all. Half still held at least part of it in spreadsheets. And 38% did not update their registers, or did not know how often they were reviewed. "
  "These are self-reported figures from a modest sample, so we treat them as an indication. But they match a familiar pattern: most registers are partly right, and nobody is sure which part.",
  "visual": {"kind": "cards", "heading": "Survey figures (self-reported, 2026)", "cols": 2, "items": [
     {"t": "15%", "b": "Say their register is 100% accurate", "s": "red", "at": "only 15% said"},
     {"t": "Nearly 1 in 10", "b": "Have no asset register at all", "s": "red", "at": "Nearly one in ten"},
     {"t": "50%", "b": "Hold at least part of it in spreadsheets", "s": "amber", "at": "Half still held"},
     {"t": "38%", "b": "Do not update it, or do not know how often", "s": "amber", "at": "And 38% did not update"}],
     "note": "Source: trade press coverage of SFG20, State of Facilities Management 2026"}},

 {"id": "02", "chapter": "Six Dimensions of Accurate", "bar": "Six dimensions", "narration":
  "Accurate is often used as one word for several different properties. We break it into six dimensions. "
  "Completeness: every asset that should be there is there, with mandatory fields populated. "
  "Accuracy: the register matches what is physically on site. Uniqueness: each physical asset appears once. "
  "Consistency: the same thing is described the same way everywhere. Timeliness: changes are recorded promptly. "
  "And hierarchy integrity: every asset sits in a valid location, and the structure matches the real building. "
  "Each dimension has a different cause and a different fix. Duplicates usually come from migrations, missing fields from weak entry rules, inaccuracy from no verification cycle, and hierarchy problems from building changes nobody recorded.",
  "visual": {"kind": "cards", "heading": "Six dimensions", "cols": 3, "items": [
     {"t": "Completeness", "b": "Everything there, fields populated", "at": "Completeness: every asset"},
     {"t": "Accuracy", "b": "Matches what is on site", "at": "Accuracy: the register matches"},
     {"t": "Uniqueness", "b": "Each asset appears once", "at": "Uniqueness: each physical asset"},
     {"t": "Consistency", "b": "Described the same way", "at": "Consistency: the same thing"},
     {"t": "Timeliness", "b": "Changes recorded promptly", "at": "Timeliness: changes"},
     {"t": "Hierarchy integrity", "b": "Valid locations, real structure", "s": "blue", "at": "hierarchy integrity"}]}},

 {"id": "03", "chapter": "A Useful Public Reference", "bar": "Public reference", "narration":
  "For a published structure, the UK government's Facilities Management Standard 002, Asset Data, is worth reading even if it does not apply to you. "
  "It is mandatory for central government organisations with property responsibilities. It defines core fields, uses a site, building, floor, space and asset hierarchy, references condition ratings and criticality codes, "
  "and expects an initial verification, regular sample surveys, documented change control and regular data quality checks.",
  "visual": {"kind": "flow", "heading": "Facilities Management Standard 002: the hierarchy", "nodes": [
     {"t": "Site"}, {"t": "Building"}, {"t": "Floor"}, {"t": "Space"}, {"t": "Asset", "s": "blue", "at": "space and asset hierarchy"}],
     "band": {"t": "Expected routines", "b": "Initial verification · sample surveys · change control · regular quality checks", "s": "navy", "at": "expects an initial verification"}}},

 {"id": "04", "chapter": "How to Measure", "bar": "Measure", "narration":
  "Do not trust a single overall accuracy percentage that nobody can explain. Run a short, repeatable set of desk checks against the CAFM data. "
  "Completeness: the share of in-scope assets with every mandatory field, and buildings missing a required class, such as a residential block with no fire doors recorded. "
  "Uniqueness: assets sharing a serial number, or the same class, location and description. Consistency: classifications that do not match descriptions, values outside agreed lists, mixed units. "
  "Timeliness: verification dates older than the agreed cycle. Hierarchy integrity: assets with no location, locations with no parent. "
  "Desk checks cannot tell you whether a boiler is really where the register says, so add sample surveys on site and rotate them across the register. "
  "Score each check, and score safety-critical classes separately, because 95% across the register can hide 70% on fire doors.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "cards", "heading": "Desk checks", "cols": 3, "end": "Desk checks cannot tell you", "items": [
       {"t": "Completeness", "b": "Mandatory fields · missing classes", "at": "Completeness: the share"},
       {"t": "Uniqueness", "b": "Shared serials · same class and place", "at": "Uniqueness: assets sharing"},
       {"t": "Consistency", "b": "Lists · descriptions · units", "at": "Consistency: classifications"},
       {"t": "Timeliness", "b": "Verification older than the cycle", "at": "Timeliness: verification dates"},
       {"t": "Hierarchy", "b": "No location · no parent", "at": "Hierarchy integrity: assets with no location"}]},
     {"kind": "cards", "heading": "Field checks and scoring", "start": "Desk checks cannot tell you", "items": [
       {"t": "Sample surveys", "b": "On site, rotated across the register", "s": "blue", "at": "add sample surveys on site"},
       {"t": "Score safety-critical classes apart", "b": "95% overall can hide 70% on fire doors", "s": "amber", "at": "score safety-critical classes separately"}]}]}},

 {"id": "05", "chapter": "How to Fix", "bar": "Fix", "narration":
  "Fixing a register is a project with an end, followed by a routine that keeps it fixed. "
  "Agree the data standard first: classes, mandatory fields, naming, condition scale, criticality and hierarchy levels. Without it, every fix is opinion. "
  "Fix the hierarchy before the assets. Resolve duplicates with a rule, not a hunch, such as keeping the record with the most work order history, and keep a cross-reference. "
  "Prioritise by risk, starting with statutory and safety-critical classes. Verify on site where the desk cannot. And record every change, so the clean-up itself is auditable. "
  "Maximo and MRI Evolution both support these steps with standard capability. Bulk loading tools are powerful, so always use a dry run and a reconciliation report.",
  "visual": {"kind": "flow", "heading": "How to fix a register", "w": 300, "nodes": [
     {"t": "1. Standard", "b": "Agree it first", "at": "Agree the data standard first"},
     {"t": "2. Hierarchy", "b": "Before the assets", "at": "Fix the hierarchy before the assets"},
     {"t": "3. Duplicates", "b": "A survivor rule", "at": "Resolve duplicates with a rule"},
     {"t": "4. Risk first", "b": "Statutory classes", "at": "Prioritise by risk"},
     {"t": "5. Verify on site", "b": "Where the desk cannot", "at": "Verify on site"},
     {"t": "6. Log changes", "b": "An auditable clean-up", "s": "green", "at": "record every change"}],
     "band": {"t": "Bulk loads", "b": "Always a dry run and a reconciliation report", "s": "amber", "at": "always use a dry run"}}},

 {"id": "06", "chapter": "How to Keep It Accurate", "bar": "Keep it accurate", "narration":
  "A register cleaned once and then left will drift back within a year or two. Keeping it accurate needs four things. "
  "Ownership: a named owner for the register, and owners for each major asset class. "
  "Rules at the point of entry: mandatory fields, valid lists and duplicate warnings, so bad data is stopped rather than cleaned later. "
  "Change triggered by work: when an engineer replaces, removes or finds an asset, the work order process updates the register. "
  "And a measurement rhythm: the same desk checks monthly, rolling surveys, and scores reported to the data owners. "
  "Migrations and mobilisations are the moment of truth: the cheapest point to measure and fix the register, and the point where duplicates multiply if nobody is checking.",
  "visual": {"kind": "cards", "heading": "Four things that keep it accurate", "cols": 2, "items": [
     {"t": "Ownership", "b": "Register owner and class owners", "s": "blue", "at": "Ownership: a named owner"},
     {"t": "Rules at entry", "b": "Mandatory fields · lists · duplicate warnings", "at": "Rules at the point of entry"},
     {"t": "Change from work", "b": "Work orders update the register", "at": "Change triggered by work"},
     {"t": "Measurement rhythm", "b": "Monthly checks · rolling surveys", "s": "green", "at": "a measurement rhythm"}]}},

 end_sec("BSAD", 4),
]
