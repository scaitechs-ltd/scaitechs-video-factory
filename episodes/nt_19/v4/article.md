# BIRT, Cognos or the Operational Dashboard: Which Maximo Report Belongs Where

*By Flavio Negri, Director and Chief Architect, SCAITECHS LTD*

**Three** is the number of people who can create Cognos dashboards and content under the entitlement included with Maximo Application Suite, whatever the size of the organisation. An IBM Community licensing explainer (January 2024) states the limit, and practitioners in a November 2025 IBM Community thread report the same. Add Cloud Pak for Data hardware, no direct print from Manage, and no delivered Cognos reports in Manage as of 9.1, and "we'll just move everything to Cognos" looks a lot less simple.

A Maximo reporting plan has three candidates, not two: **BIRT** inside Manage, the **Operational Dashboard** that is the landing page in Maximo Application Suite, and **Cognos Analytics** beside the suite. This guide explains the job each one was built for, the most common BIRT performance mistake, how the Operational Dashboard absorbs reports that are really counts and trends, Cognos's strengths and its practitioner-reported costs, one requirement built three ways, what happens to security when a report leaves Maximo, and a four-way decision tree to run on your own report list.

---

## 1. Three tools, three jobs

| | BIRT | Operational Dashboard | Cognos Analytics |
|---|---|---|---|
| Where it lives | Inside Manage | Landing page in Maximo Application Suite | Beside the suite (Cloud Pak for Data or stand-alone) |
| Data | Live database, user's context | KPIs refreshed by KPI Manager / KPICronTask, work queues | Published model (packages from report object structures, or data modules) |
| Best at | Documents tied to a record or list | Single numbers and short trends checked daily | Governed analysis, drill-down, bursting, joining other systems |
| Security | Inherits the user's site restrictions (standard pattern) | Card visibility by security group | Designed separately |

**Is BIRT being phased out?** That's community language, not an IBM notice. We found no formal end-of-life date, and BIRT is present in Maximo Application Suite 9. Scheduling, output locations and libraries change in the move, so every report still needs testing.

---

## 2. BIRT inside Manage

### Context is the trick

A planner filters the work order list to 23 jobs and runs a report. Maximo passes the current query to the report as the `where` parameter, and the report's scripted data set adds it to its own SQL. The pack contains those 23 jobs, seen through the planner's own site access.

### The classic fault: a child query per row

BIRT reports usually run synchronously on the production database, inside the application server everyone uses, unless you run a separate report server.

| Design | 50 work orders | 5,000 work orders |
|---|---|---|
| Child data set queried per parent row | 51 queries | 5,001 queries |
| One child query for the whole list, joined in the layout | 2 queries | 2 queries |

Fix it by fetching all child rows for the current list in one query (same `where`, joined on the parent key) and grouping in the layout.

### What BIRT is best at

Work packs, permits, pick lists with bins and barcodes, purchase orders and labels: exact layout, printed from the record or list in front of you, with no second platform to license or host.

### How BIRT protects production, if you let it

Maximo limits how many BIRT reports can run at once through a system property (`mxe.report.birt.maxconcurrentrun` in most releases, with a small default, often 5). Check the value and the related queue settings in System Properties on your own release.

- **Large reports go to the queue.** Reports that take minutes should run in the background or on a schedule, not while the user waits. Report administration lets you set which reports may run immediately.
- **Don't just raise the cap.** When users complain about waiting, list the slowest reports first. Report runs are logged (the usage log behind Report Administration), so a query on average and maximum run time per report over the last 90 days finds them.
- **Fix the three slowest before anything else.** A query per row, an unindexed date filter, or a report that fetches every site and filters in the layout usually explains most of the load. Doubling the cap only lets more slow reports compete for the same database.

---

## 3. The Operational Dashboard

IBM describes it as a modernised landing page, similar to the Start Center. It's built from cards:

- **KPI cards:** KPI chart, KPI value, KPI comparison.
- **Other cards:** value, table, **work queues**, favourites, quick actions, external content.
- **Default KPIs:** overdue emergency work, overdue PM work, PM performance, health of assets for PM work. Each shows its trend since the last refresh and the distance from target.
- **Refresh:** manually in KPI Manager, or scheduled with **KPICronTask**.

