# Workflows Don't Migrate: Moving From IBM Maximo 7.6.1.x to MRI Evolution by Intent

*By Flavio Negri, Director and Chief Architect, SCAITECHS LTD*

No tool reads a Maximo workflow and writes an MRI Evolution one, and the two products don't agree on what a workflow is. A plan line that says "migrate workflows" describes something that can't happen. What you can migrate is **intent**: what each process is for, who decides, how fast, and what evidence it leaves.

This guide gives a method for that: discovery queries that show what your Maximo workflows really do, a classification, the **intent card**, status mapping, notifications and service levels, records in flight at cutover, and testing and reconciliation.

*SCAITECHS LTD is independent and not affiliated with MRI Software or IBM. Product names belong to their owners. MRI Evolution capabilities described here come from public material and vary by release and licence; check them with the vendor.*

## 1. Two ways of thinking

**Maximo 7.6.1.x.** A workflow is an explicit process graph attached to one main object (work order, service request, purchase requisition…). The Workflow Designer holds start, task, condition, interaction, manual input, subprocess, wait and stop nodes, joined by positive and negative connection lines that carry actions. Around it sit escalations, automation scripts, status rules, conditional UI and communication templates. To the business, all of that is "the workflow".

**MRI Evolution.** MRI Software acquired FSI, the developer of the Concept Evolution CAFM product, in August 2021; the product is now MRI Evolution. Its public G-Cloud 13 listing (an older framework, so check for a newer entry) says administrators can add and edit workflows without programming, that the workflow module can export XML, that grids export to CSV or Excel, and that there is no API sandbox. Much of what Maximo draws as nodes is expressed as helpdesk rules, task statuses, SLA thresholds, escalations, approvals and notifications.

| Concept | Maximo 7.6.1.x | MRI Evolution (public material; check your release) |
|---|---|---|
| Process | Graph of nodes per main object, with revisions | Administrator-configured rules and steps |
| Decision | Task node assigned to a role | Approval or authorisation step |
| Automatic decision | Condition node: SQL, class or script | Configurable rule or field condition |
| Timing | Escalations on records and assignments | SLA definitions and thresholds |
| Notifications | Communication templates | Notification configuration |
| Audit trail | WFTRANSACTION, status history tables | Task history and audit (structure varies) |

**Diagram for the illustrator:** split screen. Left, a node graph. Right, a stack of configuration panels (sliders). The graph collapses into the sliders.

The commonest mistake is rebuilding every node anyway, with workarounds stacked on workarounds. You get the old complexity in a product that wasn't designed for it.

Also: if a Maximo condition node or action calls a custom Java class or a script, that logic is invisible on the diagram. Read the code behind every condition before deciding what the process does.

## 2. Discovery: what your workflows really do

All queries are read-only. Date filters are shown in DB2 form; ORACLE and SQL SERVER equivalents follow the first one.

### 2.1 Active processes and their size

```sql
SELECT p.processname, p.processrev, p.objectname,
       COUNT(n.nodeid) AS nodes
  FROM wfprocess p
  LEFT JOIN wfnode n ON n.processname = p.processname AND n.processrev = p.processrev
 WHERE p.active = 1
 GROUP BY p.processname, p.processrev, p.objectname
 ORDER BY nodes DESC;
```

### 2.2 Use in the last 12 months

```sql
SELECT processname, COUNT(*) AS instances
  FROM wfinstance
 WHERE starttime > CURRENT TIMESTAMP - 12 MONTHS          -- DB2
-- WHERE starttime > ADD_MONTHS(SYSDATE, -12)             -- ORACLE
-- WHERE starttime > DATEADD(month, -12, GETDATE())       -- SQL SERVER
 GROUP BY processname
 ORDER BY instances DESC;
```

An active process with no instances in a year is a retirement candidate.

### 2.3 Which paths are really taken (the most valuable query)

