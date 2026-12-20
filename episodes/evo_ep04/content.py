# MRI Evolution Deep Dives, Episode 4: Planned Preventive Maintenance in MRI Evolution: The Three Layers. Narration = captions.
# Source: EVO Episode 4 article v2.0 'Planned Preventive Maintenance in MRI Evolution: The Three Layers' and long-video script v2.0 (scaitechs.com, Insights).
# Presenter-free narration; challenger questions are spoken by the narrator and shown as a card. All figures and scenarios synthetic.
# Arithmetic: 400 tasks a year; 120 quarterly PPMs staggered to 40 a month (240 to 80 hours); 33-day gap; 372 vs 310 (+62).
from series_cafm_extra import ep_meta, title_sec, end_sec


def cards(heading, items, cols=None, **k):
    v = {"kind": "cards", "heading": heading, "items": [dict(zip(("t", "b", "at", "s"), it)) for it in items]}
    for it in v["items"]:
        for key in ("b", "at", "s"):
            if it.get(key) in (None, ""):
                it.pop(key, None)
    if cols:
        v["cols"] = cols
    v.update(k)
    return v


def q(text, extra=(), anchor="A question we often hear"):
    return cards("A Question We Often Hear", [(text, "", anchor, "amber")] + list(extra), cols=1, start=anchor)


EP = ep_meta("EVO", 4, "EVO Episode 4 article v2.0 'Planned Preventive Maintenance in MRI Evolution: The Three Layers' "
                       "and long-video script v2.0 (scaitechs.com, Insights)", version="2.0", narration="2.0")
EP["date"] = "20 December 2026"
EP["summary"] = ("The three layers of planned preventive maintenance in MRI Evolution (task library, schedules, generated work): how they map "
                 "to the product, instruction sets, schedules on assets, fixed or shiftable PPMs, checking every generation run, and proving compliance.")
