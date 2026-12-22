---
title: a2_nt09 scene-cue script v4.0 (Visual Standard v3 engine format)
episode_key: a2_nt09
clearance: public
author: Flavio Negri
presenter: Mark (AI-generated presenter)
next: "From First Meeting to Feasibility: Scoping an EAM or CAFM Change in Four Weeks"
identity: "hero diagram = THE INTENT CARD (an index card filled in live: trigger, decision, who, by when, evidence) and a STATUS MAPPING BOARD; opening = a translator's dictionary with no entries; accent MRI-neutral teal #0F8B8D, Maximo blue #1F5FBF on the source side"
---

# Workflows Don't Migrate: Moving From IBM Maximo 7.6.1.x to MRI Evolution by Intent

**Series:** Workflows and Automation. **Presenter:** Mark, AI-generated, labelled on screen. **Challenger:** placeholder "Challenger".
**Look:** navy #0B1726, Maximo blue #1F5FBF for the source, teal #0F8B8D for the target (no vendor logos or brand colours). Scenario figures carry "Synthetic example". MRI Evolution product details carry "Check your release".
**Own identity:** the intent card. Every Maximo process in this episode is reduced to one card with five lines, filled in live by a typewriter effect, before anything is designed in the target. A status mapping board (departure-board style is reserved for another episode: this one is a two-column magnetic board) appears in chapter 6.
**Visual families (addendum 22 Dec 01:40):** every scene cue carries `family=drawn|photo|slide`. Never more than two scenes in a row from one family (chapter wipes, title and end card excluded); at least 8 photo and 6 slide scenes. Photo scenes carry a stock search query (`kw=` or `photo_kw=`, Pexels or Pixabay only (owner decision 22 Dec), no identifiable faces, no third-party logos) and a drawn fallback; slide scenes are version-1-style multi-box slides, animated (boxes enter one by one, highlight moves, boxes slide or scale).
**MRI non-affiliation line:** spoken in section 0B and on the end card.

---

## 0. Hook

[[T01 hook_burst | id=S01 | text="No tool translates this." | broll="Full-bleed: an old bilingual dictionary opened to blank pages, desk lamp" | kw="old dictionary open; blank book pages lamp" | src="Pexels or Pixabay" | motion="push-in; a Maximo workflow diagram on the left page; the right page stays blank; a cursor blinks" | beats=0.8;1.8;2.8;3.6 | sfx=whoosh | family=photo | fallback="drawn v3 plate illustrating the same subject if no licence-safe photo is found"]]
**NARRATION:** There's no tool that reads a Maximo workflow and writes an MRI Evolution one. The two products don't even agree on what a workflow is. So if your plan says "migrate workflows", it's describing something that can't happen.
[[TS title_slide | id=S02 | text="Workflows Don't Migrate" | subtitle="Moving from IBM Maximo 7.6.1.x to MRI Evolution by intent" | motion="title slides in; the word 'Migrate' is struck through and 'Redesign' writes beneath"]]
What you can migrate is intent.

---

## 0B. Roadmap

[[T02 presenter | id=S03 | slot=[MARK ON SCREEN] | layout=split, Mark right, intent card left | lower_third="Mark, AI-generated presenter, SCAITECHS Academy" | text="Migrate intent, not diagrams" | motion="push-in; AI label" | beats=1.0;2.5;4.0 | family=drawn]]
**MARK:** I'm Mark, an AI-generated presenter. A quick note: we're independent, and not affiliated with MRI Software or IBM. Their product names belong to them. Here's the method:
[[T14 timeline | id=S04 | text="What you'll get" | steps="Two ways of thinking; Discovery SQL; Classify; The intent card; Status mapping; Records in flight; Test and reconcile" | motion="line draws; seven milestones pop" | beats=0.6;1.2;1.8;2.4;3.0;3.6 | family=drawn]]
how the two products think, the discovery queries that show what your Maximo workflows really do, how to classify them, the intent card, mapping statuses, handling records in flight at cutover, and how to prove the result.

---

## 1. Two ways of thinking

