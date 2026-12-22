# Getting Maximo 7.6.1.x Pump Data Ready for Condition Insight: Eight Queries and a Scorecard

*By Flavio Negri, SCAITECHS LTD*

Maximo Condition Insight, announced by IBM in December 2025, is designed to read the records your teams already keep: work orders, meter readings, time-series data, alerts, failure mode studies, inspections and reliability strategies. It then explains in plain language what is happening to an asset. Whether it says anything useful depends almost entirely on those records. You can measure that on Maximo 7.6, today, with read-only SQL, long before the upgrade.

This guide gives eight queries for pumps, the DB2 date trap that silently breaks half of them, a readiness scorecard, a way to let criticality limit the work, and a clean-up plan that goes through process, not scripts. It follows a synthetic water utility, Demo Water, from the question nobody could answer to a pilot site everyone agreed on.

**Status first.** IBM's AI Service documentation lists the Condition Insight template (`insightsgenerator`) as a **feature-channel** capability. For customer-managed estates that means preview on non-production instances. It also states that inferencing and training support **English only**. None of this changes the work below, because clean meters and complete failure codes improve every report and health score whatever you decide about AI.

## The question nobody could answer

Demo Water runs about 40,000 assets on Maximo 7.6, plans to move to Maximo Application Suite 9.2 within eighteen months, and wants Condition Insight on its pumps soon after Go-Live. The asset management lead asks: *if we switched it on tomorrow, would it tell us anything useful about our pumps?*

Nobody can answer with confidence. Meters are read differently at each site, failure codes are patchy, inspections are free text, and the hierarchy was built site by site. The profiling script someone wrote last year said there was no vibration data at all. There were 41,000 readings, in a table the script never queried.

## Where each input lives in Maximo 7.6

| Condition Insight input (IBM) | Where it lives in Maximo 7.6 |
|---|---|
| Work orders | `WORKORDER` (failure class in `FAILURECODE`) |
| Problem, cause, remedy | `FAILUREREPORT` (`TYPE` = PROBLEM, CAUSE, REMEDY) |
| Continuous meters (run hours, counts) | `ASSETMETER`, readings in `METERREADING` |
| Gauge and characteristic meters (vibration, current, temperature) | `ASSETMETER`, readings in **`MEASUREMENT`** |
| Location meters (duty position) | `LOCATIONMETER`, readings in `METERREADING` / `MEASUREMENT` |
| Hierarchy | `LOCANCESTOR`, `LOCHIERARCHY`; classes in `CLASSANCESTOR` |
| Inspections | Mostly free text in work logs and long descriptions |
| Failure mode studies, strategies | Usually spreadsheets outside Maximo |

**The two meter paths are the most common profiling mistake.** Continuous meter readings go to `METERREADING`. Gauge and characteristic readings go to `MEASUREMENT`. A script that counts only `METERREADING` will declare a site with years of vibration history data-poor.

**Asset meters follow the asset.** A meter on a pump asset moves with the pump. That is right for the pump's own wear. If your question is about the duty position in a station, you need location meters, or a written rule for reading history across a swap.

## Start with questions, then fix one scope

Demo Water wrote five questions before touching data:

1. Which duty pumps show worsening vibration?
2. Why has one pump failed three times this year?
3. What should we do about rising motor current?
4. Which stations have both pumps in a pair in poor condition?
5. Which pumps have no condition data at all?

Each question names the data it needs. Then the scope was fixed **once**, and every later query reads it, so the percentages add up.

All queries below are **read-only, illustrative and written for DB2**. ORACLE and SQL SERVER date forms follow the queries. The row-value form `(assetnum, siteid) IN (...)` works on DB2 and ORACLE; on SQL SERVER rewrite it as `EXISTS (SELECT 1 FROM scope s WHERE s.assetnum = x.assetnum AND s.siteid = x.siteid)`. Run them on a replica, outside the morning peak, and confirm column names in your schema (`MAXATTRIBUTE`).

### Query 1: the scope

