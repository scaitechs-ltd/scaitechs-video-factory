# Maximo Application Suite 9.2 and AI, Episode 7: Scenario, location strategies and PM rationalisation for a healthcare estate (remake v2.0, presenter-free narration, fictional, series finale).
# Source: long-video script v2.0 of the illustrative scenario "Location Strategies and PM Rationalisation for a Healthcare Estate", article v2.0 (scaitechs.com, Insights). Narration = captions.
from series_cafm_extra import ep_meta, title_sec, end_sec
from series_ai92 import cards


def N(t, b="", at=None, s=None):
    d = {"t": t}
    if b: d["b"] = b
    if at: d["at"] = at
    if s: d["s"] = s
    return d


def ask(q, at, start=None, end=None):
    v = cards("A Question We Often Hear", [(q, "", at, "amber")], cols=1)
    if start: v["start"] = start
    if end: v["end"] = end
    return v


EP = ep_meta("AI92", 7, "Illustrative scenario 'Location Strategies and PM Rationalisation for a Healthcare Estate', article v2.0, long-video script v2.0 (scaitechs.com, Insights)", version="2.0", narration="2.0")
EP["date"] = "20 December 2026"
EP["scenario"] = True
EP["summary"] = "A fictional healthcare estates organisation, DEMO Estates, profiles its Maximo 7.6.1.2 PM programme, draws the compliance line, decides keep, replace or retire for every pilot PM, migrates unchanged to Maximo Application Suite 9.2, then builds location-based reliability strategies in waves with a same-day switch-over. Entirely fictional, built for teaching."
EP["article_url"] = "https://www.scaitechs.com/insights-scenario-location-strategies-pm-rationalisation"
EP["tags"] = "#Maximo #MaximoApplicationSuite #ReliabilityStrategies #PreventiveMaintenance #EstatesManagement"
EP["sections"] = [
 title_sec("AI92", 7),

 {"id": "01", "chapter": "An Invented Estate, a Real Problem", "bar": "The estate", "narration":
  "Today's estate is invented from top to bottom. We call it DEMO Estates: twenty-two sites, twelve thousand locations, thirty thousand assets, all on Maximo 7.6.1.2. "
  "Six and a half thousand active PMs. Two thousand one hundred job plans. A fixed date for the move to Maximo Application Suite 9.2, "
  "and a wish to adopt Reliability Strategies, with strategies on locations and job plans generated from mitigation activities. "
  "The symptoms will sound familiar. Engineers think the programme is too heavy in places and too thin in others. An audit finds different job plans for the same plant at different sites. "
  "Planned hours do not match the hours technicians book. And nobody can quickly say which PMs are statutory. "
  "A question we often hear: presumably no statutory date can be missed while all this changes? Not one. That is the constraint that shapes everything else.",
  "visual": {"kind": "multi", "scenes": [
     cards("DEMO Estates (Fictional)", [
       ("22 sites", "12,000 locations, 30,000 assets", "twenty-two sites", "blue"),
       ("6,500 active PMs", "2,100 job plans", "Six and a half thousand active PMs"),
       ("Upgrade date fixed", "Maximo Application Suite 9.2 and Reliability Strategies", "A fixed date for the move", "navy")], end="The symptoms will sound familiar"),
     cards("Symptoms", [
       ("Too heavy and too thin", "", "too heavy in places", "amber"),
       ("Different job plans, same plant", "", "different job plans for the same plant", "amber"),
       ("Planned vs booked hours", "", "Planned hours do not match", "amber"),
       ("Statutory PMs unknown", "No statutory date can be missed", "which PMs are statutory", "red")], cols=2, start="The symptoms will sound familiar")]}},

 {"id": "02", "chapter": "Three Options, One Choice", "bar": "Options", "narration":
  "Three options. Move all six and a half thousand PMs unchanged and review later: lowest technical risk, but the waste and gaps come with you, and decisions get harder after go-live. "
  "Review every PM against strategies before the upgrade: there is not time. Or the middle path. Migrate everything unchanged. Decide keep, replace or retire for every pilot PM now. "
  "And replace in waves after go-live. "
  "The team chooses the middle path, knowing it has two engineering days a month, and that any new task in a clinical area needs an agreed access window.",
  "visual": cards("Three Options, One Choice", [
     ("A. Like-for-like, review later", "Waste and gaps come with you", "Move all six and a half thousand PMs", "amber"),
     ("B. Full rationalisation first", "There is not time", "Review every PM against strategies", "red"),
     ("C. Migrate all, decide now, replace in waves", "Chosen", "the middle path", "green"),
     ("2 engineering days a month", "Clinical access windows required", "two engineering days a month", "blue")], cols=2)},

 {"id": "03", "chapter": "What the Profile Showed", "bar": "The profile", "narration":
  "Three pilot classes, each behaving differently. Air handling units, managed by plant room position. Low-temperature hot water pumps, tracked by serial number with rotating spares. "
  "And low-voltage distribution boards: lots of positions, very little corrective work. "
  "Read-only queries on a reporting replica count locations, active PMs, distinct job plans, corrective work and failure coding for each class. "
  "A fifth query turns job plan labour and PM intervals into planned hours a year. "
  "Two numbers jump out. Forty-six distinct job plans for air handling units alone, a clear sign of copies made site by site. "
  "And only eighteen percent of corrective work on distribution boards carries failure codes, so the team cannot yet test failure modes against its own history there. "
  "A question we often hear: the database is still ORACLE, so will those queries survive the move to DB2? Most will. "
  "But anything that subtracts two timestamps to count days late must be rewritten. On DB2, compare the DAYS function of each date instead. The article shows the forms for each database.",
  "visual": {"kind": "multi", "scenes": [
     cards("Three Pilot Classes", [
       ("Air handling units (AHU)", "By plant room position", "Air handling units, managed", "blue"),
       ("LTHW pumps", "Serial numbers, rotating spares", "Low-temperature hot water pumps"),
       ("LV distribution boards", "Many positions, little corrective work", "low-voltage distribution boards")], end="Read-only queries"),
     {"kind": "window", "title": "Profile per class (synthetic, reporting replica)", "start": "Read-only queries", "end": "A question we often hear", "rows": [
       N("Locations, active PMs, distinct job plans", "", "count locations, active PMs", "blue"),
       N("Corrective work and failure coding", "", "corrective work and failure coding"),
       N("Planned hours a year", "Job plan labour x PM intervals", "planned hours a year"),
       N("AHU: 46 distinct job plans", "Copies made site by site", "Forty-six distinct job plans", "red"),
       N("LV boards: 18% with failure codes", "Cannot yet test failure modes", "only eighteen percent", "amber")]},
     {"kind": "code2", "heading": "Days Late, ORACLE to DB2", "start": "A question we often hear",
      "left": {"title": "ORACLE today", "rows": [
        N("Subtracting two dates gives days", "", "the database is still ORACLE", "blue"),
        N("Most queries survive the move", "", "Most will", "green")]},
      "right": {"title": "DB2 after the move", "rows": [
        N("Timestamp subtraction: rewrite", "", "must be rewritten", "red"),
        N("DAYS(due) - DAYS(done)", "Compare the DAYS function of each date", "compare the DAYS function", "green")]}}]}},

 {"id": "04", "chapter": "Asset or Location, and the Compliance Line", "bar": "Compliance line", "narration":
  "Next, where each strategy lives. Air handling units and distribution boards sit in fixed positions, and units are replaced like for like, so their strategies go on locations. "
  "Pumps move through a spares pool, so their strategies stay on the assets. "
  "Before a single PM is classified, the team draws a line. Which PMs are statutory or mandatory under the organisation's compliance framework? Base Maximo has no standard flag for that. "
  "DEMO Estates uses an existing work type. It tests that rule on a sample of two hundred PMs with the compliance lead, finds thirty-one with the wrong work type, "
  "and corrects them through the PM application before going any further. "
  "And then a simple rule. A statutory PM is kept, or replaced only by one that meets the same requirement, with the compliance lead's written sign-off. It is never retired here. "
  "Which requirements apply to you, and how often, is a question for your compliance lead, not for a strategy library.",
  "visual": {"kind": "multi", "scenes": [
     cards("Where Each Strategy Lives", [
       ("AHU", "Location", "their strategies go on locations", "blue"),
       ("LV distribution board", "Location", "distribution boards sit in fixed positions", "blue"),
       ("LTHW pump", "Asset: moves through the spares pool", "Pumps move through a spares pool", "green")], end="Before a single PM is classified"),
     {"kind": "window", "title": "Compliance sample check (synthetic)", "start": "Before a single PM is classified", "rows": [
       N("No standard statutory flag in base Maximo", "", "Base Maximo has no standard flag", "amber"),
       N("Rule: work type COMP-STAT", "An existing work type", "uses an existing work type", "blue"),
       N("Sample: 200 PMs; 31 wrongly typed", "Corrected in the PM application", "finds thirty-one", "red"),
       N("Keep, or replace only with written sign-off", "Never retired in this programme", "It is never retired here", "green")],
      "side": [N("Your compliance lead decides", "Not the strategy library", "a question for your compliance lead", "navy")]}]}},

 {"id": "05", "chapter": "Keep, Replace or Retire", "bar": "Keep, replace, retire", "narration":
  "Now every pilot PM gets a decision and a reason. A monthly air handling inspection: replace, because strategy mitigation activities cover it with condition checks. "
  "A three-monthly filter change: replace, with the interval set by the strategy and differential-pressure readings. "
  "A fire damper drop test: keep, because it is a compliance requirement outside strategy scope. A weekly belt check on a unit that now has a direct-drive fan: retire. There is no belt. "
  "Across the three classes: thirty-eight percent keep, forty-seven percent replace, fifteen percent retire. All of them still migrate unchanged, so nothing stops on go-live. "
  "The decisions live in a programme register, with an owner, a wave and a sign-off, not in a custom field.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "window", "title": "Pilot PM extract (synthetic)", "end": "Across the three classes", "rows": [
       N("Monthly air handling inspection: REPLACE", "Condition checks from mitigation activities", "A monthly air handling inspection", "blue"),
       N("Three-monthly filter change: REPLACE", "Interval from strategy and differential pressure", "A three-monthly filter change", "blue"),
       N("Fire damper drop test: KEEP", "Compliance requirement outside strategy scope", "A fire damper drop test", "green"),
       N("Weekly belt check, direct-drive fan: RETIRE", "There is no belt", "There is no belt", "red")]},
     cards("Across the Three Classes (Synthetic)", [
       ("Keep 38%", "", "thirty-eight percent keep", "green"),
       ("Replace 47%", "", "forty-seven percent replace", "blue"),
       ("Retire 15%", "", "fifteen percent retire", "red"),
       ("All migrate unchanged", "Register: owner, wave, sign-off; no custom field", "All of them still migrate unchanged", "navy")], cols=4, start="Across the three classes")]}},

 {"id": "06", "chapter": "Standards, Waves and the Switch-Over", "bar": "Standards and switch-over", "narration":
  "Before anything is generated, the team agrees a job plan standard. One naming convention. One task structure, from permit and isolation to reinstatement. "
  "Crafts and durations from real timesheets, not old job plans. Safety, permits and clinical access windows by plant type and area. "
  "And every reading task names its meter, so the data feeds condition analysis later. "
  "After the upgrade, wave one covers air handling units at two sites. Select the library strategy, adjust it where local studies differ, apply it to the functional locations, "
  "generate job plans and PMs from the mitigation activities, and review them with the site engineer before activation. "
  "Then the switch-over runbook. Ten working days out, align the first due dates of new PMs with the next due dates of the old ones. Five days out, compliance confirms the wave. "
  "On the day, deactivate old and activate new in one session, and run a duplicate check. A week later, check the first work orders on site. "
  "And at ninety days, the first quarterly review: coverage, corrective trends, and hours booked against hours planned. "
  "Waves two and three then take the same route to the other sites, and to pumps and distribution boards. "
  "A question we often hear: why does the same day matter so much? Surely a week of overlap is safer? A week of overlap means two sets of work orders for the same plant, technicians picking one, "
  "and a compliance report that cannot tell which one counts. A gap is worse. Same day, one session, with a check query afterwards.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "check", "heading": "Job Plan Standard", "end": "After the upgrade, wave one", "items": [
       N("Naming: DEMO-JP-AHU-VIBCHK-3M", at="One naming convention"),
       N("Tasks: permit and isolation to reinstatement", at="One task structure"),
       N("Crafts and durations from real timesheets", at="real timesheets"),
       N("Safety, permits, clinical access windows", at="clinical access windows"),
       N("Every reading names its meter", at="every reading task names its meter")]},
     {"kind": "flow", "heading": "Wave 1: AHUs at Two Sites", "start": "After the upgrade, wave one", "end": "Then the switch-over runbook", "nodes": [
       N("Select library strategy", "", "Select the library strategy", "blue"),
       N("Adjust, record why", "", "adjust it where local studies differ"),
       N("Apply to locations", "", "apply it to the functional locations"),
       N("Generate job plans and PMs", "May start as Draft: confirm for your release", "generate job plans and PMs", "amber"),
       N("Review, then activate", "With the site engineer", "review them with the site engineer", "green")]},
     {"kind": "flow", "heading": "Switch-Over Runbook", "start": "Then the switch-over runbook", "end": "A question we often hear", "nodes": [
       N("T-10", "Align first due dates", "Ten working days out", "blue"),
       N("T-5", "Compliance confirms", "Five days out"),
       N("T", "Old off, new on, one session; duplicate check", "On the day", "red"),
       N("T+7", "First work orders checked", "A week later"),
       N("T+90", "Quarterly review", "at ninety days", "green")]},
     cards("Why the Same Day?", [
       ("A week of overlap", "Two sets of work orders; which one counts?", "A week of overlap means", "red"),
       ("A gap is worse", "", "A gap is worse", "red"),
       ("Same day, one session", "With a check query afterwards", "Same day, one session", "green")], start="A question we often hear")]}},

 {"id": "07", "chapter": "Outcomes and Three More Cases", "bar": "Outcomes", "narration":
  "Our illustrative outcome, invented for teaching. Job plans for air handling units fall from forty-six to nine. "
  "Active PMs on the pilot classes from three thousand four hundred and thirty to two thousand six hundred and ten. Eighty-five percent of pilot locations have a strategy. And no statutory PM is missed. "
  "Three more invented cases. A community provider in leased buildings still holds PMs for plant its landlord maintains: confirm who maintains what before applying any strategy. "
  "A teaching campus finds generated job plans assume a two-hour ventilation shutdown that clinical teams cannot give: put access constraints in the standard. "
  "And a specialist centre generates its first job plans in test, and none includes the permit and isolation steps. A mitigation activity knows the failure mode. It does not know your safety system. "
  "A question we often hear: so generated job plans always need a human review? Always, before activation. The library gives you the reliability logic. Your standard gives you the safety, the access and the format.",
  "visual": {"kind": "multi", "scenes": [
     cards("Illustrative Outcomes (Invented)", [
       ("AHU job plans", "46 to 9", "fall from forty-six to nine", "green"),
       ("Active PMs, pilot classes", "3,430 to 2,610", "Active PMs on the pilot classes", "green"),
       ("Planned hours", "21,800 to 18,200 a year", "Active PMs on the pilot classes", "blue"),
       ("Pilot locations with a strategy", "0% to 85%", "Eighty-five percent of pilot locations", "blue"),
       ("Statutory PMs missed", "0", "no statutory PM is missed", "green")], cols=3, end="Three more invented cases"),
     cards("Three More Invented Cases", [
       ("Clinics with a landlord", "Confirm who maintains what", "A community provider", "amber"),
       ("Ventilation that cannot stop", "Access constraints in the standard", "A teaching campus", "amber"),
       ("The permit that went missing", "The library does not know your safety system", "a specialist centre", "red")], start="Three more invented cases", end="A question we often hear"),
     cards("Do Generated Job Plans Always Need a Human Review?", [
       ("Always, before activation", "Library: reliability logic. Standard: safety, access, format", "Always, before activation", "green")], cols=1, start="A question we often hear")]}},

 {"id": "08", "chapter": "Five Lessons", "bar": "Five lessons", "narration":
  "Five lessons. Decide before you migrate, and change after you migrate. Use locations where the function matters more than the unit. Set standards before you generate anything. "
  "Keep compliance separate, with its own governance. And switch over on the same day, so old and new PMs never run side by side. "
  "A question we often hear: if I could only take one of those back to my team? Draw the compliance line first. Every other decision gets easier once everyone knows what cannot be touched.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "check", "heading": "Five Lessons", "end": "A question we often hear", "items": [
       N("Decide before you migrate, change after", at="Decide before you migrate"),
       N("Locations where the function matters", at="Use locations"),
       N("Standards before generation", at="Set standards"),
       N("Compliance separate, own governance", at="Keep compliance separate"),
       N("Same-day switch-over", at="switch over on the same day")]},
     cards("If You Take Only One Back", [
       ("Draw the compliance line first", "Every other decision gets easier", "Draw the compliance line first", "amber")], cols=1, start="A question we often hear")]}},

 {"id": "09", "chapter": "Series Wrap", "bar": "Series wrap", "narration":
  "That completes the main story of this series. We have covered the agentic Maximo Assistant, external AI agents through the MCP server, a governed agent pilot, Condition Insight, "
  "data readiness for pumps, Reliability Strategies in 9.2, and now a full estate putting it into practice. "
  "The thread running through all seven is the same: the AI is only as good as the records underneath it, and the upgrade is the best moment you will get to put those records right. "
  "The full article for this episode has the profiling queries, the switch-over runbook, the pitfalls and the checklist. "
  "If you are still planning the platform move itself, the companion series, Moving to Maximo Application Suite 9.2, starts with ORACLE to DB2. "
  "The voice in this video is AI-generated. The scenario is invented; always validate with IBM's documentation for your release, and with your own compliance lead.",
  "visual": {"kind": "check", "heading": "Maximo Application Suite 9.2 and AI: Seven Episodes", "items": [
     N("1 The agentic Maximo Assistant", at="the agentic Maximo Assistant", s="blue"),
     N("2 External AI agents through the MCP server", at="external AI agents through the MCP server", s="blue"),
     N("3 A governed agent pilot", at="a governed agent pilot", s="blue"),
     N("4 Condition Insight and the AI Service", at="Condition Insight", s="blue"),
     N("5 Data readiness for pumps", at="data readiness for pumps", s="blue"),
     N("6 Reliability Strategies in 9.2", at="Reliability Strategies in 9.2", s="blue"),
     N("7 A full estate in practice", at="a full estate putting it into practice", s="green"),
     N("Companion series: Moving to Maximo Application Suite 9.2", at="the companion series", s="navy")]}},

 end_sec("AI92", 7),
]
