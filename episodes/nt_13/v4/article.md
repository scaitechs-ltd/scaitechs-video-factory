# Instruction Sets in MRI Evolution: One Typo, Four Hundred PPMs

*By Flavio Negri, Director and Chief Architect, SCAITECHS LTD*

One field on one instruction set said two staff instead of one. Four hundred and twenty quarterly PPMs used that set, so 1,680 tasks a year each carried a phantom second engineer for an hour and a half. The resource plan held **2,520 hours a year** of work for people who didn't exist, which is more than one and a half full-time engineers. The contract looked under-resourced on paper for two years.

Instruction sets are the content behind planned and reactive work in MRI Evolution: the steps engineers follow, the readings they record, and the time, people, skills and documents a job needs. PPMs are the schedule that borrows that content. This guide covers the library: steps that prove something, how much to make compulsory, estimates, requirements that block completion, the contract-assignment trap, library design and governance, and SFG20 content. Scheduling (frequencies, calendar versus shiftable, families) is covered in the companion guide on planned preventive maintenance.

SCAITECHS LTD is independent and not affiliated with MRI Software or SFG20. Field names follow MRI's public user guide. Confirm the behaviour on your release.

---

## 1. The fan-out: one record, hundreds of copies

| Item | Synthetic value |
|---|---|
| PPMs using the set | 420 (quarterly) |
| Tasks per year | 420 × 4 = 1,680 |
| Time per task | 1.5 h |
| Extra staff from the typo | 1 |
| Phantom hours per year | 1,680 × 1.5 × 1 = **2,520 h** |
| Full-time equivalents (at about 1,600 productive h) | about **1.6** |

Nobody sees this from inside a single task, because two people for ninety minutes looks reasonable. It only shows up in an estate-wide question, such as planned hours by trade. **So check a shared set with the care its reach deserves**, and run estate-wide reports on the library itself (section 8).

---

## 2. Steps that prove something

