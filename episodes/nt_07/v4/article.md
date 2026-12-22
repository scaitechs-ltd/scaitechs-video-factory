# Workflow Design in Maximo 7.6 and Maximo Application Suite 9: Find the Node That Holds Everything Up

*By Flavio Negri, Director and Chief Architect, SCAITECHS LTD*

A work order waits six and a half days for approval. Nobody complains, because nobody can see it: the approval sits with a role that resolves to one person, and that person is on leave. The system reports nothing wrong, because from its point of view nothing is. The engineer does the job on a paper permit, and a week later a batch approval makes the audit trail say the work was approved after it was done.

That's the most common workflow failure in Maximo, and the queries that find it fit on one page. This guide shows how to design an approval workflow so it doesn't grow a node like that, how to measure a live workflow with four read-only queries, how to change a workflow while records are in flight, and what Maximo Application Suite 9 (including the 9.2 MCP server for AI agents) changes.

The examples are synthetic. Table and column names are from the standard Maximo schema. Confirm them on your release, and run every query on a reporting copy, not on production.

---

## 1. First test: does a person have to decide?

Before you open the Workflow Designer, ask one question about every process you plan to build or keep: **does a person have to make a decision here?** If not, the rule belongs somewhere else.

| Requirement | Right home | Why |
|---|---|---|
| Close completed work orders every night | Escalation | A schedule, a condition and an action. Nobody decides anything. |
| Copy a value from the asset to the work order | Automation script (attribute or object launch point) | It runs at save time. No inbox is involved. |
| Send an approved purchase order to finance | Integration (publish channel, enterprise service or REST) | It needs retries and an error queue, not an assignment. |
| Approve, reject, sign off, with an enforced order and a recorded decision maker | Workflow | This is what workflow is for. |
| Let an AI agent route or classify a record (Maximo Application Suite 9.2) | MCP workflow tool, non-interactive only | See section 7. |

On inherited systems this test removes a surprising share of the estate. A common pattern is a workflow of nine or more nodes whose only job is to set a status, with no task node a person ever acts on. Each one fills inboxes with items nobody opens. A single escalation does the same job, visibly, with no inbox.

**Sort an inherited estate before you redesign it.** Count instances per process over the last twelve months:

```sql
-- DB2, read-only: instances started per process, last 12 months
SELECT processname, COUNT(*) AS started
FROM wfinstance
WHERE starttime > CURRENT TIMESTAMP - 12 MONTHS
GROUP BY processname
ORDER BY started DESC;

-- ORACLE:     WHERE starttime > ADD_MONTHS(SYSDATE, -12)
-- SQL SERVER: WHERE starttime > DATEADD(month, -12, GETDATE())
```

Processes that never started are candidates to retire. Processes that start thousands of times but never create an assignment are candidates to become escalations or scripts.

---

## 2. Design the approval from the status model

Synthetic requirement:

- Work orders estimated above **5,000** need supervisor approval.
- Above **25,000**, the cost-centre manager must approve as well.
- Emergencies are released immediately and reviewed the next working day.
- Rejections return to planning with a mandatory reason.

### Start with statuses, not people

Write down the status model first: which statuses exist, and who may move a record between them. For this requirement it's WAPPR → (supervisor) → (manager) → APPR → INPRG, plus an emergency route straight from WAPPR to APPR with a review flag. The workflow only enforces this model. If the model is wrong, more nodes won't fix it.

### Thirteen nodes, not thirty

The first draft on most projects has around thirty nodes: one condition per site, and a copy of the same approval for each department. A clean design has thirteen:

1. **Start**.
2. **Condition: is it an emergency?** Yes → action: set APPR and set the review flag → stop.
3. **Condition: cost above the supervisor limit?** No → action: set APPR → stop.
4. **Task: supervisor** (one question: approve or reject).
5. **Condition: cost above the manager limit?** No → action: set APPR.
6. **Task: cost-centre manager** (approve or reject).
7. **Action on every positive line:** the status change happens on the line, so nobody changes it by hand afterwards.
8. **Interaction on every negative line:** one shared dialog captures the rejection reason.
9. **Action: return to planning** (status and owner group).
10. **Stop** nodes for each end.

Actions sit on the connection lines, so they don't count as nodes. One start, three conditions, two tasks, two interactions (one on each negative line, both using the same dialog) and five stops make thirteen. The five stops are emergency, below the supervisor limit, below the manager limit, manager approved, and rejected. The exact count depends on how you draw the stops. The principles matter more than the number: every path ends, every task asks one question, and every negative path records a reason.

