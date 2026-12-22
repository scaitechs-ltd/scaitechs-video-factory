# Workflows Don't Migrate: Moving From IBM Maximo 7.6.1.x to MRI Evolution by Intent: narration

Presenter: Mark (AI-generated presenter; the AI-disclosure line follows the hook). Read at about 150 words a minute.
Spoken words: 1825. Estimated runtime with chapter wipes, holds and the 20-second end card: 12:42.
Generated from scenecues.md (single source of truth: the narration there is word for word the same). Speaker labels: MARK = on camera or picture-in-picture; NARRATION = Mark's voice-over; CHALLENGER = viewer-question voice (placeholder name).
Written house style (DB2, ORACLE, SQL SERVER) is spoken through the engine's SSML substitutions.

## Part 1 (293 words, about 2.0 min)

### 0. Hook

**NARRATION:** There's no tool that reads a Maximo workflow and writes an MRI Evolution one. The two products don't even agree on what a workflow is. So if your plan says "migrate workflows", it's describing something that can't happen. What you can migrate is intent.

### 0B. Roadmap

**MARK:** I'm Mark, an AI-generated presenter. A quick note: we're independent, and not affiliated with MRI Software or IBM. Their product names belong to them. Here's the method: how the two products think, the discovery queries that show what your Maximo workflows really do, how to classify them, the intent card, mapping statuses, handling records in flight at cutover, and how to prove the result.

### 1. Two ways of thinking

**NARRATION:** In Maximo, a workflow is an explicit graph: start, task, condition, wait, subprocess and stop nodes, joined by lines that carry actions, attached to one main object like a work order. Around it sit escalations, automation scripts, status rules and communication templates. From the business's point of view, all of that is "the workflow". MRI Evolution, the CAFM product MRI Software acquired with FSI in twenty twenty-one, works differently. Its public material describes workflows that administrators configure without programming, with helpdesk rules, task statuses, SLA thresholds, escalations and notifications. The exact options depend on your release and modules. So a graph of nodes becomes a set of settings. The commonest mistake is trying to rebuild every node anyway, with workarounds stacked on workarounds. You end up with the old complexity in a tool that was never designed for it, and you lose the simplicity you paid for. If a Maximo workflow calls custom Java classes or scripts in its conditions and actions, that logic is invisible on the diagram, so read the code behind every condition node before you decide what the process really does.

## Part 2 (361 words, about 2.4 min)

### 2. Discovery: what your workflows really do

**NARRATION:** Before designing anything, ask the database. Maximo records every workflow instance and every routing event. Five read-only queries tell you most of what you need. One: active processes and their size in nodes. Two: how many instances each started in the last year. Three, the most valuable: which nodes and which actions were actually used. In a typical estate, half the diagram carries almost no traffic. Branches built for a reorganisation eight years ago. Exception paths that fired twice. That's not a migration requirement; it's a question for the process owner. Four: the roles used in assignments, and how they resolve. Roles that calculate a person, like the supervisor of the work order's location or the budget holder of a cost code, are business rules in disguise. Each needs an equivalent in the target, or an agreed replacement. Five: the status transitions people actually made last year, from the status history tables. That matrix is almost always simpler than the documented one. And list the active escalations and scripts, because they're workflow too. One more discovery habit: look at the inbox. Count open assignments by role and by age. A role with three hundred assignments older than thirty days isn't a process; it's a parking place, and it tells you where the old design failed the business. That evidence is gold when you sit down with the process owner, because it moves the conversation from "we need the same as today" to "we need what today was supposed to do".

### 3. Classify

**NARRATION:** Now classify each process. Some map onto a standard feature of the target, like a helpdesk approval or an SLA escalation. Some need configuration with rules and statuses. Some need simplifying first, because the old shape won't fit and shouldn't. And some can be retired, because nobody has used them for a year.

**CHALLENGER:** Our auditors signed off the old workflow. Are we allowed to simplify it?

**MARK:** Auditors approve controls, not diagrams. If the new design still shows who approved, against which limit, when, and with what evidence, the control survives. Bring the auditor into the intent review, and you'll often get a simpler design signed off faster than the old one.

## Part 3 (302 words, about 2.0 min)

### 4. The intent card

**NARRATION:** Here's the tool that makes this work. For every process you keep, fill in one card with five lines, in business language, with no product words. Trigger: what starts it. A requisition over five thousand pounds is submitted. Decision: what has to be decided. Approve, reject, or send back for more information. Who decides: the budget holder of the cost code, and above twenty-five thousand, a director. By when: two working days, then it escalates to the deputy. And evidence: who approved, when, with what comment, kept for as long as your retention policy requires. The process owner signs the card. Then, and only then, design. Hand the card to whoever configures MRI Evolution and ask one question: what's the simplest way your product delivers these five lines? The answer is usually three or four settings, not twenty-three nodes. If the answer needs custom development, go back to the card and ask whether every line is really a requirement, or just a memory of how the old system worked.