**Why it matters for a reporting plan.** Many old reports are really counts and trends: overdue work orders by site, PMs closed on time this month. In a synthetic estate of 310 registered reports, **64** were exactly that. They became KPI cards with a target and trend arrow, on the page people open first, and none were rebuilt in another tool.

**Test this:** a work queue assigned to a person group isn't shown by default, even to its members. Members add it from the card gallery's Advanced tab, and people outside the group can't see it. Plan it, or a supervisor will think there's no work waiting.

---

## 4. Cognos beside the suite

Cognos Analytics reads a published model, using packages built from report object structures or newer data modules. IBM documents that from Maximo Manage 9.0 you can use your own licence of Cognos Analytics 12.

**Strengths:** governed and reusable definitions, scheduling and **bursting**, dashboards with drill-down, joining Maximo with finance or telemetry data, and running against a replica away from production.

### Practitioner-reported costs in Maximo Application Suite (IBM Community, November 2025)

| Point | Implication |
|---|---|
| Authoring needs an IBM Administrative Base User licence. **Three** are included, regardless of size | More authors need more licences |
| Cognos in the suite requires **Cloud Pak for Data** | Significant hardware. Not every cloud host supports it |
| Not embedded in Manage | No direct print. Launching in context is complex. Report administration is done in Cognos |
| As of 9.1, Manage delivers **no** Cognos reports | Everything is built by you |

These are practitioner statements. **Confirm each against your own entitlement with IBM, in writing.**

**Self-service** works on a governed model, and it takes weeks to build that model properly. It needs an owner who updates it with every Maximo upgrade. Without one, you get quick dashboards that disagree with each other.

---

## 5. One requirement, three builds

Synthetic request: **for each site and month, how many PMs fell due, and how many were finished on time, finished late, or are still open?**

| Build | Shape | Effort profile |
|---|---|---|
| BIRT | One grouped query with a bucket count, parameterised by site and dates. A printed page per site | First report cheap, tenth variant expensive |
| Operational Dashboard | Delivered **PM performance** KPI for the headline, refreshed by cron task | Near zero for the headline. No breakdown by contractor |
| Cognos | Model once with on-time, late and open flags, then a dashboard plus a scheduled burst by contractor | Front-loaded, then new views are cheap |

```sql
-- PM completion by site and month (illustrative; DB2 and SQL SERVER)
SELECT siteid,
       YEAR(targcompdate)  AS yr,
       MONTH(targcompdate) AS mon,
       SUM(CASE WHEN actfinish <= targcompdate THEN 1 ELSE 0 END) AS on_time,
       SUM(CASE WHEN actfinish >  targcompdate THEN 1 ELSE 0 END) AS late,
       SUM(CASE WHEN actfinish IS NULL         THEN 1 ELSE 0 END) AS still_open
FROM workorder
WHERE pmnum IS NOT NULL
  AND status <> 'CAN'          -- if your definition excludes cancelled work
  AND <where>                  -- BIRT replaces this with the user's list filter and site restrictions
GROUP BY siteid, YEAR(targcompdate), MONTH(targcompdate);

-- ORACLE: EXTRACT(YEAR FROM targcompdate), EXTRACT(MONTH FROM targcompdate)
```

Status values may be synonyms in your estate, so map them before you filter. BIRT SQL is database-specific unless you plan for it, which matters if the upgrade also changes the database.

**Definitions decide the answer.** Write down and sign:

- *Due* = target finish or scheduled finish?
- Are cancelled PMs excluded?
- Is there a grace window (for example 3 days)?
- Are child work orders counted?

When two tools disagree, the missing definition is usually the cause.

---

## 6. What travels in a burst

| Channel | Security model | Watch for |
|---|---|---|
| BIRT from a list | User's site restrictions (standard pattern) | A report can still select a field the screen hides |
| Operational Dashboard | Card visibility by security group | Person-group work queues |
| Cognos | Its own data security | Must be designed and tested |
| **Scheduled burst** | Whatever the burst definition says | Personal data travels much further in an attachment |

Keep a **burst register**: recipients, content, whether it contains personal data, owner and review date. Your data protection officer should be able to read it in five minutes.

