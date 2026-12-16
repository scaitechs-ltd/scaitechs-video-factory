# Support and Hypercare, Episode 2: Hypercare After a CAFM or EAM Go-Live.
# Source of truth: scaitechs.com article "Hypercare After a CAFM or EAM Go-Live: A Practical Plan". Narration = captions.
from series_cafm_extra import ep_meta, title_sec, end_sec

EP = ep_meta("SUP", 2, "Article 'Hypercare After a CAFM or EAM Go-Live: A Practical Plan' (scaitechs.com, Insights)")
EP["summary"] = "A practical hypercare plan after a CAFM or EAM go-live: goals, set-up before cutover, week one, root causes, the first month-end, handover, pitfalls and a checklist."
EP["article_url"] = "https://www.scaitechs.com/insights-hypercare-after-go-live"
EP["tags"] = "#Hypercare #GoLive #CAFM #EAM #Maximo #MaximoApplicationSuite #MRIEvolution"
EP["sections"] = [
 title_sec("SUP", 2),

 {"id": "01", "chapter": "Go-Live Is Not the Finish Line", "bar": "Why hypercare", "narration":
  "Go-live is not the finish line. Whether you have migrated to MRI Evolution, upgraded from Maximo 7.6 to Maximo Application Suite 9.2, or moved an FM contract onto a new CAFM platform, the first weeks of live running are when hidden problems surface. "
  "Hypercare is the planned period of enhanced support that covers this window. It has three goals: protect the business, find and fix early defects fast, and hand over cleanly to steady-state support. "
  "It is not an extension of testing, and not a place to deliver deferred scope.",
  "visual": {"kind": "cards", "heading": "Three goals of hypercare", "items": [
     {"t": "Protect the business", "b": "Keep maintenance, helpdesk and finance running", "s": "blue", "at": "protect the business"},
     {"t": "Fix early defects fast", "b": "Before they spread", "s": "amber", "at": "find and fix early defects fast"},
     {"t": "Hand over cleanly", "b": "Stable system, known issues, knowledge", "s": "green", "at": "hand over cleanly"}],
     "note": "Not more testing, and not deferred scope"}},

 {"id": "02", "chapter": "Before Go-Live", "narration":
  "Start planning at least four weeks before cutover. Agree the duration and, more importantly, the exit criteria: for example, no open P1 or P2 issues, interface errors within tolerance, the first month-end closed and reconciled, and the knowledge base updated. "
  "Name the team, keeping the people who built the configuration and migrated the data. Use the same P1 to P4 definitions as steady-state support, and agree who approves production fixes. "
  "Prepare daily monitoring: interface queues, scheduled jobs, report refreshes, record counts and reconciliations with finance and HR. And brief users on how to raise an issue.",
  "visual": {"kind": "check", "heading": "Set hypercare up to succeed", "items": [
     {"t": "Duration and exit criteria agreed", "s": "blue", "at": "Agree the duration"},
     {"t": "The build team stays involved", "at": "Name the team"},
     {"t": "Same P1 to P4 definitions", "at": "Use the same P1 to P4 definitions"},
     {"t": "Daily monitoring prepared", "at": "Prepare daily monitoring"},
     {"t": "Users briefed", "at": "brief users"}]}},

 {"id": "03", "chapter": "Week One: Stabilise", "bar": "Week one", "narration":
  "The first week is about visibility and speed. A fifteen-minute daily stand-up with the team, the service owner and business leads. "
  "A morning health check before users arrive: interface queues, failed jobs, overnight loads and report refreshes. "
  "Triage everything on the day it arrives. Watch the data against cutover baselines, looking for duplicates, orphans and unexpected statuses. And send stakeholders a short note every day. "
  "Expect a spike of how do I questions. They are not defects, but capture the answers: they become the knowledge base.",
  "visual": {"kind": "cards", "heading": "Week one: stabilise", "cols": 3, "items": [
     {"t": "Daily stand-up", "b": "Fifteen minutes", "at": "A fifteen-minute daily stand-up"},
     {"t": "Morning health check", "b": "Before users arrive", "s": "blue", "at": "A morning health check"},
     {"t": "Same-day triage", "at": "Triage everything"},
     {"t": "Watch the data", "b": "Against cutover baselines", "at": "Watch the data"},
     {"t": "Daily note", "at": "a short note every day"},
     {"t": "Knowledge base", "b": "From how do I questions", "s": "green", "at": "they become the knowledge base"}]}},

 {"id": "04", "chapter": "Root Causes and the First Month-End", "bar": "Root causes and month-end", "narration":
  "In weeks two and three, move from firefighting to root causes. Group issues by cause, not symptom: ten tickets about missing work orders may share one workflow condition. "
  "Script and test data corrections, get approval, back up and reconcile. Tune performance, and review security and access. "
  "The first month-end is the real test, when contract reports, KPI dashboards, cost reports and finance interfaces all run together. "
  "Treat it as a planned event: run the reports early on partial data, check Microsoft Power BI, SSRS or BIRT datasets against the new model, reconcile totals with finance, and keep the team on hand during the close.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "cards", "heading": "Weeks two and three: root causes", "end": "The first month-end is the real test", "items": [
       {"t": "Group by cause", "b": "Not by symptom", "s": "blue", "at": "Group issues by cause"},
       {"t": "Scripted corrections", "b": "Tested · approved · backed up · reconciled", "at": "Script and test data corrections"},
       {"t": "Performance and access", "b": "Real workloads, real users", "at": "Tune performance"}]},
     {"kind": "check", "heading": "The first month-end as an event", "start": "The first month-end is the real test", "items": [
       {"t": "Reports run early on partial data", "at": "run the reports early"},
       {"t": "Datasets checked against the new model", "at": "SSRS or BIRT datasets"},
       {"t": "Totals reconciled with finance", "at": "reconcile totals with finance"},
       {"t": "Team on hand during the close", "s": "blue", "at": "keep the team on hand"}]}]}},

 {"id": "05", "chapter": "Handover and Pitfalls", "bar": "Handover and pitfalls", "narration":
  "From week four, prepare the handover. Close, accept or formally transfer every open issue. Update runbooks and diagrams to reflect what actually went live. "
  "Transfer knowledge, ideally with the steady-state team handling live tickets under supervision for a week. And hold a short review. "
  "The common pitfalls: no exit criteria; project scope creeping in; the build team leaving on go-live day; production fixes without control; nobody watching the interface error queues; and reports not tested again until a client complains at month-end.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "check", "heading": "Preparing the handover", "end": "The common pitfalls", "items": [
       {"t": "Every issue closed, accepted or transferred", "at": "Close, accept or formally transfer"},
       {"t": "Runbooks and diagrams updated", "at": "Update runbooks"},
       {"t": "Supervised live tickets", "at": "Transfer knowledge"},
       {"t": "A short review", "at": "hold a short review"}]},
     {"kind": "cards", "heading": "Common pitfalls", "cols": 3, "start": "The common pitfalls", "items": [
       {"t": "No exit criteria", "s": "red", "at": "no exit criteria"},
       {"t": "Scope creep", "s": "amber", "at": "project scope creeping in"},
       {"t": "Build team leaves", "s": "red", "at": "the build team leaving"},
       {"t": "Uncontrolled fixes", "s": "red", "at": "production fixes without control"},
       {"t": "Unwatched interfaces", "s": "amber", "at": "nobody watching the interface"},
       {"t": "Reports forgotten", "s": "amber", "at": "reports not tested again"}]}]}},

 end_sec("SUP", 2),
]
