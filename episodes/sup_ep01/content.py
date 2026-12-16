# Support and Hypercare, Episode 1: What Good Level 1 to Level 3 Support Looks Like.
# Source of truth: scaitechs.com article "What Good Level 1 to Level 3 Support Looks Like for IBM Maximo and MRI Evolution". Narration = captions.
from series_cafm_extra import ep_meta, title_sec, end_sec

EP = ep_meta("SUP", 1, "Article 'What Good Level 1 to Level 3 Support Looks Like for IBM Maximo and MRI Evolution' (scaitechs.com, Insights)")
EP["summary"] = "What good Level 1, Level 2 and Level 3 support looks like for IBM Maximo, Maximo Application Suite and MRI Evolution: triage, functional depth, root causes, priorities, handovers, safe data fixes and measures."
EP["article_url"] = "https://www.scaitechs.com/insights-good-level-1-to-3-support"
EP["tags"] = "#ApplicationSupport #Maximo #MaximoApplicationSuite #MRIEvolution #CAFM #EAM"
EP["sections"] = [
 title_sec("SUP", 1),

 {"id": "01", "chapter": "Why These Platforms Need Different Support", "bar": "Why it differs", "narration":
  "Most organisations running IBM Maximo 7.6, Maximo Application Suite 9.2 or MRI Evolution have support of some kind: a service desk, an application owner, and a supplier for the harder problems. "
  "Yet the same frustrations recur: tickets that bounce between teams, fixes that solve the symptom but not the cause, and nobody who understands how data, workflows and interfaces fit together. "
  "These platforms sit at the centre of a web of processes, so a fault a user sees is often several steps from its cause. A wrong completion rate might be the report, or a workflow that stopped closing jobs, an interface that rejected a batch overnight, or a load that created duplicate locations.",
  "visual": {"kind": "flow", "heading": "A symptom is often far from its cause", "nodes": [
     {"t": "The symptom", "b": "A report shows the wrong completion rate", "s": "red", "at": "A wrong completion rate"},
     {"t": "Workflow?", "b": "Jobs stopped closing", "at": "a workflow that stopped closing jobs"},
     {"t": "Interface?", "b": "A batch rejected overnight", "at": "an interface that rejected a batch"},
     {"t": "Data load?", "b": "Duplicate locations", "s": "amber", "at": "a load that created duplicate locations"}]}},

 {"id": "02", "chapter": "Level 1: Triage That Saves Time", "bar": "Level 1", "narration":
  "Level 1 is where the quality of the whole service is decided. A good Level 1 does four things. "
  "It captures impact, not just description. Reports are wrong is a description. The monthly contract report for two regions shows zero completed jobs since Tuesday, and it is due to the client on Friday, is an impact statement. "
  "It collects evidence the first time: record identifiers, screenshots, the exact error, the time, and what changed recently. "
  "It resolves what it can, using a maintained knowledge base. If the same question reaches Level 3 twice, the knowledge base has a gap. "
  "And it routes with a reproducible description, like a short case file, not a forwarded email chain.",
  "visual": {"kind": "cards", "heading": "Level 1: four habits", "cols": 2, "items": [
     {"t": "Impact, not description", "b": "Who, what, since when, due when", "s": "blue", "at": "captures impact"},
     {"t": "Evidence the first time", "b": "Identifiers · screenshots · error · what changed", "at": "collects evidence the first time"},
     {"t": "Resolve what it can", "b": "A maintained knowledge base", "at": "resolves what it can"},
     {"t": "Route like a case file", "b": "Reproducible, not an email chain", "s": "green", "at": "routes with a reproducible description"}]}},

 {"id": "03", "chapter": "Level 2: Functional Depth", "bar": "Level 2", "narration":
  "Level 2 is where people who understand the application's behaviour take over. In Maximo: workflow, escalations, security groups, cron tasks and preventive maintenance generation. In MRI Evolution: helpdesk and task flows, contract and site structures, and scheduling. "
  "Good Level 2 has three habits. Reproduce before you change: a change made in production to see if it helps is how one ticket becomes three. "
  "Fix through supported functions first, with a full audit trail; direct database updates are the exception, approved and scripted. "
  "And know when to escalate: holding a ticket at Level 2 too long is one of the most common and expensive mistakes.",
  "visual": {"kind": "cards", "heading": "Level 2: three habits", "items": [
     {"t": "Reproduce before you change", "b": "Not experiments in production", "s": "blue", "at": "Reproduce before you change"},
     {"t": "Supported functions first", "b": "Database updates approved and scripted", "at": "Fix through supported functions first"},
     {"t": "Know when to escalate", "b": "Do not hold tickets too long", "s": "amber", "at": "know when to escalate"}]}},

 {"id": "04", "chapter": "Level 3: Root Causes", "bar": "Level 3", "narration":
  "Level 3 is where root causes are found, usually in three areas. Integration: queues, publish channels, enterprise services, REST and file exchanges, and how to reprocess safely without double-posting to finance or sending the same job twice. "
  "Database: SQL Server, Oracle or DB2, tracing a corrupted record back to the process that created it, measuring the spread, and writing a controlled correction with a before and after reconciliation. "
  "Reporting: Microsoft Power BI, SSRS and BIRT, where a fault might be a query, a relationship, a parameter, a refresh or an upstream data problem. "
  "Good Level 3 always ends with two outputs: the fix, and a short root cause explanation with a recommendation. That second output turns support from a cost into an improvement programme.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "cards", "heading": "Level 3: three areas", "end": "Good Level 3 always ends", "items": [
       {"t": "Integration", "b": "Queues · channels · REST · files · safe reprocessing", "s": "blue", "at": "Integration: queues"},
       {"t": "Database", "b": "Trace, measure, correct, reconcile", "s": "blue", "at": "Database: SQL Server"},
       {"t": "Reporting", "b": "Power BI · SSRS · BIRT", "s": "blue", "at": "Reporting: Microsoft Power BI"}]},
     {"kind": "cards", "heading": "Two outputs, every time", "start": "Good Level 3 always ends", "items": [
       {"t": "The fix", "s": "green", "at": "the fix, and"},
       {"t": "Root cause and recommendation", "b": "Support becomes improvement", "s": "navy", "at": "a short root cause explanation"}]}]}},

 {"id": "05", "chapter": "Priorities and Handovers", "bar": "Priorities and handovers", "narration":
  "Priorities should be tied to business impact, with agreed examples. P1 critical: production down or a core process stopped, such as no work reaching field engineers. "
  "P2 high: a major function degraded, such as a month-end report failing on its due date. P3 medium: limited impact, with a workaround. P4 low: cosmetic faults, questions and enhancements. "
  "The weakest point in most support models is the handover. Fix it with one ticket reference for the life of the issue, a short structured summary at each handover, and ownership that stays visible to the user.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "cards", "heading": "Priorities tied to impact", "cols": 4, "end": "The weakest point", "items": [
       {"t": "P1 Critical", "b": "Core process stopped", "s": "red", "at": "P1 critical"},
       {"t": "P2 High", "b": "Major function degraded", "s": "amber", "at": "P2 high"},
       {"t": "P3 Medium", "b": "Workaround exists", "at": "P3 medium"},
       {"t": "P4 Low", "b": "Cosmetic · questions", "s": "green", "at": "P4 low"}]},
     {"kind": "check", "heading": "Clean handovers", "start": "The weakest point", "items": [
       {"t": "One ticket reference for life", "at": "one ticket reference"},
       {"t": "Structured summary at each handover", "at": "a short structured summary"},
       {"t": "Visible ownership", "at": "ownership that stays visible"}]}]}},

 {"id": "06", "chapter": "Data Fixes and Measures", "bar": "Fixes and measures", "narration":
  "Production changes to data or configuration need consistent control: a written description, a tested script, approval from the service owner, a backup or rollback position, and a reconciliation afterwards. "
  "Measure more than ticket counts: repeat incidents on the same root cause, tickets resolved at the first level able to resolve them, escalations without enough evidence, and root cause actions completed. "
  "A falling number of repeat incidents is the clearest sign that support is working. Every fix should leave the system, and the data, in better shape than before.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "flow", "heading": "A controlled data fix", "end": "Measure more than ticket counts", "nodes": [
       {"t": "Describe", "at": "a written description"}, {"t": "Script and test", "at": "a tested script"},
       {"t": "Approve", "at": "approval from the service owner"}, {"t": "Back up", "at": "a backup or rollback"},
       {"t": "Reconcile", "s": "green", "at": "a reconciliation afterwards"}]},
     {"kind": "cards", "heading": "Measures that matter", "cols": 2, "start": "Measure more than ticket counts", "items": [
       {"t": "Repeat incidents", "b": "The clearest sign", "s": "blue", "at": "repeat incidents"},
       {"t": "Resolved at the right level", "at": "resolved at the first level"},
       {"t": "Escalations without evidence", "s": "amber", "at": "escalations without enough evidence"},
       {"t": "Root cause actions done", "s": "green", "at": "root cause actions completed"}]}]}},

 end_sec("SUP", 1),
]
