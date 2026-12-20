# MRI Evolution Deep Dives, Episode 7: Mobile Working With MRI Evolution Go (version 2.0).
# Source: EVO Episode 7 article v2.0 and long-video script v2.0 (scaitechs.com, Insights). Narration = captions.
# Presenter-free narration; challenger questions are spoken by the narrator and shown as a card. All organisations and figures are synthetic.
from series_cafm_extra import ep_meta, title_sec, end_sec
from series_evom import cards


def q(text, anchor="A question we often hear", **k):
    return cards("A Question We Often Hear", [(text, "", anchor, "amber")], cols=1, start=anchor, **k)


EP = ep_meta("EVO", 7, "", version="2.0", narration="2.0")
EP.update({"name": "EVO_Ep07_v2.0", "narration": "EVO_Ep07_Narration_v2.0", "version": "2.0", "date": "20 December 2026",
           "source": "EVO Episode 7 article v2.0 'Mobile Working With MRI Evolution Go: Getting the Field Basics Right' and long-video script v2.0 (scaitechs.com, Insights)"})
EP["summary"] = ("Mobile working with MRI Evolution Go: what MRI and public listings say, what reviews suggest, testing where the work is, "
                 "measuring sync with the median and ninetieth percentile, the field budget, the real-time status rate, readings and evidence, "
                 "and a mobile checklist. All examples synthetic.")
