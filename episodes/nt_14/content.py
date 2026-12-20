# SCAITECHS Academy new topic NT14: Planned Preventive Maintenance in MRI Evolution. Narration = captions.
# Source: NT14 article v1.0 and long-video script v1.0 (Drive NEW_TOPICS_Dec2026). Presenter-free narration:
# presenter and challenger lines are spoken by the narrator; challenger questions shown as cards. Synthetic examples only.
import series_cafm_extra as cx
from series_evom import cards

CODE = "NT14"
AREA = "Area 1 - CAFM / EAM (Ada)"
THEME = "mri"
TRACK = "MRI Evolution and MRI Concept"
TITLE = "Planned Preventive Maintenance in MRI Evolution"
cx.SERIES[CODE] = {"label": TRACK, "count": 1, "presenter": "auto", "folder": "nt"}
cx.TITLES[CODE] = {1: TITLE}


def q(text, anchor):
    return cards("A Question We Often Hear", [(text, "", anchor, "amber")], cols=1, start=anchor)


EP = cx.ep_meta(CODE, 1, "NT14 article v1.0 'Planned Preventive Maintenance (PPM) in MRI Evolution' and long-video script v1.0 (SCAITECHS Academy)", version="1.0")
EP.update({"name": "NT14_v1.0", "narration": "NT14_Narration_v1.0", "date": "20 December 2026",
           "series_line": f"SCAITECHS Academy · {TRACK}.",
           "summary": "How planned preventive maintenance fits together in MRI Evolution: assets, instruction sets, contracts, PPMs and dormant records; "
                      "frequency settings; calendar versus shiftable classes; family task override; actions for child assets; "
                      "compliance you can defend; and how to build and change the plan safely.",
           "article_url": "https://www.scaitechs.com/insights",
           "tags": "#MRIEvolution #CAFM #PlannedMaintenance #PPM #FacilitiesManagement #AssetManagement"})
