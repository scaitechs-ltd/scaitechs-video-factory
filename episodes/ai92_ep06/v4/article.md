# 119 Failure Modes for One Pump: Reliability Strategies in Maximo Application Suite 9.2, End to End

*By Flavio Negri, SCAITECHS LTD*

IBM's reliability library gives a single water pump configuration 119 failure modes and 10 mitigation activities. A finished, defensible strategy for that pump kept four failure modes. The work in Reliability Strategies is choosing those four, scoring them honestly, and turning them into job plans and PMs that suit how each unit actually runs. Maximo Application Suite 9.2 made the last step much shorter: job plans, PMs and master PMs can now come straight from mitigation activities, and strategies can sit on locations.

This guide takes one pump through Reliability Strategies 9.2 from library to draft PMs, using figures from a public practitioner lab run on Manage 9.2 with the Reliability Strategies 9.2 add-on. It covers the vocabulary, what 9.2 added, a worked cut from 119 to 4 with RPN arithmetic, the duty and standby trap, the asset-or-location decision, the traps the lab found, and a checklist. The programme-level question (what to do with thousands of existing PMs) is the subject of our companion guide on PM rationalisation.

## The library and its vocabulary

Reliability Strategies starts from an IBM library of asset types. Each has failure modes, mitigation activities and boundaries across operating contexts. In the lab, the failure-mode picker showed more than 10,000 rows. The pump configuration alone carried 119 failure modes and 10 mitigation activities.

| Term | Meaning | Example |
|---|---|---|
| Failure mode | Component + mechanism + influence | Bearing / wear / lack of lubrication |
| Action | A task with a time- or meter-based frequency | Oil sample, every 6 months |
| Mitigation activity | Actions scheduled together | Two-yearly oil change |
| Job plan, PM | Created from the mitigation activity | Job plan + PM per pump |
| Boundary | What the asset type includes | Pump incl. coupling, excl. motor |

**The library lives in IBM's cloud.** The lab notes that library content comes from a cloud service, so even customer-managed Maximo on your own servers needs network access to it. On locked-down networks, raise the firewall request first. It can take longer than the pilot.

**Licensing.** The lab lists the Reliability Strategies add-on at zero AppPoints. Library content entitlement is a separate question; confirm both with IBM or your business partner.

**Security.** Four security groups: `RELIABILITYSTRATEGIES`, `STRATEGYBUILDER`, `STRATEGYIMPLEMENTER` and `STRATEGYVIEWER`. Builders create strategies and implementers apply them without editing. Normal site security still applies. If a central reliability team will build strategies for every site, check now that it can see every site.

## What 9.2 added

IBM released Reliability Strategies 9.2 on 25 June 2026, alongside the suite. IBM's "New in Maximo 9.2" brochure for Reliability Strategies lists:

1. **Strategies on locations**, with implementation tracked against them.
2. **Job plans, PMs and master PMs** created, managed and linked directly from mitigation activities.
3. An **implementation dashboard** showing coverage and gaps.
4. **AI recommendations** for boundaries and failure lists, through the Maximo AI Service `fmea` template. IBM's AI Service documentation now points that template to **gpt-oss-120b** (previously Granite 3.2 8B Instruct).

Treat AI suggestions as a junior engineer's first draft: fast and useful, and always reviewed.

**Decide what "coverage" means before the dashboard goes live**: every critical location with a complete strategy, or every class with at least one? Your reliability lead will open that dashboard every Monday.

### The caveat: documentation and behaviour disagree

| | IBM documentation (as reported by the lab write-up; not independently confirmed by us) | The lab |
|---|---|---|
| Job plans and PMs from a mitigation activity | Starts in **Manage 9.3**, in a **completed** strategy | Worked on **Manage 9.2**, in a **draft** strategy |
| Final strategy status | Active | Complete (on screen) |

Run one pump end to end in your own test environment before any programme plan depends on that button. If it works, you've lost a day. If it doesn't, you've saved a programme.

## Profile one class first

Before opening the library, profile the pilot class with read-only queries on a replica. Store the results with the date: in a year, they're the only proof the strategy changed anything.

