# Maximo Application Suite 9.2 and AI, Episode 6: Reliability Strategies 9.2, location strategies and job plans (remake v2.0, presenter-free narration).
# Source: long-video script v2.0 of the article "Reliability Strategies 9.2: Location Strategies and Job Plans", article v2.0 (scaitechs.com, Insights). Narration = captions.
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


EP = ep_meta("AI92", 6, "Article 'Reliability Strategies 9.2: Location Strategies and Job Plans', article v2.0, long-video script v2.0 (scaitechs.com, Insights)", version="2.0", narration="2.0")
EP["date"] = "20 December 2026"
EP["summary"] = "What IBM Maximo Reliability Strategies is, what the 9.2 release of 25 June 2026 added (location strategies, job plans and PMs from mitigation activities), how to choose asset or location strategies, how to profile a Maximo 7.6.1.2 PM programme with read-only queries, and how to decide keep, replace or retire before the upgrade."
EP["article_url"] = "https://www.scaitechs.com/insights-mas92-reliability-strategies-locations-job-plans"
EP["tags"] = "#Maximo #MaximoApplicationSuite #IBMMaximo #ReliabilityCentredMaintenance #PreventiveMaintenance #EAM"
EP["sections"] = [
 title_sec("AI92", 6),

 {"id": "01", "chapter": "Maintenance by Accumulation", "bar": "Accumulation", "narration":
  "Let's talk about how preventive maintenance really grows. A job plan written for one site is copied to the next. A PM is added after a failure. And nobody ever retires the PM that stopped making sense. "
  "After ten years on Maximo 7.6.1.2, the programme reflects history more than reliability analysis. Reliability Strategies is IBM's answer inside Maximo Application Suite. "
  "And the 9.2 release added two things that change how you should plan the upgrade. "
  "A question we often hear: why does that matter before the upgrade? Can't we just move everything and look later? You can, and it is often the right first step. "
  "But if you do not decide what you will do with each PM before you move, you carry the waste across, and the decisions get harder after go-live.",
  "visual": {"kind": "multi", "scenes": [
     cards("Maintenance by Accumulation", [
       ("Copied job plans", "Written for one site, copied to the next", "copied to the next", "amber"),
       ("PMs added after failures", "", "A PM is added after a failure", "amber"),
       ("Never retired", "PMs that stopped making sense", "nobody ever retires", "red"),
       ("Reliability Strategies 9.2", "Two changes for upgrade planning", "the 9.2 release added two things", "green")], cols=2, end="A question we often hear"),
     cards("A Question We Often Hear", [
       ("Can't we just move everything and look later?", "", "Can't we just move everything", "amber"),
       ("Decide before you move", "Or carry the waste across", "you carry the waste across", "blue")], cols=1, start="A question we often hear")]}},

 {"id": "02", "chapter": "What Reliability Strategies Is", "bar": "Reliability Strategies", "narration":
  "IBM's documentation describes a library containing hundreds of assets and tens of thousands of possible failures, across operating contexts. "
  "For each asset type you see failure modes, mitigation activities and boundaries. You can also build custom strategies from your own studies. "
  "Two practical points. The library data is separately licensed. And from Maximo Manage 9.0, no extra integration set-up is needed. "
  "The vocabulary is worth thirty seconds. A failure mode is a component, a mechanism and an influence. An action is a task with a time-based or meter-based frequency. "
  "A mitigation activity groups actions you would schedule together. And that is where job plans and PMs come from. "
  "Access uses security groups. Builders create strategies; implementers cannot edit them. Strategies move from draft to ready for review to complete, and a complete strategy is locked. "
  "Your normal site security still applies. So if a central reliability team will build strategies for every site, check now that it can actually see every site.",
  "visual": {"kind": "multi", "scenes": [
     cards("The Library", [
       ("Hundreds of assets", "Tens of thousands of possible failures", "hundreds of assets", "blue"),
       ("Per asset type", "Failure modes, mitigation activities, boundaries", "For each asset type"),
       ("Custom strategies", "From your own studies", "custom strategies"),
       ("Separately licensed library data", "No extra integration from Maximo Manage 9.0", "separately licensed", "amber")], cols=2, end="The vocabulary is worth"),
     {"kind": "flow", "heading": "The Vocabulary", "start": "The vocabulary is worth", "end": "Access uses security groups", "nodes": [
       N("Failure mode", "Component, mechanism, influence", "A failure mode is", "blue"),
       N("Action", "Task with time or meter frequency", "An action is a task"),
       N("Mitigation activity", "Actions scheduled together", "A mitigation activity groups"),
       N("Job plan and PM", "", "where job plans and PMs come from", "green")]},
     {"kind": "window", "title": "Security groups and strategy status", "start": "Access uses security groups", "rows": [
       N("RELIABILITYSTRATEGIES, STRATEGYVIEWER", "", "Access uses security groups", "blue"),
       N("STRATEGYBUILDER creates", "", "Builders create strategies", "green"),
       N("STRATEGYIMPLEMENTER cannot edit", "", "implementers cannot edit them", "amber"),
       N("Draft, Ready for review, Complete (locked)", "", "a complete strategy is locked", "navy")],
      "side": [N("Site security still applies", "Can the central team see every site?", "site security still applies", "red")]}]}},

 {"id": "03", "chapter": "What Changed on 25 June 2026", "bar": "What changed in 9.2", "narration":
  "IBM released Reliability Strategies 9.2 on 25 June 2026. Its product overview lists two changes that matter here. "
  "First, you can apply strategies to Maximo locations, and track implementation against them. Second, you can create, manage and link job plans, PMs and master PMs directly from mitigation activities. "
  "An implementation dashboard shows coverage and gaps. And the overview adds AI to generate mitigation activities and maintenance actions, "
  "with the Maximo AI Service listing boundary and failure list recommendations on an IBM Granite model. "
  "One honest caveat. A practitioner's lab published in November reports that IBM's documentation places job plan and PM generation in Manage 9.3, on a complete strategy, "
  "while the author ran it on 9.2 with a draft. Confirm the behaviour for your release before you plan around a button. "
  "A question we often hear: so which matters more, locations or job plans? Job plans close the gap between analysis and scheduled work. "
  "Locations decide whether the strategy survives the next equipment swap. You need both.",
  "visual": {"kind": "multi", "scenes": [
     cards("Reliability Strategies 9.2, 25 June 2026", [
       ("Locations support", "Apply strategies to locations; track implementation", "apply strategies to Maximo locations", "blue"),
       ("Job plan and PM support", "Create and link job plans, PMs, master PMs from mitigation activities", "link job plans, PMs and master PMs", "green"),
       ("Implementation dashboard", "Coverage and gaps (illustrative)", "An implementation dashboard"),
       ("AI recommendations", "Mitigation activities; boundary and failure lists on Granite", "adds AI to generate")], cols=2, end="One honest caveat"),
     cards("To Confirm for Your Release", [
       ("Which Manage release, which strategy status?", "Documentation: Manage 9.3, complete strategy. Lab: 9.2 with a draft", "One honest caveat", "amber"),
       ("Locations or job plans?", "A question we often hear", "which matters more", "amber"),
       ("You need both", "Job plans close the gap; locations survive the swap", "You need both", "green")], cols=1, start="One honest caveat")]}},

 {"id": "04", "chapter": "Asset or Location?", "bar": "Asset or location", "narration":
  "Here is the decision in one picture. On the left, an air handling position in a plant room. Units are replaced like for like, and what carries the risk is the function at that position. "
  "That is a location strategy. On the right, a breaker that travels through a repair shop. The risk travels with the unit. That is an asset strategy. "
  "Five questions settle most cases. What carries the risk? How are units replaced? Where do you read history? Where are PMs planned today? And who owns the decision? "
  "Our rule of thumb: put the strategy where the work order would be raised if the equipment failed tomorrow. If the answer changes from site to site, fix the hierarchy before you build the strategy.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "code2", "heading": "Asset or Location?", "end": "Five questions settle",
      "left": {"title": "Plant room position AHU-01", "rows": [
        N("Units replaced like for like", "", "an air handling position", "blue"),
        N("Risk is the function at the position", "", "the function at that position"),
        N("Location strategy", "", "That is a location strategy", "green")]},
      "right": {"title": "Travelling circuit breaker", "rows": [
        N("Goes to the repair shop, back to another bay", "", "a breaker that travels", "blue"),
        N("Risk travels with the unit", "", "The risk travels with the unit"),
        N("Asset strategy", "", "That is an asset strategy", "green")]}},
     {"kind": "check", "heading": "Five Questions", "start": "Five questions settle", "items": [
       N("What carries the risk?", at="What carries the risk"),
       N("How are units replaced?", at="How are units replaced"),
       N("Where do you read history?", at="Where do you read history"),
       N("Where are PMs planned today?", at="Where are PMs planned today"),
       N("Who owns the decision?", at="who owns the decision"),
       N("Rule of thumb: where the work order would be raised if it failed tomorrow", at="Our rule of thumb", s="blue")]}]}},

 {"id": "05", "chapter": "Profiling the PM Programme", "bar": "Profiling PMs", "narration":
  "Before deciding anything, profile what you have, with read-only queries on a replica. First: active PMs by class, and whether each sits on an asset, a location, or a route. "
  "Store the results with the date, because they become your baseline. Second: how many distinct job plans each class uses. More than five for one plant type usually means copies made site by site. "
  "Third: job plans with the same description and different numbers. "
  "Fourth: active PMs that generated no work at all in two years. Fifth: intervals normalised to days, so you can compare them with library frequencies. "
  "The date logic differs between DB2, ORACLE and SQL SERVER; the article has all three forms. "
  "Then the foundations. Operating locations with no parent in the primary hierarchy. Assets and locations with no classification. "
  "And how much corrective work carries failure codes, because without that you cannot check a failure mode against your own history. "
  "A question we often hear: we do not flag statutory PMs at all, so how do we find them? Most organisations do not, in base Maximo. "
  "Find the rule they actually use, a work type, a specification or a naming convention, and test it on a sample with your compliance lead before anything else.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "window", "title": "Read-only profiling on a replica (synthetic)", "end": "The date logic differs", "rows": [
       N("Q1 Active PMs by class and target: asset, location, route", "Store with the date: your baseline", "active PMs by class", "blue"),
       N("Q2 Distinct job plans per class", "One class with 46 job plans (synthetic)", "how many distinct job plans"),
       N("Q3 Same description, different numbers", "", "same description and different numbers"),
       N("Q4 PMs with no work in 24 months", "", "generated no work at all in two years", "amber"),
       N("Q5 Intervals normalised to days", "Compare with library frequencies", "intervals normalised to days")],
      "side": [N("More than five per plant type", "Usually copies site by site", "More than five", "amber")]},
     {"kind": "code2", "heading": "Twenty-Four Months Ago, Three Platforms", "start": "The date logic differs", "end": "Then the foundations",
      "left": {"title": "DB2", "rows": [N("CURRENT TIMESTAMP - 24 MONTHS", "", "between DB2", "blue")]},
      "right": {"title": "ORACLE and SQL SERVER", "rows": [
        N("ORACLE: ADD_MONTHS(SYSDATE, -24)", ""),
        N("SQL SERVER: DATEADD(month, -24, GETDATE())", "")]}},
     cards("Foundations", [
       ("Orphan operating locations", "No parent in the primary hierarchy", "Operating locations with no parent", "red"),
       ("No classification", "Assets and locations", "no classification", "amber"),
       ("Failure codes on corrective work", "To check failure modes against history", "carries failure codes", "blue"),
       ("Statutory PMs not flagged?", "Find the real rule; test it with your compliance lead", "we do not flag statutory PMs", "amber")], cols=2, start="Then the foundations")]}},

 {"id": "06", "chapter": "Keep, Replace or Retire", "bar": "Keep, replace, retire", "narration":
  "Now the decision that protects go-live. Every PM in the pilot class is marked keep, replace or retire, with a reason. Keep what is statutory, contractual or already aligned. "
  "Replace what strategy-driven job plans will cover. Retire what no longer addresses a credible failure mode. "
  "Record the decisions in a programme register, not a new custom field. Migrate everything unchanged, then replace in waves after go-live. "
  "And before anyone generates a single job plan, agree the standard: naming, task structure, crafts, durations, materials and safety content. Generating job plans quickly only helps if they all look the same. "
  "A question we often hear: who should make the keep, replace or retire call, planners or engineers? The reliability engineer is responsible, the planner and site engineer are consulted, "
  "and the compliance lead is accountable for anything statutory. Write that down before the first workshop, so nobody argues about it in the third.",
  "visual": {"kind": "multi", "scenes": [
     cards("Every Pilot PM, With a Reason", [
       ("Keep", "Statutory, contractual or already aligned", "Keep what is statutory", "green"),
       ("Replace", "By strategy-driven job plans and PMs after go-live", "Replace what strategy-driven", "blue"),
       ("Retire", "No credible failure mode", "Retire what no longer", "red")], end="Record the decisions"),
     cards("Register, Waves and Standards", [
       ("Programme register", "Not a new custom field", "Record the decisions in a programme register", "blue"),
       ("Migrate unchanged, replace in waves", "After go-live", "Migrate everything unchanged", "green"),
       ("Job plan standard first", "Naming, tasks, crafts, durations, materials, safety", "agree the standard", "amber")], start="Record the decisions", end="A question we often hear"),
     cards("Who Makes the Call?", [
       ("Responsible", "Reliability engineer", "The reliability engineer is responsible", "blue"),
       ("Consulted", "Planner and site engineer", "the planner and site engineer are consulted"),
       ("Accountable for statutory", "Compliance lead", "the compliance lead is accountable", "red")], start="A question we often hear")]}},

 {"id": "07", "chapter": "Three Invented Cases", "bar": "Three cases", "narration":
  "Three invented cases. A metro operator maintains forty-eight reversible tunnel fans by position, and the library has no exact match. "
  "It duplicates the closest strategy as a custom one, adds the reversing duty, and applies it to the fan locations. No match is a starting point, not a blocker. "
  "An electricity distributor rotates breakers through a repair shop. Breaker strategies stay on assets, with master PMs, while transformer bays, which never move, get location strategies. "
  "One organisation, both answers. Decide per class, never once for the whole company. "
  "And a ports authority finds that eleven percent of its active PMs generated no work in two years. Many were route PMs, but a hundred and forty belonged to cranes that no longer exist. "
  "Retire those before the migration, or they will distort every coverage figure on the dashboard after go-live.",
  "visual": cards("Three Invented Cases (Fictional)", [
     ("DEMO Rail", "48 tunnel fans, no library match: custom strategy on fan locations", "A metro operator", "blue"),
     ("DEMO Grid", "Breakers travel, bays do not: decide per class", "An electricity distributor", "green"),
     ("DEMO Ports", "11% silent PMs; 140 for cranes that no longer exist", "a ports authority", "red")])},

 {"id": "08", "chapter": "The Checklist", "bar": "Checklist", "narration":
  "Let's bring it together. Here is what we would want ticked before you build your first strategy. "
  "Library licence confirmed. Release behaviour for job plans and PMs confirmed. A pilot class chosen, and its baseline stored. The statutory rule agreed with compliance. "
  "Keep, replace or retire decided for every pilot PM. Classifications mapped to library asset types. Asset or location decided per class. "
  "The hierarchy fixed where locations will carry strategies. Job plan standards approved. Security designed, including cross-site access. "
  "And a same-day switch-over, so old and new PMs never run together. "
  "A question we often hear: does Maximo check the risk scores and intervals we enter? Not against your history, according to that same lab. "
  "That is the engineer's job, and it is why failure codes matter. Review coverage and corrective work trends every quarter, and adjust a strategy whenever failure history shows a gap it did not predict.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "check", "heading": "Before Your First Strategy", "end": "A question we often hear", "items": [
       N("Library licence confirmed", at="Library licence confirmed"),
       N("Release behaviour for job plans and PMs", at="Release behaviour"),
       N("Pilot class and baseline stored", at="A pilot class chosen"),
       N("Statutory rule agreed with compliance", at="The statutory rule"),
       N("Keep, replace or retire for every pilot PM", at="decided for every pilot PM"),
       N("Classifications mapped to library types", at="Classifications mapped"),
       N("Asset or location per class", at="Asset or location decided"),
       N("Hierarchy fixed; job plan standards approved", at="The hierarchy fixed"),
       N("Security incl. cross-site access", at="Security designed"),
       N("Same-day switch-over", at="same-day switch-over")]},
     cards("Does Maximo Check Risk Scores and Intervals?", [
       ("Not against your history", "According to the same lab", "Not against your history", "amber"),
       ("The engineer's job", "Review coverage and corrective trends every quarter", "That is the engineer's job", "blue")], cols=1, start="A question we often hear")]}},

 {"id": "09", "chapter": "Three Takeaways", "bar": "Takeaways", "narration":
  "Three things to take away. Decide before you migrate, and change after you migrate. Put each strategy where the work order would be raised. And agree standards before you generate anything. "
  "9.2 closes a long gap between reliability analysis and the work that actually gets scheduled. The upgrade is the moment to clean up the programme, not just move it. "
  "The full article has every query, the mapping template and the checklist. The voice in this video is AI-generated. "
  "Examples are synthetic; always validate with IBM's documentation for your release.",
  "visual": cards("Three Takeaways", [
     ("Decide before you migrate", "Change after you migrate", "Decide before you migrate", "blue"),
     ("Where the work is raised", "Asset or location per class", "where the work order would be raised", "green"),
     ("Standards before generation", "", "agree standards before you generate", "amber")])},

 end_sec("AI92", 6),
]
