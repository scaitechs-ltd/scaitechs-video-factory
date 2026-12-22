# From Start Centers to Power BI: What the Backlog Was Last Tuesday

*By Flavio Negri, Director and Chief Architect, SCAITECHS LTD*

Your Start Center says 412 open work orders. What did it say last Tuesday? It can't tell you, because it only knows the present. Meanwhile, every result-set portlet runs its query against the live database each time the page loads, so 600 people logging in at nine on a Monday slow down work order saves just as the week's planning starts.

This guide covers moving Maximo Start Centers into Maximo Application Suite and Microsoft Power BI. It explains what a Start Center does, a three-lane sort for every portlet (act, watch, analyse), the Operational Dashboard as the new landing page, nightly snapshots that give Power BI a history, the real-time trap, reconciling two versions of the same number, and a role-by-role rollout.

---

## 1. What a Start Center really is

Typical portlets:

| Portlet | Job | Cost |
|---|---|---|
| Inbox / workflow assignments | Act | Low |
| Result sets (saved queries as live lists) | Act or watch | **A live query on every page load** |
| KPI tiles | Watch | Depends on refresh |
| Favourite applications | Navigation | None |
| Bulletin board | Communication | None |

A Start Center does the **act** job well, the **watch** job adequately and the **analyse** job not at all, because it has no memory. After ten years, most estates have dozens of template variants and portlets nobody dares remove.

---

## 2. Act, watch or analyse

Sort every portlet into one lane:

| Lane | Examples | Destination |
|---|---|---|
| **Act**: lists people work from | My assignments. Emergency work not accepted | Inside Maximo: **work queues**, assignments card |
| **Watch**: a number with a target, checked daily | Overdue PMs. Open emergency work | **Operational Dashboard KPI cards** |
| **Analyse**: "how has this changed?", "how does this site compare?" | Backlog trend. Site comparison | **Power BI with history** |

### Synthetic sort (40 templates, 380 portlets)

| Outcome | Portlets |
|---|---|
| Duplicates retired | 147 |
| Unused retired | 125 |
| Act (queues, assignments) | 61 |
| Watch (KPI cards) | 38 |
| Analyse (folded into 9 Power BI pages) | 9 |
| **Total** | **380** |

**Can't we keep them as they are?** Practitioners moving to Maximo Application Suite report that Start Center tricks and classic toolbar customisations may need redesign. You'll touch them anyway, and sorting once is cheaper than rebuilding forty variants. Ask each team what they actually look at. It's usually three or four things.

---

## 3. The landing page in Maximo Application Suite

IBM describes the **Operational Dashboard** as a modernised landing page, similar to the Start Center. It's built from cards, with visibility by security group, so one page can serve several roles.

| Need | Card / feature |
|---|---|
| Action lists | **Work queues** (search, filter, download), replacing most result-set portlets |
| Approvals | "Workflow assignments due soon" (due within 24 hours or overdue) |
| Daily numbers | KPI chart, KPI value, KPI comparison, with target and trend since last refresh |
| Navigation | Favourites, quick actions |
| Other content | External content card |

**Default KPIs:** overdue emergency work, overdue PM work, PM performance, health of assets for PM work.

**Refresh:** KPI Manager (manual) or **KPICronTask** (scheduled). Schedule it before people log in (for example 06:00), so morning numbers are current and cost nothing at 09:00. Teach users to check the last-refreshed time, because a KPI that was never refreshed looks just like a healthy one.

**Visibility:** a work queue assigned to a person group isn't shown by default, even to its members. Members add it from the card gallery's Advanced tab, and people outside the group can't see it.

### One tile, three lives

| Display | Shows |
|---|---|
| Start Center portlet | 412 open |
| Operational Dashboard card | 412, target 350, trend arrow |
| Power BI page | 412 today, plus 90 days of history |

---

## 4. History in Power BI

Maximo stores current state. **To see history, you have to keep it.**