EP["sections"] = [
 {"id": "00", "chapter": "Title", "narration": f"{TRACK}. {TITLE}, and how to build a plan you can trust.",
  "visual": {"kind": "title", "kicker": f"SCAITECHS Academy · {TRACK}", "title": TITLE, "subtitle": cx.SUBTITLE}},
 {"id": "01", "chapter": "The Quiet Work", "bar": "The quiet work", "narration":
  "Reactive work is loud: something breaks, someone calls. Planned preventive maintenance is quiet, and that's the point. "
  "It's the work that stops things breaking and keeps buildings legal. "
  "It's also the work that's measured hardest. PPM compliance is often the first number on a monthly report, "
  "and that number is only as good as the way the records behind it fit together. "
  "A question we often hear: preventive or preventative? "
  "Same thing. MRI's own guide says preventative; many engineers say preventive. Both are PPM. "
  "What matters is that the plan behind the number is complete, efficient and auditable. "
  "In this episode we build one, piece by piece, using MRI's public user guide and synthetic examples.",
  "visual": {"kind": "multi", "scenes": [
     cards("The Quiet Work Measured Hardest", [
       ("Reactive work is loud", "Something breaks, someone calls", "Reactive work is loud", "amber"),
       ("PPM is quiet", "It stops things breaking and keeps buildings legal", "Planned preventive maintenance is quiet", "blue"),
       ("The first number on the report", "PPM compliance", "the first number on a monthly report", "green")],
       end="A question we often hear"),
     q("Preventive or preventative?", "A question we often hear")]}},
 {"id": "02", "chapter": "The Moving Parts", "bar": "The moving parts", "narration":
  "In MRI Evolution, the asset answers \"on what\". The instruction set answers \"what work\". "
  "The contract sets the commercial terms, the service weeks and how far ahead the plan is built. "
  "The PPM says how often, from when and by whom. It produces dormant records, the future occurrences, "
  "and those become issued tasks for the engineer. "
  "An asset can have several PPMs, one for each frequency. And a PPM's scope doesn't have to be an asset. "
  "It can be a building, a location or a classification level, which suits work such as a fabric inspection. "
  "A question we often hear: which record should I fix first when the plan looks wrong? "
  "Start at the left. A plan built on a poor asset register is wrong from day one, however clever the PPM settings are.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "flow", "heading": "The Moving Parts of a PPM Plan", "end": "An asset can have several PPMs", "nodes": [
       {"t": "Asset", "b": "On what?", "s": "blue", "at": "the asset answers"},
       {"t": "Instruction set", "b": "What work?", "at": "The instruction set answers"},
       {"t": "Contract", "b": "Under which terms, how far ahead?", "at": "The contract sets"},
       {"t": "PPM", "b": "How often, from when, by whom?", "at": "The PPM says how often"},
       {"t": "Dormant record to issued task", "b": "Which future dates, what now?", "s": "green", "at": "It produces dormant records"}]},
     cards("Scope of a PPM", [
       ("One asset, several PPMs", "Monthly · quarterly · six-monthly · annual", "An asset can have several PPMs", "blue"),
       ("Not only assets", "Building · location · classification level", "It can be a building", "green")],
       start="An asset can have several PPMs", end="A question we often hear"),
     q("Which record should I fix first when the plan looks wrong?", "A question we often hear")]}},
 {"id": "03", "chapter": "Frequency", "bar": "Frequency", "narration":
  "Frequency uses two values together. Six-monthly is period six, frequency monthly. "
  "Pick one convention for each interval, and use it everywhere. Mixed conventions make families and reports harder than they need to be. "
  "Some work doesn't follow even intervals: heating start-up and shut-down, gutter clearance. "
  "That's what seasonal PPMs are for. Set the number of occurrences a year, then add the dates. "
  "Recent releases add a daily frequency, with a choice of weekdays. Before that, teams used weekly PPMs or scheduled tasks for daily rounds. "
  "Check your release before you design around it. "
  "And two more settings matter: active months, to suspend occurrences in the months you untick, and the default day, for monthly work.",
  "visual": {"kind": "window", "title": "Frequency settings (synthetic examples)", "rows": [
     {"t": "Period and frequency", "b": "Period 6 + Monthly = six-monthly; one convention per interval", "s": "blue", "at": "Frequency uses two values"},
     {"t": "Seasonal PPMs", "b": "Occurrences a year + dates: heating start-up, shut-down, gutters", "at": "seasonal PPMs"},
     {"t": "Daily frequency", "b": "Weekday choice in recent releases; check yours", "s": "amber", "at": "Recent releases add a daily frequency"},
     {"t": "Active months and default day", "b": "Suspend unticked months; fixed day for monthly work", "s": "green", "at": "active months"}],
   "side": [{"t": "One convention", "b": "Used everywhere", "at": "Pick one convention"},
            {"t": "Check your release", "b": "Before you design around it", "s": "amber", "at": "Check your release"}]}},
 {"id": "04", "chapter": "Calendar or Shiftable", "bar": "Calendar or shiftable", "narration":
  "Every PPM has a class, and the class decides what happens to the next date when work is done early or late. "
  "On a calendar PPM, the next date stays fixed, whatever happened. On a shiftable PPM, the next date follows the actual completion. "
  "The guide's example: due on the fifteenth, done on the thirteenth, so next month it's due on the thirteenth. "
  "A question we often hear: which one's right? "
  "It depends on what you must protect. Calendar protects the calendar, which suits fixed contract visits. Shiftable protects the interval. "
  "If a test must happen at least every twelve months, a late visit on a calendar plan can leave a gap that's too long. "
  "Decide per regime, and write down why. "
  "The guide also lists a calendar PAT class. Its name suggests portable appliance testing, but confirm its behaviour on your own release before you rely on it. "
  "Whatever you choose, test it: complete a PPM early, complete one late, and check the next dates in the planner before you trust the design across the estate.",
  "visual": {"kind": "multi", "scenes": [
     cards("Four PPM Classes", [
       ("Calendar", "Next date stays fixed", "On a calendar PPM", "blue"),
       ("Shiftable Calendar", "Next date follows the actual completion", "On a shiftable PPM", "green"),
       ("Shiftable Family", "The whole family shifts together", "On a shiftable PPM"),
       ("Calendar PAT", "Listed class; confirm its behaviour on your release", "calendar PAT class", "amber")], cols=2,
       end="A question we often hear"),
     cards("Which One Is Right?", [
       ("Calendar protects the calendar", "Fixed contract visits", "Calendar protects the calendar", "blue"),
       ("Shiftable protects the interval", "At least every twelve months", "Shiftable protects the interval", "green"),
       ("Test before you trust", "Complete one early, one late; check the planner", "test it", "amber")],
       start="A question we often hear")]}},
 {"id": "05", "chapter": "Families", "bar": "Families", "narration":
  "Here's a synthetic chiller with monthly, quarterly, six-monthly and annual work. "
  "Planned naively, December brings four tasks for the same machine. Over the year, nineteen visits. "
  "Family task override fixes that. The higher-level task absorbs the lower ones, so the engineer gets one task with the right content. "
  "Twelve visits instead of nineteen. "
  "Four conditions must all be true: same asset, same family code, same contract, same service week. "
  "Miss one, and the override silently doesn't happen. The most common miss is the service week: "
  "PPMs loaded at different times often land in different weeks, and the engineer gets two tasks again. "
  "A question we often hear: do the steps from the monthly check come along? "
  "Only if you put them there. The annual instruction set must include the monthly checks. "
  "If it doesn't, the monthly evidence disappears in exactly the months they coincide. "
  "Shiftable families go further. Completing a controller PPM early or late shifts the whole family, keeping it aligned. "
  "At least one PPM must be a controller, or nothing shifts. "
  "And the guide advises against mixing shiftable calendar and shiftable family PPMs on the same asset.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "flow", "heading": "Synthetic Chiller: Nineteen Visits to Twelve", "end": "Four conditions must all be true", "nodes": [
       {"t": "Four PPMs", "b": "Monthly · quarterly · six-monthly · annual", "s": "blue", "at": "a synthetic chiller"},
       {"t": "Planned naively", "b": "Four tasks in December, 19 visits a year", "s": "red", "at": "Planned naively"},
       {"t": "Family task override", "b": "The higher task absorbs the lower ones", "at": "Family task override fixes that"},
       {"t": "12 visits", "b": "One task a month, right content", "s": "green", "at": "Twelve visits instead of nineteen"}]},
     {"kind": "check", "heading": "Four Conditions, All True", "start": "Four conditions must all be true", "end": "A question we often hear", "items": [
       {"t": "Same asset", "at": "same asset"},
       {"t": "Same family code", "at": "same family code"},
       {"t": "Same contract", "at": "same contract"},
       {"t": "Same service week (the most common miss)", "at": "The most common miss"}]},
     q("Do the steps from the monthly check come along?", "A question we often hear"),
     cards("Shiftable Families", [
       ("A controller shifts the family", "Early or late, the family stays aligned", "Completing a controller PPM", "green"),
       ("At least one controller", "Or nothing shifts", "At least one PPM must be a controller", "amber"),
       ("Don't mix", "Shiftable calendar and shiftable family on one asset", "advises against mixing", "red")],
       start="Shiftable families go further")]}},
 {"id": "06", "chapter": "Dormant Records and Issuing", "bar": "Dormant records", "narration":
  "PPMs build dormant records in advance, as far ahead as the contract setting says. A long horizon gives you a lifecycle view. "
  "But when a PPM changes, the dormant records must be rebuilt, or the planner and the PPM disagree. "
  "Agree when that happens, and test it on your release. "
  "A short horizon keeps changes quick; a long one shows the five-yearly work. Either can be right, as long as the rebuild rule is written down. "
  "Dormant records become issued tasks, automatically or by hand. Set lead times per regime: work that needs a shutdown or a permit needs longer. "
  "Avoid manual issuing as a routine; it makes compliance hard to explain. "
  "For systems with many child assets, use PPM actions. One task on a fire panel, with an action for each of its two hundred and forty detectors, "
  "gives you one visit, one compliance result and detector-level evidence. "
  "On the device, record the real completion time, because shiftable PPMs depend on it. And record no-access visits as exactly that. "
  "A locked plant room closed as complete is a hidden risk. "
  "Raise follow-on work from the task itself, so defects stay linked to the asset, and have supervisors sample completed tasks each month against what's physically there.",
  "visual": {"kind": "window", "title": "From dormant record to evidence (synthetic)", "rows": [
     {"t": "Dormant records", "b": "Built ahead per the contract; rebuild rule written down", "s": "blue", "at": "PPMs build dormant records"},
     {"t": "Issuing", "b": "Lead times per regime; no routine manual issuing", "at": "Dormant records become issued tasks"},
     {"t": "PPM actions", "b": "Fire panel: one task, 240 detector actions", "s": "green", "at": "use PPM actions"},
     {"t": "On the device", "b": "Real completion time; no-access recorded as no access", "s": "amber", "at": "On the device"},
     {"t": "Follow-on work and sampling", "b": "Defects linked to the asset; monthly supervisor checks", "at": "Raise follow-on work"}],
   "side": [{"t": "Hidden risk", "b": "A locked plant room closed as complete", "s": "red", "at": "A locked plant room"}]}},
 {"id": "07", "chapter": "Compliance You Can Defend", "bar": "Compliance", "narration":
  "Now the number everyone reports. PPM compliance sounds simple. It isn't, until you agree what it means, in writing. "
  "In this synthetic month, statutory work is at ninety-five percent, business critical at ninety, discretionary at seventy-seven point six. "
  "The headline is eighty-three point four percent. Respectable. "
  "But inside it are two overdue statutory tasks, and they may be the only items a regulator cares about. "
  "Always report statutory work on its own line, and never average it with discretionary work. "
  "A question we often hear: what else should sit next to the headline? "
  "An evidence measure: completed tasks where every compulsory step and document is present. It shows whether \"complete\" means anything. "
  "And a monthly list of suspended PPMs. In one synthetic case, a housing provider suspended boiler PPMs for a refurbishment that slipped a year. "
  "The block's safety checks quietly dropped out of the compliance base. Nobody lied. The number was simply measuring less than everyone thought. "
  "Suspend, don't delete, record why, and review every suspension older than sixty days.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "window", "title": "Synthetic month: PPM compliance by category", "end": "A question we often hear", "rows": [
       {"t": "Statutory", "b": "120 due · 114 on time · 95.0% · 2 overdue", "s": "red", "at": "statutory work is at"},
       {"t": "Business critical", "b": "300 due · 270 on time · 90.0%", "at": "business critical at ninety"},
       {"t": "Discretionary", "b": "580 due · 450 on time · 77.6%", "at": "discretionary at"},
       {"t": "All work (headline)", "b": "1,000 due · 834 on time · 83.4%", "s": "amber", "at": "The headline is"}],
      "side": [{"t": "Report statutory on its own", "b": "Never averaged", "s": "green", "at": "Always report statutory work"}]},
     q("What else should sit next to the headline?", "A question we often hear"),
     cards("Next to the Headline", [
       ("Evidence measure", "Every compulsory step and document present", "An evidence measure", "green"),
       ("Suspended PPMs list", "Monthly, with reasons", "a monthly list of suspended PPMs", "blue"),
       ("Synthetic: a housing provider", "Boiler PPMs suspended for a year, out of the base", "a housing provider", "red"),
       ("Suspend, don't delete", "Review anything older than 60 days", "Suspend, don't delete", "amber")], cols=2,
       start="An evidence measure")]}},
 {"id": "08", "chapter": "Building and Changing the Plan", "bar": "Building the plan", "narration":
  "Build the plan in order. Clean the asset register first. Record the maintenance source for every regime: "
  "your own, the manufacturer's, or a licensed standard such as SFG20. "
  "Choose a class per regime, design families, then stagger start weeks. "
  "In a synthetic estate, three hundred and ninety quarterly tasks all fell in week one. Re-staggered, it's thirty a week. "
  "Same work, a very different week for the engineers. "
  "Before go-live, look at the planner the way an auditor would: assets with no PPM, assets covered twice, "
  "statutory regimes on the wrong class, and weeks with more planned hours than people. "
  "If you're migrating, the most important field is the last completed date. Get it wrong, and every next date is wrong, "
  "and day one is a flood of overdue tasks. Reconcile next due dates between old and new systems before you switch. "
  "And for any change to a live regime, keep a record: old value, new value, reason, approver and date.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "flow", "heading": "Build the Plan in Order", "end": "In a synthetic estate", "nodes": [
       {"t": "Clean the register", "b": "First", "s": "blue", "at": "Clean the asset register first"},
       {"t": "Record the source", "b": "Own · manufacturer · SFG20 (licensed)", "at": "Record the maintenance source"},
       {"t": "Class and families", "b": "Per regime", "at": "Choose a class per regime"},
       {"t": "Stagger start weeks", "b": "390 in week one becomes 30 a week", "s": "green", "at": "stagger start weeks"}]},
     {"kind": "check", "heading": "Before Go-Live: An Auditor's Look", "start": "Before go-live", "items": [
       {"t": "Assets with no PPM", "at": "assets with no PPM"},
       {"t": "Assets covered twice", "at": "assets covered twice"},
       {"t": "Statutory regimes on the wrong class", "at": "statutory regimes on the wrong class"},
       {"t": "Weeks with more planned hours than people", "at": "more planned hours than people"},
       {"t": "Migrating: last completed dates reconciled", "at": "the most important field is the last completed date"},
       {"t": "Change record: old, new, reason, approver, date", "at": "keep a record"}]}]}},
 {"id": "09", "chapter": "Three Takeaways", "bar": "Takeaways", "narration":
  "Three ideas to take away. Choose the class on purpose. Give families complete content. Report statutory work on its own. "
  "The voice in this video is synthetic, and every example is invented.",
  "visual": {"kind": "check", "heading": "Three Takeaways", "items": [
     {"t": "Choose the class on purpose", "at": "Choose the class on purpose"},
     {"t": "Families need complete content", "at": "Give families complete content"},
     {"t": "Report statutory on its own", "at": "Report statutory work on its own"}]}},
 {"id": "99e", "chapter": "Next", "narration":
  "Read the full article, with every table and the plan review checklist, at www.scaitechs.com, in the SCAITECHS Academy. "
  "Next in this track: Instruction Sets in MRI Evolution, and SFG20, the UK planned maintenance standard. Subscribe to follow the Academy. Thanks for watching.",
  "visual": {"kind": "end", "title": TITLE, "subtitle": "Read the full article at www.scaitechs.com", "next": "Instruction Sets in MRI Evolution · SFG20 in CAFM and EAM"}},
]
