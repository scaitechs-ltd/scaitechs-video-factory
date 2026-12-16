# MRI Evolution Deep Dives, Episode 6: Helpdesk, Reactive Jobs and SLAs in MRI Evolution.
# Source of truth: scaitechs.com article "Helpdesk, Reactive Jobs and SLAs in MRI Evolution: Designing for Speed and Proof". Narration = captions.
from series_cafm_extra import ep_meta, title_sec, end_sec

EP = ep_meta("EVO", 6, "Article 'Helpdesk, Reactive Jobs and SLAs in MRI Evolution: Designing for Speed and Proof' (scaitechs.com, Insights)")
EP["summary"] = "Designing helpdesk and reactive work in MRI Evolution: the job lifecycle, triage, SLA clocks and pauses, locking and escalation, completion evidence, reporting and self-service portals."
EP["article_url"] = "https://www.scaitechs.com/insights-mri-evolution-helpdesk-slas"
EP["tags"] = "#MRIEvolution #Helpdesk #SLA #ReactiveMaintenance #CAFM #FacilitiesManagement"
EP["sections"] = [
 title_sec("EVO", 6),

 {"id": "01", "chapter": "Where FM Is Judged", "bar": "The helpdesk", "narration":
  "When a ceiling leaks, a lift traps someone or a freezer fails, the helpdesk is where the facilities operation is judged. "
  "The system behind reactive work has to be quick for the person logging the call, clear for the engineer receiving it, and reliable for the manager reporting on it. "
  "MRI's public material refers to automated escalation of business-critical calls, self-service portals, locking SLA targets, real-time SLA tracking and completion evidence that reduces dispute risk.",
  "visual": {"kind": "cards", "heading": "Three users, three needs", "items": [
     {"t": "Quick", "b": "For the person logging the call", "s": "blue", "at": "quick for the person logging"},
     {"t": "Clear", "b": "For the engineer receiving it", "at": "clear for the engineer"},
     {"t": "Reliable", "b": "For the manager reporting on it", "s": "green", "at": "reliable for the manager"}]}},

 {"id": "02", "chapter": "The Reactive Job Lifecycle", "bar": "Lifecycle", "narration":
  "Whatever the platform, reactive work follows a recognisable lifecycle. Request, from a call, email, portal or sensor alert. Triage: location, asset, problem type and priority. "
  "Dispatch to an engineer, team or subcontractor. Attend. Make safe or fix. Complete, with evidence captured. Close. And optional feedback from the requester. "
  "Each step needs a status, and each status change a timestamp. SLAs are measured between those timestamps, so if statuses are skipped or updated late, SLA reporting becomes fiction.",
  "visual": {"kind": "flow", "heading": "The reactive job lifecycle", "w": 300, "nodes": [
     {"t": "Request", "at": "Request, from a call"},
     {"t": "Triage", "s": "blue", "at": "Triage: location"},
     {"t": "Dispatch", "at": "Dispatch to an engineer"},
     {"t": "Attend", "at": "Attend."},
     {"t": "Make safe or fix", "at": "Make safe or fix"},
     {"t": "Complete", "at": "Complete, with evidence"},
     {"t": "Close", "at": "Close."},
     {"t": "Feedback", "at": "optional feedback"}],
     "band": {"t": "A timestamp at every status", "b": "SLAs are measured between timestamps", "s": "amber", "at": "each status change a timestamp"}}},

 {"id": "03", "chapter": "Getting Triage Right", "bar": "Triage", "narration":
  "Triage is the most important minute in reactive work. The operator should pick the exact location from the hierarchy rather than typing it. "
  "Link the asset where known, because that builds the failure history that justifies replacements. Choose a problem type from a controlled list, which drives routing, trade and priority. "
  "Let the priority be suggested by problem type and criticality, so operators are not guessing. And capture the requester's contact details. "
  "Thirty well-chosen problem codes beat three hundred overlapping ones. Review them every six months using real call data, and keep Other rare.",
  "visual": {"kind": "window", "title": "Helpdesk triage (mock-up)", "rows": [
     {"t": "Location", "b": "Picked from the hierarchy, not typed", "at": "pick the exact location"},
     {"t": "Asset", "b": "Builds failure history", "at": "Link the asset"},
     {"t": "Problem type", "b": "Controlled list · drives routing and trade", "at": "Choose a problem type"},
     {"t": "Priority", "b": "Suggested by type and criticality", "s": "blue", "at": "Let the priority be suggested"},
     {"t": "Requester", "b": "Contact for updates and feedback", "at": "contact details"}],
     "side": [{"t": "Thirty, not three hundred", "b": "Review problem codes every six months · keep Other rare", "s": "navy", "at": "Thirty well-chosen problem codes"}],
     "note": "Mock-up, synthetic"}},

 {"id": "04", "chapter": "SLAs That Can Be Measured", "bar": "SLA clocks", "narration":
  "An SLA is a promise. For each priority, define the response target, such as time to attend; the fix target, to make safe, to repair, or both; the clock hours, around the clock or working hours, with or without bank holidays; "
  "and the clock pauses, for access, parts or client approval, with who can pause the clock and how it is recorded. "
  "Agree these with the client before configuring anything. Disputes usually come from unclear definitions, not bad data. "
  "Keep four or five priorities, such as emergency, urgent, routine and planned. "
  "MRI describes locking SLA targets and automating escalation. Inference: locking stops targets being quietly extended, and escalation at, say, 50% and 80% of the target means someone senior knows before a breach.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "cards", "heading": "Define the clock", "cols": 2, "end": "Keep four or five priorities", "items": [
       {"t": "Response target", "b": "Time to attend or acknowledge", "at": "the response target"},
       {"t": "Fix target", "b": "Make safe, repair, or both", "at": "the fix target"},
       {"t": "Clock hours", "b": "Around the clock or working hours", "at": "the clock hours"},
       {"t": "Clock pauses", "b": "Who pauses, and how it is recorded", "s": "amber", "at": "the clock pauses"}]},
     {"kind": "cards", "heading": "Priorities, locking and escalation", "start": "Keep four or five priorities", "items": [
       {"t": "Four or five priorities", "b": "Emergency · urgent · routine · planned", "at": "Keep four or five priorities"},
       {"t": "Locked targets", "b": "No quiet extensions", "s": "blue", "at": "locking stops targets"},
       {"t": "Escalate before breach", "b": "For example at 50% and 80%", "s": "red", "at": "escalation at, say, 50%"}]}]}},

 {"id": "05", "chapter": "Evidence and Reporting", "bar": "Evidence and reporting", "narration":
  "Good completion evidence is timestamped at arrival and completion from the mobile device, visual with before and after photographs, structured with a completion code, and signed off where the contract needs it. "
  "The core measures: volumes by site, trade, problem type and priority; response and fix compliance; first-time fix rate; repeat calls on the same asset; the ageing profile of open jobs; and satisfaction where surveys are used. "
  "Calculate a met SLA flag once, with one definition, and use it everywhere. Each month, reconcile the headline SLA figure with a simple list of breached jobs, and fix the definition before a report reaches a client.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "cards", "heading": "Good evidence", "cols": 2, "end": "The core measures", "items": [
       {"t": "Timestamped", "b": "Arrival and completion, on the device", "at": "timestamped at arrival"},
       {"t": "Visual", "b": "Before and after photographs", "at": "visual with before and after"},
       {"t": "Structured", "b": "Completion code and notes", "at": "structured with a completion code"},
       {"t": "Signed off", "b": "Where the contract needs it", "at": "signed off where the contract"}]},
     {"kind": "cards", "heading": "Core measures", "cols": 3, "start": "The core measures", "items": [
       {"t": "Volumes", "at": "volumes by site"},
       {"t": "Response and fix", "at": "response and fix compliance"},
       {"t": "First-time fix", "at": "first-time fix rate"},
       {"t": "Repeat calls", "at": "repeat calls on the same asset"},
       {"t": "Ageing", "at": "the ageing profile"},
       {"t": "One met SLA flag", "s": "blue", "at": "Calculate a met SLA flag once"}]}]}},

 {"id": "06", "chapter": "Portals and Pitfalls", "bar": "Portals and pitfalls", "narration":
  "Self-service portals reduce helpdesk load. MRI's public material refers to employee portals, and to MRI Evolution Reach for clients. Portals work best with plain-language problem types, easy location selection, and urgent safety issues still routed to a clearly signposted phone line. "
  "The common pitfalls: late status updates, priority inflation, free-text problem descriptions only, jobs without assets, and undefined clock pauses, the most common source of SLA disputes. "
  "Agree the definitions first, configure second and report third, and SLA performance becomes something you can prove rather than argue about.",
  "visual": {"kind": "cards", "heading": "Common pitfalls", "cols": 3, "items": [
     {"t": "Late status updates", "s": "red", "at": "late status updates"},
     {"t": "Priority inflation", "s": "amber", "at": "priority inflation"},
     {"t": "Free text only", "s": "amber", "at": "free-text problem descriptions"},
     {"t": "Jobs without assets", "s": "amber", "at": "jobs without assets"},
     {"t": "Undefined clock pauses", "s": "red", "at": "undefined clock pauses"},
     {"t": "Define, configure, report", "s": "green", "at": "Agree the definitions first"}]}},

 end_sec("EVO", 6),
]
