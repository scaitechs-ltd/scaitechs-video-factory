# New topic NT09: Migrating Workflows From IBM Maximo 7 to MRI Evolution (Workflows and Automation, Episode 3). Narration = captions.
# Source: NT09 article v1.0 and long-video script v1.0 (Drive NEW_TOPICS_Dec2026). MRI Evolution statements limited to public material. Synthetic examples only.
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

THEME, AREA = "mri", "Area 2 - Solution Architecture, Migration and Modernisation (cross-link Area 1)"
EP = meta(3, "NT09",
          "How to migrate workflows from IBM Maximo 7 to MRI Evolution: why workflows don't migrate, two products and two ways of thinking, "
          "finding every rule, keep, simplify, replace or retire, a side-by-side worked example, statuses and records in flight at cutover, "
          "and proving the new system makes the same decisions.",
          "#IBMMaximo #MRIEvolution #CAFM #DataMigration #Workflow #FacilitiesManagement")
EP["sections"] = [
 title_sec(CODE, 3),
 {"id": "01", "chapter": "Workflows Don't Migrate", "bar": "Workflows don't migrate", "narration":
  "In most migration plans, workflows get one line: reconfigure in target. That line hides some of the hardest work in the programme. "
  "Here's the uncomfortable truth. Workflows don't migrate. No tool reads a Maximo process and writes an MRI Evolution configuration, "
  "and there shouldn't be one, because the two products model a process in different ways. "
  "What you migrate is the business intent. Who decides, on what evidence, within what time, and what happens next. "
  "A question we often hear: so we just rebuild everything from scratch? "
  "You rebuild what the business still needs, in the way the target is designed to work. Usually that's a lot less than what you have today. "
  "In this episode, we'll find every rule hidden in a Maximo 7 system, decide which ones still matter, map them to the target, "
  "handle the records caught halfway through a process at cutover, and prove after go-live that the new system makes the same decisions.",
  "visual": {"kind": "multi", "scenes": [
     cards("One Line in the Plan", [
       ("Workflows: reconfigure in target", "One line hiding dozens of items", "reconfigure in target", "red"),
       ("Workflows don't migrate", "No tool converts a Maximo process", "Workflows don't migrate", "amber"),
       ("Business intent does", "Who decides · on what evidence · by when · what next", "What you migrate is the business intent", "green")], cols=1, end="A question we often hear"),
     q("So we just rebuild everything from scratch?", "A question we often hear"),
     {"kind": "flow", "heading": "This Episode", "start": "In this episode", "nodes": [
       {"t": "Find every rule", "b": "Not just processes", "at": "find every rule"},
       {"t": "Decide", "b": "Which rules still matter", "at": "decide which ones still matter"},
       {"t": "Map", "b": "To the target", "at": "map them to the target"},
       {"t": "Records in flight", "b": "At cutover", "s": "amber", "at": "caught halfway through a process"},
       {"t": "Prove", "b": "Same decisions after go-live", "s": "green", "at": "makes the same decisions"}]}]}},
 {"id": "02", "chapter": "Two Products, Two Ways of Thinking", "bar": "Two ways of thinking", "narration":
  "In Maximo 7, a workflow is an explicit graph. Start, task, condition, wait and stop nodes, joined by lines that carry actions. Around it sit escalations, automation scripts and status rules. "
  "MRI Evolution comes from a different family. It was previously Concept Evolution, from FSI, which MRI Software acquired in twenty twenty-one. "
  "MRI's public material describes helpdesk, planned maintenance, SLA monitoring, automated escalation, mobile apps and open APIs. "
  "Its public procurement listing says administrators add and edit workflows through configuration, without programming. "
  "So much of what Maximo expresses as nodes, the target expresses as configuration of approvals, statuses, SLAs and notifications. "
  "The exact options depend on your release and modules. Confirm them with your configurator before you design anything. "
  "A question we often hear: isn't configuration without code more limited than a full workflow engine? "
  "In some places, yes, and that's healthy. A configurable approval with a threshold and a time limit is easier to change, easier to test and easier to hand over than a seventeen-node graph. "
  "Where the target really can't express a rule, agree the alternative early, not in the last test cycle.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "code2", "heading": "Two Ways of Thinking", "end": "So much of what Maximo expresses",
      "left": {"title": "IBM Maximo 7", "rows": [
        {"t": "An explicit graph", "b": "Start · task · condition · wait · stop", "s": "blue", "at": "a workflow is an explicit graph"},
        {"t": "Around it", "b": "Escalations · automation scripts · status rules", "at": "Around it sit escalations"}]},
      "right": {"title": "MRI Evolution", "rows": [
        {"t": "Previously Concept Evolution", "b": "FSI, acquired by MRI Software in 2021", "at": "previously Concept Evolution"},
        {"t": "Configuration, without programming", "b": "Per the public procurement listing", "s": "green", "at": "through configuration, without programming"}]}},
     {"kind": "window", "title": "Concept mapping (confirm for your release)", "start": "So much of what Maximo expresses", "end": "A question we often hear", "rows": [
       {"t": "Task node", "b": "Approval step", "at": "configuration of approvals"},
       {"t": "Condition node", "b": "Rule", "at": "So much of what Maximo expresses"},
       {"t": "Escalation", "b": "SLA threshold", "at": "statuses, SLAs and notifications"},
       {"t": "Communication template", "b": "Notification", "s": "amber", "at": "Confirm them with your configurator"}]},
     q("Isn't configuration without code more limited than a workflow engine?", "A question we often hear")]}},
 {"id": "03", "chapter": "Find Every Rule, Not Just Processes", "bar": "Find every rule", "narration":
  "The first mistake is to count only workflow processes. A user who says it goes to the area manager when the quote is over the limit "
  "doesn't care whether that's a task node, an escalation or a script. Inventory all of them. In our experience, escalations and scripts carry about half of the real rules. "
  "Then measure. The most valuable query in the whole discovery reads WFTRANSACTION and counts routing events per node over the last year. "
  "It shows which branches the business really uses, and which exist only on the diagram. "
  "Do the same for statuses. Read the status history in WOSTATUS and build the real transition matrix. "
  "It's almost always simpler than the documented one, and it's the matrix you'll map, not the one in the old design document. "
  "A question we often hear: why not just ask the users what they do? "
  "Ask them too. But the database never forgets a branch, and it never remembers one that didn't happen.",
  "visual": {"kind": "multi", "scenes": [
     cards("Inventory Every Mechanism", [
       ("Workflow processes", "", "count only workflow processes", "blue"),
       ("Escalations · automation scripts", "About half of the real rules", "escalations and scripts carry about half", "amber"),
       ("Roles · actions · communication templates", "", "Inventory all of them", "blue"),
       ("Status lists · cron tasks", "", "Inventory all of them", "blue")], cols=2, end="Then measure"),
     {"kind": "window", "title": "Discovery queries (read-only copy)", "start": "Then measure", "end": "A question we often hear", "rows": [
       {"t": "WFTRANSACTION, last 12 months", "b": "Routing events per process and node", "s": "blue", "at": "reads WFTRANSACTION"},
       {"t": "Branches with zero traffic", "b": "Exist only on the diagram", "s": "amber", "at": "exist only on the diagram"},
       {"t": "WOSTATUS history", "b": "The real transition matrix", "s": "green", "at": "build the real transition matrix"}]},
     q("Why not just ask the users what they do?", "A question we often hear")]}},
 {"id": "04", "chapter": "Keep, Simplify, Replace or Retire", "bar": "Keep, simplify, replace, retire", "narration":
  "Every item in the inventory gets one of four decisions. Keep: the rule must exist in the target. Simplify: keep the intent, drop the branches nobody uses. "
  "Replace: the target does it natively, often with an SLA or an approval setting. Retire: it isn't needed any more. "
  "In a synthetic university example, nine of twenty-six processes hadn't started a single instance in more than a year. Three belonged to a building programme that had finished. "
  "Retiring them, merging similar approvals and replacing reminders with SLA thresholds cut the workflow configuration effort by about forty per cent. "
  "For everything you keep, write a one-page business intent card. Trigger, decision, decision maker, evidence, time limit, what happens on approval and on rejection, the exceptions and the volume. "
  "No node names, no table names. It becomes the specification and the source of your tests. "
  "A question we often hear: who should sign the card? "
  "The process owner, not the project. If nobody will sign a card, that's usually the clearest sign the process can be retired.",
  "visual": {"kind": "multi", "scenes": [
     cards("Four Decisions", [
       ("Keep", "The rule must exist in the target", "Keep: the rule", "blue"),
       ("Simplify", "Keep the intent, drop unused branches", "Simplify: keep the intent", "blue"),
       ("Replace", "Native SLA or approval setting", "Replace: the target does it natively", "green"),
       ("Retire", "Not needed any more", "Retire: it isn't needed", "amber")], cols=2, end="For everything you keep"),
     {"kind": "window", "title": "Business intent card", "start": "For everything you keep", "end": "A question we often hear", "rows": [
       {"t": "Trigger · decision · decision maker", "at": "Trigger, decision, decision maker"},
       {"t": "Evidence · time limit", "at": "evidence, time limit"},
       {"t": "On approve · on reject · exceptions · volume", "at": "what happens on approval"},
       {"t": "No node names, no table names", "b": "Specification and source of tests", "s": "green", "at": "No node names, no table names"}],
      "side": [{"t": "Synthetic: a university", "b": "9 of 26 processes idle · about 40% less effort", "s": "amber", "at": "a synthetic university example"}]},
     q("Who should sign the card?", "A question we often hear")]}},
 {"id": "05", "chapter": "Worked Example, Side by Side", "bar": "Side by side", "narration":
  "Here's a synthetic reactive job quote approval. In Maximo 7: seventeen nodes, two escalations and a script. "
  "Emergencies are approved at once and reviewed later. A wait node holds the job until a quote arrives. Above ten thousand, a second approver. Rejections go back to the supplier. "
  "In the target design, the wait node becomes a status: awaiting quote, changed when the supplier submits through the portal or a mobile app. "
  "The two task nodes become approval steps with a value threshold. The escalations become time limits on the approval step. "
  "And the script that blocked completion becomes a status rule. "
  "A question we often hear: that's not a copy at all. "
  "It isn't meant to be. It's the same intent, expressed with the tools the target is built around. Nine paths through a graph become six business test cases. "
  "And test the edges. What happens at exactly ten thousand? Is the rule above, or at or above? "
  "Run the same cases on Maximo during discovery, write down what really happens, and let the process owner choose.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "code2", "heading": "Quote Approval (Synthetic)", "end": "A question we often hear",
      "left": {"title": "IBM Maximo 7", "rows": [
        {"t": "17 nodes · 2 escalations · 1 script", "s": "blue", "at": "seventeen nodes, two escalations and a script"},
        {"t": "Wait node until a quote arrives", "at": "A wait node holds the job"},
        {"t": "Two task nodes", "b": "Second approver above 10,000", "at": "Above ten thousand, a second approver"}]},
      "right": {"title": "MRI Evolution design", "rows": [
        {"t": "Status: awaiting quote", "b": "Supplier submits on portal or mobile", "s": "green", "at": "the wait node becomes a status"},
        {"t": "Approval steps with a value threshold", "s": "green", "at": "approval steps with a value threshold"},
        {"t": "Time limits · status rule", "b": "From escalations and the script", "s": "green", "at": "The escalations become time limits"}]}},
     q("That's not a copy at all.", "A question we often hear"),
     cards("Test the Edges", [
       ("Low · high · exactly 10,000", "Above, or at or above?", "What happens at exactly ten thousand?", "amber"),
       ("Rejection · time limit · emergency", "", "Nine paths through a graph", "blue"),
       ("Completion block · absent approver", "Six business test cases", "six business test cases", "green")], cols=1, start="It isn't meant to be")]}},
 {"id": "06", "chapter": "Statuses and Records in Flight", "bar": "Records in flight", "narration":
  "Now the part that goes wrong on cutover weekend. Some records will be halfway through a Maximo workflow. Those instances can't move. You need a rule for every one of them. "
  "First, statuses. Map from the real transition matrix. Many-to-one is fine. One-to-many needs a written rule on other fields. "
  "And replace a crowd of waiting statuses with one hold status and a reason code. "
  "For records in flight, there are four options. Drain: stop new starts before cutover and push approvals to completion. "
  "Map to status: migrate the record at the equivalent step, assigned to the right approver. Re-create: start the target process again. Or a manual list, for very low volumes. "
  "Whatever you choose, extract the active assignments from WFASSIGNMENT at the freeze point, keep the extract as evidence, and run it again after the final delta to prove nothing moved. "
  "In a synthetic retail chain, a hundred and forty store repair approvals were in flight. Each was migrated as awaiting approval, assigned to the regional approver, "
  "and kept its original request date, so that SLA reporting stayed honest. On Monday morning, the target queue matched the extract exactly. "
  "A question we often hear: and the workflow history? Millions of rows. "
  "It's rarely worth loading as structured history. Summarise approvals into job notes where users need the context, archive the rest in a read-only store, and agree retention with audit first. "
  "Approvals for regulated work, such as statutory inspections or permits, may need to stay retrievable for years.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "window", "title": "Status mapping", "end": "For records in flight", "rows": [
       {"t": "From the real transition matrix", "b": "Not the old design document", "s": "blue", "at": "Map from the real transition matrix"},
       {"t": "Many-to-one", "b": "Fine", "s": "green", "at": "Many-to-one is fine"},
       {"t": "One-to-many", "b": "Needs a written rule on other fields", "s": "red", "at": "One-to-many needs a written rule"},
       {"t": "Waiting statuses", "b": "One hold status + a reason code", "s": "green", "at": "one hold status and a reason code"}]},
     cards("Four Options for Records in Flight", [
       ("Drain", "Stop new starts; finish approvals", "Drain: stop new starts", "blue"),
       ("Map to status", "Equivalent step, right approver", "Map to status: migrate the record", "green"),
       ("Re-create", "Start the target process again", "Re-create: start the target process", "blue"),
       ("Manual list", "Very low volumes only", "Or a manual list", "amber")], cols=2, start="For records in flight", end="In a synthetic retail chain"),
     cards("Synthetic: a Retail Chain", [
       ("140 approvals in flight", "Migrated as awaiting approval, original request date kept", "a hundred and forty store repair approvals", "blue"),
       ("Monday morning", "All 140 present and assigned", "the target queue matched the extract exactly", "green"),
       ("Workflow history", "Summaries in job notes · archive · agree retention", "Summarise approvals into job notes", "amber")], cols=1, start="In a synthetic retail chain")]}},
 {"id": "07", "chapter": "Proving the New System Decides the Same", "bar": "Prove the same decisions", "narration":
  "Counting migrated rows proves the data arrived. It doesn't prove the new system makes the same decisions. "
  "For each intent card, ask both systems the same business questions. How many jobs await approval, by site? How many approvals breached two days last month? Which approvers hold the most items? "
  "In a synthetic airport example, a wait node held airside works until a permit arrived from another system. "
  "The target design used an awaiting permit status, a rule that blocks progress without a permit reference received through web services, and an SLA alert if the permit is late. "
  "They tested the offline case too: a technician on the apron can't start the job until the permit has synchronised. "
  "Then watch the first weeks on real volumes. Check that SLA breaches, reminders and notifications fire as designed, and take the chance to remove the emails nobody reads. "
  "Differences between the two answers aren't failures by themselves. Some are deliberate simplifications. But every difference must be explained and signed off, not just noted.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "code2", "heading": "Same Business Questions, Both Systems", "end": "In a synthetic airport example",
      "left": {"title": "Maximo 7, before freeze", "rows": [
        {"t": "Jobs awaiting approval, by site", "at": "How many jobs await approval"},
        {"t": "Approvals breaching two days", "at": "How many approvals breached"},
        {"t": "Approvers holding most items", "at": "Which approvers hold the most items"}]},
      "right": {"title": "MRI Evolution, after go-live", "rows": [
        {"t": "Same questions, same definitions", "s": "green", "at": "ask both systems the same business questions"},
        {"t": "Every difference explained", "b": "And signed off", "s": "amber", "at": "every difference must be explained"}]}},
     cards("Synthetic: an Airport Operator", [
       ("Awaiting permit status", "Blocks progress without a permit reference", "an awaiting permit status", "blue"),
       ("Offline case tested", "No start until the permit has synchronised", "They tested the offline case too", "green"),
       ("First weeks on real volumes", "Breaches, reminders and notifications fire as designed", "watch the first weeks", "amber")], cols=1, start="In a synthetic airport example")]}},
 {"id": "08", "chapter": "Checklist", "bar": "Checklist", "narration":
  "Let's bring it together. Here's the checklist we'd want signed before the cutover weekend. Every mechanism inventoried, not just processes. "
  "Usage and branch traffic measured. A real status transition matrix. Every item classified. One intent card per kept process, signed by its owner. "
  "Status mapping shared early with the data migration team. Roles mapped to positions, not people. A rule for every record in flight, rehearsed twice. "
  "And business questions answered by both systems after go-live.",
  "visual": {"kind": "check", "heading": "Before the Cutover Weekend", "items": [
     {"t": "Every mechanism inventoried", "at": "Every mechanism inventoried"},
     {"t": "Branch traffic measured · real transition matrix", "at": "Usage and branch traffic measured"},
     {"t": "Every item classified", "at": "Every item classified"},
     {"t": "Intent cards signed by owners", "at": "One intent card per kept process"},
     {"t": "Status mapping shared early", "at": "Status mapping shared early"},
     {"t": "Roles mapped to positions", "at": "Roles mapped to positions"},
     {"t": "Records in flight rehearsed twice", "at": "rehearsed twice"},
     {"t": "Both systems answer the same questions", "at": "business questions answered by both systems"}]}},
 {"id": "09", "chapter": "Three Takeaways", "bar": "Takeaways", "narration":
  "Three ideas to take away. Migrate intent, not diagrams. Measure before you map. Decide the fate of every record in flight. "
  "The voice in this video is synthetic, and every example is invented.",
  "visual": {"kind": "check", "heading": "Three Takeaways", "items": [
     {"t": "Migrate intent, not diagrams", "at": "Migrate intent, not diagrams"},
     {"t": "Measure before you map", "at": "Measure before you map"},
     {"t": "Decide every record in flight", "at": "Decide the fate of every record in flight"}]}},
 end_sec(CODE, 3, "with the discovery queries and the intent card template"),
]
