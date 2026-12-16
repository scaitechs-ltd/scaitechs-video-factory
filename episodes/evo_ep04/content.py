# MRI Evolution Deep Dives, Episode 4: Planned Preventive Maintenance in MRI Evolution: The Three Layers.
# Source of truth: scaitechs.com article "Planned Preventive Maintenance in MRI Evolution: Schedules, Task Instructions and Compliance". Narration = captions.
from series_cafm_extra import ep_meta, title_sec, end_sec

EP = ep_meta("EVO", 4, "Article 'Planned Preventive Maintenance in MRI Evolution: Schedules, Task Instructions and Compliance' (scaitechs.com, Insights)")
EP["summary"] = "The three layers of a PPM regime in MRI Evolution (task library, schedules, generated work), writing good task instructions, designing and locking schedules, checking generation runs and proving compliance."
EP["article_url"] = "https://www.scaitechs.com/insights-mri-evolution-ppm-schedules"
EP["tags"] = "#MRIEvolution #PPM #PlannedMaintenance #Compliance #CAFM #FacilitiesManagement"
EP["sections"] = [
 title_sec("EVO", 4),

 {"id": "01", "chapter": "Where CAFM Earns Its Keep", "bar": "Why PPM matters", "narration":
  "Planned preventive maintenance is where a CAFM platform earns its keep. Done well, it keeps buildings safe and legal, protects asset life and spreads workload through the year. "
  "Done badly, it floods engineers with duplicate visits, misses statutory checks and leaves managers unable to prove compliance. "
  "Terminology differs between versions, so in this episode task instructions means the steps of a visit, and schedule means the rule for which asset gets which instructions, how often and when. "
  "MRI's public product page describes automating checks against industry-standard or custom PPM schedules, locking SLA targets, tasks and schedules, and showing evidence of compliance. "
  "SFG20 lists MRI Software among its digital partners; the integration needs an SFG20 licence, so ask which options apply to your edition.",
  "visual": {"kind": "cards", "heading": "PPM: what is at stake", "items": [
     {"t": "Done well", "b": "Safe, legal buildings · even workload", "s": "green", "at": "Done well"},
     {"t": "Done badly", "b": "Duplicate visits · missed statutory checks", "s": "red", "at": "Done badly"},
     {"t": "What MRI describes", "b": "Standard or custom schedules · locking · compliance evidence", "s": "blue", "at": "MRI's public product page"}]}},

 {"id": "02", "chapter": "Three Layers of a PPM Regime", "bar": "Three layers", "narration":
  "A clear way to design PPM is to separate three layers. "
  "First, the task library: what needs doing to each type of asset, and how often. An emergency lighting system has a monthly functional test and an annual full-duration test. This layer belongs to asset types. "
  "Second, the schedules: which actual assets receive which tasks, at what frequency, from when, and delivered by whom. "
  "Third, the generated work: the jobs the system creates from schedules for a period, which planners allocate and engineers complete. "
  "When a standard changes, you update the task library once, rather than editing hundreds of schedules.",
  "visual": {"kind": "flow", "heading": "Three layers of a PPM regime", "nodes": [
     {"t": "1. Task library", "b": "What, and how often · per asset type", "s": "blue", "at": "First, the task library"},
     {"t": "2. Schedules", "b": "Which assets · frequency · start · deliverer", "at": "Second, the schedules"},
     {"t": "3. Generated work", "b": "Jobs for a period · allocated and completed", "at": "Third, the generated work"}],
     "band": {"t": "Change once", "b": "Update the task library, not hundreds of schedules", "s": "green", "at": "update the task library once"}}},

 {"id": "03", "chapter": "Writing Good Task Instructions", "bar": "Task instructions", "narration":
  "Task instructions should tell a competent engineer exactly what to check and record, without becoming a manual. "
  "Each step is a single action with a clear expected result, such as check pressure relief valve operation, record pass or fail. "
  "Readings are captured as data, not buried in free text. Statutory steps are clearly marked. Safety prerequisites, such as isolation, permits and PPE, come first. "
  "And instructions reference the governing standard. Keep variants under control: prefer one controlled version per asset type, with local notes held separately.",
  "visual": {"kind": "check", "heading": "Good task instructions", "items": [
     {"t": "One action, one expected result", "at": "Each step is a single action"},
     {"t": "Readings captured as data", "at": "Readings are captured as data"},
     {"t": "Statutory steps marked", "at": "Statutory steps are clearly marked"},
     {"t": "Safety prerequisites first", "at": "Safety prerequisites"},
     {"t": "Governing standard referenced", "at": "reference the governing standard"},
     {"t": "One controlled version per type", "s": "blue", "at": "one controlled version per asset type"}]}},

 {"id": "04", "chapter": "Designing Schedules", "bar": "Schedules", "narration":
  "Frequencies usually come from the task library. Timing is where planning skill comes in. "
  "Spread the load: if every quarterly task falls in the first week of the quarter, engineers are overwhelmed, then idle, so stagger start dates. "
  "Group visits at the same location. Respect seasonality, with heating checks before winter and cooling checks before summer. "
  "Decide fixed or floating: is the next due date calculated from the last scheduled date, or the last completion? Statutory regimes often need fixed intervals so the cycle does not drift. "
  "Give every schedule a clear deliverer that matches how the work is really done. "
  "And lock critical schedules. MRI publicly describes locking schedules so they cannot be edited, cancelled or deprioritised. Inference: this is particularly valuable for fire, water hygiene, gas and lifts.",
  "visual": {"kind": "cards", "heading": "Designing schedules", "cols": 3, "items": [
     {"t": "Spread the load", "b": "Stagger start dates", "s": "blue", "at": "Spread the load"},
     {"t": "Group visits", "b": "One visit, several assets", "at": "Group visits"},
     {"t": "Seasonality", "b": "Heating before winter", "at": "Respect seasonality"},
     {"t": "Fixed or floating", "b": "Fixed for statutory cycles", "s": "amber", "at": "Decide fixed or floating"},
     {"t": "A real deliverer", "b": "Trade, subcontractor or specialist", "at": "a clear deliverer"},
     {"t": "Lock what is critical", "b": "Fire · water · gas · lifts", "s": "red", "at": "lock critical schedules"}]}},

 {"id": "05", "chapter": "Generating and Proving Compliance", "bar": "Generation and compliance", "narration":
  "Most teams generate work for a rolling window. Generate for the period, then compare counts by site and trade against the previous equivalent period: a sudden jump or drop usually means a schedule changed. "
  "Check exceptions, such as schedules against inactive assets and statutory assets with no schedule, then release the work. "
  "Compliance means showing the work was done, on time, to the right standard, by a competent person. Which statutory tasks were due and done on time? Which are overdue, where and why? Where is the certificate? And are remedial actions closed? "
  "Remedials are the weak point, so raise them as linked jobs. For many sites, a Microsoft Power BI compliance heatmap can complement built-in dashboards, as long as compliant means the same thing in both.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "flow", "heading": "A generation routine", "end": "Compliance means showing", "nodes": [
       {"t": "Generate", "b": "For the rolling window", "at": "Generate for the period"},
       {"t": "Compare counts", "b": "By site and trade", "at": "compare counts by site and trade"},
       {"t": "Check exceptions", "b": "Inactive assets · missing schedules", "s": "amber", "at": "Check exceptions"},
       {"t": "Release", "s": "green", "at": "release the work"}]},
     {"kind": "check", "heading": "Questions compliance must answer", "start": "Compliance means showing", "items": [
       {"t": "Due and done on time?", "at": "Which statutory tasks were due"},
       {"t": "Overdue, where and why?", "at": "Which are overdue"},
       {"t": "Where is the certificate?", "at": "Where is the certificate"},
       {"t": "Remedials linked and closed?", "s": "amber", "at": "are remedial actions closed"}]}]}},

 {"id": "06", "chapter": "Pitfalls and Summary", "bar": "Pitfalls", "narration":
  "Watch for the common pitfalls: copying a task library without tailoring it; schedules held against a location rather than the actual asset; too many instruction variants; no owner for standard updates; and jobs closed with no readings or evidence. "
  "The same three layers exist in IBM Maximo 7.6 and Maximo Application Suite 9.2, where job plans, PM records and generated work orders play broadly similar roles. "
  "Separate the layers, write clear steps that capture data, stagger and lock schedules, and check every generation run. Then compliance evidence becomes a by-product of normal work, not a scramble before an audit.",
  "visual": {"kind": "cards", "heading": "Common pitfalls", "cols": 3, "items": [
     {"t": "Library not tailored", "s": "amber", "at": "copying a task library"},
     {"t": "Schedules without assets", "s": "red", "at": "schedules held against a location"},
     {"t": "Too many variants", "s": "amber", "at": "too many instruction variants"},
     {"t": "No owner for updates", "s": "amber", "at": "no owner for standard updates"},
     {"t": "No evidence on closure", "s": "red", "at": "jobs closed with no readings"},
     {"t": "Same model in Maximo", "b": "Job plans · PM records · work orders", "s": "blue", "at": "The same three layers exist"}]}},

 end_sec("EVO", 4),
]
