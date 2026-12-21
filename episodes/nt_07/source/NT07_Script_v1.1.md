---
clearance: public
title: Workflow Design and Optimisation in Maximo and Maximo Application Suite 9, long-video script v1.1
review: narration accuracy. Check the Maximo Application Suite 9 statements on custom Java packaging, the JSON API workflow action and Maximo Mobile workflow support (marked "to confirm" in the article). All scenarios synthetic.
version: v1.1
supersedes: NT07_Workflow_Design_Maximo_and_MAS9_Script_v1.0.md | 1SZqHNNiOZNIJkzRrikBwlyW2W7y96V4g
date: 2026-12-21
changes_p2: "spoken episode number removed (Episode one) - house rule, no episode numbers in public content | series banner and end-card pointers: episode numbers removed | node count corrected from eleven to thirteen (one start, three conditions, three tasks, six stops) to match the corrected article v1.1; challenger line 'the other eleven' now 'the other nine'; scene S22 brief redrawn to the thirteen-node process"
---

# Workflow Design and Optimisation in Maximo and Maximo Application Suite 9

**Series:** Workflows and Automation
**Source:** Article "Workflow Design and Optimisation in Maximo and Maximo Application Suite 9" v1.0 (sections 1 to 13)
**Target length:** 12 min 50 s (hard cap 14 min 30 s). Narration about 1,500 words at about 120 words a minute, with visual pauses.
**Voice:** Antonia, calm British female, no background noise. Same voice over slides when no presenter is on screen.
**Theme:** IBM Maximo blue. Chapter bar at the bottom of every frame.
**Presenter:** Ada (AI-generated presenter, labelled as AI on screen). Challenger avatar asks the questions marked CHALLENGER.
**Presenter slots** are marked [ADA ON SCREEN]. They are rendered with free placeholders until the HeyGen clips are approved (gate G2).

## Pronunciation and text rules for this script

| Write / show | Say | Note |
|---|---|---|
| SCAITECHS | "Sky Tecks" (final S) | Never the first words of the narration. |
| WFASSIGNMENT | "W F assignment" | Capitals on screen. |
| WFTRANSACTION | "W F transaction" | |
| WFINSTANCE | "W F instance" | |
| DB2 | "D B two" | Always capitals on screen. |
| ORACLE | "Oracle" | Capitals on screen. |
| SQL SERVER | "sequel server" | Capitals on screen. |
| SQL | "sequel" | |
| Maximo 7.6.1.2 | "Maximo seven point six point one point two" | Never bare "7.6" in titles. |
| Maximo Application Suite 9 | "Maximo Application Suite nine" | Never "MAS" in titles or narration. |
| Go-Live | "go live" | |

## Chapter plan

| # | Chapter (chapter bar label) | Start | Length |
|---|---|---|---|
| 0 | Title and series banner | 0:00 | 0:12 |
| 1 | When workflow becomes a maze | 0:12 | 1:10 |
| 2 | Is it really a workflow? | 1:22 | 1:15 |
| 3 | The building blocks | 2:37 | 1:35 |
| 4 | Worked example: approval by cost | 4:12 | 2:10 |
| 5 | Rules, roles and time limits | 6:22 | 1:40 |
| 6 | Measuring a live workflow | 8:02 | 1:45 |
| 7 | What changes in Maximo Application Suite 9 | 9:47 | 1:35 |
| 8 | The design review checklist | 11:22 | 0:50 |
| 9 | Close and end card | 12:12 | 0:38 |
| | **Total** | | **12:50** |

---

## 0. Title and series banner (0:00 to 0:12)

**ON SCREEN:** House-style title slide. Series banner: "Workflows and Automation". Title: "Workflow Design and Optimisation in Maximo and Maximo Application Suite 9". Board in the London room shows the SCAITECHS logo and the topic title.

**NARRATION:** Workflows and Automation. Today: designing and optimising workflow in Maximo and Maximo Application Suite nine.

---

## 1. When workflow becomes a maze (0:12 to 1:22)

**[ADA ON SCREEN]** Ada standing close to her desk, tablet in hand; camera zooms from full body to close-up; AI presenter label in the corner.