### 5. A worked example

**NARRATION:** A synthetic example: an invented museum and gallery group. Their Maximo purchase requisition workflow has twenty-three nodes. Discovery shows nine carried traffic last year. Three value bands had been merged years ago but never removed from the diagram. The target design: one approval rule by value band, the approver found from the cost code, a two-day SLA, and an escalation to the deputy. Four settings. In user testing, the median approval time on the same sample of requests fell from about three and a half days to under two, mostly because nobody sat in a queue for a role that resolved to someone on leave. Fourteen routes were retired, and nobody missed one of them. The process owner's verdict after testing: the new design was the process they thought they had all along.

## Part 4 (357 words, about 2.4 min)

### 6. Notifications and service levels

**NARRATION:** Before you configure a single notification, count the emails the old system sends. In our synthetic group, sixty-four communication templates sent about four thousand eight hundred emails a week. A quick survey showed nobody read about forty percent of them. Moving all sixty-four would carry the noise into the new system, and train users to ignore the target from day one. So put each one through three questions. Who must act on it? What happens if it's missed? Would a dashboard, a list or an SLA alert do the job better? Service levels deserve the same care. In Maximo they're often escalations with hand-written conditions. In the target, they're usually SLA settings with thresholds. Write the rule on the intent card in plain words, like two working days excluding bank holidays, and test the clock with records created on a Friday afternoon. Then check who receives what. In Maximo, a template often finds its recipients from a role or a person group at the moment it's sent. In the target, recipients are usually set per rule. Rebuild the list from evidence, the people who actually acted on last year's emails, not from old group memberships, which are rarely current. A notification sent to a shared mailbox nobody owns is no notification at all.

### 7. Status mapping

**NARRATION:** Statuses are where the two products meet in the data, so map them from the transition matrix, not from the documentation. Map from Maximo's internal values, not the synonyms each site renamed. Several Maximo statuses often collapse into one target status. Some, like closed, may not need to exist as live records at all. Watch for a status that means two things: "waiting for materials" used for both parts on order and contractor not booked. The target may need a second field, or two statuses, to keep reports honest. And don't try to replay workflow history into the target. Old routing events and approval history belong in a read-only archive or a report, linked by record number, so an auditor can still see who approved what, years later. Loading them into the new product as if they happened there creates records that never existed.

## Part 5 (512 words, about 3.4 min)

### 8. Records in flight

**NARRATION:** Now the hardest weekend problem. At cutover, some records are halfway through a workflow. In our synthetic group: twelve hundred and forty active assignments, among them three hundred requisitions mid-approval and eighty-six work orders waiting for sign-off. You have three options per process. Drain: push the business to finish them in Maximo during the last two weeks. Map: load each one at the equivalent step in the target, using a step mapping table. Or restart: load it at the beginning, with a note saying where it was. Most programmes use all three.

**CHALLENGER:** Wouldn't it be simpler to restart everything?

**MARK:** Simpler for IT, not for the person who has already waited nine days. Restart resets their SLA clock and asks the approver to approve twice. Use it for the ambiguous cases, not as the default. And send the business the in-flight list two weeks before cutover, so they can drain what they can.

**NARRATION:** For the mapped option you need a step mapping table: for each process, each Maximo node where records can be waiting, and the target status or step where they land. Generate the list of waiting records from the active assignments on the Friday evening, load them on Saturday, and have each process owner check a sample of ten by hand before users log in on Monday.

### 9. Test and reconcile

**NARRATION:** Test from the intent cards, not from the old diagram. Each card becomes a test: the trigger happens, the right person gets it, a decision is recorded, the clock escalates when it should. Test rejections and timeouts, not just approvals. Check that roles resolve to real people in the target, with nobody on leave. And after cutover, reconcile in-flight records: every one drained, mapped or restarted, none lost. Don't forget the edges: interfaces that start or finish a process, like a finance system that receives approved requisitions, and mobile users who approve in the field. Test those with the real systems and real devices, not just the desktop screens. The product's public listing says there's no API sandbox, so book a test environment early. In our example: seven hundred and ninety drained, three hundred and sixty-two mapped, eighty-eight restarted, and zero unaccounted for. That last number is the one the board will ask about. Keep the reconciliation as evidence, with the archive of old routing history beside it, and the audit trail stays unbroken across both systems.

### 10. Close

**MARK:** So: workflows don't migrate; intent does. Query what your processes really do. Classify them: standard, configure, simplify, retire. Fill an intent card for each and get it signed. Map statuses from internal values and real transitions. Keep history readable in an archive. Plan records in flight per process, and reconcile them to zero. If you do one thing this week, run the path query on your busiest process and count the nodes nobody used. Next time we step back to the very beginning: the first four weeks before anyone commits to a change like this, and how to score whether it's feasible at all. The discovery queries are in the article on our website.

**NARRATION:** Thanks for watching.
