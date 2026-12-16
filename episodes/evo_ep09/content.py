# MRI Evolution Deep Dives, Episode 9: Client Portals With MRI Evolution Reach.
# Source of truth: scaitechs.com article "Client Reporting Portals With MRI Evolution Reach: Giving Clients Visibility Without Extra Workload". Narration = captions.
from series_cafm_extra import ep_meta, title_sec, end_sec

EP = ep_meta("EVO", 9, "Article 'Client Reporting Portals With MRI Evolution Reach: Giving Clients Visibility Without Extra Workload' (scaitechs.com, Insights)")
EP["summary"] = "What MRI publicly says about MRI Evolution Reach, what a client portal is for, and how to plan requests, status visibility, reports, documents and measures so the portal builds trust."
EP["article_url"] = "https://www.scaitechs.com/insights-mri-evolution-reach-client-portals"
EP["tags"] = "#MRIEvolution #ClientPortal #FacilitiesManagement #CAFM #ServiceProviders"
EP["sections"] = [
 title_sec("EVO", 9),

 {"id": "01", "chapter": "What MRI Says About Reach", "bar": "MRI Evolution Reach", "narration":
  "Facilities clients want to know what is happening at their buildings without phoning the helpdesk. Service providers want to show performance without days of monthly packs. A client portal sits between the two. "
  "MRI Software's public resource page describes MRI Evolution Reach as a client engagement portal for facilities management, where clients can log maintenance requests, review progress, and access authorised reports and documentation. "
  "Anything beyond that, such as dashboards, configuration or licensing, should be confirmed with MRI for your edition. Where we discuss design, we describe good practice for client portals in general.",
  "visual": {"kind": "cards", "heading": "MRI Evolution Reach, as publicly described", "items": [
     {"t": "Log requests", "b": "Clients raise their own", "s": "blue", "at": "log maintenance requests"},
     {"t": "Review progress", "b": "Status of their requests", "s": "blue", "at": "review progress"},
     {"t": "Reports and documents", "b": "Authorised content", "s": "blue", "at": "access authorised reports"}],
     "note": "Details beyond the public description: confirm with MRI for your edition"}},

 {"id": "02", "chapter": "What a Portal Is For", "bar": "Purpose", "narration":
  "A portal earns its place if it does three things. It reduces avoidable contact: has anyone been out yet calls are a large source of avoidable helpdesk traffic, and visible status removes many of them. "
  "It builds confidence through transparency, because clients who can see statutory tasks done and jobs attended on time trust the provider more. "
  "And it provides a single source for certificates, inspection reports and contract reports, instead of scattered emails.",
  "visual": {"kind": "cards", "heading": "Three things a portal must do", "items": [
     {"t": "Reduce avoidable contact", "b": "Fewer status-chasing calls", "at": "reduces avoidable contact"},
     {"t": "Build confidence", "b": "Transparency on compliance and SLAs", "s": "blue", "at": "builds confidence through transparency"},
     {"t": "One source for documents", "b": "Not scattered emails", "s": "green", "at": "a single source"}]}},

 {"id": "03", "chapter": "Start With the Client's Questions", "bar": "Client questions", "narration":
  "Before configuring anything, list the questions each audience asks. Building users ask how do I report a problem, and when will someone attend. "
  "Client facilities managers ask what is open and overdue, are we compliant, and where is the latest certificate. "
  "Senior stakeholders ask whether the contract is performing against its SLAs, and where the risks are. "
  "Each audience needs a different level of detail: a simple form and a status, or a handful of trend lines.",
  "visual": {"kind": "flow", "heading": "Three audiences", "nodes": [
     {"t": "Building users", "b": "Report a problem · when will someone attend", "at": "Building users ask"},
     {"t": "Client FM managers", "b": "Open and overdue · compliance · certificates", "at": "Client facilities managers ask"},
     {"t": "Senior stakeholders", "b": "SLA performance · trends · risks", "s": "blue", "at": "Senior stakeholders ask"}]}},

 {"id": "04", "chapter": "Requests and Status", "bar": "Requests and status", "narration":
  "Self-service requests only help if they arrive in good shape. Use plain-language problem types, such as toilet not flushing, mapped to internal codes behind the scenes. "
  "Make location selection easy, limited to the client's own sites. Let requesters attach a photograph. Make it obvious that safety-critical issues must be phoned in. And return a reference for every request. "
  "Status is where portals often disappoint. Show a simplified set, such as logged, assigned, attended, completed and closed. Keep statuses current, and decide which notes are client-visible.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "check", "heading": "A good request experience", "end": "Status is where portals", "items": [
       {"t": "Plain-language problem types", "at": "plain-language problem types"},
       {"t": "Easy location selection", "at": "Make location selection easy"},
       {"t": "Photographs", "at": "attach a photograph"},
       {"t": "Emergencies phoned in", "s": "red", "at": "safety-critical issues must be phoned in"},
       {"t": "A reference for every request", "at": "return a reference"}]},
     {"kind": "flow", "heading": "A simplified client status set", "start": "Status is where portals", "nodes": [
       {"t": "Logged", "at": "such as logged"}, {"t": "Assigned", "at": "assigned, attended"}, {"t": "Attended", "at": "attended, completed"},
       {"t": "Completed", "at": "completed and closed"}, {"t": "Closed", "s": "green", "at": "and closed"}],
      "band": {"t": "Current and client-readable", "b": "Status discipline · client-visible notes", "s": "amber", "at": "Keep statuses current"}}]}},

 {"id": "05", "chapter": "Reports, Documents and Measures", "bar": "Reports and measures", "narration":
  "Control what each client sees: only their own sites and data. MRI describes data segregation by facility, contract or region; confirm how it applies to the portal in your configuration. "
  "Name documents consistently, so a gas safety certificate is findable, unlike a file called scan 42. And agree who uploads, who checks, and by when. "
  "If a client also gets a Microsoft Power BI report, keep one set of definitions: if the portal says 96% and the report says 94%, trust erodes immediately. "
  "Measure success against a baseline: the share of requests logged through the portal, status-chasing calls, requests needing re-triage, and documents still requested by email.",
  "visual": {"kind": "cards", "heading": "Reports, documents and measures", "cols": 2, "items": [
     {"t": "Strict segregation", "b": "Each client sees only their own data", "s": "red", "at": "Control what each client sees"},
     {"t": "Findable documents", "b": "Named consistently · publishing routine", "at": "Name documents consistently"},
     {"t": "One set of definitions", "b": "96% in one place, 94% in another erodes trust", "s": "amber", "at": "keep one set of definitions"},
     {"t": "Measure success", "b": "Portal share · chasing calls · re-triage", "s": "green", "at": "Measure success against a baseline"}]}},

 {"id": "06", "chapter": "Pitfalls and Summary", "bar": "Summary", "narration":
  "Common pitfalls: launching before status discipline is in place, too many problem types, unclear emergency routing, and no owner for the portal. "
  "Providers running Maximo for some contracts and MRI Evolution for others should align status sets, SLA definitions and document naming, so every client gets comparable visibility. "
  "Prepare well, with plain-language forms, a current status set, strict segregation, named documents and shared definitions, and a portal reduces helpdesk load while building client trust.",
  "visual": {"kind": "cards", "heading": "Common pitfalls", "cols": 2, "items": [
     {"t": "Stale statuses at launch", "s": "red", "at": "launching before status discipline"},
     {"t": "Too many problem types", "s": "amber", "at": "too many problem types"},
     {"t": "Unclear emergency routing", "s": "red", "at": "unclear emergency routing"},
     {"t": "No owner", "s": "amber", "at": "no owner for the portal"}]}},

 end_sec("EVO", 9),
]
