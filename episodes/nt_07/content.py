# New topic NT07: Workflow Design and Optimisation in Maximo and Maximo Application Suite 9 (Workflows and Automation, Episode 1). Narration = captions.
# Source: NT07 article v1.0 and long-video script v1.0 (Drive NEW_TOPICS_Dec2026). Presenter-free narration; challenger questions shown as a card. Synthetic examples only.
import json, os
import series
import series_cafm_extra as cx
from series_cafm_extra import title_sec, end_sec
from series_evom import cards

CODE = "WFA"
cx.SERIES[CODE] = {"label": "Workflows and Automation", "count": 3, "presenter": "auto", "folder": "nt"}
cx.TITLES[CODE] = {
    1: "Workflow Design and Optimisation in Maximo and Maximo Application Suite 9",
    2: "Workflow Design and Optimisation in MRI Concept",
    3: "Migrating Workflows From IBM Maximo 7 to MRI Evolution",
}
_PRE = [
    (r"\bWFTRANSACTION\b", '<sub alias="W F transaction">WFTRANSACTION</sub>'),
    (r"\bWFASSIGNMENT\b", '<sub alias="W F assignment">WFASSIGNMENT</sub>'),
    (r"\bWFINSTANCE\b", '<sub alias="W F instance">WFINSTANCE</sub>'),
    (r"\bWOSTATUS\b", '<sub alias="W O status">WOSTATUS</sub>'),
    (r"\bFSI\b", '<sub alias="F S I">FSI</sub>'),
]
if not getattr(series, "_wfa_extended", False):
    series.SUBS[:0] = _PRE
    series._wfa_extended = True


def q(text, anchor):
    return cards("A Question We Often Hear", [(text, "", anchor, "amber")], cols=1, start=anchor)


def build(here, ep, theme, area):
    res = cx.build_cafm(here, ep)
    p = os.path.join(here, "episode.json")
    j = json.load(open(p))
    j.update({"name": ep["name"], "theme": theme, "area": area, "presenter": "auto", "engine": "auto", "max_seconds": 840})
    json.dump(j, open(p, "w"), indent=1)
    return res


def meta(n, nt, summary, tags):
    ep = cx.ep_meta(CODE, n, f"NEW TOPICS December 2026: {nt} article v1.0 and long-video script v1.0 (scaitechs.com, Insights)", version="1.0")
    ep.update({"name": f"{nt}_v1.0", "narration": f"{nt}_Narration_v1.0", "date": "20 December 2026", "summary": summary,
               "article_url": "https://www.scaitechs.com/insights", "tags": tags})
    return ep

THEME, AREA = "maximo", "Area 1 - CAFM / EAM (cross-link Area 2)"
EP = meta(1, "NT07",
          "How to design and optimise workflow in IBM Maximo and Maximo Application Suite 9: when workflow is the right tool, the eight node types, "
          "a worked approval-by-cost example, roles and time limits, four read-only monitoring queries, what changes in Maximo Application Suite 9, "
          "and a design review checklist.",
          "#IBMMaximo #MaximoApplicationSuite #Workflow #EAM #AssetManagement #Automation")
