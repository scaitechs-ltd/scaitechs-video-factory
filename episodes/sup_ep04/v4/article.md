# Worked Example: Escalating a Data Corruption Issue in IBM Maximo 7.6.1.x

*By Flavio Negri, Director and Chief Architect, SCAITECHS LTD. Every organisation, person and figure is synthetic.*

A planner reports five assets showing in the wrong property and offers to fix them by hand. If a person made those changes, five really is five. If a process made them, five is a sample, and the process will run again tonight. In this worked example the five turned out to be 612, spread across 38 properties, with 147 planned work orders already pointing at the wrong places.

This article follows the ticket from Level 1 to Level 3: the routing decision, the change of priority, containment, the root cause, an exact measurement of the damage from audit records and a restored backup, the correction through the application, and the redesign that makes the load fail safely. Read-only queries are given for SQL SERVER, with the changes needed for ORACLE and DB2.

## The setting

| Item | Detail (synthetic) |
|---|---|
| Organisation | A fictional heritage trust caring for 140 historic properties |
| Platform | IBM Maximo 7.6.1.x on SQL SERVER (a release below 7.6.1.3) |
| Source | A separate condition survey system used by building surveyors |
| Interface | Nightly load at 02:00, run as a dedicated integration user; updates condition scores, attributes and, occasionally, an asset's location |
| Downstream | Preventive maintenance (PM) generates work orders against each asset's current location |

Location matters a great deal here: engineers drive to wherever the register says, and at a heritage property that can be an hour down a country lane.

**Why the release matters.** IBM ended regular base support for Maximo Asset Management 7.6.1.x on 30 September 2025, and the one-year paid Extended Support that followed ended in September 2026. Paid Sustained Support (up to five years) is available only to customers on 7.6.1.3 or later, current on subscription, with an upgrade roadmap, and IBM lists it as giving access to existing fixes and how-to help, but no new defect or security fixes. A site below 7.6.1.3 cannot buy even that. Either way, nobody at IBM will write a fix for a problem like this one: the site's own support team is the last line.

## 1. Level 1: route, don't fix

**09:10.** The planner logs a P4: five assets in the wrong property, workaround available.

Level 1 opens each record's history. All five were changed by the 02:00 load, under the integration user. The knowledge base has a rule: **location changes made by an automated process go to Level 2.** So Level 1 routes the ticket, with:

- the five asset numbers;
- the change time;
- the process name (nightly survey load) and the integration user;
- a link to the knowledge-base rule it followed.

The routing decision is the most important moment in the story. Fixing five records by hand would have closed the ticket as resolved and left the load to run again that night. The question is never "how many?" but "**who, or what, made this change?**" A person: fix it with them. A process: route it.

## 2. Level 2: scale and priority

Level 2 confirms the source and measures the scale without touching the database. In the Assets application, Level 2 filters the records changed by the integration user in last night's load window and compares their locations with the last asset export: about 600 assets across 38 properties have moved.

Then Level 2 looks downstream. PM had already generated next week's work orders against the wrong properties.

**11:30.** Priority raised from P4 to P2, with the reason written on the ticket:

> Systematic location change by the nightly survey load; about 600 assets in 38 properties; future PM work orders affected; the load runs again tonight.

A priority that changes is not a triage failure. A priority that changes without a written reason is.

## 3. Contain before you fix

Pausing an interface has its own cost: legitimate updates stop too. So Level 2 recommends, and the service owner decides. Three questions:

| Question | Answer here |
|---|---|
| Will the load run again before a fix is ready? | Yes, tonight at 02:00 |
| Is the damage growing with each run? | Yes |
| Does anything urgent depend on tonight's data? | No |

**12:15.** The service owner pauses the load. The decision log records the time, the decision, the decider, the reason and the review point.

If a load can run in a safe mode (for example, condition scores only, no location changes), prefer that to a full pause, and agree how the held-back updates will be replayed, in order, afterwards.

That decision is what kept the incident to two working days. Every night the load ran would have added to the extent.

## 4. Level 3: the partial match

The survey system had changed its property reference format by dropping a leading zero: a synthetic code B07 became B7. The load matched survey references to Maximo locations with a partial match, and took the first result.

```sql
-- Fragile (illustrative): partial match, first one wins
SELECT TOP 1 l.location
FROM   locations l
WHERE  l.location LIKE '%' + @survey_ref + '%';
```