---

## 7. The decision tree

An upgrade is the cheapest moment to sort reports, because each one has to be tested anyway. There is **no converter** from BIRT designs (`.rptdesign`) to Cognos, so anything that moves is a rebuild. First ask whether anyone still needs the report.

### Find what nobody runs

```sql
-- report runs in the last 12 months (DB2; confirm the usage table on your release)
SELECT r.reportname, r.appname,
       COUNT(u.reportname) AS runs, MAX(u.enddate) AS last_run
FROM report r
LEFT JOIN reportusagelog u
       ON u.reportname = r.reportname
      AND u.enddate > CURRENT TIMESTAMP - 12 MONTHS
GROUP BY r.reportname, r.appname
ORDER BY runs;
```

Send the zero-run list to business owners with a deadline, and make clear that silence means retirement. Archive, don't delete.

### Four questions per surviving report

1. **A document tied to a record or list?** → BIRT (or a paginated tool).
2. **A single number or short trend checked daily?** → Operational Dashboard card.
3. **Analysis across months, sites or systems?** → BI platform (Cognos or Power BI) on a replica or warehouse.
4. **A document burst to many recipients on a schedule?** → Cognos bursting or paginated subscriptions.

### Synthetic result (310 reports)

| Outcome | Reports |
|---|---|
| Retired (not run in 12 months) | 180 |
| BIRT, kept and tuned | 40 |
| Operational Dashboard cards | 64 |
| BI platform | 21 |
| Scheduled bursts | 5 |

Every survivor has a named owner. Upgrade test effort fell by more than half.

---

## Worked example: sorting one department's reports

A synthetic maintenance department owns 46 of the 310 reports. One afternoon with the department lead and the usage query:

| Report (synthetic) | Runs / 12 months | Trait | Decision | Reason |
|---|---|---|---|---|
| Daily work pack by crew | 4,210 | Record document, barcodes | **Keep in BIRT** | Context and print layout. Fix the per-row child query |
| Overdue PMs by site | 1,880 | Single count | **Dashboard KPI card** | Checked every morning. Default PM KPI covers it |
| Emergency work not accepted | 2,340 | Action list | **Work queue** | Users act on each row |
| Backlog trend, 18 months | 36 | Trend across months | **BI platform** | Needs history, not available in Manage |
| Contractor monthly pack | 60 | Burst to 12 contractors | **Burst** (Cognos or paginated) | Scheduled distribution with per-contractor security |
| PM labour by craft, 2019 version | 0 | — | **Retire** | Superseded by a newer report |
| 40 other reports | 0–3 each | — | **Retire** (archived) | No owner claimed them by the deadline |

Five decisions, one meeting, and the department's upgrade testing fell from 46 reports to 5 artefacts.

## Questions we hear

**"Can the Operational Dashboard replace our management pack?"** No. It's a landing page for daily checks and actions. Monthly packs with commentary, history and cross-site comparison belong on a BI platform or in a paginated report.

**"We already own Cognos from years ago. Is that licence valid in Maximo Application Suite?"** Ask IBM in writing. Entitlements changed with the suite, and the answer depends on your contract. IBM documents bring-your-own Cognos Analytics 12 from Manage 9.0, but the details are contractual.

**"Can we keep BIRT and add Power BI instead of Cognos?"** Many estates do exactly that. BIRT for record documents, the Operational Dashboard for daily KPIs, and Power BI on a warehouse for analysis. The Cognos-or-Power BI choice is covered in the companion guide.

**"What happens to report security when the database moves to DB2?"** Security follows the application, not the database. What breaks is database-specific SQL in report data sets, which is another reason to test every surviving report.

## A first 30 days

| Week | Action |
|---|---|
| 1 | Run the usage query and send the zero-run list to owners, with a deadline |
| 2 | Sort the survivors with the four questions. Name an owner for each |
| 3 | Configure dashboard cards for the "watch" reports. Fix per-row child queries in kept BIRT reports |
| 4 | Agree definitions for the BI candidates. Start the burst register |

---

## Mistakes we see

