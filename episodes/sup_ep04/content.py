# Support and Hypercare, Episode 4: Worked Example, Escalating a Data Corruption Issue.
# Source of truth: scaitechs.com article "Illustrative Scenario: Level 1 to Level 3 Escalation of a Data Corruption Issue". Synthetic only.
from series_cafm_extra import ep_meta, title_sec, end_sec, synthetic_sec

EP = ep_meta("SUP", 4, "Article 'Illustrative Scenario: Level 1 to Level 3 Escalation of a Data Corruption Issue' (scaitechs.com, Insights)")
EP["summary"] = "A synthetic worked example: five assets under the wrong building turn out to be 612, moved by a nightly load into IBM Maximo 7.6. How the ticket moves from Level 1 to Level 3, and how it is fixed precisely."
EP["article_url"] = "https://www.scaitechs.com/insights-scenario-data-corruption-escalation"
EP["tags"] = "#Maximo #ApplicationSupport #DataQuality #Integration #EAM #WorkedExample"
EP["sections"] = [
 title_sec("SUP", 4),
 synthetic_sec("synthetic scenario",
  "This worked example is a synthetic scenario, built for teaching. Organisation C is fictional, and all names, figures and timings are invented."),

 {"id": "02", "chapter": "Five Wrong Records", "bar": "The report", "narration":
  "Organisation C, a fictional public sector estates team, runs IBM Maximo 7.6 on SQL Server. A nightly load brings asset updates from a separate survey system. "
  "A planner reports that a handful of assets now appear under the wrong building, and suggests fixing them by hand. "
  "Level 1 logs the ticket as P4 low: five assets, with a workaround. But it notices that all five were updated by the same overnight load. Following the knowledge base, location changes by an automated process go to Level 2, so the ticket is routed rather than fixed by hand.",
  "visual": {"kind": "flow", "heading": "Level 1", "nodes": [
     {"t": "Five assets", "b": "Under the wrong building", "s": "amber", "at": "a handful of assets"},
     {"t": "P4 Low", "b": "Workaround available", "at": "P4 low"},
     {"t": "Same overnight load", "b": "A pattern, not chance", "s": "red", "at": "the same overnight load"},
     {"t": "Routed to Level 2", "b": "Not fixed by hand", "s": "blue", "at": "routed rather than fixed by hand"}]}},

 {"id": "03", "chapter": "Escalation", "narration":
  "Level 2 checks the asset history and confirms the change came from the integration user, not a person. A quick query finds about 600 assets moved by the same load, across 38 buildings. "
  "Planned maintenance for some of them has already generated next week's work orders against the wrong buildings. The priority is raised to P2 high, with the reason recorded, and the ticket goes to Level 3. "
  "Level 3 finds the root cause: the survey system changed its building reference format, adding a leading zero, and the load used a partial match, so some references matched the wrong building. "
  "Comparing the audit records with the previous night's backup identifies exactly 612 assets, and 147 future work orders, none started.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "cards", "heading": "Level 2: the real extent", "end": "Level 3 finds the root cause", "items": [
       {"t": "Integration user", "b": "Not a person", "at": "the integration user"},
       {"t": "About 600 assets", "b": "Across 38 buildings", "s": "red", "at": "about 600 assets"},
       {"t": "P4 to P2", "b": "Reason recorded on the ticket", "s": "amber", "at": "raised to P2 high"}]},
     {"kind": "cards", "heading": "Level 3: root cause and extent", "start": "Level 3 finds the root cause", "items": [
       {"t": "A leading zero", "b": "Reference format changed upstream", "s": "amber", "at": "adding a leading zero"},
       {"t": "Partial match", "b": "Matched the wrong building", "s": "red", "at": "the load used a partial match"},
       {"t": "612 assets · 147 work orders", "b": "Found from audit and backup", "s": "blue", "at": "exactly 612 assets"}]}]}},

 {"id": "04", "chapter": "Resolution", "narration":
  "The nightly load is paused with the client's agreement. A correction script restores each asset's previous location from the audit trail, tested on a copy of production, then run under an approved change with a backup taken first. "
  "The affected future work orders are cancelled and regenerated against the correct locations. A reconciliation of asset counts per building, before the faulty load and after the fix, matches. "
  "And the load's matching rule becomes an exact match, with unmatched records sent to an exception file for review.",
  "visual": {"kind": "flow", "heading": "A precise fix", "nodes": [
     {"t": "Pause the load", "b": "Agreed with the client", "at": "The nightly load is paused"},
     {"t": "Scripted restore", "b": "From the audit trail · tested · approved", "s": "blue", "at": "A correction script"},
     {"t": "Regenerate work", "b": "Against correct locations", "at": "cancelled and regenerated"},
     {"t": "Reconcile", "b": "Counts per building match", "s": "green", "at": "A reconciliation of asset counts"},
     {"t": "Exact match rule", "b": "Exceptions to a file", "at": "an exact match"}]}},

 {"id": "05", "chapter": "Teaching Points", "narration":
  "The teaching points. Five wrong records is a symptom, so always ask what process created them and how many others it touched. "
  "Level 1 did the right thing by routing instead of fixing by hand; manual fixes would have hidden the pattern. "
  "Priorities should change as the impact becomes clear, with the reason written down. And audit trails and backups make precise correction possible. Without them, the fix becomes guesswork.",
  "visual": {"kind": "check", "heading": "Teaching points", "items": [
     {"t": "Ask what created the symptom", "at": "Five wrong records is a symptom"},
     {"t": "Route, do not patch by hand", "at": "routing instead of fixing by hand"},
     {"t": "Re-prioritise with a reason", "at": "Priorities should change"},
     {"t": "Audit trails and backups", "s": "blue", "at": "audit trails and backups"}]}},

 end_sec("SUP", 4),
]
