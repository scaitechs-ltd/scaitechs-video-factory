# Support and Hypercare, Episode 3: Worked Example, Month-End Report Failure.
# Source of truth: scaitechs.com article "Illustrative Scenario: Month-End Report Failure". Synthetic only.
from series_cafm_extra import ep_meta, title_sec, end_sec, synthetic_sec

EP = ep_meta("SUP", 3, "Article 'Illustrative Scenario: Month-End Report Failure' (scaitechs.com, Insights)")
EP["summary"] = "A synthetic worked example: a Microsoft Power BI contract report on MRI Evolution data shows 41% on its due date. Triage, diagnosis, resolution and root cause actions."
EP["article_url"] = "https://www.scaitechs.com/insights-scenario-month-end-report-failure"
EP["tags"] = "#PowerBI #MRIEvolution #ApplicationSupport #Reporting #CAFM #WorkedExample"
EP["sections"] = [
 title_sec("SUP", 3),
 synthetic_sec("synthetic scenario",
  "This worked example is a synthetic scenario, built for teaching. Organisation B is fictional, and all names, figures and timings are invented."),

 {"id": "02", "chapter": "What Happened", "narration":
  "Organisation B, a fictional FM provider, uses MRI Evolution for helpdesk and task management, and sends its customer a Microsoft Power BI contract performance report on the third working day of each month. "
  "On the morning the report is due, the tasks completed within target measure shows 41%, against a usual range of 92 to 96%. The customer review meeting is the next morning. "
  "The ticket is raised as P2 high: a key deliverable is failing on its due date, while the rest of the system works normally.",
  "visual": {"kind": "cards", "heading": "What happened (synthetic)", "items": [
     {"t": "41%", "b": "Tasks completed within target", "s": "red", "at": "shows 41%"},
     {"t": "Usually 92 to 96%", "b": "Review meeting tomorrow", "s": "amber", "at": "a usual range of 92 to 96%"},
     {"t": "P2 High", "b": "Key deliverable failing on its due date", "s": "red", "at": "raised as P2 high"}]}},

 {"id": "03", "chapter": "Triage and Diagnosis", "bar": "Triage and diagnosis", "narration":
  "Level 1 confirms the report refreshed successfully overnight, so this is not a refresh failure. It collects a screenshot, the filters and last month's figure, and asks what changed: a new task category was added two weeks earlier. "
  "Level 2 finds the new category set up correctly, with its tasks completed on time. "
  "Level 3 checks the data model. Target times come from a lookup table of categories and response targets, and the new category is missing from it. Its tasks have no target, so they count as not within target. "
  "About 2,300 tasks fell into the new category that month, enough to drag the measure down sharply.",
  "visual": {"kind": "flow", "heading": "From symptom to cause", "nodes": [
     {"t": "Level 1", "b": "Refresh fine · evidence · what changed", "at": "Level 1 confirms"},
     {"t": "Level 2", "b": "New category configured correctly", "at": "Level 2 finds"},
     {"t": "Level 3", "b": "Category missing from the target lookup", "s": "red", "at": "Level 3 checks the data model"},
     {"t": "Scale", "b": "About 2,300 tasks with no target", "s": "amber", "at": "About 2,300 tasks"}]}},

 {"id": "04", "chapter": "Resolution and Root Cause Actions", "bar": "Resolution", "narration":
  "The lookup is updated with the agreed target, after confirmation from the contract manager, and the dataset is refreshed. The measure returns to 94.1%. "
  "The figure is reconciled against a direct count from the source data, and the report goes out the same afternoon with a short note explaining the correction. "
  "Three root cause actions follow: derive targets from MRI Evolution configuration where possible, add a visible count of tasks with no target, which should always be zero, and add update reporting lookups to the change checklist for new categories.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "cards", "heading": "Resolution", "end": "Three root cause actions", "items": [
       {"t": "Lookup updated", "b": "Target agreed with the contract manager", "at": "The lookup is updated"},
       {"t": "94.1%", "b": "After refresh", "s": "green", "at": "returns to 94.1%"},
       {"t": "Reconciled and issued", "b": "Same afternoon, with a note", "s": "blue", "at": "reconciled against a direct count"}]},
     {"kind": "check", "heading": "Root cause actions", "start": "Three root cause actions", "items": [
       {"t": "Targets from configuration", "at": "derive targets from MRI Evolution configuration"},
       {"t": "Tasks with no target: always zero", "at": "a visible count of tasks with no target"},
       {"t": "Lookups in the change checklist", "at": "update reporting lookups"}]}]}},

 {"id": "05", "chapter": "Teaching Points", "narration":
  "The teaching points. A report that refreshes successfully can still be wrong, so check the logic, not just the refresh status. "
  "Any manually maintained lookup is a future incident waiting to happen. "
  "And build a small data health panel into every contract report, so problems show up before the customer sees them.",
  "visual": {"kind": "cards", "heading": "Teaching points", "items": [
     {"t": "Refreshed is not right", "b": "Check the logic", "s": "amber", "at": "can still be wrong"},
     {"t": "Manual lookups", "b": "Future incidents", "s": "red", "at": "manually maintained lookup"},
     {"t": "A data health panel", "b": "In every contract report", "s": "green", "at": "a small data health panel"}]}},

 end_sec("SUP", 3),
]
