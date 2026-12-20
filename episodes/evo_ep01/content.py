# MRI Evolution Deep Dives, Episode 1: What Changes in MRI Evolution v7. Narration = captions.
# Source: EVO Episode 1 article v2.0 'What Changes in MRI Evolution v7: A Practical Upgrade and Readiness Guide' and long-video script v2.0 (scaitechs.com, Insights).
# Presenter-free narration; challenger questions are spoken by the narrator and shown as a card. Only what MRI Software has published
# publicly; our own views are labelled as inference. Synthetic examples only.
from series_cafm_extra import ep_meta, title_sec, end_sec


def cards(heading, items, cols=None, **k):
    v = {"kind": "cards", "heading": heading, "items": [dict(zip(("t", "b", "at", "s"), it)) for it in items]}
    for it in v["items"]:
        for key in ("b", "at", "s"):
            if it.get(key) in (None, ""):
                it.pop(key, None)
    if cols:
        v["cols"] = cols
    v.update(k)
    return v


def q(text, extra=(), anchor="A question we often hear"):
    return cards("A Question We Often Hear", [(text, "", anchor, "amber")] + list(extra), cols=1, start=anchor)


EP = ep_meta("EVO", 1, "EVO Episode 1 article v2.0 'What Changes in MRI Evolution v7: A Practical Upgrade and Readiness Guide' "
                       "and long-video script v2.0 (scaitechs.com, Insights)", version="2.0", narration="2.0")
EP["date"] = "20 December 2026"
EP["summary"] = ("A practical readiness guide to MRI Evolution v7: what MRI Software has said publicly, who feels the change, "
                 "a configuration inventory, journey tests, baseline counts, a measure dictionary for dashboards and AI, "
                 "piloting connected modules, and a readiness checklist.")