### Thresholds live in data

The condition node never contains "5000". It reads the limit from a small table, or a domain, that finance owns:

```sql
-- condition (illustrative): the limit comes from data
:estcost > (SELECT limitvalue FROM approval_limit
            WHERE role = 'SUPERVISOR' AND orgid = :orgid)
```

`approval_limit` is a custom table in this example. Some estates use a synonym domain or a cross-over field on the organisation instead. Whichever you choose, next year's change is a data change with an owner, not a new workflow revision. In the synthetic redesign, the process went from 30 nodes to 13 and from six revisions a year to one.

---

## 3. Roles, fallbacks and time limits

### Where records disappear

A task node assigns to a **role**. The role resolves to a person: from a field on the record (for example the supervisor), from a person group, or from a custom class or script. If the role resolves to someone who has left or is on long leave, the assignment exists but sits in an inbox nobody reads. If it resolves to nobody at all, what happens next depends on your release and configuration, so test it. Either way, no approver is looking, and nobody complains.

Rules:

- **Assign to roles, never to named people.**
- **Design the fallback.** If the role finds nobody, route to a deputy role. Never route to nothing.
- **Check person groups for depth.** A group with one active member is a single point of failure.
- **Put a time limit on every assignment:** a reminder before the deadline, a wider notification at the deadline, and reassignment after it. Use the escalation settings on the task node, or an escalation on the assignment object, depending on your release.

### Write descriptions people can act on

Use substitution variables in the assignment description, so the inbox item reads like this:

```
Approve WO :wonum at :location, estimated :estcost (raised by :reportedby)
```

Approvers act faster when they can decide without opening the record. And the inbox becomes searchable by location and value.

### Every wait needs an exit

Wait nodes pause until an event or a condition is met. If the event never happens (the parts order is cancelled, the permit is never issued), the record waits forever. Give every wait node a timeout path, for example back to planning after 14 days with a note. In one composite example, a "parts received" wait node held 58 records older than three months, all for cancelled orders.

### Planned absence: the delegate

Maximo has a built-in answer for planned leave that many estates never switch on. In the People application, each person's workflow settings include a **delegate** with a **from date** and a **to date**. While the dates are active, new workflow assignments for that person go to the delegate. Users can usually set it themselves from their own profile or inbox, depending on release and security.

It complements the role fallback and doesn't replace it:

| Situation | What catches it |
|---|---|
| A person group is empty, or every member is inactive | Role fallback to a deputy role |
| A known approver is on annual leave next month | Delegate with from and to dates |
| Someone is off sick without warning | Time limit on the assignment, then reassignment |

**Monthly check:** list every person who approved at least one workflow assignment in the last 90 days and is booked on leave next month (from your HR or rota system), and confirm each has a delegate set for those dates. It takes ten minutes and removes most "on leave for three weeks" stories before they start.

---

## 4. Worked example: one record, one week

Synthetic timeline. Times are illustrative.

| When | What happened | What the system showed |
|---|---|---|
| Mon 09:10 | Planner raises a work order estimated at 7,800 | WAPPR |
| Mon 09:11 | Condition routes it to the supervisor role | Assignment created |
| Mon 09:11 | The role resolves to a group with one active member, who is on leave for three weeks | Reminder email to an unread inbox |
| Wed | Planner phones round | No change |
| Thu | Work starts on a paper permit because the plant can't wait | Still WAPPR |
| Next Mon (about 7 days) | A manager bulk-approves a batch without reading it | APPR, dated after the work |

The delay is not the real cost. The real cost is that the audit trail now tells the wrong story. The design fix comes in section 5, after the measurement shows where the problem sits.

---

## 5. Measure a live workflow: four read-only queries

Run these on a reporting copy. Status values are shown as the internal values. If your estate uses synonyms, map them first.

### Query 1: active assignments per node, with age

```sql
-- DB2
SELECT a.processname, n.title,
       COUNT(*) AS open_assignments,
       AVG(DAYS(CURRENT DATE) - DAYS(a.startdate)) AS avg_age_days
FROM wfassignment a
JOIN wfnode n ON n.processname = a.processname
             AND n.processrev  = a.processrev
             AND n.nodeid      = a.nodeid
WHERE a.assignstatus = 'ACTIVE'
GROUP BY a.processname, n.title
ORDER BY avg_age_days DESC;
```

