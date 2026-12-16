# MRI Evolution Deep Dives, Episode 8: A Microsoft Power BI Technician Dashboard for MRI Evolution Users.
# Source of truth: scaitechs.com articles "Mobile Working With MRI Evolution Go and a Microsoft Power BI Technician Dashboard" (dashboard part) and
# "Illustrative Scenario: Designing a Microsoft Power BI Technician Dashboard Alongside MRI Evolution Go". Synthetic examples only.
from series_cafm_extra import ep_meta, title_sec, end_sec

EP = ep_meta("EVO", 8, "Articles on the Microsoft Power BI technician dashboard alongside MRI Evolution Go (scaitechs.com, Insights)", version="1.2")
EP["summary"] = "Designing a read-only, mobile-optimised Microsoft Power BI dashboard for technicians and supervisors who use MRI Evolution: questions, definitions, data route, pages, row-level security, pilot and measures."
EP["article_url"] = "https://www.scaitechs.com/insights-scenario-technician-power-bi-dashboard"
EP["tags"] = "#PowerBI #MRIEvolution #FieldService #Dashboard #CAFM #FacilitiesManagement"
EP["sections"] = [
 title_sec("EVO", 8),

 {"id": "01", "chapter": "Principles", "narration":
  "A technician dashboard sits alongside the mobile app, not instead of it. The app is where jobs are received, updated and completed. The dashboard helps people see their workload and performance at a glance. "
  "Five principles. Read-only: it never writes back to MRI Evolution. Personal by default: each engineer sees their own work first, supervisors their team. "
  "Few visuals, clear numbers: Microsoft's guidance on mobile-optimised reports recommends the most important content at the top, and only cards and KPIs side by side. "
  "One definition per measure, matching client reporting. And fresh enough to trust, with the last refresh time shown clearly.",
  "visual": {"kind": "cards", "heading": "Five principles", "cols": 3, "items": [
     {"t": "Read-only", "b": "Never writes back", "s": "blue", "at": "Read-only"},
     {"t": "Personal by default", "b": "My work first, team for supervisors", "at": "Personal by default"},
     {"t": "Few visuals", "b": "Key content at the top", "at": "Few visuals, clear numbers"},
     {"t": "One definition", "b": "Matches client reporting", "s": "amber", "at": "One definition per measure"},
     {"t": "Fresh enough", "b": "Last refresh time shown", "s": "green", "at": "fresh enough to trust"}]}},

 {"id": "02", "chapter": "Questions and Definitions", "bar": "Questions and definitions", "narration":
  "Start from the questions. In our synthetic example, a fictional team of 38 engineers and 5 supervisors runs workshops. Engineers ask what is on my list, what is overdue, which statutory tasks are due, and how am I doing. "
  "Supervisors ask who is overloaded, which jobs are about to breach SLA, and which assets keep failing. Anything not on the list stays out of version one. "
  "Then write a one-page definitions sheet before building. Overdue: not completed, with the target date before today. Met response: arrived on or before the target. "
  "First-time fix: completed on the first visit, with no follow-on job within 14 days. Repeat failure: three or more reactive jobs on an asset in 90 days.",
  "visual": {"kind": "window", "title": "Definitions sheet (synthetic)", "rows": [
     {"t": "Overdue", "b": "Not completed and target date before today", "at": "Overdue: not completed"},
     {"t": "Met Response", "b": "Arrived on or before the response target", "at": "Met response"},
     {"t": "First-Time Fix", "b": "First visit, no follow-on within 14 days", "at": "First-time fix: completed"},
     {"t": "Repeat Failure", "b": "Three or more reactive jobs in 90 days", "at": "Repeat failure"}],
     "side": [{"t": "Questions first", "b": "Anything not asked stays out of version one", "s": "navy", "at": "stays out of version one"}],
     "note": "Mock-up, synthetic"}},

 {"id": "03", "chapter": "Data Route and Model", "bar": "Data and model", "narration":
  "The dashboard needs a regular, supported feed of job, schedule, asset, location and engineer data. Public material describes exports, imports and documented web services. "
  "Agree the route with MRI and your own IT team, keep it read-only, and document it. In the example, it refreshes every two hours during working hours. "
  "A star-shaped model keeps it fast: a jobs fact table, with sites and locations, assets, engineers and a calendar as dimensions.",
  "visual": {"kind": "flow", "heading": "Data route and model", "nodes": [
     {"t": "MRI Evolution", "b": "Supported, read-only route", "at": "a regular, supported feed"},
     {"t": "Agreed and documented", "b": "With MRI and IT · every two hours", "s": "amber", "at": "Agree the route"},
     {"t": "Star model", "b": "Jobs fact · sites · assets · engineers · calendar", "s": "blue", "at": "A star-shaped model"}]}},

 {"id": "04", "chapter": "Pages for the Phone", "bar": "Pages", "narration":
  "Design each page for the phone first. Page one, my work today: cards for due today, overdue, and emergency and urgent jobs open, then a job list ordered by priority and due time. "
  "Page two, my statutory PPM: due this month, completed and overdue, with a traffic-light table by site and discipline. "
  "Page three, my performance: response and fix compliance over four and twelve weeks, first-time fix, and jobs completed per week. "
  "Page four, repeat failures at my sites. Supervisors get the same pages for their team, plus a workload balance view and a breach watch list of jobs close to their SLA target.",
  "visual": {"kind": "cards", "heading": "Four pages, phone first", "cols": 2, "items": [
     {"t": "My Work Today", "b": "Due · overdue · urgent · job list", "s": "blue", "at": "Page one, my work today"},
     {"t": "My Statutory PPM", "b": "Due · completed · overdue · traffic lights", "at": "Page two, my statutory PPM"},
     {"t": "My Performance", "b": "Response · fix · first-time fix", "at": "Page three, my performance"},
     {"t": "Repeat Failures", "b": "Assets at my sites", "at": "Page four, repeat failures"}],
     "note": "Supervisors: team filter, workload balance and breach watch"}},

 {"id": "05", "chapter": "Security, Pilot and Measures", "bar": "Security and pilot", "narration":
  "Microsoft Power BI supports row-level security, so each user only sees the rows they are entitled to. Filter by the signed-in user mapped to an engineer or team, and test every role with view as role before publishing. "
  "In the synthetic pilot, the today page was used every morning by seven of eight engineers. The performance page caused some anxiety, so the team added team averages and agreed to use it for coaching, not discipline. "
  "Two-hour refresh suited planning but not emergencies, so the app stays the source for live updates. "
  "Measure after eight weeks: weekly use, overdue jobs, statuses updated on site in real time, and supervisor time saved in briefings.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "cards", "heading": "Row-level security", "end": "In the synthetic pilot", "items": [
       {"t": "Filter by signed-in user", "b": "Mapped to engineer or team", "s": "blue", "at": "Filter by the signed-in user"},
       {"t": "Test every role", "b": "View as role, before publishing", "s": "amber", "at": "test every role"}]},
     {"kind": "cards", "heading": "Pilot lessons (synthetic)", "start": "In the synthetic pilot", "items": [
       {"t": "7 of 8 daily", "b": "Today page every morning", "s": "green", "at": "seven of eight engineers"},
       {"t": "Coaching, not discipline", "b": "Team averages added", "s": "amber", "at": "coaching, not discipline"},
       {"t": "App for live updates", "b": "Refresh suits planning", "s": "blue", "at": "the app stays the source"}]}]}},

 end_sec("EVO", 8),
]