After the format change, a reference such as B7 matched B70 to B79 but never B07 itself: properties whose codes happen to contain the same characters, and with no defined order the first row returned won. Short codes across the estate misfired the same way, which is how 21 properties lost assets to 17 others. Records that matched nothing were skipped without a word. Testing did not catch it, because the test data still used the old codes.

```sql
-- Robust (illustrative): exact match on a normalised code, within the site
SELECT l.location
FROM   locations l
WHERE  l.siteid        = @siteid
  AND  l.propcode_norm = @survey_ref_norm;   -- both sides normalised the same way
-- no row, or more than one row: write the record to the exception file with a reason
```

Normalisation might mean trimming, upper-casing and stripping leading zeros from the numeric part, agreed with the source owner and applied identically on both sides. Normalised that way, B7 and B07 are the same key, so this particular change would have been absorbed. With an exact match, any change that normalisation does not absorb produces no match at all, and the record goes to an exception file for review.

Why write a partial match at all? Usually for convenience, because codes did not quite line up on day one. It works for years, until the source changes. The missing zero did not cause the incident; it exposed a load that guessed instead of stopping.

## 5. Measuring the exact extent

An exact extent turns the correction from guesswork into a controlled change. Level 3 used two independent sources:

1. **Electronic audit.** The trust had enabled Maximo's electronic audit on the asset's LOCATION attribute, so each change was written to the audit table A_ASSET with the user (EAUDITUSERNAME) and time (EAUDITTIMESTAMP). Bruno Portaluri's Maximo blog has a clear walk-through of setting up electronic audit. Check the audit columns and behaviour in your own release.
2. **The previous night's backup**, restored to a non-production database (called MAXBAK below), which shows every asset's location before the load.

Audit shows what changed. The restored copy independently shows what was true before. Note that the two come from different points in time: the audit rows are read from a current read-only copy or reporting replica of production (they were written by the load), and the "before" locations from the restored pre-load backup. Never run the queries on live production. Do not rely on asset move history alone: whether a direct location update writes it depends on how the change was made and on your release.

### Query 1: the extent list (SQL SERVER, read-only, on the copy)

```sql
SELECT a.assetnum, a.siteid,
       b.location AS location_before,
       a.location AS location_after,
       a.eaudittimestamp
FROM   dbo.a_asset a
JOIN   maxbak.dbo.asset b
       ON b.assetnum = a.assetnum AND b.siteid = a.siteid
WHERE  a.eauditusername = 'INTEG_SURVEY'                 -- illustrative user
  AND  a.eaudittimestamp >= '2026-11-12T01:30:00'        -- illustrative load window
  AND  a.eaudittimestamp <  '2026-11-12T03:30:00'
  AND  COALESCE(b.location, '#') <> COALESCE(a.location, '#')
ORDER BY a.siteid, a.assetnum;
```

If an asset was changed more than once in the window, keep the latest audit row per asset (for example with `ROW_NUMBER() OVER (PARTITION BY assetnum, siteid ORDER BY eaudittimestamp DESC)`).

### Query 2: work orders that inherited a wrong location

```sql
WITH moved AS (
  SELECT DISTINCT assetnum, siteid      -- if other attributes are audited too, use the Query 1 list instead
  FROM   dbo.a_asset
  WHERE  eauditusername = 'INTEG_SURVEY'
    AND  eaudittimestamp >= '2026-11-12T01:30:00'
    AND  eaudittimestamp <  '2026-11-12T03:30:00'
)
SELECT w.wonum, w.siteid, w.assetnum, w.location, w.pmnum, w.status, w.targstartdate
FROM   dbo.workorder w
JOIN   moved m ON m.assetnum = w.assetnum AND m.siteid = w.siteid
WHERE  w.pmnum IS NOT NULL
  AND  w.reportdate >= '2026-11-12T01:30:00'
ORDER BY w.siteid, w.wonum;
```

### Query 3: counts per location, for reconciliation

`SELECT siteid, location, COUNT(*) AS assets FROM asset GROUP BY siteid, location;` run against the backup and, after the fix, against production, then rolled up to property level through your location hierarchy.

### On ORACLE and DB2

| Item | SQL SERVER | ORACLE | DB2 |
|---|---|---|---|
| Schema prefix | `dbo.` | Maximo schema owner, e.g. `maximo.` | Maximo schema, e.g. `maximo.` |
| Timestamp literal | `'2026-11-12T01:30:00'` | `TIMESTAMP '2026-11-12 01:30:00'` | `TIMESTAMP('2026-11-12-01.30.00')` |
| Reading the restored copy | Cross-database name `maxbak.dbo.asset` | A database link, or load the extent into a staging table | A federated nickname, or a staging table |
| First row only | `TOP 1` | `FETCH FIRST 1 ROW ONLY` | `FETCH FIRST 1 ROW ONLY` |