```sql
-- Operating pumps in the PUMP class or any child class, by site
SELECT a.siteid, COUNT(*) AS pumps
FROM   asset a
WHERE  a.status = 'OPERATING'                       -- your synonyms
AND    a.classstructureid IN (
         SELECT ca.classstructureid
         FROM   classancestor ca
         WHERE  ca.ancestorclassid = 'PUMP')        -- your top pump class
GROUP BY a.siteid;
```

Wrap this as a common table expression (`WITH scope AS (...)`) in the queries that follow, or save the asset list to a work table on the replica.

### Query 2: coverage — pumps with any condition meter

```sql
WITH scope AS (
  SELECT a.assetnum, a.siteid FROM asset a
  WHERE a.status = 'OPERATING'
  AND a.classstructureid IN (SELECT classstructureid FROM classancestor WHERE ancestorclassid = 'PUMP'))
SELECT s.siteid,
       COUNT(*) AS pumps,
       SUM(CASE WHEN EXISTS (SELECT 1 FROM assetmeter am JOIN meter m ON m.metername = am.metername
                             WHERE am.assetnum = s.assetnum AND am.siteid = s.siteid AND am.active = 1
                             AND m.metertype = 'CONTINUOUS') THEN 1 ELSE 0 END) AS with_runhours,
       SUM(CASE WHEN EXISTS (SELECT 1 FROM assetmeter am JOIN meter m ON m.metername = am.metername
                             WHERE am.assetnum = s.assetnum AND am.siteid = s.siteid AND am.active = 1
                             AND m.metertype IN ('GAUGE', 'CHARACTERISTIC')) THEN 1 ELSE 0 END) AS with_gauge
FROM scope s
GROUP BY s.siteid;
```

### Query 3: staleness, with the DB2 date trap

```sql
-- Active asset meters on scope pumps with no reading in 90 days
SELECT am.siteid, am.metername,
       COUNT(*) AS meters,
       SUM(CASE WHEN am.lastreadingdate IS NULL
                  OR am.lastreadingdate < CURRENT TIMESTAMP - 90 DAYS
                THEN 1 ELSE 0 END) AS stale_90d
FROM   assetmeter am
WHERE  am.active = 1
AND    (am.assetnum, am.siteid) IN (SELECT assetnum, siteid FROM scope)
GROUP BY am.siteid, am.metername;
```

**The trap.** On DB2, `CURRENT TIMESTAMP - am.lastreadingdate` does not return days. It returns a *timestamp duration*, a packed decimal of years, months, days, hours, minutes and seconds. `CURRENT TIMESTAMP - lastreadingdate > 90` compares that packed number with 90. A reading taken two minutes ago gives 200 (00 years, 00 months, 00 days, 00:02:00), which is already "greater than 90", so every meter looks stale and the staleness figure is meaningless. Keep the arithmetic on one side of the comparison, as above, or use `DAYS(CURRENT DATE) - DAYS(lastreadingdate) > 90`.

| Engine | "Older than 90 days" | Days between two dates |
|---|---|---|
| DB2 | `col < CURRENT TIMESTAMP - 90 DAYS` | `DAYS(b) - DAYS(a)` |
| ORACLE | `col < SYSDATE - 90` | `TRUNC(b) - TRUNC(a)` |
| SQL SERVER | `col < DATEADD(day, -90, GETDATE())` | `DATEDIFF(day, a, b)` |

### Query 4: density — readings per meter per year, both paths

```sql
SELECT 'CONTINUOUS' AS path, r.siteid, r.metername,
       COUNT(*) AS readings_12m, COUNT(DISTINCT r.assetnum) AS assets
FROM   meterreading r
WHERE  r.readingdate >= CURRENT TIMESTAMP - 1 YEAR
AND    (r.assetnum, r.siteid) IN (SELECT assetnum, siteid FROM scope)
GROUP BY r.siteid, r.metername
UNION ALL
SELECT 'GAUGE', m.siteid, m.metername,
       COUNT(*), COUNT(DISTINCT m.assetnum)
FROM   measurement m
WHERE  m.measuredate >= CURRENT TIMESTAMP - 1 YEAR
AND    (m.assetnum, m.siteid) IN (SELECT assetnum, siteid FROM scope)
GROUP BY m.siteid, m.metername;
```

