# New topic NT08: Workflow Design and Optimisation in MRI Concept (Workflows and Automation, Episode 2). Narration = captions.
# Source: NT08 article v1.0 and long-video script v1.0 (Drive NEW_TOPICS_Dec2026). Product statements limited to public material; release-specific items flagged "to confirm for your release". Synthetic examples only.
import json, os
import series
import series_cafm_extra as cx
from series_cafm_extra import title_sec, end_sec
from series_evom import cards

CODE = "WFA"
cx.SERIES[CODE] = {"label": "Workflows and Automation", "count": 3, "presenter": "auto", "folder": "nt"}
cx.TITLES[CODE] = {
    1: "Workflow Design and Optimisation in Maximo and Maximo Application Suite 9",
    2: "Workflow Design and Optimisation in MRI Concept",
    3: "Migrating Workflows From IBM Maximo 7 to MRI Evolution",
}
_PRE = [
    (r"\bWFTRANSACTION\b", '<sub alias="W F transaction">WFTRANSACTION</sub>'),
    (r"\bWFASSIGNMENT\b", '<sub alias="W F assignment">WFASSIGNMENT</sub>'),
    (r"\bWFINSTANCE\b", '<sub alias="W F instance">WFINSTANCE</sub>'),
    (r"\bWOSTATUS\b", '<sub alias="W O status">WOSTATUS</sub>'),
    (r"\bFSI\b", '<sub alias="F S I">FSI</sub>'),
]
if not getattr(series, "_wfa_extended", False):
    series.SUBS[:0] = _PRE
    series._wfa_extended = True


def q(text, anchor):
    return cards("A Question We Often Hear", [(text, "", anchor, "amber")], cols=1, start=anchor)


def build(here, ep, theme, area):
    res = cx.build_cafm(here, ep)
    p = os.path.join(here, "episode.json")
    j = json.load(open(p))
    j.update({"name": ep["name"], "theme": theme, "area": area, "presenter": "auto", "engine": "auto", "max_seconds": 840})
    json.dump(j, open(p, "w"), indent=1)
    return res


def meta(n, nt, summary, tags):
    ep = cx.ep_meta(CODE, n, f"NEW TOPICS December 2026: {nt} article v1.0 and long-video script v1.0 (scaitechs.com, Insights)", version="1.0")
    ep.update({"name": f"{nt}_v1.0", "narration": f"{nt}_Narration_v1.0", "date": "20 December 2026", "summary": summary,
               "article_url": "https://www.scaitechs.com/insights", "tags": tags})
    return ep

THEME, AREA = "mri", "Area 1 - CAFM / EAM"
EP = meta(2, "NT08",
          "How to design and optimise workflow in MRI Concept (now MRI Evolution): the five layers of CAFM workflow, the SLA matrix as a contract, "
          "a worked quote-authorisation example, notifications, portals and suppliers, planned maintenance and permits, measuring time in status, "
          "and a review checklist. Product facts from public material only.",
          "#MRIEvolution #MRIConcept #CAFM #FacilitiesManagement #Workflow #SLA")