[[CW chapter_wipe | id=S05 | chapter=1 | text="Two ways of thinking" | hold=0.6 | sfx=whoosh]]
[[T07 comparison | id=S06 | text="Same intent, different shapes" | cols="Maximo 7.6; MRI Evolution (check your release)" | rows="Process: a graph of nodes / configured rules and steps; Decision: task node and role / approval step; Timing: escalations / SLA rules and thresholds; Messages: communication templates / notification settings" | motion="split screen; a node graph on the left; a stack of configuration panels on the right; rows pair off" | beats=1.5;3.0;4.5;6.0 | family=slide | style="version-1 slide, animated: multi-box diagram, boxes enter one by one, the highlight moves to the box being spoken, boxes slide or scale; house colours"]]
**NARRATION:** In Maximo, a workflow is an explicit graph: start, task, condition, wait, subprocess and stop nodes, joined by lines that carry actions, attached to one main object like a work order. Around it sit escalations, automation scripts, status rules and communication templates. From the business's point of view, all of that is "the workflow".
[[PH photo | id=S07 | text="Configured, not drawn" | photo="Full-bleed: mixing desk with many sliders, soft studio light, no brand" | kw="audio mixing desk sliders; control panel faders" | src="Pexels or Pixabay" | motion="Ken Burns 100 to 106%" | beats=4.4;8.8;13.2 | family=photo | fallback="drawn v3 plate illustrating the same subject if no licence-safe photo is found"]]
MRI Evolution, the CAFM product MRI Software acquired with FSI in twenty twenty-one, works differently. Its public material describes workflows that administrators configure without programming, with helpdesk rules, task statuses, SLA thresholds, escalations and notifications. The exact options depend on your release and modules.
[[KT kinetic | id=S08 | text="A graph becomes settings." | motion="node graph collapses into a stack of sliders" | sfx=tick | family=drawn]]
So a graph of nodes becomes a set of settings.
[[T11 pitfall | id=S09 | text="Pitfall: rebuilding the diagram" | fix="Fix: rebuild the outcome, using the target's own features" | motion="a node-by-node copy grows tangled; card flips to a clean three-step flow" | beats=4.4;8.8;13.2;17.6;22;26.4 | family=slide | style="version-1 slide, animated: multi-box diagram, boxes enter one by one, the highlight moves to the box being spoken, boxes slide or scale; house colours"]]
The commonest mistake is trying to rebuild every node anyway, with workarounds stacked on workarounds. You end up with the old complexity in a tool that was never designed for it, and you lose the simplicity you paid for. If a Maximo workflow calls custom Java classes or scripts in its conditions and actions, that logic is invisible on the diagram, so read the code behind every condition node before you decide what the process really does.

---

## 2. Discovery: what your workflows really do

[[CW chapter_wipe | id=S10 | chapter=2 | text="Discovery" | hold=0.6 | sfx=whoosh]]
[[T12 code | id=S11 | text="Which paths are really taken?" | lang=sql | motion="query types; result grid groups routing events by node; low-traffic rows fade to grey" | label="Illustrative, confirm for your release" | beats=4.4;8.8;13.2;17.6 | family=drawn]]
**NARRATION:** Before designing anything, ask the database. Maximo records every workflow instance and every routing event. Five read-only queries tell you most of what you need. One: active processes and their size in nodes. Two: how many instances each started in the last year. Three, the most valuable: which nodes and which actions were actually used.
[[T09 chart | id=S12 | text="Designed vs used (synthetic)" | motion="paired bars per process: nodes on the diagram vs nodes with traffic in 12 months: PO approval 23 vs 9; WO approval 17 vs 6; SR triage 14 vs 5" | illustrative=true | beats=1.5;3.0;4.5 | family=drawn]]
In a typical estate, half the diagram carries almost no traffic. Branches built for a reorganisation eight years ago. Exception paths that fired twice. That's not a migration requirement; it's a question for the process owner.
[[T13 checklist | id=S13 | text="Queries four and five" | items="Roles: who do they resolve to?; Status transitions actually used" | motion="items tick; a role card shows 'supervisor of the location'" | sfx=tick | beats=4.7;9.5;14.2;18.9;23.7 | family=slide | style="version-1 slide, animated: multi-box diagram, boxes enter one by one, the highlight moves to the box being spoken, boxes slide or scale; house colours"]]
Four: the roles used in assignments, and how they resolve. Roles that calculate a person, like the supervisor of the work order's location or the budget holder of a cost code, are business rules in disguise. Each needs an equivalent in the target, or an agreed replacement. Five: the status transitions people actually made last year, from the status history tables. That matrix is almost always simpler than the documented one.
[[KT kinetic | id=S14 | text="Escalations are workflow too." | motion="an escalation clock icon joins the process diagram" | sfx=tick | family=drawn]]
And list the active escalations and scripts, because they're workflow too.
[[PH photo | id=S14b | text="Read the queue, not the manual" | photo="Full-bleed: queue of people's shoes on a floor marked with arrows, no faces" | kw="queue floor arrows feet; waiting line shoes" | src="Pexels or Pixabay" | motion="Ken Burns pan left" | beats=4.4;8.8;13.2;17.6;22;26.4 | family=photo | fallback="drawn v3 plate illustrating the same subject if no licence-safe photo is found"]]
One more discovery habit: look at the inbox. Count open assignments by role and by age. A role with three hundred assignments older than thirty days isn't a process; it's a parking place, and it tells you where the old design failed the business. That evidence is gold when you sit down with the process owner, because it moves the conversation from "we need the same as today" to "we need what today was supposed to do".

