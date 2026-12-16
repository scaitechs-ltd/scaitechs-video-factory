# Maximo Application Suite 9.2 and AI, Episode 5: Scenario, getting Maximo 7.6 pump data ready for Condition Insight (fictional).
# Source of truth: scaitechs.com illustrative scenario "Preparing IBM Maximo 7.6 Data for Maximo Condition Insight at a Water Utility". Narration = captions.
from series_cafm_extra import ep_meta, title_sec, end_sec
from series_ai92 import cards

EP = ep_meta("AI92", 5, "Illustrative scenario 'Preparing IBM Maximo 7.6 Data for Maximo Condition Insight at a Water Utility' (scaitechs.com, Insights)", version="1.0")
EP["date"] = "13 December 2026"
EP["scenario"] = True
EP["summary"] = "A fictional water utility, DEMO Water, profiles and cleans IBM Maximo 7.6 pump data with read-only queries before a Maximo Condition Insight pilot after its upgrade to Maximo Application Suite 9.2. Entirely fictional, built for teaching."
EP["article_url"] = "https://www.scaitechs.com/insights-scenario-water-utility-condition-data"
EP["tags"] = "#Maximo #MaximoApplicationSuite #DataQuality #ConditionBasedMaintenance #AssetManagement"
EP["sections"] = [
 title_sec("AI92", 5),

 {"id": "01", "chapter": "About This Scenario", "bar": "About this scenario", "narration":
  "Before we start: this is an illustrative scenario, a synthetic example built for teaching. It is entirely fictional. The organisation, sites, codes and figures are invented, and it does not refer to any real organisation, client, engagement or incident. "
  "The related article is Maximo Condition Insight and the Maximo AI Service 9.2.0 Explained for IBM Maximo 7.6 Teams.",
  "visual": cards("About This Scenario", [
     ("Entirely fictional", "No real organisation, person, site or data", "It is entirely fictional", "amber"),
     ("Related article", "Condition Insight and the Maximo AI Service", "The related article is", "blue")])},

 {"id": "02", "chapter": "The Situation", "bar": "The situation", "narration":
  "DEMO Water is a fictional water utility running IBM Maximo 7.6 for about forty thousand assets across treatment works, pumping stations and network sites. It plans to upgrade to Maximo Application Suite 9.2 within eighteen months, and wants to use Condition Insight on its pumps soon after go-live. "
  "The asset management lead asks a simple question: if we switched it on tomorrow, would it tell us anything useful about our pumps? Nobody can answer with confidence. "
  "Pump meters are read in different ways at different sites, failure codes are entered inconsistently, inspection results are mostly free text, and the hierarchy was built site by site. "
  "The constraints: read-only queries in production, a limited clean-up budget, little workshop time, and only synthetic data shared outside the system.",
  "visual": {"kind": "multi", "scenes": [
     cards("DEMO Water (Fictional)", [
       ("40,000 assets", "On IBM Maximo 7.6", "about forty thousand assets", "blue"),
       ("Upgrade in 18 months", "To Maximo Application Suite 9.2", "within eighteen months"),
       ("The question", "Would Condition Insight tell us anything useful?", "would it tell us anything useful", "amber")], end="Pump meters are read"),
     cards("What the Team Already Knows", [
       ("Meters", "Read differently per site", "Pump meters are read in different ways", "amber"),
       ("Failure codes", "Entered inconsistently", "failure codes are entered inconsistently", "amber"),
       ("Inspections", "Mostly free text", "mostly free text", "amber"),
       ("Hierarchy", "Built site by site", "built site by site", "amber")], cols=2, start="Pump meters are read")]}},

 {"id": "03", "chapter": "Options and the Target Questions", "bar": "Options", "narration":
  "Three options. Clean everything before the upgrade: too slow and costly. Migrate as-is and fix later: high risk of poor recommendations and lost trust. Or targeted readiness for one asset class, the pumps, then extend. The team chooses the targeted route. "
  "It starts by writing down the questions it wants answered after the upgrade, for example: which duty pumps show a worsening vibration trend, why has one pump failed three times this year, and what maintenance is recommended for pumps with rising motor current. Those questions decide which data matters.",
  "visual": {"kind": "multi", "scenes": [
     cards("Options Considered", [
       ("Clean everything first", "Too slow and costly", "Clean everything before the upgrade", "red"),
       ("Migrate as-is", "Poor recommendations, lost trust", "Migrate as-is and fix later", "red"),
       ("Targeted readiness", "Pumps first, then extend", "targeted readiness for one asset class", "green")], end="It starts by writing down"),
     cards("Target Questions", [
       ("Worsening vibration?", "Which duty pumps", "worsening vibration trend", "blue"),
       ("Why repeated failures?", "One pump, three failures", "failed three times this year", "blue"),
       ("What maintenance next?", "Rising motor current", "rising motor current", "blue")], start="It starts by writing down")]}},

 {"id": "04", "chapter": "Profiling With Read-Only Queries", "bar": "Profiling", "narration":
  "Next, the team profiles the data with simple read-only queries on out-of-the-box Maximo 7.6 tables: pump assets in scope and how many have an active meter, closed corrective work with and without failure and problem codes, and meter readings older than ninety days. The full illustrative SQL is in the article. "
  "The synthetic results show three very different sites. At DEMO-NORTH, seventy-eight percent of pumps have an active meter and fifty-two percent of corrective work carries failure codes. At DEMO-SOUTH, only forty-one percent have a meter, twenty-three percent have codes, and forty-seven percent of run-hour meters are stale. DEMO-EAST sits in between. "
  "The pattern is clear: DEMO-SOUTH would give poor results, and DEMO-NORTH is the best candidate for an early pilot.",
  "visual": {"kind": "window", "title": "Synthetic profiling results", "rows": [
     {"t": "DEMO-NORTH", "b": "78% with meter · 52% with failure codes · 12% stale", "s": "green", "at": "At DEMO-NORTH"},
     {"t": "DEMO-SOUTH", "b": "41% with meter · 23% with failure codes · 47% stale", "s": "red", "at": "At DEMO-SOUTH"},
     {"t": "DEMO-EAST", "b": "63% with meter · 38% with failure codes · 21% stale", "s": "amber", "at": "DEMO-EAST sits in between"}],
   "side": [{"t": "Pilot candidate", "b": "DEMO-NORTH", "s": "green", "at": "best candidate for an early pilot"}]}},

 {"id": "05", "chapter": "Prioritise and Clean Up", "bar": "Clean-up", "narration":
  "Rather than fixing every pump, the team ranks them by criticality and focuses on the two highest levels, about nine hundred pumps. "
  "Meters: retire duplicates, standardise names and agree minimum reading frequencies. Failure codes: simplify the pump failure hierarchy and give supervisors a short refresher. Inspections: turn the most common free-text checks into structured forms planned for the new system. Hierarchy: move pumps that sit under the wrong station. "
  "Every correction goes through normal, audited Maximo processes, never direct database updates, and one shared register of data issues becomes a go-live criterion for the pilot.",
  "visual": cards("Targeted Clean-Up: About 900 Critical Pumps", [
     ("Meters", "Retire duplicates · standard names · frequencies", "Meters: retire duplicates", "blue"),
     ("Failure codes", "Simpler hierarchy · supervisor refresher", "Failure codes: simplify", "blue"),
     ("Inspections", "Structured forms for the new system", "Inspections: turn the most common", "blue"),
     ("Hierarchy", "Pumps under the right station", "Hierarchy: move pumps", "blue"),
     ("Audited processes only", "No direct database updates", "never direct database updates", "green"),
     ("Readiness register", "A go-live criterion", "a go-live criterion", "navy")], cols=3)},

 {"id": "06", "chapter": "Pilot, Outcomes and Lessons", "bar": "Lessons", "narration":
  "After the upgrade, the pilot enables Condition Insight for the critical pumps at DEMO-NORTH, asks the target questions every week, and records whether engineers accept, adjust or reject each recommendation. "
  "The illustrative outcome, invented for teaching: critical pumps with a current run-hour meter rise from sixty-one to ninety-two percent, and corrective work with full failure codes from thirty-seven to seventy-four percent. "
  "Five lessons. Start from questions, not data. Profile before you promise. Let criticality limit the work. Fix through process, not scripts. And measure acceptance, not just usage.",
  "visual": cards("Lessons", [
     ("Start from questions", None, "Start from questions, not data", "blue"),
     ("Profile before you promise", None, "Profile before you promise", "blue"),
     ("Criticality limits the work", None, "Let criticality limit the work", "navy"),
     ("Fix through process", None, "Fix through process, not scripts", "amber"),
     ("Measure acceptance", None, "measure acceptance, not just usage", "green")], cols=3)},

 end_sec("AI92", 5),
]
