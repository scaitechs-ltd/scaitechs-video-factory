# MRI Evolution and MRI Concept, Episode 10: MRI Evolution Configuration (SCAITECHS Academy new topic NT10). Narration = captions.
# Source: NT10 article v1.0 and long-video script v1.0. Presenter-free narration: presenter and challenger lines are spoken by the
# narrator; challenger questions are shown as a card. Synthetic examples only; screen and menu names are generic.
from nt_common import meta, title_sec, end_sec, cards, q

EP = meta(10, 10, "How to configure MRI Evolution deliberately: nine configuration layers built bottom up and tested top down, "
                  "a configuration design before any screen, consistent locations and reference data, service levels that pass the weekend test, "
                  "roles, terminology and mandatory fields, testing and change control, and a synthetic five-year clean-up.",
          "Area 1 - CAFM / EAM")

EP["sections"] = [
 title_sec(10, "MRI Evolution configuration. How to build a clean, supportable system without writing a single line of code."),
 {"id": "01", "chapter": "Configured, Not Customised", "bar": "Configured, not customised", "narration":
  "MRI Evolution makes a clear promise: it's configured, not customised. No programming needed. "
  "That's great news for facilities teams, and it's also how systems quietly drift into a mess nobody can explain. "
  "A little history first. The product began as Concept Evolution, from FSI, a UK facilities software company. "
  "MRI Software acquired FSI in August twenty twenty-one and renamed the product MRI Evolution the following June. You'll still hear people call it Concept. "
  "Administrators can rename fields, set field rules, change layouts, add workflows, reports and dashboard measures. "
  "Every change is small. Together, over five years and five administrators, they add up. "
  "A question we often hear: so is the answer to lock configuration down? "
  "No. The answer is to configure deliberately. Let's see what that looks like.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "flow", "heading": "From Concept Evolution to MRI Evolution", "end": "Administrators can rename fields", "nodes": [
       {"t": "Concept Evolution", "b": "From FSI, a UK facilities software company", "s": "blue", "at": "The product began as Concept Evolution"},
       {"t": "August 2021", "b": "MRI Software acquires FSI", "at": "MRI Software acquired FSI"},
       {"t": "June 2022", "b": "Renamed MRI Evolution", "s": "green", "at": "renamed the product MRI Evolution"}]},
     cards("How Systems Drift", [
       ("Priority with no service level", "", "rename fields", "amber"),
       ("Two labels, one meaning", "", "change layouts", "amber"),
       ("Different form on mobile", "", "dashboard measures", "amber"),
       ("Five years, five administrators", "Small changes add up", "they add up", "red")], cols=2,
       start="Administrators can rename fields", end="A question we often hear"),
     q("So is the answer to lock configuration down?")]}},
 {"id": "02", "chapter": "Nine Layers, Bottom Up", "bar": "Nine layers", "narration":
  "Think of configuration as nine layers. At the bottom, your organisation and location structure. "
  "Then reference data: priorities, statuses, problem codes. Then commercial rules and service levels. "
  "Then people and roles, assets and planned maintenance, screens and terminology, workflow, reporting, and finally interfaces and the mobile app. "
  "Each layer depends on the ones below. So the rule is simple: configure from the bottom up, test from the top down. "
  "Change a lower layer late, and everything above it needs retesting. "
  "Two things follow. The bottom layers are cheap to get right before go-live and painful to fix afterwards, because every job and every report points at them. "
  "And the upper layers are where most change happens after go-live, so they need the tightest control, even though each change looks tiny.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "check", "heading": "Nine Configuration Layers", "end": "Each layer depends on the ones below", "items": [
       {"t": "1  Organisation and location structure", "at": "organisation and location structure"},
       {"t": "2  Reference data: priorities, statuses, problem codes", "at": "Then reference data"},
       {"t": "3  Commercial rules and service levels", "at": "commercial rules and service levels"},
       {"t": "4-5  People and roles · assets and planned maintenance", "at": "Then people and roles"},
       {"t": "6-8  Screens and terminology · workflow · reporting", "at": "screens and terminology"},
       {"t": "9  Interfaces and the mobile app", "at": "interfaces and the mobile app"}]},
     cards("Configure Bottom Up, Test Top Down", [
       ("Configure: bottom up", "Each layer depends on the ones below", "configure from the bottom up", "blue"),
       ("Test: top down", "A late change below means retesting above", "test from the top down", "green"),
       ("Layers 1-2", "Cheap before go-live, expensive after", "The bottom layers are cheap", "amber"),
       ("Layers 6-8", "Most change after go-live: tightest control", "the upper layers", "red")], cols=2,
       start="Each layer depends on the ones below")]}},
 {"id": "03", "chapter": "Design Before Screens", "bar": "Design before screens", "narration":
  "The most common mistake is to open the admin screens on day one and start typing. The second is to copy an old configuration without reading it. "
  "Before any screen, write a configuration design. Usually a workbook: one tab per layer, a decisions log and a change log. "
  "For every value, answer four questions. What do we need, and why? Who agreed it? How will we prove it works? And who can change it after go-live? "
  "If a priority has no service level, or a problem code never appears in a report, ask why it exists. "
  "Problem codes are a good example. A flat list of a hundred and eighty codes is slow to use and reports badly. "
  "A list of three trades is fast but tells you nothing. A two-level design, trade then symptom, with the engineer recording the cause at completion, is usually the best balance. "
  "A question we often hear: does every release support a two-level list? "
  "Confirm that for your release. The design principle holds either way, even if you model it with two fields.",
  "visual": {"kind": "multi", "scenes": [
     cards("The Configuration Design Workbook", [
       ("One tab per layer", "", "one tab per layer", "blue"),
       ("Decisions log", "Who agreed what, and when", "a decisions log", "green"),
       ("Change log", "Every change after go-live", "a change log", "green")],
       end="For every value, answer four questions"),
     {"kind": "check", "heading": "Four Questions for Every Value", "start": "For every value, answer four questions", "end": "Problem codes are a good example", "items": [
       {"t": "What do we need, and why?", "at": "What do we need, and why?"},
       {"t": "Who agreed it, and when?", "at": "Who agreed it?"},
       {"t": "How will we prove it works?", "at": "How will we prove it works?"},
       {"t": "Who can change it after go-live?", "at": "who can change it after go-live?"}]},
     {"kind": "window", "title": "Problem code designs (synthetic)", "start": "Problem codes are a good example", "rows": [
       {"t": "Flat long list", "b": "180 codes: slow to use, reports badly", "s": "red", "at": "A flat list of a hundred and eighty codes"},
       {"t": "Flat short list", "b": "Three trades: fast, tells you nothing", "s": "amber", "at": "A list of three trades"},
       {"t": "Two levels", "b": "Trade, then symptom", "at": "A two-level design"},
       {"t": "Two levels plus cause at completion", "b": "Usually the best balance", "s": "green", "at": "recording the cause at completion"}],
      "side": [{"t": "Confirm for your release", "b": "Or model it with two fields", "s": "amber", "at": "Confirm that for your release"}]},
     q("Does every release support a two-level list?")]}},
 {"id": "04", "chapter": "Locations and Reference Data", "bar": "Locations and reference data", "narration":
  "Every job hangs from a location, so the hierarchy has to be consistent. "
  "Imagine a synthetic estate where one branch puts a floor where a building should be. The jobs by building report now lists Ground Floor as a building. "
  "Now the same estate with every level meaning the same thing everywhere: site, building, floor, room or zone, and car parks and roofs given their own zones. Nothing clever. Just consistent. "
  "Statuses deserve special care, because that's where service level clocks start, pause and stop. "
  "Decide which statuses pause the clock, which ones the mobile app can set, and whether completed and closed mean different things. Usually they do. "
  "In one synthetic example, a status called awaiting client approval was added for quotes, then reused for jobs waiting for access to a locked room. "
  "The contract allowed a pause for quotes, not for access. Nobody noticed until a client audit. One list, two purposes, one awkward meeting. "
  "A question we often hear: so what should they have done instead? "
  "Keep one on hold status if you like, but add a reason code underneath it, and record in the decisions log which reasons pause the clock. "
  "Then add a used by interface flag to every list, because once a finance system maps your codes, a harmless rename becomes an interface failure.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "code2", "heading": "Two Location Designs (Synthetic)", "end": "Statuses deserve special care",
      "left": {"title": "Design A: inconsistent", "rows": [
        {"t": "Site > Building > Floor > Room", "b": "Most branches", "at": "Every job hangs from a location"},
        {"t": "Site > Ground Floor > Room", "b": "A floor where a building should be", "s": "red", "at": "one branch puts a floor"},
        {"t": "Jobs by building report", "b": "Lists Ground Floor as a building", "s": "red", "at": "lists Ground Floor as a building"}]},
      "right": {"title": "Design B: consistent", "rows": [
        {"t": "Site > Building > Floor > Room or zone", "b": "Every level means the same thing", "s": "green", "at": "every level meaning the same thing"},
        {"t": "EXT-CARPARK · EXT-ROOF", "b": "External zones of their own", "at": "car parks and roofs"},
        {"t": "Nothing clever", "b": "Just consistent", "s": "green", "at": "Just consistent"}]}},
     {"kind": "flow", "heading": "Status Life Cycle and the Service Level Clock", "start": "Statuses deserve special care", "end": "In one synthetic example", "nodes": [
       {"t": "Logged · Assigned", "b": "Clock running", "s": "blue", "at": "service level clocks start"},
       {"t": "On site", "b": "Can the mobile app set it?", "at": "which ones the mobile app can set"},
       {"t": "On hold", "b": "Clock paused, by reason", "s": "amber", "at": "which statuses pause the clock"},
       {"t": "Completed · Closed", "b": "Usually different meanings", "s": "green", "at": "completed and closed mean different things"}]},
     cards("Synthetic: One Status, Two Meanings", [
       ("Awaiting client approval", "Added for quotes, reused for locked rooms", "a status called awaiting client approval", "red"),
       ("Contract", "Pause allowed for quotes, not for access", "The contract allowed a pause for quotes", "amber")], cols=1,
       start="In one synthetic example", end="A question we often hear"),
     q("So what should they have done instead?"),
     cards("The Fix", [
       ("On hold + reason code", "Decisions log says which reasons pause the clock", "add a reason code underneath it", "green"),
       ("Used by interface flag", "A rename can break a finance mapping", "used by interface flag", "amber")], cols=1,
       start="Keep one on hold status")]}},
 {"id": "05", "chapter": "Service Levels: the Weekend Test", "bar": "The weekend test", "narration":
  "Service levels are where configuration meets money. So let's try a quick test. "
  "An urgent job is logged at half past four on a Friday. The target is five working days. Working hours are eight to six, and Monday is a bank holiday. When is it due? "
  "Five calendar days: Wednesday at half past four. Five working days ignoring the holiday: the next Friday. "
  "Five working days honouring the holiday: the following Monday. And fifty working hours: also that Monday. "
  "Four reasonable answers. Two of them land on the same time purely by coincidence. "
  "The contract must say which one applies, the configuration must implement it, and a test must prove it. "
  "Write one row per priority and target. Measured from what, measured to what, on which calendar, paused by which statuses. Get it signed at mobilisation. "
  "When the client disputes a monthly figure, that table is your evidence, and it tells your tester exactly what to test. "
  "A question we often hear: we already have a contract running, so can't we copy its setup for the new one? "
  "Copy structures, never assumptions. In one synthetic retail contract, attendance was measured from when the store reported the fault, and trading hours set the calendar. "
  "A copy would have missed both.",
  "visual": {"kind": "multi", "scenes": [
     cards("The Weekend Test (Synthetic)", [
       ("Urgent job, logged Friday 16:30", "Target: five working days", "An urgent job is logged", "blue"),
       ("Working hours 08:00 to 18:00", "Monday is a bank holiday", "Working hours are eight to six", "amber")], cols=1,
       end="Five calendar days"),
     {"kind": "window", "title": "When is it due?", "start": "Five calendar days", "rows": [
       {"t": "Five calendar days", "b": "Wednesday 16:30", "at": "Five calendar days"},
       {"t": "Five working days, ignoring the holiday", "b": "Next Friday 16:30", "at": "ignoring the holiday"},
       {"t": "Five working days, honouring the holiday", "b": "Following Monday 16:30", "s": "green", "at": "honouring the holiday"},
       {"t": "Fifty working hours", "b": "Following Monday 16:30 (coincidence)", "s": "amber", "at": "fifty working hours"}],
      "side": [{"t": "Contract · configuration · test", "b": "All three must agree", "s": "green", "at": "The contract must say which one applies"}]},
     {"kind": "window", "title": "Service level design table", "start": "Write one row per priority", "rows": [
       {"t": "Contract · priority · target", "b": "One row each", "at": "Write one row per priority"},
       {"t": "Measured from · measured to", "b": "Logged? Reported? Attended?", "at": "Measured from what"},
       {"t": "Calendar · pauses", "b": "Which calendar, which statuses", "at": "on which calendar"},
       {"t": "Signed at mobilisation", "b": "Your evidence in a dispute", "s": "green", "at": "Get it signed at mobilisation"}]},
     q("We already have a contract running. Can't we copy its setup?"),
     cards("Copy Structures, Never Assumptions", [
       ("Synthetic retail contract", "Attendance measured from the store's report; trading hours set the calendar", "one synthetic retail contract", "amber")], cols=1,
       start="Copy structures, never assumptions")]}},
 {"id": "06", "chapter": "Roles, Terminology and Mandatory Fields", "bar": "Roles and fields", "narration":
  "Grant access to roles, not to people. Eight documented roles beat a hundred and forty hand-built users every time, especially when an auditor asks who can approve invoices. "
  "Keep a role matrix, separate duties where money is involved, and test restrictions by logging in with a test account, never by reading the settings. "
  "Renaming fields and menus is easy, which is exactly why it needs a terminology map. Use the contract's language, consistently. "
  "Never reuse a field for a new meaning without moving the old data. And check that the new label reaches the mobile app and the reports. "
  "Every mandatory field slows every user, every time. Make a field mandatory only when a report, a contract clause or a downstream process needs it, and write the reason down. "
  "Otherwise you'll get full stops and not applicable in every record. "
  "Where a field matters only sometimes, such as an asset on breakdown jobs, prefer a conditional rule, if your release supports one natively.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "code2", "heading": "People or Roles?", "end": "Renaming fields and menus is easy",
      "left": {"title": "Hand-built users", "rows": [
        {"t": "140 users, hand-picked permissions", "s": "red", "at": "a hundred and forty hand-built users"},
        {"t": "New starter: copied from a colleague", "s": "amber", "at": "who can approve invoices"}]},
      "right": {"title": "Documented roles", "rows": [
        {"t": "8 roles, one role matrix", "s": "green", "at": "Eight documented roles"},
        {"t": "Separate duties where money is involved", "at": "separate duties"},
        {"t": "Test with a test account", "b": "Never by reading the settings", "s": "green", "at": "logging in with a test account"}]}},
     {"kind": "window", "title": "Terminology map", "start": "Renaming fields and menus is easy", "end": "Every mandatory field slows", "rows": [
       {"t": "Original label → new label", "b": "Use the contract's language", "at": "Use the contract's language"},
       {"t": "Screens affected · date · approved by", "b": "", "at": "terminology map"},
       {"t": "Never reuse a field", "b": "Move the old data first", "s": "red", "at": "Never reuse a field"},
       {"t": "Mobile app and reports", "b": "Check the label reaches them", "s": "amber", "at": "reaches the mobile app"}]},
     {"kind": "window", "title": "Mandatory fields: a reason for each", "start": "Every mandatory field slows", "rows": [
       {"t": "Needed by a report, clause or process", "b": "Mandatory, reason recorded", "s": "green", "at": "Make a field mandatory only when"},
       {"t": "Caller phone number", "b": "No reason: full stops and not applicable", "s": "red", "at": "full stops and not applicable"},
       {"t": "Asset: conditional", "b": "Only on breakdown jobs, if supported natively", "s": "amber", "at": "prefer a conditional rule"}]}]}},
 {"id": "07", "chapter": "Testing and Change Control", "bar": "Testing and change control", "narration":
  "Clicking around the screens catches typos, not logic. A proper test set covers each layer with data, then the boundaries: weekends, bank holidays, out-of-hours logging, re-opened jobs. "
  "Log in as every role and try something that role must not be able to do. Complete a job end to end on the mobile app for each job type. Compare reports with hand-calculated answers. "
  "Then build one reconciliation report: jobs by status and month. Run it before and after every change. If totals move and you didn't expect them to, stop. "
  "Change control can be one row in a spreadsheet. Request, impact, approval, test, release, verify. "
  "Ask which environments you have, and whether configuration moves between them or is re-keyed by hand. That depends on your setup, so confirm it early. "
  "A question we often hear: isn't that too much process for renaming a label? "
  "For a label, it's a single row. The point isn't paperwork. It's that in six months someone can answer why is this field mandatory, without guessing.",
  "visual": {"kind": "multi", "scenes": [
     cards("Six Kinds of Test", [
       ("Data-driven", "Each layer with data", "covers each layer with data", "blue"),
       ("Boundary", "Weekends · bank holidays · out of hours · re-opened jobs", "then the boundaries", "amber"),
       ("Role", "Try what the role must not do", "Log in as every role"),
       ("Mobile", "End to end, each job type", "on the mobile app"),
       ("Report", "Against hand-calculated answers", "hand-calculated answers", "green"),
       ("Reconciliation", "Jobs by status and month, before and after", "one reconciliation report", "green")], cols=3,
       end="Change control can be one row"),
     {"kind": "flow", "heading": "Change Control in One Row", "start": "Change control can be one row", "end": "A question we often hear", "nodes": [
       {"t": "Request", "at": "Request, impact"},
       {"t": "Impact and approval", "at": "approval, test"},
       {"t": "Build and test", "b": "In the test environment", "s": "amber", "at": "Ask which environments you have"},
       {"t": "Release and verify", "s": "green", "at": "release, verify"}]},
     q("Isn't that too much process for renaming a label?")]}},
 {"id": "08", "chapter": "A Five-Year Clean-Up", "bar": "A five-year clean-up", "narration":
  "Here's a synthetic healthcare property team that inherits a system shaped by five administrators over five years. "
  "Twenty-three statuses, nine actually used. Three fields all called some version of reference. And a monthly report nobody trusts. "
  "The clean-up follows the same layers. Inventory every list and count how often each value was used last year. Agree a target design with the head of estates. "
  "Move open jobs off retired values. Retire in small batches, re-running the reconciliation report after each one. "
  "Rebuild the monthly report last, on the clean lists. For the first time, it matches the finance figures. "
  "A question we often hear: how long does something like that take? "
  "Weeks, not days, and that's fine. Small batches mean every step can be checked and, if needed, undone. Clean-up is simply configuration in reverse.",
  "visual": {"kind": "multi", "scenes": [
     cards("Synthetic: a Healthcare Property Team", [
       ("23 statuses, 9 used", "", "Twenty-three statuses", "red"),
       ("Three fields called reference", "", "Three fields all called", "amber"),
       ("A monthly report nobody trusts", "", "a monthly report nobody trusts", "amber")], cols=1,
       end="The clean-up follows the same layers"),
     {"kind": "flow", "heading": "Clean-Up in Five Steps", "start": "The clean-up follows the same layers", "end": "A question we often hear", "nodes": [
       {"t": "Inventory", "b": "Usage of every value last year", "s": "blue", "at": "Inventory every list"},
       {"t": "Design", "b": "Agreed with the head of estates", "at": "Agree a target design"},
       {"t": "Migrate", "b": "Open jobs off retired values", "at": "Move open jobs"},
       {"t": "Retire", "b": "Small batches, reconcile each time", "s": "amber", "at": "Retire in small batches"},
       {"t": "Reconcile", "b": "Report rebuilt last: matches finance", "s": "green", "at": "Rebuild the monthly report last"}]},
     q("How long does something like that take?")]}},
 {"id": "09", "chapter": "Three Takeaways", "bar": "Takeaways", "narration":
  "Let's bring it together. Design before screens. Configure bottom up and test top down. Give every value a reason. "
  "The full article includes the checklist, the design tables and a test case format. "
  "The voice in this video is synthetic, and every example is invented.",
  "visual": {"kind": "check", "heading": "Three Takeaways", "items": [
     {"t": "Design before screens", "at": "Design before screens"},
     {"t": "Configure bottom up, test top down", "at": "Configure bottom up"},
     {"t": "Every value has a reason", "at": "Give every value a reason"}]}},
 end_sec(10, "Next in the series, episode eleven: workflow automation and optimisation in MRI Evolution.",
         "Episode 11: Workflow Automation and Optimisation in MRI Evolution", "with the checklist and design tables"),
]
