# Support and Hypercare, Episode 5: Worked Example, A Six-Week Hypercare Plan.
# Source of truth: scaitechs.com article "Illustrative Scenario: Hypercare Plan After a CAFM Go-Live". Synthetic only.
from series_cafm_extra import ep_meta, title_sec, end_sec, synthetic_sec

EP = ep_meta("SUP", 5, "Article 'Illustrative Scenario: Hypercare Plan After a CAFM Go-Live' (scaitechs.com, Insights)")
EP["summary"] = "A synthetic worked example: a six-week hypercare plan for a 120-site contract moving onto MRI Evolution, with exit criteria, roles, daily checks, a week-by-week plan, typical issues and handover outputs."
EP["article_url"] = "https://www.scaitechs.com/insights-scenario-hypercare-plan"
EP["tags"] = "#Hypercare #MRIEvolution #GoLive #CAFM #FacilitiesManagement #WorkedExample"
EP["sections"] = [
 title_sec("SUP", 5),
 synthetic_sec("synthetic scenario",
  "This worked example is a synthetic scenario, built for teaching. Organisation D is fictional, and all names, figures and timings are invented."),

 {"id": "02", "chapter": "Scope, Exit Criteria and Team", "bar": "Scope and team", "narration":
  "Organisation D, a fictional FM company, is moving a 120-site contract onto MRI Evolution, with assets, locations, schedules and twelve months of task history, and reporting in Microsoft Power BI. "
  "Hypercare lasts six weeks, covering the first month-end. Exit criteria: no open P1 or P2 issues for ten working days, interface errors within tolerance for two weeks, the first month-end reports issued and reconciled, and the knowledge base and runbooks handed over. Deferred enhancements go to a separate backlog. "
  "The team: a hypercare lead, Level 1 triage, a functional lead, a technical lead, a reporting lead, and the client service owner, who approves changes and data fixes.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "check", "heading": "Exit criteria", "end": "The team", "items": [
       {"t": "No open P1 or P2 for ten working days", "at": "no open P1 or P2 issues"},
       {"t": "Interface errors within tolerance", "at": "interface errors within tolerance"},
       {"t": "First month-end issued and reconciled", "at": "the first month-end reports"},
       {"t": "Knowledge base and runbooks handed over", "at": "knowledge base and runbooks"}]},
     {"kind": "cards", "heading": "Team and roles", "cols": 3, "start": "The team", "items": [
       {"t": "Hypercare lead", "at": "a hypercare lead"},
       {"t": "Level 1 triage", "at": "Level 1 triage"},
       {"t": "Functional lead", "at": "a functional lead"},
       {"t": "Technical lead", "at": "a technical lead"},
       {"t": "Reporting lead", "at": "a reporting lead"},
       {"t": "Client service owner", "b": "Approves changes and fixes", "s": "blue", "at": "the client service owner"}]}]}},

 {"id": "03", "chapter": "Week by Week", "bar": "Week by week", "narration":
  "Daily health checks cover the finance and HR interface errors, scheduled jobs including PPM generation, record counts against the cutover baseline, dataset refreshes and new tickets by priority. "
  "Week one, stabilise, with about 85 tickets expected, mostly how do I. Week two, root causes and scripted corrections. Week three, a month-end rehearsal on partial data. "
  "Week four, the first month-end, with the team on hand. Week five, handover preparation and supervised tickets. Week six, exit and a short review.",
  "visual": {"kind": "flow", "heading": "Six weeks", "w": 300, "nodes": [
     {"t": "1. Stabilise", "b": "About 85 tickets", "at": "Week one, stabilise"},
     {"t": "2. Root causes", "b": "Scripted corrections", "at": "Week two"},
     {"t": "3. Rehearsal", "b": "Month-end on partial data", "at": "Week three"},
     {"t": "4. Month-end", "b": "Team on hand", "s": "blue", "at": "Week four"},
     {"t": "5. Handover prep", "b": "Supervised tickets", "at": "Week five"},
     {"t": "6. Exit", "b": "Criteria and review", "s": "green", "at": "Week six"}],
     "band": {"t": "Daily health checks", "b": "Interfaces · scheduled jobs · record counts · refreshes · new tickets", "s": "navy", "at": "Daily health checks"}}},

 {"id": "04", "chapter": "Issues and Metrics", "bar": "Issues and metrics", "narration":
  "Typical issues: a P2, where planned maintenance does not generate for one region because a migrated frequency held months where weeks were expected, fixed by a scripted correction. "
  "A P3, where engineers are missing from the resource list because old inactive flags carried over. Another P3, where a duplicated site code mapping shows tasks against the wrong site. And many P4 requests for help with new screens, captured in the knowledge base. "
  "Across the six weeks, in this synthetic example, new tickets fall from 85 to 9, open P1 or P2 issues from 3 to none, Level 1 resolution rises from 48% to 70%, and interface errors fall from 40 a day to 2.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "cards", "heading": "Typical issues", "cols": 2, "end": "Across the six weeks", "items": [
       {"t": "P2: PPM not generating", "b": "Months read as weeks", "s": "red", "at": "a P2, where planned maintenance"},
       {"t": "P3: engineers missing", "b": "Inactive flags carried over", "s": "amber", "at": "engineers are missing"},
       {"t": "P3: wrong site", "b": "Duplicated site code mapping", "s": "amber", "at": "a duplicated site code mapping"},
       {"t": "P4: how do I", "b": "Into the knowledge base", "s": "green", "at": "many P4 requests"}]},
     {"kind": "cards", "heading": "Week 1 to week 6 (synthetic)", "cols": 2, "start": "Across the six weeks", "items": [
       {"t": "85 to 9", "b": "New tickets", "s": "green", "at": "new tickets fall from 85 to 9"},
       {"t": "3 to 0", "b": "Open P1 or P2", "s": "green", "at": "from 3 to none"},
       {"t": "48% to 70%", "b": "Resolved at Level 1", "s": "blue", "at": "from 48% to 70%"},
       {"t": "40 to 2", "b": "Interface errors a day", "s": "green", "at": "from 40 a day to 2"}]}]}},

 {"id": "05", "chapter": "Handover and Teaching Points", "bar": "Handover", "narration":
  "The handover outputs: runbooks for daily checks, interface reprocessing and month-end; a knowledge base of around 40 articles; a known issues list with workarounds and owners; and a recommendations backlog. "
  "The teaching points. Agree exit criteria before go-live, not during hypercare. Keep the people who migrated the data close for the first month. Plan the first month-end as an event, with a rehearsal. And turn every repeated question into a knowledge base article from day one.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "cards", "heading": "Handover outputs", "cols": 2, "end": "The teaching points", "items": [
       {"t": "Runbooks", "b": "Checks · reprocessing · month-end", "at": "runbooks for daily checks"},
       {"t": "Knowledge base", "b": "Around 40 articles", "at": "a knowledge base of around 40"},
       {"t": "Known issues", "b": "With workarounds and owners", "at": "a known issues list"},
       {"t": "Recommendations backlog", "s": "blue", "at": "a recommendations backlog"}]},
     {"kind": "check", "heading": "Teaching points", "start": "The teaching points", "items": [
       {"t": "Exit criteria before go-live", "at": "Agree exit criteria before go-live"},
       {"t": "Keep the migration team close", "at": "Keep the people who migrated"},
       {"t": "Month-end as a rehearsed event", "at": "Plan the first month-end"},
       {"t": "Knowledge base from day one", "at": "turn every repeated question"}]}]}},

 end_sec("SUP", 5),
]
