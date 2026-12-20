# MRI Evolution Deep Dives, Episode 8: A Microsoft Power BI Technician Dashboard for MRI Evolution Users (version 2.0).
# Source: EVO Episode 8 article v2.0 and long-video script v2.0 (scaitechs.com, Insights). Narration = captions.
# Presenter-free narration; challenger questions are spoken by the narrator and shown as a card. All data, people and figures are synthetic.
# Theme: Microsoft Power BI (episode.json "theme": "powerbi"); avatar lead for presenter cuts: Hana (Power BI presenter), voice F3.
import series
from series_cafm_extra import ep_meta, title_sec, end_sec
from series_evom import cards

PRE = [
    (r"\bDAX\b", '<sub alias="dacks">DAX</sub>'),
    (r"\bIT team\b", '<sub alias="I T team">IT team</sub>'),
]
if not getattr(series, "_evo08_extended", False):
    series.SUBS[:0] = PRE
    series._evo08_extended = True


def q(text, anchor="A question we often hear", **k):
    return cards("A Question We Often Hear", [(text, "", anchor, "amber")], cols=1, start=anchor, **k)


EP = ep_meta("EVO", 8, "", version="2.0", narration="2.0")
EP.update({"name": "EVO_Ep08_v2.0", "narration": "EVO_Ep08_Narration_v2.0", "version": "2.0", "date": "20 December 2026",
           "source": "EVO Episode 8 article v2.0 'A Microsoft Power BI Technician Dashboard for MRI Evolution Users' and long-video script v2.0 (scaitechs.com, Insights)"})
EP["summary"] = ("A read-only, phone-first Microsoft Power BI dashboard for engineers and supervisors who use MRI Evolution: built-in options first, "
                 "questions and definitions, a supported data route and refresh arithmetic, a star-shaped model, DAX measures validated by hand, "
                 "row-level security for viewers, mobile pages and a pilot. All data synthetic.")