```sql
-- nightly KPI snapshot (illustrative): read from the replica, write to a warehouse
-- or separate reporting database, because a standby replica is read-only
INSERT INTO kpi_snapshot (snapshot_date, kpi_name, siteid, kpi_value)
SELECT CURRENT_DATE, 'OPEN_WO', siteid, COUNT(*)
FROM rpt_workorder
WHERE status_group = 'OPEN'
GROUP BY siteid;
```

- Keep it small: a few dozen KPIs and sites gives a few thousand rows a day.
- After 90 days you have a trend. After a year you have seasonality.
- If status history is complete, rebuild the past few months from it, so the trend doesn't start on Go-Live day.

**Copy the definition, not just the number.** Maximo's KPI definitions hold each KPI's query and target. Export them, document them in plain words, and build the Power BI measure from the same logic. The dashboard card and the Power BI page should be two displays of one definition.

**What it buys you (synthetic):** last Tuesday's backlog was 438. There was a dip in week 6 when a new contractor started, and you can see how long the backlog has been above the 350 target.

### Make the snapshot safe to rerun

A snapshot is only trustworthy if a failed night can be rerun without damage. A minimal pattern (illustrative, adapt to your warehouse):

```sql
-- 1. remove any partial rows from an earlier attempt today
DELETE FROM kpi_snapshot
WHERE  snapshot_date = CURRENT_DATE;

-- 2. insert today's values, with the definition version
INSERT INTO kpi_snapshot (snapshot_date, kpi_name, siteid, kpi_value, definition_version)
SELECT CURRENT_DATE, k.kpi_name, v.siteid, v.kpi_value, k.definition_version
FROM   kpi_values_today v
JOIN   kpi_definition   k ON k.kpi_name = v.kpi_name;
```

Date functions differ: use `CURRENT DATE` on DB2, `TRUNC(SYSDATE)` on ORACLE and `CAST(GETDATE() AS date)` on SQL SERVER.

- **Definition version on every row.** When a definition changes in June, the trend shows a marked break with a note, not a mysterious step.
- **Alert on silence.** A check at 07:00 that counts today's rows. Zero rows means the job failed, and the Power BI page should show a banner, not a flat line that looks like good news.

### Before you build: check whether KPI history already exists

A Start Center result-set portlet keeps no history. KPIs are different. In many releases, KPI Manager can keep a history of values for KPIs refreshed by the KPI cron task, viewable from the KPI record. Check yours before building anything:

1. Open three KPIs that matter in KPI Manager and look for a history of past values.
2. If history exists, check how far back it goes, and whether the cron task ran every day (gaps are common after upgrades or cron instance changes).
3. If it's usable, **seed the snapshot table from it**, so the Power BI trend starts months in the past instead of on the day you go live.
4. If it isn't, rebuild what you can from status history, and start the nightly snapshot now. Every night you wait is a night of history you'll never get back.

Either way, the snapshot table stays the single source for trends, so Power BI never reads KPI history and status history with two different rules.

---

## 5. The real-time trap

| Approach | Effect on production |
|---|---|
| DirectQuery on the production Maximo database | Every visual, every click, every user queries production. The Monday spike moves into Power BI |
| Import from a replica or warehouse (nightly, or hourly if truly needed) | Production stays quiet. Everyone in the room sees the same data |

Ask what decision a page supports and how fast that decision is made. A weekly review needs correct, shared data, not five-minute-old data. Work that must be live already belongs in the act lane, inside Maximo.

---

## 6. Two numbers, one truth

On Go-Live day, someone will hold up a card saying 412 and a Power BI page saying 391. Check in this order:

1. **Status list.** Is work awaiting approval included?
2. **Refresh time.** Is one from this morning and one from last night?
3. **Security and site filters.** Does one viewer see fewer sites?
4. **Child work orders.** Are tasks counted as jobs?

