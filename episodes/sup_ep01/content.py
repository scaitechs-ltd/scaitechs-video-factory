# Support and Hypercare, Episode 1: What Good Level 1 to Level 3 Support Looks Like. Narration = captions.
# Source: SUP Episode 1 article v2.0 and long-video script v2.0 (scaitechs.com, Insights).
# Presenter-free narration; challenger questions are spoken by the narrator and shown as a card. Synthetic examples only.
from series_cafm_extra import ep_meta, title_sec, end_sec

THEME = "mri"


def cards(heading, items, cols=None, **k):
    v = {"kind": "cards", "heading": heading, "items": []}
    for it in items:
        d = dict(zip(("t", "b", "at", "s"), it))
        v["items"].append({key: val for key, val in d.items() if val not in (None, "")})
    if cols: v["cols"] = cols
    v.update(k)
    return v


def q(text, anchor="A question we often hear", **k):
    return cards("A Question We Often Hear", [(text, "", anchor, "amber")], cols=1, start=anchor, **k)


EP = ep_meta("SUP", 1, "SUP Episode 1 article v2.0 'What Good Level 1 to Level 3 Support Looks Like for IBM Maximo, Maximo Application Suite and MRI Evolution' "
                       "and long-video script v2.0 (scaitechs.com, Insights)", version="2.0", narration="2.0")
EP["date"] = "20 December 2026"
EP["summary"] = ("What good Level 1, Level 2 and Level 3 support looks like for IBM Maximo, Maximo Application Suite and MRI Evolution: "
                 "one symptom with five causes, triage with impact and evidence, reproducing before changing, escalation triggers, "
                 "integration queues, audit data and report refreshes, priorities and handovers, controlled data fixes and the measures that matter.")
EP["article_url"] = "https://www.scaitechs.com/insights-good-level-1-to-3-support"
EP["tags"] = "#ApplicationSupport #Maximo #MaximoApplicationSuite #MRIEvolution #CAFM #EAM"