```sql
-- 1. Active PMs on the pilot class: on an asset, a location, or a route
SELECT CASE WHEN p.route IS NOT NULL THEN 'ROUTE'
            WHEN p.assetnum IS NOT NULL THEN 'ASSET'
            ELSE 'LOCATION' END AS pm_on,
       COUNT(*) AS active_pms
FROM   pm p
LEFT JOIN asset a     ON a.assetnum = p.assetnum AND a.siteid = p.siteid
LEFT JOIN locations l ON l.location = p.location AND l.siteid = p.siteid
WHERE  p.status = 'ACTIVE'
AND   (COALESCE(a.classstructureid, l.classstructureid) IN
         (SELECT classstructureid FROM classancestor
          WHERE ancestorclassid = 'PUMP')                       -- pilot class
   OR  EXISTS (SELECT 1 FROM route_stop rs
               JOIN asset ra ON ra.assetnum = rs.assetnum AND ra.siteid = rs.siteid
               WHERE rs.route = p.route AND rs.siteid = p.siteid
               AND   ra.classstructureid IN
                       (SELECT classstructureid FROM classancestor
                        WHERE ancestorclassid = 'PUMP')))
GROUP BY CASE WHEN p.route IS NOT NULL THEN 'ROUTE'
              WHEN p.assetnum IS NOT NULL THEN 'ASSET'
              ELSE 'LOCATION' END;
-- Route stops that name only a location: join LOCATIONS inside the EXISTS as well.

-- 2. Distinct job plans used by the class (asset PMs; for location and route PMs, reuse the filter from query 1)
SELECT COUNT(DISTINCT p.jpnum) AS job_plans
FROM   pm p JOIN asset a ON a.assetnum = p.assetnum AND a.siteid = p.siteid
WHERE  p.status = 'ACTIVE'
AND    a.classstructureid IN (SELECT classstructureid FROM classancestor WHERE ancestorclassid = 'PUMP');

-- 3. Active PMs that generated no work order in 2 years (DB2; whole estate: add the class filter from query 1)
SELECT p.siteid, p.pmnum, p.description
FROM   pm p
WHERE  p.status = 'ACTIVE'
AND NOT EXISTS (SELECT 1 FROM workorder w
                WHERE w.pmnum = p.pmnum AND w.siteid = p.siteid
                AND   w.reportdate >= CURRENT TIMESTAMP - 2 YEARS);
-- ORACLE: ADD_MONTHS(SYSDATE, -24); SQL SERVER: DATEADD(year, -2, GETDATE())
```

The fourth count is the share of closed corrective work on the class with a failure class, problem, cause and remedy (see our guide to pump data readiness for the query). Without failure codes you can't test an occurrence score against what actually happened.

More than five distinct job plans for one plant type usually means copies made site by site.

## From 119 to 4: the worked cut

### The arithmetic

Each failure mode is scored 1–10 for **severity (S)**, **occurrence (O)** and **detectability (D)**:

**RPN = S × O × D**, so it runs from 1 to 1,000.

The lab used three bands:

| Band | RPN |
|---|---|
| Low | 1–99 |
| Medium | 100–199 |
| High | 200–1,000 |

Set up RPN categories before scoring. Without them, nothing is coloured.

### The cut

1. **Remove modes that don't apply** to your duty, environment or design, each with a one-line reason. Most of the 119 go here.
2. **Score the rest** with a technician who knows the plant, a reliability engineer, and the budget owner in one room, about half a day per class.
3. **Look at every severity of 9 or 10 on its own**, whatever its RPN. A rare catastrophic failure can sit in the low band.
4. **Assign mitigation activities** and forecast the final RPN.

The lab kept four failure modes:

| Failure mode | Initial RPN | Mitigation activity (our mapping, illustrative) | Final RPN |
|---|---|---|---|
| Oil degradation | 336 | Two-yearly oil change | 84 |
| Bearings | 168 | Monthly condition monitoring | 84 |
| Mechanical seal | 162 | Seal modification | 54 |
| Impeller | 75 | Annual performance test | 45 |

