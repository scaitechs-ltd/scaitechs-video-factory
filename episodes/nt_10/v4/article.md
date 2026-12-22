# MRI Evolution Configuration: Stop the Drift Before It Starts

*By Flavio Negri, Director and Chief Architect, SCAITECHS LTD*

Twenty-three job statuses, nine of them used last year, and nobody can say why the other fourteen exist or which reports still count them. That's configuration drift. It's the predictable result of a product that lets administrators change almost anything without code, used by five administrators over five years, each solving that week's problem.

This guide sets out a configuration method for MRI Evolution that stays explainable. It covers nine layers built in order, a design workbook that records the reason for every value, a service level test you can run on paper and then in the system, rules for statuses, roles and mandatory fields, light change control, and a clean-up method for a system that has already drifted. Rules, escalations and notifications are covered in the companion guide on workflow automation.

SCAITECHS LTD is independent and not affiliated with MRI Software. This is general practice drawn from public material. Options differ by release, so confirm every behaviour on yours.

---

## 1. Why a no-code system drifts

MRI Evolution is configured, not customised. Administrators can rename fields, set field rules, change layouts, and add workflows, reports and dashboard measures without programming. That's a strength, and it's also why the system drifts. Each change is small, but they add up over time.

**Symptoms of drift:**

- Two fields that seem to mean the same thing.
- A report that counts a status nobody uses.
- A rule that fires on jobs it was never meant for.
- An administrator who's afraid to delete anything.

**Locking configuration down doesn't work.** Teams that try it end up with spreadsheets beside the system. What works is **configuring deliberately**: every value has a reason, an owner and a test. In practice, that means one workbook and about an hour a week.

---

## 2. Nine layers, built bottom up

| # | Layer | Typical contents | Cost of a late change |
|---|---|---|---|
| 1 | Organisation and locations | Sites, buildings, floors, spaces, zones | Very high: every job, asset and report points here |
| 2 | Reference data | Priorities, statuses, problem codes, cause codes | Very high: clocks, routing and interfaces |
| 3 | Commercial rules and service levels | Contracts, targets, calendars, pause reasons | High: every monthly figure |
| 4 | People and roles | Role matrix, teams, suppliers | Medium |
| 5 | Assets and planned maintenance | Asset classes, instruction sets, PPMs | Medium to high |
| 6 | Screens and terminology | Labels, layouts, field rules | Low per change, high in total |
| 7 | Workflow | Rules, escalations, notifications | Medium |
| 8 | Reporting | Reports, dashboard measures | Low to medium |
| 9 | Interfaces and mobile | Finance, BMS, mobile app settings | High: a failure is often silent |

**Configure from the bottom up. Test from the top down.** Decide layers 1 to 3 before Go-Live, because they're cheap then and expensive afterwards. Layers 6 to 8 are where most change happens later, so they need the tightest control, even though each change looks tiny.

---

## 3. Locations: the layer every job hangs from

Every level should mean the same thing everywhere: **site → building → floor → space**, plus **zones** for car parks, roofs and external areas.

A synthetic error: one branch of the hierarchy puts "Ground Floor" at building level, so the "jobs by building" report lists Ground Floor as a building. Nothing clever is needed to prevent it, just consistency.

Checks before Go-Live:

- [ ] Every level means one thing.
- [ ] External areas have their own zones.
- [ ] No two children of the same parent share a name.
- [ ] Codes are stable and names may change. Reports and interfaces join on codes, and people read names.

---

## 4. The design workbook

Don't open the admin screens on day one, and don't copy an old configuration without reading it. Start with a workbook:

- one tab per layer;
- a **decisions log** (decision, reason, who agreed, date);
- a **change log** (request, impact, approval, test, release, verify).

For every value, answer four questions:

| Value | Need and reason | Agreed by | Proven by | Changed by |
|---|---|---|---|---|
| Priority P2 | 4-hour attendance, contract schedule 3 | Client contract manager | Test case SLA-02 | Contract manager |
| Status *On hold* | Pause for agreed reasons only | Head of estates | Test case ST-05 | Administrator, through the change log |
| Problem code *Electrical > No power* | Triage and trade routing | Helpdesk lead | Test case PC-11 | Helpdesk lead |

If a value has no reason, it doesn't go in. If nobody will own its changes after Go-Live, it doesn't go in either.

### Problem codes: three designs

| Design | Speed at the helpdesk | Reporting value |
|---|---|---|
| Flat list of about 180 codes | Slow | Poor: too many near-duplicates |
| Three trades only | Fast | Almost none |
| **Two levels: trade, then symptom. Cause recorded at completion** | Fast | Good |

If your release can't hold two levels in one list, model it with two fields. The design holds either way.

### The "used by interface" column

Add it to every list. Once a finance or BMS interface maps your codes, a harmless rename becomes a failed interface overnight. Any value flagged this way needs a change request before it can be renamed or retired.

---

## 5. Service levels: the weekend test

**Test:** an urgent job is logged at **17:45 on a Friday**. The target is **4 working hours**, working hours are **08:00 to 18:00**, and **Monday is a bank holiday**. When is it due?