```sql
SELECT n.processname, n.nodeid, n.title, t.transtype, COUNT(t.nodeid) AS events
  FROM wfprocess p
  JOIN wfnode n ON n.processname = p.processname AND n.processrev = p.processrev
  LEFT JOIN wftransaction t ON t.processname = n.processname
               AND t.processrev  = n.processrev
               AND t.nodeid      = n.nodeid
               AND t.transdate > CURRENT TIMESTAMP - 12 MONTHS
 WHERE p.active = 1            -- active revision only; events = 0 means unused
 GROUP BY n.processname, n.nodeid, n.title, t.transtype
 ORDER BY n.processname, events DESC;
```

Traffic on older revisions of a process isn't counted here: if the active revision is less than a year old, run the query for the earlier revisions too.

In a typical estate, half the diagram carries almost no traffic. Unused branches need a decision from the process owner, not an automatic copy.

### 2.4 Roles and how they resolve

```sql
SELECT r.maxrole, r.type, r.value, r.description
  FROM maxrole r
 WHERE EXISTS (SELECT 1 FROM wfassignment a WHERE a.roleid = r.maxrole)
 ORDER BY r.type, r.maxrole;
```

Roles that calculate a person ("supervisor of the work order's location", "budget holder of the cost code") are business rules in disguise. Each needs an equivalent in the target or an agreed replacement.

### 2.5 Status transitions actually used

Build a from/to matrix from the status history tables (WOSTATUS for work orders; TKSTATUS, PRSTATUS and POSTATUS for others) over the last 12 months. It is almost always simpler than the documented one.

### 2.6 The inbox

```sql
SELECT a.roleid, COUNT(*) AS open_assignments,
       SUM(CASE WHEN a.startdate < CURRENT TIMESTAMP - 30 DAYS THEN 1 ELSE 0 END) AS older_than_30d
  FROM wfassignment a
 WHERE a.assignstatus = 'ACTIVE'
 GROUP BY a.roleid
 ORDER BY older_than_30d DESC;
```

A role with hundreds of assignments older than 30 days isn't a process; it's a parking place, and evidence of where the old design failed the business. Also list active escalations and script launch points on the same objects: they are workflow too.

*Column names and status values vary by release: run `DESCRIBE` on each table first.*

## 3. Classify each process

Expect the classification to shrink the job. In a typical estate that has run Maximo for a decade, a third or more of the active processes have had no instances for a year, and most of the rest use a fraction of their nodes. Run the classification workshop with the query results on the screen, one process owner per process, and record each decision with its evidence in the same register you will use for testing.

| Route | When | Example |
|---|---|---|
| Standard target feature | The target does it out of the box | Helpdesk approval, SLA escalation |
| Configure with rules | Needs rules and statuses, nothing custom | Value-band approvals |
| Simplify, then configure | The old shape won't fit, and shouldn't | A 23-node approval with 9 nodes used |
| Retire | No instances in a year | A process for a reorganisation that never happened |

**On audit.** Auditors approve controls, not diagrams. If the new design still shows who approved, against which limit, when, and with what evidence, the control survives. Invite the auditor to the intent review.

## 4. The intent card

For every process you keep, fill one card with five lines, in business language, with no product words. The process owner signs it. Only then does design start.

| Line | Example: purchase requisition approval |
|---|---|
| Trigger | A requisition over £5,000 is submitted |
| Decision | Approve, reject, or return for information |
| Who | Budget holder of the cost code; above £25,000, a director |
| By when | 2 working days, then escalate to the deputy |
| Evidence | Approver, time, comment; retained per the records policy |

**Diagram (hero):** an index card drawn on screen with the five lines typed in one by one, then stamped "signed by process owner".

Hand the card to whoever configures MRI Evolution and ask: *what's the simplest way your product delivers these five lines?* The answer is usually a few settings. If it needs custom development, go back to the card and ask whether each line is a requirement or a memory of the old system.

## 5. Worked example (synthetic)

An invented museum and gallery group has a 23-node Maximo purchase requisition workflow. Query 2.3 shows 9 nodes carried traffic last year; three value bands were merged years ago but never removed from the diagram.

| | Before (Maximo) | After (target design) |
|---|---|---|
| Design elements | 23 nodes | 4 settings: approval rule by value band, approver from cost code, 2-day SLA, escalation to deputy |
| Median approval time (test sample) | 3.4 days | 1.6 days |
| Unused routes | 14 | 0 |

