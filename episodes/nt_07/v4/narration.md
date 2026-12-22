# Workflow Design in Maximo 7.6 and Maximo Application Suite 9: Find the Node That Holds Everything Up: narration

Presenter: Ada (AI-generated presenter). Challenger: placeholder `[CHALLENGER]` voice. Read at about 150 words a minute.
Pronunciation: CAFM = "CAF-M"; SCAITECHS = "Sky Tecks"; DB2 = "D B two"; SQL SERVER = "sequel server"; PPM = "P P M"; BIRT = "birt".
Speakable numbers only; the same words appear in scenecues.md. Parts follow the old SSML split (about 2 minutes each).

## Part 1 (0:00.0 start, about 116 words, 46 s)

### 0. Hook

**ADA:** Six and a half days. That's how long a work order waited for approval, on average. The fix took two nodes and one afternoon. Today, how to find that node in your own Maximo, and how to design workflows that never grow one.

### 0B. What you'll get

**ADA:** I'm Ada, an AI-generated presenter. We'll go in five stops. First, a test that removes workflows you don't need, before you draw anything. Then we'll design a cost approval from scratch. Then roles and time limits, where most records get lost, and the story of one lost record. Then four read-only queries that measure a live workflow. And last, what Maximo Application Suite nine changes, including AI agents that can now start a workflow.

## Part 2 (0:46.4 start, about 225 words, 90 s)

### 1. Is it really a decision?

**ADA:** Every workflow should pass one test before anyone opens the designer. Does a person have to make a decision here? If not, it belongs somewhere else. Closing completed work orders every night is an escalation. Copying a value from the asset to the work order is an automation script. Sending an approved purchase order to finance is integration, with its own retries and error queue. Workflow is for approve, reject and sign off, where the order matters and the audit trail must show who decided. Workflow is for decisions. Nothing else. Take a synthetic example: nine nodes whose only job was to set a status. No person ever chose anything. One escalation replaced the lot, and the inbox lost four hundred items a month that nobody had ever opened. If you inherit a system, sort it before you redesign it. Count workflow instances per process over the last twelve months. Processes that never started are candidates to retire. Processes that start thousands of times but never route to a person are candidates to become escalations.

**[CHALLENGER]:** Isn't workflow safer than a script, though? At least you can see it.

**ADA:** You can see an escalation too. It has a condition, a schedule and an action, all on one screen. What isn't safe is a workflow that waits for a person who will never come.

## Part 3 (2:16.4 start, about 277 words, 111 s)

### 2. Design the approval from the status model

**ADA:** Here's a synthetic requirement. Work orders above five thousand pounds need a supervisor. Above twenty-five thousand, a cost-centre manager as well. Emergencies go straight through and are reviewed the next day. Rejections go back to planning with a reason. Don't start with the org chart. Start with the status model. Which statuses exist, and who may move a record between them? The workflow only enforces that model, so if the status model is wrong, no amount of nodes will fix it. And the thresholds live in data, not in the nodes. The first draft we see on most projects has thirty nodes: one condition per site, and a copy of the same approval for each department. The clean version has thirteen. Walk it from the start. A condition asks: is it an emergency? If yes, approve and flag it for next-day review. If not, a second condition compares the estimated cost with the supervisor limit. Below it, approve. Above it, a task node asks the supervisor one question: approve or reject. Then a third condition checks the manager limit, and a second task asks the manager. Every positive line carries the action that sets the status, so nobody changes it by hand afterwards. Every negative line goes through one interaction that captures the rejection reason, then sends the record back to planning. The threshold condition never says five thousand. It reads the limit from a small table or domain that finance owns, so next year's change is a data change, not a new workflow revision. In this synthetic example, the redesign cut the process from thirty nodes to thirteen, and from six revisions a year to one.

## Part 4 (4:07.2 start, about 324 words, 130 s)

### 3. Roles, fallbacks and time limits

**ADA:** Now the most common way a record disappears. A task node assigns to a role. The role resolves to a person. That person has left, or is on leave, or the group behind the role is empty. The record waits where no approver is looking. Nobody complains, because nobody can see it. So assign to roles, never to named people. A role can resolve from a field on the record, such as the supervisor, from a person group, or from a short script. Whichever you use, design the fallback: if the role finds nobody, route to a named deputy role, never to nothing. Then attach a time limit to every assignment. A reminder before the deadline, a wider message at the deadline, and reassignment after it. One small change that users notice straight away: write the assignment description with substitution variables. Not "please approve", but the work order number, the location and the cost. People act faster on an inbox item they can read without opening it.

**[CHALLENGER]:** And wait nodes? Can they hold records forever?