| Mistake | Consequence | Prevention |
|---|---|---|
| Migrating every registered report | Testing and rebuild effort spent on reports nobody runs | Usage query first, retire before migrating |
| BIRT dashboards with many charts on live data | Month-end slowdowns for everyone | Move trends to a BI platform on a replica |
| Rebuilding counts as reports | Extra artefacts to test and maintain | Operational Dashboard KPI cards |
| Assuming Cognos is "included" | Too few authors and unplanned hardware | Written confirmation from IBM |
| Definitions buried in SQL | "On time" means three things | Signed definition list |
| Bursts with personal data and no owner | Data travels further than intended | Burst register reviewed by the DPO |
| Database-specific SQL left untested after a database move | Silent wrong numbers | Test every surviving report on the target database |

---

## Copy-ready kit

**Usage query in the other two databases.** The query in section 7 is DB2. Only the date filter changes:

| Database | Twelve-month filter |
|---|---|
| DB2 | `u.enddate > CURRENT TIMESTAMP - 12 MONTHS` |
| ORACLE | `u.enddate > ADD_MONTHS(SYSDATE, -12)` |
| SQL SERVER | `u.enddate > DATEADD(month, -12, GETDATE())` |

The same table gives average run time per report (`AVG` of `enddate - startdate`, converted with the date arithmetic of your database), which is how you find the three slowest reports before anyone raises the concurrency cap. Runs started through REST may not be logged in every release, so check before you trust a zero.

**Download idea: "Report sorting sheet".** One row per registered report:
Report name | Application | Runs in 12 months | Last run | Business owner | Q1 document tied to a record or list? | Q2 single number or short trend? | Q3 analysis across months, sites or systems? | Q4 scheduled burst? | Destination (retire, BIRT, dashboard card, BI platform, burst) | Contains personal data | Test effort (S, M, L) | Decision date.

**Before the upgrade test cycle:**

- [ ] Zero-run list sent to owners, with a deadline. Unclaimed reports archived, not deleted.
- [ ] Every surviving report has a named owner and a destination.
- [ ] Count and trend reports checked against the delivered dashboard KPIs before anything is rebuilt.
- [ ] Cognos entitlement (authors, data scope, hardware) confirmed in writing.
- [ ] Every scheduled burst is in the burst register.
- [ ] Metric definitions signed before any build.

**Read next:** *Cognos or Power BI for Maximo and CAFM: The Five-Year Decision*

---

## Diagrams for the illustrator

1. **Hero: four-way decision tree.** A report card drops through four questions into four bins.
2. **Three doors.** Inside Manage, on the landing page, beside the suite. Labels appear as each is named.
3. **Query per row.** Bars for 51 / 5,001 / 2 queries.
4. **Dashboard assembly.** Cards snap into a grid, with four default KPI tiles.
5. **Practitioner cost grid.** Four amber cells, each with a "practitioner-reported" chip.
6. **Security lanes.** BIRT, dashboard and Cognos lanes, with an envelope leaving the burst lane.

---

## Sources (public pages, checked 22 December 2026)

- IBM Docs: Operational dashboard overview. https://ibm.com/docs/en/SSLPL8_cd/com.ibm.mbs.doc/operational_dashboard/opdash_overview.html
- IBM Community: Why BIRT reports are being phased out in Maximo implementations, and what's replacing them (thread, Oct–Nov 2025; practitioner statements). https://community.ibm.com/community/user/discussion/why-birt-reports-are-being-phased-out-in-maximo-implementations-and-whats-replacing-them-1
- TheMaximoGuys: Maximo Application Suite 9 integration and reporting (17 March 2026, third party). https://themaximoguys.ai/blog/mas-features-integration-reporting
- IBM Community: Cognos licensing clarified (12 January 2024; entitlement limited to Maximo Application Suite data, no more than three administrative users can create content). https://community.ibm.com/community/user/blogs/kim-woodbury1/2024/01/12/cognos-licensing-clarified

---

*General information only. All examples, figures and names are synthetic. Licensing points come from IBM Community posts, not contract terms. Confirm your entitlement with IBM. Check table names and behaviour on your release, and run queries on a reporting copy. SCAITECHS LTD accepts no responsibility for errors in calculations, information or advice, or for decisions based on this content.*