---

## 3. Classify

[[CW chapter_wipe | id=S15 | chapter=3 | text="Classify" | hold=0.6 | sfx=whoosh]]
[[T05 migration_path | id=S16 | text="Four routes for each process" | from="Maximo process" | to="Target decision" | steps="Standard target feature; Configure with rules; Simplify first, then configure; Retire" | motion="a process token drops into one of four lanes as named; counters tick" | beats=1.0;2.5;4.0;5.5 | family=drawn]]
**NARRATION:** Now classify each process. Some map onto a standard feature of the target, like a helpdesk approval or an SLA escalation.
[[+ step=2 | text="Configure with rules"]]
Some need configuration with rules and statuses.
[[+ step=3 | text="Simplify, then configure"]]
Some need simplifying first, because the old shape won't fit and shouldn't.
[[+ step=4 | text="Retire"]]
And some can be retired, because nobody has used them for a year.
[[T15 challenger | id=S17 | who=Challenger | text="Our auditors approved the old workflow. Can we really simplify it?" | motion="question card slides in; music dips" | family=drawn]]
**CHALLENGER:** Our auditors signed off the old workflow. Are we allowed to simplify it?
[[T03 pip | id=S18 | pip=Mark | main="an audit checklist: who approved, what limit, when, evidence; each line ticks without any node diagram" | text="Auditors approve controls, not diagrams" | motion="Mark picture-in-picture; lines tick" | beats=1.0;2.5;4.0 | family=photo | photo_kw="audit checklist clipboard pen desk" | layout_hint="text or presenter over a full-bleed real photo, Ken Burns 100 to 106%" | fallback="drawn v3 plate illustrating the same subject if no licence-safe photo is found"]]
**MARK:** Auditors approve controls, not diagrams. If the new design still shows who approved, against which limit, when, and with what evidence, the control survives. Bring the auditor into the intent review, and you'll often get a simpler design signed off faster than the old one.

---

## 4. The intent card

[[CW chapter_wipe | id=S19 | chapter=4 | text="The intent card" | hold=0.6 | sfx=whoosh]]
[[T04 architecture | id=S20 | text="Intent card: purchase requisition approval" | motion="an index card draws; five lines type in one by one as named: trigger, decision, who, by when, evidence" | beats=1.0;2.0;3.0;4.0;5.0 | family=drawn]]
**NARRATION:** Here's the tool that makes this work. For every process you keep, fill in one card with five lines, in business language, with no product words.
[[+ step=2 | text="Trigger: requisition over 5,000 submitted"]]
Trigger: what starts it. A requisition over five thousand pounds is submitted.
[[+ step=3 | text="Decision: approve, reject, or return"]]
Decision: what has to be decided. Approve, reject, or send back for more information.
[[+ step=4 | text="Who: budget holder; above 25,000, a director"]]
Who decides: the budget holder of the cost code, and above twenty-five thousand, a director.
[[+ step=5 | text="By when: 2 working days, then escalate"]]
By when: two working days, then it escalates to the deputy.
[[+ step=6 | text="Evidence: approver, time, comment, kept 7 years"]]
And evidence: who approved, when, with what comment, kept for as long as your retention policy requires.
[[KT kinetic | id=S21 | text="Five lines. No node names." | motion="the card stamps 'signed by process owner'" | sfx=tick | family=drawn]]
The process owner signs the card. Then, and only then, design.
[[PH photo | id=S22 | text="Design from the card" | photo="Full-bleed: architect's desk with a hand sketching a simple flow on tracing paper" | kw="hand sketching diagram paper; design sketch desk" | src="Pexels or Pixabay" | motion="Ken Burns 100 to 106%" | beats=4.4;8.8 | family=photo | fallback="drawn v3 plate illustrating the same subject if no licence-safe photo is found"]]
Hand the card to whoever configures MRI Evolution and ask one question: what's the simplest way your product delivers these five lines? The answer is usually three or four settings, not twenty-three nodes. If the answer needs custom development, go back to the card and ask whether every line is really a requirement, or just a memory of how the old system worked.