**The final RPN is your forecast.** Maximo multiplies the scores; it doesn't check them against history or derive the final figure from the actions. That's the engineer's job, and it is why failure codes on closed work matter. If two years of repairs say "replaced seal" with no failure code, your occurrence score for seal failure is a guess.

The lab's job plans and PMs were created as **Draft** from a master PM. Activation is a decision, not a side effect.

### Your own studies, and the duplicate trap

Where your engineers already have failure mode studies (usually spreadsheets), build custom strategies from them. The natural route is to duplicate the closest library strategy and adjust it. **Duplicating copies all 119 failure modes.** You then remove 115 of them, each with a reason. That is still the right route when there's no exact match, such as a reversible tunnel fan the library doesn't model. Plan the time and keep the reasons. An auditor will ask why a mode was removed, and "it was the default" is not an answer.

Map spreadsheet columns before you start:

| Spreadsheet column | Reliability Strategies field |
|---|---|
| Component | Failure mode component |
| Failure mechanism | Mechanism |
| Cause | Influence |
| Task and interval | Action and frequency |
| Grouped tasks | Mitigation activity |

## Duty and standby: the master PM trap

In the lab's station, duty pumps run about 20 hours a day and the standby about 2. One master PM gives every pump the same interval:

| Pump | Run hours/day | Master PM interval | Effect |
|---|---|---|---|
| Duty A | 20 | Monthly | Right |
| Duty B | 20 | Monthly | Right |
| Standby | 2 | Monthly | ~10× too often by running hours |

The library itself suggests one to two years for the standby duty. Give standby units their own PM or strategy, and keep duty and standby roles visible in the location hierarchy so the next engineer can see why. The arithmetic is simple: a dozen standby pumps on a monthly PM means about 144 visits a year, where a one-to-two-year interval needs 6 to 12. Across a few hundred stations, that is a large number of wasted visits.

**Meter-based PMs** on run hours would solve it automatically, but only if the run-hour meter is read reliably. A meter-based PM on a silent meter never fires. Check the meter (staleness and gaps) before trusting the trigger.

## Asset or location?

9.2 lets you put a strategy on a location. For each class, decide where it belongs.

| Example | Risk lives in | Strategy on |
|---|---|---|
| Air handling unit in a plant room, replaced like for like | The function at that position | **Location** |
| Circuit breaker rotated through a repair shop | The unit | **Asset** |
| Transformer bay that never moves | The position | **Location** |
| Pump from a rotating spares pool | The unit | **Asset** |

Rule of thumb: **put the strategy where the work order would be raised if the equipment failed tomorrow.**

Five questions per class:

1. What carries the risk: the function or the unit?
2. How are units replaced?
3. Where do you read history?
4. Where are PMs planned today?
5. Who owns the decision?

If the answers vary by site, fix the hierarchy first. A location strategy on a messy hierarchy spreads the mess faster. Check that each air handler sits under its plant room and each plant room under its building before the first strategy is applied.

## Traps the lab found

| Trap | Fix |
|---|---|
| Library failure modes arrive with the influence named "Copy of Normal wear" | Rename at once, or every report shows "Copy of…" |
| No RPN categories set up | No colours. Set bands first |
| "Apply mitigation activity" greyed out | Link a job plan first |
| `BMXAA5609I` | Item is Pending or Obsolete at organisation level |
| `BMXAA1477E` | Maximo AI Service endpoint unreachable |
| Job plans and PMs created as Draft | Activate deliberately, on the same day the old PMs are retired |
| Wear-out pattern shows "Random" for all four modes, although the library gave a five-year life for oil | Check patterns by hand |
| Protection "High" on the strategy tab | A label only: it doesn't confirm the interval, that actions are in place, or that work was done |

Evidence of protection is a completed work order with a reading in range, not a badge.

## Step by step: one pump from library to draft PMs