All three queries run on the non-production copy and are cross-checked against the planners' own list.

### The extent

| Measure | Count (synthetic) |
|---|---|
| Assets updated by the load that night | 1,940 |
| of which location changed | 612 |
| of which confirmed genuine by the survey team | 0 |
| Properties that lost assets | 21 |
| Properties that wrongly gained assets | 17 |
| Future PM work orders against wrong locations | 147 |
| of which started | 0 |

21 + 17 = 38 properties, matching Level 2's estimate. The third row matters most. Before reversing anything, Level 3 asked the survey team whether any of the moves were real. None were. Had some been, they would have been left alone: putting a real move back is corruption too.

## 6. Correct, reconcile, communicate

### The order

1. Load already paused.
2. Correction built from the extent list (audit plus backup).
3. Tested on a copy of production and checked against the extent list.
4. Affected assets and work orders exported before the change.
5. Change approved by the service owner and the estates data owner, then applied.
6. The 147 work orders cancelled with a recorded reason and regenerated against the right properties. Cancelling with a reason, rather than quietly editing, keeps the trail honest.
7. Asset counts per property reconciled against the backup: 140 of 140 matched. Twenty assets spot-checked in the application.

### Application route by default

| | Application or integration route | Direct database route |
|---|---|---|
| How | Re-send correct locations through a supported mechanism, such as an inbound integration or MxLoader (the tool by Bruno Portaluri) | A scripted UPDATE under change control |
| Business rules | Applied | Bypassed unless replicated |
| Audit and history | Written as for any change | Only if the script writes them |
| Related data | Kept consistent by the application | Can be left inconsistent |
| When | By default | Only when unavoidable, following vendor guidance, tested exhaustively |

The trust used the application route for the 612 locations and the Work Order Tracking application to cancel and regenerate the work orders. The database was used only to build the list and prove the result.

### The correction package

Attached to the change record: the description and the 612-row list; the survey team's confirmation; the method and the load file; test evidence from the copy; the export taken before the change; approvals; and the reconciliation with the 20 spot checks.

### Communication

Planners received four sentences the same afternoon: which properties are affected; do not issue next week's planned work for them until it is regenerated; reactive work is unaffected; confirmation will follow by 18:00 tomorrow. The confirmation went out on time. From first report to corrected data took two working days, and no maintenance was done in the wrong place.

## 7. Loads that fail safely

### Five whys

1. Why were 612 locations wrong? The load matched to the wrong properties.
2. Why? It used a partial match and took the first result.
3. Why did the format change break it silently? Unmatched or ambiguous records had no exception route.
4. Why did nobody notice 612 moves in one night? There was no volume threshold or alert.
5. Why did the format change arrive unannounced? Nobody had agreed with the survey system owner to announce format changes.

The root cause sits in the process, not in the data.

### Design rules

| Design choice | Fails dangerously | Fails safely |
|---|---|---|
| Matching | Partial or fuzzy; first one wins | Exact, on a normalised key, scoped by site |
| Unmatched or ambiguous | Skipped, or nearest match | Exception file with a reason, reviewed daily |
| Volume | No limit | Threshold that stops the run and alerts |
| Field scope | Can change any field | Changes only the fields it owns, each audited |
| Source format | Assumed stable | Validated; an unexpected format stops the run |
| Identity | Shared generic user | One dedicated integration user per interface |
| Monitoring | Success or failure only | Count of changes by field against normal ranges |

**One rule would have made this a non-event:** if a run would change the location of more than 20 assets, stop and alert. On a normal night this load moved fewer than ten. It would have stopped at 02:00 and someone would have read the alert at 07:30.

### Actions

| Action | Owner |
|---|---|
| Replace the partial match with an exact, normalised, site-scoped match | Integration developer |
| Exception file with daily review | Data owner |
| Volume threshold of 20 location changes per run | Integration developer |
| Format-change notice agreed with the survey system owner, with test data before release | Service owner |
| Audit kept on every field the load changes | Maximo administrator |
| Knowledge-base article: "odd location changes: who or what changed it?" | Support lead |

### Copy-ready threshold check

Most loads write to a staging table before they touch Maximo. Run this before the apply step, and stop the run if it returns a row (SQL SERVER, illustrative staging names):

