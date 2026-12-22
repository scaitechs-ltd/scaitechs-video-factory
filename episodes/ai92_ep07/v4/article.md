# 6,500 PMs and Nobody Knows Why 2,000 Exist: PM Rationalisation on the Way to Maximo Application Suite 9.2

*By Flavio Negri, SCAITECHS LTD*

PM programmes are rarely designed. They pile up. A job plan written for one site is copied to the next. A PM is added after a failure and never reviewed. Plant is replaced and its PM carries on against the new unit. Nobody retires anything, because retiring feels riskier than doing too much. After ten years the programme records the estate's history more faithfully than its plant.

The move to Maximo Application Suite 9.2 is the best chance you'll get to fix that, because Reliability Strategies 9.2 can put strategies on locations and create job plans and PMs from mitigation activities. This guide is the programme around those features. It covers how to measure the pile, the compliance line you draw first, keep/replace/retire decisions PM by PM, why you migrate first and change later, the job plan standard, a same-day switch-over runbook with SQL, wave planning, and what surprised the team in the pilot. It follows a synthetic multi-site healthcare estate, Demo Estates. For the product mechanics of Reliability Strategies (library, RPN, duty and standby), see our companion guide.

## The estate and the symptoms

Demo Estates (synthetic): 18 sites, about 30,000 assets, **6,500 active PMs** and about **1,900 job plans**, all on Maximo 7.6, with a fixed date for the move to 9.2. Symptoms:

- engineers think the programme is too heavy in places and too thin in others;
- audits find different job plans for the same plant at different sites;
- planned hours don't match booked hours;
- nobody can quickly say which PMs are statutory.

**Hard constraint:** no statutory date may be missed while anything changes.

## Measure the pile

Three read-only measures turn the feeling into numbers. Run them on a reporting replica and store the results with the date.

### 1. Distinct job plans per class

```sql
SELECT c.classificationid, COUNT(DISTINCT p.jpnum) AS job_plans, COUNT(*) AS active_pms
FROM   pm p
JOIN   asset a ON a.assetnum = p.assetnum AND a.siteid = p.siteid
JOIN   classstructure c ON c.classstructureid = a.classstructureid
WHERE  p.status = 'ACTIVE'
GROUP BY c.classificationid
ORDER BY job_plans DESC;
-- Location PMs: repeat joining LOCATIONS on p.location.
```

Demo Estates: **41 distinct job plans for air handling units**, a sure sign of copies made site by site.

### 2. PMs that generated no work in two years

```sql
SELECT p.siteid, COUNT(*) AS silent_pms
FROM   pm p
WHERE  p.status = 'ACTIVE'
AND NOT EXISTS (SELECT 1 FROM workorder w
                WHERE w.pmnum = p.pmnum AND w.siteid = p.siteid
                AND   w.reportdate >= CURRENT TIMESTAMP - 2 YEARS)   -- DB2
GROUP BY p.siteid;
-- ORACLE: ADD_MONTHS(SYSDATE, -24); SQL SERVER: DATEADD(year, -2, GETDATE())
```

Demo Estates: **13%** of active PMs. Some have intervals longer than two years, and some belong to plant that no longer exists. Check both before judging.

### 3. Planned hours a year vs booked hours

```sql
-- Planned labour hours per year by class (DB2, illustrative)
SELECT c.classificationid,
       SUM(jl.laborhrs * jl.quantity *
           CASE p.frequnit WHEN 'DAYS'   THEN 365.0 / p.frequency
                           WHEN 'WEEKS'  THEN  52.0 / p.frequency
                           WHEN 'MONTHS' THEN  12.0 / p.frequency
                           WHEN 'YEARS'  THEN   1.0 / p.frequency END) AS planned_hrs_year
FROM   pm p
JOIN   jobplan jp ON jp.jpnum = p.jpnum AND jp.siteid = p.siteid AND jp.status = 'ACTIVE'
JOIN   joblabor jl ON jl.jpnum = jp.jpnum AND jl.siteid = jp.siteid
                  AND jl.pluscjprevnum = jp.pluscrevnum   -- one revision only; confirm these columns
JOIN   asset a ON a.assetnum = p.assetnum AND a.siteid = p.siteid
JOIN   classstructure c ON c.classstructureid = a.classstructureid
WHERE  p.status = 'ACTIVE' AND p.frequency > 0
GROUP BY c.classificationid;
```