**ADA:** They can, and they do. Every wait node needs an exit and a time limit. Otherwise it becomes a quiet storage area. In one composite example, a wait node for "parts received" held fifty-eight records older than three months, because the parts were cancelled and the event it waited for never happened. One built-in feature helps with planned absence, and few teams use it. In the People application, each person's workflow settings include a delegate, with a from date and a to date. Someone going on leave names a deputy for those dates, and new assignments go to the deputy instead. It doesn't replace the role fallback, because it only works if someone remembers to set it before the holiday. So use both. The fallback catches the empty group. The delegate covers planned leave. And once a month, check that every approver booked on leave next month has a delegate set.

## Part 5 (6:16.8 start, about 180 words, 72 s)

### 4. Follow one work order

**ADA:** Before we measure anything, let's follow one record through a wait like that, because the numbers only make sense once you've seen the story. A planner raises a work order on a Monday morning for seven thousand eight hundred pounds. A minute later, the condition routes it to the supervisor role. The role resolves to a person group with one active member, who's on leave for three weeks. The reminder email lands in that person's inbox, so nobody reads it. From the system's point of view, nothing is wrong. On Wednesday the planner starts phoning round. On Thursday the job goes ahead on a paper permit, because the plant can't wait. The record is still waiting for approval. The next Monday, someone with authority approves a whole batch at once, without reading them. And now the audit trail says the work was approved after it was done. That's the real cost of a stuck node: not the delay, but a record that tells the wrong story. The fix is in the design, so let's measure where it happens.

## Part 6 (7:28.8 start, about 241 words, 96 s)

### 5. Measure the live workflow

**ADA:** Optimisation starts with numbers. Four read-only queries tell you most of what you need, and you can run them today on a reporting copy. First, active assignments per node, with their age. Join the assignment table to the node table, keep only active assignments, and group by process and node title. One node usually holds most of the backlog. In our synthetic example, the supervisor approval node held almost three quarters of all waiting time. Second, instances that are active but have no active assignment. They're sitting in a wait node, or were orphaned by a failed action. Third, assignments held by people who are no longer active. Every row is a record nobody will ever approve. Fourth, the oldest assignment per role, which tells you who to talk to first. Put the results on a simple heat map of role against age. The cause in our example was plain. The supervisor role resolved to a person group with one active member, who was on leave for three weeks. Two changes fixed it: a fallback to the deputy, and a forty-eight hour escalation on that node. The average wait fell from six and a half days to just over one day, and two hundred and twelve stranded records came back into real inboxes. Run the same queries a month later. Keep both result sets with their dates, so you can prove the change worked and show it at the next review.

## Part 7 (9:05.2 start, about 135 words, 54 s)

### 6. Changing a workflow that is live

**ADA:** Changing a live workflow has one rule everyone learns the hard way. Records already in flight stay on the revision they started on. When you activate a new revision, new records take the new path, and the old ones finish on the old one. So before activation, count active instances per revision. After activation, count again, and keep counting until the old revision is empty. Test the new revision on a recent copy of production with real cases: an emergency, a reject, and a cost exactly on the threshold.

**[CHALLENGER]:** Can't we just stop the old ones and restart them?

**ADA:** You can, but stopping an instance loses the place each record had reached. Do it only for a short list agreed with the process owner, and record why each one was stopped. An auditor will ask.

## Part 8 (9:59.2 start, about 249 words, 100 s)

### 7. Maximo Application Suite 9 and AI agents

**ADA:** Moving to Maximo Application Suite nine doesn't change the workflow engine. Processes, roles, actions and escalations come across with the database, and the designer has run in the browser without a Java applet since Maximo seven point six point zero point six. What changes is the platform. Custom Java classes used in roles, actions or conditions must be built into the application image. Most of them are a dozen lines of logic, so rewrite them as automation scripts before the upgrade, not during it. And in nine point two there's something new. The new MCP server lets you publish tools that an AI agent can call, and one tool type runs a non-interactive workflow against a record. That's useful for routing, classification or a status change. An approval, by design, needs a person, so it stays out of the tool list. One caution from the partner write-ups. The destructive hint flag asks the agent's client to confirm before it acts, but the enforcement sits with the client, not with Maximo. So give every agent its own user, its own key and its own security group, and keep approvals with people. A short list before any agent touches a workflow. Its own user and key. A security group that grants only the tools it needs. Non-interactive workflows only. And a test on a copy of production, where you read the audit trail line by line and check that every change carries the agent's own name, not a shared administrator account.

## Part 9 (11:38.8 start, about 97 words, 39 s)

### 8. Close

**ADA:** If you remember four things from this one, make them these. Workflow only where a person decides. Status model first, thresholds in data. Roles with fallbacks, and a time limit on every assignment and every wait. And measure time in node before you redesign anything. The article on the Sky Tecks website has all four queries for D B two, Oracle and sequel server, and the thirteen-node design. Next, we take a Maximo workflow somewhere it can't simply be copied: MRI Evolution.

**ADA:** Thanks for watching. The presenter and voice are AI-generated. Always test against your own release.


**Total:** 1844 spoken words, about 12:17.6 of speech, 12:42.4 with chapter wipes and the 20 s end card (cap 15:00).
