# Building Safety and Asset Data, Episode 3: Task Standards, Audit Trails and Maintenance Evidence in CAFM.
# Source of truth: scaitechs.com article of the same title (Insights, v58.10). Narration = captions.
from series_cafm_extra import ep_meta, title_sec, end_sec

EP = ep_meta("BSAD", 3, "Article 'Task Standards, Audit Trails and Maintenance Evidence in CAFM' (scaitechs.com, Insights)")
EP["summary"] = "Three ingredients that turn maintenance activity into evidence: a consistent task standard with criticality codes, a minimum evidence set on every work order, and an audit trail you can trust."
EP["article_url"] = "https://www.scaitechs.com/insights-task-standards-audit-trails"
EP["tags"] = "#CAFM #MaintenanceEvidence #SFG20 #AuditTrail #FacilitiesManagement #Maximo #MRIEvolution"
EP["sections"] = [
 title_sec("BSAD", 3),

 {"id": "01", "chapter": "From We Did It to We Can Show It", "bar": "Doing versus showing", "narration":
  "Most FM teams do the work. Fire alarms get tested, emergency lighting gets checked, lifts get serviced. "
  "The difficulty comes later, when a regulator, an insurer, an auditor, a resident or a new contractor asks for proof. "
  "Then the question is not whether the work was done, but whether the record shows it clearly enough to be trusted. "
  "Three ingredients turn activity into evidence: a consistent task standard, a disciplined work order record, and an audit trail that shows the record has not been quietly changed.",
  "visual": {"kind": "flow", "heading": "Three ingredients of evidence", "nodes": [
     {"t": "1. Task standard", "b": "The same instructions, everywhere", "at": "a consistent task standard"},
     {"t": "2. Work order record", "b": "A minimum evidence set", "at": "a disciplined work order record"},
     {"t": "3. Audit trail", "b": "No quiet changes", "s": "blue", "at": "an audit trail"}]}},

 {"id": "02", "chapter": "A Consistent Task Standard", "bar": "Task standard", "narration":
  "If every site writes its own instructions, you end up with dozens of versions of test the fire alarm, each with different frequencies and detail. "
  "Many UK organisations use SFG20. According to its publisher, it was created by the Building Engineering Services Association, includes more than 1,500 schedules, and is updated to reflect changes in legislation. "
  "The UK government's Facilities Management Standard 002, Asset Data, uses SFG20 criticality codes: red for statutory or legal requirements, pink for mandatory and business critical, amber for optimal and function critical, and green for discretionary. "
  "Even if that standard does not bind you, a criticality code on every planned task lets you report statutory work separately, and show it was prioritised when resources were tight.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "cards", "heading": "Why a standard helps", "end": "The UK government", "items": [
       {"t": "Local versions drift", "b": "Different frequencies and detail", "s": "amber", "at": "dozens of versions"},
       {"t": "SFG20", "b": "More than 1,500 schedules · updated for legislation", "s": "blue", "at": "Many UK organisations use SFG20"}]},
     {"kind": "cards", "heading": "Criticality codes", "cols": 4, "start": "The UK government", "items": [
       {"t": "Red", "b": "Statutory or legal requirement", "s": "red", "at": "red for statutory"},
       {"t": "Pink", "b": "Mandatory, business critical", "s": "red", "at": "pink for mandatory"},
       {"t": "Amber", "b": "Optimal, function critical", "s": "amber", "at": "amber for optimal"},
       {"t": "Green", "b": "Discretionary", "s": "green", "at": "green for discretionary"}]}]}},

 {"id": "03", "chapter": "What to Hold in the CAFM System", "bar": "What to hold", "narration":
  "In IBM Maximo 7.6 and Maximo Application Suite 9.2, task standards usually live in job plans, with frequencies on preventive maintenance records and, for multi-asset rounds, routes. "
  "In MRI Evolution, the equivalent is the planned maintenance schedule and its task definitions. "
  "Either way, each planned task should carry a reference to the standard it follows, with its version; a criticality code; the frequency and the tolerance for on time; the competency or trade; "
  "and the readings or results to capture, as structured fields rather than free text. "
  "That last point is most often missed. A job plan that says record the pressure is not the same as one that requires a numeric reading before the job can close.",
  "visual": {"kind": "window", "title": "Planned task record (mock-up)", "rows": [
     {"t": "Standard reference and version", "b": "The schedule it follows, and its revision", "at": "a reference to the standard it follows"},
     {"t": "Criticality code", "b": "Red · pink · amber · green", "at": "a criticality code"},
     {"t": "Frequency and tolerance", "b": "When it counts as on time", "at": "the frequency and the tolerance"},
     {"t": "Competency or trade", "b": "Who is allowed to do it", "at": "the competency or trade"},
     {"t": "Required readings", "b": "Structured fields, not free text", "s": "blue", "at": "the readings or results to capture"}],
     "side": [{"t": "Where it lives", "b": "Maximo: job plans, PM records, routes · MRI Evolution: PPM schedules and task definitions", "s": "navy", "at": "task standards usually live in job plans"}],
     "note": "Mock-up, synthetic"}},

 {"id": "04", "chapter": "The Minimum Evidence Set", "bar": "Minimum evidence set", "narration":
  "For statutory and safety-critical work orders, we use a simple minimum evidence set. "
  "A unique asset reference, and the location to floor or space level. The due date and completed date, to prove timeliness. "
  "The operative and contractor. A result, such as pass, fail or partial, with the readings that support it. "
  "A failure or remedy code for trend analysis. Linked follow-up work, and the attached certificate or report. "
  "None of this needs bespoke development. Maximo and MRI Evolution provide these fields and attachments as standard. What is usually missing is the rule that makes them mandatory for the right kinds of work.",
  "visual": {"kind": "check", "heading": "The minimum evidence set", "items": [
     {"t": "Unique asset reference", "at": "A unique asset reference"},
     {"t": "Location to floor or space", "at": "the location to floor or space level"},
     {"t": "Due date and completed date", "at": "The due date and completed date"},
     {"t": "Operative and contractor", "at": "The operative and contractor"},
     {"t": "Result and readings", "at": "A result, such as pass"},
     {"t": "Failure or remedy code", "at": "A failure or remedy code"},
     {"t": "Linked follow-up and certificate", "at": "Linked follow-up work"},
     {"t": "Rules that make them mandatory", "s": "blue", "at": "the rule that makes them mandatory"}]}},

 {"id": "05", "chapter": "Closing the Loop on Defects", "bar": "Closing the loop", "narration":
  "The weakest point in most maintenance histories is the link between a failed inspection and the repair. "
  "The inspection closes with a note, someone raises a reactive job, and the two records never meet. Six months later nobody can show the defect was fixed. "
  "Every remedial job raised from an inspection should be created from, or linked to, the inspection record. In Maximo, follow-up work orders and related records do this as standard; in MRI Evolution, linked or follow-on jobs serve the same purpose. "
  "Reporting should then flag failed inspections with no linked remedial job, and remedial jobs still open past their target date.",
  "visual": {"kind": "flow", "heading": "Closing the loop", "nodes": [
     {"t": "Inspection fails", "b": "Result recorded", "s": "red", "at": "a failed inspection"},
     {"t": "Remedial job", "b": "Created from, or linked to, the inspection", "s": "blue", "at": "Every remedial job raised"},
     {"t": "Exception report", "b": "Unlinked failures · overdue remedials", "s": "amber", "at": "Reporting should then flag"}]}},

 {"id": "06", "chapter": "An Audit Trail You Can Trust", "bar": "Audit trail", "narration":
  "The golden thread principles include accurate and trusted, with change control, and accountable, with changes recorded by when and by whom. "
  "Turning on audit for every field produces noise and cost, so focus on the fields that change the meaning of the evidence: "
  "asset status, location and criticality; work order status, completion date and actual finish; results, readings and failure codes; planned maintenance frequency and next due date; and links to the task standard. "
  "Audit history is fragile at three moments: purges, upgrades and migrations. Agree beforehand how history will be kept and read. "
  "An archive only a database administrator can read is better than nothing, but a reporting view a compliance manager can query in Microsoft Power BI is far better.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "cards", "heading": "What to audit", "cols": 3, "end": "Audit history is fragile", "items": [
       {"t": "Assets", "b": "Status · location · criticality", "at": "asset status, location and criticality"},
       {"t": "Work orders", "b": "Status · completion · actual finish", "at": "work order status, completion date"},
       {"t": "Results", "b": "Readings and failure codes", "at": "results, readings and failure codes"},
       {"t": "Planned maintenance", "b": "Frequency · next due date", "at": "planned maintenance frequency"},
       {"t": "Standard links", "b": "Which standard applies", "at": "links to the task standard"}]},
     {"kind": "cards", "heading": "Three fragile moments", "start": "Audit history is fragile", "items": [
       {"t": "Purges", "b": "Retention settings", "s": "amber", "at": "purges, upgrades and migrations"},
       {"t": "Upgrades and migrations", "b": "Agree how history is kept and read", "s": "amber", "at": "Agree beforehand"},
       {"t": "Readable history", "b": "A reporting view in Microsoft Power BI", "s": "green", "at": "a reporting view a compliance manager"}]}]}},

 {"id": "07", "chapter": "Reporting and Pitfalls", "bar": "Reporting and pitfalls", "narration":
  "With standards, rules and audit in place, a small set of measures covers most needs: statutory red tasks due versus completed on time; failed inspections with and without linked remedial work; "
  "open remedial work past target; work orders closed without required readings or attachments; and changes to completion dates or results after closure. "
  "Watch for the common pitfalls. Copying a standard once and never updating it. Making fields mandatory without training, so operatives enter placeholder values. "
  "Relying on free text. Auditing the wrong things. And losing history in an upgrade.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "check", "heading": "Five measures", "end": "Watch for the common pitfalls", "items": [
       {"t": "Statutory tasks on time", "at": "statutory red tasks due"},
       {"t": "Failed inspections, linked or not", "at": "failed inspections with and without"},
       {"t": "Remedials past target", "at": "open remedial work past target"},
       {"t": "Closed without evidence", "at": "closed without required readings"},
       {"t": "Changes after closure", "at": "changes to completion dates"}]},
     {"kind": "cards", "heading": "Common pitfalls", "cols": 3, "start": "Watch for the common pitfalls", "items": [
       {"t": "Standard never updated", "s": "amber", "at": "Copying a standard once"},
       {"t": "Mandatory without training", "b": "Placeholder values", "s": "red", "at": "Making fields mandatory without training"},
       {"t": "Free text", "s": "amber", "at": "Relying on free text"},
       {"t": "Auditing the wrong things", "s": "amber", "at": "Auditing the wrong things"},
       {"t": "History lost in an upgrade", "s": "red", "at": "losing history in an upgrade"}]}]}},

 end_sec("BSAD", 3),
]
