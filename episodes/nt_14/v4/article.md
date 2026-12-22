# Planned Preventive Maintenance in MRI Evolution: Calendar, Shiftable and the Late Legal Test

*By Flavio Negri, Director and Chief Architect, SCAITECHS LTD*

An annual safety test was done two months early to fit a planned shutdown. On a **calendar** PPM the next due date stayed where it always was, so the following test fell **fourteen months** later. Nobody missed a visit, but the test still broke its twelve-month maximum. On a **shiftable** PPM the next date would have followed the actual completion, and the interval would have held.

That single setting, the PPM class, is one of several decisions that make a planned maintenance programme in MRI Evolution defensible or not. This guide covers the records that make up a plan, how to express frequency, the class decision, families, dormant records and issuing, PPM actions for child assets, a compliance figure that survives an audit, and the one date that matters in a migration. The content of the work (steps, compulsory evidence, estimates) is covered in the companion guide on instruction sets.

SCAITECHS LTD is independent and not affiliated with MRI Software. Behaviour described here follows MRI's public user guide. Test it on your release. A competent person confirms statutory intervals for your buildings.

---

## 1. The records that make up a plan

| Record | Answers | Notes |
|---|---|---|
| Asset (or building, location, classification level) | On what? | A PPM's scope can be wider than one asset, for example a fabric survey of a building |
| Instruction set | What work? | Steps, estimates, requirements |
| Contract | Under what terms? | Service weeks, commercial terms, planning horizon |
| PPM | How often, from when, by whom? | One asset often has several PPMs, one per interval |
| Dormant records | Future occurrences | Generated ahead to the contract's horizon |
| Issued task | The engineer's work | On the device, with evidence |

**Fix the register first.** In SFG20's *State of FM 2026* survey (nearly 200 respondents, reported 21 April 2026), 38% of respondents didn't update their asset register or didn't know how often it was updated, and only 13% updated it monthly. A plan built on a stale register is wrong from day one.

---

## 2. Frequency, written one way

An interval is stored as a pair: a number and a unit. Six-monthly is *6, monthly*. It could also be written as *26, weekly*. **Don't mix conventions.** Twenty-six weeks is 182 days and six months averages about 183. Over a few years the two drift apart, families stop coinciding and reports count the same work twice.

| Interval | Use | Not |
|---|---|---|
| Monthly | 1, monthly | 4, weekly |
| Quarterly | 3, monthly | 13, weekly |
| Six-monthly | 6, monthly | 26, weekly |
| Annual | 12, monthly (or 1, yearly. Pick one and keep it) | 52, weekly |

**Seasonal PPMs** handle uneven work. Set the occurrences per year, then the dates (for example heating start-up on 1 October and shut-down on 1 May). **Active months** suspend occurrences in unticked months. **Default day** fixes monthly work, for example to the first Tuesday.

**Daily work.** Check whether your release offers a daily frequency before you design daily rounds around it. Older set-ups used weekly PPMs or scheduled tasks.

---

## 3. Calendar or shiftable

| Class | Next date after an early or late visit | Protects | Suits |
|---|---|---|---|
| Calendar | Stays on the original rhythm | Fixed visit dates | Contracted visit days, access windows, cleaning rounds |
| Shiftable | Resets from the actual completion | The interval | Tests with a legal or manufacturer maximum interval |

MRI's guide gives the shiftable example of a visit due on the 15th and done on the 13th, so the next one is due on the 13th.

### Worked example: the early test

| | Calendar | Shiftable |
|---|---|---|
| Due | 15 March | 15 March |
| Done (early, to fit a shutdown) | 20 January | 20 January |
| Next due | 15 March next year | 20 January next year |
| Interval to next | **about 14 months** | 12 months |
| Twelve-month maximum | **Broken** | Held |

An early visit on a calendar plan stretches the next interval. A late visit breaks the interval on either class, and then the class decides whether the following visit returns to the old rhythm or keeps the new one.

**Decide per regime and record why.** Then test it: complete one PPM early and one late, and check the next dates in the planner before applying the design across the estate.

The guide also lists a calendar class with "PAT" in its name. The name suggests portable appliance testing, but confirm its behaviour on your release before you rely on it.

### When the regulation decides: gas safety and the two-month window

Sometimes the regulation settles the class for you. For landlord gas safety checks in Great Britain, the Gas Safety (Installation and Use) (Amendment) Regulations 2018 allow the annual check to be carried out up to two months before its due date while **keeping the original deadline**, as if the check had been done exactly twelve months after the previous one, much like an MOT.

| Class | What happens when the check is seven weeks early |
|---|---|
| Calendar, with a two-month early window | Next due date stays on the anniversary. Correct for this regime |
| Shiftable | Next due date moves seven weeks earlier. Repeated every year, the schedule creeps forward and costs an extra visit roughly every six years |

So the "statutory means shiftable" shortcut is wrong here. Read each regime's own rules, record the reason for the class in the plan review, and confirm the duty with a competent person.

---

## 4. Families: one visit instead of four