---

## 5. A worked example

[[CW chapter_wipe | id=S23 | chapter=5 | text="A worked example" | hold=0.6 | sfx=whoosh]]
[[T04 architecture | id=S24 | text="Synthetic example: a museum and gallery group" | motion="left: a 23-node Maximo approval graph, nine nodes highlighted as used; right: four configuration blocks assemble: approval rule by value band, role by cost code, SLA two days, escalation to deputy" | beats=1.0;2.5;4.0;5.5 | family=drawn]]
**NARRATION:** A synthetic example: an invented museum and gallery group. Their Maximo purchase requisition workflow has twenty-three nodes. Discovery shows nine carried traffic last year. Three value bands had been merged years ago but never removed from the diagram.
[[T09 chart | id=S25 | text="Before and after (synthetic)" | motion="bars: nodes 23 vs 4 settings; median approval time 3.4 days vs 1.6 days; routes never used 14 vs 0" | illustrative=true | beats=4.5;8.9;13.4;17.9;22.3 | family=slide | style="version-1 slide, animated: multi-box diagram, boxes enter one by one, the highlight moves to the box being spoken, boxes slide or scale; house colours"]]
The target design: one approval rule by value band, the approver found from the cost code, a two-day SLA, and an escalation to the deputy. Four settings. In user testing, the median approval time on the same sample of requests fell from about three and a half days to under two, mostly because nobody sat in a queue for a role that resolved to someone on leave.
[[T03 pip | id=S25a | pip=Mark | main="fourteen grey route lines fade out of the old diagram one by one" | text="Fourteen routes nobody missed" | motion="Mark picture-in-picture; lines fade" | beats=3.7;7.5 | family=drawn]]
Fourteen routes were retired, and nobody missed one of them. The process owner's verdict after testing: the new design was the process they thought they had all along.

---

## 6. Notifications and service levels

[[CW chapter_wipe | id=S25b | chapter=6 | text="Notifications and service levels" | hold=0.6 | sfx=whoosh]]
[[KT kinetic | id=S25c | text="Count the emails first." | motion="an envelope counter spins up to 4,800" | sfx=tick | family=photo | photo_kw="facilities manager tablet corridor hands" | layout_hint="text or presenter over a full-bleed real photo, Ken Burns 100 to 106%" | fallback="drawn v3 plate illustrating the same subject if no licence-safe photo is found"]]
**NARRATION:** Before you configure a single notification, count the emails the old system sends.
[[T08 metric | id=S25d | text="Emails per week (synthetic)" | motion="counters: communication templates 64; emails per week 4,800; emails nobody reads, by survey 40%" | sfx=tick | beats=1.0;2.5;4.0 | family=drawn]]
In our synthetic group, sixty-four communication templates sent about four thousand eight hundred emails a week. A quick survey showed nobody read about forty percent of them. Moving all sixty-four would carry the noise into the new system, and train users to ignore the target from day one.
[[T13 checklist | id=S25e | text="For each notification" | items="Who must act on it?; What happens if it's missed?; Is a dashboard or SLA alert better?" | motion="items tick; templates drop into keep or drop bins" | sfx=tick | beats=4.6;9.3;13.9;18.5;23.1;27.8 | family=slide | style="version-1 slide, animated: multi-box diagram, boxes enter one by one, the highlight moves to the box being spoken, boxes slide or scale; house colours"]]
So put each one through three questions. Who must act on it? What happens if it's missed? Would a dashboard, a list or an SLA alert do the job better? Service levels deserve the same care. In Maximo they're often escalations with hand-written conditions. In the target, they're usually SLA settings with thresholds. Write the rule on the intent card in plain words, like two working days excluding bank holidays, and test the clock with records created on a Friday afternoon. Then check who receives what. In Maximo, a template often finds its recipients from a role or a person group at the moment it's sent. In the target, recipients are usually set per rule. Rebuild the list from evidence, the people who actually acted on last year's emails, not from old group memberships, which are rarely current. A notification sent to a shared mailbox nobody owns is no notification at all.