| Database | Age expression |
|---|---|
| DB2 | `DAYS(CURRENT DATE) - DAYS(a.startdate)` |
| ORACLE | `TRUNC(SYSDATE) - TRUNC(a.startdate)` |
| SQL SERVER | `DATEDIFF(day, a.startdate, GETDATE())` |

One node usually holds most of the backlog. In the synthetic example, the supervisor approval node held 74% of the waiting time, the manager node 15% and planning review 8%.

### Query 2: active instances with no active assignment

```sql
SELECT i.processname, i.ownertable, i.ownerid, i.wfid
FROM wfinstance i
WHERE i.active = 1
  AND NOT EXISTS (SELECT 1 FROM wfassignment a
                  WHERE a.wfid = i.wfid AND a.assignstatus = 'ACTIVE');
```

These records are in a wait node or orphaned after a failed action. Each one needs a decision.

### Query 3: assignments held by people who are not active

```sql
SELECT a.processname, a.assigncode, p.status, COUNT(*) AS held
FROM wfassignment a
JOIN person p ON p.personid = a.assigncode
WHERE a.assignstatus = 'ACTIVE'
  AND p.status <> 'ACTIVE'
GROUP BY a.processname, a.assigncode, p.status;
```

Every row is a record nobody will ever approve. Add your leave or absence source if you have one, because an active person on three weeks' leave is a stuck node too.

### Query 4: oldest active assignment per role

```sql
SELECT a.roleid, MIN(a.startdate) AS oldest, COUNT(*) AS open_assignments
FROM wfassignment a
WHERE a.assignstatus = 'ACTIVE'
GROUP BY a.roleid
ORDER BY oldest;
```

This tells you who to talk to first.

### Read the results as a heat map

Plot role against age band (under 2 days, 2 to 5 days, over 5 days). In the synthetic example, the SUPERVISOR role dominated the over-five-days band, and the cause was the one-member group from section 4.

**Two changes fixed it:** a fallback to a deputy role, and a 48-hour escalation on the supervisor task node. The average wait fell from 6.5 days to 1.2 days, and 212 stranded records came back into active inboxes. Run the same four queries a month later and keep both result sets with their dates. That's your evidence that the change worked.

---

## 6. Changing a workflow that is live

**Records already in flight stay on the revision they started on.** When you activate a new revision, new records follow it and existing instances finish on the old one.

Procedure:

1. **Before activation:** count active instances per process and revision (`wfinstance` where `active = 1`, grouped by process name and revision; check the name of the revision column on `wfinstance` in Database Configuration first).
2. **Test** the new revision on a recent copy of production, using cases that break designs: an emergency, a rejection, a cost exactly on the threshold, a role that resolves to nobody, and a record that hits the timeout.
3. **Activate**, then count again daily until the old revision is empty.
4. **Stopping instances** loses the point each record had reached. Do it only for a short list agreed with the process owner, and record the reason for each one.

---

## 7. What Maximo Application Suite 9 changes

**The engine doesn't change.** Processes, roles, actions, communication templates and escalations come across with the database. In the 7.6 family, the designer has run in the browser without a Java applet since 7.6.0.6.

**The platform does change.** Custom Java classes used in roles, actions or conditions must be built into the application image for Maximo Application Suite. Most are a dozen lines of logic. Rewrite them as automation scripts before the upgrade, so the workflow upgrade becomes a data move instead of a build task.

**New in 9.2: workflows as agent tools.** Maximo Application Suite 9.2 (announced by IBM on 25 June 2026) adds an MCP server, which lets organisations publish tools that their own AI agents can call. Partner documentation lists five tool types: AI configuration, object structure, automation script, workflow and API route. A workflow tool runs a **non-interactive** workflow against a record. Use it for routing, classification or a controlled status change. Approval workflows need a person by design, so keep them out of the tool list.

Points to settle before an agent touches a workflow:

- **The destructive hint is only a hint.** It asks the agent's client to confirm first, but enforcement sits with the client configuration, not with Maximo. Don't treat it as a control.
- **One identity per agent.** Each agent gets its own user, its own API key (or per-user token) and its own security group. With a shared key, every change in the audit trail carries the same name.
- **Least privilege.** Grant only the tools the agent needs.
- **Test on a copy** and read the audit trail line by line.
- Tool changes reach the MCP server on a polling cycle (partners report every ten minutes by default), so plan releases with that delay in mind.

---

## 8. Design review checklist

