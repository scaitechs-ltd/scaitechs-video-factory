# Support and Hypercare, Episode 5: Worked Example: A Six-Week Hypercare Plan. Narration = captions.
# Source: SUP Episode 5 article v2.0 and long-video script v2.0 (scaitechs.com, Insights).
# Presenter-free narration; challenger questions are spoken by the narrator and shown as a card.
# Synthetic scenario throughout (Organisation D and three further invented organisations); all figures invented.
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


EP = ep_meta("SUP", 5, "SUP Episode 5 article v2.0 'Worked Example: A Six-Week Hypercare Plan After a CAFM Go-Live' "
                       "and long-video script v2.0 (scaitechs.com, Insights)", version="2.0", narration="2.0")
EP["date"] = "20 December 2026"
EP["summary"] = ("A synthetic worked example of a complete six-week hypercare plan after a CAFM go-live on MRI Evolution: "
                 "signed exit criteria, staffing that follows the risk, six checks before 08:30, a day in week one, the frequency unit problem, "
                 "the month-end rehearsal, handover, the evidence-based exit, and adapting the template to the business's own clock.")
EP["article_url"] = "https://www.scaitechs.com/insights-scenario-hypercare-plan"
EP["tags"] = "#Hypercare #MRIEvolution #GoLive #CAFM #FacilitiesManagement #WorkedExample"