Most of the time saving came from removing a role that resolved to a person on long-term leave. Fourteen routes were retired and nobody missed one.

## 6. Notifications and service levels

Count the emails before configuring any. In the synthetic group, 64 communication templates sent about 4,800 emails a week, and a survey suggested 40% were never read. Migrating all of them would train users to ignore the new system from day one.

For each notification:

1. Who must act on it?
2. What happens if it's missed?
3. Would a dashboard, a list or an SLA alert do better?

Service levels: in Maximo they are often escalations with hand-written conditions; in the target they are usually SLA settings with thresholds. Write the rule on the intent card in plain words ("2 working days excluding bank holidays") and test the clock with records created late on a Friday.

### Worked translation: an escalation becomes an SLA rule

A Maximo escalation on work orders has the condition `status = 'WAPPR' AND reportdate < SYSDATE - 2 AND wopriority <= 2`, runs every hour, and its action reassigns the record to a duty manager and sends a template email. Written as intent, that is: *priority 1 and 2 jobs not approved within 2 days go to the duty manager, who is told by email*.

Three things are wrong with copying it literally. "2 days" in the condition is 48 elapsed hours, not working days, so a job raised on Friday afternoon escalates on Sunday. The hourly schedule means the real threshold is anywhere between 48 and 49 hours. And the reassignment hides the job from the original approver's queue. In the target, the intent becomes an SLA threshold on approval for priorities 1 and 2, measured in working hours against the calendar the business actually uses, with a notification to the duty manager and the original approver kept on the record. Agree each of those three points with the process owner, write them on the card, and test with a Friday-afternoon record.

## 7. Status mapping

Map statuses from the **transition matrix** (2.5), not from the documentation, and from Maximo **internal values**, not the synonyms each site renamed.

| Maximo internal value | Target status (placeholder names) | Rule |
|---|---|---|
| WAPPR | Awaiting approval | 1:1 |
| APPR | Approved | 1:1 |
| INPRG | In progress | 1:1 |
| WMATL | On hold | Split by a hold-reason field |
| COMP | Complete | 1:1 |
| CLOSE | — | History only: archive |
| CAN | Cancelled | 1:1 |

Watch for a status that means two things, such as "waiting for materials" used for both parts on order and contractor not booked. The target may need a second field to keep reports honest.

**History.** Don't replay old routing events into the target. Keep workflow and status history in a read-only archive or reporting store, linked by record number, so an auditor can still see who approved what. Loading it as if it happened in the new product creates records that never existed.

## 8. Records in flight at cutover

| Option | How | Fits |
|---|---|---|
| Drain | Business finishes them in Maximo before cutover | Short processes |
| Map | Load at the equivalent target step via a step mapping table | Long processes with clear steps |
| Restart | Load at the start, with a note of where it was | Ambiguous cases only |

Restarting everything is simpler for IT but resets SLA clocks and asks approvers to approve twice. Send the business the in-flight list two weeks before cutover so they can drain what they can.

**Step mapping table:** for each process, each node where records can wait, and the target status or step where they land. Generate the waiting-records list from active assignments on Friday evening, load on Saturday, and have each process owner check a sample of ten by hand before Monday.

### The cutover weekend for workflows (synthetic)

| When | Activity |
|---|---|
| Two weeks before | In-flight list sent to process owners; drain campaign starts |
| Friday 17:00 | Maximo workflow routing frozen; final in-flight extract from active assignments |
| Friday 20:00 | Step mapping applied to the extract; restart list confirmed |
| Saturday | Records loaded into the target at mapped steps; SLA clocks set from original dates where the design allows |
| Sunday | Process owners check ten records each by hand; reconciliation to zero |
| Monday 08:00 | Users start in the target; a named contact per process for the first week |

## 9. Test and reconcile

