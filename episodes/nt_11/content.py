# MRI Evolution and MRI Concept, Episode 11: Workflow Automation and Optimisation in MRI Evolution (SCAITECHS Academy new topic NT11).
# Narration = captions. Source: NT11 article v1.0 and long-video script v1.0. Presenter-free narration: presenter and challenger lines are
# spoken by the narrator; challenger questions are shown as a card. Synthetic examples and figures only; editor, trigger and action names generic.
from nt_common import meta, title_sec, end_sec, cards, q

EP = meta(11, 11, "Workflow automation and optimisation in MRI Evolution: three kinds of workflow, writing every rule in five parts before building it, "
                  "process first and what not to automate, assignment and escalation patterns, notifications that get read, optimising rules already live, "
                  "and out-of-hours working with the mobile app.",
          "Area 1 - CAFM / EAM")

EP["sections"] = [
 title_sec(11, "Workflow automation and optimisation in MRI Evolution. From a busy helpdesk to a predictable process."),
 {"id": "01", "chapter": "Where the Value Is, and the Risk", "bar": "Value and risk", "narration":
  "In a facilities helpdesk, workflow is where the biggest gains live. Fewer calls chasing engineers, fewer missed service levels, fewer quotes stuck in somebody's inbox. "
  "It's also where the most confusing problems live. Duplicate emails. Jobs that jump to the wrong status. Escalations at three in the morning. "
  "And a helpdesk that no longer trusts what the system does on its own. "
  "In MRI Evolution, administrators can add and edit workflows without programming, and workflow definitions can be exported as XML. "
  "The editor and the options depend on your release, so we'll focus on design, which doesn't. "
  "A question we often hear: so where do we start? With the editor? "
  "Never with the editor. Start with what the word workflow actually means.",
  "visual": {"kind": "multi", "scenes": [
     cards("Where the Value Is", [
       ("Fewer chasing calls", "", "Fewer calls chasing engineers", "green"),
       ("Fewer missed service levels", "", "fewer missed service levels", "green"),
       ("Fewer stuck quotes", "", "fewer quotes stuck", "green")], cols=3,
       end="It's also where the most confusing problems live"),
     cards("And Where the Risk Is", [
       ("Duplicate emails", "", "Duplicate emails", "red"),
       ("A job jumping status", "", "Jobs that jump to the wrong status", "red"),
       ("An alert at 03:00", "", "Escalations at three in the morning", "red"),
       ("Design, not the editor", "Editors differ by release; XML export of workflows", "we'll focus on design", "blue")], cols=2,
       start="It's also where the most confusing problems live", end="A question we often hear"),
     q("So where do we start? With the editor?")]}},
 {"id": "02", "chapter": "Three Kinds of Workflow", "bar": "Three kinds of workflow", "narration":
  "People use one word for three things. Process flow moves a record through defined states, like the life of a reactive job or a quote approval. "
  "Its risk is steps that don't match real practice, so users work around them. "
  "Automation is the system acting without a person: assigning an engineer, setting a priority, creating a follow-on job. "
  "Its risk is hidden behaviour that nobody remembers configuring. "
  "And notifications and escalations tell someone something. Their risk is noise. Once people stop reading them, they're worse than useless. "
  "A good design uses all three, sparingly, and every piece has an owner and a reason. "
  "A question we often hear: who should that owner be? The system administrator? "
  "The administrator builds and documents the rules. The process owner, usually the helpdesk or service manager, decides what they should do, "
  "and chairs a short monthly review of the measures.",
  "visual": {"kind": "multi", "scenes": [
     cards("One Word, Three Things", [
       ("Process flow", "Reactive job · quote approval. Risk: steps that don't match practice", "Process flow moves a record", "blue"),
       ("Automation", "Assign · set priority · follow-on job. Risk: hidden behaviour", "Automation is the system acting", "amber"),
       ("Notification and escalation", "Tell someone something. Risk: noise", "notifications and escalations tell someone", "red")], cols=3,
       end="A question we often hear"),
     q("Who should that owner be? The system administrator?"),
     cards("Two Owners", [
       ("Administrator", "Builds and documents the rules", "The administrator builds", "blue"),
       ("Process owner", "Decides what rules do; chairs a monthly review", "The process owner", "green")], cols=2,
       start="The administrator builds")]}},
 {"id": "03", "chapter": "Write the Rule Before You Build It", "bar": "Write the rule first", "narration":
  "Whatever your editor looks like, almost every rule has five parts. A trigger: when does it wake up? A condition: does it apply to this record? "
  "An action: what happens? A recipient: who or what is affected? And an exit: does it run once, repeat, or stop? "
  "Here's a synthetic contract clause. Emergency jobs attended within an hour, and the duty supervisor told if nobody's on site within forty-five minutes. "
  "Written as a rule: trigger at forty-five minutes after logging. Condition: priority emergency, and status not on site, completed, closed or cancelled. "
  "Action: notify. Recipient: the duty supervisor for that site, from the rota. Run once. "
  "Written down, three hidden questions jump out. How do we find the duty supervisor out of hours? What if the job is downgraded at forty minutes? "
  "And what if it's logged at ten to midnight, and the email arrives when nobody reads email? Each needs an answer before anyone builds anything. "
  "A question we often hear: isn't that slower than just building it? "
  "By about ten minutes. And it saves the week you'd spend explaining why the rule woke up the wrong person.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "flow", "heading": "Every Rule Has Five Parts", "end": "Here's a synthetic contract clause", "nodes": [
       {"t": "Trigger", "b": "When does it wake up?", "s": "blue", "at": "A trigger"},
       {"t": "Condition", "b": "Does it apply to this record?", "at": "A condition"},
       {"t": "Action", "b": "What happens?", "at": "An action"},
       {"t": "Recipient", "b": "Who or what is affected?", "at": "A recipient"},
       {"t": "Exit or repeat", "b": "Once, repeat or stop?", "s": "green", "at": "And an exit"}]},
     {"kind": "window", "title": "Synthetic clause: emergency attend within 1 hour; duty supervisor told at 45 minutes", "start": "Here's a synthetic contract clause", "end": "Written down, three hidden questions", "rows": [
       {"t": "Trigger", "b": "45 minutes after logging", "at": "trigger at forty-five minutes"},
       {"t": "Condition", "b": "Priority emergency; status not on site, completed, closed or cancelled", "at": "Condition: priority emergency"},
       {"t": "Action", "b": "Notify", "at": "Action: notify"},
       {"t": "Recipient", "b": "Duty supervisor for that site, from the rota", "s": "blue", "at": "Recipient: the duty supervisor"},
       {"t": "Exit", "b": "Run once", "s": "green", "at": "Run once"}]},
     cards("Three Hidden Questions", [
       ("Who is on duty out of hours?", "", "How do we find the duty supervisor", "amber"),
       ("Downgraded at 40 minutes?", "", "downgraded at forty minutes", "amber"),
       ("Logged at 23:50?", "Email arrives when nobody reads email", "ten to midnight", "amber")], cols=1,
       start="Written down, three hidden questions", end="A question we often hear"),
     q("Isn't that slower than just building it?")]}},
 {"id": "04", "chapter": "Process First: What Not to Automate", "bar": "Process first", "narration":
  "Most workflow failures are process failures. The rule did exactly what it was told; it was told the wrong thing. "
  "So sit with the helpdesk, a supervisor and an engineer, and draw what really happens, including the phone calls and spreadsheets. "
  "Then mark where work waits, where people re-key, and where they chase. "
  "Not every pain point deserves automation. Engineers forgetting cause codes? Make the field mandatory at completion. "
  "Two teams arguing over who owns roof leaks? That's a decision, not a rule. A monthly report compiled by hand? That's a scheduled report. "
  "Automate the waiting and the chasing. Fix the rest where it belongs. "
  "A question we often hear: and once we know what to automate? "
  "Draw the target process, and label every automated step with its rule number. That one page becomes your documentation. "
  "When someone asks why a job was reassigned at midnight, the answer is on the drawing, not in somebody's memory.",
  "visual": {"kind": "multi", "scenes": [
     cards("Draw What Really Happens", [
       ("Where work waits", "Queues", "where work waits", "amber"),
       ("Where people re-key", "Phone calls and spreadsheets", "where people re-key", "amber"),
       ("Where they chase", "", "where they chase", "red")], cols=3,
       end="Not every pain point deserves automation"),
     {"kind": "window", "title": "Automate: yes, partly or no?", "start": "Not every pain point deserves automation", "end": "A question we often hear", "rows": [
       {"t": "Engineers forget cause codes", "b": "No rule: mandatory field at completion", "at": "Engineers forgetting cause codes"},
       {"t": "Two teams argue over roof leaks", "b": "No rule: a decision", "s": "amber", "at": "who owns roof leaks"},
       {"t": "Monthly report compiled by hand", "b": "No rule: a scheduled report", "at": "A monthly report compiled by hand"},
       {"t": "Waiting and chasing", "b": "Automate", "s": "green", "at": "Automate the waiting and the chasing"}]},
     q("And once we know what to automate?"),
     cards("The Target Process Drawing", [
       ("Every automated step labelled with its rule number", "One page of documentation", "label every automated step", "green")], cols=1,
       start="Draw the target process")]}},
 {"id": "05", "chapter": "Patterns: Assignment and Escalation", "bar": "Assignment and escalation", "narration":
  "Two patterns appear in almost every contract. First, intelligent assignment. Derive the trade from the problem code, the team from the location, "
  "and in-hours or on-call from the time. If nobody internal is available, go to the approved supplier. And always let the helpdesk override, with a reason. "
  "The classic mistake is assigning to named people. When someone goes on holiday, jobs disappear into an inbox nobody reads. Assign to teams, rotas and roles. "
  "Second, the escalation ladder. At half the target time with no engineer accepted, the team leader sees it on screen. "
  "At three quarters, the duty supervisor gets an email and a text message. Only then, at failure, the contract manager, ideally in a daily digest. "
  "The first two steps prevent failures. The third only reports one. "
  "A question we often hear: and quotes? "
  "Reminder to the approver at forty-eight hours, escalation at five working days. And keep approval limits in one table, not in a separate rule for every approver.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "flow", "heading": "Intelligent Assignment", "end": "The classic mistake", "nodes": [
       {"t": "Problem code → trade", "s": "blue", "at": "Derive the trade from the problem code"},
       {"t": "Location → team", "at": "the team from the location"},
       {"t": "Time → in hours or on call", "at": "in-hours or on-call from the time"},
       {"t": "No resource → approved supplier", "s": "amber", "at": "go to the approved supplier"},
       {"t": "Helpdesk override, with a reason", "s": "green", "at": "let the helpdesk override"}]},
     cards("Teams, Rotas and Roles", [
       ("✗  A named engineer", "On holiday: jobs vanish into an unread inbox", "assigning to named people", "red"),
       ("✓  Team · rota · role", "", "Assign to teams, rotas and roles", "green")], cols=2,
       start="The classic mistake", end="Second, the escalation ladder"),
     {"kind": "flow", "heading": "The Escalation Ladder", "start": "Second, the escalation ladder", "end": "A question we often hear", "nodes": [
       {"t": "50%: team leader", "b": "On screen", "s": "green", "at": "At half the target time"},
       {"t": "75%: duty supervisor", "b": "Email and text message", "s": "amber", "at": "At three quarters"},
       {"t": "100%: contract manager", "b": "Daily digest", "s": "red", "at": "Only then, at failure"}]},
     q("And quotes?"),
     cards("Quotes", [
       ("48 hours: reminder", "", "Reminder to the approver", "amber"),
       ("5 working days: escalation", "", "escalation at five working days", "red"),
       ("Approval limits in one table", "Not a rule per approver", "keep approval limits in one table", "green")], cols=3,
       start="Reminder to the approver")]}},
 {"id": "06", "chapter": "Notifications: Less Is More", "bar": "Notifications", "narration":
  "Let's talk about the inbox. Every notification should ask the reader to do something. If it doesn't, it belongs on a dashboard. "
  "A synthetic contract manager receives four hundred and ten workflow emails a week. Three hundred of them are job logged and job completed. "
  "No action needed, so they move to a dashboard and a weekly report. Seventy individual failure emails become one daily digest. "
  "What's left, around fifty-five a week, all need action. And the contract manager starts reading them again. "
  "Write subject lines that say what, where, how late, and what to do. Send to roles, not names. "
  "And respect the hour: out-of-hours alerts go by text to the person on call, not by email to an empty office. "
  "Count notifications per recipient every month, and agree a threshold. When someone crosses it, review the rules that feed them, before they set up an inbox filter. "
  "One more rule: never test on real people. Point test notifications at a test mailbox. "
  "Forty escalation emails to a client's head of estates is a story that gets told for years.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "flow", "heading": "Synthetic: 410 Workflow Emails a Week", "end": "Write subject lines", "nodes": [
       {"t": "410 a week", "b": "Before", "s": "red", "at": "four hundred and ten workflow emails"},
       {"t": "300 to a dashboard", "b": "Job logged · job completed", "at": "Three hundred of them"},
       {"t": "70 into one daily digest", "b": "Target failed", "s": "amber", "at": "Seventy individual failure emails"},
       {"t": "About 55 left", "b": "Every one needs action", "s": "green", "at": "around fifty-five a week"}]},
     {"kind": "window", "title": "Notifications that get read", "start": "Write subject lines", "rows": [
       {"t": "EMERGENCY – North Park N-B 02 – no engineer on site – 45 min", "b": "What, where, how late, what to do", "s": "blue", "at": "Write subject lines"},
       {"t": "Roles, not names", "b": "", "at": "Send to roles, not names"},
       {"t": "Out of hours: text to on call", "b": "Not email to an empty office", "s": "amber", "at": "respect the hour"},
       {"t": "Monthly count per recipient", "b": "Threshold, then review the rules", "at": "Count notifications per recipient"},
       {"t": "Never test on real people", "b": "Use a test mailbox", "s": "red", "at": "never test on real people"}]}]}},
 {"id": "07", "chapter": "Optimising What's Already Live", "bar": "Optimising live rules", "narration":
  "Most of you inherit workflow rather than design it. Optimisation is a loop. "
  "First, inventory every active rule, with its owner and the last time it fired. Rules silent for a year are candidates for retirement. "
  "Second, look for conflicts. Two rules setting the same field. An auto-assign rule that re-fires and undoes the helpdesk's reassignment. "
  "Chain reactions. Old and new escalations both still live. "
  "Third, measure. Time to assign, override rate, escalation rate, quote approval time. "
  "If you report in Power BI, extract the status history, not just the current status. "
  "Then change one thing, and measure again, for two to four weeks, so you know which change made the difference. "
  "In one synthetic team, thirty-eight per cent of auto-assignments were overridden. By trade, electrical stood at seventy per cent. "
  "The team had split into small power and high voltage specialists, but the rule still knew one electrical trade. "
  "One new problem code split, and overrides fell to twelve per cent.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "flow", "heading": "Optimisation Is a Loop", "end": "In one synthetic team", "nodes": [
       {"t": "Inventory", "b": "Owner and last fired; silent a year → retire?", "s": "blue", "at": "inventory every active rule"},
       {"t": "Conflicts", "b": "Same field · re-firing · chains · old and new both live", "s": "amber", "at": "look for conflicts"},
       {"t": "Measure", "b": "Assign · override · escalation · quote approval", "at": "Third, measure"},
       {"t": "Change one thing", "b": "Measure again for two to four weeks", "s": "green", "at": "change one thing"}]},
     {"kind": "window", "title": "Synthetic: override rate by trade", "start": "In one synthetic team", "rows": [
       {"t": "All auto-assignments", "b": "38% overridden", "s": "amber", "at": "thirty-eight per cent"},
       {"t": "Electrical", "b": "70% overridden", "s": "red", "at": "electrical stood at seventy per cent"},
       {"t": "Root cause", "b": "Small power and high voltage, but one electrical trade in the rule", "at": "small power and high voltage"},
       {"t": "After one problem code split", "b": "Electrical 12%", "s": "green", "at": "overrides fell to twelve per cent"}]}]}},
 {"id": "08", "chapter": "Out of Hours and the Mobile App", "bar": "Out of hours and mobile", "narration":
  "Out of hours is where rules are tested for real. Check the contract's working calendar. Assign from the on-call rota. Tell the engineer by app task and text. "
  "No acceptance in fifteen minutes, try the second on call. At thirty, a phone call to the duty manager. "
  "And at seven in the morning, the helpdesk sees a list of everything that happened overnight. "
  "In our synthetic example, the weakest link wasn't the rule. It was the rota. "
  "A perfect rule pointing at an out-of-date rota is worse than no rule, because everyone assumes the system has it covered. "
  "Many rules depend on engineers updating status on the mobile app. If adoption is poor, escalations fire on jobs that are actually progressing. "
  "So measure app adoption first. If fewer than about nine in ten jobs have an on site status, fix that before adding rules. "
  "A question we often hear: what about alarms from the building management system? "
  "Make sure the same alarm arriving twice can't create two jobs, and that failed messages land somewhere visible, with an owner.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "flow", "heading": "The Out-of-Hours Path", "end": "In our synthetic example", "nodes": [
       {"t": "Calendar check", "s": "blue", "at": "Check the contract's working calendar"},
       {"t": "On-call rota", "b": "App task and text", "at": "Assign from the on-call rota"},
       {"t": "15 minutes", "b": "Second on call", "s": "amber", "at": "No acceptance in fifteen minutes"},
       {"t": "30 minutes", "b": "Phone call to the duty manager", "s": "red", "at": "At thirty"},
       {"t": "07:00", "b": "Overnight list for the helpdesk", "s": "green", "at": "at seven in the morning"}]},
     cards("Fix the Foundations First", [
       ("The rota", "The weakest link, not the rule", "It was the rota", "red"),
       ("Mobile adoption: 72% on site set", "Below about nine in ten: fix adoption first", "measure app adoption first", "amber")], cols=1,
       start="In our synthetic example", end="A question we often hear"),
     q("What about alarms from the building management system?"),
     cards("Building Management Alarms", [
       ("One alarm, one job", "Twice in, never two jobs", "the same alarm arriving twice", "green"),
       ("Failed messages visible", "With an owner", "failed messages land somewhere visible", "amber")], cols=2,
       start="Make sure the same alarm")]}},
 {"id": "09", "chapter": "Three Takeaways", "bar": "Takeaways", "narration":
  "Let's bring it together. Process before rules. Roles, not names. Escalate before failure, then measure and refine. "
  "The full article includes the workflow register, the patterns and the checklist. "
  "The voice in this video is synthetic, and every example and figure is invented.",
  "visual": {"kind": "check", "heading": "Three Takeaways", "items": [
     {"t": "Process before rules", "at": "Process before rules"},
     {"t": "Roles, not names", "at": "Roles, not names"},
     {"t": "Escalate before failure, then measure", "at": "Escalate before failure"}]}},
 end_sec(11, "Coming up in the Academy: the mobilisation toolkit, and how Excel and Word templates get a new contract off to a clean start.",
         "Next: Instruction Sets in MRI Evolution", "with the workflow register and checklist"),
]