EP["sections"] = [
 title_sec(CODE, 1),
 {"id": "01", "chapter": "When Workflow Becomes a Maze", "bar": "When workflow becomes a maze", "narration":
  "Most Maximo workflows start small and sensible. Five years later, they have thirty nodes, approvals assigned to people who left, and an inbox nobody trusts. Nobody dares to touch them. "
  "Workflow is one of the most powerful features in Maximo. Used well, it turns a status model into a controlled process with a clean audit trail. "
  "Used badly, it hides records where no one can see them, and slows the database every time someone saves a work order. "
  "Today we'll design one properly, measure it in production, and see what changes when you move to Maximo Application Suite 9. "
  "A question we often hear: isn't a big workflow just a sign of a complex business? "
  "Sometimes. More often, it's a sign that rules ended up in nodes, and people ended up in roles. Both can be fixed.",
  "visual": {"kind": "multi", "scenes": [
     cards("From Five Nodes to a Maze", [
       ("Year one", "Five tidy nodes, one clear purpose", "start small and sensible", "green"),
       ("Year five", "Thirty nodes · leavers in roles · an inbox nobody trusts", "Five years later", "red"),
       ("Used well", "A controlled process with a clean audit trail", "Used well", "blue"),
       ("Used badly", "Hidden records · slower saves", "Used badly", "amber")], cols=2, end="A question we often hear"),
     q("Isn't a big workflow just a sign of a complex business?", "A question we often hear")]}},
 {"id": "02", "chapter": "Is It Really a Workflow?", "bar": "Is it really a workflow?", "narration":
  "Before you draw a single node, ask one question. Does a person have to make a decision? If not, you probably don't need workflow at all. "
  "Closing old work orders every night is an escalation. Setting one field from another is an automation script. "
  "Sending an approved purchase order to finance belongs to integration, with its own retries and error queues. "
  "Workflow earns its place when someone must approve, reject or sign off, and the order of those steps must be enforced and recorded. "
  "Keep it for those jobs, and the processes you build will stay small. "
  "A question we often hear: but one workflow for everything is easier to support, isn't it? "
  "It looks easier on paper. In practice, every record that starts a process writes history, takes a slot in the engine, and has to be tested on every change. "
  "A process that only exists to send an email is cost without control.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "window", "title": "Requirement  →  Better tool", "rows": [
       {"t": "Close old work orders nightly", "b": "Escalation", "at": "Closing old work orders every night"},
       {"t": "Default one field from another", "b": "Automation script", "at": "Setting one field from another"},
       {"t": "Send an approved PO to finance", "b": "Integration, with retries and error queues", "at": "Sending an approved purchase order"},
       {"t": "Spend approval", "b": "Workflow", "s": "green", "at": "Workflow earns its place"},
       {"t": "Permit before release", "b": "Workflow", "s": "green", "at": "the order of those steps must be enforced"}],
      "side": [{"t": "The one test", "b": "Does a person have to make a decision?", "s": "amber", "at": "Does a person have to make a decision?"}],
      "end": "A question we often hear"},
     q("But one workflow for everything is easier to support, isn't it?", "A question we often hear")]}},
 {"id": "03", "chapter": "The Building Blocks", "bar": "Building blocks", "narration":
  "The Workflow Designer gives you eight node types. Start and stop. Task nodes, which create an assignment for a role. Condition nodes, which test the record. "
  "Interaction nodes, which open a dialog for the user. Manual input, which offers a choice. Subprocesses, for reusable blocks. And wait nodes, which pause until something happens. "
  "Lines carry the outcome. Solid black is positive, dashed red is negative. Each line can carry an action, so the status changes exactly when the route is taken, never by hand afterwards. "
  "Underneath, everything is data. Processes, nodes and lines in their own tables. Every assignment in WFASSIGNMENT. Every running process in WFINSTANCE. "
  "And every routing event, forever, in WFTRANSACTION. Keep those names in mind; we'll query them later. "
  "One choice confuses many teams. Use an interaction node when the user must complete something before the record moves on. "
  "Use manual input when the user simply chooses between a few routes. And after every upgrade, retest interaction nodes, because the dialogs they open can change.",
  "visual": {"kind": "multi", "scenes": [
     cards("Eight Node Types", [
       ("Start · Stop", "Every path ends", "Start and stop", "blue"),
       ("Task", "An assignment for a role", "Task nodes", "blue"),
       ("Condition", "Tests the record", "Condition nodes", "blue"),
       ("Interaction", "Opens a dialog", "Interaction nodes", "blue"),
       ("Manual input", "Offers a choice", "Manual input, which offers", "blue"),
       ("Subprocess · Wait", "Reusable blocks · pause until something happens", "Subprocesses", "blue")], cols=3, end="Underneath, everything is data"),
     cards("Everything Is Data", [
       ("WFPROCESS · WFNODE · WFACTION", "Processes, nodes and lines", "Processes, nodes and lines", "blue"),
       ("WFASSIGNMENT", "Every assignment", "Every assignment in WFASSIGNMENT", "green"),
       ("WFINSTANCE", "Every running process", "Every running process", "green"),
       ("WFTRANSACTION", "Every routing event, forever", "every routing event, forever", "amber")], cols=2, start="Underneath, everything is data", end="One choice confuses many teams"),
     cards("Interaction or Manual Input?", [
       ("Interaction node", "The user must complete a field before the record moves on", "Use an interaction node", "blue"),
       ("Manual input", "The user chooses between a few routes", "Use manual input", "green"),
       ("After every upgrade", "Retest interaction nodes", "retest interaction nodes", "amber")], cols=1, start="One choice confuses many teams")]}},
 {"id": "04", "chapter": "Worked Example: Approval by Cost", "bar": "Approval by cost", "narration":
  "Here's a synthetic requirement. Work orders above five thousand need the supervisor. Above twenty five thousand, they also need the cost-centre manager. "
  "Emergencies are released immediately and reviewed afterwards. Rejections go back to planning, with a reason. "
  "Start with the status model, not the org chart. Which statuses, and who may move the record between them. The workflow then simply enforces that model. "
  "The result is eleven nodes. Two conditions decide the route. Two task nodes ask exactly one question each. "
  "Every negative line carries an action group: status back to planning, a memo, and a message to the planner. Every path ends in a stop. "
  "A question we often hear: our first draft of this had twenty-two nodes. Where did the other eleven go? "
  "Mostly into data. The first draft usually has a node for every manager level, each with its own threshold typed in. "
  "Move the limits into a small table, read them from one condition, and finance can change a limit without a new process revision. "
  "A custom condition script does that in about ten lines. And because it's a script, not a Java class, it moves between environments without a build.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "flow", "heading": "Approval by Cost (Synthetic)", "nodes": [
       {"t": "Status model first", "b": "WAPPR → APPR, or back to WPLAN", "s": "blue", "at": "Start with the status model"},
       {"t": "Emergency?", "b": "Release now, review afterwards", "s": "amber", "at": "Emergencies are released immediately"},
       {"t": "Above 5,000", "b": "Supervisor task", "at": "Work orders above five thousand"},
       {"t": "Above 25,000", "b": "Plus cost-centre manager", "at": "Above twenty five thousand"},
       {"t": "Rejected", "b": "Back to planning · memo · message", "s": "red", "at": "Every negative line carries an action group"},
       {"t": "Eleven nodes", "b": "Every path ends in a stop", "s": "green", "at": "The result is eleven nodes"}], "end": "A question we often hear"},
     {"kind": "code2", "heading": "Twenty-Two Nodes or Eleven?", "start": "A question we often hear",
      "left": {"title": "First draft", "rows": [
        {"t": "A node per manager level", "b": "Threshold typed into each node", "at": "a node for every manager level", "s": "red"}]},
      "right": {"title": "Redesign", "rows": [
        {"t": "One condition reading limits from data", "b": "Finance changes a limit without a new revision", "at": "Move the limits into a small table", "s": "green"},
        {"t": "evalresult = total > limit", "b": "About ten lines of script; no build", "at": "A custom condition script"}]}}]}},
 {"id": "05", "chapter": "Rules, Roles and Time Limits", "bar": "Roles and time limits", "narration":
  "Assign to roles, never to named people. Resolve the role from the record, from a group, or from a script. And always design the fallback. "
  "A role that resolves to nobody is the most common reason a record goes missing. It isn't in anyone's inbox, so nobody ever complains about it. "
  "Next, time. Every assignment gets a time limit and an escalation. A reminder before the deadline, a wider message at the deadline, and reassignment after that. "
  "The exact mechanics vary slightly by release. The rule doesn't: nothing waits forever without someone being told. "
  "A question we often hear: and wait nodes? We use them for permits. "
  "Wait nodes are fine, with one condition. Give them a timeout path. A wait node with no exit collects records quietly for years. "
  "And on a busy object, every save is checked against the wait condition, so keep that condition light. "
  "A quick rule for conditions. If it fits on one line and uses only fields of the main object, keep the expression in the node, where analysts can read it. "
  "Anything heavier belongs in a named script with a comment that explains the business rule. "
  "And avoid database-specific functions in stored expressions. They break the day the database changes, say from ORACLE or SQL SERVER to DB2.",
  "visual": {"kind": "multi", "scenes": [
     cards("Roles, Not People", [
       ("From the record", "e.g. the supervisor field", "Resolve the role from the record", "blue"),
       ("Person group", "Shared queue with members", "from a group", "blue"),
       ("Script with fallback", "Always design the fallback", "always design the fallback", "green"),
       ("Named person", "Never: leavers keep records", "never to named people", "red")], cols=2, end="Next, time"),
     {"kind": "flow", "heading": "Escalation Timeline", "start": "Next, time", "end": "A question we often hear", "nodes": [
       {"t": "75%", "b": "Reminder to the assignee", "at": "A reminder before the deadline"},
       {"t": "100%", "b": "Wider message, fallback group", "s": "amber", "at": "a wider message at the deadline"},
       {"t": "200%", "b": "Reassign with a memo", "s": "red", "at": "reassignment after that"}]},
     q("And wait nodes? We use them for permits.", "A question we often hear"),
     {"kind": "window", "title": "Expression in the node  or  Automation script", "start": "A quick rule for conditions", "rows": [
       {"t": "One line, main-object fields", "b": "Expression in the node", "s": "green", "at": "If it fits on one line"},
       {"t": "Related records, limits as data", "b": "Named script with a business-rule comment", "at": "Anything heavier belongs in a named script"},
       {"t": "Database-specific functions", "b": "Avoid: they break when ORACLE or SQL SERVER becomes DB2", "s": "red", "at": "avoid database-specific functions"}]}]}},
 {"id": "06", "chapter": "Measuring a Live Workflow", "bar": "Measuring a live workflow", "narration":
  "Optimisation starts with numbers, not opinions. Four read-only queries tell you most of what you need. "
  "First, active assignments by age, per node. One node usually holds most of the backlog, and that's where to look first. "
  "Second, instances that are active but have no assignment. They're usually sitting in wait nodes, or orphaned after a failed action. "
  "Third, assignments held by people who are no longer active. Every row is a record nobody will ever approve. "
  "In one synthetic example, a pharmaceutical manufacturer found a hundred and twenty work orders a month sitting with former quality reviewers. "
  "One query, five minutes. The redesign used one group role and a subprocess, and approval time fell from six and a half days to under two. "
  "Fourth, history growth. If WFTRANSACTION climbs every year and nobody has agreed a retention period, the inbox will slow down. Agree retention with audit, and archive. "
  "A question we often hear: what if most instances end straight away? "
  "Then don't start them. In a synthetic hotel group, most guest requests ended at the first condition. "
  "Starting the process only for qualifying requests cut instances by more than eighty per cent.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "window", "title": "Four read-only queries (run on a copy)", "rows": [
       {"t": "1. Active assignments by age, per node", "b": "One node usually holds most of the backlog", "s": "blue", "at": "active assignments by age"},
       {"t": "2. Active instances with no assignment", "b": "Wait nodes, or orphaned after a failed action", "at": "instances that are active but have no assignment"},
       {"t": "3. Assignments held by inactive people", "b": "Records nobody will ever approve", "s": "red", "at": "assignments held by people who are no longer active"},
       {"t": "4. WFTRANSACTION rows per year", "b": "Agree retention with audit", "s": "amber", "at": "history growth"}],
      "side": [{"t": "Synthetic: a pharmaceutical manufacturer", "b": "120 work orders a month with leavers · approval 6.5 days → under 2", "s": "green", "at": "a pharmaceutical manufacturer"}],
      "end": "A question we often hear"},
     cards("A Question We Often Hear", [
       ("What if most instances end straight away?", "Then don't start them", "A question we often hear", "amber"),
       ("Synthetic: a hotel group", "Start only qualifying requests: more than 80% fewer instances", "a synthetic hotel group", "green")],
       cols=1, start="A question we often hear")]}},
 {"id": "07", "chapter": "What Changes in Maximo Application Suite 9", "bar": "Maximo Application Suite 9", "narration":
  "Moving to Maximo Application Suite 9 doesn't change the workflow engine conceptually. The Workflow Designer, roles, actions and escalations are all still there, "
  "and your processes upgrade with the database. What changes is the platform around them. "
  "Custom Java classes in roles, actions or conditions must be packaged into the customisation archive and built into the image. "
  "That's the most frequent workflow blocker in an upgrade. Most of those classes are a dozen lines of logic. Rewrite them as automation scripts, and the dependency disappears for good. "
  "In a synthetic data-centre example, a custom role class that found the shift lead was missed in the inventory. Every permit routed to nobody. "
  "The fix was a script, a fallback group, and a condition that stops the process with a clear message if no shift lead exists. "
  "A question we often hear: anything new worth using? "
  "The JSON API can start and route workflow, so a portal can raise approvals without copying the rules. "
  "Check what your release supports in Maximo Mobile and the newer role-based apps. And watch cron timing and time zones after the move. "
  "One more point for cutover. Instances already running carry on with the revision they started on, so a fixed path doesn't fix records already inside it. "
  "Count active instances and assignments per process before and after the upgrade, and make sure the numbers match.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "window", "title": "Maximo 7.6.1.x  →  Maximo Application Suite 9", "rows": [
       {"t": "Workflow Designer, roles, actions, escalations", "b": "Still there; processes upgrade with the database", "s": "green", "at": "The Workflow Designer, roles, actions and escalations"},
       {"t": "Custom Java in roles, actions, conditions", "b": "Customisation archive, built into the image", "s": "red", "at": "Custom Java classes"},
       {"t": "Rewrite as automation scripts", "b": "The dependency disappears", "s": "green", "at": "Rewrite them as automation scripts"},
       {"t": "Synthetic: a data-centre operator", "b": "Every permit routed to nobody in the first test", "s": "amber", "at": "a synthetic data-centre example"}],
      "end": "A question we often hear"},
     cards("Worth Using · To Confirm for Your Release", [
       ("JSON API", "Start and route workflow from a portal", "The JSON API can start", "blue"),
       ("Maximo Mobile and role-based apps", "Check workflow support in your release", "Check what your release supports", "amber"),
       ("Cron timing and time zones", "Watch them after the move", "watch cron timing", "amber")], cols=1, start="A question we often hear", end="One more point for cutover"),
     cards("Cutover: Running Instances", [
       ("Old revision keeps running", "A fixed path doesn't fix records already inside", "Instances already running", "amber"),
       ("Reconcile", "Active instances and assignments, before and after", "Count active instances", "green")], cols=1, start="One more point for cutover")]}},
 {"id": "08", "chapter": "The Design Review Checklist", "bar": "Checklist", "narration":
  "Let's bring it together. Here's the checklist we'd want signed off before any new process goes live. "
  "A person really makes a decision. The workflow enforces a documented status model. Every path ends. Every task asks one question. "
  "Thresholds live in data. No role is a named person, and every role has a fallback. Every assignment and every wait node has a time limit. "
  "Changes go into new revisions, tested before activation. Custom Java is inventoried. And active instances are reconciled before and after every upgrade.",
  "visual": {"kind": "check", "heading": "Design Review Checklist", "items": [
     {"t": "A person really decides", "at": "A person really makes a decision"},
     {"t": "Documented status model", "at": "documented status model"},
     {"t": "Every path ends · one question per task", "at": "Every path ends"},
     {"t": "Thresholds in data", "at": "Thresholds live in data"},
     {"t": "Roles, not people, with fallbacks", "at": "No role is a named person"},
     {"t": "Time limits everywhere", "at": "has a time limit"},
     {"t": "New revisions, tested first", "at": "Changes go into new revisions"},
     {"t": "Custom Java inventoried · instances reconciled", "at": "Custom Java is inventoried"}]}},
 {"id": "09", "chapter": "Three Takeaways", "bar": "Takeaways", "narration":
  "Three ideas to take away. Workflow only for decisions. Rules in data, roles not people. Measure, then optimise. "
  "The voice in this video is synthetic, and every example is invented.",
  "visual": {"kind": "check", "heading": "Three Takeaways", "items": [
     {"t": "Workflow only for decisions", "at": "Workflow only for decisions"},
     {"t": "Rules in data, roles not people", "at": "Rules in data, roles not people"},
     {"t": "Measure, then optimise", "at": "Measure, then optimise"}]}},
 end_sec(CODE, 1, "with the monitoring queries and the worked example"),
]