| Configuration | Due |
|---|---|
| Round-the-clock calendar | Friday 21:45 |
| Working hours, bank holidays not loaded | Monday 11:45 |
| Working hours with the bank holiday | **Tuesday 11:45** |

Working: 15 minutes are used on Friday (17:45 to 18:00), leaving 3 hours 45 minutes. Saturday, Sunday and Monday aren't working days, so the job is due at Tuesday 08:00 + 3:45 = 11:45.

The right answer is **the one the contract says**. Write one row per priority and target:

| Priority | Target | Measured from | Measured to | Calendar | Paused by |
|---|---|---|---|---|---|
| P1 Emergency | 2 h | Logged | Attended | 24/7 | Access refused (evidenced) |
| P2 Urgent | 4 working h | Logged | Attended | Working hours + bank holidays | Access refused, client quote approval |
| P3 Routine | 5 working days | Logged | Completed | Working hours + bank holidays | Parts on order (agreed list) |

Get it signed at mobilisation. Then prove it in the system: log a test job at 17:45 on a Friday before a bank holiday and check the due time it shows. Repeat for every priority and calendar, and keep the screenshots with the signed table.

**Copy structures, never assumptions.** A retail contract may measure attendance from when the store reported the fault, on trading hours. Copy the workbook layout, the test set and the role matrix from another contract, then fill every row again from the new contract's schedules.

---

## 6. Statuses, roles and the fields people hate

### Statuses

Statuses start, pause and stop the clock. A typical drift: *awaiting client approval* is added for quotes, then reused for jobs waiting for access. The contract allows a pause for quotes, not for access, and nobody notices until an audit. **Fix:** one *on hold* status with a **reason code**, and a decisions-log entry saying which reasons pause the clock.

### Roles

Grant access to roles, never to individuals. Eight documented roles are better than 140 hand-built users.

| Role | Log calls | Approve quotes | Approve invoices | Change configuration |
|---|---|---|---|---|
| Helpdesk | ✔ | | | |
| Supervisor | ✔ | ✔ | | |
| Contract manager | | ✔ | | |
| Finance | | | ✔ | |
| Administrator | | | | ✔ |

Separate duties where money is involved. No role should both approve quotes and approve invoices. Test restrictions by **logging in with a test account per role**, because settings show intent and a test login shows behaviour. Review the matrix quarterly and remove leavers on the day they leave.

### Mandatory fields

Every mandatory field costs time on every job. At 40 seconds per job and 30,000 jobs a year, one field costs about **333 hours a year**. If it's needed only on breakdowns (about a quarter of jobs), a conditional rule cuts that to about 83 hours, and the data is better because people aren't typing full stops to get past it. Make a field mandatory only when a report, a contract clause or a downstream process needs it, and record why.

### Terminology

Keep a **terminology map** with these columns: contract term, screen label, mobile label, report label. Never reuse a field for a new meaning without moving the old data first, or last year's figures change without anyone noticing.

---

## 7. Change control and the clean-up

### Change control

One row per change: request, impact, approval, test, release, verify. For a label, that's one row.

**Reconciliation report:** jobs by status and month. Run it before and after every release. If a total moves unexpectedly, stop. Find out early which environments you have, and whether configuration moves between them or is re-keyed by hand.

**Standing test set:**

- a job logged at the weekend;
- one on a bank holiday;
- one out of hours;
- a reopened job;
- one job of each type completed end to end on the mobile app;
- a login as every role, attempting something that role must not do.

### Clean-up is configuration in reverse