Synthetic chiller with four regimes:

| Regime | Visits per year |
|---|---|
| Monthly | 12 |
| Quarterly | 4 |
| Six-monthly | 2 |
| Annual | 1 |
| **Planned separately** | **19** |
| **With family task override** | **12** |

With **family task override**, the longest regime absorbs the shorter ones when they coincide. The override happens only if **all four** match:

1. same asset;
2. same family code;
3. same contract;
4. same **service week**, which is the one that usually breaks, because PPMs created in different batches start in different weeks.

There's no error when they don't match. You just get separate tasks again.

**Content must follow.** The annual instruction set must include the monthly checks, or the monthly evidence disappears in exactly the months the visits coincide. The symptom is a gap in the readings every December.

**Shiftable families** keep the family aligned: completing the **controller** PPM early or late shifts the whole family. At least one PPM must be the controller, or nothing shifts. The guide advises against mixing shiftable calendar and shiftable family PPMs on the same asset.

---

## 5. From dormant to done

### Horizon

The contract decides how many months of dormant records are generated. A long horizon shows five-yearly overhauls in a lifecycle view, while a short one makes changes take effect quickly. Many estates use twelve months. **Write down when dormant records are regenerated after a PPM change, and who does it**, or the planner and the PPM will disagree.

### Issuing lead times (illustrative)

| Regime | Issue lead time |
|---|---|
| Routine | 7 days |
| Permit work | 14 days |
| Statutory | 21 days |
| Shutdown work | 28 days |

Avoid manual issuing as a routine. When a planner hand-picks tasks each week, the compliance figure measures the planner's choices.

### PPM actions for child assets

One task on a fire alarm panel, with an **action per detector**, gives one visit, one compliance result and detector-level evidence. *Before complete* and *before sign off* can block the task until every action is answered, and the report shows which detectors were left.

### On the device

- Record the **real** completion time, because shiftable PPMs depend on it.
- Record a locked plant room as **no access**, never as complete.
- Raise follow-on work from the task, so defects stay linked to the asset.
- Supervisors sample completed tasks monthly against what's physically there.

---

## 6. A compliance figure you can defend

Synthetic month: headline PPM compliance **91%**. Inside it:

| Line | Value |
|---|---|
| Statutory | 97%, **3 tasks overdue** |
| Mandatory | 94% |
| Optimal | 90% |
| Discretionary | 88% |
| Evidence complete (all compulsory answers and documents present) | 84% |

Rules:

- **Report statutory work on its own line.** Never average it with discretionary work.
- **Add an evidence measure**, so "complete" means done.
- **Show suspensions.** A synthetic housing provider suspended 64 boiler PPMs for a refurbishment that slipped by 13 months. Those checks dropped out of the compliance base and the percentage went **up**. Suspend, don't delete. Record the reason and owner, put the list in the monthly pack under the headline, and review every suspension older than 60 days.

---

## 7. Migrating: the one date that matters

The most important migration field for PPM is the **last completed date**. If it's wrong, every next date is wrong, and day one brings a flood of overdue tasks.

1. Extract last completed dates per asset and regime from the old system.
2. Load them, and let MRI Evolution build next due dates.
3. **Reconcile next due, old against new, asset by asset.**
4. Look at week one of the new planner. If it holds far more work than a normal week, a date didn't come across.
5. Switch.

---

## Plan review checklist

- [ ] Asset register cleaned before PPMs are built.
- [ ] The maintenance source is recorded for each regime (own, manufacturer, licensed standard such as SFG20).
- [ ] One frequency convention per interval.
- [ ] Class chosen per regime with a recorded reason, and early and late visits tested.
- [ ] Families have matching asset, family code, contract and service week. Annual content includes shorter-interval checks.
- [ ] A controller exists in every shiftable family.
- [ ] Start weeks staggered so no week holds more planned hours than people.
- [ ] The dormant record regeneration rule is written down.
- [ ] Lead times are set per regime. No routine manual issuing.
- [ ] PPM actions are used for child assets, with completion blocks.
- [ ] Statutory work is reported on its own line, with an evidence measure and a suspension list.
- [ ] Migration: last completed dates reconciled and week one checked.
- [ ] Changes to live regimes are logged: old value, new value, reason, approver, date.

---

## Worked example: a plan review before Go-Live

A synthetic plan review, done the way an auditor would on a first visit, two weeks before Go-Live.

| Check | Query or view | Finding | Action |
|---|---|---|---|
| Assets with no PPM | Assets in maintainable classes without an active PPM | 214 | 180 were decommissioned (register fix); 34 needed regimes |
| Assets covered twice | Same asset, same regime, two PPMs | 57 | Duplicates from two load batches; removed |
| Statutory regimes on the wrong class | Statutory flag with class = calendar | 23 | Moved to shiftable after the competent person confirmed the maximum intervals |
| Families that won't override | Same family code, different service weeks | 41 assets | Start weeks aligned |
| Peak weeks | Planned hours per week against available hours | 3 weeks above 120% | Start weeks staggered across the quarter |
| Next due in the past | Next due earlier than Go-Live | 96 | Last completed dates corrected from the old system |