Divide readings by assets for readings per meter per year. Four a year is not a trend. Thousands a year can also be wrong (see below).

### Query 5: units — one unit per quantity

```sql
-- Vibration meters recorded in more than one unit
SELECT COUNT(DISTINCT COALESCE(am.measureunitid, m.measureunitid)) AS units,
       LISTAGG(DISTINCT COALESCE(am.measureunitid, m.measureunitid), ', ') AS unit_list
FROM   assetmeter am
JOIN   meter m ON m.metername = am.metername
WHERE  am.active = 1
AND    am.metername LIKE 'VIB%'                     -- your naming rule
AND    (am.assetnum, am.siteid) IN (SELECT assetnum, siteid FROM scope);
-- SQL SERVER: STRING_AGG (no DISTINCT); ORACLE: LISTAGG without DISTINCT in older releases
```

Vibration in mm/s and in/s in the same class is a problem no model should have to guess at.

### Query 6: holes in the feed

Staleness looks only at the last reading. A station whose gateway failed for nine weeks, then resumed, shows a recent last reading and a trend that is fiction across the gap.

```sql
-- Gaps over 30 days between consecutive gauge readings, last 2 years (DB2)
SELECT siteid, assetnum, metername, prev_date, measuredate,
       DAYS(measuredate) - DAYS(prev_date) AS gap_days
FROM (
  SELECT siteid, assetnum, metername, measuredate,
         LAG(measuredate) OVER (PARTITION BY siteid, assetnum, metername
                                ORDER BY measuredate) AS prev_date
  FROM   measurement
  WHERE  measuredate >= CURRENT TIMESTAMP - 2 YEARS
  AND    (assetnum, siteid) IN (SELECT assetnum, siteid FROM scope)
) x
WHERE prev_date IS NOT NULL
AND   DAYS(measuredate) - DAYS(prev_date) > 30
ORDER BY siteid, gap_days DESC;
```

`LAG` works on all three engines; only the day difference changes. Sort by station: gaps cluster where one gateway serves a site. Run the same pattern on `METERREADING` with `READINGDATE`.

**The opposite problem.** Some pumps showed about 4,000 readings a year. On inspection, two interfaces posted the same meter, one as a delta and one as a running total. High density is not good data. Agree one source per meter and retire the other.

### Query 7: failure coding, minus catch-alls

```sql
WITH cm AS (
  SELECT w.wonum, w.siteid, w.failurecode
  FROM   workorder w
  WHERE  w.woclass = 'WORKORDER' AND w.istask = 0
  AND    w.worktype = 'CM'                                -- your CM types
  AND    w.status IN ('COMP', 'CLOSE')
  AND    w.actfinish >= CURRENT TIMESTAMP - 3 YEARS
  AND    (w.assetnum, w.siteid) IN (SELECT assetnum, siteid FROM scope))
SELECT cm.siteid,
       COUNT(*) AS closed_cm,
       SUM(CASE WHEN cm.failurecode IS NOT NULL
                 AND EXISTS (SELECT 1 FROM failurereport f WHERE f.wonum = cm.wonum AND f.siteid = cm.siteid AND f.type = 'PROBLEM')
                 AND EXISTS (SELECT 1 FROM failurereport f WHERE f.wonum = cm.wonum AND f.siteid = cm.siteid AND f.type = 'CAUSE')
                 AND EXISTS (SELECT 1 FROM failurereport f WHERE f.wonum = cm.wonum AND f.siteid = cm.siteid AND f.type = 'REMEDY')
                THEN 1 ELSE 0 END) AS fully_coded,
       SUM(CASE WHEN EXISTS (SELECT 1 FROM failurereport f WHERE f.wonum = cm.wonum AND f.siteid = cm.siteid
                             AND f.type = 'PROBLEM' AND f.failurecode IN ('OTHER', 'UNKNOWN', 'NOTFOUND'))
                THEN 1 ELSE 0 END) AS catch_all_problem
FROM cm
GROUP BY cm.siteid;
```