1. **Inventory** every list, with usage counts for the last 12 months.
2. **Agree a target design** with the head of estates.
3. **Move open jobs** off the values you'll retire.
4. **Retire in small batches.** Make values inactive (or use your release's retirement option) rather than deleting them, and rerun the reconciliation report after each batch.
5. **Rebuild the monthly report last**, on the clean lists.

A synthetic healthcare property team took weeks, not days, and that was fine. Statuses went from 23 to 9 and "reference" fields from 3 to 1, and the monthly report matched the finance figures for the first time.

### Catch drift in the act: the monthly list comparison

Once a month, export each controlled list (statuses, priorities and their targets, problem codes, service level rows, roles) to a dated file, and compare it with last month's. Any difference without a matching row in the change log is drift caught in the act.

| Difference found | Typical cause | Action |
|---|---|---|
| New value with no change log row | An administrator solving one week's problem | Log it retrospectively or retire it |
| Changed target on a priority | A "temporary" tweak during a dispute | Restore, or log with the contract reference |
| Role granted a new right | A one-off request | Review against the role matrix |

In the synthetic team, the first comparison found six unlogged changes. One was a priority whose target had moved from four hours to eight, which had quietly flattered the response figures for two months. The comparison takes ten minutes with any file-compare tool, and it keeps the workbook true.

---

## Worked example: one configuration change, start to finish

A synthetic request arrives: "Add a status for jobs waiting for parts."

| Step | What happens | Evidence |
|---|---|---|
| Request | Helpdesk lead asks for a new status | Change log row CR-041 |
| Impact | Is this a new status, or an *on hold* reason? Does it pause the clock? Is the status list used by an interface? | Workbook check: *on hold* exists; finance interface maps statuses |
| Decision | Add reason code *Parts on order* under *on hold*; pauses the clock only for P3 routine work, per contract schedule 3 | Decisions log D-112, signed by contract manager |
| Test | Test jobs: P2 with the reason (clock must not pause), P3 with the reason (clock pauses), report by status and month before and after | Test cases ST-09, ST-10; reconciliation report saved |
| Release | Configured in production; helpdesk briefed in two lines | Release note |
| Verify | One week later, count jobs with the reason and check none are P1 or P2 with paused clocks | Verification query result |

The tempting alternative, a new status called *Awaiting parts*, would have needed an interface change, broken the status-and-month report, and set up the same reuse problem that produced 23 statuses in the first place.

## Questions we hear

**"We inherited a system with no workbook. Where do we start?"** Export every list with usage counts for the last twelve months. That export is the first draft of the workbook. Fill in the reason and owner columns as you go, and leave blanks visible. A blank is a decision you haven't made yet.

**"How many statuses is right?"** There's no magic number. Each status should start, pause or stop a clock, change who can act, or feed a report someone reads. Most reactive processes need fewer than a dozen.

**"Our administrator left and nobody knows the configuration."** Start with the reconciliation report and the test set, then build the workbook from the screens layer by layer. It's slower than asking the person who left, but it produces something the next person can use.

---

## Mistakes we see

| Mistake | Consequence | Prevention |
|---|---|---|
| Copying a previous contract's configuration as-is | Wrong clocks, wrong calendars, disputed reports | Copy structures. Refill every row from the new contract |
| Reusing a status for a second meaning | Clock pauses that the contract doesn't allow | One status, reason codes, decisions log |
| Deleting retired values | Old jobs and reports lose meaning | Make them inactive. Rerun the reconciliation report |
| Testing by reading settings | Restrictions that don't work in practice | Log in as each role |
| Renaming an interface-mapped code | Silent interface failure | "Used by interface" flag and change request |

---

## Copy-ready kit

**Download idea: "Configuration design workbook".** One tab per layer (nine), plus a decisions log and a change log. Columns on every layer tab:
Code | Name | Meaning (one line) | Why we need it | Agreed by | How we test it | Owner after Go-Live | Used by interface (yes or no, which) | Pauses the clock (statuses only) | Active from | Retired on.

**Service level test sheet (one row per priority and calendar):**
Priority | Target (hours) | Measured from (logging or acknowledgement) | Measured to (attendance or fix) | Calendar | Pause statuses and reasons | Test job logged at | Expected due time | Due time shown | Screenshot reference | Pass or fail.

**Catch drift in the act.** Export each controlled list monthly to a dated file, load the two latest exports into any database (`list_export` with columns `export_month`, `list_name`, `code`, `name`, `attr1` for the target or flag that matters), and compare:

```sql
-- values added or changed since last month (DB2 and SQL SERVER use EXCEPT; ORACLE uses MINUS)
SELECT list_name, code, name, attr1 FROM list_export WHERE export_month = '2026-12'
EXCEPT
SELECT list_name, code, name, attr1 FROM list_export WHERE export_month = '2026-11';
```

Swap the two months to see values removed. Every row must match a line in the change log; any row that doesn't is drift.

**Monthly ten-minute check:**

- [ ] Lists exported and compared, differences matched to the change log.
- [ ] Jobs-by-status-and-month report run, totals as expected.
- [ ] One test login per role still exists and still can't do what it mustn't.
- [ ] Leavers removed on the day they left.

**Read next:** *Workflow Automation in MRI Evolution: Rules, Escalations and Notifications That People Still Read*

---

## Diagrams for the illustrator

1. **Hero: the drift meter.** A nine-layer cake with a meter beside it that climbs at each administrator handover over five years. Teal layers, drift in red.
2. **Location tree.** A site, building, floor and space tree with one rogue "Ground Floor" at building level that turns red and snaps into place. Zones for the car park and roof.
3. **Workbook grid.** Four question columns filling cell by cell for three values.
4. **Weekend test.** A clock at 17:45 on Friday and three due-time counters (Fri 21:45, Mon 11:45, Tue 11:45). The contract clause lights up the third.
5. **Mandatory field cost.** Two bars, 333 h and 83 h.
6. **Clean-up path.** Five stages, with a status counter falling 23 → 18 → 13 → 9.

---

## Sources (public pages, checked 22 December 2026)

- MRI Software: FSI becomes MRI Software (15 June 2022). https://www.mrisoftware.com/uk/?p=55307
- UK Digital Marketplace, G-Cloud listing: MRI Evolution (configuration without programming, workflow export, hosting, no API sandbox). https://www.applytosupply.digitalmarketplace.service.gov.uk/g-cloud/services/718272186792788

---

*General information only. All examples, figures and names are synthetic. SCAITECHS LTD is not affiliated with MRI Software. Check options and behaviour on your own release with your vendor, and test before changing a live system. SCAITECHS LTD accepts no responsibility for errors in calculations, information or advice, or for decisions based on this content.*
