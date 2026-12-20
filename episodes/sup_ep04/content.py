# Support and Hypercare, Episode 4: Worked Example: Escalating a Data Corruption Issue. Narration = captions.
# Source: SUP Episode 4 article v2.0 and long-video script v2.0 (scaitechs.com, Insights).
# Presenter-free narration; challenger questions are spoken by the narrator and shown as a card.
# Synthetic scenario throughout (Organisation C and three further invented organisations); all figures invented.
from series_cafm_extra import ep_meta, title_sec, end_sec

THEME = "maximo"


def cards(heading, items, cols=None, **k):
    v = {"kind": "cards", "heading": heading, "items": []}
    for it in items:
        d = dict(zip(("t", "b", "at", "s"), it))
        v["items"].append({key: val for key, val in d.items() if val not in (None, "")})
    if cols: v["cols"] = cols
    v.update(k)
    return v


def q(text, anchor="A question we often hear", **k):
    return cards("A Question We Often Hear", [(text, "", anchor, "amber")], cols=1, start=anchor, **k)


EP = ep_meta("SUP", 4, "SUP Episode 4 article v2.0 'Worked Example: Escalating a Data Corruption Issue from Level 1 to Level 3' "
                       "and long-video script v2.0 (scaitechs.com, Insights)", version="2.0", narration="2.0")
EP["date"] = "20 December 2026"
EP["summary"] = ("A synthetic worked example on IBM Maximo 7.6.1.2: five assets in the wrong building turn out to be a nightly load moving 612 assets. "
                 "Routing instead of fixing, raising the priority with a written reason, the partial match behind it, measuring the extent from audit and backup, "
                 "pausing, correcting and reconciling, and designing loads that fail safely.")
EP["article_url"] = "https://www.scaitechs.com/insights-scenario-data-corruption-escalation"
EP["tags"] = "#Maximo #ApplicationSupport #DataQuality #Integration #EAM #WorkedExample"