- Every intent card becomes a test: trigger, right person, decision recorded, escalation on time.
- Test rejections and timeouts, not just approvals.
- Confirm roles resolve to real, available people in the target.
- Test SLA clocks around weekends and bank holidays.
- Test the edges: interfaces that start or finish a process (finance receiving approved requisitions) and mobile approvers on real devices.
- The public listing says there's no API sandbox: book a non-production environment for integration testing early.

**Reconcile records in flight to zero.** Synthetic example: 1,240 active assignments = 790 drained + 362 mapped + 88 restarted + 0 unaccounted. Keep the reconciliation as evidence beside the history archive and the audit trail stays unbroken across both systems.

### Who does what

| Role | Responsible for |
|---|---|
| Process owner (one per process) | Intent card, retirement decisions, sample checks at cutover |
| Maximo analyst | Discovery queries, code behind conditions, in-flight extract |
| Target configurator | Designing from the cards in MRI Evolution's own features |
| Test lead | Tests from cards, edge cases, reconciliation evidence |
| Audit or compliance | Review of controls on the cards, not of the diagrams |

### What to tell users

Users don't need a tour of the new configuration. They need three things per process: where their approvals now appear, how long they have before an item escalates, and who to call in the first week. Put those on one page per process, and send it with the drain list two weeks before cutover.

## 10. Pitfalls

- Planning to "migrate workflows" as an IT task.
- Rebuilding every node, including the unused ones.
- Missing logic in custom condition classes and scripts.
- Mapping statuses from synonyms instead of internal values.
- Moving every notification.
- Replaying history into the target.
- Restarting all in-flight records by default.
- Testing only approvals, only on desktops, only as administrator.

## 11. Checklist

- [ ] Discovery queries 2.1–2.6 run; results shared with process owners
- [ ] Code behind condition nodes and actions read
- [ ] Every process classified; retirements signed
- [ ] Intent card per process, signed by its owner (and reviewed with audit where needed)
- [ ] Notification survey done; each template kept or dropped with a reason
- [ ] SLA rules written in plain words and tested around weekends
- [ ] Status mapping from internal values and real transitions
- [ ] History archive designed and tested
- [ ] In-flight strategy per process; step mapping table; drain list sent two weeks ahead
- [ ] In-flight reconciliation to zero, kept as evidence

## Take-away template: the intent card pack

Suggested contents (we plan to publish blank copies on our website):

- **Intent card (one page, Word):** process name, trigger, decision, who decides (with thresholds), by when (with escalation), evidence and retention, process owner signature and date. No product words allowed.
- **Discovery sheet (Excel):** the outputs of queries 2.1 to 2.6, with columns for traffic last year, unused nodes and roles that resolve to absent people.
- **Status mapping sheet:** Maximo internal value, site synonyms, observed transitions, target status, notes for statuses that mean two things.
- **Step mapping and in-flight sheet:** each node where records wait, target step, and the reconciliation totals (drained, mapped, restarted, unaccounted), which must end at zero unaccounted.

## Disclaimer

General information only, not professional advice. Examples and numbers are synthetic. SQL is illustrative: confirm table and column names for your Maximo release and test on a copy. MRI Evolution capabilities vary by release and licence; check with the vendor. SCAITECHS LTD is not affiliated with MRI Software or IBM, and accepts no responsibility for errors in calculations, information or advice in this article, or for decisions based on it.

## Sources (public pages, checked 22 December 2026)

1. MRI Software, "MRI Software Acquires FSI, a Cloud-Based Facilities Management Solution" (16 August 2021): https://www.mrisoftware.com/uk/?p=39788
2. Digital Marketplace (G-Cloud 13), service listing under the former name Concept Evolution: https://www.applytosupply.digitalmarketplace.service.gov.uk/g-cloud/services/718272186792788
3. IBM Community, "From your experience, what are the right and wrong ways to use workflow" (discussion, 2021): https://community.ibm.com/community/user/discussion/from-your-experience-what-are-the-right-and-wrong-ways-to-use-workflow
4. IBM Community, "Maximo 7.6.1.2 to MAS 9: what should we really watch out for" (discussion, Oct–Nov 2025): https://community.ibm.com/community/user/discussion/maximo-7612-mas-9-what-should-we-really-watch-out-for