**ADA:** I'm Ada, an AI-generated presenter. Most Maximo workflows start small and sensible. Five years later, they have thirty nodes, approvals assigned to people who left, and an inbox nobody trusts. Nobody dares to touch them.

**ON SCREEN:** Animated canvas: a tidy five-node process grows into a dense tangle of nodes and red dashed lines.

**NARRATION:** Workflow is one of the most powerful features in Maximo. Used well, it turns a status model into a controlled process with a clean audit trail. Used badly, it hides records where no one can see them and slows the database every time someone saves a work order. Today we'll design one properly, measure it in production, and see what changes when you move to Maximo Application Suite nine.

**CHALLENGER:** Isn't a big workflow just a sign of a complex business?

**ADA:** Sometimes. More often, it's a sign that rules ended up in nodes and people ended up in roles. Both can be fixed.

---

## 2. Is it really a workflow? (1:22 to 2:37)

**ON SCREEN:** Two-column table builds row by row: "Requirement" and "Better tool". Rows: nightly closure, field defaulting, priority-one email, sending a PO to finance, spend approval, permit before release.

**NARRATION:** Before you draw a single node, ask one question. Does a person have to make a decision? If not, you probably don't need workflow at all. Closing old work orders every night is an escalation. Setting one field from another is an automation script. Sending an approved purchase order to finance belongs to integration, with its own retries and error queues.

**ON SCREEN:** The last two rows highlight in green: "Spend approval" and "Permit before release".

**NARRATION:** Workflow earns its place when someone must approve, reject or sign off, and the order of those steps must be enforced and recorded. Keep it for those jobs, and the processes you build will stay small.

**CHALLENGER:** But one workflow for everything is easier to support, isn't it?

**ADA:** It looks easier on paper. In practice, every record that starts a process writes history, takes a slot in the engine and has to be tested on every change. A process that only exists to send an email is cost without control.

---

## 3. The building blocks (2:37 to 4:12)

**ON SCREEN:** The eight node icons appear in a row, each labelled: Start, Task, Condition, Interaction, Manual Input, Subprocess, Wait, Stop.

**NARRATION:** The Workflow Designer gives you eight node types. Start and stop. Task nodes, which create an assignment for a role. Condition nodes, which test the record. Interaction nodes, which open a dialog for the user. Manual input, which offers a choice. Subprocesses, for reusable blocks. And wait nodes, which pause until something happens.

**ON SCREEN:** A solid black line and a dashed red line between two nodes; captions "positive" and "negative".

**NARRATION:** Lines carry the outcome. Solid black is positive, dashed red is negative. Each line can carry an action, so the status changes exactly when the route is taken, never by hand afterwards.

**ON SCREEN:** Table map: WFPROCESS, WFNODE, WFACTION, WFASSIGNMENT, WFINSTANCE, WFTRANSACTION, each lighting up as named.

**NARRATION:** Underneath, everything is data. Processes, nodes and lines in their own tables. Every assignment in W F assignment. Every running process in W F instance. And every routing event, forever, in W F transaction. Keep those names in mind; we'll query them in chapter six.

**ON SCREEN:** Side-by-side card: "Interaction node: user must complete a field" versus "Manual input: user chooses a route".

**NARRATION:** One choice confuses many teams. Use an interaction node when the user must complete something before the record moves on. Use manual input when the user simply chooses between a few routes. And after every upgrade, retest interaction nodes, because the dialogs they open can change.

---

## 4. Worked example: approval by cost (4:12 to 6:22)

**ON SCREEN:** Requirement card: "Above 5,000: supervisor. Above 25,000: also cost-centre manager. Priority 1: release now, review after. Rejected: back to planning with a memo."

**NARRATION:** Here's a synthetic requirement. Work orders above five thousand need the supervisor. Above twenty five thousand, they also need the cost-centre manager. Emergencies are released immediately and reviewed afterwards. Rejections go back to planning, with a reason.

**ON SCREEN:** Status model table first: WAPPR, APPR, WPLAN, with arrows labelled "system", "supervisor", "manager".