EP["sections"] = [
 title_sec("SUP", 5),

 {"id": "01", "chapter": "From Principles to a Plan", "bar": "From principles to a plan", "narration":
  "In episode two we set out the principles of hypercare. Today we turn them into a plan, week by week, for one synthetic go-live. "
  "Abstract advice like monitor the interfaces is easy to agree with and easy to skip. "
  "A table that says who runs which check at a quarter to eight, and what turns it red, is much harder to ignore. "
  "Here's our setting, with an invented organisation and invented figures. A facilities management company is moving a hundred and twenty sites onto MRI Evolution. "
  "It's migrating assets, locations, planned maintenance schedules and a year of task history, with reporting moving to Microsoft Power BI. "
  "Go-live is a Monday at the start of a month: a full week before the first weekend, and almost a full month of live data before the first month-end.",
  "visual": {"kind": "multi", "scenes": [
     cards("Advice or a Plan?", [
       ("Monitor the interfaces", "Easy to agree with, easy to skip", "Abstract advice", "amber"),
       ("Who runs which check at 07:45", "And what turns it red", "A table that says who runs which check", "green")],
       end="Here's our setting"),
     {"kind": "window", "title": "Synthetic scenario: Organisation D", "start": "Here's our setting", "rows": [
       {"t": "FM company (fictional)", "b": "120 sites · 4 regions · moving to MRI Evolution from a previous CAFM", "s": "blue", "at": "A facilities management company"},
       {"t": "Migrating", "b": "38,000 assets · 9,400 PM schedules · 12 months of task history", "at": "It's migrating assets"},
       {"t": "Reporting", "b": "Microsoft Power BI contract pack due on working day 3", "at": "reporting moving to Microsoft Power BI"},
       {"t": "Go-live: a Monday", "b": "First working day of the month", "s": "green", "at": "Go-live is a Monday"}],
      "side": [{"t": "240 mobile engineers"}]}]}},

 {"id": "02", "chapter": "Exit Criteria and a Team That Follows the Risk", "bar": "Exit criteria and team", "narration":
  "Six weeks, covering the first month-end. Four exit criteria, signed by the service owner three weeks before go-live. "
  "And deferred enhancements are out of scope, on a separate backlog. "
  "That signature is what turns the exit decision in week six into a matter of evidence, not opinion. "
  "Look at the shape of the team. The reporting lead ramps up towards month-end. The functional and technical leads ramp down after it. "
  "And the steady-state support lead is there from day one, at half time, then full time for the last two weeks. Staffing should follow the risk, not stay flat. "
  "A question we often hear: why keep the data migration lead? Isn't the migration finished? "
  "It's finished on paper. But the first two weeks are when migrated-data questions arrive fastest, "
  "and only the person who wrote the mappings can answer them in minutes instead of days.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "check", "heading": "Exit Criteria, Signed Three Weeks Before Go-Live", "end": "Look at the shape of the team", "items": [
       {"t": "No open P1 or P2 for 10 working days", "at": "Four exit criteria"},
       {"t": "Interface errors below tolerance for 2 weeks"},
       {"t": "First month-end issued and reconciled"},
       {"t": "Knowledge base and runbooks accepted"},
       {"t": "Deferred enhancements on a separate backlog", "at": "deferred enhancements are out of scope"},
       {"t": "Exit by evidence, not opinion", "at": "a matter of evidence"}]},
     cards("Staffing Follows the Risk", [
       ("Reporting lead", "Ramps up towards month-end", "The reporting lead ramps up", "amber"),
       ("Functional and technical leads", "Ramp down after it", "ramp down after it", "blue"),
       ("Steady-state support lead", "Half time from day one · full time in weeks 5 and 6", "the steady-state support lead is there from day one", "green")], cols=3,
       start="Look at the shape of the team", end="A question we often hear"),
     q("Why keep the data migration lead? Isn't the migration finished?", end="It's finished on paper"),
     cards("Finished on Paper", [
       ("Weeks 1 and 2", "Migrated-data questions arrive fastest", "the first two weeks", "amber"),
       ("The person who wrote the mappings", "Answers in minutes, not days", "only the person who wrote the mappings", "green")],
       start="It's finished on paper")]}},

 {"id": "03", "chapter": "Six Checks Before 08:30", "bar": "Six checks before 08:30", "narration":
  "Every morning, before half past eight, six checks. Finance and HR interface errors. Scheduled jobs, including planned maintenance generation. "
  "Record counts against the cutover baseline. Power BI refresh status. New tickets against forecast. And subcontractor portal sync. "
  "Each has a green and a red, and every red becomes a ticket. "
  "The refresh check has a story. Power BI switches off a scheduled refresh after repeated failures and emails the owner. "
  "Here the owner was a project account whose mailbox nobody read. "
  "So the team checked refresh history directly, and moving ownership to a monitored service account became a handover action.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "window", "title": "Morning health check before 08:30 (synthetic)", "end": "The refresh check has a story", "rows": [
       {"t": "Finance and HR interface errors", "s": "blue", "at": "Finance and HR interface errors"},
       {"t": "Scheduled jobs, including PM generation", "at": "Scheduled jobs, including"},
       {"t": "Counts vs cutover baseline", "at": "Record counts against the cutover baseline"},
       {"t": "Power BI refresh status", "at": "Power BI refresh status"},
       {"t": "New tickets vs forecast · subcontractor portal sync", "at": "New tickets against forecast"}],
      "side": [{"t": "Green or red", "b": "Every red becomes a ticket", "s": "red", "at": "every red becomes a ticket"}]},
     cards("The Refresh Check", [
       ("Refresh switched off after repeated failures", "Email to the owner only", "Power BI switches off a scheduled refresh", "amber"),
       ("Owner: a project account", "Mailbox unread", "a project account whose mailbox nobody read", "red"),
       ("Handover action", "Ownership to a monitored service account", "moving ownership to a monitored service account", "green")], cols=1,
       start="The refresh check has a story")]}},

 {"id": "04", "chapter": "Weeks 1 and 2: Stabilise, Then Group by Cause", "bar": "Weeks 1 and 2", "narration":
  "Here's a typical day in week one. Health check at a quarter to eight finds three leavers rejected by the HR feed, and it's a ticket before any user notices. "
  "Stand-up at nine for fifteen minutes. The fix is approved by half past ten. A drop-in session for the helpdesk after lunch. "
  "The daily note at half past four. And the steady-state lead reviews the day's tickets at five. "
  "Week one brought eighty-five tickets, sixty-two per cent of them how do I. The knowledge base grew from twelve articles to twenty-seven. "
  "And on day three, the service owner agreed a standing rule: data fixes under fifty records, with a tested script and a backup, "
  "could be approved by the hypercare lead and reported at the next stand-up. "
  "A question we often hear: isn't that loosening control? "
  "It's moving control to where the risk is. Small fixes still need a script, a backup and a reconciliation. Big ones still go to the service owner. "
  "It just stops a three-record fix waiting a day for a signature. "
  "In week two, tickets were grouped by cause. Slow task searches came from an unfiltered default query, and a filtered saved query fixed them. "
  "A security review found nine users with administrator rights left over from testing.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "flow", "heading": "A Day in Week 1", "end": "Week one brought", "nodes": [
       {"t": "07:45", "b": "Health check: three HR leavers rejected", "s": "red", "at": "Health check at a quarter to eight"},
       {"t": "09:00", "b": "Stand-up, 15 minutes", "at": "Stand-up at nine"},
       {"t": "10:30", "b": "Fix approved", "s": "green", "at": "The fix is approved"},
       {"t": "13:00", "b": "Helpdesk drop-in", "at": "A drop-in session"},
       {"t": "16:30", "b": "Daily note", "at": "The daily note"},
       {"t": "17:00", "b": "Steady-state lead reviews tickets", "s": "green", "at": "reviews the day's tickets at five"}]},
     cards("Week 1 in Numbers (Synthetic)", [
       ("85 tickets", "62% how do I", "eighty-five tickets", "blue"),
       ("Knowledge base: 12 to 27 articles", "", "The knowledge base grew", "green"),
       ("Standing rule from day 3", "Under 50 records · tested script · backup · hypercare lead approves", "a standing rule", "amber")], cols=1,
       start="Week one brought", end="A question we often hear"),
     q("Isn't that loosening control?", end="It's moving control"),
     cards("Control Where the Risk Is", [
       ("Small fixes", "Still scripted, backed up, reconciled", "Small fixes still need", "green"),
       ("Big fixes", "Still to the service owner", "Big ones still go", "blue")], start="It's moving control", end="In week two"),
     cards("Week 2: Group by Cause", [
       ("Slow task searches", "Unfiltered default query → a filtered saved query", "Slow task searches", "amber"),
       ("Security review", "Nine administrator accounts left from testing", "nine users with administrator rights", "red")], cols=1,
       start="In week two")]}},

 {"id": "05", "chapter": "The Frequency Unit Problem", "bar": "Frequency unit", "narration":
  "Now the most instructive issue of the six weeks, because it passed every check before go-live. "
  "In one region, planned maintenance wasn't generating properly. The frequency field held three in both systems. "
  "But in the old system the unit was months, implied by the schedule type, and in the new system the field defaulted to weeks. "
  "Every three months became every three weeks. Eleven hundred and twenty schedules, in one region only, "
  "because only that region used the schedule type where the unit was implicit. "
  "Why did the cutover reconciliation miss it? It counted schedules, and the count was right. It didn't compare next-due dates. "
  "The fix was one scripted correction for all eleven hundred and twenty, tested on a copy, approved, "
  "and checked against the old system's next-due dates for a sample of fifty. "
  "A question we often hear: so what's the lesson for the next migration? "
  "Reconcile behaviour, not just counts. For planned maintenance, that means next-due dates. For costs, open balances. "
  "A count that matches only proves the records arrived.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "code2", "heading": "Three, in Months or in Weeks?", "end": "Why did the cutover reconciliation miss it",
      "left": {"title": "Old CAFM", "rows": [
        {"t": "Frequency: 3", "b": "Unit months, implied by the schedule type", "s": "blue", "at": "in the old system the unit was months"}]},
      "right": {"title": "MRI Evolution, as migrated", "rows": [
        {"t": "Frequency: 3", "b": "Unit weeks, by default", "s": "red", "at": "the field defaulted to weeks"},
        {"t": "1,120 schedules in one region", "b": "Every three months became every three weeks", "s": "red", "at": "Eleven hundred and twenty schedules"}]}},
     cards("Why the Reconciliation Missed It", [
       ("It counted schedules", "The count was right", "It counted schedules", "amber"),
       ("It didn't compare next-due dates", "", "It didn't compare next-due dates", "red"),
       ("One scripted correction", "Tested · approved · 50 next-due dates checked", "one scripted correction", "green")], cols=1,
       start="Why did the cutover reconciliation miss it", end="A question we often hear"),
     q("So what's the lesson for the next migration?", end="Reconcile behaviour, not just counts"),
     cards("Reconcile Behaviour, Not Just Counts", [
       ("Planned maintenance", "Next-due dates", "For planned maintenance", "blue"),
       ("Costs", "Open balances", "For costs, open balances", "blue"),
       ("A matching count", "Only proves the records arrived", "A count that matches", "amber")], cols=3,
       start="Reconcile behaviour, not just counts")]}},

 {"id": "06", "chapter": "Weeks 3 and 4: Rehearse, Then Close", "bar": "Weeks 3 and 4", "narration":
  "Week three was the month-end rehearsal: the full Power BI contract pack, run on month-to-date data. "
  "It found two real problems: a site missing from the regional breakdown, and a cost measure that double-counted tasks with two cost lines. "
  "Both were fixed and re-tested by Friday. "
  "The team also rehearsed the three-way reconciliation itself, so that on the real day it would take an hour, not a morning. "
  "A question we often hear: would they really have found those on the due date? "
  "Yes, and with the customer waiting. A rehearsal in week three gives you five working days to fix structural problems calmly. "
  "Skip it, and you find them on working day three. "
  "Week four was the real thing. A final refresh after the overnight extract, the data health panel green, "
  "and a three-way reconciliation of task counts and costs across MRI Evolution, Power BI and finance. "
  "One late purchase order explained the only difference. The contract pack went out on working day three, as planned.",
  "visual": {"kind": "multi", "scenes": [
     cards("Week 3: Month-End Rehearsal", [
       ("Full contract pack on month-to-date data", "", "the month-end rehearsal", "blue"),
       ("Region breakdown missing one site", "Fixed by Friday", "a site missing from the regional breakdown", "amber"),
       ("Cost measure double-counting", "Tasks with two cost lines · fixed by Friday", "a cost measure that double-counted", "amber"),
       ("Reconciliation rehearsed too", "An hour, not a morning", "rehearsed the three-way reconciliation", "green")], cols=2,
       end="A question we often hear"),
     q("Would they really have found those on the due date?", end="Week four was the real thing"),
     {"kind": "flow", "heading": "Week 4: The Real Month-End", "start": "Week four was the real thing", "nodes": [
       {"t": "WD1 final refresh", "at": "A final refresh"},
       {"t": "Health panel green", "s": "green", "at": "the data health panel green"},
       {"t": "Three-way reconciliation", "b": "MRI Evolution · Power BI · finance", "at": "a three-way reconciliation of task counts"},
       {"t": "One late purchase order", "b": "The only difference", "s": "amber", "at": "One late purchase order"},
       {"t": "WD3 pack issued", "b": "On time", "s": "green", "at": "The contract pack went out"}]}]}},

 {"id": "07", "chapter": "Weeks 5 and 6: Handover and Exit", "bar": "Weeks 5 and 6", "narration":
  "From week five, the steady-state team handled every new ticket under supervision, and ran the health check themselves. "
  "They reviewed the runbooks and rewrote two sections in their own words. "
  "The numbers tell the story: new tickets down from eighty-five to nine a week, Level 1 resolution up from forty-eight to seventy per cent, "
  "and interface errors down from forty a day to two. "
  "Ahead of the exit, the team also drafted the lessons for a one-hour review on the final Friday, each with an owner and a destination. "
  "Reconcile behaviour into the migration checklist. Agree the standing approval rule before go-live. "
  "Move datasets and jobs to service accounts at cutover. Ask interface partners for their field limits during design. "
  "At the exit meeting on the Thursday of week six, each criterion was assessed with evidence. The last P2 had closed ten working days earlier. "
  "Interface errors had been under tolerance for two weeks. Month-end was issued and reconciled. "
  "And the steady-state lead had signed acceptance of forty-one knowledge articles and three runbooks. "
  "A question we often hear: and anything still open just carries on? "
  "Only with an owner. Every open issue was fixed, accepted with a workaround and an owner, or transferred with notes. "
  "A known issue without an owner and a review date is just a problem that's been forgotten politely.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "window", "title": "Six weeks in numbers (synthetic)", "end": "Ahead of the exit", "rows": [
       {"t": "New tickets per week", "b": "85 · 51 · 32 · 24 · 14 · 9", "s": "green", "at": "new tickets down from eighty-five to nine"},
       {"t": "Resolved at Level 1", "b": "48% to 70%", "s": "green", "at": "Level 1 resolution up"},
       {"t": "Interface errors per day", "b": "40 to 2", "s": "green", "at": "interface errors down from forty a day"}],
      "side": [{"t": "Supervised handover", "b": "From week 5", "at": "under supervision"},
               {"t": "Runbooks in their own words", "s": "green", "at": "rewrote two sections"}]},
     {"kind": "check", "heading": "Lessons, Each With an Owner", "start": "Ahead of the exit", "end": "At the exit meeting", "items": [
       {"t": "Reconcile behaviour: into the migration checklist", "at": "Reconcile behaviour into the migration checklist"},
       {"t": "Standing approval rule agreed before go-live", "at": "Agree the standing approval rule"},
       {"t": "Service accounts at cutover", "at": "Move datasets and jobs to service accounts"},
       {"t": "Interface field limits during design", "at": "Ask interface partners"}]},
     {"kind": "window", "title": "Exit meeting, Thursday of week 6 (synthetic)", "start": "At the exit meeting", "end": "A question we often hear", "rows": [
       {"t": "No open P1 or P2 for 10 working days: Yes", "b": "Last P2 closed Thursday of week 4", "s": "green", "at": "The last P2 had closed"},
       {"t": "Interface errors under tolerance for 2 weeks: Yes", "s": "green", "at": "Interface errors had been under tolerance"},
       {"t": "Month-end issued and reconciled: Yes", "s": "green", "at": "Month-end was issued and reconciled"},
       {"t": "41 articles and 3 runbooks accepted: Yes", "s": "green", "at": "signed acceptance"}]},
     q("And anything still open just carries on?", end="Only with an owner"),
     cards("Only With an Owner", [
       ("Fixed · accepted with an owner · transferred with notes", "", "Every open issue was fixed", "green"),
       ("No owner, no review date", "A problem forgotten politely", "forgotten politely", "red")], cols=1, start="Only with an owner")]}},

 {"id": "08", "chapter": "Adapting the Template", "bar": "Adapting the template", "narration":
  "The template adapts. A synthetic data centre operator moving from Maximo 7.6.1.2 on ORACLE to Maximo Application Suite 9.2 on DB2 "
  "added a check for approvals stuck on critical plant. "
  "A trust of thirty-five schools treated the first week of term, not the go-live date, as week one. "
  "And a leisure resort moved its health check to six in the morning, because ride inspections had to sync before the gates opened. "
  "The lesson in each case is the same: know the business's own clock, and make the plan follow it. "
  "So, three ideas to take away. Exit criteria signed before go-live. Staff to the risk. And reconcile behaviour, not just counts. "
  "This closes the series: good support levels, hypercare principles, two worked incidents, and a complete plan. "
  "The scenario, the organisations and all figures in this video are invented, and the voice is synthetic.",
  "visual": {"kind": "multi", "scenes": [
     cards("Adapting the Template (Synthetic)", [
       ("Data centre operator", "Maximo 7.6.1.2 on ORACLE to Maximo Application Suite 9.2 on DB2 · approvals stuck on critical plant", "A synthetic data centre operator", "blue"),
       ("Multi-academy trust · MRI Evolution", "Week 1 starts when term starts", "A trust of thirty-five schools", "green"),
       ("Leisure resort", "Health check at 06:00, before ride inspections sync", "a leisure resort", "amber")], cols=1,
       end="The lesson in each case"),
     cards("The Business's Own Clock", [
       ("Know it, and make the plan follow it", "", "know the business's own clock", "navy")], cols=1,
       start="The lesson in each case", end="So, three ideas"),
     {"kind": "check", "heading": "Three Takeaways", "start": "So, three ideas", "end": "This closes the series", "items": [
       {"t": "Exit criteria signed before go-live", "at": "Exit criteria signed before go-live"},
       {"t": "Staff to the risk", "at": "Staff to the risk"},
       {"t": "Reconcile behaviour, not just counts", "at": "reconcile behaviour, not just counts"}]},
     {"kind": "flow", "heading": "Support and Hypercare: The Series", "start": "This closes the series", "nodes": [
       {"t": "Good support levels", "b": "Episode 1", "at": "good support levels"},
       {"t": "Hypercare principles", "b": "Episode 2", "at": "hypercare principles"},
       {"t": "Two worked incidents", "b": "Episodes 3 and 4", "at": "two worked incidents"},
       {"t": "A complete plan", "b": "Episode 5", "s": "green", "at": "a complete plan"}]}]}},

 end_sec("SUP", 5, "with the day-in-week-one timeline, the approval table and the exit pack"),
]
