# Maximo Application Suite 9.2 and AI, Episode 6: Reliability Strategies 9.2.
# Source of truth: scaitechs.com article "Reliability Strategies in Maximo Application Suite 9.2: Location Strategies and Job Plans from Mitigation Activities". Narration = captions.
from series_cafm_extra import ep_meta, title_sec, end_sec
from series_ai92 import cards

EP = ep_meta("AI92", 6, "Article 'Reliability Strategies in Maximo Application Suite 9.2: Location Strategies and Job Plans from Mitigation Activities' (scaitechs.com, Insights)", version="1.0")
EP["date"] = "13 December 2026"
EP["summary"] = "What IBM Maximo Reliability Strategies is, what IBM published about the 9.2 release (strategies on locations, job plans and PMs from mitigation activities), and how IBM Maximo 7.6 teams can plan PM rationalisation around the upgrade."
EP["article_url"] = "https://www.scaitechs.com/insights-mas92-reliability-strategies-locations-job-plans"
EP["tags"] = "#Maximo #MaximoApplicationSuite #IBMMaximo #ReliabilityCentredMaintenance #PreventiveMaintenance #EAM"
EP["sections"] = [
 title_sec("AI92", 6),

 {"id": "01", "chapter": "Maintenance by Accumulation", "bar": "Introduction", "narration":
  "Preventive maintenance in many IBM Maximo 7.6 systems has grown by accumulation. A job plan written for one site is copied to another, a PM is added after a failure, and nobody removes the PM that no longer makes sense. Over a decade, the programme reflects history more than reliability analysis. "
  "IBM Maximo Reliability Strategies is IBM's answer to that problem inside Maximo Application Suite. In the 9.2 release of June 2026, IBM added two capabilities that matter a great deal when planning the upgrade: strategies applied to locations, and job plans and PMs created directly from mitigation activities. "
  "This episode summarises IBM's public documentation and release notes, and labels our own analysis.",
  "visual": {"kind": "flow", "heading": "How PM Programmes Grow", "nodes": [
     {"t": "Copied job plans", "b": "From one site to another", "at": "copied to another"},
     {"t": "PMs after failures", "at": "a PM is added after a failure"},
     {"t": "Nothing removed", "s": "amber", "at": "nobody removes the PM"},
     {"t": "History, not reliability", "s": "red", "at": "reflects history more than reliability analysis"}]}},

 {"id": "02", "chapter": "What Reliability Strategies Is", "bar": "What it is", "narration":
  "IBM's Maximo Manage documentation describes Reliability Strategies as a library of asset-specific failure details and mitigation activities, built by industry and domain experts and covering hundreds of asset types and tens of thousands of possible failures. "
  "Users can view failure modes, mitigation activities and boundary information for an asset type and configuration, and can build custom strategies from their own reliability studies. "
  "Three practical points: the strategy library data is separately licensed; from Maximo Application Suite 9.0 no extra integration set-up is needed for Maximo Manage; and access is controlled by four security groups, while normal Maximo site security still applies. "
  "IBM has used generative AI to expand the library since 2024, and in 9.2 the Maximo AI Service adds recommendations for asset boundaries and failure lists, using an IBM Granite model.",
  "visual": cards("Reliability Strategies at a Glance", [
     ("A library of failure knowledge", "Failure modes · mitigation activities · boundaries", "a library of asset-specific failure details", "blue"),
     ("Custom strategies", "From your own reliability studies", "build custom strategies", "navy"),
     ("Separately licensed", "Confirm with IBM or your partner", "separately licensed", "amber"),
     ("Four security groups", "Site security still applies", "four security groups"),
     ("AI recommendations", "Boundaries and failure lists in 9.2", "recommendations for asset boundaries", "green")], cols=3)},

 {"id": "03", "chapter": "What Changed in June 2026", "bar": "What changed", "narration":
  "IBM released Reliability Strategies 9.2 on 25 June 2026. Two changes stand out in the release notes and product overview. "
  "First, locations support. Strategies can now be applied to Maximo locations, with implementation tracked against them, and an implementation dashboard shows coverage and gaps. In our view this matters because many utilities, facilities and transport organisations maintain at functional location level: a duty pump position or an air handling plant room needs a strategy, whichever physical unit is installed today. "
  "Second, job plan and PM support. Job plans, PMs and master PMs can be created, managed and linked directly from mitigation activities, so strategies reach Maximo Manage without retyping them by hand. In our view this closes the manual gap between a reliability study and the maintenance that actually gets scheduled. "
  "IBM has since published a planning patch in August 2026; review it for your release.",
  "visual": cards("Reliability Strategies 9.2", [
     ("Locations support", "Strategy follows the function · coverage dashboard", "First, locations support", "blue"),
     ("Job plans and PMs from mitigation activities", "No retyping by hand", "Second, job plan and PM support", "green"),
     ("August 2026 planning patch", "Review for your release", "planning patch in August 2026", "amber")])},

 {"id": "04", "chapter": "What This Means for Maximo 7.6 Teams", "bar": "Our analysis", "narration":
  "Our analysis for teams planning the upgrade. Do not migrate PMs blindly. A like-for-like migration is the lowest-risk technical step and often the right first step, but if you intend to adopt Reliability Strategies, decide early which PMs will be kept because they are statutory or contractual, replaced by strategy-driven job plans after go-live, or retired because they no longer address a credible failure mode. That changes scope, testing and training. "
  "Model locations well: strategy on location only works if the hierarchy is sound, not used as cost buckets or left behind when assets move. "
  "Map classifications to strategy asset types, which can start in a spreadsheet before the upgrade. "
  "Agree job plan standards now: naming, task structure, crafts, durations, materials and safety content. "
  "And confirm licensing for the strategy library before building the plan around it.",
  "visual": {"kind": "multi", "scenes": [
     cards("Keep, Replace or Retire", [
       ("Keep", "Statutory or contractual", "kept because they are statutory", "blue"),
       ("Replace", "Strategy-driven after go-live", "replaced by strategy-driven job plans", "green"),
       ("Retire", "No credible failure mode", "retired because they no longer", "red")], end="Model locations well"),
     {"kind": "check", "heading": "Prepare on Maximo 7.6", "start": "Model locations well", "items": [
       {"t": "Model locations well", "at": "Model locations well"},
       {"t": "Map classifications to strategy asset types", "at": "Map classifications to strategy asset types"},
       {"t": "Agree job plan standards", "at": "Agree job plan standards"},
       {"t": "Confirm library licensing", "at": "confirm licensing"}]}]}},

 {"id": "05", "chapter": "A Practical Approach", "bar": "Practical approach", "narration":
  "Our team suggests a general sequence, not an IBM method. Choose a pilot asset class with clear failure history, such as pumps, air handling units or switchgear. Profile the Maximo 7.6 data: assets and locations, PMs and job plans, failure codes and meter coverage. Map classifications to strategy asset types. Compare current PMs with library mitigation activities and mark each keep, replace or retire. Decide asset versus location strategies. Plan the migration scope to match. "
  "After the upgrade, build strategies, generate job plans and PMs, review them before activation, and track coverage on the dashboard alongside corrective work trends.",
  "visual": {"kind": "flow", "heading": "A Practical Sequence", "nodes": [
     {"t": "Pilot class", "at": "Choose a pilot asset class"},
     {"t": "Profile", "at": "Profile the Maximo 7.6 data"},
     {"t": "Map and compare", "b": "Keep · replace · retire", "s": "blue", "at": "Compare current PMs"},
     {"t": "Asset or location", "at": "Decide asset versus location"},
     {"t": "Migrate, then build", "s": "navy", "at": "After the upgrade, build strategies"},
     {"t": "Track coverage", "s": "green", "at": "track coverage on the dashboard"}]}},

 {"id": "06", "chapter": "Questions and Our View", "bar": "Our view", "narration":
  "Before starting, ask who owns reliability decisions, which PMs are statutory and who signs off changes to them, where FMEA studies are held today, how strategies will be reviewed after failures, and what evidence will show the programme works. "
  "The 9.2 additions close a long-standing gap between reliability analysis and scheduled maintenance. For IBM Maximo 7.6 teams, the opportunity is to treat the upgrade as the moment to clean up the maintenance programme, not just move it. All IBM facts in this episode come from the public sources listed in the article.",
  "visual": cards("Questions to Ask First", [
     ("Who owns reliability decisions?", None, "who owns reliability decisions", "blue"),
     ("Which PMs are statutory?", "And who signs off changes", "which PMs are statutory"),
     ("Where are FMEA studies held?", None, "where FMEA studies are held"),
     ("How are strategies reviewed?", "After failures", "how strategies will be reviewed"),
     ("What evidence shows it works?", None, "what evidence will show", "green")], cols=3)},

 end_sec("AI92", 6),
]