Report `fully_coded` and `fully_coded` minus catch-alls side by side. At Demo Water, about one in six fully coded records used a catch-all problem code.

### Query 8: pumps with no station above them

```sql
-- Scope pumps whose location has no STATION-class ancestor in the primary system
SELECT a.siteid, a.assetnum, a.location
FROM   asset a
WHERE  (a.assetnum, a.siteid) IN (SELECT assetnum, siteid FROM scope)
AND NOT EXISTS (
  SELECT 1
  FROM   locancestor la
  JOIN   locations l ON l.location = la.ancestor AND l.siteid = la.siteid
  WHERE  la.location = a.location
  AND    la.siteid   = a.siteid
  AND    la.systemid = 'PRIMARY'                       -- your primary system
  AND    l.classstructureid IN (SELECT classstructureid FROM classancestor
                                WHERE ancestorclassid = 'STATION'))   -- your station rule
ORDER BY a.siteid, a.location;
```

`LOCANCESTOR` holds every ancestor of every location, so no recursive SQL is needed and the query runs the same on DB2, ORACLE and SQL SERVER, apart from the scope filter rewrite noted above. Demo Water found 87 such pumps, mostly created during projects, parked at a top-level location and never moved. Condition Insight can't compare duty and standby if it can't tell they share a station.

## The two inputs you will have to build

**Inspections.** Read 200 pump work logs and list the checks people actually write about. At Demo Water, ten checks covered most of the text: seal leak, bearing noise, vibration felt by hand, gland temperature, coupling guard, and so on. Turn each into a question with fixed answers (for example *Seal leak: none / drip / stream*) and rebuild them as inspection forms in the new system. A value, not a sentence. Values are also language-neutral, which matters because only English free text is processed.

**Failure mode studies.** List every spreadsheet, its owner, and map its columns to Reliability Strategies fields: component, mechanism, influence (cause), action and frequency. Don't load anything yet. Know what you have, so strategy work after Go-Live starts from your engineers' knowledge.

## The readiness scorecard

Agree weights and thresholds **before** anyone sees results.

| Dimension | Weight | Green | Amber | Red |
|---|---|---|---|---|
| Current continuous meters (pumps with a run-hour reading in 90 days) | 25% | ≥ 80% | 50–79% | < 50% |
| Full failure reporting, minus catch-alls | 25% | ≥ 60% | 30–59% | < 30% |
| Gauge readings (≥ 12 per meter per year, no 30-day holes) | 15% | ≥ 70% | 40–69% | < 40% |
| Hierarchy (pumps with a station above) | 15% | ≥ 98% | 90–97% | < 90% |
| Units (one unit per quantity) | 10% | Yes | — | No |
| Structured inspections | 10% | Forms in use | Partial | Free text |

This is our method, not an IBM model, and the weights are a suggestion. What matters is fixing them first.

**Demo Water's result (synthetic):**

| Site | Current meters | Fully coded | Gauge | Hierarchy | Units | Inspections | Overall |
|---|---|---|---|---|---|---|---|
| Demo North | 81% | 49% | green | amber | amber | amber | **Amber, two greens** |
| Demo East | 66% | 35% | amber | green | red | red | Amber |
| Demo South | 38% | 21% | red | amber | red | amber | **Red on four of six** |

One utility-wide average would have hidden three different stories. Demo North became the pilot; Demo South waits for wave two, after its meter regime is fixed.

## Let criticality limit the work

Of 40,000 assets, 3,912 are operating pumps. Ranked by criticality (asset priority, or your criticality attribute), the top two levels at the pilot site come to 860 pumps. Eight hundred and sixty is a project. Forty thousand assets is a career.

## Fix through process, not scripts

Every fix goes through Maximo's own applications. **Never direct database updates**: they bypass business rules, leave no audit trail, and don't change the habits that created the bad records.