Compare with actual labour booked on PM work orders (`LABTRANS` joined to `WORKORDER` where `PMNUM` is not null) over the same year. Demo Estates ran at **1.6 planned hours per booked hour**. Two cautions: job plans may be organisation-level (`SITEID` null), so adjust the join; and meter-based PMs need their own calculation from average usage.

## Draw the compliance line first

Before a single PM is classified, decide which PMs are statutory or mandatory under your compliance framework.

**Base Maximo has no standard statutory flag.** Every organisation uses its own rule: a work type, a specification attribute, a naming convention. Find the rule actually in use, then test it.

Demo Estates uses a work type. With the compliance lead, it drew a random sample of 200 PMs and checked each by hand: **27 had the wrong work type** (13.5%). A rule that wrong on a sample would be that wrong across the estate. The 27 were corrected through the PM application, with a reason recorded, before going further.

**The rule for this programme:**

1. A statutory PM is **kept**, or
2. **replaced** only by a PM that meets the same requirement, with the compliance lead's written sign-off;
3. it is **never retired** in this programme. A statutory PM that looks wasteful goes on a separate list for the compliance lead, with evidence, outside the upgrade timetable.

Which requirements apply, and how often, is a question for your compliance lead, not for a strategy library.

## Keep, replace or retire

Every PM in the pilot classes gets one decision and a reason.

| PM | Decision | Reason |
|---|---|---|
| Monthly air handling unit inspection | Replace | Strategy condition-monitoring activities cover it |
| Quarterly filter change | Replace | Interval set by the strategy and filter pressure-drop readings |
| Fire damper drop test | **Keep** | Compliance requirement, outside strategy scope |
| Weekly belt check on a unit now fitted with a direct-drive fan | Retire | There is no belt |
| Calorifier temperature checks | **Keep** | Compliance requirement |
| Monthly pump visual inspection, standby pump | Replace | Strategy gives standby its own, longer interval |

**Pilot classes (synthetic):** air handling units, domestic hot-water calorifiers, heating (LTHW) pumps.

| Step | PMs |
|---|---|
| Pilot PMs reviewed | 3,120 |
| Keep (35%) | 1,090 |
| Replace (50%): 1,560 old PMs become about 690 strategy-driven PMs | 690 |
| Retire (15%) | −470 |
| **End state** | **about 1,780** |

One strategy-driven PM often replaces several old ones, because a mitigation activity groups actions that were scattered across separate PMs. Workshops ran at about forty PMs an hour once the team found its rhythm.

**Who decides:** the reliability engineer is responsible; the planner and site engineer are consulted; the compliance lead is accountable for anything statutory. Write this down before the first workshop.

### Asset or location, class by class

- **Air handling units** and **calorifiers** sit in fixed plant-room positions and are replaced like for like: **location strategies**.
- **Heating pumps** come from a spares pool and move between plant rooms: **asset strategies**.

One estate, both answers. Decide per class, never once for the whole organisation.

## Migrate first, change later

| Option | Risk at Go-Live | Waste carried | Fits the time |
|---|---|---|---|
| Move everything unchanged; review later | Low | All of it; decisions get harder after Go-Live | Yes |
| Review every PM against strategies before the upgrade | High | None | No |
| **Migrate unchanged, decide now, replace in waves after Go-Live** | **Low** | **Temporary** | **Yes** |

**Decide before you migrate; change after you migrate.** Nothing stops on the first Monday.

### The programme register

Keep decisions in a register (a controlled spreadsheet or a simple table outside Maximo), **not in a new custom field**. A custom field must migrate, survive upgrades and be cleaned up afterwards. A register retires with the programme.