- [ ] A person really makes a decision in this process.
- [ ] The workflow enforces a documented status model.
- [ ] Thresholds are read from data with a named owner.
- [ ] Every path ends. Every task node asks one question.
- [ ] Every negative path records a reason.
- [ ] Roles, not people. Every role has a fallback. No one-member groups.
- [ ] Every assignment and every wait node has a time limit and an exit.
- [ ] Assignment descriptions use substitution variables.
- [ ] The four measurement queries run monthly, with results kept.
- [ ] Changes go into new revisions, tested on a copy, with in-flight counts before and after.
- [ ] Custom Java is inventoried and rewritten as scripts before the move to Maximo Application Suite.
- [ ] Agent tools are non-interactive only, with one identity per agent.

---

## Copy-ready kit

**Download idea: "Workflow review workbook".** One sheet per process, one row per node, with these columns:
Process | Revision | Node title | Node type (task, condition, wait, interaction, subprocess) | Role | Fallback role | Time limit (hours) | Escalation action | Active instances today | Average age (days) | Owner | Decision (keep, retire, make escalation, make script) | Reason.
Paste the results of queries 1 to 4 into a second sheet, dated, and repeat the run a month later on a third sheet.

**Threshold table (finance owns it).** Columns: limit code (for example SUPERVISOR, CC_MANAGER) | amount | currency | valid from | approved by | change reference. In Maximo, create it through Database Configuration (or use a numeric domain), never by direct DDL, so it survives the upgrade.

**Fifteen-minute design review:**

- [ ] Every task node assigns to a role, and every role has a fallback.
- [ ] Every task and wait node has a time limit and an exit.
- [ ] No threshold amount is typed inside a condition.
- [ ] Every positive line sets the status. Nobody sets it by hand afterwards.
- [ ] Rejections go through one interaction that captures the reason.
- [ ] Custom Java classes in roles, actions or conditions are listed, with an automation-script replacement planned before the upgrade.
- [ ] Any agent user has its own login, key and security group, and calls non-interactive workflows only.

**Read next:** *Workflows Don't Migrate: Moving From IBM Maximo 7.6.1.x to MRI Evolution by Intent*

---

## Diagrams for the illustrator

1. **Hero: the stuck node.** A 13-node approval graph. Record cards pile up beside the supervisor task node, a stopwatch reads 6 d 12 h, then the pile drains to a deputy node after the fix. Maximo blue lines, amber pile.
2. **Rule sorter.** Four cards (close nightly, copy field, send to finance, approve) drop into four lanes: escalation, script, integration, workflow.
3. **Thirty versus thirteen.** Split canvas. On the left, a tangled graph with one branch per site. On the right, the clean graph with conditions in blue, tasks in white and negative lines dashed red.
4. **Role resolution.** Role → person group → one person (greyed: on leave) → fallback deputy → escalation clock.
5. **Two revisions.** Revision 3 holds 140 in-flight records and drains, while revision 4 receives new records. A counter shows the drain by day.
6. **Agent and workflow tool.** Agent → MCP server → tool list. The non-interactive workflow tool is green, and the approval workflow is greyed out with a person icon.

---

## Sources (public pages, checked 22 December 2026)

- IBM: Introducing Maximo Application Suite 9.2 (25 June 2026). https://www.ibm.com/new/announcements/introducing-maximo-application-suite-9-2
- Interloc Solutions: Bring your own AI agent, exploring the IBM Maximo MCP server (6 November 2026, partner write-up). https://www.interlocsolutions.com/blog/bring-your-own-ai-agent-exploring-the-ibm-maximo-mcp-server
- IBM Support: No more Java applet in Maximo 7.6.0.6 feature pack. https://www.ibm.com/support/pages/no-more-java-applet-maximo-7606-feature-pack
- IBM Community: From your experience, what are the right and wrong ways to use workflow (practitioner thread). https://community.ibm.com/community/user/discussion/from-your-experience-what-are-the-right-and-wrong-ways-to-use-workflow
- IBM Community: Maximo 7.6.1.x to Maximo Application Suite 9, what should we really watch out for (practitioner thread, Nov 2025). https://community.ibm.com/community/user/discussion/maximo-7612-mas-9-what-should-we-really-watch-out-for

---

*General information only. All examples, figures and names are synthetic. Check table names, behaviour and features against your own release and IBM documentation, and test on a copy before you change production. SCAITECHS LTD accepts no responsibility for errors in calculations, information or advice, or for decisions based on this content.*