1. Retire duplicate meters; one source per meter.
2. Minimum reading frequency by criticality.
3. One unit per quantity.
4. A shorter pump failure hierarchy, plus a ten-minute refresher for supervisors who close work.
5. Ten free-text checks rebuilt as inspection forms.
6. Pumps moved under the right station.

## After Go-Live: measure acceptance

The pilot asks its five questions weekly and logs each recommendation with the engineer's response: **accept, adjust or reject, with a reason** ("meter stale", "wrong failure mode", "unclear"). Measure acceptance, not usage. A rejection with a reason points straight back at the data work still owed.

**Illustrative outcome, critical pumps at Demo North:** current run-hour meter 81% → 96%; fully coded corrective work 49% → 83%; pumps with a station above them 97% → 100%.

## Run it in a week

| Day | Work |
|---|---|
| Monday | Agree the five questions; fix and circulate the scope query |
| Tuesday | Both meter paths: coverage, staleness |
| Wednesday | Density, holes, units |
| Thursday | Failure coding, catch-alls, hierarchy |
| Friday | Scorecard; pilot site agreed |

One analyst and a reporting replica are enough. The expensive part is the meeting where a site manager first sees a red row. Book it early, and bring the list of named pumps, not just the colour.

## Checklist

- [ ] Five business questions agreed before any query
- [ ] Scope query (Query 1) shared with everyone who will read the results
- [ ] Both meter paths profiled: METERREADING and MEASUREMENT
- [ ] DB2 date arithmetic kept on one side (no timestamp subtraction)
- [ ] Holes longer than 30 days listed, sorted by station
- [ ] Meters with two feeds found; one source agreed per meter
- [ ] Failure coding measured with catch-all codes removed
- [ ] Pumps with no station above them listed by name
- [ ] Ten free-text checks identified for inspection forms
- [ ] Failure mode spreadsheets listed, with owners and column mapping
- [ ] Scorecard weights and pass marks fixed before results are shown
- [ ] Clean-up scoped by criticality, done through Maximo applications only

## Template to download

**Pump readiness scorecard (spreadsheet).** The six dimensions with weights and green/amber/red thresholds already filled in from this guide; one row per site; cells that colour themselves from the query results you paste in; and a tab per query with the DB2, ORACLE and SQL SERVER forms side by side. Add a "named exceptions" tab (for example the pumps with no station) so the site-manager meeting starts from a list, not a colour.

## Diagrams for the illustrator

1. **Hero: readiness heatmap.** Three site rows × six dimension columns, filling cell by cell from query results, weights shown above columns.
2. **Two meter paths.** One meter icon splitting into two pipes: `METERREADING` (counted) and `MEASUREMENT` (missed, glowing amber).
3. **Holes in the feed.** Weekly readings bar chart with a nine-week gap and a "gateway replaced" marker.
4. **Orphan pumps.** A location tree with 87 pump leaves floating loose, then snapping under stations.
5. **Funnel.** 40,000 assets → 3,912 pumps → 860 critical pumps at the pilot site.

## Sources

- IBM, Maximo Condition Insight announcement (5 Dec 2025): https://www.ibm.com/new/announcements/maximo-condition-insight
- IBM, "Introducing Maximo Application Suite 9.2" (25 Jun 2026): https://www.ibm.com/new/announcements/introducing-maximo-application-suite-9-2
- IBM Docs, Maximo AI Service (feature channel, English only): https://www.ibm.com/docs/SSRHPA_cd/appsuite/admin/c_ctr_ai_integrattion_manage.html
- IBM DB2 documentation, datetime operations and durations: https://www.ibm.com/docs/SS6NHC/com.ibm.db2.luw.sql.ref.doc/doc/r0023457.html

Checked 22 December 2026.

---

*General information only, not professional advice. Demo Water and all figures are synthetic. SQL is illustrative: confirm table and column names for your schema and run read-only on a replica. SCAITECHS LTD accepts no responsibility for errors in calculations, information or advice, or for decisions based on this content. Validate with IBM's documentation for your release.*