EP["article_url"] = "https://www.scaitechs.com/insights-mri-evolution-v7-whats-new"
EP["tags"] = "#MRIEvolution #CAFM #FacilitiesManagement #CAFMUpgrade #PowerBI"
EP["sections"] = [
 title_sec("EVO", 1),

 {"id": "01", "chapter": "Why Upgrades Hurt After the Weekend", "bar": "After the weekend", "narration":
  "Here's a pattern you may recognise. The upgrade weekend goes well. The following fortnight doesn't. "
  "A saved filter behaves differently, a Monday report doesn't arrive, and a new dashboard disagrees with the number in the grid. "
  "None of those is a disaster on its own. Together, they cost trust in the new release before anyone has used the new features. "
  "The cure is simple and slightly boring. Know what you have. Know what changes. Test the journeys that run the business. "
  "And compare numbers before and after. That's the method for the next thirteen minutes. "
  "A question we often hear: isn't this just a vendor upgrade? Doesn't MRI do the work? "
  "The vendor upgrades the software. Only you know your configuration, your reports and your users. That part is yours, whoever runs the upgrade.",
  "visual": {"kind": "multi", "scenes": [
     cards("The Fortnight After the Upgrade", [
       ("A saved filter", "Behaves differently", "A saved filter behaves differently", "amber"),
       ("A Monday report", "Doesn't arrive", "a Monday report doesn't arrive", "amber"),
       ("A new dashboard", "Disagrees with the number in the grid", "a new dashboard disagrees", "red")], end="The cure is simple"),
     cards("The Cure: Simple and Slightly Boring", [
       ("Know what you have", "", "Know what you have", "blue"),
       ("Know what changes", "", "Know what changes", "blue"),
       ("Test the journeys", "That run the business", "Test the journeys", "navy"),
       ("Compare numbers", "Before and after", "compare numbers before and after", "green")], cols=4,
       start="The cure is simple", end="A question we often hear"),
     q("Isn't this just a vendor upgrade? Doesn't MRI do the work?", [
       ("The software is the vendor's part", "Your configuration, reports and users are yours", "Only you know your configuration", "green")])]}},

 {"id": "02", "chapter": "What MRI Software Has Said Publicly", "bar": "The announcement", "narration":
  "MRI Software published a blog post on 31 March 2026, describing version 7 as a release about improved customisation, "
  "intuitive navigation and integrations to the wider ecosystem. The post groups the changes into four areas. "
  "First, look, feel and navigation: a modernised interface with simplified branding, a new navigation menu, self-paced tutorials, "
  "and in-app notifications for releases and what's new videos. "
  "Second, connected modules: Energy Management, Footfall Analytics and an IoT Hub, with starter packs arranged through an account manager. "
  "Third, insight and AI assistance: MRI Agora Insights dashboards, and MRI Agora Assistant, which MRI describes as an intelligent helpdesk "
  "that answers queries, supports data insights and automates everyday tasks. "
  "Fourth, three named modules: Reach Dashboard, Time Sheets and Customer Satisfaction, named without much detail. "
  "Just as useful is what the post doesn't cover: hosting, architecture, mobile apps, upgrade steps and licensing. "
  "Our rule is simple. If a planning decision depends on a detail that isn't in your licensed release notes, ask MRI in writing before you commit a date.",
  "visual": {"kind": "multi", "scenes": [
     cards("Four Areas of Change", [
       ("1. Look, feel and navigation", "Modernised interface · new menu · tutorials · in-app notifications", "First, look, feel and navigation", "blue"),
       ("2. Connected modules", "Energy Management · Footfall Analytics · IoT Hub", "Second, connected modules", "navy"),
       ("3. Insight and AI assistance", "MRI Agora Insights · MRI Agora Assistant", "Third, insight and AI assistance", "navy"),
       ("4. Named modules", "Reach Dashboard · Time Sheets · Customer Satisfaction", "Fourth, three named modules")], cols=2,
       end="Just as useful", note="MRI Software blog, 31 March 2026. Accessed 20 December 2026."),
     cards("Not in the Post", [
       ("Hosting and architecture", "", "hosting, architecture", "amber"),
       ("Mobile apps, upgrade steps, licensing", "", "mobile apps, upgrade steps and licensing", "amber"),
       ("Ask MRI in writing", "Before you commit a date", "ask MRI in writing", "green")], start="Just as useful")]}},

 {"id": "03", "chapter": "Who Feels What", "bar": "Who feels what", "narration":
  "Before planning tests, map the change to the people who'll feel it. "
  "Helpdesk operators feel a new menu first, because they log calls all day and rely on muscle memory. "
  "PPM planners worry about saved views and filters. Engineers on mobile may notice little on day one, but confirm app compatibility with MRI for your release. "
  "CAFM administrators carry the configuration, permissions and integrations. FM managers get the new dashboards, and the questions that come with them. "
  "Portal users see the look and feel change. And finance notices first if an export or invoice template changes. "
  "A question we often hear: so who do we train first? "
  "The heaviest users, hands-on, before go-live. Managers can learn dashboards in a meeting. "
  "A helpdesk operator needs to log ten real call types on the new screens before Monday morning.",
  "visual": {"kind": "multi", "scenes": [
     cards("Impact Map", [
       ("Helpdesk operator", "New menu, muscle memory", "Helpdesk operators feel a new menu first", "red"),
       ("PPM planner", "Saved views and filters", "PPM planners worry", "amber"),
       ("Engineer", "Confirm app compatibility", "Engineers on mobile", "green"),
       ("CAFM administrator", "Configuration · permissions · integrations", "CAFM administrators carry", "amber"),
       ("FM manager", "New dashboards and questions", "FM managers get the new dashboards", "amber"),
       ("Portal user", "Look and feel", "Portal users see", "green"),
       ("Finance", "Exports and invoice templates", "finance notices first", "amber")], cols=4, end="A question we often hear"),
     q("So who do we train first?", [
       ("The heaviest users, hands-on, before go-live", "Ten real call types on the new screens before Monday", "The heaviest users, hands-on", "green")])]}},

 {"id": "04", "chapter": "Know What You Have", "bar": "Configuration inventory", "narration":
  "Most upgrade surprises come from configuration nobody remembered. So build an inventory before you test. "
  "User-defined fields. Screen and grid layouts, with saved filters. Reports and their schedules. Notifications and emails. Workflows and escalations. "
  "Integrations, web services, scheduled imports and exports. Security and data segregation rules. Mobile configuration. The portal. "
  "And lock and status settings, because they protect compliance. "
  "Give every object a stable identifier, a named owner, and a status: keep, retire, rebuild, or test only. "
  "The retire column is the hidden win. Every report nobody opens is a report you don't need to test. "
  "A question we often hear: isn't an inventory a big job on a mature system? "
  "It's a few days for most teams, and it pays back in every test cycle. Start with what leaves the system: reports, exports, emails and integrations. "
  "Those are the failures outsiders notice first.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "code2", "heading": "Configuration Inventory", "end": "A question we often hear",
      "left": {"title": "What to list (before you test)", "rows": [
        {"t": "User-defined fields · layouts · saved filters", "at": "User-defined fields"},
        {"t": "Reports and schedules · notifications", "at": "Reports and their schedules"},
        {"t": "Workflows and escalations", "at": "Workflows and escalations"},
        {"t": "Integrations · web services · imports and exports", "s": "amber", "at": "Integrations, web services"},
        {"t": "Security, segregation · mobile · portal · lock and status", "s": "blue", "at": "Security and data segregation rules"}]},
      "right": {"title": "Identifier · owner · status", "rows": [
        {"t": "CFG-RPT-014", "b": "Owner: reporting lead · KEEP", "at": "a stable identifier"},
        {"t": "CFG-INT-003", "b": "Owner: CAFM administrator · TEST-ONLY", "at": "a named owner"},
        {"t": "CFG-UDF-021", "b": "Owner: helpdesk lead · REBUILD", "at": "keep, retire, rebuild, or test only"},
        {"t": "RETIRE", "b": "Every report nobody opens is one less to test", "s": "green", "at": "The retire column is the hidden win"}]},
      "note": "Synthetic identifiers"},
     q("Isn't an inventory a big job on a mature system?", [
       ("A few days, paid back in every test cycle", "Start with reports, exports, emails and integrations", "Start with what leaves the system", "green")])]}},

 {"id": "05", "chapter": "Test Journeys, Not Screens", "bar": "Journey tests", "narration":
  "A screen test proves that pages open. A journey test proves that work flows. That difference decides how your first week goes. "
  "Seven journeys cover most of the business. A reactive call from logging to closure on mobile. A PPM planning cycle from dormant to issued. "
  "The statutory compliance view. A portal request. An integration round trip. An asset replaced at the point of work. "
  "And a permissions check, where a user from one contract must see only that contract's data. "
  "Here's one worked test case. Log a priority two call out of hours against a test location. Check the SLA targets. "
  "Push it to mobile, attend, add a reading, complete with a photo, and close it. "
  "The expected result is the same SLA outcome as today, for the same calendar. "
  "Use a clearly named test site, with a double Z prefix, so test data never mixes with real records. "
  "And run three cycles. The first finds the problems. The second proves the fixes. The third proves the timing.",
  "visual": {"kind": "multi", "scenes": [
     cards("Seven Journeys", [
       ("J1 Reactive call to closure", "", "A reactive call from logging to closure", "blue"),
       ("J2 PPM planning cycle", "Dormant to issued", "A PPM planning cycle", "blue"),
       ("J3 Statutory compliance view", "", "The statutory compliance view", "navy"),
       ("J4 Portal request", "", "A portal request"),
       ("J5 Integration round trip", "", "An integration round trip"),
       ("J6 Asset change at point of work", "", "An asset replaced at the point of work"),
       ("J7 Permissions and segregation", "One contract sees only its data", "a permissions check", "amber")], cols=4,
       end="Here's one worked test case"),
     {"kind": "window", "title": "J1-03 Reactive call, priority 2, out of hours (synthetic)", "start": "Here's one worked test case",
      "end": "Use a clearly named test site", "rows": [
       {"t": "Log", "b": "Priority two call, out of hours, against a test location", "at": "Log a priority two call"},
       {"t": "Check", "b": "SLA targets", "at": "Check the SLA targets"},
       {"t": "Mobile", "b": "Attend · add a reading · complete with a photo · close", "at": "Push it to mobile"},
       {"t": "Expected", "b": "SLA outcome identical to the current version, same calendar", "s": "green", "at": "The expected result"}],
      "side": [{"t": "A journey test", "b": "Proves that work flows", "s": "green", "at": "A journey test proves"}]},
     cards("Test Site and Cycles", [
       ("ZZ-TEST BLDG 01", "Test data never mixes with real records", "a double Z prefix", "amber"),
       ("T1 Find", "The problems", "The first finds the problems", "blue"),
       ("T2 Fix", "Prove the fixes", "The second proves the fixes", "navy"),
       ("T3 Time", "Prove the timing", "The third proves the timing", "green")], cols=4, start="Use a clearly named test site")]}},

 {"id": "06", "chapter": "Baseline Counts", "bar": "Baseline counts", "narration":
  "Take a set of counts immediately before the upgrade and repeat them immediately after. "
  "Open reactive tasks by status. Dormant PPMs for the next ninety days. Active assets by site. Active locations. Live users by role. "
  "In this synthetic example, two numbers moved. Twenty-five dormant PPM records were rebuilt after a contract setting was re-saved during testing. "
  "Three user accounts were disabled by an account review the same day. Both differences were explained, checked and accepted by a named owner. "
  "A question we often hear: so everything has to match exactly? "
  "No. Every difference has to be explained. A difference with a written reason and an owner is fine. "
  "A difference nobody can explain is a defect until proven otherwise.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "window", "title": "Before and after the upgrade (synthetic)", "end": "A question we often hear", "rows": [
       {"t": "Open reactive tasks by status", "b": "Before = after", "s": "green", "at": "Open reactive tasks by status"},
       {"t": "Dormant PPMs, next 90 days", "b": "Difference 25: rebuilt after a contract setting was re-saved", "s": "amber", "at": "Twenty-five dormant PPM records"},
       {"t": "Active assets by site · active locations", "b": "Before = after", "s": "green", "at": "Active assets by site"},
       {"t": "Live users by role", "b": "Difference 3: disabled by an account review", "s": "amber", "at": "Three user accounts were disabled"}],
      "side": [{"t": "Count before", "b": "Immediately before", "at": "Take a set of counts"},
               {"t": "Explained and accepted", "b": "By a named owner", "s": "green", "at": "Both differences were explained"}]},
     q("So everything has to match exactly?", [
       ("No: every difference has to be explained", "A written reason and an owner", "Every difference has to be explained", "green"),
       ("Unexplained = a defect", "Until proven otherwise", "A difference nobody can explain", "red")])]}},

 {"id": "07", "chapter": "Dashboards, AI and Definitions", "bar": "Dashboards and AI", "narration":
  "Dashboards and an AI assistant will attract senior attention. Both depend on the quality and consistency of the underlying data. "
  "Our inference, not MRI's statement: an assistant can only be as reliable as the records it reads. "
  "So write a measure dictionary first. Attended on time and completed on time are two different measures. "
  "Decide whether a dropped PPM counts against compliance. Decide whether suspended PPMs are in or out. "
  "Then hold every dashboard, report and answer to the same definitions. "
  "In one synthetic example, a property management firm saw a new dashboard report compliance several points higher than its monthly report. "
  "Both were right. One excluded suspended PPMs; the other counted them as missed. One line in the dictionary settled it. "
  "Then run the twenty questions test. Write down the questions managers really ask, and answer each one three ways: "
  "the grid with filters, the dashboard, and the assistant if you're licensed for it. "
  "Where two disagree, it's usually a filter or a definition. Find it before a director does. "
  "And if you also report in Microsoft Power BI, the same dictionary applies there.",
  "visual": {"kind": "multi", "scenes": [
     cards("Measure Dictionary", [
       ("Inference", "An assistant is only as reliable as the records it reads", "Our inference", "amber"),
       ("Attended on time", "Not the same as completed on time", "Attended on time and completed on time", "blue"),
       ("Dropped PPMs", "Count against compliance?", "a dropped PPM counts", "navy"),
       ("Suspended PPMs", "In or out?", "suspended PPMs are in or out", "navy"),
       ("One set of definitions", "Every dashboard, report and answer", "hold every dashboard", "green")], cols=3,
       end="In one synthetic example"),
     cards("Synthetic: A Property Management Firm", [
       ("Dashboard compliance several points higher", "Than the monthly report", "a property management firm", "amber"),
       ("Both were right", "One excluded suspended PPMs; the other counted them as missed", "Both were right", "navy"),
       ("One line in the dictionary", "Settled it", "One line in the dictionary", "green")],
       start="In one synthetic example", end="Then run the twenty questions test"),
     cards("The Twenty Questions Test", [
       ("Grid with filters", "", "the grid with filters", "blue"),
       ("Dashboard", "", "the dashboard, and", "blue"),
       ("Assistant", "If licensed", "the assistant if you're licensed", "navy"),
       ("Disagreement?", "Usually a filter or a definition", "it's usually a filter or a definition", "amber")], cols=4,
       start="Then run the twenty questions test", note="The same dictionary applies in Microsoft Power BI")]}},

 {"id": "08", "chapter": "Connected Modules: Pilot Before Scale", "bar": "Connected modules", "narration":
  "Energy, footfall and IoT data can drive real maintenance decisions. Before switching anything on, answer five questions. "
  "Where will the data attach in your hierarchy and register? Who owns the thresholds? How many tasks will it create? "
  "What happens when a feed goes silent? And, for service providers, does sensor-driven work count against contractual response times? "
  "Tie every device to the hierarchy through its identifier: site, building, location number, device type and a sequence. "
  "Keep a mapping table under the administrator's control, so the link survives when a sensor is replaced. "
  "A question we often hear: what happens if we just switch it on everywhere? "
  "In one synthetic example, a retail chain piloted temperature sensors in twelve stores with default thresholds. "
  "Within a week, chiller cabinets briefly warming during deliveries had filled the helpdesk queue. "
  "A threshold owner, a short delay before a reading counts as a breach, and a weekly false-positive review fixed it. "
  "A pilot is for tuning rules, not for proving the technology works.",
  "visual": {"kind": "multi", "scenes": [
     cards("Five Questions Before Switching On", [
       ("Where will it attach?", "Hierarchy and register", "Where will the data attach", "blue"),
       ("Who owns thresholds?", "", "Who owns the thresholds", "navy"),
       ("How many tasks?", "", "How many tasks will it create", "amber"),
       ("What if it stops?", "A silent feed", "What happens when a feed goes silent", "amber"),
       ("Does it count against SLAs?", "Contractual response times", "contractual response times", "red")], cols=3,
       end="Tie every device"),
     {"kind": "window", "title": "Device identifiers (synthetic)", "start": "Tie every device", "end": "A question we often hear", "rows": [
       {"t": "NMC-B02-01.014-TEMP-01", "b": "Site · building · location number · device type · sequence", "s": "blue", "at": "site, building, location number"},
       {"t": "NMC-B02-PLANT-ELEC-M01", "b": "A plant-room electricity meter", "at": "device type and a sequence"},
       {"t": "Mapping table", "b": "Under the administrator's control", "s": "green", "at": "Keep a mapping table"}],
      "side": [{"t": "Sensor replaced?", "b": "The link survives", "s": "green", "at": "the link survives"}]},
     q("What happens if we just switch it on everywhere?", [
       ("Synthetic: a retail chain", "Twelve stores, default thresholds, a flooded helpdesk queue", "a retail chain", "red"),
       ("The fix", "Threshold owner · short delay · weekly false-positive review", "A threshold owner", "green")])]}},

 {"id": "09", "chapter": "The Readiness Checklist", "bar": "Checklist", "narration":
  "Let's bring it together. Here's the checklist we'd want signed before the upgrade date is fixed. "
  "Release notes for your exact version and edition read and summarised. Configuration inventory complete, with owners and a retire list. "
  "Journey tests agreed. Measure dictionary signed off. Baseline counts rehearsed. Heavy users trained first, hands-on. "
  "Questions sent to MRI in writing. After go-live: counts repeated and every difference explained, floor walkers on the helpdesk, "
  "and connected modules piloted one at a time. "
  "A question we often hear: if I could only do one thing? "
  "Reconcile. Count before, count after, and explain every difference. It's the cheapest insurance in any upgrade.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "check", "heading": "Readiness Checklist", "end": "A question we often hear", "items": [
       {"t": "Release notes read and summarised", "at": "Release notes for your exact version"},
       {"t": "Configuration inventory, owners, retire list", "at": "Configuration inventory complete"},
       {"t": "Journey tests agreed", "at": "Journey tests agreed"},
       {"t": "Measure dictionary signed off", "at": "Measure dictionary signed off"},
       {"t": "Baseline counts rehearsed", "at": "Baseline counts rehearsed"},
       {"t": "Heavy users trained first", "at": "Heavy users trained first"},
       {"t": "Questions sent to MRI in writing", "at": "Questions sent to MRI in writing"},
       {"t": "After go-live: recount, floor walkers, pilots", "at": "After go-live"}]},
     q("If I could only do one thing?", [
       ("Reconcile", "Count before, count after, explain every difference", "Reconcile. Count before", "green")])]}},

 {"id": "10", "chapter": "Three Takeaways", "bar": "Takeaways", "narration":
  "Three ideas to take away from this episode. Know what you have. Test journeys, not screens. "
  "And agree definitions before anyone presents a dashboard. "
  "The voice in this video is synthetic, and every example is invented.",
  "visual": {"kind": "check", "heading": "Three Takeaways", "items": [
     {"t": "Know what you have", "at": "Know what you have"},
     {"t": "Test journeys, not screens", "at": "Test journeys, not screens"},
     {"t": "Agree definitions before dashboards", "at": "agree definitions"}]}},

 end_sec("EVO", 1, "with the inventory template, the test cases and the measure dictionary"),
]
