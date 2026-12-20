# MRI Evolution Deep Dives, Episode 6: Helpdesk, Reactive Jobs and SLAs in MRI Evolution (version 2.0).
# Source: EVO Episode 6 article v2.0 and long-video script v2.0 (scaitechs.com, Insights). Narration = captions.
# Presenter-free narration; challenger questions are spoken by the narrator and shown as a card. All organisations, targets and figures are synthetic.
from series_cafm_extra import ep_meta, title_sec, end_sec
from series_evom import cards


def q(text, anchor="A question we often hear", **k):
    return cards("A Question We Often Hear", [(text, "", anchor, "amber")], cols=1, start=anchor, **k)


EP = ep_meta("EVO", 6, "", version="2.0", narration="2.0")
EP.update({"name": "EVO_Ep06_v2.0", "narration": "EVO_Ep06_Narration_v2.0", "version": "2.0", "date": "20 December 2026",
           "source": "EVO Episode 6 article v2.0 'Helpdesk, Reactive Jobs and SLAs in MRI Evolution: Designing for Speed and Proof' and long-video script v2.0 (scaitechs.com, Insights)"})
EP["summary"] = ("Designing the MRI Evolution helpdesk for speed and proof: timestamps not statuses, triage in under two minutes, defining the SLA clock, "
                 "worked SLA calculations with working hours, bank holidays and approved pauses, escalation on the same clock, the reporting denominator, "
                 "portals and three warnings. All examples synthetic.")