In the synthetic case, the difference of 21 was work awaiting approval: counted on the card, excluded in Power BI. Neither was wrong, because they answered two questions under one name. **Fix it at the definition**, sign it, let both displays read it, print the as-of time on every Power BI page, and keep a readable list of signed definitions.

---

## 7. Rolling it out, role by role

1. **Pick one role** with strong opinions and a manageable size (for example maintenance supervisors).
2. **Build** its landing page and Power BI pages.
3. **Run side by side for two weeks.** Every few days, ask: *what did you look for and couldn't find?*
4. **Fix the gaps.** In the synthetic rollout, the first week's list had 11 items: 9 were existing items that were hard to find (often on a second tab) and 2 were new needs that became Power BI pages.
5. **Switch the role.** Keep the old template hidden but available for a month.
6. **Next role.**

**Synthetic result:** 40 templates became 7 role pages, the Monday 09:00 database spike dropped by about 70%, and last Tuesday's backlog is two clicks away.

---

## Checklist

- [ ] Every portlet sorted into act, watch or analyse, and duplicates and unused portlets retired.
- [ ] Action lists moved to work queues and assignment cards. Person-group visibility checked.
- [ ] KPI cards with targets. KPICronTask scheduled before working hours.
- [ ] KPI definitions exported, documented and reused for Power BI measures.
- [ ] Nightly snapshot in place, with history rebuilt where status history allows.
- [ ] Power BI imports from a replica or warehouse. No DirectQuery on production.
- [ ] As-of time printed. Signed definitions published.
- [ ] Rollout by role, with two weeks side by side and a gap list.

---

## Worked example: one supervisor's new morning

**Before (synthetic Start Center for maintenance supervisors):**

| Portlet | Type | Used? |
|---|---|---|
| My assignments | Inbox | Daily |
| Emergency WOs not accepted | Result set | Daily |
| Overdue PMs, my sites | Result set (count) | Daily |
| WOs waiting approval > 2 days | Result set | Weekly |
| Backlog by month (bar chart) | Result set chart | Rarely, because it only shows today |
| Labour hours this month | KPI | Rarely |
| Six favourite applications | Favourites | Daily |
| Bulletin board | Bulletin | Never |
| Four old result sets from previous managers | Result sets | Never |

**After:**

| Need | New home |
|---|---|
| My assignments | "Workflow assignments due soon" card plus inbox |
| Emergency not accepted | Work queue card |
| Overdue PMs | KPI card with target and trend (KPICronTask at 06:00) |
| Approvals waiting | Work queue card |
| Backlog trend, labour hours | Power BI page with 90-day snapshot history, linked from an external content card |
| Favourites | Favourites card |
| Bulletin board, old result sets | Retired |

The supervisor's page loads faster, every number has a target and a refresh time, and the one question they used to ask the planner ("are we getting better?") is on the Power BI page.

## Questions we hear

**"Can we embed Power BI inside the Operational Dashboard?"** The external content card can bring other content onto the dashboard. Whether a Power BI report can be shown inside it, or opens as a link, depends on your security and sign-in set-up. Test it, and fall back to a clear link if needed.

**"How many KPIs should a role have?"** Fewer than you think. Four to six watched numbers per role is typical, each with a target and an owner. If a number has no target and nobody acts when it moves, it belongs in a trend page, not on the landing page.

**"Our users built personal Start Centers. Do we migrate those?"** Use them as research, not as templates. Ask what each personal portlet answers, then map that need to a queue, a card or a Power BI page.

**"What about KPIs that need data from outside Maximo?"** Those belong in Power BI, where the warehouse can join Maximo with finance, HR or building management data. Keep the dashboard for Maximo-native numbers.

## A first 30 days

| Week | Action |
|---|---|
| 1 | Export all Start Center templates and portlets. Tag each as act, watch, analyse or retire |
| 2 | Export KPI definitions. Write signed definitions for the watch and analyse lists. Start the nightly snapshot |
| 3 | Build the first role's dashboard and Power BI pages. Schedule KPICronTask |
| 4 | Run side by side for the first role. Collect the gap list. Fix and switch |