EP["sections"] = [
 title_sec(CODE, 2),
 {"id": "01", "chapter": "What We Know, and What We Don't", "bar": "What we know", "narration":
  "Many facilities teams still call their system Concept. Today we'll look at how to design workflow in that product family so it runs a service, not just a database. "
  "The Concept family was developed by FSI. Its main product, Concept Evolution, came with Workflow Pro for automation, and self-service portals called Concept Reach and Concept Connect. "
  "MRI Software acquired FSI in twenty twenty-one, and Concept Evolution is now known as MRI Evolution. "
  "We'll be honest about the limits. Public material describes the capabilities: helpdesk, business rules, an SLA matrix with escalations, task authorisation, permits, "
  "a PPM planner, portals, mobile apps, and configuration without programming. It doesn't publish screen names, table structures or the database. "
  "So anything release-specific is flagged on screen. The design principles work whatever your screens are called. "
  "A question we often hear: then how can we optimise something we can't see inside? "
  "By measuring what it does, not how it's built. First, let's get the design right, because a clean design is far easier to measure than a tangled one.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "flow", "heading": "From Concept to MRI Evolution", "nodes": [
       {"t": "FSI Concept Evolution", "b": "Workflow Pro · Concept Reach · Concept Connect", "s": "blue", "at": "The Concept family was developed by FSI"},
       {"t": "2021", "b": "MRI Software acquires FSI", "at": "MRI Software acquired FSI"},
       {"t": "Today", "b": "Concept Evolution is now MRI Evolution", "s": "green", "at": "now known as MRI Evolution"}], "end": "We'll be honest about the limits"},
     cards("Public, and To Confirm", [
       ("Public", "Helpdesk · business rules · SLA matrix · escalations · authorisation · permits · PPM planner · portals · mobile", "Public material describes the capabilities", "green"),
       ("To confirm for your release", "Screen names · table structures · database", "It doesn't publish screen names", "amber")], cols=1, start="We'll be honest about the limits", end="A question we often hear"),
     q("How can we optimise something we can't see inside?", "A question we often hear")]}},
 {"id": "02", "chapter": "Five Layers of CAFM Workflow", "bar": "Five layers", "narration":
  "In a CAFM system, the helpdesk is the centre of gravity. A request arrives, gets classified, gets a priority and an SLA, goes to a resource or a supplier, "
  "and is attended, completed, verified and invoiced. Think of it as five layers. Classification: what is it, and how urgent? Commitment: by when? "
  "Routing: who does it? Control: who must authorise? And communication: who must be told? "
  "Most problems come from mixing the layers. Priorities used to drive routing. SLAs used as approval timers. Emails used as a control. "
  "Get each layer right on its own, and the whole thing becomes easy to change. "
  "And it starts with classification. If other is your biggest problem type, every rule downstream becomes an exception. "
  "Keep it below five per cent, and review the list every quarter with the helpdesk team, who see the misclassified calls first.",
  "visual": {"kind": "multi", "scenes": [
     cards("Five Layers", [
       ("Classification", "What is it, and how urgent?", "Classification: what is it", "blue"),
       ("Commitment", "By when?", "Commitment: by when?", "blue"),
       ("Routing", "Who does it?", "Routing: who does it?", "blue"),
       ("Control", "Who must authorise?", "Control: who must authorise?", "blue"),
       ("Communication", "Who must be told?", "communication: who must be told?", "blue")], cols=1, end="Most problems come from mixing the layers"),
     cards("Mixing the Layers", [
       ("Priority used for routing", "", "Priorities used to drive routing", "red"),
       ("SLA used as an approval timer", "", "SLAs used as approval timers", "red"),
       ("Email used as a control", "", "Emails used as a control", "red"),
       ("Other below 5%", "Review problem types every quarter", "Keep it below five per cent", "green")], cols=1, start="Most problems come from mixing the layers")]}},
 {"id": "03", "chapter": "The SLA Matrix Is a Contract", "bar": "SLA matrix", "narration":
  "Public material describes an advanced SLA matrix with user-definable KPIs and real-time escalations. However your release presents it, the design is the same. "
  "Every target must trace to a contract clause or an internal commitment. If nobody can say where a two-hour response came from, nobody will respect it. "
  "Measure response, attendance and fix separately, if the contract does. And use the right calendar: working-hours calendars for lower priorities, with bank holidays maintained. "
  "Then design the escalation ladder. Every rung names a role and an action, not just a mailbox. An escalation that emails a shared inbox isn't an escalation. "
  "In a synthetic leisure centre group, one round-the-clock calendar was used for every priority. Pool plant faults logged on a Friday evening breached on Saturday, "
  "though the contract measured them in working hours. Separate calendars cut reported breaches from eighteen per cent to about six, and exposed the real bottleneck: specialist parts. "
  "A question we often hear: what about pausing the clock when we can't get access? "
  "Agree pause reasons and how they're evidenced before the first monthly report, not after the first dispute. Check how your release supports pauses.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "window", "title": "SLA matrix (synthetic)", "rows": [
       {"t": "P1", "b": "Response · attendance · fix · 24/7 calendar", "s": "red", "at": "Measure response, attendance and fix separately"},
       {"t": "P2 to P4", "b": "Working-hours calendars, bank holidays maintained", "at": "working-hours calendars"},
       {"t": "PPM", "b": "Due date within the agreed window", "at": "Every target must trace"}],
      "side": [{"t": "Every target", "b": "Traces to a contract clause", "s": "green", "at": "trace to a contract clause"}], "end": "Then design the escalation ladder"},
     {"kind": "flow", "heading": "Escalation Ladder", "start": "Then design the escalation ladder", "end": "In a synthetic leisure centre group", "nodes": [
       {"t": "50%", "b": "Helpdesk supervisor: chase", "at": "Every rung names a role"},
       {"t": "75%", "b": "Supplier: confirm attendance"},
       {"t": "100%", "b": "Contract manager: decide", "s": "amber"},
       {"t": "150%", "b": "Service manager: review", "s": "red", "at": "An escalation that emails a shared inbox"}]},
     cards("Synthetic: a Leisure Centre Group", [
       ("One 24/7 calendar for every priority", "Friday evening faults breached on Saturday", "one round-the-clock calendar", "red"),
       ("Separate calendars", "Reported breaches 18% → about 6%", "Separate calendars cut reported breaches", "green"),
       ("Pause the clock?", "Agree pause reasons and evidence first", "pausing the clock", "amber")], cols=1, start="In a synthetic leisure centre group")]}},
 {"id": "04", "chapter": "Worked Example: Quote Authorisation", "bar": "Quote authorisation", "narration":
  "Here's a synthetic office portfolio. Jobs above one thousand five hundred need a quote, authorised by the site manager. Above seven thousand five hundred, the regional manager too. "
  "Requesters are told when the job is assigned, attended and completed. "
  "Write each rule as one line of business logic with one owner. Route by trade and area. Quote above a threshold. Authorise by role. Update the requester three times. "
  "And keep the thresholds in data, so a change is a data change, not a redesign. "
  "Compare that with a typical first draft. A separate workflow per site. Authorisation on every job above five hundred. Eight emails per job. "
  "And the helpdesk phoning suppliers to update statuses on their behalf. "
  "A question we often hear: isn't authorising more jobs safer? "
  "Only if someone adds value at each step. Authorisation costs time on every job. Keep it for spend, safety and compliance, and use a verification sample for the rest. "
  "In a synthetic logistics park, every job above two hundred and fifty went to the park manager. Jobs waited longer for authorisation than for the repair. "
  "Raising the threshold, using the warehouse supervisor as first approver, and sampling lower-value work cut requests by about three quarters.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "flow", "heading": "Status Journey (Illustrative)", "note": "Status names illustrative. Confirm for your release.", "nodes": [
       {"t": "Logged · Assigned · Accepted", "b": "Helpdesk and supplier", "at": "Here's a synthetic office portfolio"},
       {"t": "Awaiting quote", "b": "Above 1,500", "s": "amber", "at": "Jobs above one thousand five hundred"},
       {"t": "Awaiting authorisation", "b": "Site manager; regional above 7,500", "s": "amber", "at": "Above seven thousand five hundred"},
       {"t": "Attended · Completed · Verified · Closed", "b": "Requester told three times", "s": "green", "at": "Requesters are told"}], "end": "Compare that with a typical first draft"},
     {"kind": "code2", "heading": "First Draft or Redesign?", "start": "Compare that with a typical first draft", "end": "In a synthetic logistics park",
      "left": {"title": "First draft", "rows": [
        {"t": "A workflow per site", "b": "Authorisation above 500", "s": "red", "at": "A separate workflow per site"},
        {"t": "Eight emails per job", "b": "Helpdesk updates for suppliers", "s": "red", "at": "Eight emails per job"}]},
      "right": {"title": "Redesign", "rows": [
        {"t": "One rule, thresholds in data", "b": "Authorisation above 1,500", "s": "green", "at": "keep the thresholds in data"},
        {"t": "Three updates", "b": "Suppliers update on portal or mobile", "s": "green", "at": "Update the requester three times"}]}},
     cards("Synthetic: a Logistics Park", [
       ("Every job above 250 to the park manager", "Waiting longer for authorisation than for the repair", "every job above two hundred and fifty", "red"),
       ("Higher threshold · first approver · sampling", "About three quarters fewer requests", "cut requests by about three quarters", "green")], cols=1, start="In a synthetic logistics park")]}},
 {"id": "05", "chapter": "Notifications, Portals and Suppliers", "bar": "Notifications and suppliers", "narration":
  "Two tests keep notifications useful. The so-what test: for every message, name the action the recipient takes. "
  "And the one-source test: the email and the portal must say the same thing at the same time. "
  "Keep the job reference for the requester, the attendance booking, and the completion. Keep the SLA warning for the supplier and the breach for the contract manager. "
  "Remove copies of every note, and replace daily lists with a dashboard. "
  "In a synthetic office landlord, tenants got up to ten emails per job, and started phoning the helpdesk instead of using the portal. Cutting to three meaningful messages brought them back to the portal. "
  "And design for suppliers as well as the helpdesk. When suppliers accept, attend and complete on the portal or mobile, the response clock is honest and the phone stops ringing. "
  "Agree with each supplier which statuses they may set, and which remain with the helpdesk, so two parties never change the same step.",
  "visual": {"kind": "window", "title": "Notifications: keep or remove", "rows": [
     {"t": "Job reference · attendance booking · completion", "b": "Keep, for the requester", "s": "green", "at": "Keep the job reference"},
     {"t": "SLA warning · breach", "b": "Keep, for supplier and contract manager", "s": "green", "at": "Keep the SLA warning"},
     {"t": "Copies of every note · daily lists", "b": "Remove; use a dashboard", "s": "red", "at": "Remove copies of every note"},
     {"t": "Synthetic: an office landlord", "b": "Ten emails per job → three", "s": "amber", "at": "a synthetic office landlord"},
     {"t": "Suppliers on portal or mobile", "b": "Agree who sets which status", "s": "blue", "at": "design for suppliers"}],
   "side": [{"t": "So-what test", "b": "Name the action", "at": "The so-what test"},
            {"t": "One-source test", "b": "Email and portal agree", "at": "the one-source test"}]}},
 {"id": "06", "chapter": "Planned Maintenance Leaks", "bar": "PPM and permits", "narration":
  "Planned maintenance is a workflow too, and it's where compliance is won or lost. The leak is usually between a PPM visit and the defect it finds. "
  "If the defect is noted in free text, it never gets a priority or an SLA. Make the follow-on job a rule, not a habit. "
  "Give missed tasks their own status and reason, and attach certificates to the task and the asset. "
  "A question we often hear: and permits to work? Where do they fit? "
  "Treat a permit as a gate, not a document. For high-risk categories, such as hot works, confined spaces or work at height, "
  "the job shouldn't move to in progress without a valid permit reference. If your release can't enforce that directly, use a mandatory field and a daily exception report.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "flow", "heading": "Where PPM Leaks", "end": "A question we often hear", "nodes": [
       {"t": "Schedule · Plan · Issue", "at": "Planned maintenance is a workflow too"},
       {"t": "Complete", "b": "Defect found", "at": "between a PPM visit and the defect it finds"},
       {"t": "Leak: free text", "b": "No priority, no SLA", "s": "red", "at": "noted in free text"},
       {"t": "Rule: follow-on job", "b": "Certificates on task and asset", "s": "green", "at": "Make the follow-on job a rule"}]},
     cards("Permits as Gates", [
       ("High-risk categories", "Hot works · confined spaces · work at height", "For high-risk categories", "red"),
       ("No permit reference, no progress", "", "without a valid permit reference", "amber"),
       ("Fallback", "Mandatory field + daily exception report", "use a mandatory field", "green")], cols=1, start="A question we often hear")]}},
 {"id": "07", "chapter": "Measure Where Time Goes", "bar": "Time in status", "narration":
  "Start with the SLA and KPI dashboards your release provides. For deeper analysis, build a simple reporting extract: one row per job, one row per status change, one row per authorisation. "
  "Because the product schema isn't public, design the extract yourself and keep it stable. "
  "Then ask three questions. Where does time go, status by status? Which approvers take longest? And how does each supplier perform against attendance and fix? "
  "A single window function over the status history answers the first one. "
  "For approvals, group the delay by approver role and level, and count the requests that are still open. A role with a long average and a long open list usually needs a lower first threshold, or a deputy. "
  "Long time in assigned usually means suppliers aren't accepting. Long time awaiting authorisation means the threshold or the approver is wrong. Breaches clustered on Mondays point to calendars. "
  "A question we often hear: changes are so easy to make. How do we stop people breaking things? "
  "Treat configuration like code. Log every change, test it with a fixed set of synthetic jobs, and export the workflow before and after. "
  "The workflow module can export to XML, so keep those exports as evidence. Where your hosting gives you a test environment, use it, "
  "and plan integration tests carefully, because the public listing says there's no API sandbox.",
  "visual": {"kind": "multi", "scenes": [
     cards("Your Reporting Extract, Not the Product Schema", [
       ("Job fact", "One row per job", "one row per job", "blue"),
       ("Status history", "One row per status change", "one row per status change", "blue"),
       ("Authorisation fact", "One row per authorisation", "one row per authorisation", "blue"),
       ("Time in status", "One window function over the history", "A single window function", "green")], cols=2, end="Long time in assigned"),
     {"kind": "window", "title": "Findings  →  Fix", "start": "Long time in assigned", "end": "A question we often hear", "rows": [
       {"t": "Long time in Assigned", "b": "Supplier acceptance", "s": "amber", "at": "Long time in assigned"},
       {"t": "Long time awaiting authorisation", "b": "Threshold or deputy", "s": "amber", "at": "Long time awaiting authorisation"},
       {"t": "Breaches clustered on Mondays", "b": "Calendars", "s": "amber", "at": "Breaches clustered on Mondays"}]},
     cards("Treat Configuration Like Code", [
       ("Log and test every change", "A fixed set of synthetic jobs", "Log every change", "blue"),
       ("Export to XML, before and after", "Keep as evidence", "export to XML", "green"),
       ("No API sandbox in the public listing", "Plan integration tests carefully", "there's no API sandbox", "amber")], cols=1, start="A question we often hear")]}},
 {"id": "08", "chapter": "Checklist", "bar": "Checklist", "narration":
  "Let's bring it together. Here's the checklist for a review. Clear problem types, with other below five per cent. Every SLA traced to a contract. "
  "Response, attendance and fix measured separately. The right calendars. Routing driven by data. Authorisation thresholds justified by risk, assigned to roles with deputies. "
  "Permits as gates. Every notification passes the so-what test. Suppliers working on portal or mobile. Time in status measured monthly. "
  "And every configuration change logged, tested and exported.",
  "visual": {"kind": "check", "heading": "Review Checklist", "items": [
     {"t": "Clear problem types, other below 5%", "at": "Clear problem types"},
     {"t": "Every SLA traced to a contract", "at": "Every SLA traced"},
     {"t": "Response, attendance, fix · right calendars", "at": "The right calendars"},
     {"t": "Routing by data · thresholds by risk", "at": "Routing driven by data"},
     {"t": "Permits as gates · so-what test", "at": "Permits as gates"},
     {"t": "Suppliers on portal or mobile", "at": "Suppliers working on portal"},
     {"t": "Time in status monthly · changes logged and exported", "at": "Time in status measured monthly"}]}},
 {"id": "09", "chapter": "Three Takeaways", "bar": "Takeaways", "narration":
  "Three ideas to take away. Keep the five layers clean. Thresholds and roles in data. Measure time in status. "
  "The voice in this video is synthetic, and every example is invented.",
  "visual": {"kind": "check", "heading": "Three Takeaways", "items": [
     {"t": "Keep the five layers clean", "at": "Keep the five layers clean"},
     {"t": "Thresholds and roles in data", "at": "Thresholds and roles in data"},
     {"t": "Measure time in status", "at": "Measure time in status"}]}},
 end_sec(CODE, 2, "with the SLA matrix, the rules table and the queries"),
]