EP["article_url"] = "https://www.scaitechs.com/insights-mri-evolution-helpdesk-slas"
EP["tags"] = "#MRIEvolution #Helpdesk #SLA #ReactiveMaintenance #CAFM #FacilitiesManagement"
EP["sections"] = [
 title_sec("EVO", 6),

 {"id": "01", "chapter": "Where FM Is Judged", "bar": "Where FM is judged", "narration":
  "Planned maintenance earns trust slowly. Reactive maintenance can lose it in an afternoon: a ceiling leak, a trapped lift, a failed freezer. "
  "The helpdesk is where a facilities operation is judged. "
  "The system behind reactive work has three customers at once. The person logging the call, the engineer receiving it, and the manager who has to defend the figures. "
  "Most designs serve one of them well. Today we design for all three. "
  "A question we often hear: isn't SLA reporting just a dashboard you switch on? "
  "Only if the definitions are agreed first. Most SLA disputes aren't about bad data. They're about a clock nobody defined.",
  "visual": {"kind": "multi", "scenes": [
     cards("Three Customers at Once", [
       ("The caller", "Two minutes, under pressure", "The person logging the call", "blue"),
       ("The engineer", "What, where, how urgent, on a phone", "the engineer receiving it", "navy"),
       ("The manager", "Figures that survive scrutiny", "the manager who has to defend the figures", "green")],
       end="A question we often hear"),
     cards("A Question We Often Hear", [
       ("Isn't SLA reporting just a dashboard you switch on?", "", "A question we often hear", "amber"),
       ("A clock nobody defined", "Most SLA disputes aren't about bad data", "a clock nobody defined", "red")],
       cols=1, start="A question we often hear")]}},

 {"id": "02", "chapter": "Timestamps, Not Statuses", "bar": "Timestamps", "narration":
  "Every reactive job follows the same lifecycle. Request, triage, dispatch, attend, make safe, fix, close, and feedback. "
  "Each step needs a status, and each status change needs a timestamp, because SLAs are measured between timestamps. "
  "MRI Software's public material describes automated escalation of business-critical calls, locked SLA targets, real-time SLA monitoring, "
  "and completion evidence that reduces dispute risk. "
  "All of it depends on one habit: engineers record arrival and completion on site, on the device, not from memory at the end of the day. "
  "If arrival is typed in at five o'clock for a job attended at nine, the response figure is a guess, and every report built on it inherits the guess. "
  "Status discipline in the field is the foundation of every number in this video.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "flow", "heading": "The Reactive Lifecycle", "w": 230, "end": "MRI Software's public material", "nodes": [
       {"t": "Request", "s": "blue", "at": "Request, triage"},
       {"t": "Triage"}, {"t": "Dispatch"}, {"t": "Attend", "s": "navy", "at": "attend, make safe"},
       {"t": "Make safe"}, {"t": "Fix"}, {"t": "Close", "s": "green", "at": "close, and feedback"}, {"t": "Feedback"}]},
     cards("Every Status Change Needs a Timestamp", [
       ("What MRI Software publishes", "Automated escalation · locked SLA targets · real-time monitoring · completion evidence", "MRI Software's public material", "blue"),
       ("On site, on the device", "Not from memory at the end of the day", "on site, on the device", "green"),
       ("Typed at five for a job at nine", "The response figure is a guess", "the response figure is a guess", "red")],
       start="MRI Software's public material", note="Source: MRI Software public pages, accessed 20 December 2026.")]}},

 {"id": "03", "chapter": "Triage in Under Two Minutes", "bar": "Triage", "narration":
  "Triage is the most important minute in reactive work. Location picked from the hierarchy, never typed. "
  "The asset linked where known, because that builds failure history. A problem type from a controlled list. And contact details for updates. "
  "Priority shouldn't be a guess. The problem type gives a default, and the criticality of the location adjusts it. "
  "Loss of heating is urgent by default. In a care home or a server room it becomes an emergency. In a storage building it becomes routine. "
  "A question we often hear: how many problem types is the right number? "
  "About thirty. Thirty well-chosen types beat three hundred overlapping ones. "
  "Review them every six months against real calls, and keep \"other\" below about three per cent. If it grows, a new type is hiding in the free text.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "window", "title": "Helpdesk call form (generic mock-up)", "end": "A question we often hear", "rows": [
       {"t": "Location", "b": "Picked from the hierarchy, never typed", "s": "blue", "at": "Location picked from the hierarchy"},
       {"t": "Asset", "b": "Linked where known: builds failure history", "at": "The asset linked where known"},
       {"t": "Problem type", "b": "From a controlled list; gives the default priority", "s": "navy", "at": "A problem type from a controlled list"},
       {"t": "Contact details", "b": "For updates", "at": "contact details for updates"}],
      "side": [{"t": "Loss of heating", "b": "Default: urgent (P2)", "s": "amber", "at": "Loss of heating is urgent by default"},
               {"t": "Care home or server room", "b": "Becomes an emergency (P1)", "s": "red", "at": "it becomes an emergency"},
               {"t": "Storage building", "b": "Becomes routine (P3)", "s": "green", "at": "it becomes routine"}]},
     cards("A Question We Often Hear", [
       ("How many problem types is the right number?", "", "A question we often hear", "amber"),
       ("About thirty", "Thirty well-chosen beat three hundred overlapping", "About thirty", "green"),
       ("\"Other\" below about 3%", "Reviewed every six months against real calls", "keep \"other\" below", "blue")],
       cols=1, start="A question we often hear")]}},

 {"id": "04", "chapter": "Define the Clock", "bar": "Define the clock", "narration":
  "An SLA is a promise, and a promise needs a clock. For each priority, agree four things. The response target. The fix target. "
  "The clock hours: around the clock, or working hours, with or without bank holidays. "
  "And the pauses: when the clock can stop, who can stop it, and who approves. "
  "Four or five priorities are enough. Write the table down and agree it with the client before you configure anything. "
  "Then lock the targets, so they can't be quietly extended job by job. "
  "One more rule people forget: a call logged at seven in the evening on a working-hours clock starts at eight the next morning. "
  "Write that down too, because it changes deadlines more than you'd expect.",
  "visual": {"kind": "multi", "scenes": [
     cards("Four Things per Priority", [
       ("Response target", "", "The response target", "blue"),
       ("Fix target", "", "The fix target", "blue"),
       ("Clock hours", "Around the clock or working hours; bank holidays?", "The clock hours", "navy"),
       ("Clock pauses", "When, who stops it, who approves", "And the pauses", "amber")], cols=4,
       end="Four or five priorities"),
     {"kind": "window", "title": "Synthetic SLA table", "start": "Four or five priorities", "rows": [
       {"t": "P1 emergency", "b": "Attend 2 h · make safe 4 h · around the clock", "s": "red", "at": "Four or five priorities are enough"},
       {"t": "P2 urgent", "b": "Attend 4 h · fix 24 h · around the clock", "s": "amber"},
       {"t": "P3 routine", "b": "Five working days"},
       {"t": "P4 planned", "b": "Twenty working days", "s": "green"}],
      "side": [{"t": "Agree, then lock", "b": "No quiet extensions job by job", "s": "navy", "at": "lock the targets"},
               {"t": "Logged at 19:00", "b": "Working-hours clock starts at 08:00 next morning", "s": "amber", "at": "a call logged at seven in the evening"}]}]}},

 {"id": "05", "chapter": "Calculations: Hours, Holidays, Pauses", "bar": "SLA calculations", "narration":
  "Let's do the arithmetic. A routine job, five working days, eight till six. Logged on a Thursday at half past four. "
  "One and a half hours on Thursday, ten on Friday, nothing at the weekend, ten a day after that. "
  "The deadline is the following Thursday at half past four. Exactly what you'd hope. "
  "Now log it the day before Good Friday. Two bank holidays drop out, and the deadline moves to Monday the fifth of April. "
  "A system that ignored bank holidays would say Thursday the first, and a job finished on the Friday would look breached when the contract says it isn't. "
  "Decide which calendar applies, because England, Scotland and Northern Ireland differ, and name someone to update it every year. "
  "And now the one that causes most arguments. The clock pause. "
  "An urgent heating failure with a twenty-four-hour fix target. The engineer arrives, finds a failed part, and the clock is paused with the client's approval until the part arrives. "
  "Thirty-two and a half hours elapsed. Twenty-seven paused. Five and a half hours on the SLA clock: met. "
  "Without that approved pause, it breached by eight and a half hours. "
  "A question we often hear: so who should be allowed to pause the clock? "
  "Agree it in the contract. Record a reason from a short list, who asked, who approved, and both timestamps. A pause nobody approved shouldn't count.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "code2", "heading": "Five Working Days, 08:00 to 18:00 (Synthetic)", "end": "And now the one that causes", "left": {"title": "Logged Thursday 4 March 2027, 16:30", "rows": [
        {"t": "Thursday 1.5 h · Friday 11.5 h", "b": "Running total", "s": "blue", "at": "One and a half hours on Thursday"},
        {"t": "Weekend 0 h", "b": "Greyed out"},
        {"t": "Mon 21.5 · Tue 31.5 · Wed 41.5 · Thu 50.0", "b": "Ten a day"},
        {"t": "Deadline: Thursday 11 March, 16:30", "b": "Exactly what you'd hope", "s": "green", "at": "The deadline is the following Thursday"}]},
      "right": {"title": "Logged Thursday 25 March 2027, 16:30", "rows": [
        {"t": "Good Friday and Easter Monday", "b": "Bank holidays drop out", "s": "amber", "at": "Two bank holidays drop out"},
        {"t": "Deadline: Monday 5 April, 16:30", "b": "With the bank holiday calendar", "s": "green", "at": "the deadline moves to Monday"},
        {"t": "Ghost deadline: Thursday 1 April", "b": "If holidays are ignored: false breaches", "s": "red", "at": "ignored bank holidays"},
        {"t": "Which calendar?", "b": "England, Scotland, Northern Ireland differ; named owner", "s": "navy", "at": "Decide which calendar applies"}]}},
     {"kind": "window", "title": "The clock pause, P2 heating failure (synthetic)", "start": "And now the one that causes", "end": "A question we often hear", "rows": [
       {"t": "Logged Monday 08:00 · arrived 10:30", "b": "Fix target 24 h", "s": "blue", "at": "An urgent heating failure"},
       {"t": "Paused 11:00 to Tuesday 14:00", "b": "Reason: parts · approved by the client", "s": "amber", "at": "the clock is paused with the client's approval"},
       {"t": "32 h 30 min elapsed − 27 h paused = 5 h 30 min", "b": "Completed Tuesday 16:30", "s": "green", "at": "Thirty-two and a half hours elapsed"},
       {"t": "Met", "b": "Without the approved pause: breached by 8 h 30 min", "s": "green", "at": "Five and a half hours on the SLA clock"}]},
     cards("A Question We Often Hear", [
       ("So who should be allowed to pause the clock?", "", "A question we often hear", "amber"),
       ("Agree it in the contract", "Reason from a short list · who asked · who approved · both timestamps", "Agree it in the contract", "green"),
       ("No approval, no pause", "", "A pause nobody approved", "red")],
       cols=1, start="A question we often hear")]}},

 {"id": "06", "chapter": "Escalate Before the Breach", "bar": "Escalation", "narration":
  "Escalation exists so someone senior knows before a breach, not after. A simple pattern escalates at half and at eighty per cent of the target. "
  "For a four-hour response, that's two hours and three hours twelve minutes. "
  "In a synthetic example, a team switched on escalation at eighty per cent of the routine target. "
  "On Monday morning, a hundred and forty emails arrived at one minute past eight. "
  "The escalation counted elapsed hours over the weekend. The SLA counted working hours. Escalations and SLAs must share one clock. "
  "The fix was to recalculate the escalation points on the working calendar, and to add test calls logged on a Thursday afternoon and on the day before a bank holiday. "
  "Name the people who receive each escalation, too. An escalation to a shared mailbox is a note to nobody.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "flow", "heading": "P2 Response, 4 Hours", "end": "In a synthetic example", "nodes": [
       {"t": "Logged", "b": "Clock starts", "s": "blue"},
       {"t": "50%: 2 h 00 min", "b": "Supervisor", "s": "amber", "at": "escalates at half"},
       {"t": "80%: 3 h 12 min", "b": "Contract manager", "s": "red", "at": "three hours twelve minutes"},
       {"t": "Target: 4 h", "b": "Someone senior already knows", "s": "green", "at": "before a breach"}]},
     cards("DEMO Services (Fictional)", [
       ("140 emails at 08:01 on Monday", "Escalation at 80% of the routine target", "a hundred and forty emails", "red"),
       ("Two different clocks", "Escalation: elapsed hours · SLA: working hours", "Escalations and SLAs must share one clock", "amber"),
       ("The fix", "Working calendar · Thursday and pre-bank-holiday test calls", "The fix was to recalculate", "green"),
       ("Named people", "A shared mailbox is a note to nobody", "Name the people", "navy")], cols=2,
       start="In a synthetic example")]}},

 {"id": "07", "chapter": "Reporting: the Denominator", "bar": "The denominator", "narration":
  "Four hundred and twelve routine jobs completed this month, three hundred and seventy-one on time. Ninety per cent. "
  "But twenty-three more are still open, already past target. Count them, and compliance is eighty-five point three. "
  "Both numbers are correct. Only one belongs in the contract. "
  "Our recommendation is the target basis. A breach is reported when it happens, not when someone finally closes the job. "
  "First-time fix works the same way. A thousand jobs, ninety-six follow-on visits, forty-four repeats within fourteen days: eighty-six per cent. "
  "Without asset links, the repeats are invisible, and the figure flatters you. "
  "Calculate the met flag once, in one place, and use it everywhere: helpdesk, dashboards, the client portal, and any Microsoft Power BI layer. "
  "A question we often hear: how do I know the headline figure is right before the meeting? "
  "Reconcile it every month with a plain list of breached jobs. If you claim twenty-three breaches and the list has twenty-five rows, find the two before the client does.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "code2", "heading": "Two Denominators, Both Correct (Synthetic)", "end": "A question we often hear", "left": {"title": "Completed basis", "rows": [
        {"t": "371 ÷ 412 = 90.0%", "b": "Completed jobs only", "s": "amber", "at": "Ninety per cent"},
        {"t": "First-time fix: (1,000 − 96 − 44) ÷ 1,000 = 86.0%", "b": "Follow-ons and 14-day repeats removed", "s": "blue", "at": "First-time fix works the same way"},
        {"t": "Without asset links: 90.4%", "b": "Repeats invisible; the figure flatters you", "s": "red", "at": "Without asset links"}]},
      "right": {"title": "Target basis (recommended)", "rows": [
        {"t": "371 ÷ (412 + 23) = 85.3%", "b": "Includes open jobs already past target", "s": "green", "at": "eighty-five point three"},
        {"t": "A breach is reported when it happens", "b": "Not when the job is finally closed", "s": "green", "at": "Our recommendation is the target basis"},
        {"t": "One met flag, used everywhere", "b": "Helpdesk · dashboards · portal · Microsoft Power BI", "s": "navy", "at": "Calculate the met flag once"}]}},
     cards("A Question We Often Hear", [
       ("How do I know the headline figure is right before the meeting?", "", "A question we often hear", "amber"),
       ("Reconcile monthly", "Against a plain list of breached jobs: 23 claimed, 25 rows? Find the two", "Reconcile it every month", "green")],
       cols=1, start="A question we often hear")]}},

 {"id": "08", "chapter": "Portals and Three Warnings", "bar": "Portals and warnings", "narration":
  "Self-service portals cut helpdesk load. MRI describes employee portals, and MRI Evolution Reach for clients. "
  "Use plain-language choices, default to the requester's own building, map each choice to a helpdesk problem type, "
  "and keep urgent and safety issues on a clearly signposted phone line. "
  "Three warnings from our synthetic scenarios. Late status updates turn SLA reports into fiction. "
  "Priority inflation: in one fictional college, urgent volumes doubled in six months with no change in the estate, and urgent compliance fell from ninety-four to seventy-nine per cent. "
  "And unapproved pauses: a provider reported ninety-seven per cent, the client's audit found eighty-eight. Sixty-one jobs had been paused for access with nobody's approval. "
  "Each warning has the same cure: a written definition, a monthly review, and a short conversation before the numbers reach a client.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "window", "title": "Self-service portal (generic mock-up)", "end": "Three warnings", "rows": [
       {"t": "\"Too hot or too cold\"", "b": "Plain-language choice, mapped to a problem type", "s": "blue", "at": "plain-language choices"},
       {"t": "\"Something is leaking\"", "b": "Defaults to the requester's own building", "at": "the requester's own building"},
       {"t": "Urgent or unsafe? Call us now", "b": "Signposted phone line", "s": "red", "at": "clearly signposted phone line"}],
      "side": [{"t": "MRI Evolution Reach", "b": "Client portal · employee portals", "s": "navy", "at": "MRI Evolution Reach"}]},
     cards("Three Warnings (Synthetic)", [
       ("Late status updates", "SLA reports become fiction", "Late status updates", "amber"),
       ("Priority inflation", "Urgent volumes doubled; compliance 94% to 79%", "Priority inflation", "red"),
       ("Unapproved pauses", "Reported 97%, audit 88%; 61 jobs paused without approval", "unapproved pauses", "red"),
       ("The same cure", "Written definition · monthly review · a short conversation", "the same cure", "green")], cols=2,
       start="Three warnings")]}},

 {"id": "09", "chapter": "The SLA Checklist", "bar": "Checklist", "narration":
  "Every step timestamped on the device. Location from the hierarchy. Thirty problem types and a priority matrix. "
  "Response and fix targets in writing. Clock hours, out-of-hours rule and bank holiday calendar agreed. "
  "Pauses with reasons and approvals. Targets locked. Escalation on the same clock. One met flag, target basis, reconciled monthly. "
  "And switch any new definitions at the start of a reporting month, never in the middle, so no figure mixes old rules with new ones. "
  "A question we often hear: if I could only fix one thing this month? "
  "Write down your clock. Hours, holidays and pauses, on one page, signed by both sides. Everything else gets easier after that.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "check", "heading": "The SLA Checklist", "end": "A question we often hear", "items": [
       {"t": "Every step timestamped on the device", "at": "Every step timestamped"},
       {"t": "Location from the hierarchy", "at": "Location from the hierarchy"},
       {"t": "Thirty problem types, a priority matrix", "at": "Thirty problem types"},
       {"t": "Response and fix targets in writing", "at": "Response and fix targets"},
       {"t": "Clock hours and bank holiday calendar agreed", "at": "bank holiday calendar agreed"},
       {"t": "Pauses with reasons and approvals", "at": "Pauses with reasons"},
       {"t": "Targets locked", "at": "Targets locked"},
       {"t": "Escalation on the same clock", "at": "Escalation on the same clock"},
       {"t": "One met flag, target basis, reconciled monthly", "at": "One met flag"},
       {"t": "New definitions from the start of a month", "at": "switch any new definitions"}]},
     cards("A Question We Often Hear", [
       ("If I could only fix one thing this month?", "", "A question we often hear", "amber"),
       ("Write down your clock", "Hours, holidays and pauses, on one page, signed by both sides", "Write down your clock", "green")],
       cols=1, start="A question we often hear")]}},

 {"id": "10", "chapter": "Three Takeaways", "bar": "Takeaways", "narration":
  "Define the clock. Escalate on the same clock. Calculate one met flag and reconcile it every month. "
  "The voice in this video is synthetic, and every organisation, target and figure is invented.",
  "visual": {"kind": "check", "heading": "Three Takeaways", "items": [
     {"t": "Define the clock", "at": "Define the clock"},
     {"t": "Escalate on the same clock", "at": "Escalate on the same clock"},
     {"t": "One met flag, reconciled monthly", "at": "Calculate one met flag"}]}},

 end_sec("EVO", 6, "with all five worked SLA calculations, the priority matrix and a twelve-week rollout plan"),
]
