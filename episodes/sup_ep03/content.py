# Support and Hypercare, Episode 3: Worked Example: Month-End Report Failure. Narration = captions.
# Source: SUP Episode 3 article v2.0 and long-video script v2.0 (scaitechs.com, Insights).
# Presenter-free narration; challenger questions are spoken by the narrator and shown as a card.
# Synthetic scenario throughout (Organisation B and three further invented organisations); all figures invented.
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


EP = ep_meta("SUP", 3, "SUP Episode 3 article v2.0 'Worked Example: Month-End Report Failure' "
                       "and long-video script v2.0 (scaitechs.com, Insights)", version="2.0", narration="2.0")
EP["date"] = "20 December 2026"
EP["summary"] = ("A synthetic worked example of a month-end report failure on MRI Evolution with a Microsoft Power BI contract report: "
                 "protecting the deadline, Level 1 triage, the missing target in a hand-maintained lookup, checking the arithmetic, "
                 "three-way reconciliation before release, root cause actions, the data health panel and an eight-question diagnostic sequence.")
EP["article_url"] = "https://www.scaitechs.com/insights-scenario-month-end-report-failure"
EP["tags"] = "#PowerBI #MRIEvolution #ApplicationSupport #Reporting #CAFM #WorkedExample"

EP["sections"] = [
 title_sec("SUP", 3),

 {"id": "01", "chapter": "The Morning It's Due", "bar": "The morning it's due", "narration":
  "Month-end is when a CAFM platform is judged by people who never log into it. Contract managers, finance and customers see it only through its reports. "
  "And if those numbers are wrong on the day they're due, every screen working perfectly doesn't help. "
  "Here's our synthetic setting, with an invented organisation and invented figures. "
  "A facilities management provider uses MRI Evolution for helpdesk and tasks, and sends a Microsoft Power BI contract report to its customer on the third working day of each month. "
  "The headline measure is tasks completed within target. On the morning it's due, the contract manager opens the dashboard and sees forty-one per cent. "
  "The usual range is ninety-two to ninety-six. The customer review is tomorrow morning. "
  "A question we often hear: so is that a P1? The customer's about to see it. "
  "It's a P2. The platform works, engineers are working, but a key deliverable is failing on its due date. "
  "That's exactly the example we used for P2 in episode one.",
  "visual": {"kind": "multi", "scenes": [
     cards("Synthetic Scenario: Organisation B", [
       ("FM provider (fictional)", "MRI Evolution for helpdesk and tasks", "A facilities management provider", "blue"),
       ("Power BI contract report", "Due on working day 3", "third working day", "navy"),
       ("Tasks Completed Within Target: 41%", "Usual range 92 to 96%", "sees forty-one per cent", "red")], cols=1,
       start="Here's our synthetic setting", end="A question we often hear"),
     q("So is that a P1? The customer's about to see it.", end="It's a P2"),
     cards("Priority P2, High", [
       ("The platform works", "Engineers are working", "The platform works", "green"),
       ("A key deliverable is failing", "On its due date", "a key deliverable is failing", "amber")], start="It's a P2")]}},

 {"id": "02", "chapter": "Protect the Deadline", "bar": "Protect the deadline", "narration":
  "On a due date, support has two jobs pulling in opposite directions: find the real cause, and get a correct report out on time. Separate them early. "
  "The contract manager sends a short holding message: we're validating one figure and will send the report this afternoon. "
  "Level 2 and Level 3 work on the cause without pressure to publish a guess. "
  "And a decision point is agreed for one o'clock: release a reconciled report, or release it with that measure clearly marked as under review. "
  "That decision point prevents the worst outcome of all: a rushed number at eleven that has to be corrected again at four. "
  "A question we often hear: doesn't a holding message make us look as if we've lost control? "
  "The opposite. A short, calm message before the customer notices shows you're checking your own work. "
  "What damages trust is a second correction in the same week.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "code2", "heading": "Two Tracks, One Decision Point", "end": "A question we often hear",
      "left": {"title": "Deadline track", "rows": [
        {"t": "Holding message to the customer", "b": "Validating one figure; report this afternoon", "s": "blue", "at": "a short holding message"},
        {"t": "Decision point 13:00", "b": "Reconciled, or the measure marked under review", "s": "green", "at": "a decision point is agreed"}]},
      "right": {"title": "Diagnosis track", "rows": [
        {"t": "Level 2 and Level 3", "b": "Find the cause; no pressure to publish a guess", "s": "blue", "at": "Level 2 and Level 3 work on the cause"},
        {"t": "Avoid the worst outcome", "b": "A rushed number at 11:00, corrected again at 16:00", "s": "red", "at": "prevents the worst outcome"}]}},
     q("Doesn't a holding message make us look as if we've lost control?", end="The opposite"),
     cards("The Opposite", [
       ("A calm message first", "Shows you check your own work", "A short, calm message", "green"),
       ("What damages trust", "A second correction in the same week", "What damages trust", "red")], start="The opposite")]}},

 {"id": "03", "chapter": "Level 1: Thirty-Five Useful Minutes", "bar": "Level 1", "narration":
  "Level 1 did four useful things in thirty-five minutes. It ruled out the obvious: the refresh history showed a successful overnight refresh, so this wasn't a refresh failure. "
  "It collected evidence: a screenshot, the filters applied, and last month's figure. "
  "It asked about recent changes, and the contract manager mentioned a new task category added two weeks earlier for a new service line. "
  "And it routed the ticket to Level 2, with Level 3 reporting alerted, and that new category in the very first line. "
  "Compare that with the weak version: customer report wrong, please fix as soon as possible. "
  "A question we often hear: why does the first line matter so much? "
  "Because the next person reads the first line and decides where to look. New category two weeks ago points straight at the cause.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "check", "heading": "Level 1 in 35 Minutes", "end": "Compare that with the weak version", "items": [
       {"t": "Refresh succeeded overnight", "at": "ruled out the obvious"},
       {"t": "Evidence: screenshot, filters, last month", "at": "It collected evidence"},
       {"t": "Recent change: a new task category", "at": "It asked about recent changes"},
       {"t": "Routed to Level 2, Level 3 alerted", "at": "it routed the ticket to Level 2"}]},
     {"kind": "code2", "heading": "Weak Note or Strong Note?", "start": "Compare that with the weak version", "end": "A question we often hear",
      "left": {"title": "Weak (synthetic)", "rows": [
        {"t": "Customer report wrong, please fix ASAP", "b": "No evidence · no recent change", "s": "red", "at": "Compare that with the weak version"}]},
      "right": {"title": "Strong (synthetic)", "rows": [
        {"t": "New task category added two weeks ago", "b": "First line", "s": "green"},
        {"t": "Refresh OK at 02:14 · filters · last month's figure", "b": "Evidence"},
        {"t": "P2 · routed to Level 2 · Level 3 reporting alerted", "s": "blue"}]}},
     q("Why does the first line matter so much?", end="Because the next person"),
     cards("The First Line Decides Where to Look", [
       ("New category two weeks ago", "Points straight at the cause", "New category two weeks ago", "green")], cols=1,
       start="Because the next person")]}},

 {"id": "04", "chapter": "Level 2 and Level 3: The Missing Target", "bar": "The missing target", "narration":
  "Level 2 checked the platform first. The new category was set up correctly in MRI Evolution, and its tasks were being completed on time. "
  "So the platform wasn't the problem. "
  "Level 3 opened the Power BI model. The target for each task comes from a lookup table of categories and targets, maintained by hand, outside the CAFM configuration. "
  "The new category was missing from it. Its tasks had no target, and the measure counted no target as not within target. "
  "Here's the principle in one comparison. On the left, a missing target turns silently into a fail. "
  "On the right, a missing target stays blank, is left out of the percentage, and is counted on its own. "
  "Never let a missing reference value turn silently into a pass or a fail. "
  "And notice: the refresh succeeded. A report that refreshes successfully can still be wrong. "
  "The refresh proves the data moved, not that the logic is still right.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "flow", "heading": "Where the Target Comes From", "end": "Here's the principle", "nodes": [
       {"t": "MRI Evolution", "b": "Category set up correctly", "s": "green", "at": "Level 2 checked the platform"},
       {"t": "Nightly extract", "at": "Level 3 opened the Power BI model"},
       {"t": "Category target lookup", "b": "Maintained by hand", "s": "amber", "at": "maintained by hand"},
       {"t": "Power BI model", "b": "No target = not within target", "s": "red", "at": "the measure counted no target"},
       {"t": "Report", "b": "41%"}]},
     {"kind": "code2", "heading": "Fragile or Robust Measure?", "start": "Here's the principle", "end": "And notice: the refresh succeeded",
      "left": {"title": "Fragile", "rows": [
        {"t": "IF ( Completed <= RELATED ( Target ), 1, 0 )", "b": "No blank check", "s": "red", "at": "On the left"},
        {"t": "Missing target becomes a fail", "s": "red", "at": "turns silently into a fail"}]},
      "right": {"title": "Robust", "rows": [
        {"t": "IF ( ISBLANK ( Target ), BLANK (), ... )", "b": "Blank stays blank", "s": "green", "at": "On the right"},
        {"t": "Excluded from the percentage", "b": "Counted separately on the health panel", "s": "green", "at": "is counted on its own"}]},
      "note": "Illustrative pattern. Test your own measures."},
     cards("A Successful Refresh Can Still Be Wrong", [
       ("The refresh proves the data moved", "Not that the logic is still right", "The refresh proves the data moved", "amber")], cols=1,
       start="And notice: the refresh succeeded")]}},

 {"id": "05", "chapter": "Why 94 Became 41", "bar": "Why 94 became 41", "narration":
  "Does the explanation account for the size of the error? Always check. "
  "About two thousand three hundred tasks fell into the new category that month. "
  "The existing categories had nineteen hundred and thirty of two thousand and fifty within target: ninety-four per cent. "
  "Add twenty-three hundred tasks scored as failures, and the headline drops to about forty-four per cent. "
  "A few late completions in other categories at the end of the month explain the rest, down to forty-one. "
  "A question we often hear: why bother with the arithmetic if you've found the cause? "
  "Because managers need to see that the cause explains the whole gap, not just its direction. If it doesn't, there's a second problem still hiding.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "window", "title": "Why 94 became 41 (synthetic figures)", "end": "A question we often hear", "rows": [
       {"t": "Existing categories", "b": "2,050 tasks · 1,930 within · 94.1%", "s": "green", "at": "The existing categories had"},
       {"t": "New category", "b": "2,300 tasks · 0 within · 0%", "s": "red", "at": "Add twenty-three hundred tasks"},
       {"t": "Published", "b": "4,350 tasks · 1,930 within · 44.4%", "s": "amber", "at": "drops to about forty-four per cent"},
       {"t": "Late completions elsewhere", "b": "The rest of the gap, down to 41%", "at": "A few late completions"}],
      "side": [{"t": "Check the size", "b": "Not just the direction", "at": "Always check"}]},
     q("Why bother with the arithmetic if you've found the cause?", end="Because managers need to see"),
     cards("The Whole Gap", [
       ("The cause must explain the whole gap", "", "the cause explains the whole gap", "green"),
       ("Otherwise, a second problem is hiding", "", "a second problem still hiding", "red")], start="Because managers need to see")]}},

 {"id": "06", "chapter": "Reconcile, Then Release", "bar": "Reconcile, then release", "narration":
  "The contract manager confirmed the agreed target for the new category in writing. "
  "The lookup was updated, the dataset refreshed, and the measure showed ninety-four point one per cent. But it wasn't released yet. "
  "First, a three-way reconciliation: a direct count from source data, the Power BI figure after the fix, and a check that the existing categories hadn't moved. "
  "A and B matched exactly. Only then did the report go out. "
  "It went out that afternoon with a short note: what happened, that the figures were reconciled with the source system, "
  "and what's changed so it can't recur unnoticed. Plain and factual. "
  "Customers accept a corrected report with a clear note far more readily than a silent change. "
  "And a provider that spots its own error, fixes it and explains it on the same day often ends up more trusted than before.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "window", "title": "Three-way reconciliation (synthetic)", "end": "It went out that afternoon", "rows": [
       {"t": "A: direct count from source", "b": "4,350 tasks · 4,095 within", "s": "blue", "at": "a direct count from source data"},
       {"t": "B: Power BI after the fix", "b": "4,350 tasks · 4,095 within", "s": "blue", "at": "the Power BI figure after the fix"},
       {"t": "C: existing categories unchanged", "b": "2,050 tasks · 1,930 within", "at": "the existing categories hadn't moved"},
       {"t": "A = B", "b": "Only then released", "s": "green", "at": "A and B matched exactly"}],
      "side": [{"t": "Target confirmed in writing", "b": "By the contract manager", "at": "confirmed the agreed target"}]},
     {"kind": "check", "heading": "The Correction Note", "start": "It went out that afternoon", "items": [
       {"t": "What happened", "at": "what happened"},
       {"t": "Reconciled with the source system", "at": "reconciled with the source system"},
       {"t": "What's changed so it can't recur unnoticed", "at": "what's changed"},
       {"t": "Same-day honesty builds trust", "at": "more trusted than before"}]}]}},

 {"id": "07", "chapter": "Root Cause Actions and the Health Panel", "bar": "Health panel", "narration":
  "The fix closed the ticket. The root cause actions stop the next one. "
  "Derive targets from the platform's own configuration where you can, so there's one source of truth. "
  "Add update reporting lookups to the change checklist for new categories, sites and contracts. "
  "Make sure refresh alerts reach a mailbox someone reads: Microsoft Power BI switches off a scheduled refresh after repeated failures, and tells only the owner. "
  "And rehearse month-end reports on the twenty-fifth, on partial data. "
  "Above all, build a small data health panel on the first page of every contract report. Tasks with no target. Tasks on unknown sites. "
  "Negative durations. Last refresh time. Row count against last month. "
  "When it's green, the headline is probably right. When it's red, nobody sends the report until someone has looked. "
  "A question we often hear: would it have caught this one? "
  "Mid-month it would have read tasks with no target: eleven hundred and rising. Anyone opening the report would have seen it, two weeks before the deadline. "
  "And three months later, that's how you know the fix worked: the panel went red once at rehearsal, for a new site, and the problem never reached the customer.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "check", "heading": "Root Cause Actions", "end": "Above all", "items": [
       {"t": "Derive targets from the platform", "at": "Derive targets from the platform"},
       {"t": "Change checklist: update reporting lookups", "at": "Add update reporting lookups"},
       {"t": "Refresh alerts to a monitored mailbox", "at": "Make sure refresh alerts"},
       {"t": "Rehearse on the 25th", "at": "rehearse month-end reports on the twenty-fifth"}]},
     {"kind": "window", "title": "Data health panel (synthetic)", "start": "Above all", "end": "A question we often hear", "rows": [
       {"t": "Tasks with no target: 0", "s": "green", "at": "Tasks with no target"},
       {"t": "Tasks on unknown sites: 0", "s": "green", "at": "Tasks on unknown sites"},
       {"t": "Negative durations: 0", "s": "green", "at": "Negative durations"},
       {"t": "Last refresh within 24 h", "s": "green", "at": "Last refresh time"},
       {"t": "Rows vs last month within 20%", "s": "green", "at": "Row count against last month"}],
      "side": [{"t": "Green", "b": "Headline probably right", "s": "green", "at": "When it's green"},
               {"t": "Red", "b": "Nobody sends the report", "s": "red", "at": "When it's red"}]},
     q("Would it have caught this one?", end="Mid-month it would have read"),
     cards("Yes, Two Weeks Early", [
       ("Tasks with no target: 1,100 and rising", "Visible mid-month", "Mid-month it would have read", "red"),
       ("Three months later", "Red once at rehearsal; never reached the customer", "three months later", "green")], cols=1,
       start="Mid-month it would have read")]}},

 {"id": "08", "chapter": "The Same Failure Elsewhere", "bar": "The same failure elsewhere", "narration":
  "The pattern isn't specific to one product. In a synthetic retail chain, a relocated store vanished from an SSRS report because its new code wasn't in a hard-coded region list. "
  "In a hospital estates team on Maximo Application Suite 9.2, response times appeared to double after a clock change, because one date column was in UTC and the other in local time. "
  "And in a leisure trust on Maximo 7.6.1.2, a manually re-run extract appended a month instead of replacing it, and the board pack showed twice the work. "
  "When any report number is wrong, ask the same questions in the same order. Did it refresh? Is the row count plausible? "
  "Do totals match a direct count from source? Is every reference value matched? Did reference data change this month? "
  "Did the report itself change? Are dates and time zones consistent? And is it wrong for everyone, or only some users? "
  "In our main example, the fourth question found the cause. Without a sequence, people usually start with the sixth, and read every measure in the model. "
  "So, three ideas to take away. A successful refresh can still be wrong. Every manual lookup needs an owner and a trigger. "
  "And put a health panel on every contract report. The scenario, the organisations and all figures in this video are invented, and the voice is synthetic.",
  "visual": {"kind": "multi", "scenes": [
     cards("The Same Failure Elsewhere (Synthetic)", [
       ("Retail chain · SSRS", "Relocated store missing from a hard-coded list", "a synthetic retail chain", "amber"),
       ("Hospital estates · Maximo Application Suite 9.2", "UTC against local time after a clock change", "a hospital estates team", "amber"),
       ("Leisure trust · Maximo 7.6.1.2 on SQL SERVER", "Extract appended a month twice", "a leisure trust", "amber")], cols=1,
       end="When any report number is wrong"),
     {"kind": "check", "heading": "Eight Questions, Same Order", "start": "When any report number is wrong", "end": "In our main example", "items": [
       {"t": "1 Refreshed?", "at": "Did it refresh"},
       {"t": "2 Row count plausible?", "at": "Is the row count plausible"},
       {"t": "3 Totals match source?", "at": "Do totals match"},
       {"t": "4 Every reference value matched?", "at": "Is every reference value matched"},
       {"t": "5 Reference data changed?", "at": "Did reference data change"},
       {"t": "6 Report changed?", "at": "Did the report itself change"},
       {"t": "7 Dates and time zones consistent?", "at": "Are dates and time zones consistent"},
       {"t": "8 Wrong for everyone?", "at": "is it wrong for everyone"}]},
     cards("Question 4 Found It", [
       ("Our example: question four", "Without a sequence, people start at six", "the fourth question found the cause", "green")], cols=1,
       start="In our main example", end="So, three ideas"),
     {"kind": "check", "heading": "Three Takeaways", "start": "So, three ideas", "items": [
       {"t": "A successful refresh can still be wrong", "at": "A successful refresh can still be wrong"},
       {"t": "Every manual lookup needs an owner and a trigger", "at": "Every manual lookup needs an owner"},
       {"t": "A health panel on every contract report", "at": "put a health panel on every contract report"}]}]}},

 end_sec("SUP", 3, "with the diagnostic sequence, the month-end runbook and the lookup register"),
]