---

## 7. Status mapping

[[CW chapter_wipe | id=S26 | chapter=7 | text="Status mapping" | hold=0.6 | sfx=whoosh]]
[[T06 matrix | id=S27 | text="Status mapping board" | cols="Maximo status (internal value); Target status; Rule" | rows="WAPPR; APPR; INPRG; WMATL; COMP; CLOSE; CAN" | motion="two-column magnetic board; tiles slide from left to right column; two tiles merge into one target status; one tile drops into 'history only'" | beats=1.0;2.0;3.0;4.0;5.0;6.0 | family=slide | style="version-1 slide, animated: multi-box diagram, boxes enter one by one, the highlight moves to the box being spoken, boxes slide or scale; house colours"]]
**NARRATION:** Statuses are where the two products meet in the data, so map them from the transition matrix, not from the documentation. Map from Maximo's internal values, not the synonyms each site renamed. Several Maximo statuses often collapse into one target status. Some, like closed, may not need to exist as live records at all.
[[T11 pitfall | id=S28 | text="Pitfall: a status that means two things" | fix="Fix: split by a second field, agreed on the intent card" | motion="a status tile cracks into two; flips to fix with a second field chip" | beats=4.7;9.3 | family=drawn]]
Watch for a status that means two things: "waiting for materials" used for both parts on order and contractor not booked. The target may need a second field, or two statuses, to keep reports honest.
[[KT kinetic | id=S29 | text="History goes in an archive." | motion="a long status history scroll rolls into a box" | sfx=tick | family=drawn]]
And don't try to replay workflow history into the target.
[[PH photo | id=S30 | text="Keep history readable, not live" | photo="Full-bleed: archive room with labelled boxes on shelves, soft light" | kw="archive shelves boxes; records storage" | src="Pexels or Pixabay" | motion="Ken Burns pan right" | beats=4.6;9.2;13.8 | family=photo | fallback="drawn v3 plate illustrating the same subject if no licence-safe photo is found"]]
Old routing events and approval history belong in a read-only archive or a report, linked by record number, so an auditor can still see who approved what, years later. Loading them into the new product as if they happened there creates records that never existed.

---

## 8. Records in flight