**NARRATION:** Start with the status model, not the org chart. Which statuses, and who may move the record between them. The workflow then simply enforces that model.

**ON SCREEN:** The thirteen-node process draws itself: start, emergency condition, low-cost condition, high-cost condition, supervisor task, manager task, emergency review task and six stops; the status changes are actions on the lines.

**NARRATION:** The result is thirteen nodes. Three conditions decide the route. Three task nodes ask exactly one question each. Every negative line carries an action group: status back to planning, a memo, and a message to the planner. Every path ends in one of six stops.

**CHALLENGER:** Our first draft of this had twenty-two nodes. Where did the other nine go?

**ON SCREEN:** Side-by-side. Left, red: "Node per manager level, threshold typed in each". Right, green: "One condition reading limits from data".

**ADA:** Mostly into data. The first draft usually has a node for every manager level, each with its own threshold typed in. Move the limits into a small table, read them from one condition, and finance can change a limit without a new process revision.

**ON SCREEN:** Short automation script on screen, the line `evalresult = total > limit` highlighted.

**NARRATION:** A custom condition script does that in ten lines. And because it's a script, not a Java class, it moves between environments without a build.

---

## 5. Rules, roles and time limits (6:22 to 8:02)

**ON SCREEN:** Three role cards: "From the record", "Person group", "Script with fallback". A fourth card, crossed out: "Named person".

**NARRATION:** Assign to roles, never to named people. Resolve the role from the record, from a group, or from a script. And always design the fallback. A role that resolves to nobody is the most common reason a record goes missing. It isn't in anyone's inbox, so nobody ever complains about it.

**ON SCREEN:** Escalation timeline: 75 per cent reminder, 100 per cent escalate to fallback group, 200 per cent reassign with memo.

**NARRATION:** Next, time. Every assignment gets a time limit and an escalation. A reminder before the deadline, a wider message at the deadline, and reassignment after that. The exact mechanics vary slightly by release. The rule doesn't: nothing waits forever without someone being told.

**CHALLENGER:** And wait nodes? We use them for permits.

**NARRATION:** Wait nodes are fine, with one condition. Give them a timeout path. A wait node with no exit collects records quietly for years. And on a busy object, every save is checked against the wait condition, so keep that condition light.

**ON SCREEN:** Two-column table: "SQL expression in the node" versus "Automation script". Rows: simple field checks, related records, limits stored as data, portability.

**NARRATION:** A quick rule for conditions. If it fits on one line and uses only fields of the main object, keep the expression in the node, where analysts can read it. Anything heavier belongs in a named script with a comment that explains the business rule. And avoid database-specific functions in stored expressions; they break the day the database changes.

---

## 6. Measuring a live workflow (8:02 to 9:47)

**[ADA ON SCREEN]** Ada seated at the meeting table; board with logo and topic title in focus behind her.

**ADA:** Optimisation starts with numbers, not opinions. Four read-only queries tell you most of what you need.

**ON SCREEN:** Query one on screen: active assignments older than seven days, grouped by process and node. Result bars: one node holds sixty per cent.

**NARRATION:** First, active assignments by age, per node. One node usually holds most of the backlog, and that's where to look first.

**ON SCREEN:** Query two: active instances with no active assignment.

**NARRATION:** Second, instances that are active but have no assignment. They're usually sitting in wait nodes, or orphaned after a failed action.

**ON SCREEN:** Query three: active assignments held by inactive persons.

**NARRATION:** Third, assignments held by people who are no longer active. Every row is a record nobody will ever approve.

**ON SCREEN:** Synthetic scenario card: "A pharmaceutical manufacturer: 120 calibration work orders a month in leavers' inboxes."

**NARRATION:** In one synthetic example, a pharmaceutical manufacturer found a hundred and twenty work orders a month sitting with former quality reviewers. One query, five minutes. The redesign used one group role and a subprocess, and approval time fell from six and a half days to under two.

**ON SCREEN:** Query four: W F transaction rows per year, climbing bars.

**NARRATION:** Fourth, history growth. If W F transaction climbs every year and nobody has agreed a retention period, the inbox will slow down. Agree retention with audit and archive.