---

## Mistakes we see

| Mistake | Consequence | Prevention |
|---|---|---|
| Rebuilding every Start Center portlet one for one | Forty variants rebuilt, the same clutter | Act, watch, analyse sort |
| Moving action lists into Power BI | Extra clicks, stale data | Work queues inside Maximo |
| KPI cards without a refresh schedule | Old numbers that look current | KPICronTask before working hours |
| DirectQuery on production | The Monday spike returns | Import from a replica |
| Rebuilding KPIs from memory | Two definitions with one name | Export KPI definitions and reuse the logic |
| Big-bang switch for all roles | Resistance and lost needs | Role by role, two weeks side by side |
| No history at Go-Live | Trends start from zero | Nightly snapshot plus history rebuilt from status records |

## Signed definition (template)

| Field | Example |
|---|---|
| Name | Open work orders (OPEN_WO) |
| Includes | Statuses in the OPEN group (approved, in progress, waiting on material) |
| Excludes | Work awaiting approval, cancelled, closed, child tasks |
| Sites | All sites the viewer is authorised for |
| Refresh | Dashboard 06:00 daily. Power BI nightly import 02:00 |
| Target | 350 |
| Owner | Maintenance manager |
| Signed | Date and name |

---

## Copy-ready kit

**Download idea: "Portlet sorting sheet".** One row per portlet per Start Center template:
Template | Role | Portlet type (inbox, result set, KPI, favourites, bulletin) | Query or KPI name | Lane (act, watch, analyse) | Duplicate of | Users who open it weekly | Destination (work queue, KPI card, Power BI page, retire) | Definition signed (yes or no) | Refresh schedule | Owner.
Sort by query text to find duplicates, as with the 147 in the synthetic estate.

**Go-live checklist per role:**

- [ ] Action lists rebuilt as work queues, with person-group visibility tested.
- [ ] KPI cards scheduled with the KPI cron task, last refresh time visible.
- [ ] Snapshot job rerunnable, definition version stored, alert on missing rows.
- [ ] No DirectQuery against production.
- [ ] Two-week side-by-side run, with "what couldn't you find?" asked every few days.
- [ ] Old template hidden, not deleted, for a month.

**Read next:** *Worked Example: A Month-End KPI Failure in MRI Evolution and Microsoft Power BI*

---

## Diagrams for the illustrator

1. **Hero: three-lane sorter.** Portlet cards fly into act, watch and analyse lanes.
2. **Tile morph.** One tile becomes a KPI card with a target band, then a Power BI line with 90 days of history.
3. **Monday spike.** A database load line with a sharp peak at 09:00, labelled "result-set portlets".
4. **Snapshot calendar.** Violet cells fill night by night and a trend line grows out of them.
5. **DirectQuery against import.** Left: query arrows hammering production. Right: a nightly import from a replica, with production flat.
6. **Rollout loop.** Pick → build → side by side → gaps → switch → next, with roles lighting up one by one.

---

## Sources (public pages, checked 22 December 2026)

- IBM Docs: Operational dashboard overview (modernised landing page, card types, default KPIs, KPICronTask, work queues). https://ibm.com/docs/en/SSLPL8_cd/com.ibm.mbs.doc/operational_dashboard/opdash_overview.html
- IBM Community: Maximo 7.6.1.x to Maximo Application Suite 9, what should we really watch out for (practitioner thread, Oct–Nov 2025). https://community.ibm.com/community/user/discussion/maximo-7612-mas-9-what-should-we-really-watch-out-for

---

*General information only. All examples, figures and names are synthetic. Check dashboard features and KPI behaviour on your release with IBM, and run reporting queries on a replica, not production. SCAITECHS LTD accepts no responsibility for errors in calculations, information or advice, or for decisions based on this content.*
