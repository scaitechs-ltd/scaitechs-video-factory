# MRI Evolution and MRI Concept, Episode 13: Instruction Sets in MRI Evolution (SCAITECHS Academy new topic NT13). Narration = captions.
# Source: NT13 article v1.0 and long-video script v1.0. Presenter-free narration: presenter and challenger lines are spoken by the narrator;
# challenger questions are shown as a card. All codes, step values, estimates and scenarios are synthetic. SFG20 is mentioned only as a
# licensed standard; none of its content is shown.
from nt_common import meta, title_sec, end_sec, cards, q

EP = meta(13, 13, "Designing the instruction set library in MRI Evolution: the five layers of an instruction set, structured steps with ranges and "
                  "compulsory steps, estimates from actuals, requirements, compulsory documents and contract assignment, how sets flow into PPMs and "
                  "the helpdesk, and how to design and govern the library.",
          "Area 1 - CAFM / EAM")

EP["sections"] = [
 title_sec(13, "MRI Evolution and MRI Concept, episode thirteen: instruction sets, the library that drives every planned and reactive task."),
 {"id": "01", "chapter": "Why the Library Matters", "bar": "Why the library matters", "narration":
  "Ask a facilities team what drives their planned maintenance, and they'll say the PPMs. That's only half the answer. "
  "The PPM says when, and on what. The instruction set says what the work actually is. "
  "One instruction set can sit behind hundreds of planned preventative maintenance records. Get it right, and every one of them inherits good data. "
  "Get it wrong, and the error repeats across the estate: a wrong estimate inflates the resource plan, a missing step leaves an audit gap on every site. "
  "And because the library is shared, nobody notices the error from inside a single task. It only shows up when someone asks the whole estate the same question. "
  "A question we often hear: so it's a template. Why does a template need a whole episode? "
  "Because most libraries weren't designed. They grew. Someone copied a record, a contract went live in a hurry, a spreadsheet was loaded just for now. "
  "Today we'll design one properly.",
  "visual": {"kind": "multi", "scenes": [
     cards("When and What", [
       ("The PPM", "When, and on what", "The PPM says when", "blue"),
       ("The instruction set", "What the work actually is", "The instruction set says what", "green")], cols=2,
       end="One instruction set can sit behind"),
     {"kind": "flow", "heading": "One Set, Hundreds of PPMs", "start": "One instruction set can sit behind", "end": "A question we often hear", "nodes": [
       {"t": "One instruction set", "s": "blue", "at": "One instruction set can sit behind"},
       {"t": "Hundreds of PPMs", "b": "Inherit good data", "s": "green", "at": "every one of them inherits good data"},
       {"t": "Or inherit the error", "b": "Inflated plans · audit gaps on every site", "s": "red", "at": "the error repeats across the estate"},
       {"t": "Invisible in one task", "b": "Visible across the estate", "s": "amber", "at": "nobody notices the error"}]},
     q("So it's a template. Why does a template need a whole episode?")]}},
 {"id": "02", "chapter": "Anatomy of an Instruction Set", "bar": "Anatomy", "narration":
  "Think of an instruction set as five layers. Identity: the description, code, category, discipline and group. "
  "Control values: priority, compliance, the master instruction flag, version and version date. Scheduling hints: an optional period and frequency. "
  "Estimates: staff, time and costs. And content: the instruction text, the steps, skills, stock, permits, regulations and documents. "
  "One field deserves attention straight away: use for. It decides where the set can be chosen: call logging, PPM, scheduled tasks, or the occupier service app. "
  "Keep planned and reactive sets apart. Otherwise call handlers scroll through long technical descriptions, and planned work picks up reactive priorities. "
  "Here's the difference in practice. On the left, a typical inherited record. "
  "On the right, a governed one: a readable description, a structured code, a single purpose, real steps, and a version you can audit. "
  "A question we often hear: does the code really matter if users search by description? "
  "It does. Reports group by code, cross-references after a migration depend on it, and auditors ask for it. "
  "A description can be improved tomorrow. A code should never change meaning.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "check", "heading": "Five Layers", "end": "One field deserves attention", "items": [
       {"t": "Identity: description, code, category, discipline, group", "at": "Identity"},
       {"t": "Control values: priority, compliance, master flag, version", "at": "Control values"},
       {"t": "Scheduling hints: optional period and frequency", "at": "Scheduling hints"},
       {"t": "Estimates: staff, time, costs", "at": "Estimates: staff"},
       {"t": "Content: text, steps, skills, stock, permits, regulations, documents", "at": "And content"}]},
     cards("The Use For Field", [
       ("Call Logging", "", "call logging", "blue"),
       ("PPM", "", "PPM, scheduled tasks", "green"),
       ("Scheduled Tasks", "", "scheduled tasks"),
       ("At Your Service", "Occupier service app", "the occupier service app"),
       ("Keep planned and reactive apart", "", "Keep planned and reactive sets apart", "amber")], cols=2,
       start="One field deserves attention", end="Here's the difference in practice"),
     {"kind": "code2", "heading": "Inherited or Governed? (Synthetic)", "start": "Here's the difference in practice", "end": "A question we often hear",
      "left": {"title": "Inherited", "rows": [
        {"t": "AHU service  ·  code AHU1", "s": "red", "at": "a typical inherited record"},
        {"t": "Use for: both  ·  no steps", "b": "Master unticked", "s": "red", "at": "On the left"}]},
      "right": {"title": "Governed", "rows": [
        {"t": "Air handling unit: quarterly planned service", "b": "MEC-AHU-03M", "s": "green", "at": "a readable description"},
        {"t": "Use for: PPM  ·  seven steps", "b": "Master ticked  ·  version 2.1", "s": "green", "at": "a version you can audit"}]}},
     q("Does the code really matter if users search by description?")]}},
 {"id": "03", "chapter": "Steps: Where the Evidence Lives", "bar": "Steps and evidence", "narration":
  "Instruction text is free text. Useful for context, but you can't measure it. Steps are the structured part. "
  "Each step is a question with a feedback type: pass or fail, yes or no, a number, a temperature. And a number can carry a minimum and a maximum. "
  "Checked proves only that someone ticked a box. A value inside a range proves what was found. "
  "Parent and child steps let you branch. A fail on the belt check opens two child steps: describe the defect, and say whether a new belt was fitted. "
  "The normal path stays short. The exception path is thorough. "
  "Then the most powerful control in the record: compulsory steps. They must be answered before the task can be completed in Evolution Go or signed off to history. "
  "A question we often hear: so make everything compulsory and the data's perfect? "
  "The opposite. Make everything compulsory, and engineers type the first value that lets them close. "
  "Make compulsory what proves safety, statutory evidence and the key measurements. Nothing else. "
  "One trap. Steps have their own period and frequency fields, but the guide describes them as informational. "
  "They don't hide a step on the monthly visit. If the work differs by frequency, you need separate sets, or PPM families.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "code2", "heading": "Weak or Strong Step? (Synthetic Values)", "end": "Parent and child steps",
      "left": {"title": "Weak", "rows": [
        {"t": "Check supply air temperature", "b": "Free text: OK", "s": "red", "at": "Checked proves only"}]},
      "right": {"title": "Strong", "rows": [
        {"t": "Supply air temperature", "b": "Numeric, 14 to 22 °C", "s": "green", "at": "A value inside a range"}]}},
     {"kind": "window", "title": "Synthetic quarterly air handling unit inspection", "start": "Parent and child steps", "end": "A question we often hear", "rows": [
       {"t": "30  Belt condition acceptable?", "b": "Fail", "s": "red", "at": "A fail on the belt check"},
       {"t": "31  Describe the defect", "b": "Child step", "s": "amber", "at": "describe the defect"},
       {"t": "32  New belt fitted?", "b": "Child step", "s": "amber", "at": "whether a new belt was fitted"},
       {"t": "Compulsory: 10, 20, 30, 50", "b": "Complete stays locked in Evolution Go until answered", "s": "green", "at": "compulsory steps"}]},
     q("So make everything compulsory and the data's perfect?"),
     cards("Compulsory, and Only That", [
       ("Safety", "", "what proves safety", "green"),
       ("Statutory evidence", "", "statutory evidence", "green"),
       ("Key measurements", "Nothing else", "the key measurements", "green"),
       ("Step period and frequency", "Informational only: separate sets or PPM families", "One trap", "amber")], cols=2,
       start="The opposite")]}},
 {"id": "04", "chapter": "Estimates: Small Numbers, Big Plans", "bar": "Estimates", "narration":
  "Estimates look harmless: number of staff, estimated time, and costs. Total man hours is staff multiplied by time. "
  "But these values flow into every PPM that uses the set. "
  "A synthetic example. One set still carries two staff from the original tender, though one person does the work. "
  "Two staff for an hour and a half is three hours a visit. Four hundred and twenty quarterly PPMs make one thousand six hundred and eighty visits, "
  "and five thousand and forty hours a year. With one person, it's two thousand five hundred and twenty. "
  "So the plan shows two thousand five hundred hours a year that nobody will ever work. More than one full-time engineer who doesn't exist. "
  "A question we often hear: where should estimates come from, then? "
  "From recorded actual times, reviewed every year. Not from the tender. Keep travel out of sets used across very different sites. "
  "And if a PPM multiplies estimates by asset quantity, make sure the set's estimate really is per unit.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "window", "title": "Synthetic calculation", "end": "A question we often hear", "rows": [
       {"t": "2 staff × 1.5 h", "b": "3.0 h per visit", "at": "Two staff for an hour and a half"},
       {"t": "420 PPMs × 4 visits", "b": "1,680 visits", "at": "Four hundred and twenty quarterly PPMs"},
       {"t": "Planned", "b": "5,040 h a year", "s": "amber", "at": "five thousand and forty hours"},
       {"t": "With 1 staff", "b": "2,520 h a year", "s": "green", "at": "With one person"},
       {"t": "Phantom hours", "b": "2,520 h: more than one full-time engineer", "s": "red", "at": "nobody will ever work"}],
      "side": [{"t": "Estimates flow into every PPM", "b": "Staff × time = man hours", "s": "blue", "at": "flow into every PPM"}]},
     q("Where should estimates come from, then?"),
     cards("Better Estimates", [
       ("From recorded actuals", "Reviewed every year, not the tender", "From recorded actual times", "green"),
       ("Travel out", "For sets used on very different sites", "Keep travel out", "amber"),
       ("Per unit", "If the PPM multiplies by asset quantity", "really is per unit", "blue")], cols=3,
       start="From recorded actual times")]}},
 {"id": "05", "chapter": "Requirements, Documents and Contracts", "bar": "Requirements and contracts", "narration":
  "Beyond the steps, the set carries everything else the job needs. Skills, so only qualified people are offered. Stock. Permits. "
  "Regulations, so compliance reports can ask which open tasks carry a given rule. And compulsory documents. "
  "Link regulations here, once, rather than typing them on each task, and keep that list short, current and owned by someone. "
  "Compulsory documents turn an after-the-event chase into a control. If a statutory test produces a certificate, make the certificate compulsory. "
  "The task can't reach complete or history without it. "
  "And the support call everyone has seen. In a synthetic example, a logistics company built a clean set of loading bay instruction sets for a new contract, "
  "and none of them could be selected. Instruction sets must be assigned to the contract before they can be used, "
  "and for PPM actions they must be active and have a compatible use for value. "
  "Three conditions, every time. In that synthetic case, the team also built a small report listing active sets with no contract, "
  "and now runs it before every mobilisation. Put contract assignment on the release checklist, not on the list of things to fix later.",
  "visual": {"kind": "multi", "scenes": [
     cards("What the Set Carries", [
       ("Skills", "Only qualified people offered", "Skills, so only qualified people"),
       ("Stock and permits", "", "Stock. Permits"),
       ("Regulations", "Linked once; short, current, owned", "Regulations, so compliance reports", "blue"),
       ("Compulsory documents", "Certificate required before complete", "Compulsory documents turn", "green")], cols=2,
       end="And the support call everyone has seen"),
     {"kind": "check", "heading": "Synthetic: No Set Selectable on a New Contract", "start": "And the support call everyone has seen", "items": [
       {"t": "Assigned to the contract", "at": "assigned to the contract before they can be used"},
       {"t": "Active", "at": "they must be active"},
       {"t": "Use for matches", "at": "a compatible use for value"},
       {"t": "Report: active sets with no contract", "at": "a small report listing active sets"},
       {"t": "Contract assignment on the release checklist", "at": "on the release checklist"}]}]}},
 {"id": "06", "chapter": "From Library to PPM and Helpdesk", "bar": "Library to PPM and helpdesk", "narration":
  "When a planner picks an instruction set on a PPM, MRI Evolution copies code, priority, compliance, discipline, the estimates and regulations. "
  "Several are editable on the PPM. "
  "A question we often hear: and if I change the set next month, do all the PPMs follow? "
  "Test it on your release. Behaviour can differ by field, and tasks already issued usually keep what they had when they were issued. "
  "Plan content changes between cycles, so a programme doesn't mix old and new steps without anyone noticing. "
  "On the reactive side, the description becomes the problem code in the helpdesk, and the instruction text can prompt the call handler with questions. "
  "So write descriptions for someone choosing under pressure, and keep the list short. A drop-down with six hundred entries isn't triage.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "flow", "heading": "From Instruction Set to PPM", "end": "A question we often hear", "nodes": [
       {"t": "Instruction set", "s": "blue", "at": "When a planner picks an instruction set"},
       {"t": "Copied to the PPM", "b": "Code · priority · compliance · discipline · estimates · regulations", "at": "copies code, priority"},
       {"t": "Several editable", "b": "On the PPM", "s": "amber", "at": "Several are editable"}]},
     q("If I change the set next month, do all the PPMs follow?"),
     {"kind": "code2", "heading": "Helpdesk Drop-Down", "start": "Test it on your release",
      "left": {"title": "For the library", "rows": [
        {"t": "AHU QTR INSP v3", "b": "Unreadable under pressure", "s": "red", "at": "the description becomes the problem code"}]},
      "right": {"title": "For the call handler", "rows": [
        {"t": "Air conditioning: no cooling in a room", "b": "Instruction text as triage prompts", "s": "green", "at": "write descriptions for someone choosing under pressure"},
        {"t": "A short list", "b": "Not six hundred entries", "at": "six hundred entries"}]}}]}},
 {"id": "07", "chapter": "Designing and Governing the Library", "bar": "Design and governance", "narration":
  "Now the design decision that shapes everything: how specific should each set be? "
  "Generic sets are easy to govern but too vague. Per model explodes in size. Per site copies drift apart until a fix made in one place is missing everywhere else. "
  "Most mature libraries settle on asset type plus frequency, with variants only where the work is genuinely different. "
  "Give every set a readable, stable code, and never reuse a retired code for different work. "
  "Then govern it. Tick master instruction on every shared set, so only authorised people can edit it. Use the version and version date fields. "
  "Test every change by issuing a task and completing it on a device. "
  "And keep a short change log outside the system as well: code, old and new version, date, reason and approver. "
  "It answers the question every auditor asks: when did this step change, and why? "
  "If you hold an SFG20 licence and MRI's module, let the integration manage the content it governs, and keep your local additions separate. "
  "If you don't hold a licence, don't copy the standard into your sets. Write your own, or license it.",
  "visual": {"kind": "multi", "scenes": [
     cards("How Specific Should Each Set Be?", [
       ("Generic", "Easy to govern, too vague", "Generic sets", "amber"),
       ("Asset type + frequency", "Variants only where work differs", "asset type plus frequency", "green"),
       ("Per model", "Explodes in size", "Per model explodes", "amber"),
       ("Per site", "Copies drift apart", "Per site copies drift", "red")], cols=2,
       end="Give every set a readable"),
     {"kind": "window", "title": "Invented coding convention", "start": "Give every set a readable", "end": "Then govern it", "rows": [
       {"t": "Discipline - asset type - frequency - variant", "b": "MEC-AHU-03M · ELE-LTG-12M-STAT", "s": "blue", "at": "a readable, stable code"},
       {"t": "Never reuse a retired code", "s": "red", "at": "never reuse a retired code"}]},
     {"kind": "flow", "heading": "Governing Every Change", "start": "Then govern it", "end": "If you hold an SFG20 licence", "nodes": [
       {"t": "Master instruction ticked", "b": "Only authorised editors", "s": "blue", "at": "Tick master instruction"},
       {"t": "Version and date", "at": "Use the version and version date"},
       {"t": "Test on a device", "b": "Issue and complete a task", "s": "amber", "at": "Test every change"},
       {"t": "Change log", "b": "Code · versions · date · reason · approver", "s": "green", "at": "keep a short change log"}]},
     cards("SFG20: a Licensed Standard", [
       ("Licence and MRI's module", "Integration manages its content; local additions separate", "If you hold an SFG20 licence", "blue"),
       ("No licence", "Don't copy the standard: write your own, or license it", "don't copy the standard", "red")], cols=1,
       start="If you hold an SFG20 licence")]}},
 {"id": "08", "chapter": "The Checklist", "bar": "Checklist", "narration":
  "Here's the checklist. Reference lists agreed before loading. One clear use for each set. Planned sets split by frequency. Key checks structured, with ranges. "
  "Compulsory steps kept to safety, statutory evidence and key values. Estimates from actuals. Skills, permits and regulations linked. "
  "Compulsory documents for certificates. Contract assignment done. Master instruction ticked, version maintained. "
  "And library reports, such as sets with no compulsory steps, reviewed every month. "
  "A question we often hear: if I only fix one thing this month? "
  "Run a report of planned sets with no compulsory steps. That's where tasks close with nothing recorded.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "check", "heading": "Instruction Set Checklist", "end": "A question we often hear", "items": [
       {"t": "Reference lists agreed; one use per set", "at": "Reference lists agreed"},
       {"t": "Planned sets split by frequency; ranges on key checks", "at": "Planned sets split by frequency"},
       {"t": "Compulsory steps: safety, statutory, key values", "at": "Compulsory steps kept to safety"},
       {"t": "Estimates from actuals; skills, permits, regulations linked", "at": "Estimates from actuals"},
       {"t": "Compulsory documents; contract assignment done", "at": "Compulsory documents for certificates"},
       {"t": "Master ticked, versioned; monthly library reports", "at": "Master instruction ticked"}]},
     q("If I only fix one thing this month?"),
     cards("Fix This First", [
       ("Planned sets with no compulsory steps", "Where tasks close with nothing recorded", "Run a report of planned sets", "red")], cols=1,
       start="Run a report of planned sets")]}},
 {"id": "09", "chapter": "Three Takeaways", "bar": "Takeaways", "narration":
  "Let's bring it together. Structure the evidence. Base estimates on actuals. Govern the library like the asset it is. "
  "The full article includes every table from this video. "
  "The voice in this video is synthetic, and every example is invented.",
  "visual": {"kind": "check", "heading": "Three Takeaways", "items": [
     {"t": "Structure the evidence", "at": "Structure the evidence"},
     {"t": "Estimates from actuals", "at": "Base estimates on actuals"},
     {"t": "Govern the library", "at": "Govern the library"}]}},
 end_sec(13, "Next in the series, episode fourteen: planned preventive maintenance in MRI Evolution.",
         "Episode 14: Planned Preventive Maintenance in MRI Evolution", "with every table from this video"),
]