| Column | Example |
|---|---|
| PM, site | PM12345, SITEA |
| Role in the switch-over | OLD, NEW or KEEP |
| Decision, reason | Replace: covered by AHU strategy activity "Quarterly condition check" |
| Owner | Reliability engineer |
| Wave | 1 |
| Compliance sign-off (if statutory) | Name, date |
| Reviewer of generated job plan | Name, date |
| Done | Date |

## The job plan standard, before anything is generated

Generating job plans quickly only helps if they all look the same. Agree and sign the standard first.

1. **One naming convention.**
2. **One task structure**: permit and isolation → work → test → reinstatement.
3. **Crafts and durations from real timesheets**, not old job plans.
4. **Safety, permits and access windows by plant type and area.** A ventilation shutdown in an operating theatre isn't scheduled like one in an office.
5. **Every reading task names its meter**, so readings feed condition analysis instead of vanishing into work logs.

The estates lead and compliance lead sign it before the first generation. Changing it later means regenerating everything already built.

## The same-day switch-over

Wave one: air handling units at two sites.

| When | Step |
|---|---|
| T−10 working days | Align the first due dates of new PMs with the next due dates of the old ones |
| T−5 | Compliance lead confirms the wave in writing |
| Day 0 | Deactivate old, activate new, **in one session** |
| Day 0 | Run the duplicate check (below); the result must be zero |
| T+7 | First generated work orders checked on site |
| T+90 | First quarterly review: coverage, corrective trends, planned vs booked hours |

```sql
-- Day 0: any old PM still active, or any new PM not active
-- First load the register into a work table: wave_register (pmnum, siteid, wave, pm_role)
-- pm_role: 'OLD' = replaced or retired, 'NEW' = generated, 'KEEP' = unchanged
SELECT r.pmnum, r.siteid, r.pm_role, p.status
FROM   wave_register r
LEFT JOIN pm p ON p.pmnum = r.pmnum AND p.siteid = r.siteid
WHERE  r.wave = 1
AND  ((r.pm_role = 'OLD' AND p.status = 'ACTIVE')
   OR (r.pm_role = 'NEW' AND (p.status IS NULL OR p.status <> 'ACTIVE')));
-- Expected result: no rows
```

Refresh the replica after the switch-over, and confirm the work table holds every PM in the wave first: an empty table also returns no rows.

**Why not a week of overlap?** Overlap means two sets of work orders for the same plant, technicians picking one, and a compliance report that can't tell which counts. A gap is worse. Same day, one session, check query afterwards.

## Waves two and three

Demo Estates has **two engineering days a month** for this programme, so waves are sized to fit:

1. **Wave 1**: air handling units, two sites.
2. **Wave 2**: air handling units, remaining sites, same strategy and standard.
3. **Wave 3**: calorifiers and pumps.
4. **Then**: next classes by risk, not by ease.

No wave starts until the previous one has passed its 90-day review. The number to watch is **planned hours divided by booked hours** (1.6 at the start). If a wave pushes it below 1, the new job plans are too optimistic, and the standard needs correcting before the next wave copies the mistake.

## Three surprises from the pilot

1. **Whose plant is it?** At a leased building, Demo Estates still held PMs for rooftop plant its landlord maintains. Confirm who maintains what before applying any strategy.
2. **Access windows.** Generated job plans assumed a two-hour ventilation shutdown that clinical teams couldn't give. Access constraints belong in the standard, not in a planner's head.
3. **Missing permit steps.** The first job plans generated in test had no permit and isolation steps. A mitigation activity knows the failure mode; it doesn't know your safety system. Every generated job plan gets a human review against the standard before activation, and the reviewer's name goes in the register.

## Results (illustrative)

| Measure | Before | After wave three (pilot classes) |
|---|---|---|
| AHU job plans | 41 | 8 |
| Active PMs, pilot classes | 3,120 | about 1,780 |
| Pilot locations with a strategy | 0% | 84% |
| Statutory PMs missed | — | 0 |

## What the assistant sees afterwards