**CHALLENGER:** What if most instances end straight away?

**NARRATION:** Then don't start them. In a synthetic hotel group, most guest requests ended at the first condition. Starting the process only for qualifying requests cut instances by more than eighty per cent.

---

## 7. What changes in Maximo Application Suite 9 (9:47 to 11:22)

**ON SCREEN:** Two columns: "Maximo 7.6.1.x" and "Maximo Application Suite 9". Rows animate: designer, custom Java, scripts, cron, email, API, mobile.

**NARRATION:** Moving to Maximo Application Suite nine doesn't change the workflow engine conceptually. The Workflow Designer, roles, actions and escalations are all still there, and your processes upgrade with the database. What changes is the platform around them.

**NARRATION:** Custom Java classes in roles, actions or conditions must be packaged into the customisation archive and built into the image. That's the most frequent workflow blocker in an upgrade. Most of those classes are a dozen lines of logic. Rewrite them as automation scripts, and the dependency disappears for good.

**ON SCREEN:** Synthetic scenario card: "A data-centre operator: every permit routed to nobody in the first test."

**NARRATION:** In a synthetic data-centre example, a custom role class that found the shift lead was missed in the inventory. Every permit routed to nobody. The fix was a script, a fallback group, and a condition that stops the process with a clear message if no shift lead exists.

**CHALLENGER:** Anything new worth using?

**ADA:** The JSON API can start and route workflow, so a portal can raise approvals without copying the rules. Check what your release supports in Maximo Mobile and the newer role-based apps. And watch cron timing and time zones after the move.

**ON SCREEN:** Revision diagram: revision 3 active, instances still running on revision 2.

**NARRATION:** One more point for cutover. Instances already running carry on with the revision they started on, so a fixed path doesn't fix records already inside it. Count active instances and assignments per process before and after the upgrade, and make sure the numbers match.

---

## 8. The design review checklist (11:22 to 12:12)

**ON SCREEN:** Checklist ticks one by one; chapter bar shows "Checklist".

**ADA:** Let's bring it together. Here's what we'd want signed off before any new process goes live.

**NARRATION:** Here's the checklist for a design review. A person really makes a decision. The workflow enforces a documented status model. Every path ends. Every task asks one question. Thresholds live in data. No role is a named person, and every role has a fallback. Every assignment and every wait node has a time limit. Changes go into new revisions, tested before activation. Custom Java is inventoried. And active instances are reconciled before and after every upgrade.

---

## 9. Close and end card (12:12 to 12:50)

**ON SCREEN:** Summary slide with three takeaways: "Workflow only for decisions", "Rules in data, roles not people", "Measure, then optimise".

**NARRATION:** Workflow only for decisions. Rules in data, roles not people. Measure, then optimise. The full article, with the monitoring queries and the worked example, is on the Sky Tecks website. Next in this track: migrating workflows from Maximo seven to MRI Evolution.

**ON SCREEN:** End card: "Flavio Negri, Director and Chief Architect, SCAITECHS LTD", info@scaitechs.com, UK landline, pointer to the Migrating Workflows From IBM Maximo 7 to MRI Evolution video on the channel and website. Disclaimer: "Indicative information only. Examples are synthetic. Validate with vendor documentation and your own testing. SCAITECHS LTD accepts no responsibility for errors or for decisions based on this content." AI presenter notice: "Ada is an AI-generated presenter. The voice is synthetic."

**NARRATION:** Thanks for watching. The presenter and voice in this video are AI-generated. Examples are synthetic; always validate with the vendor's documentation and your own testing.

---

## Short (2 to 3 minutes) cut plan

Chapters 1 (first 25 s), 2 (the "does a person decide?" test), 4 (side-by-side twenty-two versus thirteen nodes), 6 (query three and the pharmaceutical example) and the three takeaways from chapter 9. Presenter only in the opening line.

## Reel (40 to 60 seconds) cut plan

Ada on screen throughout: "A role that resolves to nobody hides a record in no one's inbox." Then the inactive-person query card in two lines, then "Rules in data, roles not people." End card with the article link.