[[CW chapter_wipe | id=S31 | chapter=8 | text="Records in flight" | hold=0.6 | sfx=whoosh]]
[[T08 metric | id=S32 | text="Open at cutover (synthetic)" | motion="counters: active workflow assignments 1,240; requisitions mid-approval 300; work orders awaiting approval 86" | sfx=tick | beats=1.0;2.5;4.0 | family=drawn]]
**NARRATION:** Now the hardest weekend problem. At cutover, some records are halfway through a workflow. In our synthetic group: twelve hundred and forty active assignments, among them three hundred requisitions mid-approval and eighty-six work orders waiting for sign-off.
[[T07 comparison | id=S33 | text="Three options for records in flight" | cols="Option; When it fits" | rows="Drain: finish in Maximo before cutover / short processes; Map: load at the equivalent target step / long processes with clear steps; Restart: load at the start, with a note / anything ambiguous" | motion="three option cards; each fills with its 'when it fits' rule" | beats=4.4;8.8;13.2;17.6 | family=slide | style="version-1 slide, animated: multi-box diagram, boxes enter one by one, the highlight moves to the box being spoken, boxes slide or scale; house colours"]]
You have three options per process. Drain: push the business to finish them in Maximo during the last two weeks. Map: load each one at the equivalent step in the target, using a step mapping table. Or restart: load it at the beginning, with a note saying where it was. Most programmes use all three.
[[T15 challenger | id=S34 | who=Challenger | text="Why not just let them all restart?" | motion="question card slides in from the left" | family=drawn]]
**CHALLENGER:** Wouldn't it be simpler to restart everything?
[[T03 pip | id=S35 | pip=Mark | main="a requisition timeline: 9 days already waited; restart resets the clock; an SLA breach flag pops" | text="Restarting resets the clock" | motion="Mark picture-in-picture; flag pops" | beats=4.2;8.5;12.7;17 | family=drawn]]
**MARK:** Simpler for IT, not for the person who has already waited nine days. Restart resets their SLA clock and asks the approver to approve twice. Use it for the ambiguous cases, not as the default. And send the business the in-flight list two weeks before cutover, so they can drain what they can.
[[PH photo | id=S35b | text="The step mapping table" | photo="Full-bleed: printed spreadsheet with highlighted rows on a desk, pen, unreadable text" | kw="printed spreadsheet highlighter; paper table desk" | src="Pexels or Pixabay" | motion="Ken Burns 100 to 106%" | beats=4.4;8.8;13.2;17.6;22 | family=photo | fallback="drawn v3 plate illustrating the same subject if no licence-safe photo is found"]]
**NARRATION:** For the mapped option you need a step mapping table: for each process, each Maximo node where records can be waiting, and the target status or step where they land. Generate the list of waiting records from the active assignments on the Friday evening, load them on Saturday, and have each process owner check a sample of ten by hand before users log in on Monday.

---

## 9. Test and reconcile

[[CW chapter_wipe | id=S36 | chapter=9 | text="Test and reconcile" | hold=0.6 | sfx=whoosh]]
[[T13 checklist | id=S37 | text="Proving the new design" | items="Every intent card has a test; Rejection and timeout paths tested; Roles resolve to real people; SLA clocks start and stop correctly; In-flight counts reconcile" | motion="items tick as spoken" | sfx=tick | beats=4.9;9.7;14.6;19.5;24.4;29.2;34.1;39;43.9;48.7 | family=slide | style="version-1 slide, animated: multi-box diagram, boxes enter one by one, the highlight moves to the box being spoken, boxes slide or scale; house colours"]]
**NARRATION:** Test from the intent cards, not from the old diagram. Each card becomes a test: the trigger happens, the right person gets it, a decision is recorded, the clock escalates when it should. Test rejections and timeouts, not just approvals. Check that roles resolve to real people in the target, with nobody on leave. And after cutover, reconcile in-flight records: every one drained, mapped or restarted, none lost. Don't forget the edges: interfaces that start or finish a process, like a finance system that receives approved requisitions, and mobile users who approve in the field. Test those with the real systems and real devices, not just the desktop screens.
[[KT kinetic | id=S37b | text="No API sandbox. Plan one." | motion="a sandbox icon is crossed out; a test environment icon slides in" | sfx=tick | family=drawn]]
The product's public listing says there's no API sandbox, so book a test environment early.
[[T09 chart | id=S38 | text="In-flight reconciliation (synthetic)" | motion="stacked bar: 1,240 assignments = 790 drained + 362 mapped + 88 restarted + 0 unaccounted" | illustrative=true | beats=1.0;2.0;3.0;4.0 | family=slide | style="version-1 slide, animated: multi-box diagram, boxes enter one by one, the highlight moves to the box being spoken, boxes slide or scale; house colours"]]
In our example: seven hundred and ninety drained, three hundred and sixty-two mapped, eighty-eight restarted, and zero unaccounted for. That last number is the one the board will ask about. Keep the reconciliation as evidence, with the archive of old routing history beside it, and the audit trail stays unbroken across both systems.

---

## 10. Close

