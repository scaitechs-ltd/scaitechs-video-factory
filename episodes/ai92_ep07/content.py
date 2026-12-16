# Maximo Application Suite 9.2 and AI, Episode 7: Scenario, location strategies and PM rationalisation for a healthcare estate (fictional).
# Source of truth: scaitechs.com illustrative scenario "Location-Based Reliability Strategies and PM Rationalisation for a Healthcare Estate". Narration = captions.
from series_cafm_extra import ep_meta, title_sec, end_sec
from series_ai92 import cards

EP = ep_meta("AI92", 7, "Illustrative scenario 'Location-Based Reliability Strategies and PM Rationalisation for a Healthcare Estate' (scaitechs.com, Insights)", version="1.0")
EP["date"] = "13 December 2026"
EP["scenario"] = True
EP["summary"] = "A fictional healthcare estates organisation, DEMO Estates, classifies its PMs as keep, replace or retire, migrates them unchanged to Maximo Application Suite 9.2, then builds location-based reliability strategies in waves. Entirely fictional, built for teaching."
EP["article_url"] = "https://www.scaitechs.com/insights-scenario-location-strategies-pm-rationalisation"
EP["tags"] = "#Maximo #MaximoApplicationSuite #ReliabilityStrategies #PreventiveMaintenance #EstatesManagement"
EP["sections"] = [
 title_sec("AI92", 7),

 {"id": "01", "chapter": "About This Scenario", "bar": "About this scenario", "narration":
  "Before we start: this is an illustrative scenario, a synthetic example built for teaching. It is entirely fictional. The organisation, sites, codes and figures are invented, and it does not refer to any real organisation, client, engagement or incident. "
  "The related article is Reliability Strategies in Maximo Application Suite 9.2: Location Strategies and Job Plans from Mitigation Activities.",
  "visual": cards("About This Scenario", [
     ("Entirely fictional", "No real organisation, person, site or data", "It is entirely fictional", "amber"),
     ("Related article", "Reliability Strategies 9.2", "The related article is", "blue")])},

 {"id": "02", "chapter": "The Situation", "bar": "The situation", "narration":
  "DEMO Estates is a fictional healthcare estates organisation maintaining building services across twenty-two sites, with about twelve thousand locations and thirty thousand assets on IBM Maximo 7.6. Its programme holds about six thousand five hundred active PMs and two thousand one hundred job plans. "
  "It is preparing to upgrade to Maximo Application Suite 9.2 and wants to adopt Reliability Strategies, including location support and job plans from mitigation activities. "
  "Engineers believe the programme is too large in some areas and too thin in others, and audits point to different job plans for the same plant type at different sites. "
  "Constraints: statutory and compliance PMs cannot change without formal sign-off, plant is managed by functional location, the timeline is fixed, and engineering time is limited to two days a month.",
  "visual": {"kind": "multi", "scenes": [
     cards("DEMO Estates (Fictional)", [
       ("22 sites", "12,000 locations · 30,000 assets", "twenty-two sites", "blue"),
       ("6,500 active PMs", "2,100 job plans", "six thousand five hundred active PMs"),
       ("The goal", "Reliability Strategies after the upgrade", "wants to adopt Reliability Strategies", "green")], end="Constraints:"),
     cards("Constraints", [
       ("Statutory PMs", "Formal sign-off for any change", "statutory and compliance PMs", "red"),
       ("Functional locations", "Units replaced like-for-like", "managed by functional location", "blue"),
       ("Fixed timeline", None, "the timeline is fixed", "amber"),
       ("Two days a month", "Of engineering time", "two days a month", "amber")], cols=2, start="Constraints:")]}},

 {"id": "03", "chapter": "Options and Profiling", "bar": "Options and profiling", "narration":
  "Three options. A like-for-like migration with review later carries waste and gaps into the new platform. Full rationalisation before the upgrade cannot fit the timeline. So the team chooses to migrate everything unchanged, classify each PM now, and replace in waves after go-live. "
  "It picks three pilot classes with clear failure history: air handling units, low temperature hot water pumps, and LV distribution boards, and profiles them with read-only queries. "
  "One synthetic result stands out: forty-six distinct job plans for air handling units alone, a strong sign of duplication, and only thirty-four percent of their corrective work carries failure codes.",
  "visual": {"kind": "multi", "scenes": [
     cards("Options Considered", [
       ("Like-for-like, review later", "Carries waste and gaps", "carries waste and gaps", "red"),
       ("Rationalise everything first", "Does not fit the timeline", "cannot fit the timeline", "red"),
       ("Migrate, classify, replace in waves", "Chosen", "replace in waves after go-live", "green")], end="It picks three pilot classes"),
     {"kind": "window", "title": "Synthetic profiling · pilot classes", "start": "It picks three pilot classes", "rows": [
       {"t": "DEMO-AHU", "b": "46 job plans · 34% with failure codes", "s": "amber", "at": "forty-six distinct job plans"},
       {"t": "DEMO-LTHW-PUMP", "b": "31 job plans · 41% with failure codes", "at": "low temperature hot water pumps"},
       {"t": "DEMO-LV-DB", "b": "22 job plans · 18% with failure codes", "at": "LV distribution boards"}],
      "side": [{"t": "46 job plans for one plant type", "b": "A strong sign of duplication", "s": "red", "at": "a strong sign of duplication"}]}]}},

 {"id": "04", "chapter": "Keep, Replace or Retire", "bar": "Classify PMs", "narration":
  "Air handling units and distribution boards are managed by functional location, so their strategies go on locations; pumps are tracked by serial number with rotating spares, so theirs stay on assets. "
  "Then every PM in the pilot classes is marked keep, replace or retire. A monthly inspection is replaced, because strategy mitigation activities cover it with condition checks. A fire damper drop test is kept, as a compliance requirement outside strategy scope. A weekly belt check is retired, because the unit now has a direct drive fan. "
  "The synthetic summary: thirty-eight percent keep, forty-seven percent replace, fifteen percent retire. All PMs still migrate unchanged, and the decisions live in a programme register, not a custom field.",
  "visual": {"kind": "multi", "scenes": [
     cards("Asset or Location Strategy", [
       ("Locations", "Air handling units · distribution boards", "their strategies go on locations", "blue"),
       ("Assets", "Pumps with rotating spares", "theirs stay on assets", "navy")], end="Then every PM"),
     cards("Synthetic Decisions", [
       ("Keep · 38%", "Fire damper drop test: compliance", "A fire damper drop test is kept", "blue"),
       ("Replace · 47%", "Monthly inspection: strategy condition checks", "A monthly inspection is replaced", "green"),
       ("Retire · 15%", "Weekly belt check: direct drive fan now", "A weekly belt check is retired", "red")], start="Then every PM")]}},

 {"id": "05", "chapter": "Standards and Waves", "bar": "Build in waves", "narration":
  "Before any job plan is generated, the team agrees standards: a naming convention, a task structure from isolation to reinstatement, crafts and durations from timesheets, and safety and permit content by plant type. "
  "After the upgrade, wave one covers air handling units at two sites. Select the library strategy and adjust it where local studies differ, apply it to the functional locations, create job plans and PMs from the mitigation activities, review them with the site engineer, and deactivate the replaced PMs on the same day the new ones go live. Coverage is tracked on the implementation dashboard, and results are reviewed every quarter.",
  "visual": cards("Wave One, Step by Step", [
     ("Agree standards first", "Naming · tasks · crafts · safety", "the team agrees standards", "navy"),
     ("Select and adjust strategy", None, "Select the library strategy"),
     ("Apply to locations", None, "apply it to the functional locations"),
     ("Generate and review", "With the site engineer", "review them with the site engineer", "blue"),
     ("Same-day switch-over", "Old PMs off as new go live", "deactivate the replaced PMs on the same day", "green"),
     ("Track and review", "Dashboard · quarterly", "reviewed every quarter")], cols=3)},

 {"id": "06", "chapter": "Outcomes and Lessons", "bar": "Lessons", "narration":
  "The illustrative outcome, invented for teaching: job plans for air handling units fall from forty-six to nine, active PMs on the pilot classes from three thousand four hundred and thirty to two thousand six hundred and ten, and eighty-five percent of pilot locations have a strategy applied, with no statutory PM missed. "
  "Five lessons. Decide before you migrate, change after you migrate. Use locations where function matters. Set standards before generating anything. Keep compliance separate. And switch over on the same day.",
  "visual": cards("Lessons", [
     ("Decide before, change after", None, "Decide before you migrate", "blue"),
     ("Locations where function matters", None, "Use locations where function matters", "navy"),
     ("Standards before generation", None, "Set standards before generating anything"),
     ("Keep compliance separate", None, "Keep compliance separate", "red"),
     ("Switch over on the same day", None, "switch over on the same day", "green")], cols=3)},

 end_sec("AI92", 7),
]
