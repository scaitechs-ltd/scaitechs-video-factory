# MRI Evolution Deep Dives, Episode 5: Case Study, A University Sets Up Planned Maintenance in MRI Evolution.
# Source of truth: scaitechs.com article "Illustrative Scenario: A University Estate Sets Up Planned Preventive Maintenance in MRI Evolution From Scratch". Synthetic only.
from series_cafm_extra import ep_meta, title_sec, end_sec, synthetic_sec

EP = ep_meta("EVO", 5, "Article 'Illustrative Scenario: A University Estate Sets Up Planned Preventive Maintenance in MRI Evolution From Scratch' (scaitechs.com, Insights)")
EP["summary"] = "A synthetic case study: a fictional 42-building university moves planned maintenance from trade spreadsheets into one auditable PPM regime in MRI Evolution in six months."
EP["article_url"] = "https://www.scaitechs.com/insights-scenario-university-ppm-mri-evolution"
EP["tags"] = "#MRIEvolution #PPM #UniversityEstates #CAFM #FacilitiesManagement #CaseStudy"
EP["sections"] = [
 title_sec("EVO", 5),
 synthetic_sec("synthetic scenario",
  "This case study is a synthetic scenario, built for teaching. DEMO University is fictional, and all names, figures and outcomes are illustrative."),

 {"id": "02", "chapter": "The Starting Position", "bar": "Starting position", "narration":
  "DEMO University has 42 buildings across two campuses: teaching blocks, laboratories, residences, a sports centre and a library. "
  "Planned maintenance runs from spreadsheets held by each trade supervisor, plus paper logbooks for statutory checks. The estates team has licensed MRI Evolution, and wants one auditable PPM regime within six months. "
  "The review shows seven spreadsheets with overlapping assets, about 6,800 rows with an estimated 1,100 duplicates, frequencies written as quarterly, every 3 months, Q or 3M, statutory items mixed with routine tasks, and no consistent building or room naming.",
  "visual": {"kind": "cards", "heading": "The starting position (synthetic)", "cols": 3, "items": [
     {"t": "42 buildings", "b": "Two campuses", "s": "navy", "at": "42 buildings"},
     {"t": "7 spreadsheets", "b": "One per trade, overlapping", "s": "amber", "at": "seven spreadsheets"},
     {"t": "About 1,100 duplicates", "b": "In about 6,800 rows", "s": "red", "at": "about 6,800 rows"},
     {"t": "Free-text frequencies", "b": "Quarterly · 3 months · Q · 3M", "s": "amber", "at": "frequencies written as quarterly"},
     {"t": "Statutory mixed in", "b": "With routine tasks", "s": "red", "at": "statutory items mixed"},
     {"t": "No naming standard", "b": "Buildings and rooms", "s": "amber", "at": "no consistent building or room naming"}]}},

 {"id": "03", "chapter": "Foundations and the Register", "bar": "Foundations", "narration":
  "Phase one, weeks one to six, lays foundations. A four-level hierarchy of site, building, floor and room, with one floor convention, and rooms added first for plant rooms, laboratories, kitchens and residences. "
  "Asset types align with the task library, with individual registration for boilers, pumps, air handling units, lifts, fire alarm panels, emergency lighting circuits, sentinel water outlets and fume cupboards. Each building gets a data owner, and one PPM coordinator owns the library. "
  "Phase two, weeks four to twelve, builds the register: consolidation, a de-duplication rule, and a three-week survey starting with laboratories and residences. "
  "In the synthetic result, rows fall from 6,800 to 4,950, 1,050 duplicates go, assets with no location drop from 610 to zero, and 210 unrecorded assets are found.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "flow", "heading": "Phase 1: foundations", "end": "Phase two", "nodes": [
       {"t": "Hierarchy", "b": "Site · building · floor · room", "at": "A four-level hierarchy"},
       {"t": "Asset types", "b": "Aligned with the task library", "at": "Asset types align"},
       {"t": "Owners", "b": "Per building · one PPM coordinator", "s": "blue", "at": "Each building gets a data owner"}]},
     {"kind": "cards", "heading": "Phase 2: the register (synthetic)", "cols": 2, "start": "Phase two", "items": [
       {"t": "6,800 to 4,950", "b": "Asset rows", "s": "blue", "at": "rows fall from 6,800"},
       {"t": "1,050", "b": "Duplicates removed", "s": "green", "at": "1,050 duplicates go"},
       {"t": "610 to 0", "b": "Assets with no location", "s": "green", "at": "from 610 to zero"},
       {"t": "210", "b": "Unrecorded assets found", "s": "amber", "at": "210 unrecorded assets"}]}]}},

 {"id": "04", "chapter": "Task Library and Schedules", "bar": "Library and schedules", "narration":
  "Phase three, weeks eight to eighteen. The coordinator builds one controlled set of task instructions per asset type, as single-action steps with readings captured as data, and statutory steps marked. "
  "For emergency lighting: simulate mains failure for each circuit and record pass or fail, record failed fittings, restore supply, and raise a remedial job for each failure. "
  "Schedules make four design choices: fixed intervals for statutory tasks; staggered start dates by building; seasonal timing; and term-time awareness, moving disruptive work in residences to vacations. "
  "Statutory schedules are locked, with unlocking restricted to the coordinator.",
  "visual": {"kind": "cards", "heading": "Four schedule design choices", "cols": 2, "items": [
     {"t": "Fixed intervals", "b": "For statutory tasks", "s": "red", "at": "fixed intervals for statutory tasks"},
     {"t": "Staggered starts", "b": "By building", "s": "blue", "at": "staggered start dates"},
     {"t": "Seasonal timing", "b": "Heating and cooling checks", "at": "seasonal timing"},
     {"t": "Term-time awareness", "b": "Residences in vacations", "s": "green", "at": "term-time awareness"}],
     "note": "Statutory schedules locked; only the PPM coordinator can unlock"}},

 {"id": "05", "chapter": "Pilot and Compliance", "bar": "Pilot and compliance", "narration":
  "Phase four pilots six buildings for a month, comparing each generation run with what the spreadsheets would have produced. "
  "It finds 14 schedules on removed assets, 9 statutory asset types missing schedules on some assets, and monthly lighting tests landing on the same day in every building. All are fixed before three go-live waves. "
  "Phase five defines a monthly compliance pack: statutory tasks by status, remedials open and closed, and statutory assets with no schedule, targeted at zero. "
  "After six months, in this synthetic example, statutory tasks completed on time rise from 81% to 95%, and the peak week falls from 31% of the quarter's PPM to 12%. These figures illustrate direction, not a benchmark.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "cards", "heading": "Pilot findings", "end": "Phase five", "items": [
       {"t": "14 schedules", "b": "On removed assets", "s": "amber", "at": "14 schedules on removed assets"},
       {"t": "9 statutory types", "b": "Missing schedules", "s": "red", "at": "9 statutory asset types"},
       {"t": "Same-day tests", "b": "Fixed by staggering", "s": "amber", "at": "landing on the same day"}]},
     {"kind": "cards", "heading": "After six months (synthetic)", "start": "Phase five", "items": [
       {"t": "Compliance pack", "b": "Monthly, by building and discipline", "s": "navy", "at": "a monthly compliance pack"},
       {"t": "81% to 95%", "b": "Statutory tasks on time", "s": "green", "at": "from 81% to 95%"},
       {"t": "31% to 12%", "b": "Peak-week share of PPM", "s": "green", "at": "from 31%"}]}]}},

 {"id": "06", "chapter": "Lessons", "narration":
  "The lessons for real projects. Foundations first: the hierarchy and register took longer than the schedules, and that was the right balance. "
  "One task library, tightly owned. Stagger, stagger, stagger: workload smoothing was the quickest visible win for engineers. "
  "Lock statutory schedules. Pilot with real generation runs. And link remedials to inspections, otherwise compliance looks better than it is.",
  "visual": {"kind": "check", "heading": "Lessons", "items": [
     {"t": "Foundations first", "at": "Foundations first"},
     {"t": "One task library, tightly owned", "at": "One task library"},
     {"t": "Stagger the workload", "at": "Stagger, stagger, stagger"},
     {"t": "Lock statutory schedules", "at": "Lock statutory schedules"},
     {"t": "Pilot with real generation runs", "at": "Pilot with real generation runs"},
     {"t": "Link remedials to inspections", "s": "blue", "at": "link remedials to inspections"}]}},

 end_sec("EVO", 5),
]