The review took two days with a reporting copy. It avoided a first week with 96 overdue tasks and 57 duplicated regimes, and it took 180 decommissioned assets off the register.

## Questions we hear

**"Calendar or shiftable for cleaning?"** Usually calendar, because cleaning is tied to days and access. Shiftable helps when cleaning is condition-based, which is rare.

**"Should we generate dormant records five years ahead?"** Only if you use the lifecycle view and have a regeneration routine. Otherwise twelve months is enough, and changes are simpler.

**"How do we handle a regime the competent person says needs a written scheme interval?"** Use the interval from the written scheme, record the scheme reference in the PPM or instruction set, and set the class to protect the maximum interval. When the scheme changes, the change goes through the same log as any other regime change.

**"Our compliance figure dropped after Go-Live. Is the new system wrong?"** Often it's more honest. Check whether the old figure excluded suspended PPMs, counted no-access as complete, or averaged statutory with discretionary work. Show both figures for a month with the reasons, so the drop isn't mistaken for poor performance.

---

## Mistakes we see

| Mistake | Consequence | Prevention |
|---|---|---|
| Calendar class on a legal maximum interval | Early visits stretch the next interval | Shiftable, or a recorded reason |
| PPMs loaded in different batches | Families don't override, double visits | Align service weeks |
| Annual set without the monthly checks | Monthly evidence gaps | Annual content includes shorter-interval checks |
| Manual issuing as routine | Unexplainable compliance | Lead times per regime |
| "No access" closed as complete | Hidden risk | Separate status and reason |
| Deleting PPMs during refurbishment | Checks silently leave the compliance base | Suspend, record why, review at 60 days |
| Wrong last completed dates at migration | Day-one flood of overdue tasks | Reconcile next due, asset by asset |

---

## Copy-ready kit

**Download idea: "Class decision table".** One row per regime:
Regime | Legal or manufacturer basis | Rule type (maximum interval, fixed window, early window) | Class chosen (calendar, shiftable, shiftable family) | Reason | Early visit tested (date) | Late visit tested (date) | Owner.

**Compliance split (on your own extract of tasks due in the month):**

```sql
SELECT criticality,                         -- statutory, mandatory, optimal, discretionary
       COUNT(*)                                             AS due,
       SUM(CASE WHEN completed_on <= due_on THEN 1 ELSE 0 END) AS on_time,
       SUM(CASE WHEN completed_on IS NOT NULL
                 AND evidence_complete = 1 THEN 1 ELSE 0 END)  AS complete_with_evidence
FROM ppm_task_extract
WHERE due_on >= :month_start AND due_on < :next_month_start
  AND suspended = 0
GROUP BY criticality;

-- what the headline leaves out
SELECT ppm_ref, asset_ref, suspended_since, suspend_reason, owner
FROM ppm_extract
WHERE suspended = 1
ORDER BY suspended_since;
```

Put the second result directly under the headline in the monthly pack, and flag every suspension older than 60 days.

**Read next:** *SFG20 in CAFM and EAM Systems: Five Bids, One Standard, Forty Percent Apart*

---

## Diagrams for the illustrator

1. **Hero: the broken window.** Two parallel timelines under a shaded twelve-month window. On the calendar lane an early visit stretches the next gap to 14 months and the window turns red. The shiftable lane stays inside it.
2. **Plan chain.** Asset → instruction set → contract → PPM → dormant records → task.
3. **Family collapse.** A stacked bar of 19 visits collapses to 12, with four alignment ticks (asset, family, contract, week).
4. **Controller.** A family block where a late controller pulls all members along, beside a family without a controller that stays frozen.
5. **Fire panel actions.** One task with 20 detector rows and a lock on "complete".
6. **Compliance split.** A headline of 91% opening into five lines, with three red statutory cells and a suspension list underneath.

---

## Sources (public pages, checked 22 December 2026)

- Electrical Times: SFG20 State of FM 2026 survey (21 April 2026). https://www.electricaltimes.co.uk/less-than-2-in-5-fm-professionals-have-100-accurate-asset-registers-reveals-new-survey/
- MRI Software: FSI becomes MRI Software (15 June 2022). https://www.mrisoftware.com/uk/?p=55307
- UK Digital Marketplace, G-Cloud listing: MRI Evolution. https://www.applytosupply.digitalmarketplace.service.gov.uk/g-cloud/services/718272186792788
- HSE: Gas safety, landlords and letting agents (FAQ on the two-month window, Gas Safety (Installation and Use) (Amendment) Regulations 2018). https://www.hse.gov.uk/gas/domestic/faqlandlord.htm

---

*General information only. All examples, figures and names are synthetic. SCAITECHS LTD is not affiliated with MRI Software. Statutory intervals depend on the building, its use and the equipment, and must be confirmed by a competent person. Check PPM behaviour on your own release. SCAITECHS LTD accepts no responsibility for errors in calculations, information or advice, or for decisions based on this content.*