[[CW chapter_wipe | id=S39 | chapter=10 | text="Close" | hold=0.6 | sfx=whoosh]]
[[T03 pip | id=S40 | pip=Mark | main="the intent card returns, signed; behind it, four configuration blocks glow; the blank dictionary page from the opening now shows one line: 'intent'" | text="Recap: query, classify, card, map, reconcile" | motion="Mark picture-in-picture; card glows" | beats=4.9;9.9;14.8;19.7;24.7 | family=drawn]]
**MARK:** So: workflows don't migrate; intent does. Query what your processes really do. Classify them: standard, configure, simplify, retire. Fill an intent card for each and get it signed. Map statuses from internal values and real transitions. Keep history readable in an archive. Plan records in flight per process, and reconcile them to zero. If you do one thing this week, run the path query on your busiest process and count the nodes nobody used.
[[T02 presenter | id=S41 | slot=[MARK ON SCREEN] | layout=full frame, Mark at desk | text="Next: first meeting to feasibility" | motion="push-in; next card slides in" | beats=4;8;12 | family=drawn]]
Next time we step back to the very beginning: the first four weeks before anyone commits to a change like this, and how to score whether it's feasible at all. The discovery queries are in the article on our website.
[[EC end_card | id=S42 | text="Flavio Negri, Director and Chief Architect, SCAITECHS LTD" | next="From First Meeting to Feasibility: Scoping an EAM or CAFM Change in Four Weeks" | disclaimer="General information only. Examples are synthetic. MRI Evolution capabilities vary by release and licence; check with the vendor. SCAITECHS LTD is not affiliated with MRI Software or IBM, and accepts no responsibility for errors in calculations, information or advice, or for decisions based on this content." | ai_notice="Mark is an AI-generated presenter. The voice is synthetic." | motion="end card elements slide in; music rises"]]
**NARRATION:** Thanks for watching.

---

## Data payloads (YAML, keyed by scene id)

```yaml
data:
  S06:
    columns: ["Maximo 7.6", "MRI Evolution (check your release)"]
    rows:
      - ["Process", "Graph of nodes on one main object", "Administrator-configured rules and steps"]
      - ["Decision", "Task node with role", "Approval step"]
      - ["Timing", "Escalations", "SLA rules and thresholds"]
      - ["Messages", "Communication templates", "Notification settings"]
  S11:
    code: |
      SELECT n.processname, n.nodeid, n.title, t.transtype, COUNT(t.nodeid) AS events
        FROM wfprocess p
        JOIN wfnode n ON n.processname = p.processname AND n.processrev = p.processrev
        LEFT JOIN wftransaction t ON t.processname = n.processname
                     AND t.processrev  = n.processrev
                     AND t.nodeid      = n.nodeid
                     AND t.transdate > CURRENT TIMESTAMP - 12 MONTHS   -- DB2 form
       WHERE p.active = 1            -- active revision only; events = 0 means unused
       GROUP BY n.processname, n.nodeid, n.title, t.transtype
       ORDER BY n.processname, events DESC;
  S12:
    groups: ["PO approval", "WO approval", "SR triage"]
    series:
      - {name: "Nodes on the diagram", values: [23, 17, 14]}
      - {name: "Nodes used in 12 months", values: [9, 6, 5]}
  S20:
    card:
      trigger: "Requisition over 5,000 submitted"
      decision: "Approve, reject, or return for information"
      who: "Budget holder of the cost code; above 25,000 a director"
      by_when: "2 working days, then escalate to deputy"
      evidence: "Approver, time, comment; retained per policy"
  S25:
    groups: ["Design elements", "Median approval (days)", "Unused routes"]
    series:
      - {name: "Before", values: [23, 3.4, 14]}
      - {name: "After", values: [4, 1.6, 0]}
  S27:
    columns: ["Maximo internal value", "Target status", "Rule"]
    rows:
      - ["WAPPR", "Awaiting approval", "1:1"]
      - ["APPR", "Approved", "1:1"]
      - ["INPRG", "In progress", "1:1"]
      - ["WMATL", "On hold", "split by hold reason"]
      - ["COMP", "Complete", "1:1"]
      - ["CLOSE", "history only", "archive"]
      - ["CAN", "Cancelled", "1:1"]
    note: "target status names are placeholders: use the names configured in your release"
  S32:
    counters:
      - {label: "Active workflow assignments", value: 1240}
      - {label: "Requisitions mid-approval", value: 300}
      - {label: "Work orders awaiting approval", value: 86}
  S38:
    stack: [["Drained", 790], ["Mapped", 362], ["Restarted", 88], ["Unaccounted", 0]]
```