An instruction set has **instruction text** (free text that engineers read but reports can't count) and **steps** (structured questions whose answers are stored). Evidence has to be a step.

| Weak step | Strong step |
|---|---|
| "Chilled water checked?" (tick) | "Chilled water flow temperature (°C)", number with min 6, max 8 |
| "Belt OK?" (yes/no, nothing on failure) | "Belt condition" (pass/fail). On fail, child steps: "Describe the defect" (text), "New belt fitted?" (yes/no) |
| "Emergency lighting tested" | "Duration test result" (pass/fail) + "Luminaires failed" (number) |

**Branching** with parent and child steps keeps the normal path short and the exception path thorough. The defect detail is then structured when someone later asks how many belts failed on that model this year.

**Trap: frequency on a step is informational.** Steps can carry their own period and frequency, but the user guide describes these fields as informational. An annual step still appears on every monthly visit. If the work differs by frequency, use separate sets or PPM families.

---

## 3. How much should be compulsory?

Compulsory steps must be answered before a task can be completed on the mobile app (MRI Evo GO, formerly FSI GO, in the app stores) or signed off to history. It's the strongest control you have, and it's easy to overuse.

| Synthetic library | Steps compulsory | Answers that look like defaults |
|---|---|---|
| A | 15% | about 3% |
| B | 90% | over 40% |

When everything is compulsory, engineers type the first value that lets them close. **Make a step compulsory only for:**

- safety-critical checks;
- statutory evidence;
- key measurements with ranges.

**Two monthly library reports:**

1. Planned sets with **no** compulsory steps, where tasks close with nothing recorded.
2. Compulsory numeric answers that **never vary**. A reading of exactly 7.0 for 200 visits in a row isn't a stable chiller. It's a habit.

---

## 4. Estimates from actuals

Estimates (staff, time, costs) flow into every PPM that uses the set. The two-person typo came from the original tender, where two people were priced for a job one person does.

**Annual estimate review (illustrative):**

| Set | Estimate (h) | Median actual (h) | Variance | Action |
|---|---|---|---|---|
| MECH-AHU-03M | 1.5 | 1.4 | −7% | Keep |
| MECH-CHL-12M | 6.0 | 3.9 | −35% | Review |
| FIRE-FD-06M | 0.5 | 0.8 | +60% | Review |

Rules:

- Flag anything more than **25%** out, in either direction.
- Use the median, not the mean, so one stuck job doesn't distort it.
- Keep travel out of sets used across very different sites.
- If a PPM multiplies the estimate by asset quantity, make sure the set's estimate is **per unit**, or ten detectors become ten times ten.

**Does a PPM follow a change to its set?** Test it on your release. Some fields flow through and others don't, and tasks already issued normally keep their old content. Time content changes for the gap between cycles, or half a quarterly round runs old steps and half new.

---

## 5. Requirements that block completion

| Requirement | Purpose |
|---|---|
| Skills | Only qualified people are offered the task |
| Stock | Parts are reserved |
| Permits | Dangerous work is gated |
| Regulations | Linked once on the set, so compliance reports can find open tasks by rule |
| **Compulsory documents** | The task can't reach complete or history without them |

**Make statutory certificates compulsory documents.** A month-end chase for missing paperwork becomes a control at the moment the work is done, while the engineer is still on site.

**Keep the regulation list short and owned:**

```
reg_ref       title (short)                     owner            review_by
REG-GAS-01    gas safety annual check           compliance lead  2027-03
REG-LOLER-01  lifting equipment thorough exam   compliance lead  2027-03
REG-L8-01     water hygiene risk control        (none)           (none)   <- fix
```

---

## 6. The set nobody could select

Synthetic: a logistics company built clean loading-bay instruction sets for a new contract, and on day one none of them could be selected. A set needs **three conditions**:

1. **Assigned to the contract.**
2. **Active.**
3. **A compatible "use for" value** (call logging, PPM, scheduled task, occupier app). For PPM actions, all three apply.

The team built a report of **active sets with no contract**. The first run found 37. It now runs before every mobilisation, and the count on Go-Live day is zero. Put contract assignment on the release checklist.

---

## 7. Designing the library

### Grain

| Grain | Easy to govern | Specific enough | Stays aligned |
|---|---|---|---|
| Generic | ✔ | ✘ | ✔ |
| Per model | ✘ | ✔ | ✘ |
| Per site | ✘ | ✔ | ✘ (copies diverge) |
| **Asset type + frequency** | ✔ | ✔ | ✔ |

Add a variant only where the work genuinely differs.

### Planned and reactive apart

Use the **use for** field to separate planned sets (technical steps and evidence) from reactive descriptions. On the reactive side, the description becomes the problem code the call handler picks, so write for someone choosing under pressure with an occupier on the phone. Thirty clear choices beat six hundred precise ones, because a choice nobody can find gets replaced by "other".

### Codes

Give every set a readable, stable code, for example `MECH-CHL-12M` (discipline, asset type, frequency). **Never reuse a retired code for different work.** Reports and post-migration cross-references depend on codes. Descriptions can change. A code should never change meaning.

### A naming convention that exposes duplicates

The cheapest clean-up is the one a naming convention does for you. Build every set code from the same parts, in the same order:

```
<discipline>-<asset type>-<frequency>[-<variant>]
e.g. MECH-AHU-12M        annual air handling unit service
     MECH-AHU-03M        quarterly
     ELEC-EMLT-01M-A     monthly emergency lighting, variant A (only where the work truly differs)
```

Sort the library by code and duplicates sit next to each other, where anyone can see them. In a synthetic library of 1,900 sets, the first sort found 312 near-identical pairs, mostly site clones with one changed step. Merging them took a month.

Two cautions. First, every merged set takes its PPMs with it, so after each merge check the affected PPMs in the planner and confirm the next tasks carry the merged content. Second, never recycle a retired code for new work, or history reports will join old tasks to new content.

---

## 8. Governing the library, and SFG20

**Four habits:**

1. Mark shared sets as **master instruction**, so only the library owner can edit them.
2. Update the **version** and **version date** on every change.
3. Keep **codes permanent**.
4. Keep a **change log outside the system**:

```
code          old  new  date        reason                            approver
MECH-CHL-12M  3    4    2026-11-04  estimate from actuals (6.0 -> 4.0) maintenance manager
FIRE-FD-06M   2    3    2026-11-18  added compulsory test step        compliance lead
```

Test every change by issuing a task and completing it on a device before releasing it to the estate.

**SFG20.** With an SFG20 licence and the integration enabled, the standard's content arrives as governed sets. Leave those to the integration, and keep your local additions in separate sets so the next update doesn't overwrite them. Map SFG20's four **criticality** ratings to a reportable field:

| Colour | SFG20 meaning |
|---|---|
| Red | Statutory / legal |
| Pink | Mandatory / business critical |
| Amber | Optimal (function critical, best practice) |
| Green | Discretionary |

Without a licence, **don't copy the standard**. Write your own regime, or license it. The SFG20 guide in this series covers adoption, contracts and update governance.

---

## Library checklist

- [ ] Reference lists (disciplines, categories, skills) agreed before loading.
- [ ] One clear "use for" value per set. Planned and reactive kept apart.
- [ ] Sets at asset type + frequency grain. Stable codes, never reused.
- [ ] Key checks structured, with ranges. Branching for failures.
- [ ] Compulsory steps limited to safety, statutory evidence and key values.
- [ ] Statutory certificates set as compulsory documents.
- [ ] Estimates from median actuals, reviewed annually, per unit where multiplied.
- [ ] Skills, permits and regulations linked. Regulation list owned.
- [ ] Contract assignment on the release checklist. "Active sets with no contract" report run before Go-Live.
- [ ] Master instruction ticked, version maintained, change log kept.
- [ ] Monthly reports: sets with no compulsory steps, and compulsory answers that never vary.

---

## Worked example: redesigning one inherited set

**Before (synthetic, inherited):**

| Field | Value |
|---|---|
| Code | `AHU1` |
| Description | "AHU service as per spec" |
| Use for | PPM, call logging, scheduled task (all ticked) |
| Staff / time | 2 / 2.0 h (from tender) |
| Instruction text | 600 words copied from a manufacturer manual |
| Steps | 1 step: "Service completed?" (yes/no) |
| Compulsory | None |
| Version | Blank |

**After (governed):**

| Field | Value |
|---|---|
| Code | `MECH-AHU-03M` |
| Description | "Air handling unit, quarterly service" |
| Use for | PPM only |
| Staff / time | 1 / 1.4 h (median of last year's actuals) |
| Instruction text | 80 words: safety notes, isolation, access |
| Steps | Filter differential pressure (Pa, range); belt condition (pass/fail, with two failure children); fan motor current (A, range); drain tray clear (yes/no); photo of filter label |
| Compulsory | Isolation confirmed; filter pressure; motor current |
| Version | 3, with date. Change log entry with reason and approver |

The redesign took about an hour. Applied across 420 PPMs, it removed the phantom hours and turned a yes/no tick into three measured values per visit.

## Questions we hear

**"How long should a step list be?"** As short as the evidence allows. A quarterly service with fifteen to twenty steps is common. Beyond thirty, engineers start skimming, and data quality falls.

**"Should photos be compulsory?"** Only where a photo is the evidence, such as a certificate label, a meter reading or a defect. A compulsory photo of "the asset" proves the engineer had a phone.

**"Who should own the library?"** One named library owner, usually in the engineering or compliance team, with authority to approve changes and a deputy. Each discipline lead reviews their sets annually.

**"We have three copies of the same set for three sites. How do we merge them?"** Compare the step lists side by side, agree the superset with the discipline lead, create one new set with a new code, move the PPMs between cycles, and make the old sets inactive. Never edit one copy into the merged version, because its history would then describe work it never covered.

## Monthly library reports

| Report | Why |
|---|---|
| Planned sets with no compulsory steps | Tasks closing with nothing recorded |
| Compulsory numeric answers that never vary | Habit, not measurement |
| Sets where the estimate is more than 25% from median actuals | Resource plan accuracy |
| Active sets with no contract | Mobilisation failures |
| Sets edited without a version change | Governance gaps |
| Shared sets without master instruction ticked | Uncontrolled edits |

---

## Mistakes we see

| Mistake | Consequence | Prevention |
|---|---|---|
| Estimates copied from the tender | Phantom hours in every plan | Median actuals, reviewed annually |
| "Use for" ticked for everything | Call handlers scroll technical sets. Planned work picks up reactive priorities | One purpose per set |
| Every step compulsory | Default answers, fake data | Compulsory for safety, statutory, key values |
| Editing a set mid-cycle | Half a round on old steps | Change between cycles |
| Copying SFG20 text without a licence | Licence breach | Write your own, or license it |
| Sets not assigned to the contract | Nothing selectable on day one | Release checklist plus report |

---

## Copy-ready kit

**Download idea: "Instruction set library register".** One row per set:
Code (discipline-assettype-frequency-variant) | Description | Use for (planned or reactive) | Master instruction (yes or no) | Version | Version date | Compulsory steps (count) | Estimate (staff × hours) | Median actual (hours) | Variance % | Contract assigned (yes or no) | PPMs using it | Source (own, manufacturer, SFG20) | Owner.

**Estimate check (on your own extract of completed tasks):**

```sql
-- sets whose recorded actuals are more than 25% away from the estimate (any database)
SELECT s.set_code, s.est_staff * s.est_hours AS est_person_hours,
       AVG(t.actual_person_hours)           AS avg_actual_person_hours,
       COUNT(*)                             AS tasks
FROM set_extract s
JOIN task_extract t ON t.set_code = s.set_code
GROUP BY s.set_code, s.est_staff, s.est_hours
HAVING ABS(s.est_staff * s.est_hours - AVG(t.actual_person_hours))
       > 0.25 * s.est_staff * s.est_hours;
```

Section 4 recommends the *median*; the average is used here because every database computes it the same way. Use the median where you can, because one forgotten timer on a tablet skews an average. In ORACLE and DB2 11.1 and later, replace `AVG(...)` with `PERCENTILE_CONT(0.5) WITHIN GROUP (ORDER BY t.actual_person_hours)`. In SQL SERVER, `PERCENTILE_CONT` also needs an `OVER (PARTITION BY ...)` clause, so work out the median per set in an inner query first, then compare.

**Read next:** *Planned Preventive Maintenance in MRI Evolution: Calendar, Shiftable and the Late Legal Test*

---

## Diagrams for the illustrator

1. **Hero: the fan-out.** One instruction set at the root, 420 PPM leaves. A field flips from 1 to 2 and a red ripple runs to every leaf, while an hours counter climbs to 2,520.
2. **Ticked against measured.** "Checked?" with a tick, next to a temperature of 7.1 inside a green 6 to 8 band.
3. **Branching step.** Belt condition. Fail opens two child steps.
4. **Compulsory share.** Two bars per library: 15% → 3%, 90% → 41%.
5. **Three gates.** A set token stops at "assigned to contract", then passes "active" and "use for".
6. **Grain matrix.** Four rows. Only "asset type + frequency" gets three ticks.
7. **Criticality bands.** Red, pink, amber and green mapped to a report field.

---

## Sources (public pages, checked 22 December 2026)

- SFG20: FAQs (criticality ratings, API, licensing). https://www.sfg20.co.uk/learn/faqs
- MRI Software: FSI becomes MRI Software (15 June 2022). https://www.mrisoftware.com/uk/?p=55307
- UK Digital Marketplace, G-Cloud listing: MRI Evolution. https://www.applytosupply.digitalmarketplace.service.gov.uk/g-cloud/services/718272186792788
- Apple App Store: MRI Evo GO (MRI Evolution mobile app, formerly FSI GO). https://apps.apple.com/gb/app/mri-evo-go/id619735661

---

*General information only. All examples, figures and names are synthetic. SCAITECHS LTD is not affiliated with MRI Software or SFG20. Check field behaviour on your own release with your vendor, and test library changes on a device before releasing them. SCAITECHS LTD accepts no responsibility for errors in calculations, information or advice, or for decisions based on this content.*