EP["sections"] = [
 title_sec("SUP", 1),

 {"id": "01", "chapter": "One Symptom, Five Causes", "bar": "One symptom, five causes", "narration":
  "Most organisations running IBM Maximo or MRI Evolution have three levels of support on paper: a service desk, an application team, and specialists for the hard problems. "
  "And yet the same complaints come back: tickets bouncing between teams, fixes that cure the symptom but not the cause, and nobody who sees the whole picture. "
  "Here's why. These platforms sit in the middle of a web of processes: helpdesk, planned maintenance, stores, finance, mobile working and reporting. "
  "Take one symptom: the completion rate on the monthly report is wrong. It could be the report. "
  "It could be a workflow that stopped closing jobs, an interface that rejected a batch overnight, a data load that duplicated locations, or a security change that hides records from some users. "
  "Five causes, one symptom, and five different teams who might own the fix. "
  "A question we often hear: so whose job is it to work out which one? "
  "Everyone's, in order. Good support is a chain of habits that gets from the symptom to the cause quickly. Let's walk the chain.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "flow", "heading": "One Symptom, Five Possible Causes", "end": "A question we often hear", "nodes": [
       {"t": "The symptom", "b": "Completion rate wrong on the monthly report", "s": "red", "at": "the completion rate on the monthly report"},
       {"t": "Report logic?", "at": "It could be the report"},
       {"t": "Workflow?", "b": "Stopped closing jobs", "at": "a workflow that stopped closing jobs"},
       {"t": "Interface?", "b": "Batch rejected overnight", "at": "an interface that rejected a batch"},
       {"t": "Data load?", "b": "Duplicated locations", "s": "amber", "at": "a data load that duplicated locations"},
       {"t": "Security change?", "b": "Records hidden from some users", "s": "amber", "at": "a security change"}]},
     q("So whose job is it to work out which one?", end="Everyone's, in order"),
     cards("Everyone's, in Order", [
       ("A chain of habits", "From the symptom to the cause, quickly", "Everyone's, in order", "green")], cols=1, start="Everyone's, in order")]}},

 {"id": "02", "chapter": "Level 1: Triage That Saves Time", "bar": "Level 1", "narration":
  "Level 1 is where the quality of the whole service is decided. Everything that happens later depends on what was captured in the first ten minutes. A good Level 1 does four things. "
  "First, it captures impact, not just description. Reports are wrong is a description. "
  "The monthly contract report for two regions shows zero completed jobs since Tuesday, and it's due to the customer on Friday, is an impact statement. "
  "Three questions get you there every time: who is affected, what can't they do, and by when does it matter? "
  "Second, it collects evidence the first time. Record numbers, the exact error copied as text, the time, the site, the user's role, and what changed recently. "
  "Third, it resolves what it can, from a knowledge base kept up to date by the people who solve the problems. "
  "And a simple rule: if the same question reaches Level 3 twice, the knowledge base has a gap. "
  "Fourth, it routes the ticket as a case file that another analyst can pick up without phoning the user. "
  "A question we often hear: isn't that a lot to ask of a service desk on a busy morning? "
  "It's about eight more minutes per ticket. Compare a weak ticket with a strong one. The strong one probably saves two days of back and forth.",
  "visual": {"kind": "multi", "scenes": [
     cards("Level 1: Four Habits", [
       ("Impact, not description", "Who is affected · what can't they do · by when", "captures impact", "blue"),
       ("Evidence the first time", "Record numbers · exact error · time · site · role · recent change", "collects evidence the first time"),
       ("Resolve from knowledge", "Same question at Level 3 twice = a gap", "resolves what it can", "green"),
       ("Route as a case file", "No phone call needed to pick it up", "routes the ticket as a case file")], cols=2,
       end="A question we often hear"),
     q("Isn't that a lot to ask of a service desk on a busy morning?", end="It's about eight more minutes"),
     {"kind": "code2", "heading": "Weak Ticket or Strong Ticket?", "start": "It's about eight more minutes",
      "left": {"title": "Weak (synthetic)", "rows": [
        {"t": "Maximo not working", "b": "Forwarded email chain", "s": "red", "at": "Compare a weak ticket"},
        {"t": "Priority: urgent", "b": "No impact, no evidence", "s": "red"}]},
      "right": {"title": "Strong (synthetic)", "rows": [
        {"t": "PM work orders not generated for Site 04 since Monday", "b": "Impact stated", "s": "green", "at": "with a strong one"},
        {"t": "Evidence", "b": "Three PM numbers · cron task history · recent change reference"},
        {"t": "Priority P2, with the reason", "b": "Saves about two days", "s": "green", "at": "saves two days"}]}}]}},

 {"id": "03", "chapter": "Level 2: Reproduce, Then Fix", "bar": "Level 2", "narration":
  "Level 2 is where people who understand how the application behaves take over. "
  "In Maximo, that's workflow, escalations, security groups, cron tasks and preventive maintenance generation. "
  "In MRI Evolution, it's helpdesk and task flows, contracts and sites, schedules and service levels. "
  "Good Level 2 has three habits. Reproduce before you change. A change made in production to see if it helps is how one ticket becomes three. "
  "If you can't reproduce it in test, that's evidence too: it points to production-only data, to timing, or to one user's settings. "
  "Then fix through supported functions first: the screens and configuration tools, which respect business rules and leave an audit trail. "
  "Direct database updates are the exception, and they belong to Level 3. "
  "And know when to escalate. Holding a ticket at Level 2 too long is one of the most common and expensive mistakes in this field. "
  "Agree the triggers in advance. If the data came from a load or an interface, if nobody knows how many records are affected, or if the fix needs a script, it goes up. "
  "A question we often hear: what if our test environment is months behind production? "
  "Then that's your first improvement action. Without a recent copy of production, Level 2 can't reproduce faults, and every fix becomes a guess made on the live system. "
  "Agree a refresh cycle with the infrastructure team and stick to it.",
  "visual": {"kind": "multi", "scenes": [
     cards("Level 2: Three Habits", [
       ("Reproduce before you change", "Can't reproduce? That's evidence too", "Reproduce before you change", "blue"),
       ("Supported functions first", "Business rules and an audit trail", "fix through supported functions first", "green"),
       ("Know when to escalate", "Triggers agreed in advance", "know when to escalate", "amber")],
       end="Agree the triggers in advance"),
     {"kind": "check", "heading": "Escalation Triggers", "start": "Agree the triggers in advance", "end": "A question we often hear", "items": [
       {"t": "Data created by a load or an interface", "at": "If the data came from a load"},
       {"t": "Number of records unknown", "at": "nobody knows how many records"},
       {"t": "Fix needs a script", "at": "the fix needs a script"}]},
     q("What if our test environment is months behind production?", end="Then that's your first improvement action"),
     cards("First Improvement Action", [
       ("A recent copy of production", "Otherwise every fix is a guess on the live system", "Then that's your first improvement action", "amber"),
       ("An agreed refresh cycle", "With the infrastructure team", "Agree a refresh cycle", "green")], cols=1,
       start="Then that's your first improvement action")]}},

 {"id": "04", "chapter": "Level 3: Root Causes", "bar": "Level 3", "narration":
  "Level 3 is where root causes are found, and they cluster in three places: integration, the database and reporting. "
  "Integration first. Interfaces move work, assets, people and costs to and from finance, HR, stores and mobile systems. "
  "Level 3 must know how to reprocess safely, without posting a cost twice or sending a job to a contractor twice. "
  "Here's a Maximo example. On a sequential queue, one failed message holds up everything behind it. "
  "On a continuous inbound queue, processing carries on and errors pile up side by side. "
  "Either way, the failures land in the Message Reprocessing application. Someone who deletes a stuck message to unblock a queue may have just thrown away a cost posting. "
  "The database is next. Level 3 traces a bad record back to the process that created it, measures how far it spread, and writes a controlled correction. "
  "Audit data is gold here. In Maximo you can switch on electronic auditing per object and attribute. "
  "Then reporting. A wrong figure might be the query, a relationship, a parameter, a lookup or a refresh. "
  "And note this: Microsoft Power BI switches off a scheduled refresh after repeated failures and emails the owner. If nobody reads that mailbox, the report quietly shows old data. "
  "A question we often hear: and when the fix is done, the ticket's closed? "
  "Not quite. Good Level 3 always ends with two outputs: the fix, and a short root cause note with a recommendation. "
  "That note is what turns support from a cost into an improvement programme.",
  "visual": {"kind": "multi", "scenes": [
     cards("Level 3: Three Places", [
       ("Integration", "Reprocess safely · never post a cost twice", "Integration first", "blue"),
       ("Database", "Trace · measure the spread · controlled correction", "The database is next", "blue"),
       ("Reporting", "Query · relationship · parameter · lookup · refresh", "Then reporting", "blue")], cols=3,
       end="Here's a Maximo example"),
     {"kind": "code2", "heading": "Integration Queues in Maximo", "start": "Here's a Maximo example", "end": "The database is next",
      "left": {"title": "Sequential queue", "rows": [
        {"t": "One failed message", "b": "Everything behind it waits", "s": "red", "at": "On a sequential queue"}]},
      "right": {"title": "Continuous inbound queue", "rows": [
        {"t": "Processing carries on", "b": "Errors pile up side by side", "s": "amber", "at": "On a continuous inbound queue"},
        {"t": "Message Reprocessing application", "b": "Never delete a stuck message blindly", "s": "red", "at": "Message Reprocessing application"}]},
      "note": "Source: IBM documentation, queue-based error management. Illustrative."},
     cards("Database and Reporting", [
       ("Electronic auditing", "Per object and attribute", "electronic auditing per object", "green"),
       ("Refresh switched off after repeated failures", "Only the owner gets the email", "switches off a scheduled refresh", "amber")], cols=1,
       start="The database is next", end="A question we often hear"),
     q("And when the fix is done, the ticket's closed?", end="Not quite"),
     cards("Two Outputs, Every Time", [
       ("The fix", "", "the fix, and", "green"),
       ("Root cause note and recommendation", "Support becomes an improvement programme", "a short root cause note", "navy")],
       start="Not quite")]}},

 {"id": "05", "chapter": "Priorities and Handovers", "bar": "Priorities and handovers", "narration":
  "Priorities should be tied to business impact, with examples everyone recognises. "
  "P1, critical: production down, or no work reaching field engineers. "
  "P2, high: a key deliverable failing on its due date, like the month-end report. "
  "P3, medium: limited impact, with a workaround. P4, low: cosmetic faults, questions and enhancements. "
  "Two rules make this work. A priority can change as the impact becomes clear, and the reason is written on the ticket. "
  "And the word urgent from a user isn't a priority. It's a request to check the definitions. "
  "Handovers are the weakest point in most support models. "
  "Fix them with one ticket reference for the life of the issue, a five-line summary at each handover, and ownership the user can always see. "
  "The summary says what's known, what's been ruled out, the current hypothesis, what's needed from the next team, and what the user has been told.",
  "visual": {"kind": "multi", "scenes": [
     cards("Priorities Tied to Impact", [
       ("P1 Critical", "No work reaching field engineers", "P1, critical", "red"),
       ("P2 High", "Month-end report wrong on its due date", "P2, high", "amber"),
       ("P3 Medium", "Limited impact, workaround", "P3, medium"),
       ("P4 Low", "Cosmetic · questions · enhancements", "P4, low", "green")], cols=4,
       end="Two rules make this work", note="Targets illustrative. Agree your own."),
     cards("Two Rules", [
       ("Priorities can change", "The reason is written on the ticket", "A priority can change", "blue"),
       ("Urgent is not a priority", "It's a request to check the definitions", "the word urgent", "amber")],
       start="Two rules make this work", end="Handovers are the weakest point"),
     {"kind": "check", "heading": "A Five-Line Handover Note", "start": "Handovers are the weakest point", "items": [
       {"t": "Known", "at": "what's known"},
       {"t": "Ruled out", "at": "what's been ruled out"},
       {"t": "Hypothesis", "at": "the current hypothesis"},
       {"t": "Need from you", "at": "what's needed from the next team"},
       {"t": "User told", "at": "what the user has been told"}]}]}},

 {"id": "06", "chapter": "Data Fixes Under Control", "bar": "Data fixes", "narration":
  "Every production change to data needs the same control, however urgent it feels. "
  "A written description of what's wrong and who confirmed the right values. A tested, peer-reviewed script with a row-count check. "
  "Approval from the service owner. A backup of the affected rows. "
  "And a reconciliation afterwards that proves the fix did what it said, and nothing else. "
  "In one synthetic example, a regional airport found its maintenance costs eighteen per cent short at quarter-end. No errors on any screen. "
  "One message to finance had been rejected because a cost centre was closed, and every posting behind it had waited for eleven days. "
  "Level 3 corrected that one message, watched the backlog drain in order, and reconciled totals in both systems. "
  "A question we often hear: and the root cause note? "
  "Cost centres were being closed in finance without a check against open work. "
  "The recommendation was a closure procedure, and the queue's error status on the daily health check.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "flow", "heading": "A Controlled Data Fix", "end": "In one synthetic example", "nodes": [
       {"t": "Describe", "b": "Who confirmed the right values", "at": "A written description"},
       {"t": "Script and test", "b": "Peer-reviewed · row-count check", "at": "A tested, peer-reviewed script"},
       {"t": "Approve", "b": "Service owner", "at": "Approval from the service owner"},
       {"t": "Back up", "b": "The affected rows", "at": "A backup of the affected rows"},
       {"t": "Reconcile", "b": "Did what it said, nothing else", "s": "green", "at": "a reconciliation afterwards"}]},
     cards("Synthetic: A Regional Airport", [
       ("Costs 18% short at quarter-end", "No errors on any screen", "eighteen per cent short", "red"),
       ("One rejected message", "Closed cost centre · eleven days of postings waiting", "One message to finance had been rejected", "amber"),
       ("Corrected and reconciled", "Backlog drained in order · totals match in both systems", "Level 3 corrected that one message", "green")], cols=1,
       start="In one synthetic example", end="A question we often hear"),
     q("And the root cause note?", end="Cost centres were being closed"),
     cards("Root Cause Note", [
       ("Cause", "Cost centres closed without a check against open work", "Cost centres were being closed", "amber"),
       ("Recommendation", "A closure procedure · queue error status on the daily health check", "The recommendation was a closure procedure", "green")], cols=1,
       start="Cost centres were being closed")]}},

 {"id": "07", "chapter": "Measures and the Checklist", "bar": "Measures and checklist", "narration":
  "Ticket counts alone say very little. Measure repeat incidents on the same root cause, tickets resolved at the first level able to resolve them, "
  "escalations sent back for missing evidence, and root cause actions completed. "
  "A falling number of repeat incidents is the clearest single sign that support is working. "
  "One more thing for anyone still on Maximo 7.6.1.2. IBM's regular base support for the Maximo 7.6.1 release ended on the thirtieth of September, twenty twenty-five. "
  "If no new vendor fixes are coming, more of the Level 3 work lands on your own team. Check what your contract still covers. "
  "Here's the checklist. Impact and evidence on every ticket. A knowledge base fed by the people who solve problems. Reproduce before you change. "
  "Escalation triggers agreed. Interface queues checked every day. Every data fix reconciled. And a root cause note at the end of every Level 3 ticket. "
  "So, three ideas to take away. Capture impact and evidence. Reproduce, then fix. Fix the cause, and write it down. "
  "The voice in this video is synthetic, and every example is invented.",
  "visual": {"kind": "multi", "scenes": [
     cards("Measures That Matter", [
       ("Repeat incidents", "The clearest single sign · should fall", "repeat incidents on the same root cause", "blue"),
       ("Resolved at the first level able", "Should rise", "tickets resolved at the first level", "green"),
       ("Escalations sent back", "For missing evidence · should fall", "escalations sent back", "amber"),
       ("Root cause actions completed", "Should rise", "root cause actions completed", "green")], cols=2,
       end="One more thing"),
     cards("Planning Note for Maximo 7.6.1.2", [
       ("Regular base support ended", "30 September 2025, for the Maximo 7.6.1 release", "IBM's regular base support", "amber"),
       ("More Level 3 work in-house", "Check what your contract still covers", "more of the Level 3 work lands", "red")], cols=1,
       start="One more thing", end="Here's the checklist"),
     {"kind": "check", "heading": "The Support Checklist", "start": "Here's the checklist", "end": "So, three ideas", "items": [
       {"t": "Impact and evidence on every ticket", "at": "Impact and evidence on every ticket"},
       {"t": "Knowledge base fed by solvers", "at": "A knowledge base fed"},
       {"t": "Reproduce before change", "at": "Reproduce before you change. Escalation"},
       {"t": "Escalation triggers agreed", "at": "Escalation triggers agreed"},
       {"t": "Queues checked daily", "at": "Interface queues checked"},
       {"t": "Every data fix reconciled", "at": "Every data fix reconciled"},
       {"t": "Root cause note on every Level 3 ticket", "at": "a root cause note at the end"}]},
     {"kind": "check", "heading": "Three Takeaways", "start": "So, three ideas", "items": [
       {"t": "Capture impact and evidence", "at": "Capture impact and evidence"},
       {"t": "Reproduce, then fix", "at": "Reproduce, then fix"},
       {"t": "Fix the cause, write it down", "at": "Fix the cause, and write it down"}]}]}},

 end_sec("SUP", 1, "with the side-by-side examples, the priority model and the data-fix control"),
]
