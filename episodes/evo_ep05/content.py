# MRI Evolution Deep Dives, Episode 5: Case Study, A University Sets Up Planned Maintenance in MRI Evolution (version 2.0).
# Source: EVO Episode 5 article v2.0 and long-video script v2.0 (scaitechs.com, Insights). Narration = captions.
# Presenter-free narration; challenger questions are spoken by the narrator and shown as a card. DEMO University and every figure are synthetic.
from series_cafm_extra import ep_meta, title_sec, end_sec
from series_evom import cards


def q(text, anchor="A question we often hear", **k):
    return cards("A Question We Often Hear", [(text, "", anchor, "amber")], cols=1, start=anchor, **k)


EP = ep_meta("EVO", 5, "", version="2.0", narration="2.0")
EP.update({"name": "EVO_Ep05_v2.0", "narration": "EVO_Ep05_Narration_v2.0", "version": "2.0", "date": "20 December 2026",
           "source": "EVO Episode 5 article v2.0 'Case Study: A University Sets Up Planned Maintenance in MRI Evolution' and long-video script v2.0 (scaitechs.com, Insights)"})
EP["summary"] = ("A synthetic case study: a fictional 42-building university moves planned maintenance from seven trade spreadsheets into one auditable "
                 "PPM regime in MRI Evolution in six months: profiling, hierarchy and register, task library, fixed or floating intervals, "
                 "staggered start weeks, pilot reconciliation and a monthly compliance pack.")