EP["article_url"] = "https://www.scaitechs.com/insights-mri-evolution-go-technician-dashboard"
EP["tags"] = "#MRIEvolution #MobileWorkforce #FieldService #CAFM #FacilitiesManagement"
EP["sections"] = [
 title_sec("EVO", 7),

 {"id": "01", "chapter": "Where the Work Gets Done", "bar": "Where the work gets done", "narration":
  "Every SLA figure and every compliance figure in this series starts the same way: a tap on a phone, in a plant room, a corridor or a car park. "
  "If that tap happens at the wrong time, or not at all, no report can fix it. "
  "So mobile working is a data design problem as much as a technology one. "
  "Today: what's published about mobile working with MRI Evolution, how to test it, how to measure it, and the basics that matter more than any dashboard. "
  "A question we often hear: isn't mobile just the desktop on a smaller screen? "
  "It shouldn't be. And according to MRI's own public listing, it isn't meant to be.",
  "visual": {"kind": "multi", "scenes": [
     cards("This Is Where Your Data Is Created", [
       ("A plant room", "Basement, often no signal", "a tap on a phone", "blue"),
       ("A corridor or a roof", "One hand free, gloves on", "a corridor", "navy"),
       ("A car park", "Between jobs", "a car park", "navy"),
       ("No report can fix it", "A tap at the wrong time, or not at all", "no report can fix it", "red")], cols=2,
       end="So mobile working"),
     {"kind": "flow", "heading": "In This Episode", "start": "So mobile working", "end": "A question we often hear", "nodes": [
       {"t": "What's published", "s": "blue", "at": "what's published"},
       {"t": "How to test it", "at": "how to test it"},
       {"t": "How to measure it", "at": "how to measure it"},
       {"t": "The basics", "b": "That matter more than any dashboard", "s": "green", "at": "the basics that matter"}]},
     cards("A Question We Often Hear", [
       ("Isn't mobile just the desktop on a smaller screen?", "", "A question we often hear", "amber"),
       ("It shouldn't be", "MRI's own public listing says so", "It shouldn't be", "green")],
       cols=1, start="A question we often hear")]}},

 {"id": "02", "chapter": "What MRI and Public Listings Say", "bar": "What MRI says", "narration":
  "MRI Software's product page describes a configurable hub for the mobile workforce, with access even when offline. "
  "The app store listing describes MRI Evolution Go as a cloud-based platform for delivering enterprise mobile processes. "
  "And the UK G-Cloud listing lists native apps for tasks like call logging, room booking, task management and asset verification, "
  "and says plainly that they're not designed to replicate the desktop service. "
  "That's a useful design principle. Decide which tasks belong on a phone, and design them for a phone, starting from what the engineer must record on site. "
  "Don't try to carry every desktop field into the field. Device support and offline behaviour vary by release, so confirm them for yours.",
  "visual": {"kind": "multi", "scenes": [
     cards("Public Sources (Accessed 20 December 2026)", [
       ("MRI Evolution product page", "A configurable hub for the mobile workforce, even when offline", "MRI Software's product page", "blue"),
       ("App store: \"MRI Evo GO\"", "A cloud-based platform for enterprise mobile processes", "The app store listing", "navy"),
       ("UK G-Cloud listing", "Native apps for call logging, room booking, tasks, asset verification; not designed to replicate the desktop", "G-Cloud listing", "green")],
       end="That's a useful design principle"),
     cards("A Design Principle", [
       ("Phone tasks, designed for a phone", "Start from what the engineer must record on site", "Decide which tasks belong on a phone", "green"),
       ("Not every desktop field", "Leave desk work at the desk", "Don't try to carry every desktop field", "amber"),
       ("Confirm for your release", "Device support and offline behaviour vary", "confirm them for yours", "navy")],
       start="That's a useful design principle")]}},

 {"id": "03", "chapter": "What Reviews Suggest", "bar": "What reviews suggest", "narration":
  "Public reviews are few and self-selected, so treat them as a signal, not a verdict. When we checked, reviewers praised flexibility and support. "
  "Several comments this year mentioned the mobile app integrating less smoothly than the desktop, sync between portal and devices, and jobs reaching devices late. "
  "On the app store, the rating had recently been reset, and the few visible reviews were mostly about speed and new jobs not appearing. "
  "Our reading: some users want faster sync and a simpler view of their own work. "
  "On any platform, configuration, connectivity and device management explain a large share of those complaints. "
  "So let's look at what you control: the devices, the network where your engineers actually stand, the screens you configure, and the habits you measure. "
  "None of those needs a new release.",
  "visual": {"kind": "multi", "scenes": [
     cards("A Signal, Not a Verdict", [
       ("Capterra: 4.2 out of 5", "26 reviews, checked 20 December 2026 · praised flexibility and support", "reviewers praised flexibility", "blue"),
       ("Recurring comments", "Mobile less smooth than desktop · sync · jobs reaching devices late", "Several comments this year", "amber"),
       ("App store", "Rating recently reset; few visible reviews, mostly speed", "the rating had recently been reset", "amber")],
       end="Our reading", note="Small, self-selected samples."),
     cards("What You Control", [
       ("Devices", "Managed and supported", "the devices", "blue"),
       ("The network", "Where engineers actually stand", "the network where your engineers actually stand", "blue"),
       ("The screens", "That you configure", "the screens you configure", "navy"),
       ("The habits", "That you measure", "the habits you measure", "green")], cols=4,
       start="Our reading")]}},

 {"id": "04", "chapter": "Test Where the Work Is", "bar": "Test where the work is", "narration":
  "Test in basements, on roofs, in lift motor rooms and at remote sites. Not in the office. "
  "Complete a PPM with six readings and two photographs offline, then walk to signal. Does everything sync? Is anything duplicated? "
  "Then try a shared night-shift tablet, with two engineers signing in and out in turn, and check that no job or photograph lands against the wrong name. "
  "Here's the trap most teams miss. In a synthetic hospital, response compliance in one building fell from ninety-six to seventy-one per cent, with no complaints from the wards. "
  "The plant rooms were in a basement with no signal. Engineers tapped \"arrived\" offline, and the configuration stored the time the record synced, half an hour later, back on the ground floor. "
  "A question we often hear: so the engineers were on time, and the report said they weren't? "
  "Exactly. Always check which timestamp is stored for an offline tap: the tap, or the sync. That one setting can move an SLA figure by twenty-five points.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "window", "title": "Field test plan (synthetic)", "end": "Here's the trap", "rows": [
       {"t": "Basement plant room · roof plant · lift motor room", "b": "Where the work is, not the office", "s": "blue", "at": "Test in basements"},
       {"t": "Offline PPM: six readings, two photographs", "b": "Walk to signal: does everything sync? Any duplicates?", "s": "navy", "at": "six readings and two photographs"},
       {"t": "Shared night-shift tablet", "b": "Two engineers in turn: nothing against the wrong name", "s": "amber", "at": "a shared night-shift tablet"}]},
     {"kind": "flow", "heading": "DEMO Health Estates (Fictional)", "start": "Here's the trap", "end": "A question we often hear", "nodes": [
       {"t": "96% to 71%", "b": "P1 response compliance, one building", "s": "red", "at": "fell from ninety-six to seventy-one"},
       {"t": "Tap: arrived 10:05", "b": "Offline, basement", "s": "blue", "at": "tapped \"arrived\" offline"},
       {"t": "Synced: 10:38", "b": "Back on the ground floor", "at": "the time the record synced"},
       {"t": "Stored arrival = 10:38", "b": "Sync time, not tap time", "s": "red", "at": "half an hour later"}]},
     cards("A Question We Often Hear", [
       ("So the engineers were on time, and the report said they weren't?", "", "A question we often hear", "amber"),
       ("Check the stored timestamp", "The tap, or the sync: up to 25 points of SLA", "which timestamp is stored", "green")],
       cols=1, start="A question we often hear")]}},

 {"id": "05", "chapter": "Measure Sync, Not Anecdotes", "bar": "Measure sync", "narration":
  "\"Jobs arrive late\" is an anecdote. Measure it. Take twenty urgent jobs: the time each was assigned, and the time the device received it. "
  "The median is thirty-six and a half seconds. Healthy. The ninetieth percentile is a hundred and forty seconds. And the slowest took fifteen minutes. "
  "The average, a hundred and five seconds, describes nobody's experience. Report the median and the ninetieth percentile, and investigate the tail. "
  "In this sample, both slow jobs went to engineers working in the same basement. "
  "For an emergency with a two-hour response target, fifteen minutes is a real share of the budget. "
  "Repeat the measurement every month, and after every release, so you can show whether things are getting better rather than argue about it.",
  "visual": {"kind": "window", "title": "Twenty urgent jobs: assigned to received (synthetic)", "rows": [
     {"t": "Median: 36.5 s", "b": "Healthy", "s": "green", "at": "The median is thirty-six and a half seconds"},
     {"t": "90th percentile: 140 s", "b": "Report it with the median", "s": "blue", "at": "The ninetieth percentile"},
     {"t": "Maximum: 910 s", "b": "Both slow jobs: the same basement", "s": "red", "at": "the slowest took fifteen minutes"},
     {"t": "Average: 105.3 s", "b": "Describes nobody's experience: don't report it", "s": "amber", "at": "describes nobody's experience"},
     {"t": "Monthly, and after every release", "b": "Show the trend instead of arguing", "s": "navy", "at": "Repeat the measurement every month"}],
   "side": [{"t": "Measure it", "b": "Assigned time vs device received time", "s": "navy", "at": "Measure it"},
            {"t": "15 minutes", "b": "A real share of a two-hour emergency target", "s": "red", "at": "a real share of the budget"}]}},

 {"id": "06", "chapter": "The Field Budget", "bar": "The field budget", "narration":
  "Every field on a phone screen costs attention. We use a field budget: the number of inputs an engineer must touch on a routine job. "
  "Show the priority, the location, access and safety notes, and the asset's last three jobs. "
  "Ask for six things: arrival, asset confirmed, cause, completion code, a short note, and whether a follow-on is needed. "
  "Hide cost centres and anything only finance uses. "
  "Our test: can an engineer complete a routine job with one hand, wearing gloves, in under two minutes of screen time? "
  "If your configuration asks for fifteen inputs, expect nine of them to be filled with defaults. "
  "Anything the helpdesk or the system already knows, such as cost codes or contract references, should be derived, not asked for again on a roof in the rain.",
  "visual": {"kind": "multi", "scenes": [
     cards("The Field Budget", [
       ("Show (read-only)", "Priority · location · access and safety notes · last three jobs", "Show the priority", "blue"),
       ("Ask (six inputs)", "Arrival · asset confirmed · cause · completion code · short note · follow-on", "Ask for six things", "green"),
       ("Hide on mobile", "Cost centres and finance-only fields", "Hide cost centres", "amber")],
       end="Our test"),
     cards("The Glove Test", [
       ("One hand, gloves on", "Under two minutes of screen time", "with one hand, wearing gloves", "green"),
       ("Fifteen inputs?", "Expect nine filled with defaults", "fifteen inputs", "red"),
       ("Derive, don't ask", "Cost codes and contract references come from the system", "should be derived", "blue")],
       start="Our test")]}},

 {"id": "07", "chapter": "Real Time or Fiction", "bar": "Real time or fiction", "narration":
  "SLA reports assume arrival and completion are recorded when they happen. You can check. "
  "Look for batches: three or more arrival or completion events by the same engineer within five minutes. "
  "Here, six events in four minutes, just before five o'clock. Those response times are unknowable. "
  "For a team, the real-time status rate is the share of events that aren't part of a batch. "
  "Sixteen hundred and forty out of two thousand: eighty-two per cent. It's a better early warning for reporting quality than SLA compliance itself. "
  "And when the rate is low, ask why before you mandate anything. In one fictional team the rate was fifty-four per cent. "
  "The cause wasn't attitude. The job screen asked for seventeen inputs, including three cost codes nobody in the field knew. "
  "Cutting the screen to six inputs took the rate to eighty-five per cent in two months. Batching is a design signal, not only a discipline problem.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "window", "title": "One engineer's day (synthetic)", "end": "For a team", "rows": [
       {"t": "J-501 08:42 · J-502 10:05", "b": "Recorded as they happened", "s": "green", "at": "recorded when they happen"},
       {"t": "Batch rule", "b": "Three or more events, same engineer, within five minutes", "s": "blue", "at": "Look for batches"},
       {"t": "J-503 to J-505: six events, 16:51 to 16:55", "b": "Batch: response times unknowable", "s": "amber", "at": "six events in four minutes"}]},
     cards("The Real-Time Status Rate", [
       ("1,640 ÷ 2,000 = 82%", "Share of events not in a batch", "Sixteen hundred and forty", "blue"),
       ("54% in one fictional team", "Seventeen inputs, three unknown cost codes", "fifty-four per cent", "red"),
       ("Six inputs: 85% in two months", "A design signal, not only discipline", "Cutting the screen to six inputs", "green")],
       start="For a team")]}},

 {"id": "08", "chapter": "Readings, Evidence, Verification", "bar": "Readings and evidence", "narration":
  "Capture readings as numbers, and check them as they're entered. A valid range catches typing errors: five point two instead of fifty-two. "
  "An action threshold catches real problems. HSE guidance on hot and cold water systems describes hot water reaching at least fifty degrees within a minute, and cold below twenty within two. "
  "Below the threshold, the form prompts for a remedial, linked to the reading. "
  "Photographs belong inside the job record, never in a personal camera roll. "
  "In one fictional residential team, defect photos from student rooms ended up in a messaging group. Evidence capture is also personal data handling. "
  "A question we often hear: and asset verification? Is it worth the engineer's time? "
  "Ten to twenty seconds per PPM visit. In a synthetic estate of four thousand nine hundred and fifty assets, visits cover almost three quarters of the register every year. "
  "That keeps the clean-up from episode five from decaying. Just make \"not found\" an acceptable answer, and send discrepancies to the register owner, not back to the engineer.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "code2", "heading": "Readings as Data (Illustrative)", "end": "Photographs belong", "left": {"title": "Hot outlet, after 1 minute", "rows": [
        {"t": "Valid range 20 to 80 °C", "b": "Catches 5.2 typed for 52", "s": "blue", "at": "A valid range catches typing errors"},
        {"t": "Prompt below 50 °C", "b": "Action threshold", "s": "amber", "at": "An action threshold"},
        {"t": "Remedial raised from the reading", "b": "Linked, not retyped", "s": "green", "at": "the form prompts for a remedial"}]},
      "right": {"title": "Cold outlet, after 2 minutes", "rows": [
        {"t": "Valid range 2 to 35 °C", "b": "Numbers, checked on entry", "s": "blue", "at": "Capture readings as numbers"},
        {"t": "Prompt at 20 °C or above", "b": "HSE guidance on hot and cold water systems", "s": "amber", "at": "HSE guidance"},
        {"t": "Follow your written scheme", "b": "Values are illustrative", "s": "navy", "at": "cold below twenty"}]},
      "note": "Illustrative; follow current HSE guidance and your written scheme."},
     cards("Evidence Is Personal Data", [
       ("Photographs in the job record", "Never in a personal camera roll", "Photographs belong inside the job record", "green"),
       ("Fictional residential team", "Defect photos ended up in a messaging group", "ended up in a messaging group", "red")],
       start="Photographs belong", end="A question we often hear"),
     cards("A Question We Often Hear", [
       ("Asset verification: is it worth the engineer's time?", "", "A question we often hear", "amber"),
       ("10 to 20 seconds per visit", "Almost three quarters of 4,950 assets a year", "Ten to twenty seconds", "blue"),
       ("\"Not found\" is an answer", "Discrepancies go to the register owner", "\"not found\" an acceptable answer", "green")],
       cols=1, start="A question we often hear")]}},

 {"id": "09", "chapter": "What the App Isn't For, and the Checklist", "bar": "Checklist", "narration":
  "Engineers and supervisors ask questions across many jobs. An app built for doing one job at a time isn't always the best place to answer them. "
  "Evaluate MRI's own dashboards and assistant first. Where they don't fit, a read-only Microsoft Power BI view can help, alongside the app, never instead of it. That's episode eight. "
  "Let's bring it together. Here's what we'd want in place before anyone asks for a new dashboard. "
  "Devices managed. Connectivity tested where the work is. Offline arrival stores the tap time. Sync measured as median and ninetieth percentile. "
  "Field budget of about six inputs. Readings as data, with ranges and thresholds. Real-time status rate reported monthly. "
  "Photographs in the job. A champion in every team, and a monthly note of what was fixed. "
  "A question we often hear: if I could only measure one thing? "
  "The real-time status rate. Every other number depends on it.",
  "visual": {"kind": "multi", "scenes": [
     cards("Questions Across Many Jobs", [
       ("What's on my list this week? What's overdue?", "Questions across many jobs", "ask questions across many jobs", "blue"),
       ("MRI's own dashboards first", "And the assistant", "Evaluate MRI's own dashboards", "navy"),
       ("A read-only Microsoft Power BI view", "Alongside the app, never instead (episode 8)", "a read-only Microsoft Power BI view", "green")],
       end="Let's bring it together"),
     {"kind": "check", "heading": "The Mobile Checklist", "start": "Let's bring it together", "end": "A question we often hear", "items": [
       {"t": "Devices managed", "at": "Devices managed"},
       {"t": "Connectivity tested where the work is", "at": "Connectivity tested"},
       {"t": "Offline arrival stores the tap time", "at": "Offline arrival stores the tap time"},
       {"t": "Sync: median and 90th percentile", "at": "Sync measured"},
       {"t": "Field budget of about six inputs", "at": "Field budget"},
       {"t": "Readings as data, ranges and thresholds", "at": "Readings as data"},
       {"t": "Real-time status rate, monthly", "at": "Real-time status rate reported monthly"},
       {"t": "Photographs in the job", "at": "Photographs in the job"},
       {"t": "A champion in every team", "at": "A champion in every team"}]},
     cards("A Question We Often Hear", [
       ("If I could only measure one thing?", "", "A question we often hear", "amber"),
       ("The real-time status rate", "Every other number depends on it", "Every other number depends on it", "green")],
       cols=1, start="A question we often hear")]}},

 {"id": "10", "chapter": "Three Takeaways", "bar": "Takeaways", "narration":
  "Test where the work is. Budget every field. Measure real time, not just compliance. "
  "The voice in this video is synthetic, and every organisation and figure is invented.",
  "visual": {"kind": "check", "heading": "Three Takeaways", "items": [
     {"t": "Test where the work is", "at": "Test where the work is"},
     {"t": "Budget every field", "at": "Budget every field"},
     {"t": "Measure real time, not just compliance", "at": "Measure real time"}]}},

 end_sec("EVO", 7, "with the test plan, the sync calculation, the validation rules and a monthly mobile scorecard"),
]
