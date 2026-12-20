# Support and Hypercare, Episode 2: Hypercare After a CAFM or EAM Go-Live. Narration = captions.
# Source: SUP Episode 2 article v2.0 and long-video script v2.0 (scaitechs.com, Insights).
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


EP = ep_meta("SUP", 2, "SUP Episode 2 article v2.0 'Hypercare After a CAFM or EAM Go-Live: A Practical Plan' "
                       "and long-video script v2.0 (scaitechs.com, Insights)", version="2.0", narration="2.0")
EP["date"] = "20 December 2026"
EP["summary"] = ("A practical hypercare plan after a CAFM or EAM go-live on MRI Evolution, IBM Maximo or Maximo Application Suite 9.2: "
                 "exit criteria and the team, the morning health check, week one, grouping issues by cause, the first month-end, "
                 "handover and the exit decision, and the predictable pitfalls.")
EP["article_url"] = "https://www.scaitechs.com/insights-hypercare-after-go-live"
EP["tags"] = "#Hypercare #GoLive #CAFM #EAM #MRIEvolution #Maximo #MaximoApplicationSuite"

EP["sections"] = [
 title_sec("SUP", 2),

 {"id": "01", "chapter": "Go-Live Is Not the Finish Line", "bar": "Not the finish line", "narration":
  "Go-live is not the finish line. Whether you've moved to MRI Evolution, upgraded from Maximo 7.6.1.2 to Maximo Application Suite 9.2, "
  "or moved a contract onto a new CAFM platform, the first weeks of live running are when the hidden problems surface. "
  "Data that passed every check behaves differently under real workloads. Interfaces meet volumes they never saw in testing. "
  "Users find paths nobody scripted. Scheduled jobs meet real calendars and real shifts. "
  "And reports built on test data meet a full month of live data for the first time. "
  "Hypercare is the planned period of enhanced support that covers this window. Done well, it turns a nervous launch into a stable service within weeks. "
  "Skipped, it leaves months of workarounds, and users who've already decided the new system doesn't work.",
  "visual": {"kind": "multi", "scenes": [
     cards("Where Hidden Problems Surface", [
       ("Data", "Real workloads", "Data that passed every check", "red"),
       ("Interfaces", "Real volumes", "Interfaces meet volumes", "amber"),
       ("Users", "Unscripted paths", "Users find paths nobody scripted"),
       ("Scheduled jobs", "Real calendars and shifts", "Scheduled jobs meet real calendars"),
       ("Reports", "A full month of live data", "reports built on test data", "amber")], cols=5,
       end="Hypercare is the planned period"),
     cards("Hypercare", [
       ("Done well", "A stable service within weeks", "Done well", "green"),
       ("Skipped", "Months of workarounds · users who've given up", "Skipped, it leaves", "red")],
       start="Hypercare is the planned period")]}},

 {"id": "02", "chapter": "Before Go-Live: Exit Criteria and Team", "bar": "Exit criteria and team", "narration":
  "First, be clear what hypercare is not. It isn't an extension of the project, and it isn't the place to deliver the enhancements that were cut from scope. "
  "Every hour spent on a deferred enhancement is an hour not spent on stability. "
  "Planning starts at least four weeks before cutover. Hypercare usually runs from two to eight weeks, and one rule helps: "
  "cover at least one full month-end, because that's when reports, finance interfaces and contract measures all run together. "
  "More important than the length are the exit criteria. Write them before go-live and have the service owner sign them. "
  "No open P1 or P2 for ten working days. Interface errors within tolerance for two weeks. First month-end issued and reconciled. "
  "Knowledge base and runbooks accepted by the team that will take over. "
  "A question we often hear: who should actually be on the hypercare team? "
  "The people who built the configuration and migrated the data, plus the steady-state support lead from day one. "
  "A small team with clear roles beats a big team where nobody owns anything.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "code2", "heading": "What Hypercare Is, and Is Not", "end": "More important than the length",
      "left": {"title": "Hypercare is", "rows": [
        {"t": "A defined period", "b": "Two to eight weeks", "s": "green", "at": "usually runs from two to eight weeks"},
        {"t": "Stabilisation", "b": "At least one full month-end", "s": "green", "at": "cover at least one full month-end"},
        {"t": "Driven by exit criteria", "s": "green"}]},
      "right": {"title": "Hypercare is not", "rows": [
        {"t": "An open-ended project", "s": "red", "at": "It isn't an extension of the project"},
        {"t": "Deferred scope", "b": "Enhancements cut from scope", "s": "red", "at": "the enhancements that were cut from scope"},
        {"t": "Ended by a date regardless", "s": "red"}]}},
     {"kind": "check", "heading": "Exit Criteria, Signed Before Go-Live", "start": "More important than the length", "end": "A question we often hear", "items": [
       {"t": "No open P1 or P2 for 10 working days", "at": "No open P1 or P2"},
       {"t": "Interface errors within tolerance for 2 weeks", "at": "Interface errors within tolerance"},
       {"t": "First month-end issued and reconciled", "at": "First month-end issued"},
       {"t": "Knowledge base and runbooks accepted", "at": "Knowledge base and runbooks accepted"}]},
     q("Who should actually be on the hypercare team?", end="The people who built the configuration"),
     cards("The Hypercare Team", [
       ("The build team", "Configuration and data migration", "The people who built the configuration", "blue"),
       ("Steady-state support lead", "From day one", "plus the steady-state support lead", "green"),
       ("Small, with clear roles", "Not big with no owners", "A small team with clear roles", "navy")], cols=3,
       start="The people who built the configuration")]}},

 {"id": "03", "chapter": "The Morning Health Check", "bar": "Morning health check", "narration":
  "Decide before go-live which checks run every morning, before users arrive, and who runs them. "
  "Interface queues and error lists. Scheduled jobs, including planned maintenance generation. Overnight loads and their exception files. "
  "Record counts against the cutover baseline. Report refreshes. And new tickets by priority. "
  "Two product behaviours explain why. In Maximo's integration framework, one failed message on a sequential queue holds up everything behind it. "
  "In Microsoft Power BI, a scheduled refresh that keeps failing gets switched off, and the only warning is an email to the owner. "
  "In both cases, a problem can sit quietly until someone looks. "
  "A question we often hear: and the baseline? What do we compare against? "
  "Counts and totals you captured at cutover: sites, locations, assets, active schedules, open work, people, stock. "
  "Without them, nobody can prove whether the data has drifted.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "window", "title": "Morning health check (synthetic)", "end": "Two product behaviours", "rows": [
       {"t": "Interface errors", "b": "Queues and error lists · green / amber / red", "s": "blue", "at": "Interface queues and error lists"},
       {"t": "Scheduled jobs", "b": "Including planned maintenance generation", "at": "Scheduled jobs, including"},
       {"t": "Overnight loads", "b": "Exception files reviewed", "at": "Overnight loads"},
       {"t": "Record counts vs baseline", "b": "Captured at cutover", "s": "green", "at": "Record counts against the cutover baseline"},
       {"t": "Report refresh and new tickets", "b": "Refresh status · tickets by priority", "at": "Report refreshes"}],
      "side": [{"t": "Before users arrive", "b": "Every morning", "at": "before users arrive"},
               {"t": "Named owner", "b": "Who runs each check", "s": "green", "at": "who runs them"}]},
     {"kind": "code2", "heading": "Problems That Sit Quietly", "start": "Two product behaviours", "end": "A question we often hear",
      "left": {"title": "Maximo integration framework", "rows": [
        {"t": "Sequential queue", "b": "One failed message blocks the rest", "s": "red", "at": "one failed message on a sequential queue"}]},
      "right": {"title": "Microsoft Power BI", "rows": [
        {"t": "Scheduled refresh switched off", "b": "After repeated failures; email to the owner only", "s": "amber", "at": "a scheduled refresh that keeps failing"}]},
      "note": "Sources: IBM and Microsoft documentation. Illustrative."},
     q("And the baseline? What do we compare against?", end="Counts and totals you captured"),
     cards("The Cutover Baseline", [
       ("Counts and totals at cutover", "Sites · locations · assets · active schedules · open work · people · stock", "Counts and totals you captured", "blue"),
       ("Proof of drift", "Without it, nobody can prove anything", "nobody can prove", "amber")], cols=1,
       start="Counts and totals you captured")]}},

 {"id": "04", "chapter": "Week One: Stabilise", "bar": "Week 1", "narration":
  "The first week is about visibility and speed. A fifteen-minute stand-up every day, focused on decisions, not status. "
  "The health check done before users arrive, so you fix what's broken before it reaches the help desk. "
  "Every ticket logged, prioritised and assigned on the day it arrives. "
  "And a short note to stakeholders, at the same time every day. What's fixed, what's open, when the next update is, and how to raise an issue. "
  "Expect a spike of how do I questions. They aren't defects, but capture every answer. They become the knowledge base for steady-state support. "
  "Here's why the health check matters. In a synthetic housing association, the contact centre logged nineteen hundred repairs in week one, exactly as forecast. "
  "But two hundred and thirty never reached the contractors. The contractor interface rejected repairs for two postcodes, "
  "because the migrated property data had no space in the postcode and the contractor's area mapping expected one. "
  "A question we often hear: how long did it take to spot? "
  "Four days, because the interface error count was on the morning sheet with a red threshold. "
  "The mapping was fixed under emergency approval, the failed repairs were reprocessed in order, and every affected tenant got a phone call. "
  "Without that sheet, it would have surfaced at month-end, as a pile of complaints.",
  "visual": {"kind": "multi", "scenes": [
     cards("Week 1: Visibility and Speed", [
       ("Daily stand-up", "Fifteen minutes · decisions, not status", "A fifteen-minute stand-up", "blue"),
       ("Morning health check", "Before users arrive", "The health check done before users arrive"),
       ("Same-day triage", "Logged, prioritised, assigned", "Every ticket logged"),
       ("Daily note", "Fixed · open · next update · how to raise", "a short note to stakeholders", "green"),
       ("How do I questions", "Not defects · every answer captured", "Expect a spike", "amber")], cols=3,
       end="Here's why the health check matters"),
     cards("Synthetic: A Housing Association", [
       ("1,900 repairs logged in week 1", "Exactly as forecast", "nineteen hundred repairs", "blue"),
       ("230 never reached the contractors", "No space in the postcode; the mapping expected one", "two hundred and thirty never reached", "red")], cols=1,
       start="Here's why the health check matters", end="A question we often hear"),
     q("How long did it take to spot?", end="Four days"),
     {"kind": "flow", "heading": "Found on Day Four", "start": "Four days", "nodes": [
       {"t": "Red threshold", "b": "On the morning sheet", "s": "red", "at": "Four days"},
       {"t": "Mapping fixed", "b": "Emergency approval", "at": "The mapping was fixed"},
       {"t": "Reprocessed in order", "at": "reprocessed in order"},
       {"t": "Tenants called", "s": "green", "at": "every affected tenant got a phone call"}]}]}},

 {"id": "05", "chapter": "Weeks Two and Three: Group by Cause", "bar": "Group by cause", "narration":
  "By week two, the pattern becomes clear. This is when you move from firefighting to root causes. "
  "Group issues by cause, not by symptom. In this synthetic example, nineteen tickets with six different symptoms came down to three causes: "
  "a frequency unit migrated as months where the new system expected weeks, an inactive flag carried over for some engineers, and a duplicated site code mapping. "
  "Three fixes closed nineteen tickets. "
  "Every data correction is scripted, tested on a copy, approved, backed up and reconciled. Real workloads also expose slow screens and locking. "
  "In one synthetic rail depot, a reporting extract inherited from the old system ran at two in the morning and slowed every night-shift work order close. "
  "A question we often hear: how did they find that one? "
  "By asking the night shift how the system felt. Testing rarely reproduces real shift patterns, so ask every shift in week one, not just the day team.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "code2", "heading": "Group by Cause, Not by Symptom", "end": "Every data correction is scripted",
      "left": {"title": "Grouped by symptom (synthetic)", "rows": [
        {"t": "19 tickets", "b": "Six different symptoms", "s": "red", "at": "nineteen tickets with six different symptoms"}]},
      "right": {"title": "Grouped by cause", "rows": [
        {"t": "Frequency unit: months migrated, weeks expected", "s": "blue", "at": "a frequency unit migrated as months"},
        {"t": "Inactive flag carried over", "at": "an inactive flag carried over"},
        {"t": "Duplicated site code mapping", "at": "a duplicated site code mapping"},
        {"t": "3 causes, 3 fixes, 19 tickets closed", "s": "green", "at": "Three fixes closed nineteen tickets"}]}},
     cards("Real Workloads", [
       ("Every correction controlled", "Scripted · tested · approved · backed up · reconciled", "Every data correction is scripted", "green"),
       ("Synthetic: a rail depot", "A 02:00 extract slowed every night-shift close", "one synthetic rail depot", "red")], cols=1,
       start="Every data correction is scripted", end="A question we often hear"),
     q("How did they find that one?", end="By asking the night shift"),
     cards("Ask Every Shift", [
       ("By asking the night shift", "How does the system feel?", "By asking the night shift", "blue"),
       ("Every shift in week one", "Not just the day team", "ask every shift in week one", "green")], cols=1,
       start="By asking the night shift")]}},

 {"id": "06", "chapter": "The First Month-End", "bar": "First month-end", "narration":
  "For most CAFM and EAM go-lives, the first month-end is the real test. "
  "Contract reports, dashboards, cost reports and finance interfaces all run together, often with customers waiting. "
  "Treat it as a planned event. Rehearse the reports on partial data. "
  "Check that every lookup in the reporting layer includes any categories or codes added during migration. "
  "Reconcile totals three ways: platform, reports and finance. Keep the hypercare team on hand through the close window. "
  "And add a small data health panel to every contract report, counting records with missing targets or unknown categories. It should always say zero. "
  "In regulated settings, go one step further. In a synthetic pharmaceutical plant, calibration work generated after go-live had target dates a week late, "
  "because a test tolerance had been migrated with the schedules. "
  "The scripted correction was approved by quality assurance, with before-and-after evidence attached, exactly like a validated change. "
  "Plan that approval route before go-live, not when the first problem appears. "
  "A clean first month-end does more for user confidence than any number of status reports. Episode three shows what happens when one lookup is missed.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "flow", "heading": "The First Month-End as a Planned Event", "end": "In regulated settings", "nodes": [
       {"t": "Rehearse", "b": "On partial data", "at": "Rehearse the reports"},
       {"t": "Check every lookup", "b": "New categories and codes", "at": "Check that every lookup"},
       {"t": "Reconcile three ways", "b": "Platform · reports · finance", "s": "blue", "at": "Reconcile totals three ways"},
       {"t": "Staff the close", "at": "Keep the hypercare team on hand"},
       {"t": "Health panel = 0", "s": "green", "at": "a small data health panel"}]},
     cards("Synthetic: A Pharmaceutical Plant", [
       ("Calibration dates a week late", "A test tolerance migrated with the schedules", "calibration work generated after go-live", "red"),
       ("Approved by quality assurance", "Before-and-after evidence, like a validated change", "approved by quality assurance", "green"),
       ("Plan the approval route early", "Before go-live", "Plan that approval route", "amber")], cols=1,
       start="In regulated settings", end="A clean first month-end"),
     cards("Confidence", [
       ("A clean first month-end", "Worth more than any status report", "A clean first month-end", "green"),
       ("Next: one missed lookup", "Episode 3", "Episode three shows", "navy")], start="A clean first month-end")]}},

 {"id": "07", "chapter": "Handover and the Exit Decision", "bar": "Handover and exit", "narration":
  "From week four, the focus moves to handover. Every open issue is fixed, accepted as a known issue with a workaround and an owner, or transferred with full notes. "
  "Runbooks cover daily checks, reprocessing, common data fixes and month-end. "
  "And the steady-state team handles live tickets under supervision for at least a week before hypercare ends. "
  "Here's a synthetic exit decision. Four criteria met, two only partly: the month-end was a day late, and two runbooks are still in review. "
  "A question we often hear: so do they exit or not? "
  "Either is fine, as long as it's honest. Exit with two named conditions and dates, or extend by one week with a new end condition. "
  "What you mustn't do is exit and quietly ignore the partly lines.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "check", "heading": "Handover From Week 4", "end": "Here's a synthetic exit decision", "items": [
       {"t": "Every issue fixed, accepted with an owner, or transferred", "at": "Every open issue is fixed"},
       {"t": "Runbooks: checks, reprocessing, data fixes, month-end", "at": "Runbooks cover daily checks"},
       {"t": "Supervised live tickets for at least a week", "at": "under supervision"}]},
     {"kind": "window", "title": "Exit decision (synthetic)", "start": "Here's a synthetic exit decision", "end": "A question we often hear", "rows": [
       {"t": "Four criteria: Yes", "b": "Evidence attached", "s": "green", "at": "Four criteria met"},
       {"t": "First month-end: Partly", "b": "Issued one day late", "s": "amber", "at": "the month-end was a day late"},
       {"t": "Runbooks: Partly", "b": "Two still in review", "s": "amber", "at": "two runbooks are still in review"}]},
     q("So do they exit or not?", end="Either is fine"),
     cards("Either Is Fine, If It's Honest", [
       ("Exit with conditions", "Two named conditions and dates", "Exit with two named conditions", "green"),
       ("Extend by one week", "With a new end condition", "extend by one week", "blue"),
       ("Never ignore the partly lines", "", "quietly ignore", "red")], cols=3, start="Either is fine")]}},

 {"id": "08", "chapter": "Pitfalls and Checklist", "bar": "Pitfalls and checklist", "narration":
  "The pitfalls are predictable. No exit criteria. Deferred scope creeping in. The build team leaving on go-live day. "
  "Fixes made in production without control. An error queue nobody watches. Reports nobody re-tests until month-end. And no baselines to compare against. "
  "One planning note for Maximo users. IBM ended regular base support for the Maximo 7.6.1 release on the thirtieth of September, twenty twenty-five. "
  "If you're upgrading, plan hypercare and the end of your old support contract together. "
  "And before you sign the plan, ask five questions. Which month-end does it cover? Who decides the exit? "
  "Who approves a data fix at eight on day two? Which checks run every morning? And on which day does the support team start on live tickets? "
  "If any answer is we'll work it out later, the plan isn't ready. "
  "So, three ideas to take away. Exit criteria before go-live. The same checks every morning. And the first month-end as a planned event. "
  "The voice in this video is synthetic, and every example is invented.",
  "visual": {"kind": "multi", "scenes": [
     cards("Predictable Pitfalls", [
       ("No exit criteria", "", "No exit criteria", "red"),
       ("Scope creep", "", "Deferred scope creeping in", "red"),
       ("Build team leaves on day one", "", "The build team leaving", "red"),
       ("Uncontrolled fixes", "", "Fixes made in production without control", "amber"),
       ("Nobody watching the queue", "", "An error queue nobody watches", "amber"),
       ("Reports forgotten · no baselines", "", "Reports nobody re-tests", "amber")], cols=3,
       end="One planning note"),
     cards("Planning Note for Maximo Users", [
       ("Base support for the Maximo 7.6.1 release ended", "30 September 2025", "IBM ended regular base support", "amber"),
       ("Plan together", "Hypercare and the end of the old support contract", "plan hypercare and the end", "blue")], cols=1,
       start="One planning note", end="before you sign the plan"),
     {"kind": "check", "heading": "Five Questions Before You Sign", "start": "before you sign the plan", "end": "So, three ideas", "items": [
       {"t": "Which month-end does it cover?", "at": "Which month-end does it cover"},
       {"t": "Who decides the exit?", "at": "Who decides the exit"},
       {"t": "Who approves a data fix at 08:00 on day two?", "at": "Who approves a data fix"},
       {"t": "Which checks run every morning?", "at": "Which checks run every morning"},
       {"t": "When does support start on live tickets?", "at": "on which day does the support team start"}]},
     {"kind": "check", "heading": "Three Takeaways", "start": "So, three ideas", "items": [
       {"t": "Exit criteria before go-live", "at": "Exit criteria before go-live"},
       {"t": "Same checks every morning", "at": "The same checks every morning"},
       {"t": "Month-end as a planned event", "at": "the first month-end as a planned event"}]}]}},

 end_sec("SUP", 2, "with the health check sheet, the daily note and the exit table"),
]