EP["article_url"] = "https://www.scaitechs.com/insights-mri-evolution-ppm-schedules"
EP["tags"] = "#MRIEvolution #PPM #PlannedMaintenance #Compliance #CAFM #FacilitiesManagement"
EP["sections"] = [
 title_sec("EVO", 4),

 {"id": "01", "chapter": "Why PPM Goes Wrong", "bar": "Why PPM goes wrong", "narration":
  "Planned maintenance is where a CAFM platform earns its keep. Done well, it keeps buildings safe and legal. "
  "Done badly, it sends engineers on duplicate visits, misses statutory checks, and leaves managers unable to prove anything. "
  "Most of those failures have the same root cause. Three different things, which change at different speeds, get mixed together. "
  "Separate them, and PPM becomes manageable. "
  "A question we often hear: isn't PPM just a list of tasks with dates? "
  "That's the generated work, the last layer. Underneath it sit two more: what each type of asset needs, and which actual assets get it. "
  "Let's take them apart.",
  "visual": {"kind": "multi", "scenes": [
     cards("When PPM Goes Wrong", [
       ("Duplicate visits", "Two engineers at the same door", "duplicate visits", "amber"),
       ("Missed statutory checks", "A missed date", "misses statutory checks", "red"),
       ("Nothing to prove", "An empty certificate folder", "unable to prove anything", "red"),
       ("One root cause", "Three things, three speeds, mixed together", "the same root cause", "blue")], cols=4,
       end="A question we often hear"),
     q("Isn't PPM just a list of tasks with dates?", [
       ("That's only the last layer", "Underneath: what each asset type needs, and which assets get it", "That's the generated work", "green")])]}},

 {"id": "02", "chapter": "Three Layers, Three Speeds", "bar": "Three layers", "narration":
  "Layer one is the task library: what must be done to a type of asset, and how often. It changes when a standard or regulation changes. "
  "Layer two is the schedules: which actual assets get which tasks, from when, and by whom. "
  "It changes when assets are added, removed or re-contracted. "
  "Layer three is the generated work: what's due this period, and who'll do it. It changes every planning cycle. "
  "Keep the layers apart and a change in a standard is one edit in layer one. "
  "Mix them, and the same change becomes hundreds of edits to copied schedules, and some always get missed.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "flow", "heading": "Three Layers, Three Speeds", "end": "Keep the layers apart", "nodes": [
       {"t": "1 Task library", "b": "Changes when standards change · technical lead", "s": "blue", "at": "Layer one is the task library"},
       {"t": "2 Schedules", "b": "Changes when assets change · CAFM administrator", "s": "navy", "at": "Layer two is the schedules"},
       {"t": "3 Generated work", "b": "Changes every cycle · planners", "s": "green", "at": "Layer three is the generated work"}]},
     cards("Why Keep Them Apart", [
       ("Kept apart", "One edit in layer one reaches 300 schedules", "one edit in layer one", "green"),
       ("Mixed", "Hundreds of edits to copies; some always missed", "hundreds of edits", "red")], start="Keep the layers apart")]}},

 {"id": "03", "chapter": "How the Layers Map to MRI Evolution", "bar": "Mapping the layers", "narration":
  "MRI's public user guide maps neatly onto the layers. Layer one is the instruction set. "
  "When you select one on a PPM, it fills the code, priority, compliance, discipline and estimates. "
  "Layer two is the PPM itself, which the guide calls a frequency-based work instance, set on an asset. "
  "Building and location fill in from the asset. Period and frequency work together, so six-monthly is period six, frequency monthly. "
  "You choose the contract, optionally a resource, and the last issued date drives the next issue date. "
  "Layer three is dormant and issued work. Dormant tasks are built for planning, as many years ahead as the contract setting says. "
  "Issuing moves them to active tasks, assigns resources, and generates permits and mobile audits. "
  "Auto issue can do that on a template or a number of days in advance. "
  "And MRI's product page describes locking SLA targets, tasks and PPM schedules so they can't be edited, cancelled or deprioritised. "
  "Features vary by build, so confirm yours.",
  "visual": {"kind": "window", "title": "The three layers in MRI Evolution", "note": "MRI Evolution online user guide and product page, accessed 20 December 2026", "rows": [
     {"t": "Layer 1: Instruction Set", "b": "Fills code · priority · compliance · discipline · estimates", "s": "blue", "at": "Layer one is the instruction set"},
     {"t": "Layer 2: PPM on an asset", "b": "Period and frequency · contract · resource · last issued date", "s": "navy", "at": "Layer two is the PPM itself"},
     {"t": "Six-monthly", "b": "Period 6, frequency monthly", "at": "six-monthly is period six"},
     {"t": "Layer 3: Dormant, issued, auto issue", "b": "Permits and mobile audits generated on issue", "s": "green", "at": "Layer three is dormant and issued work"},
     {"t": "Locks", "b": "SLA targets, tasks and PPM schedules can't be edited, cancelled or deprioritised", "s": "amber", "at": "locking SLA targets"}],
   "side": [{"t": "Dormant horizon", "b": "As many years ahead as the contract setting says", "at": "as many years ahead"},
            {"t": "Confirm your build", "b": "Features vary", "s": "amber", "at": "Features vary by build"}]}},

 {"id": "04", "chapter": "Layer One: Instruction Sets", "bar": "Instruction sets", "narration":
  "A good instruction set tells a competent engineer exactly what to check and record. Each step is a single action with an expected result. "
  "Readings are captured as data, not buried in free text. Statutory steps are clearly marked. Safety prerequisites come first. "
  "And the governing standard is referenced, so an auditor can trace it. "
  "Name them to a standard: discipline, asset type, frequency, variant. And control the variants. "
  "If every site has its own slightly edited boiler service, one change in the standard means editing all of them. "
  "One controlled set per asset type and frequency, with local notes held separately. "
  "If you use SFG20, its partner page describes reviewing and approving updates before applying them. "
  "Whatever the source, name one owner who decides each update and applies it once.",
  "visual": {"kind": "code2", "heading": "A Good Instruction Set", "note": "Synthetic naming standard",
     "left": {"title": "Five properties", "rows": [
       {"t": "Single action, expected result", "at": "a single action with an expected result"},
       {"t": "Readings as data", "at": "Readings are captured as data"},
       {"t": "Statutory steps marked", "s": "amber", "at": "Statutory steps are clearly marked"},
       {"t": "Safety first", "s": "red", "at": "Safety prerequisites come first"},
       {"t": "Standard referenced", "s": "green", "at": "the governing standard is referenced"}]},
     "right": {"title": "Discipline · asset type · frequency · variant", "rows": [
       {"t": "IS-MECH-BOILER-GAS-12M-STD", "at": "Name them to a standard"},
       {"t": "IS-ELEC-EMLIGHT-01M-FUNC · IS-ELEC-EMLIGHT-12M-DUR", "at": "control the variants"},
       {"t": "01W 01M 03M 06M 12M 24M 60M", "b": "Frequency tokens"},
       {"t": "One controlled set per type and frequency", "b": "Local notes held separately", "s": "green", "at": "One controlled set"},
       {"t": "One update owner", "b": "SFG20 updates reviewed and approved before applying", "s": "blue", "at": "name one owner"}]}}},

 {"id": "05", "chapter": "Layer Two: Schedules on Assets", "bar": "Schedules", "narration":
  "Hold schedules on the asset, not the room. A schedule on a room loses the asset's history and weakens compliance evidence. "
  "Standardise frequencies. Pick one representation for each interval, such as always twelve monthly for annual, never a mix, "
  "so every report and check can rely on it. "
  "Then stagger the load. In a synthetic site with a hundred and twenty quarterly tasks of two hours each, "
  "putting them all in the first month of the quarter means a peak of two hundred and forty hours, then two idle months. "
  "Spread them forty a month and the peak falls to eighty hours. Same annual work, a third of the peak. "
  "You do it by moving the last issued date for a third of the assets to month two, and a third to month three. "
  "A question we often hear: and who actually does the work on each schedule? "
  "The deliverer must match reality: in-house, subcontractor or specialist, on the right contract. "
  "The guide recommends naming a resource on the PPM only when the same resource always does it. "
  "Lock statutory schedules, and log every unlock.",
  "visual": {"kind": "multi", "scenes": [
     cards("Schedules on Assets", [
       ("On the asset, not the room", "A room loses the asset's history", "Hold schedules on the asset", "blue"),
       ("One frequency standard", "Quarterly = 3 monthly · annual = 12 monthly", "Standardise frequencies", "navy")], end="Then stagger the load"),
     {"kind": "code2", "heading": "Stagger the Load (Synthetic)", "start": "Then stagger the load", "end": "A question we often hear",
      "left": {"title": "All in month one", "rows": [
        {"t": "120 quarterly tasks × 2 hours", "at": "a hundred and twenty quarterly tasks"},
        {"t": "Month 1: 240 hours", "s": "red", "at": "a peak of two hundred and forty hours"},
        {"t": "Months 2 and 3: idle", "s": "amber", "at": "two idle months"}]},
      "right": {"title": "Forty a month", "rows": [
        {"t": "Months 1, 2, 3: 80 hours each", "s": "green", "at": "the peak falls to eighty hours"},
        {"t": "Same annual work, a third of the peak", "s": "green", "at": "Same annual work"},
        {"t": "How", "b": "Move the last issued date for a third to month two, a third to month three", "s": "blue", "at": "moving the last issued date"}]}},
     q("And who actually does the work on each schedule?", [
       ("The deliverer must match reality", "In-house · subcontractor · specialist, on the right contract", "The deliverer must match reality", "navy"),
       ("Lock statutory schedules", "Log every unlock", "Lock statutory schedules", "green")])]}},

 {"id": "06", "chapter": "Fixed or Shiftable", "bar": "Fixed or shiftable", "narration":
  "When a task is done early or late, should the next one move? With a fixed pattern, it doesn't. "
  "With a shiftable PPM, the guide says the next date is calculated from the actual completion. "
  "Its example: due on the fifteenth, done on the thirteenth, next due on the thirteenth of the following month. "
  "Here's why it matters. A monthly check must never exceed a month between visits. "
  "On a fixed pattern, done early on the thirteenth of January and next on the fifteenth of February, the gap is thirty-three days. "
  "That's a breach. Shiftable keeps it within a month. "
  "A question we often hear: so shiftable is always better? "
  "No. For a regime measured against calendar windows, shiftable can drift. "
  "Decide per regime which rule the standard actually requires, record it on the instruction set, and test its behaviour before using it widely.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "code2", "heading": "Due 15 January, Done 13 January", "end": "A question we often hear",
      "left": {"title": "Fixed pattern", "rows": [
        {"t": "Next due: 15 February", "b": "The date doesn't move", "at": "With a fixed pattern"},
        {"t": "Gap: 33 days", "b": "A monthly check exceeds a month: a breach", "s": "red", "at": "the gap is thirty-three days"}]},
      "right": {"title": "Shiftable PPM", "rows": [
        {"t": "Next due: 13 February", "b": "Calculated from the actual completion", "at": "With a shiftable PPM"},
        {"t": "Gap: one month", "b": "Within the interval", "s": "green", "at": "Shiftable keeps it within a month"}]}},
     q("So shiftable is always better?", [
       ("No: calendar windows can drift", "", "shiftable can drift", "amber"),
       ("Decide per regime", "Record on the instruction set; test before using widely", "Decide per regime", "green")])]}},

 {"id": "07", "chapter": "Layer Three: Dormant, Issued, Checked", "bar": "Generated work", "narration":
  "Now the layer everyone sees. The question isn't whether the system generates work. "
  "It's whether anyone checks what it generated before engineers drive to site. "
  "Start with a control total. In this synthetic building, the schedules add up to four hundred tasks a year. "
  "If the contract builds dormant PPMs two years ahead, expect about eight hundred dormant records. Count them after loading. "
  "A big gap means missing schedules, wrong frequencies or suspended months. "
  "Then, every month: count what's due by site and discipline. Compare with last year and last month, with a tolerance such as ten per cent. "
  "Check the exceptions: PPMs on inactive assets, statutory assets with none, duplicates. Issue, then record. "
  "In one synthetic example, a site showed three hundred and seventy-two PPMs due instead of three hundred and ten. "
  "A bulk copy had duplicated sixty-two emergency lighting checks. The count caught sixty-two wasted visits before they happened.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "window", "title": "Control total (synthetic building)", "end": "Then, every month", "rows": [
       {"t": "Boilers 4 annual = 4 · air handling units 6 quarterly = 24", "b": ""},
       {"t": "Emergency lighting 20 monthly = 240, plus 20 annual = 20", "b": ""},
       {"t": "Fire alarm weekly = 52 · mixing valves 30 six-monthly = 60", "b": ""},
       {"t": "Total: 400 tasks a year", "b": "Two years dormant: about 800 records", "s": "blue", "at": "four hundred tasks a year"},
       {"t": "A big gap after loading", "b": "Missing schedules · wrong frequencies · suspended months", "s": "amber", "at": "A big gap means"}],
      "side": [{"t": "Check before engineers drive", "b": "Not whether work is generated", "s": "navy", "at": "whether anyone checks what it generated"}]},
     {"kind": "flow", "heading": "Every Month", "start": "Then, every month", "end": "In one synthetic example", "nodes": [
       {"t": "Count", "b": "By site and discipline", "s": "blue", "at": "count what's due"},
       {"t": "Compare", "b": "Last year and last month, ±10%", "at": "Compare with last year"},
       {"t": "Exceptions", "b": "Inactive assets · none on statutory · duplicates", "s": "amber", "at": "Check the exceptions"},
       {"t": "Issue, record", "s": "green", "at": "Issue, then record"}]},
     cards("Synthetic: Site A in March", [
       ("372 due, against 310 normal", "", "three hundred and seventy-two", "amber"),
       ("+62 duplicates", "Emergency lighting checks from a bulk copy", "A bulk copy had duplicated", "red"),
       ("Caught by the count", "62 wasted visits avoided", "The count caught", "green")], start="In one synthetic example")]}},

 {"id": "08", "chapter": "Proving Compliance", "bar": "Proving compliance", "narration":
  "Compliance isn't only doing the work. It's showing it was done, on time, to the right standard, by a competent person. "
  "Define five measures once: statutory compliance, overdue statutory tasks, coverage of statutory assets, remedial closure, and evidence completeness. "
  "And write down how dropped and suspended PPMs count. A dropped statutory task isn't compliant without a documented reason. "
  "Remedials are the weak link. In one synthetic example, a university's fire door inspections showed a hundred per cent on time. "
  "An audit then found dozens of defects written in inspection notes, with no follow-up task. "
  "Raise remedials as linked tasks from the inspection, and report remedial closure next to PPM compliance. "
  "A question we often hear: and what counts as evidence? "
  "Readings captured as data, mobile audits completed, and the certificate attached to the task or the asset. "
  "A task closed with no readings is a claim, not proof.",
  "visual": {"kind": "multi", "scenes": [
     cards("Five Measures, Defined Once", [
       ("Statutory compliance", "", "statutory compliance, overdue", "blue"),
       ("Overdue statutory tasks", "", "overdue statutory tasks", "blue"),
       ("Coverage", "Of statutory assets", "coverage of statutory assets", "navy"),
       ("Remedial closure", "", "remedial closure, and", "navy"),
       ("Evidence completeness", "", "evidence completeness", "navy"),
       ("Dropped and suspended", "No compliance without a documented reason", "how dropped and suspended PPMs count", "amber")], cols=3,
       end="Remedials are the weak link"),
     cards("Synthetic: A University's Fire Doors", [
       ("100% on time", "Inspections", "a hundred per cent on time", "green"),
       ("Dozens of defects", "In notes, with no follow-up task", "dozens of defects", "red"),
       ("Linked remedial tasks", "Report remedial closure next to PPM compliance", "Raise remedials as linked tasks", "green")],
       start="Remedials are the weak link", end="A question we often hear"),
     q("And what counts as evidence?", [
       ("Readings · mobile audits · certificate attached", "", "Readings captured as data", "green"),
       ("No readings", "A claim, not proof", "a claim, not proof", "red")])]}},

 {"id": "09", "chapter": "The PPM Checklist", "bar": "Checklist", "narration":
  "Let's bring it together. Here's the checklist we'd want signed before the next planning cycle. "
  "Layer one: instruction sets named and controlled, with an update owner. "
  "Layer two: schedules on assets, standard frequencies, fixed or shiftable chosen per regime, deliverers correct, "
  "statutory schedules locked, load staggered, control totals known. "
  "Layer three: dormant horizon understood, and the monthly count, compare and exceptions check running. "
  "Compliance: measures defined, remedials linked, evidence complete. "
  "A question we often hear: if I only start one habit? "
  "The monthly generation check. Count, compare, explain. It catches duplicates, gaps and drift before your engineers or your auditor do.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "check", "heading": "PPM Checklist", "end": "A question we often hear", "items": [
       {"t": "Layer 1: instruction sets named, controlled, update owner", "at": "Layer one: instruction sets"},
       {"t": "Layer 2: on assets, standard frequencies, fixed or shiftable", "at": "Layer two: schedules on assets"},
       {"t": "Layer 2: deliverers, locks, staggered load, control totals", "at": "deliverers correct"},
       {"t": "Layer 3: dormant horizon, monthly check running", "at": "Layer three: dormant horizon"},
       {"t": "Compliance: measures, remedials, evidence", "at": "Compliance: measures defined"}]},
     q("If I only start one habit?", [
       ("The monthly generation check", "Count, compare, explain", "The monthly generation check", "green")])]}},

 {"id": "10", "chapter": "Three Takeaways", "bar": "Takeaways", "narration":
  "Three ideas to take away from this episode. Keep the three layers apart. Treat fixed or shiftable as a compliance decision. "
  "And check every generation run against a control total. "
  "The voice in this video is synthetic, and every example is invented. "
  "Confirm statutory requirements with the relevant standards and competent persons.",
  "visual": {"kind": "check", "heading": "Three Takeaways", "items": [
     {"t": "Three layers, kept apart", "at": "Keep the three layers apart"},
     {"t": "Fixed or shiftable is a compliance decision", "at": "Treat fixed or shiftable"},
     {"t": "Check every generation run", "at": "check every generation run"}]}},

 end_sec("EVO", 4, "with the naming standard, the workload arithmetic and the compliance measures"),
]
