# Building Safety and Asset Data, Episode 3: Task Standards, Audit Trails and Maintenance Evidence in CAFM (version 2.0).
# Source: BSAD Episode 3 article v2.0 and long-video script v2.0 (scaitechs.com, Insights). Narration = captions.
# Presenter-free narration; challenger questions are spoken by the narrator and shown as a card. Synthetic examples only.
from series_cafm_extra import ep_meta, title_sec, end_sec


def C(heading, items, **k):
    v = {"kind": "cards", "heading": heading, "items": []}
    for it in items:
        d = dict(zip(("t", "b", "at", "s"), it))
        v["items"].append({key: val for key, val in d.items() if val})
    v.update(k)
    return v


def Q(text, anchor="A question we often hear", answer=None, answer_at=None):
    items = [(text, "", anchor, "amber")]
    if answer:
        items.append((answer[0], answer[1], answer_at, "green"))
    return C("A Question We Often Hear", items, cols=1, start=anchor)


EP = ep_meta("BSAD", 3, "", version="2.0", narration="2.0")
EP.update({"name": "BSAD_Ep03_v2.0", "narration": "BSAD_Ep03_Narration_v2.0", "version": "2.0", "date": "20 December 2026",
           "source": "BSAD Episode 3 article v2.0 'Task Standards, Audit Trails and Maintenance Evidence in CAFM' and long-video script v2.0 (scaitechs.com, Insights)"})
EP["summary"] = ("Three ingredients that turn maintenance activity into evidence: a versioned task standard with criticality codes, a minimum evidence set on "
                 "every statutory work order, and an audit trail you can trust. With an emergency lighting worked example, versioning, contract clauses and three invented scenarios.")
EP["article_url"] = "https://www.scaitechs.com/insights-task-standards-audit-trails"
EP["tags"] = "#CAFM #MaintenanceEvidence #SFG20 #AuditTrail #FacilitiesManagement #Maximo #MRIEvolution"