EP["sections"] = [
 title_sec("SUP", 4),

 {"id": "01", "chapter": "Just Five Wrong Records", "bar": "Five wrong records", "narration":
  "Some of the most damaging incidents in asset management start as the smallest tickets. "
  "A planner spots five assets in the wrong building, offers to fix them by hand, and moves on. "
  "If it really is five records, fine. If it isn't, five hand fixes hide a pattern that's still running every night. "
  "One more fact frames this story. IBM's regular base support for the Maximo 7.6.1 release ended on the thirtieth of September, twenty twenty-five. "
  "Teams still on it rely more and more on their own knowledge to find and fix problems like this one. "
  "Here's our synthetic setting, with an invented organisation and invented figures. "
  "A public sector estates team runs Maximo 7.6.1.2 on SQL SERVER across a hundred and forty buildings. "
  "Every night, a load brings in asset updates from a separate survey system: condition scores, attributes, "
  "and occasionally a location change, when a surveyor finds an asset somewhere other than the register says.",
  "visual": {"kind": "multi", "scenes": [
     cards("Small Ticket, Big Pattern?", [
       ("Five assets in the wrong building", "Fixed by hand?", "five assets in the wrong building", "amber"),
       ("A pattern still running every night", "Hidden by five hand fixes", "five hand fixes hide a pattern", "red")], cols=1,
       end="One more fact"),
     cards("Context", [
       ("Base support for the Maximo 7.6.1 release ended", "30 September 2025", "IBM's regular base support", "amber"),
       ("More reliance on your own knowledge", "", "rely more and more", "blue")], cols=1,
       start="One more fact", end="Here's our synthetic setting"),
     cards("Synthetic Scenario: Organisation C", [
       ("Public sector estates (fictional)", "Maximo 7.6.1.2 on SQL SERVER · 140 buildings", "A public sector estates team", "blue"),
       ("Nightly load from a survey system", "Condition scores · attributes · occasional location changes", "Every night, a load", "navy")], cols=1,
       start="Here's our synthetic setting")]}},

 {"id": "02", "chapter": "Level 1: Route, Don't Fix", "bar": "Route, don't fix", "narration":
  "The ticket arrives as a P4: five assets in the wrong building, with a workaround. "
  "Level 1 collects the five asset numbers and opens each record's history. All five were changed by the same overnight load, under the integration user. "
  "The knowledge base has a clear rule: location changes made by an automated process go to Level 2. So the ticket is routed, not fixed by hand. "
  "A question we often hear: it's five records. Wouldn't fixing them by hand have been quicker? "
  "Quicker today. The ticket would have closed as resolved, and the load would have run again that night. "
  "That routing decision is the most important moment in the whole story.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "window", "title": "SUP-DEMO-0031 (synthetic)", "end": "A question we often hear", "rows": [
       {"t": "P4 Low · five assets with wrong locations", "b": "Workaround available", "at": "The ticket arrives as a P4"},
       {"t": "Asset history: changed by INTEGRATION_USER", "b": "All five, same overnight load", "s": "amber", "at": "under the integration user"},
       {"t": "Knowledge base rule", "b": "Location changes by an automated process go to Level 2", "s": "green", "at": "The knowledge base has a clear rule"}],
      "side": [{"t": "Routed, not fixed", "b": "By hand", "s": "green", "at": "the ticket is routed, not fixed"}]},
     q("It's five records. Wouldn't fixing them by hand have been quicker?", end="Quicker today"),
     cards("Quicker Today", [
       ("Closed as resolved", "And the load runs again that night", "Quicker today", "red"),
       ("The routing decision", "The most important moment in the story", "That routing decision", "green")], start="Quicker today")]}},

 {"id": "03", "chapter": "Level 2: Scale and Priority", "bar": "Scale and priority", "narration":
  "Level 2 confirms the change came from the integration user, not a person. "
  "One query in the application, filtering assets changed by that user in the last load window, finds about six hundred assets moved, across thirty-eight buildings. "
  "And preventive maintenance had already generated work orders against the wrong buildings for the following week. "
  "So the priority goes up to P2, and the reason is written on the ticket: systematic change by the nightly load, about six hundred assets, "
  "future work orders affected, and it runs again tonight. "
  "A priority that changes isn't a failure of triage. A priority that changes without a written reason is. "
  "A question we often hear: should Level 2 have stopped the load straight away? "
  "Level 2 flagged it, and the service owner decided by quarter past twelve. Ask a few questions. "
  "Will it run again before a fix is ready? Is the damage growing with each run? Does anything urgent depend on tonight's data? "
  "Here the answers were yes, yes and no. So the load was paused.",
  "visual": {"kind": "multi", "scenes": [
     cards("Measuring the Scale (Synthetic)", [
       ("About 600 assets moved", "Across 38 of 140 buildings", "about six hundred assets moved", "red"),
       ("Future work orders", "Generated against the wrong buildings", "preventive maintenance had already generated", "amber")], cols=1,
       end="So the priority goes up"),
     {"kind": "flow", "heading": "Priority With a Written Reason", "start": "So the priority goes up", "end": "A question we often hear", "nodes": [
       {"t": "09:10 P4", "b": "Five assets"},
       {"t": "10:05 P4 routed", "b": "Automated change"},
       {"t": "11:30 P2", "b": "~600 assets · future work orders", "s": "amber", "at": "the priority goes up to P2"},
       {"t": "Reason on the ticket", "b": "Runs again tonight", "s": "green", "at": "the reason is written on the ticket"}]},
     q("Should Level 2 have stopped the load straight away?", end="Level 2 flagged it"),
     {"kind": "check", "heading": "Pause the Load?", "start": "Level 2 flagged it", "items": [
       {"t": "Will it run again before a fix? Yes", "at": "Will it run again"},
       {"t": "Is the damage growing with each run? Yes", "at": "Is the damage growing"},
       {"t": "Does anything urgent depend on tonight? No", "at": "Does anything urgent depend"},
       {"t": "Load paused by the service owner", "at": "So the load was paused"}]}]}},

 {"id": "04", "chapter": "Level 3: The Partial Match", "bar": "The partial match", "narration":
  "Level 3 finds the root cause. The survey system changed its building reference format, adding a leading zero. "
  "The load matched building references with a partial match, so some new references now matched a different building whose code contained the same characters. "
  "Here's the difference. On the left, any location whose code contains the reference can match, and the first one wins. "
  "A format change silently changes which building matches. "
  "On the right, only an exact match on a normalised code within the right site is accepted. "
  "A format change produces no match at all, and the record goes to an exception file for someone to review. "
  "A question we often hear: why would anyone write a partial match in the first place? "
  "Convenience. The codes didn't quite line up on day one, so someone used like. "
  "It works perfectly, until the day the source changes its format.",
  "visual": {"kind": "multi", "scenes": [
     cards("The Root Cause (Synthetic)", [
       ("Format change: B07 becomes B007", "A leading zero added", "adding a leading zero", "amber"),
       ("Partial match", "B007 lands on a different building", "a partial match", "red")], cols=1,
       end="Here's the difference"),
     {"kind": "code2", "heading": "Fragile or Robust Match?", "start": "Here's the difference", "end": "A question we often hear",
      "left": {"title": "Fragile", "rows": [
        {"t": "WHERE l.location LIKE '%' + s.building_ref + '%'", "b": "Any code containing the reference", "s": "red", "at": "On the left"},
        {"t": "First match wins · no match skipped", "b": "A format change silently moves assets", "s": "red", "at": "silently changes which building"}]},
      "right": {"title": "Robust", "rows": [
        {"t": "WHERE l.siteid = s.siteid AND l.location = s.norm_ref", "b": "Exact match on a normalised key, within the site", "s": "green", "at": "On the right"},
        {"t": "No match goes to an exception file", "b": "Reviewed by a person", "s": "green", "at": "goes to an exception file"}]},
      "note": "Illustrative pattern on SQL SERVER. Synthetic names."},
     q("Why would anyone write a partial match in the first place?", end="Convenience"),
     cards("Convenience", [
       ("Codes didn't line up on day one", "So someone used LIKE", "Convenience", "amber"),
       ("Works perfectly", "Until the source changes its format", "until the day the source changes", "red")], start="Convenience")]}},

 {"id": "05", "chapter": "Measuring the Exact Extent", "bar": "Exact extent", "narration":
  "Measuring the extent precisely is what turns a correction from guesswork into a controlled change. "
  "Organisation C had switched on Maximo's electronic audit for the asset location. "
  "That writes each change to an audit table, A underscore asset, with the user and the time. Bruno Portaluri's Maximo blog has a clear walk-through of setting this up. "
  "Join the audit records to the previous night's backup, and you get the exact list: asset, old location, new location, change time. "
  "Six hundred and twelve assets, in twenty-one buildings that lost assets and seventeen that wrongly gained them. "
  "And a hundred and forty-seven future work orders, none started. "
  "One more row matters most: before reversing anything, Level 3 asked the survey team whether any of those moves were real. None were. "
  "If some had been, they'd have been left alone.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "code2", "heading": "Two Sources, One Exact List", "end": "Six hundred and twelve assets",
      "left": {"title": "Audit table A_ASSET", "rows": [
        {"t": "Who, when, new location", "b": "eAudit on the asset location", "s": "blue", "at": "electronic audit for the asset location"},
        {"t": "eAudit user name and timestamp", "b": "Walk-through: Bruno Portaluri's Maximo blog", "at": "with the user and the time"}]},
      "right": {"title": "Previous night's backup", "rows": [
        {"t": "Old location", "b": "Before the load ran", "s": "blue", "at": "the previous night's backup"},
        {"t": "Asset · old · new · change time", "b": "The exact list", "s": "green", "at": "you get the exact list"}]}},
     {"kind": "window", "title": "Extent (synthetic)", "start": "Six hundred and twelve assets", "rows": [
       {"t": "Location changed: 612 assets", "b": "Of 1,940 assets updated", "s": "red", "at": "Six hundred and twelve assets"},
       {"t": "Buildings affected: 38", "b": "21 lost assets · 17 wrongly gained them", "at": "twenty-one buildings"},
       {"t": "Future PM work orders: 147", "b": "Started: 0", "s": "amber", "at": "a hundred and forty-seven future work orders"},
       {"t": "Legitimate moves: 0", "b": "Confirmed by the survey team before reversing", "s": "green", "at": "whether any of those moves were real"}]}]}},

 {"id": "06", "chapter": "Pause, Correct, Reconcile", "bar": "Pause, correct, reconcile", "narration":
  "Now the fix, in the right order. And the first step isn't the correction. It's stopping the damage. "
  "The nightly load was paused with the business owner's agreement, so the damage couldn't grow. "
  "The correction was prepared from the audit trail and the backup, tested on a copy of production, and checked against the extent table. "
  "A backup of the affected rows was taken, the change was approved and run, and the hundred and forty-seven work orders were cancelled and regenerated against the right buildings. "
  "Then asset counts per building were reconciled: all hundred and forty matched. "
  "Communication ran alongside. Planners got a four-sentence notice the same afternoon: which buildings were affected, "
  "don't issue next week's planned work for them until it's regenerated, reactive work is unaffected, and confirmation expected by six tomorrow evening. "
  "From first report to corrected data took two working days, and no maintenance was done in the wrong place. "
  "A question we often hear: did they just run an update statement on the database? "
  "No. For a few hundred assets, the safer default is the application route: re-send the correct locations through a supported mechanism, "
  "such as an inbound integration or MxLoader. The application keeps related data and history consistent. "
  "The database was used only to build the list and prove the result. "
  "If you ever do choose a direct update, follow the vendor's guidance, test it exhaustively, and keep every related table consistent.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "flow", "heading": "The Fix, in the Right Order", "end": "Communication ran alongside", "nodes": [
       {"t": "Pause the load", "s": "red", "at": "The nightly load was paused"},
       {"t": "Prepare and test", "b": "From audit and backup, on a copy", "at": "The correction was prepared"},
       {"t": "Back up, approve, run", "at": "A backup of the affected rows was taken"},
       {"t": "Regenerate 147 work orders", "at": "cancelled and regenerated"},
       {"t": "Reconcile per building", "b": "140 of 140", "s": "green", "at": "asset counts per building were reconciled"}]},
     cards("Communication", [
       ("Four-sentence notice to planners", "Buildings · hold planned work · reactive unaffected · confirmation time", "a four-sentence notice", "blue"),
       ("Two working days", "No maintenance in the wrong place", "From first report to corrected data", "green")], cols=1,
       start="Communication ran alongside", end="A question we often hear"),
     q("Did they just run an update statement on the database?", end="No. For a few hundred assets"),
     {"kind": "code2", "heading": "Which Route for the Correction?", "start": "No. For a few hundred assets",
      "left": {"title": "Application or integration route", "rows": [
        {"t": "Inbound integration or MxLoader", "b": "Business rules applied · history written", "s": "green", "at": "the safer default is the application route"},
        {"t": "The default choice", "s": "green", "at": "keeps related data and history consistent"}]},
      "right": {"title": "Direct database route", "rows": [
        {"t": "Build the list and prove the result", "b": "Read-only use here", "s": "blue", "at": "The database was used only"},
        {"t": "Updates only when unavoidable", "b": "Vendor guidance · exhaustive tests · related tables", "s": "amber", "at": "If you ever do choose a direct update"}]},
      "note": "MxLoader: Bruno Portaluri."}]}},

 {"id": "07", "chapter": "Loads That Fail Safely", "bar": "Loads that fail safely", "narration":
  "The deeper lesson is about design. A load that meets something unexpected should stop or set it aside, not guess. "
  "Exact matching on a normalised key. An exception file that someone reviews. The load changes only the fields it owns. "
  "Audit on every field it changes. And a dedicated integration user for each interface, so history shows exactly which process made a change. "
  "And one simple rule would have turned this whole incident into a non-event: if a run would change the location of more than twenty assets, stop and alert. "
  "The load would have stopped at two in the morning, and someone would have looked at it over coffee. "
  "Level 3 also wrote the five-line root cause note: the symptom, the leading zero and the partial match, the extent, the fix, and four recommendations with owners. "
  "It went into the knowledge base, where the next analyst who sees an odd location change will find it. "
  "Three months later, the survey system changed format again. This time it was announced, tested and absorbed with no incident at all.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "check", "heading": "A Load That Fails Safely", "end": "Level 3 also wrote", "items": [
       {"t": "Exact match on a normalised key", "at": "Exact matching on a normalised key"},
       {"t": "Exception file, reviewed", "at": "An exception file that someone reviews"},
       {"t": "Changes only the fields it owns", "at": "changes only the fields it owns"},
       {"t": "Audit on every field it changes", "at": "Audit on every field it changes"},
       {"t": "Dedicated integration user", "at": "a dedicated integration user"},
       {"t": "Volume threshold: over 20 moves, stop and alert", "at": "more than twenty assets"}]},
     cards("After the Incident", [
       ("Five-line root cause note", "Symptom · cause · extent · fix · four recommendations", "the five-line root cause note", "blue"),
       ("Into the knowledge base", "For the next analyst", "It went into the knowledge base", "navy"),
       ("Three months later", "Format change announced, tested, absorbed", "Three months later", "green")], cols=1,
       start="Level 3 also wrote")]}},

 {"id": "08", "chapter": "The Same Pattern Elsewhere", "bar": "The same pattern elsewhere", "narration":
  "The pattern repeats across platforms. In a synthetic highways depot on Maximo 7.6.1.2 with ORACLE, a telematics feed quietly switched from miles to metres, "
  "and usage-based maintenance fired early on thirty-one vehicles. "
  "In a private hospital group on MRI Evolution, an HR sync merged eighty-four requesters, sending job updates to the wrong people: "
  "a data incident and a personal data incident at the same time. "
  "And at a telecoms tower operator on Maximo Application Suite 9.2 with DB2, a bulk tidy-up script closed twelve live sites. "
  "Every one began as a small, odd-looking ticket. "
  "A question we often hear: so what's the one question Level 1 should always ask? "
  "Who, or what, made this change? If the answer is a process, not a person, route it. "
  "So, three ideas to take away. Ask what process made the change. Measure the extent from audit and backup. And fix the load so it fails safely next time. "
  "The scenario, the organisations and all figures in this video are invented, and the voice is synthetic.",
  "visual": {"kind": "multi", "scenes": [
     cards("The Same Pattern Elsewhere (Synthetic)", [
       ("Highways depot · Maximo 7.6.1.2 on ORACLE", "Telematics feed switched miles to metres", "a synthetic highways depot", "amber"),
       ("Private hospital group · MRI Evolution", "HR sync merged 84 requesters", "a private hospital group", "red"),
       ("Telecoms tower operator · Maximo Application Suite 9.2 on DB2", "Tidy-up script closed 12 live sites", "a telecoms tower operator", "amber")], cols=1,
       end="A question we often hear"),
     q("So what's the one question Level 1 should always ask?", end="Who, or what"),
     cards("Who, or What, Made This Change?", [
       ("A process, not a person?", "Route it", "If the answer is a process", "green")], cols=1,
       start="Who, or what", end="So, three ideas"),
     {"kind": "check", "heading": "Three Takeaways", "start": "So, three ideas", "items": [
       {"t": "Ask what process made the change", "at": "Ask what process made the change"},
       {"t": "Measure extent from audit and backup", "at": "Measure the extent from audit and backup"},
       {"t": "Fix the load so it fails safely", "at": "fix the load so it fails safely"}]}]}},

 end_sec("SUP", 4, "with the timeline, the correction package and the safe-load design table"),
]
