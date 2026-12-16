# Building Safety and Asset Data, Episode 6: Worked Example, Golden Thread Data for Twelve High-Rise Blocks.
# Source of truth: scaitechs.com article "Golden Thread Data for Twelve High-Rise Residential Blocks" (illustrative scenario). Synthetic only.
from series_cafm_extra import ep_meta, title_sec, end_sec, synthetic_sec

EP = ep_meta("BSAD", 6, "Article 'Golden Thread Data for Twelve High-Rise Residential Blocks' (scaitechs.com, Insights, illustrative scenario)")
EP["summary"] = "A synthetic worked example: a housing organisation with twelve high-rise blocks in IBM Maximo 7.6 makes its maintenance records evidence-ready in sixteen weeks, using only standard features."
EP["article_url"] = "https://www.scaitechs.com/insights-scenario-high-rise-golden-thread"
EP["tags"] = "#GoldenThread #BuildingSafety #Maximo #AssetData #FacilitiesManagement #WorkedExample"
EP["sections"] = [
 title_sec("BSAD", 6),
 synthetic_sec("synthetic scenario",
  "This worked example is a synthetic scenario, built for teaching. It does not describe any real organisation, building, person or engagement."),

 {"id": "02", "chapter": "The Situation", "narration":
  "A housing association manages around 9,000 homes, including 12 residential blocks of 8 to 16 storeys, all higher-risk buildings in England. "
  "Maintenance runs in IBM Maximo 7.6, with an upgrade to Maximo Application Suite 9.2 planned next year. Certificates sit in a separate document library. "
  "A trial request for the full maintenance history of the fire doors on floor 9 of Block 4 took three people four days, and still had gaps. "
  "The constraints: no budget for new software this year, changes that must survive the upgrade, standard product features only, and no major process changes for the contractor mid-contract.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "cards", "heading": "The situation", "end": "The constraints", "items": [
       {"t": "12 high-rise blocks", "b": "8 to 16 storeys · about 9,000 homes", "s": "navy", "at": "12 residential blocks"},
       {"t": "IBM Maximo 7.6", "b": "Upgrade to Maximo Application Suite 9.2 next year", "s": "blue", "at": "Maintenance runs in IBM Maximo 7.6"},
       {"t": "Trial request", "b": "Three people, four days, still gaps", "s": "red", "at": "took three people four days"}]},
     {"kind": "cards", "heading": "Constraints", "cols": 2, "start": "The constraints", "items": [
       {"t": "No new software budget", "at": "no budget for new software"},
       {"t": "Must survive the upgrade", "at": "must survive the upgrade"},
       {"t": "Standard features only", "at": "standard product features only"},
       {"t": "No mid-contract process changes", "at": "no major process changes"}]}]}},

 {"id": "03", "chapter": "Scope and Profiling", "bar": "Profiling", "narration":
  "First, the compliance lead confirms the 12 blocks and the accountable persons. The team agrees nine safety-critical classes, from flat entrance and communal fire doors to dampers, alarms, dry risers, vents, emergency lighting and lifts, with mandatory fields for each. "
  "Then read-only queries profile the standard asset, location, preventive maintenance and work order objects. "
  "The synthetic profile shows only 9 of 12 blocks with a complete floor-level hierarchy. 1,064 fire doors recorded against 1,610 expected, with 71 records representing a whole set of doors. "
  "38 safety-critical assets with no location, 112 probable duplicates, 23% of inspection work orders closed with no result, 146 failed inspections with no linked remedial work, and no audit on completion fields.",
  "visual": {"kind": "cards", "heading": "The profile (synthetic)", "cols": 3, "items": [
     {"t": "9 of 12", "b": "Blocks with full floor hierarchy", "s": "amber", "at": "only 9 of 12 blocks"},
     {"t": "1,064 of 1,610", "b": "Fire doors recorded vs expected", "s": "red", "at": "1,064 fire doors recorded"},
     {"t": "71 door sets", "b": "One record, many doors", "s": "red", "at": "71 records representing"},
     {"t": "38 and 112", "b": "No location · probable duplicates", "s": "amber", "at": "38 safety-critical assets"},
     {"t": "23% and 146", "b": "No result · unlinked failures", "s": "red", "at": "23% of inspection work orders"},
     {"t": "No audit", "b": "On completion fields", "s": "red", "at": "no audit on completion fields"}]}},

 {"id": "04", "chapter": "Fixing the Data", "bar": "Fixing the data", "narration":
  "The fixes follow a deliberate order. Fix the hierarchy first: missing floors are added to the three incomplete blocks, and duplicate locations retired with a cross-reference. "
  "Split grouped assets: the 71 door sets become individual records, one per door, tagged on site. Old work orders stay on the retired set record, with a reference from each new door, so no history is lost. "
  "Resolve duplicates with a survivor rule, keeping the record with the most work history, and locate orphans from survey data.",
  "visual": {"kind": "flow", "heading": "Fixing the data, in order", "nodes": [
     {"t": "Hierarchy first", "b": "Missing floors added · duplicates retired", "at": "Fix the hierarchy first"},
     {"t": "Split door sets", "b": "One record per door · history linked", "s": "blue", "at": "Split grouped assets"},
     {"t": "Duplicates and orphans", "b": "Survivor rule · survey data", "at": "Resolve duplicates"}]}},

 {"id": "05", "chapter": "Evidence, Audit and Reporting", "bar": "Evidence and audit", "narration":
  "Next, tighten evidence capture with standard configuration: results become required when inspection work orders close, and remedial jobs are raised as follow-up work, keeping the link. "
  "The standard eAudit feature is switched on for status, location, completion date and result fields. Certificates are tagged with the asset or location reference. "
  "A Microsoft Power BI report shows each block's completeness, statutory tasks due versus done, unlinked failures and overdue remedials. "
  "Finally, the data standard, audit settings and history retention are written into the upgrade requirements.",
  "visual": {"kind": "check", "heading": "Evidence, audit and reporting", "items": [
     {"t": "Results required on closure", "at": "results become required"},
     {"t": "Remedials raised as follow-up work", "at": "raised as follow-up work"},
     {"t": "eAudit on key fields", "at": "The standard eAudit feature"},
     {"t": "Certificates tagged with references", "at": "Certificates are tagged"},
     {"t": "Power BI report per block", "at": "A Microsoft Power BI report"},
     {"t": "Written into the upgrade requirements", "s": "blue", "at": "written into the upgrade requirements"}]}},

 {"id": "06", "chapter": "Outcome and Lessons", "bar": "Outcome and lessons", "narration":
  "After sixteen weeks, in this synthetic example, all 12 blocks have a complete hierarchy, 98% of expected fire doors are recorded individually, and no safety-critical asset lacks a location. "
  "The full fire door history for one floor now takes under an hour instead of four days. "
  "The lessons: start with the hierarchy. Grouped assets hide evidence, so split them but keep history linked. Mandatory fields work only when operatives understand why. "
  "Audit history cannot be created after the event. And write today's fixes into the next upgrade's requirements.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "cards", "heading": "Outcome after 16 weeks (synthetic)", "end": "The lessons", "items": [
       {"t": "12 of 12", "b": "Blocks with full hierarchy", "s": "green", "at": "all 12 blocks"},
       {"t": "98%", "b": "Fire doors recorded individually", "s": "green", "at": "98% of expected fire doors"},
       {"t": "Under 1 hour", "b": "Was 4 days for one floor", "s": "green", "at": "under an hour"}]},
     {"kind": "check", "heading": "Lessons", "start": "The lessons", "items": [
       {"t": "Start with the hierarchy", "at": "start with the hierarchy"},
       {"t": "Split grouped assets, keep history", "at": "Grouped assets hide evidence"},
       {"t": "Explain mandatory fields", "at": "operatives understand why"},
       {"t": "Switch audit on before you need it", "at": "cannot be created after the event"},
       {"t": "Fixes into upgrade requirements", "at": "next upgrade's requirements"}]}]}},

 end_sec("BSAD", 6),
]