1. **Confirm access**: network route to the library; security groups granted (builder for the reliability engineer, implementer for planners).
2. **Set RPN categories** (for example 1–99, 100–199, 200–1,000) so scores are coloured.
3. **Select the library asset type** closest to your pump and operating context. Review the AI-suggested boundary and failure list as a draft.
4. **Duplicate** to a custom strategy if you need changes. Expect all library failure modes to come with it.
5. **Remove non-applicable modes** with a one-line reason each. Rename any "Copy of…" influences.
6. **Score** severity, occurrence and detectability in the workshop; review every severity 9–10 individually.
7. **Assign mitigation activities**; forecast the final RPN.
8. **Link job plans** to activities (the "apply" action stays greyed out until you do).
9. **Apply the strategy** to the assets or locations decided for the class.
10. **Generate job plans and PMs** from mitigation activities (test this in your build first). Expect Draft status.
11. **Review generated job plans** against your job plan standard (permits, isolation, access).
12. **Activate new PMs and retire old ones the same day.**

## After the first strategy

- **Review coverage and corrective trends quarterly.** Change a strategy when history shows a failure it didn't predict.
- **Activate new PMs and retire the old ones the same day**, so the two never run side by side.
- **Keep the removal reasons** with the strategy.

## Checklist

- [ ] Network access to the IBM library confirmed (customer-managed)
- [ ] Add-on and library entitlement confirmed
- [ ] PM generation from mitigation activities tested end to end in your build
- [ ] Pilot class profiled; baseline stored with the date
- [ ] RPN categories set up before scoring
- [ ] Cut workshop booked: technician, reliability engineer, budget owner
- [ ] Severity 9–10 modes reviewed individually
- [ ] Duty and standby separated in PMs and hierarchy
- [ ] Asset or location decided per class; hierarchy fixed where needed
- [ ] Security groups and cross-site access designed
- [ ] "Coverage" defined for the implementation dashboard

## Template to download

**Failure-mode cut sheet (spreadsheet).** One row per library failure mode: component, mechanism, influence, applies (yes/no), reason if removed, severity, occurrence, detectability, RPN (calculated), band, a "severity 9 or 10" flag that overrides the band, mitigation activity, final RPN, and the evidence for the occurrence score (failure-coded work orders found). A second tab is the duty/standby interval check: run hours per day, PM interval, run hours between visits. Auditors ask "why was this mode removed?"; this sheet answers it.

## Diagrams for the illustrator

1. **Hero: exploded pump.** A blueprint pump explodes into 119 tiles, which fall into three RPN bands; four tiles (oil, bearings, seal, impeller) stay lit.
2. **Vocabulary assembly.** Component + mechanism + influence parts fly together into a failure-mode block; actions group into an activity; arrow to job plan and PM.
3. **RPN before/after bars** for the four modes.
4. **Master PM lanes.** One master PM splits into duty and standby lanes; the standby lane is crowded with visits, then thins to one to two years.
5. **Asset or location split.** A fixed plant-room position on the left; a breaker travelling through a workshop on the right.

## Sources

- IBM Support, Reliability Strategies component GA release 9.2 (25 Jun 2026): https://www.ibm.com/support/pages/node/7277894
- IBM, "New in Maximo 9.2" brochure, Reliability Strategies (locations, job plans and PMs from mitigation activities, implementation dashboard): https://www.ibm.com/downloads/documents/us-en/10a99803c82fdae0
- M. Chihaoui, "Maximo Reliability Strategies end to end", IBM Community (5 Nov 2026, updated 14 Dec 2026; practitioner lab): https://community.ibm.com/community/user/blogs/mohamed-chihaoui/2026/11/04/maximo-reliability-strategies-end-to-end
- IBM Docs, Maximo AI Service (fmea template, models): https://www.ibm.com/docs/SSRHPA_cd/appsuite/admin/c_ctr_ai_integrattion_manage.html
- IBM, "Introducing Maximo Application Suite 9.2" (25 Jun 2026): https://www.ibm.com/new/announcements/introducing-maximo-application-suite-9-2

Checked 22 December 2026.

---

*General information only, not professional advice. Lab figures come from a public practitioner write-up; the profiling SQL is illustrative and should be confirmed for your schema and run read-only on a replica. SCAITECHS LTD accepts no responsibility for errors in calculations, information or advice, or for decisions based on this content. Validate with IBM's documentation for your release and with your own engineers.*