Ask the Maximo Assistant what's due at a site next week. Before the programme, the honest answer included three overlapping PMs for one air handler and belt checks on fans with no belt. After wave one it returns a short list a technician recognises as real work. The assistant didn't get smarter; the records got truer. Every AI feature in the 9.2 story (the assistant, Condition Insight, Reliability Strategies) reads the same PM programme. Fix it once, and all of them improve.

## Common objections

**"Retiring PMs is risky."** Retiring statutory PMs is out of scope by rule. Everything else that is retired has a written reason, a named owner and a review at 90 days. That makes it less risky than carrying PMs nobody can explain, because those consume hours that could go to work that matters.

**"Why not do it all after Go-Live?"** You can migrate unchanged, and you should. But deciding after Go-Live means deciding while users are learning a new system and the project team has disbanded. Decide now, change later.

**"Our planners will resist one standard job plan structure."** Show them the 41 air handling unit job plans side by side. Most resistance disappears when people see the variation they've been maintaining.

**"Can the AI generate the job plans for us?"** Reliability Strategies 9.2 can create job plans and PMs from mitigation activities, and that saves real time. It doesn't know your permit system, access windows or contractor arrangements. The standard and the human review make generated job plans safe to activate.

**"What if compliance disagrees with a replacement?"** Then it stays as it is. The compliance lead is accountable for statutory PMs, and the programme moves at their pace for those PMs.

## Checklist

- [ ] Profile stored with the date: job plans per class, silent PMs, planned vs booked hours
- [ ] Statutory rule found and tested on a 200-PM sample with the compliance lead
- [ ] Compliance rule written: keep or equivalent replace with sign-off; never retire
- [ ] RACI agreed before the first workshop
- [ ] Asset or location decided per class
- [ ] Programme register set up (not a custom field)
- [ ] Job plan standard signed
- [ ] Switch-over runbook and duplicate check rehearsed in test
- [ ] Wave plan sized to real engineering capacity; 90-day review gate

## Template to download

**PM programme register (spreadsheet).** The register described in this guide, ready to fill: PM, site, asset or location, class, statutory (yes/no and the rule used), decision (keep, replace, retire), reason, replacing PM, owner, wave, compliance sign-off, date done. Add a summary tab that recalculates the waterfall (PMs in, kept, replaced, retired, PMs out) and the planned-to-booked hours ratio per wave, plus a one-page switch-over runbook with the duplicate-check result recorded as a number.

## Diagrams for the illustrator

1. **Hero: PM waterfall.** 3,120 → keep 1,090 → replace (1,560 collapsing to 690) → retire −470 → about 1,780.
2. **Compliance gate.** A red gate with two open doors (keep; equivalent replace with signature) and one bricked-up door (retire).
3. **Switch-over calendar strip.** T−10, T−5, Day 0 (two pins), T+7, T+90.
4. **Wave path.** Four waves with a gate labelled "90-day review passed" between each.
5. **Accumulation lanes.** Four lanes (copy, add after failure, plant replaced, never retired) feeding one growing pile.

## Sources

- IBM Support, Reliability Strategies component GA release 9.2 (25 Jun 2026): https://www.ibm.com/support/pages/node/7277894
- M. Chihaoui, "Maximo Reliability Strategies end to end", IBM Community (Nov 2026; practitioner lab: PMs created as Draft, docs vs behaviour on generation): https://community.ibm.com/community/user/blogs/mohamed-chihaoui/2026/11/04/maximo-reliability-strategies-end-to-end
- IBM, "Introducing Maximo Application Suite 9.2" (25 Jun 2026): https://www.ibm.com/new/announcements/introducing-maximo-application-suite-9-2
- IBM Support, dual support for EAM 7.6.1.x ending 30 Apr 2027 (node 7274656): https://www.ibm.com/support/pages/node/7274656

Checked 22 December 2026.

---

*General information only, not professional advice. Demo Estates and every figure are synthetic and refer to no real organisation. Which maintenance requirements are statutory, and at what frequency, is a matter for your own compliance lead. SQL is illustrative: confirm for your schema and run read-only on a replica. SCAITECHS LTD accepts no responsibility for errors in calculations, information or advice, or for decisions based on this content.*