EP["article_url"] = "https://www.scaitechs.com/insights-scenario-university-ppm-mri-evolution"
EP["tags"] = "#MRIEvolution #PPM #UniversityEstates #CAFM #FacilitiesManagement #CaseStudy"
EP["sections"] = [
 title_sec("EVO", 5),

 {"id": "01", "chapter": "Schedules Are the Last Ten Per Cent", "bar": "The last ten per cent", "narration":
  "When people say \"let's set up PPM\", they usually mean \"let's create schedules\". "
  "But in every successful set-up we've seen, the schedules were the last ten per cent of the work. The first ninety was the hierarchy, the register and the task library. "
  "Today we follow an invented university, step by step, through six months. Every name and number is synthetic, but the method is the one we'd use on a real estate. "
  "A question we often hear: why a university? Most of us don't run campuses. "
  "Because a campus squeezes every PPM problem into one place: laboratories, residences, a pool, listed buildings, and a calendar that changes the whole estate three times a year. "
  "If the method works there, it travels.",
  "visual": {"kind": "multi", "scenes": [
     cards("The Iceberg", [
       ("Schedules", "Above the waterline: the last ten per cent", "the schedules were the last ten per cent", "green"),
       ("Hierarchy", "Below the waterline", "the hierarchy", "blue"),
       ("Register", "Below the waterline", "the register", "blue"),
       ("Task library", "Below the waterline", "the task library", "blue")], cols=4,
       end="A question we often hear"),
     cards("A Question We Often Hear", [
       ("Why a university? Most of us don't run campuses.", "", "A question we often hear", "amber"),
       ("Every PPM problem in one place", "Laboratories · residences · a pool · listed buildings · term calendar", "a campus squeezes every PPM problem", "green")],
       cols=1, start="A question we often hear")]}},

 {"id": "02", "chapter": "Meet DEMO University", "bar": "Meet DEMO University", "narration":
  "DEMO University has forty-two buildings on two campuses. Twenty-four in-house engineers, plus specialist subcontractors for lifts, fire alarms, water hygiene and fume cupboards. "
  "Planned maintenance runs from seven spreadsheets, one per trade, and paper logbooks in plant rooms. "
  "Nobody can say, with confidence, how many statutory checks are overdue today. "
  "The estates team has licensed MRI Evolution. MRI Software's public material describes locking tasks and PPM schedules, industry-standard PPM content, and a mobile workforce hub that works offline. "
  "The brief from the director: one auditable regime within six months, and a monthly compliance pack the committee can trust.",
  "visual": {"kind": "multi", "scenes": [
     cards("DEMO University (Synthetic)", [
       ("42 buildings", "DEMO Main Campus 29 · DEMO Riverside Campus 13", "forty-two buildings on two campuses", "navy"),
       ("24 engineers", "Plus specialists: lifts, fire alarms, water hygiene, fume cupboards", "Twenty-four in-house engineers", "blue"),
       ("7 spreadsheets", "One per trade, plus paper logbooks", "seven spreadsheets", "amber"),
       ("Overdue statutory checks?", "Nobody can say with confidence", "Nobody can say", "red")], cols=2,
       end="The estates team has licensed"),
     cards("The Brief", [
       ("What MRI Software publishes", "Locked tasks and PPM schedules · PPM content · offline mobile hub", "MRI Software's public material", "blue"),
       ("One auditable regime", "Within six months", "one auditable regime", "green"),
       ("A monthly compliance pack", "That the committee can trust", "a monthly compliance pack", "green")],
       start="The estates team has licensed", note="Source: MRI Software public product material, accessed 20 December 2026.")]}},

 {"id": "03", "chapter": "Profile Before You Plan", "bar": "Profile first", "narration":
  "The temptation is to import on day one. The team spends a week counting instead. Six thousand eight hundred rows. "
  "About eleven hundred duplicates, because two trades listed the same asset. "
  "Six hundred and ten rows say \"main plant room\", and nine buildings have one. Twenty-three ways of writing a frequency. "
  "And the most important finding: some trades marked statutory work with a red fill colour. "
  "An automated import would have dropped the most important attribute in the file, silently. "
  "Three hundred and eighty rows had no asset at all, just a task such as checking the gutters on a block. Those become location-based tasks, not fake assets. "
  "A question we often hear: so profiling is really about finding what an import would lose? "
  "Exactly. Count it, classify it, and decide what every column means before anything moves.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "window", "title": "Profiling the PPM spreadsheets (synthetic)", "end": "A question we often hear", "rows": [
       {"t": "6,800 rows", "b": "Seven trade spreadsheets combined", "s": "blue", "at": "Six thousand eight hundred rows"},
       {"t": "About 1,100 duplicates", "b": "Two trades listing the same asset", "s": "amber", "at": "About eleven hundred duplicates"},
       {"t": "610 rows with no usable location", "b": "\"Main plant room\" in nine buildings · 23 frequency spellings", "s": "amber", "at": "Six hundred and ten rows"},
       {"t": "Statutory flag = cell colour", "b": "Red fill: lost silently by any automated import", "s": "red", "at": "red fill colour"},
       {"t": "380 rows with no asset", "b": "Location-based tasks, not fake assets", "s": "green", "at": "Three hundred and eighty rows"}],
      "side": [{"t": "Count before you import", "b": "A week of profiling", "s": "navy", "at": "spends a week counting"},
               {"t": "Most important finding", "b": "Statutory work marked by colour", "s": "red", "at": "the most important finding"}]},
     q("So profiling is really about finding what an import would lose?")]}},

 {"id": "04", "chapter": "Hierarchy and Register", "bar": "Hierarchy and register", "narration":
  "Phase one lays foundations. Four levels: site, building, floor, room. "
  "Building codes are neutral, because buildings change use and universities rename them after donors. "
  "Rooms go in by priority: plant rooms, laboratories, kitchens and residences first. "
  "Then a written rule for the register. An item gets its own record if it has its own statutory duty, a failure history worth tracking, or a replacement cost above the agreed threshold. "
  "Everything else is grouped by room. "
  "De-duplication runs in two passes. A strong match on building, type and serial number. Then a weak match, checked by a person. "
  "In our example, one air handling unit appears three times, once per trade, and a fourth row describes a unit removed two years ago. "
  "Without the survey, it would have generated maintenance on fresh air. "
  "After a three-week survey, six thousand eight hundred rows become four thousand nine hundred and fifty assets, "
  "every one located, scored for criticality, and reconciled back to the source with every difference explained.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "flow", "heading": "Phase 1: A Four-Level Hierarchy", "end": "Then a written rule", "nodes": [
       {"t": "Site", "b": "DEMO-S1", "s": "navy", "at": "Four levels"},
       {"t": "Building", "b": "DEMO-B07 · neutral codes", "s": "blue", "at": "Building codes are neutral"},
       {"t": "Floor", "b": "DEMO-B07-F00"},
       {"t": "Room", "b": "DEMO-B07-F00-R012 · plant rooms and labs first", "s": "green", "at": "Rooms go in by priority"}]},
     cards("The Registration Rule", [
       ("Register individually", "Own statutory duty · failure history · cost above threshold: boilers, lifts, fire alarm panels, fume cupboards", "its own record", "blue"),
       ("Group by room", "Toilet extract fans · door closers · signage", "Everything else is grouped by room", "navy")],
       start="Then a written rule", end="De-duplication runs"),
     {"kind": "window", "title": "De-duplication and survey (synthetic)", "start": "De-duplication runs", "rows": [
       {"t": "Pass 1: strong match", "b": "Building + type + serial number", "s": "blue", "at": "A strong match"},
       {"t": "Pass 2: weak match", "b": "Checked by a person", "at": "Then a weak match"},
       {"t": "AHU 2 listed three times", "b": "Mechanical, electrical and controls; AHU 3 removed two years ago", "s": "amber", "at": "one air handling unit appears three times"},
       {"t": "6,800 rows to 4,950 assets", "b": "Assets with no location: 610 to 0 · 210 found on survey", "s": "green", "at": "four thousand nine hundred and fifty assets"}],
      "side": [{"t": "Fresh air", "b": "What a removed unit would have been maintained on", "s": "red", "at": "maintenance on fresh air"},
               {"t": "Reconciled to source", "b": "Every difference explained", "s": "green", "at": "reconciled back to the source"}]}]}},

 {"id": "05", "chapter": "One Task Library, Eight Frequencies", "bar": "Task library", "narration":
  "Phase three is the task library. One controlled instruction set per asset type. One verb per step, so an engineer can tick it on a phone. "
  "Readings captured as data, not buried in notes. Statutory steps flagged. And one owner, so there are no local copies. "
  "Twenty-three spellings of frequency become eight controlled values, and the mapping table is kept so anyone can see how a row was read. "
  "Watch \"bi-annual\": in one sheet it meant twice a year, in another every two years. "
  "Statutory frequencies are anchored to published guidance and to SFG20, then confirmed by the university's competent persons. "
  "They're examples for teaching, not a rule book. Your written schemes and risk assessments can set different intervals, and those win. "
  "Every change to the library is dated, so an auditor can see which instruction applied on which day.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "check", "heading": "Task Library Rules", "end": "Twenty-three spellings", "items": [
       {"t": "One controlled instruction set per asset type", "at": "One controlled instruction set"},
       {"t": "One verb per step, tickable on a phone", "at": "One verb per step"},
       {"t": "Readings captured as data", "at": "Readings captured as data"},
       {"t": "Statutory steps flagged", "at": "Statutory steps flagged"},
       {"t": "One owner, no local copies", "at": "one owner"}]},
     cards("Frequencies", [
       ("23 spellings to 8 values", "Mapping table kept for audit", "Twenty-three spellings of frequency", "blue"),
       ("\"Bi-annual\"", "Twice a year in one sheet, every two years in another", "Watch \"bi-annual\"", "amber")],
       start="Twenty-three spellings", end="Statutory frequencies are anchored"),
     cards("Statutory Anchors (Examples Only)", [
       ("Lifts six-monthly", "LOLER", "published guidance", "blue"),
       ("Local exhaust ventilation", "At least every 14 months", "SFG20", "blue"),
       ("Water, fire, lighting", "Sentinel outlets monthly · fire alarm weekly · emergency lighting monthly", "competent persons", "blue"),
       ("Your schemes win", "Written schemes and risk assessments; every change dated", "those win", "green")], cols=2,
       start="Statutory frequencies are anchored", note="Examples only. Confirm with your competent persons and current guidance.")]}},

 {"id": "06", "chapter": "Fixed or Floating, and the Stagger", "bar": "Fixed or floating", "narration":
  "Here's the decision that quietly breaks compliance. Does the next visit count from the due date, or from the day the work was done? "
  "A fume cupboard on a fourteen-month cycle was due on the tenth of March, and tested late, on the second of April. "
  "With a fixed interval, the next one is due on the tenth of May next year. With a floating interval, the second of June. "
  "Do that three times and the cycle drifts past the legal maximum without anyone noticing. "
  "The rule in the case: fixed intervals for statutory work, floating for condition-based tasks like filter changes. How your release names those options is something to confirm with MRI. "
  "A question we often hear: and staggering? Isn't that just spreading things out? "
  "It's arithmetic. Fifteen hundred and sixty quarterly jobs over twelve start weeks is a target of a hundred and thirty a week. "
  "Sort buildings largest first, and drop each into the week with the lowest running total. "
  "The peak week falls from thirty-one per cent of the quarter to twelve. Engineers notice that on the first Monday. "
  "Then statutory schedules are locked, and only the PPM coordinator can unlock them, with a log of who, when and why.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "window", "title": "Fume cupboard, 14-month cycle (synthetic)", "end": "A question we often hear", "rows": [
       {"t": "Due 10 March 2026, done 2 April 2026", "b": "Tested late", "s": "amber", "at": "due on the tenth of March"},
       {"t": "Fixed: next due 10 May 2027", "b": "Counts from the due date", "s": "green", "at": "With a fixed interval"},
       {"t": "Floating: next due 2 June 2027", "b": "Counts from the day the work was done", "s": "amber", "at": "With a floating interval"},
       {"t": "Three cycles later", "b": "Floating drifts past the maximum interval", "s": "red", "at": "drifts past the legal maximum"}],
      "side": [{"t": "Fixed for statutory work", "b": "Floating for condition-based tasks", "s": "green", "at": "The rule in the case"},
               {"t": "Confirm with MRI", "b": "How your release names the options", "s": "navy", "at": "something to confirm with MRI"}]},
     q("And staggering? Isn't that just spreading things out?", end="It's arithmetic"),
     {"kind": "flow", "heading": "The Stagger (Synthetic)", "start": "It's arithmetic", "nodes": [
       {"t": "1,560 quarterly jobs", "b": "Over 12 start weeks", "s": "blue", "at": "Fifteen hundred and sixty quarterly jobs"},
       {"t": "Target 130 a week", "b": "Largest building first, lowest running total", "at": "Sort buildings largest first"},
       {"t": "Peak week 31% to 12%", "b": "Of the quarter's PPM", "s": "green", "at": "The peak week falls"},
       {"t": "Statutory schedules locked", "b": "Only the PPM coordinator unlocks, with a log", "s": "red", "at": "statutory schedules are locked"}]}]}},

 {"id": "07", "chapter": "Pilot With Real Generation Runs", "bar": "Pilot runs", "narration":
  "Phase four pilots six buildings for a month. Each week the team generates the next period's work and compares it with what the spreadsheets would have produced. "
  "Two hundred and ninety-six expected, three hundred generated. A difference is fine. An unexplained difference is not. "
  "Every row gets a reason. Eight fume cupboards found on the survey: the old regime was wrong. "
  "Four sentinel outlets with no schedule: the new regime was wrong, and fixed. Pool plant split into three assets: an agreed change. "
  "A question we often hear: what did the pilot actually catch? "
  "Fourteen schedules on removed assets. Nine statutory asset types missing schedules on some assets. "
  "And monthly emergency lighting tests landing on the same day in every building. "
  "All fixed before three go-live waves of twelve buildings, each with its own first-run reconciliation.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "window", "title": "Pilot reconciliation, six buildings (synthetic)", "end": "A question we often hear", "rows": [
       {"t": "Expected 296 · generated 300", "b": "Difference +4: fine, if explained", "s": "blue", "at": "Two hundred and ninety-six expected"},
       {"t": "+8 fume cupboards found on survey", "b": "Reason: old regime wrong", "s": "green", "at": "Eight fume cupboards"},
       {"t": "−4 sentinel outlets with no schedule", "b": "Reason: new regime wrong, fixed", "s": "amber", "at": "Four sentinel outlets"},
       {"t": "Pool plant split into three assets", "b": "Reason: agreed change", "s": "navy", "at": "Pool plant split"}],
      "side": [{"t": "Every row gets a reason", "b": "An unexplained difference is not fine", "s": "red", "at": "Every row gets a reason"}]},
     cards("A Question We Often Hear", [
       ("What did the pilot actually catch?", "", "A question we often hear", "amber"),
       ("14 schedules", "On removed assets", "Fourteen schedules", "amber"),
       ("9 statutory asset types", "Missing schedules on some assets", "Nine statutory asset types", "red"),
       ("Same-day lighting tests", "In every building; fixed before three waves of twelve", "landing on the same day", "green")], cols=2,
       start="A question we often hear")]}},

 {"id": "08", "chapter": "Proving Compliance", "bar": "Proving compliance", "narration":
  "Phase five defines the monthly compliance pack, with one written definition per measure and a named owner. "
  "In month six, six hundred and forty statutory tasks fall due. Six hundred and eight are done on time: ninety-five per cent. "
  "But overdue at month end is twenty-two, not fourteen, because eight were carried from earlier months. "
  "Say so on the slide, or the committee will draw the wrong conclusion. "
  "And here's the scenario that matters most. In month three the pack showed ninety-six per cent on time. "
  "Then someone asked how many faults those inspections found, and nobody knew. Thirty-one emergency lighting failures had been open for over two months. "
  "The fix: raise remedials from the inspection, so the link is kept, and report remedials open over thirty days. "
  "An inspection that finds a fault nobody fixes is not compliance. "
  "A question we often hear: where should the pack be built? "
  "Supervisors use the built-in dashboards. The committee gets a Microsoft Power BI heatmap on a read-only feed, which episode eight covers. "
  "Either way, the definition table is the contract: the slide and the grid must return the same number.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "window", "title": "Compliance pack, month six (synthetic)", "end": "And here's the scenario", "rows": [
       {"t": "One definition per measure", "b": "On-time rate · overdue at month end · completed late · remedials over 30 days · statutory assets with no schedule (target 0)", "s": "navy", "at": "one written definition per measure"},
       {"t": "On-time rate: 608 ÷ 640 = 95.0%", "b": "Statutory tasks due in month six", "s": "green", "at": "Six hundred and eight are done on time"},
       {"t": "Overdue at month end: 14 + 8 carried = 22", "b": "Say so on the slide", "s": "amber", "at": "overdue at month end is twenty-two"}]},
     cards("The 96 Per Cent Month", [
       ("96% on time in month three", "But how many faults were found?", "ninety-six per cent on time", "amber"),
       ("31 lighting failures", "Open for over two months", "Thirty-one emergency lighting failures", "red"),
       ("The fix", "Remedials raised from the inspection; report those open over 30 days", "The fix", "green")],
       start="And here's the scenario", end="A question we often hear"),
     cards("A Question We Often Hear", [
       ("Where should the pack be built?", "", "A question we often hear", "amber"),
       ("Supervisors", "Built-in dashboards", "Supervisors use the built-in dashboards", "blue"),
       ("The committee", "Microsoft Power BI heatmap on a read-only feed (episode 8)", "Microsoft Power BI heatmap", "navy"),
       ("The definition table is the contract", "Slide and grid return the same number", "the definition table is the contract", "green")], cols=2,
       start="A question we often hear")]}},

 {"id": "09", "chapter": "The Set-Up Checklist", "bar": "Checklist", "narration":
  "Source data profiled. Hierarchy loaded where the maintenance happens. Registration rule written. "
  "De-duplication reviewed, survey complete, totals reconciled. One task library with readings as data. Frequencies mapped. "
  "Statutory intervals confirmed and fixed. Start weeks staggered around the calendar. Statutory schedules locked. "
  "Every pilot run reconciled. Remedials linked. Compliance defined before it's reported. "
  "And a monthly control report for statutory assets with no active schedule, with a target of zero. "
  "A question we often hear: if I could only do one thing? "
  "Reconcile the first generation run. Expected against generated, every difference explained. It catches more errors than any review meeting.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "check", "heading": "The Set-Up Checklist", "end": "A question we often hear", "items": [
       {"t": "Source data profiled", "at": "Source data profiled"},
       {"t": "Hierarchy loaded where maintenance happens", "at": "Hierarchy loaded"},
       {"t": "Registration rule written", "at": "Registration rule written"},
       {"t": "De-duplication reviewed, totals reconciled", "at": "De-duplication reviewed"},
       {"t": "One task library, readings as data", "at": "One task library with readings"},
       {"t": "Frequencies mapped; statutory intervals fixed", "at": "Statutory intervals confirmed"},
       {"t": "Start weeks staggered", "at": "Start weeks staggered"},
       {"t": "Statutory schedules locked", "at": "Statutory schedules locked"},
       {"t": "Pilot runs reconciled; remedials linked", "at": "Every pilot run reconciled"},
       {"t": "Compliance defined before it's reported", "at": "Compliance defined"},
       {"t": "Statutory assets with no schedule: target 0", "at": "monthly control report"}]},
     cards("A Question We Often Hear", [
       ("If I could only do one thing?", "", "A question we often hear", "amber"),
       ("Reconcile the first generation run", "Expected against generated, every difference explained", "Reconcile the first generation run", "green")],
       cols=1, start="A question we often hear")]}},

 {"id": "10", "chapter": "Three Takeaways", "bar": "Takeaways", "narration":
  "Foundations before schedules. Fixed intervals for statutory work. Reconcile every first run. "
  "The voice in this video is synthetic, and DEMO University and every figure are invented.",
  "visual": {"kind": "check", "heading": "Three Takeaways", "items": [
     {"t": "Foundations before schedules", "at": "Foundations before schedules"},
     {"t": "Fixed intervals for statutory work", "at": "Fixed intervals for statutory work"},
     {"t": "Reconcile every first run", "at": "Reconcile every first run"}]}},

 end_sec("EVO", 5, "with the de-duplication rule, the stagger calculation and the compliance definitions"),
]