EP["sections"] = [
 title_sec("BSAD", 3),

 {"id": "01", "chapter": "We Did It, but Can We Show It?", "bar": "Can we show it?", "narration":
  "Most facilities teams do the work. Alarms get tested, lights get checked, lifts get serviced. "
  "The trouble starts when someone asks for proof, and the record says only done. "
  "Three ingredients turn maintenance activity into evidence. A consistent task standard, so the same asset is maintained the same way everywhere. "
  "A disciplined work order record, so every job captures the same minimum evidence. And an audit trail, so you can show nobody quietly changed it. "
  "A question we often hear: we've got thousands of jobs a month. Isn't this a lot of admin? "
  "Less than you'd think. Most of it is configuration you do once, aimed only at statutory and safety-critical work.",
  "visual": {"kind": "multi", "scenes": [
     C("Three Ingredients of Evidence", [
       ("Task standard", "The same asset, maintained the same way", "A consistent task standard", "blue"),
       ("Work order record", "The same minimum evidence on every job", "A disciplined work order record", "navy"),
       ("Audit trail", "Nobody quietly changed it", "an audit trail", "green")],
       end="A question we often hear"),
     Q("We've got thousands of jobs a month. Isn't this a lot of admin?",
       answer=("Configuration you do once", "Aimed only at statutory and safety-critical work"), answer_at="configuration you do once")]}},

 {"id": "02", "chapter": "Ingredient One: a Task Standard", "bar": "Task standard", "narration":
  "If every site writes its own instructions, you end up with dozens of versions of test the fire alarm, with different frequencies and different detail. "
  "You can't show consistency, and you can't compare contractors. "
  "Many UK organisations use SFG20. Its publisher says it was created by the Building Engineering Services Association, and holds more than fifteen hundred maintenance schedules, "
  "updated as legislation and standards change. Others use their own engineering standards. The data principles are the same. "
  "The government's Facilities Management Standard 002 uses SFG20 criticality codes. Red: statutory. Pink: mandatory, business critical. "
  "Amber: optimal, function critical. Green: discretionary. "
  "Even if that standard doesn't bind you, a criticality code on every planned task lets you report statutory work on its own. "
  "Here's a dry riser job plan, twice. The weak one says test riser and record results. "
  "The strong one names the standard and its version, is coded red, sets a frequency with a tolerance, names the competency, "
  "and requires a pass or fail per landing valve, a pressure reading and a certificate number before the job can close. "
  "A question we often hear: where does all that live? "
  "In Maximo 7.6.1.2 and Maximo Application Suite 9.2: job plans for the tasks, preventive maintenance records for frequency and tolerance, "
  "routes for multi-asset rounds, and meters for readings. In MRI Evolution: the planned maintenance schedule and its task definitions.",
  "visual": {"kind": "multi", "scenes": [
     C("One Standard, Not Dozens", [
       ("Dozens of 'test the fire alarm'", "Different frequencies, different detail", "dozens of versions", "red"),
       ("SFG20", "Over 1,500 maintenance schedules, updated as rules change", "Many UK organisations use SFG20", "blue"),
       ("Your own engineering standards", "The same data principles", "Others use their own engineering standards", "navy")],
       end="The government's Facilities Management Standard"),
     C("Criticality Codes", [
       ("Red", "Statutory", "Red: statutory", "red"),
       ("Pink", "Mandatory, business critical", "Pink: mandatory", "navy"),
       ("Amber", "Optimal, function critical", "Amber: optimal", "amber"),
       ("Green", "Discretionary", "Green: discretionary", "green")],
       cols=4, start="The government's Facilities Management Standard", end="Here's a dry riser job plan",
       note="As used in Facilities Management Standard 002"),
     {"kind": "code2", "heading": "Dry Riser Job Plan, Twice", "start": "Here's a dry riser job plan", "end": "A question we often hear",
      "note": "Invented job plans for illustration",
      "left": {"title": "Weak job plan", "rows": [
        {"t": "'Test riser and record results'", "b": "No standard · no code · no required evidence", "s": "amber", "at": "The weak one says"}]},
      "right": {"title": "Strong job plan", "rows": [
        {"t": "Standard and version · coded red", "s": "green", "at": "names the standard and its version"},
        {"t": "Frequency with a tolerance", "b": "Named competency", "s": "green", "at": "sets a frequency with a tolerance"},
        {"t": "Pass or fail per landing valve", "b": "Pressure reading · certificate number before closure", "s": "green", "at": "pass or fail per landing valve"}]}},
     {"kind": "code2", "heading": "Where It Lives", "start": "A question we often hear",
      "left": {"title": "Maximo 7.6.1.2 and Maximo Application Suite 9.2", "rows": [
        {"t": "Job plans", "b": "The tasks", "s": "blue", "at": "job plans for the tasks"},
        {"t": "PM records", "b": "Frequency and tolerance", "s": "blue", "at": "preventive maintenance records for frequency"},
        {"t": "Routes and meters", "b": "Multi-asset rounds · readings", "s": "blue", "at": "routes for multi-asset rounds"}]},
      "right": {"title": "MRI Evolution", "rows": [
        {"t": "Where does all that live?", "s": "amber", "at": "where does all that live"},
        {"t": "PPM schedule", "b": "With its task definitions", "s": "green", "at": "the planned maintenance schedule and its task definitions"}]}}]}},

 {"id": "03", "chapter": "Ingredient Two: the Work Order Record", "bar": "Work order record", "narration":
  "For statutory work, we use a minimum evidence set. A unique asset. Location to floor or space. Due date and completed date. Operative and contractor. "
  "A result: pass, fail, partial, or not accessible. Readings. A failure or remedy code. Linked follow-up work. And the certificate. "
  "None of this needs development. The fields exist as standard. What's missing is the rule that makes them mandatory, for the right work. "
  "And note that not accessible is a result too. Record it as a structured outcome, with a reason, and raise the follow-up to gain access. "
  "Written as free text, it simply disappears, and the asset silently goes untested for another cycle. "
  "Make fields mandatory at closure for statutory work types only. Make them mandatory for everything, and you'll get placeholder values everywhere, "
  "which damages exactly the data you need. Apply the same rule on mobile and in the office. And where you validate ranges, allow an override with a reason, and audit it. "
  "Then close the loop on defects. The weakest point in most histories is between a failed inspection and its repair. "
  "Create the repair as a follow-up from the inspection, so it inherits the asset and location. Record the remedy, then the retest. "
  "Now a simple report shows failed inspections without a linked repair, and you want that number at zero. "
  "A question we often hear: our operatives already complain about mandatory fields. "
  "Keep the set small, pre-fill what the system knows, use pick lists, and show them the report their data feeds. "
  "Resistance usually fades when the fields are few and obviously useful.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "check", "heading": "Minimum Evidence Set for Statutory Work", "end": "None of this needs development", "items": [
       {"t": "Unique asset", "at": "A unique asset"},
       {"t": "Location to floor or space", "at": "Location to floor or space"},
       {"t": "Due date and completed date", "at": "Due date and completed date"},
       {"t": "Operative and contractor", "at": "Operative and contractor"},
       {"t": "Result: pass · fail · partial · not accessible", "at": "A result: pass"},
       {"t": "Readings", "at": "Readings."},
       {"t": "Failure or remedy code", "at": "A failure or remedy code"},
       {"t": "Linked follow-up work", "at": "Linked follow-up work"},
       {"t": "The certificate", "at": "And the certificate"}]},
     C("Mandatory, Sparingly", [
       ("Standard fields, no development", "What's missing is the rule", "None of this needs development", "blue"),
       ("'Not accessible' is a result", "Structured, with a reason and a follow-up", "not accessible is a result too", "amber"),
       ("Statutory work types only", "Everything mandatory means placeholders everywhere", "statutory work types only", "green"),
       ("Same rule on mobile and in the office", "Range overrides with a reason, audited", "Apply the same rule on mobile", "navy")],
       cols=2, start="None of this needs development", end="Then close the loop on defects"),
     {"kind": "flow", "heading": "Close the Loop on Defects", "start": "Then close the loop on defects", "end": "A question we often hear", "nodes": [
       {"t": "Inspection fails", "b": "The weakest point in most histories", "s": "red", "at": "between a failed inspection and its repair"},
       {"t": "Follow-up repair", "b": "Inherits asset and location", "s": "blue", "at": "Create the repair as a follow-up"},
       {"t": "Remedy, then retest", "s": "navy", "at": "Record the remedy, then the retest"},
       {"t": "Fails without a repair: 0", "b": "A simple report", "s": "green", "at": "you want that number at zero"}]},
     Q("Our operatives already complain about mandatory fields.",
       answer=("Keep the set small", "Pre-fill · pick lists · show the report their data feeds"), answer_at="Keep the set small")]}},

 {"id": "04", "chapter": "Ingredient Three: the Audit Trail", "bar": "Audit trail", "narration":
  "The golden thread principles include being accurate and trusted, with change control, and accountable: changes recorded with when, and by whom. "
  "Even outside the legal duty, that's what makes a record credible to an auditor. "
  "Don't audit everything. Audit the fields that change the meaning of the evidence: asset status, location and criticality; "
  "work order status, finish dates and results; preventive maintenance frequency and next due date; and the standard reference on the job plan. "
  "In Maximo, eAudit records changes to selected fields with user and timestamp, and status history is kept as standard. "
  "Enabling it is a configuration step that usually needs a database configuration change, so plan it. "
  "In MRI Evolution, check what your configuration records, and how long it's kept. "
  "History is most fragile at three moments: purges, upgrades and migrations. "
  "Agree before each one how history will be kept, and who will be able to read it afterwards.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "window", "title": "Fields that change the meaning of the evidence", "end": "In Maximo, eAudit", "rows": [
       {"t": "Asset", "b": "Status · location · criticality", "s": "blue", "at": "asset status, location and criticality"},
       {"t": "Work order", "b": "Status · finish dates · results", "s": "blue", "at": "work order status, finish dates and results"},
       {"t": "PM record", "b": "Frequency · next due date", "s": "blue", "at": "preventive maintenance frequency"},
       {"t": "Job plan", "b": "Standard reference", "s": "blue", "at": "the standard reference on the job plan"}],
      "side": [{"t": "Accurate and trusted", "b": "With change control", "at": "accurate and trusted"},
               {"t": "Accountable", "b": "When, and by whom", "s": "green", "at": "and accountable"}]},
     {"kind": "code2", "heading": "Switching It On", "start": "In Maximo, eAudit", "end": "History is most fragile",
      "left": {"title": "IBM Maximo", "rows": [
        {"t": "eAudit on selected fields", "b": "User and timestamp", "s": "blue", "at": "eAudit records changes to selected fields"},
        {"t": "Status history as standard", "s": "green", "at": "status history is kept as standard"},
        {"t": "Plan the database configuration change", "s": "amber", "at": "database configuration change"}]},
      "right": {"title": "MRI Evolution", "rows": [
        {"t": "Check what your configuration records", "b": "And how long it's kept", "s": "amber", "at": "check what your configuration records"}]}},
     C("When History Is Most Fragile", [
       ("Purges", "", "purges, upgrades and migrations", "red"),
       ("Upgrades", "", "purges, upgrades and migrations", "red"),
       ("Migrations", "", "purges, upgrades and migrations", "red"),
       ("Agree it before each one", "How history is kept, and who can read it", "Agree before each one", "green")],
       cols=2, start="History is most fragile")]}},

 {"id": "05", "chapter": "Worked Example: Emergency Lighting", "bar": "Emergency lighting", "narration":
  "An invented example. A regional college, eight buildings, twelve hundred and forty emergency luminaires, a monthly functional test and an annual duration test. "
  "Confirm the frequencies against the current British Standard and your fire risk assessment. "
  "Each luminaire becomes an asset with its location and rated duration. Two job plans, not twenty, each with a standard reference, a version, and criticality red. "
  "Preventive maintenance records by building and floor, using routes, so one work order covers a floor. "
  "Every luminaire on the route needs a result, and the annual test records the minutes achieved. The route can't complete until every line has a result. "
  "Any fail creates a follow-up for that luminaire. Audit status, finish and results. "
  "Before the change, the team could report only tests completed: yes. "
  "After one quarter, 99.2% on time, thirty-one fails, every one with a linked repair, and no edits after closure. "
  "A question we often hear: why routes, not one work order per luminaire? "
  "One per luminaire per month is unmanageable. One per building hides which light failed. Routes with line-level results give you both.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "flow", "heading": "Invented College: 8 Buildings, 1,240 Luminaires", "end": "Before the change", "w": 300, "nodes": [
       {"t": "1. Each luminaire an asset", "b": "Location and rated duration", "at": "Each luminaire becomes an asset"},
       {"t": "2. Two job plans", "b": "Standard · version · red", "at": "Two job plans, not twenty"},
       {"t": "3. Routes per floor", "b": "One work order per floor", "at": "using routes"},
       {"t": "4. A result per line", "b": "Minutes achieved on the annual test", "at": "Every luminaire on the route needs a result"},
       {"t": "5. Fail = follow-up", "b": "For that luminaire", "s": "amber", "at": "Any fail creates a follow-up"},
       {"t": "6. Audit", "b": "Status · finish · results", "s": "green", "at": "Audit status, finish and results"}]},
     {"kind": "code2", "heading": "Before and After One Quarter", "start": "Before the change", "end": "A question we often hear", "note": "Invented figures",
      "left": {"title": "Before", "rows": [
        {"t": "'Tests completed: yes'", "b": "Nothing more to report", "s": "amber", "at": "tests completed: yes"}]},
      "right": {"title": "After one quarter", "rows": [
        {"t": "99.2% on time", "s": "green", "at": "After one quarter"},
        {"t": "31 fails, every one with a linked repair", "s": "green", "at": "thirty-one fails"},
        {"t": "No edits after closure", "s": "green", "at": "no edits after closure"}]}},
     Q("Why routes, not one work order per luminaire?",
       answer=("Routes with line-level results", "Manageable, and you still see which light failed"), answer_at="Routes with line-level results")]}},

 {"id": "06", "chapter": "When the Standard Changes", "bar": "Versions", "narration":
  "Standards get revised. The mistake is editing the job plan in place. History then looks as if the new version always applied. "
  "Instead, create a new revision, point the preventive maintenance records at it from an effective date, and let earlier work orders keep the version they were generated from. "
  "Then the auditor's question, which version applied to this door last March, has a one-line answer, not a guess. "
  "A question we often hear: who should be watching for new versions? "
  "A named owner, usually the compliance or building safety lead, reviewing updates on a fixed cycle and logging each decision. "
  "The CAFM administrator configures the change; they shouldn't be the one deciding it. "
  "And roll it out like any other change. Brief the contractors, update the mobile checklists, and sample the first jobs under the new version, "
  "so you catch the doors that missed the new check before an auditor does.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "code2", "heading": "Which Version Applied Last March?", "end": "A question we often hear",
      "left": {"title": "Edited in place", "rows": [
        {"t": "Job plan overwritten", "b": "History looks as if the new version always applied", "s": "red", "at": "editing the job plan in place"},
        {"t": "The answer is a guess", "s": "red", "at": "not a guess"}]},
      "right": {"title": "Versioned", "rows": [
        {"t": "New revision", "b": "PM records point to it from an effective date", "s": "green", "at": "create a new revision"},
        {"t": "Earlier work orders keep their version", "s": "green", "at": "let earlier work orders keep the version"},
        {"t": "A one-line answer", "s": "green", "at": "has a one-line answer"}]}},
     Q("Who should be watching for new versions?",
       answer=("A named owner", "Compliance or building safety lead · fixed cycle · decisions logged"), answer_at="A named owner"),
     C("Roll It Out", [
       ("Brief the contractors", "", "Brief the contractors", "blue"),
       ("Update the mobile checklists", "", "update the mobile checklists", "blue"),
       ("Sample the first jobs", "Before an auditor does", "sample the first jobs", "green")],
       start="And roll it out")]}},

 {"id": "07", "chapter": "Contractors and Three Scenarios", "bar": "Contractors", "narration":
  "Most statutory work is done by contractors. Four clauses do most of the work: results entered against your work orders, in your fields; "
  "your asset and location numbers; your references on every certificate; and history handed back as structured data at exit, tested months before. "
  "Three invented examples. A retail chain had twenty-three versions of its fire alarm job plan; a single controlled library made regions comparable. "
  "A water utility found forty percent of free-text pressure readings unusable; meters, required readings and range checks fixed it. "
  "And a research campus lost three years of lift and pressure system history when its FM provider changed, because the exit data was only PDFs. "
  "Its next contract requires structured history, tested in advance. "
  "One pattern links all three. The fix was never a new product. It was a rule, written into the data or the contract, that made good evidence the easiest path.",
  "visual": {"kind": "multi", "scenes": [
     C("Four Contract Clauses", [
       ("Results in our system", "Against our work orders, in our fields", "results entered against your work orders", "blue"),
       ("Our identifiers", "Asset and location numbers", "your asset and location numbers", "blue"),
       ("Certificate metadata", "Our references on every certificate", "your references on every certificate", "blue"),
       ("Tested exit data", "Structured history, tested months before", "history handed back as structured data", "green")],
       cols=2, end="Three invented examples"),
     C("Three Invented Examples", [
       ("A retail chain", "23 fire alarm job plans become one controlled library", "A retail chain", "blue"),
       ("A water utility", "40% unusable readings: meters and range checks", "A water utility", "amber"),
       ("A research campus", "Three years of history lost as PDFs", "a research campus", "red")],
       start="Three invented examples", end="One pattern links all three"),
     C("The Pattern", [
       ("Never a new product", "", "The fix was never a new product", "navy"),
       ("A rule in the data or the contract", "Good evidence becomes the easiest path", "It was a rule", "green")],
       cols=1, start="One pattern links all three")]}},

 {"id": "08", "chapter": "Bringing It Together", "bar": "Takeaways", "narration":
  "So: one standard, with versions and criticality codes. A small, mandatory evidence set for statutory work. Repairs created from findings. "
  "Audit on the fields that matter. And contracts that keep the evidence in your system. "
  "The voice in this video is AI-generated, and every example is invented.",
  "visual": {"kind": "check", "heading": "Takeaways", "items": [
     {"t": "Standardise and version", "at": "one standard, with versions"},
     {"t": "Make evidence mandatory, sparingly", "at": "A small, mandatory evidence set"},
     {"t": "Repairs created from findings", "at": "Repairs created from findings"},
     {"t": "Audit what changes the meaning", "at": "Audit on the fields that matter"},
     {"t": "Contracts keep the evidence in your system", "at": "contracts that keep the evidence"}]}},

 end_sec("BSAD", 3, "with side-by-side job plans, the emergency lighting build, a ninety-day plan and a checklist"),
]