EP["article_url"] = "https://www.scaitechs.com/insights-scenario-technician-power-bi-dashboard"
EP["tags"] = "#PowerBI #MRIEvolution #FieldService #Dashboard #CAFM #FacilitiesManagement"
EP["sections"] = [
 title_sec("EVO", 8),

 {"id": "01", "chapter": "Alongside the App, Never Instead", "bar": "Alongside the app", "narration":
  "In episode seven we said an app is built for doing one job at a time. But engineers ask questions across many jobs. "
  "What's on my list this week? What's overdue? How am I doing? Today we build a small report that answers those in seconds. "
  "One rule first. The dashboard is read-only. It never writes back to MRI Evolution. "
  "Jobs are still received, updated and completed in the app. The dashboard sits alongside it, never instead of it. "
  "A question we often hear: why not just use the dashboards MRI already provides? "
  "Good question, and you should look at those first. Let's start there.",
  "visual": {"kind": "multi", "scenes": [
     cards("Two Tools, Two Jobs", [
       ("The app", "Receive · update · complete", "Jobs are still received, updated and completed", "blue"),
       ("The dashboard", "See · plan · improve: what's on my list, what's overdue, how am I doing", "Today we build a small report", "green"),
       ("Read-only", "Never writes back to MRI Evolution", "The dashboard is read-only", "amber")],
       end="A question we often hear"),
     q("Why not just use the dashboards MRI already provides?")]}},

 {"id": "02", "chapter": "Built-In First, Then Five Principles", "bar": "Five principles", "narration":
  "MRI's public material on MRI Evolution version seven mentions MRI Agora Insights dashboards and an AI assistant. "
  "If they meet your engineers' needs within your licence, use them. "
  "An external report makes sense where you already run Microsoft Power BI, need to combine other data, or want one definition shared with existing management reports. "
  "Write down why you chose to build, and revisit that decision at every upgrade. "
  "Then five principles. Read-only. Personal by default: engineers see their own work, supervisors their team. "
  "Few visuals and clear numbers. One definition per measure, matching management reporting. "
  "And fresh enough to trust, with the last refresh time on every page.",
  "visual": {"kind": "multi", "scenes": [
     cards("Built-In First", [
       ("MRI Evolution v7 public material", "MRI Agora Insights dashboards · an AI assistant", "MRI Agora Insights dashboards", "blue"),
       ("Use them if they fit", "Within your licence", "If they meet your engineers' needs", "green"),
       ("Build when", "You run Microsoft Power BI · combine other data · share one definition", "An external report makes sense", "amber"),
       ("Write the reason down", "Revisit at every upgrade", "Write down why you chose to build", "navy")], cols=2,
       end="Then five principles", note="Source: MRI Software public material, accessed 20 December 2026."),
     {"kind": "check", "heading": "Five Principles", "start": "Then five principles", "items": [
       {"t": "Read-only", "at": "Read-only. Personal"},
       {"t": "Personal by default", "at": "Personal by default"},
       {"t": "Few visuals, clear numbers", "at": "Few visuals and clear numbers"},
       {"t": "One definition per measure", "at": "One definition per measure"},
       {"t": "Fresh enough to trust", "at": "fresh enough to trust"}]}]}},

 {"id": "03", "chapter": "Questions and Definitions", "bar": "Questions and definitions", "narration":
  "Our synthetic team has thirty-eight engineers and five supervisors. Workshops produce seven questions. "
  "Engineers ask what's on my list, what's overdue, which statutory tasks are due, how am I doing, and which assets keep failing. "
  "Supervisors ask who's overloaded, and which jobs are about to breach. Anything else waits for version two. "
  "Then the definitions, on one page, before anyone opens Power BI Desktop. Overdue: open, with the target date before today. "
  "First-time fix: no follow-on job, and no repeat on the same asset and problem within fourteen days. "
  "Repeat failure: three or more reactive jobs in ninety days. Breach watch: the next target falls within two hours. "
  "They're the same definitions as episode six.",
  "visual": {"kind": "multi", "scenes": [
     cards("DEMO Property Services (Fictional)", [
       ("85 buildings · 38 engineers · 5 supervisors", "Workshops produce seven questions", "thirty-eight engineers and five supervisors", "navy"),
       ("Engineers ask", "My list · overdue · statutory due · how am I doing · failing assets", "Engineers ask", "blue"),
       ("Supervisors ask", "Who's overloaded · which jobs are about to breach", "Supervisors ask", "blue"),
       ("Everything else", "Waits for version two", "Anything else waits", "amber")], cols=2,
       end="Then the definitions"),
     {"kind": "window", "title": "Measure dictionary (one page, before Power BI Desktop)", "start": "Then the definitions", "rows": [
       {"t": "Overdue", "b": "Open, with the target date before today", "s": "red", "at": "Overdue: open"},
       {"t": "First-time fix", "b": "No follow-on; no repeat on the same asset and problem within 14 days", "s": "green", "at": "First-time fix: no follow-on"},
       {"t": "Repeat failure asset", "b": "Three or more reactive jobs in 90 days", "s": "amber", "at": "Repeat failure: three or more"},
       {"t": "Breach watch", "b": "Next target falls within two hours", "s": "blue", "at": "Breach watch: the next target"}],
      "side": [{"t": "Same as episode 6", "b": "One definition everywhere", "s": "navy", "at": "the same definitions as episode six"}]}]}},

 {"id": "04", "chapter": "Data Route and Refresh Arithmetic", "bar": "Data route and refresh", "narration":
  "The report needs regular job, asset, location and engineer data. "
  "MRI's public G-Cloud listing describes grid exports to CSV and Excel, XML export, and documented web services. "
  "Agree a supported, read-only route with MRI and your own IT team, land the extracts in a staging area, and document who owns it and what happens when it fails. "
  "Now the arithmetic. Microsoft documents up to eight scheduled refreshes a day on shared capacity, and up to forty-eight on Premium, Premium Per User or Fabric capacity. "
  "Two-hourly in working hours is six refreshes: it fits, with two spare. Hourly from seven till six is twelve, and needs the bigger capacity. "
  "A question we often hear: is two-hourly fresh enough? "
  "For planning, yes. For emergencies, no. That's why every page says: use the app for live job updates.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "flow", "heading": "A Supported, Read-Only Route", "end": "Now the arithmetic", "nodes": [
       {"t": "MRI Evolution", "b": "Jobs · assets · locations · engineers", "s": "green", "at": "regular job, asset, location"},
       {"t": "Supported export", "b": "CSV · Excel · XML · web services (G-Cloud listing)", "s": "blue", "at": "grid exports to CSV"},
       {"t": "Staging", "b": "Owner and failure plan documented", "s": "navy", "at": "land the extracts in a staging area"},
       {"t": "Semantic model", "b": "Microsoft Power BI", "s": "amber", "at": "document who owns it"},
       {"t": "Phones", "b": "Engineers and supervisors"}]},
     {"kind": "code2", "heading": "Refresh Arithmetic", "start": "Now the arithmetic", "end": "A question we often hear", "left": {"title": "Shared capacity: up to 8 a day", "rows": [
        {"t": "Two-hourly, working hours", "b": "07:00 · 09:00 · 11:00 · 13:00 · 15:00 · 17:00", "s": "blue", "at": "up to eight scheduled refreshes"},
        {"t": "6 refreshes", "b": "Fits, with two spare", "s": "green", "at": "it fits, with two spare"}]},
      "right": {"title": "Premium, PPU or Fabric: up to 48", "rows": [
        {"t": "Hourly, 07:00 to 18:00", "b": "Every hour on the hour", "s": "blue", "at": "up to forty-eight"},
        {"t": "12 refreshes", "b": "Needs the bigger capacity", "s": "amber", "at": "needs the bigger capacity"}]},
      "note": "Source: Microsoft Learn, data refresh in the Power BI service, accessed 20 December 2026."},
     cards("A Question We Often Hear", [
       ("Is two-hourly fresh enough?", "", "A question we often hear", "amber"),
       ("For planning, yes", "", "For planning, yes", "green"),
       ("For emergencies, no", "Every page: use the app for live job updates", "For emergencies, no", "red")],
       cols=1, start="A question we often hear")]}},

 {"id": "05", "chapter": "A Star-Shaped Model", "bar": "Star schema", "narration":
  "A star-shaped model keeps it fast and easy to maintain. One jobs fact table, one row per job. "
  "Sites, assets, engineers and a calendar around it, each filtering jobs in one direction only. "
  "Bidirectional filters make security and performance much harder to reason about. "
  "Add a one-row table stamped at every refresh, so each page can say how fresh the data is. "
  "And mark the calendar as a date table, with weeks starting on a Monday, because that's how supervisors plan. "
  "We'll test everything against eleven synthetic jobs, frozen at noon on a Wednesday. "
  "Two engineers, a lift with a history, a pump with a repeat call, and one urgent job about to hit its target. "
  "Small enough to check with a pencil, and awkward enough to catch the usual mistakes.",
  "visual": {"kind": "multi", "scenes": [
     cards("The Star", [
       ("Jobs (fact)", "One row per job", "One jobs fact table", "amber"),
       ("Sites · Assets · Engineers · Calendar", "Each filters Jobs in one direction only", "each filtering jobs in one direction only", "blue"),
       ("No bidirectional filters", "Security and performance stay simple", "Bidirectional filters", "red"),
       ("LastRefresh · UserTeam · TeamWeeklySummary", "Freshness stamp, security mapping, team averages", "a one-row table stamped at every refresh", "navy"),
       ("Calendar marked as a date table", "Weeks start on a Monday", "mark the calendar as a date table", "green")], cols=3,
       end="We'll test everything"),
     {"kind": "window", "title": "Synthetic test data: 11 jobs, Wednesday 10 March 2027, 12:00", "start": "We'll test everything", "rows": [
       {"t": "eng01 and eng07", "b": "Two engineers", "s": "blue", "at": "Two engineers"},
       {"t": "A-118 lift", "b": "A history, and a follow-on", "at": "a lift with a history"},
       {"t": "A-301 pump", "b": "A repeat call a week later", "s": "amber", "at": "a pump with a repeat call"},
       {"t": "One urgent job", "b": "About to hit its target", "s": "red", "at": "one urgent job about to hit its target"}],
      "side": [{"t": "Check with a pencil", "b": "Small, but awkward enough", "s": "green", "at": "check with a pencil"}]}]}},

 {"id": "06", "chapter": "DAX, Checked by Hand", "bar": "DAX by hand", "narration":
  "The measures are short. Overdue counts open jobs with a target date before today, ignoring any calendar filter on the page. "
  "Due today, emergency and urgent, and breach watch follow the same pattern. "
  "Response compliance counts only jobs whose target has already passed, so a job that arrived early but isn't due yet doesn't count until its target falls. "
  "First-time fix uses two helper columns: has follow-on, and has repeat within fourteen days. "
  "One technical tip: in those columns, scan named columns, not the whole table. "
  "Two columns that each scan the whole table depend on each other, and you get a circular dependency. "
  "Now the habit that saves you. Before publishing, work the answers out by hand, and compare. "
  "For engineer one: four open jobs, one overdue, one due today. Response compliance: four targets have passed, three were met, seventy-five per cent. "
  "First-time fix: five completed reactive jobs; the pump job had a repeat call a week later, and the lift job needed a follow-on. Three out of five, sixty per cent. "
  "One repeat-failure asset: the lift. One job on breach watch. "
  "A question we often hear: what about time zones? We're in the UK. "
  "In the Power BI service, today and now run on UTC. In summer, a report opened at half past midnight still thinks it's yesterday. "
  "Convert timestamps in staging, and test at midnight and on both clock-change weekends.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "code2", "heading": "DAX Measures (Illustrative)", "end": "Now the habit that saves you", "left": {"title": "Overdue Jobs", "rows": [
        {"t": "CALCULATE ( COUNTROWS ( Jobs ),", "b": "Open jobs", "s": "blue", "at": "Overdue counts open jobs"},
        {"t": "  Jobs[IsCompleted] = FALSE (),", "b": ""},
        {"t": "  Jobs[TargetDate] < _today,", "b": "Target date before today"},
        {"t": "  REMOVEFILTERS ( 'Calendar' ) )", "b": "Ignore the page's calendar filter", "s": "amber", "at": "ignoring any calendar filter"}]},
      "right": {"title": "Response Compliance % and helper columns", "rows": [
        {"t": "DIVIDE ( _met, _due )", "b": "_due: only targets already passed", "s": "blue", "at": "Response compliance counts only jobs"},
        {"t": "Has Follow-on · Has Repeat 14d", "b": "Helper columns for first-time fix", "s": "navy", "at": "two helper columns"},
        {"t": "ALL ( Jobs[JobRef], Jobs[AssetKey], ... )", "b": "Scan named columns, not the whole table", "s": "green", "at": "scan named columns"},
        {"t": "ALL ( Jobs ) in both columns", "b": "Circular dependency", "s": "red", "at": "circular dependency"}]}},
     {"kind": "window", "title": "Validation table, eng01 (synthetic)", "start": "Now the habit that saves you", "end": "A question we often hear", "rows": [
       {"t": "Open 4 · Overdue 1 · Due today 1", "b": "Emergency and urgent 1", "s": "blue", "at": "four open jobs"},
       {"t": "Response compliance: 3 ÷ 4 = 75.0%", "b": "Four targets passed, three met", "s": "green", "at": "seventy-five per cent"},
       {"t": "First-time fix: 3 ÷ 5 = 60.0%", "b": "Pump repeat a week later; lift needed a follow-on", "s": "amber", "at": "Three out of five"},
       {"t": "Repeat failure assets 1 · Breach watch 1", "b": "The lift; one urgent job", "s": "navy", "at": "One repeat-failure asset"}],
      "side": [{"t": "Work it out by hand", "b": "Before publishing, then compare", "s": "green", "at": "work the answers out by hand"}]},
     cards("A Question We Often Hear", [
       ("What about time zones? We're in the UK.", "", "A question we often hear", "amber"),
       ("TODAY and NOW run on UTC", "In the Power BI service: half past midnight in summer is still yesterday", "today and now run on UTC", "red"),
       ("Convert in staging", "Test at midnight and on both clock-change weekends", "Convert timestamps in staging", "green")],
       cols=1, start="A question we often hear")]}},

 {"id": "07", "chapter": "Row-Level Security", "bar": "Row-level security", "narration":
  "Microsoft Power BI's row-level security restricts what each user sees. "
  "Dynamic security with the user principal name, which Microsoft calls the most common approach, filters the engineers table to the person signed in, "
  "and the relationship carries that filter to their jobs. Supervisors are filtered by the supervisor column instead. "
  "Test every role with view as role before publishing. Engineer seven should see one job. Their supervisor should see five open jobs across the team. "
  "And read this line twice. Row-level security applies to viewers only. "
  "In one synthetic case, a team added all forty-three users as workspace members \"to make access easier\", and every engineer could see everyone's performance. "
  "Distribute through an app, as viewers, and keep the workspace for the people who build and maintain the report. "
  "A question we often hear: but engineers asked to see the team average. Doesn't security hide it? "
  "It does, if you calculate it from secured rows. Use a small pre-aggregated table of team figures, secured by team, so engineers see the team average and never a named colleague.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "code2", "heading": "Dynamic Row-Level Security", "end": "And read this line twice", "left": {"title": "Role: Engineer", "rows": [
        {"t": "[UPN] = USERPRINCIPALNAME ()", "b": "On the Engineers table", "s": "blue", "at": "the user principal name"},
        {"t": "Engineers filters Jobs", "b": "The relationship carries the filter", "s": "navy", "at": "the relationship carries that filter"},
        {"t": "eng07 sees 1 job · eng01 sees 10", "b": "Tested with view as role", "s": "green", "at": "Engineer seven should see one job"}]},
      "right": {"title": "Role: Supervisor", "rows": [
        {"t": "[SupervisorUPN] = USERPRINCIPALNAME ()", "b": "The supervisor column", "s": "blue", "at": "Supervisors are filtered by the supervisor column"},
        {"t": "View as role", "b": "Every role, before publishing", "s": "amber", "at": "Test every role with view as role"},
        {"t": "sup01 sees 5 open jobs", "b": "Across the team", "s": "green", "at": "five open jobs across the team"}]}},
     cards("Viewers Only", [
       ("RLS applies to viewers only", "Not to workspace Admin, Member or Contributor roles (Microsoft Learn)", "Row-level security applies to viewers only", "amber"),
       ("43 users as workspace members", "Everyone could see everyone's performance", "forty-three users as workspace members", "red"),
       ("Distribute through an app", "As viewers; the workspace is for builders", "Distribute through an app", "green")],
       start="And read this line twice", end="A question we often hear"),
     cards("A Question We Often Hear", [
       ("Engineers asked to see the team average. Doesn't security hide it?", "", "A question we often hear", "amber"),
       ("A pre-aggregated team table", "Secured by team: the average, never a named colleague", "a small pre-aggregated table", "green")],
       cols=1, start="A question we often hear")]}},

 {"id": "08", "chapter": "Pages for the Phone", "bar": "Pages for the phone", "narration":
  "Microsoft's guidance for mobile layouts is clear. Put the most important visuals at the top. "
  "Don't place visuals side by side, except cards, KPIs and buttons. Keep fonts at nine points or larger, and drop gridlines and legends that add nothing. "
  "Four pages for engineers: my work today, my statutory PPM, my performance, and repeat failures. Two more for supervisors: team workload, and breach watch. "
  "Each page is built in the mobile layout at the same time as the desktop one, not squeezed afterwards. "
  "On the today page, the job list is sorted by priority, then by target time, and each row shows the site, the room and the asset. "
  "One small touch engineers loved in the pilot: tapping the address opens their maps app.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "window", "title": "My Work Today (phone layout, synthetic)", "end": "Four pages for engineers", "rows": [
       {"t": "Data as of 10 Mar 2027 11:05 UTC", "b": "Use the app for live job updates", "s": "amber"},
       {"t": "Due today 1 · Overdue 1 · Emergency and urgent 1", "b": "Cards at the top", "s": "blue", "at": "most important visuals at the top"},
       {"t": "No side-by-side visuals", "b": "Except cards, KPIs and buttons", "at": "Don't place visuals side by side"},
       {"t": "Fonts 9 pt or larger", "b": "No gridlines or legends that add nothing", "s": "green", "at": "nine points or larger"}],
      "side": [{"t": "Microsoft guidance", "b": "Mobile-optimised report layouts", "s": "navy", "at": "Microsoft's guidance for mobile layouts"}]},
     cards("Six Pages", [
       ("My Work Today", "Sorted by priority, then target time", "my work today", "blue"),
       ("My Statutory PPM", "", "my statutory PPM", "blue"),
       ("My Performance", "", "my performance", "blue"),
       ("Repeat Failures", "", "repeat failures", "blue"),
       ("Team Workload", "Supervisors", "team workload", "navy"),
       ("Breach Watch", "Supervisors", "and breach watch", "navy")], cols=3,
       start="Four pages for engineers", note="Built in the mobile layout from the start; the address opens the maps app.")]}},

 {"id": "09", "chapter": "Pilot, Pitfalls and Checklist", "bar": "Pilot and checklist", "narration":
  "A four-week pilot with one supervisor and eight engineers. Seven of eight opened the today page every morning. "
  "The performance page caused anxiety, so team averages were added, and everyone agreed it's for coaching, not discipline. "
  "After eight weeks across the team, in this synthetic example, real-time status updates rose from sixty-eight to eighty-three per cent. "
  "That's the real prize, because it improves every SLA report, not just this one. "
  "Built-in options evaluated. Questions and definitions first. Read-only route documented. Refresh within capacity. "
  "Star schema, one-way filters. Measures validated by hand. Time zones tested. Roles tested, viewers only. Phone layout on every page. "
  "And success measures agreed before launch, checked again after eight weeks. "
  "If you do one thing, keep the validation table, and run it after every change.",
  "visual": {"kind": "multi", "scenes": [
     cards("Pilot Results (Synthetic)", [
       ("7 of 8 engineers", "Opened the today page every morning", "Seven of eight", "green"),
       ("Team averages added", "Coaching, not discipline", "team averages were added", "amber"),
       ("68% to 83%", "Real-time status updates after eight weeks", "from sixty-eight to eighty-three", "green"),
       ("The real prize", "Improves every SLA report", "That's the real prize", "blue")], cols=2,
       end="Built-in options evaluated"),
     {"kind": "check", "heading": "The Dashboard Checklist", "start": "Built-in options evaluated", "items": [
       {"t": "Built-in options evaluated", "at": "Built-in options evaluated"},
       {"t": "Questions and definitions first", "at": "Questions and definitions first"},
       {"t": "Read-only route documented", "at": "Read-only route documented"},
       {"t": "Refresh within capacity", "at": "Refresh within capacity"},
       {"t": "Star schema, one-way filters", "at": "Star schema"},
       {"t": "Measures validated by hand", "at": "Measures validated by hand"},
       {"t": "Time zones tested", "at": "Time zones tested"},
       {"t": "Roles tested, viewers only", "at": "Roles tested"},
       {"t": "Phone layout on every page", "at": "Phone layout on every page"},
       {"t": "Success measures agreed before launch", "at": "success measures agreed"},
       {"t": "Keep the validation table; run it after every change", "s": "blue", "at": "keep the validation table"}]}]}},

 {"id": "10", "chapter": "Three Takeaways", "bar": "Takeaways", "narration":
  "Definitions before visuals. Validate your DAX by hand. Viewers only, and every role tested. "
  "The voice in this video is synthetic, and all data and figures are invented.",
  "visual": {"kind": "check", "heading": "Three Takeaways", "items": [
     {"t": "Definitions before visuals", "at": "Definitions before visuals"},
     {"t": "Validate DAX by hand", "at": "Validate your DAX by hand"},
     {"t": "Viewers only, every role tested", "at": "Viewers only, and every role tested"}]}},

 end_sec("EVO", 8, "with the data model, every measure in DAX and the validation table"),
]