```sql
SELECT COUNT(*) AS location_changes
FROM   stage.survey_asset s
JOIN   dbo.asset a ON a.assetnum = s.assetnum AND a.siteid = s.siteid
WHERE  COALESCE(s.location, '#') <> COALESCE(a.location, '#')
HAVING COUNT(*) > 20;      -- the agreed threshold; normal nights are under 10
```

Log the count every night, even when it passes (run the same query without the `HAVING` line): the history is what tells you whether 20 is still the right threshold.

### The root cause note

Five lines in the knowledge base: symptom (five assets in the wrong property); cause (a dropped leading zero exposed a partial match); extent (612 assets, 38 properties, 147 work orders, none started); fix (application route, regenerated work, reconciled 140 of 140); recommendations with owners.

Three months later the survey system changed format again. This time it was announced, tested with sample data, and absorbed with no incident.

## 8. The same pattern elsewhere (illustrative)

- **Units.** A telematics feed switches a batch of readings from miles to metres; usage-based maintenance fires early on a fleet of vehicles.
- **Keys.** An HR sync loses the employee number, matches on name and date of birth, and merges people. Job updates go to the wrong person: a data incident and a personal data incident at once, so involve your data protection lead.
- **Scripts.** A bulk decommissioning script runs against the wrong list and closes live sites. Tidy-up scripts are automated processes too.

Every one starts as a small, odd-looking ticket, and the first question is always the same: who, or what, made this change?

## Checklist

- Level 1 asks who or what made a change; process-made data problems are routed, not fixed by hand.
- Level 2 measures scale in the application and raises the priority with a written reason.
- The service owner decides containment; safe mode preferred to a full pause; decision logged.
- Extent measured from audit and a restored backup, read-only, on a copy; legitimate changes confirmed with the data owner.
- Correction through the application route by default; affected rows exported first; approvals; reconciliation and spot checks.
- Planners told in plain sentences the same day.
- Loads redesigned to fail safely: exact matching, exception files, volume thresholds, owned fields, dedicated users.
- Root cause note in the knowledge base.

## Downloadable template idea

**Data incident and load review pack:** a one-page escalation record (who or what made the change, scale, priority with reason, containment decision log); the correction package checklist (extent list, data-owner confirmation, method, test evidence, pre-change export, approvals, reconciliation, spot checks); a four-sentence planner notice to fill in; and a load design review sheet that scores every inbound load against the seven "fails safely" rows above.

## Diagrams for the illustrator

1. **Estate map (hero).** 38 property pins light up: 21 red (lost assets), 17 amber (gained); 612 arrows between them; 147 work-order icons ride the arrows.
2. **Odometer.** A counter reading 5 spins to 612; a priority chip flips P4 to P2 with the time stamps 09:10 and 11:30.
3. **Two sources.** Audit table and restored backup converge on a read-only join that prints the extent list.
4. **Threshold chart.** Location changes per nightly run, normally under ten, with one bar at 612 crossing a red line at 20.

## Sources

- IBM, "End of support for Maximo Asset Management 7.6.1.x" (support page node 6570953): https://www.ibm.com/support/pages/node/6570953
- IBM, comparison of Extended and Sustained Support: https://www.ibm.com/support/pages/node/7008619
- IBM Documentation, Maximo Asset Management 7.6.1.2, "Exporting and importing data with the REST API" (read-only extraction options): https://www.ibm.com/docs/SSWT9A_7.6.1.2/com.ibm.mif.doc/gp_intfrmwk/rest_api/c_export_impo_data.html
- IBM Community discussion "WO Record Management" (practitioner advice on working through application logic): https://community.ibm.com/community/user/discussion/wo-record-management
- Bruno Portaluri, MaximoDev blog (electronic audit; MxLoader): https://maximodev.blogspot.com/

All web sources accessed 20 to 22 December 2026.

## Disclaimer

General information only, not professional advice. Every organisation, property, person and figure in this article is synthetic. Queries are illustrative and read-only; never correct production data without testing, a backup and approval. SCAITECHS LTD accepts no responsibility for errors in calculations, information or advice in this article, or for decisions based on it. IBM Maximo, Maximo Application Suite and DB2 are products of IBM; SQL SERVER is a product of Microsoft; ORACLE is a product of Oracle; MRI Evolution is a product of MRI Software. SCAITECHS LTD is independent and is not affiliated with or endorsed by IBM, Microsoft, Oracle or MRI Software.
