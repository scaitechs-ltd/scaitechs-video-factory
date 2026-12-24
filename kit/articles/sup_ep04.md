---
title: Five Wrong Records or 612? Escalating a Maximo Data Problem
lead: A user reports five assets in the wrong place and offers to fix them by hand. This worked example shows why that is dangerous, and how support finds the cause, measures the exact damage, repairs it safely and changes the load so it cannot happen again.
theme: maximo
photo: plant
---
## Ask Who, or What, Made the Change

If a person made five wrong changes, five is the whole problem. If a process made them, five is only a sample, and the process will run again tonight.

In this invented example, five became 612.

:::fig bars
{"title":"What Five Wrong Assets Turned Out to Be","alt":"Bar chart of the damage: 5 assets reported by the planner, 38 properties affected, 147 planned work orders pointing at wrong places, and 612 assets with a wrong location.","items":[["Assets reported",5,"5"],["Properties affected",38,"38"],["Work orders affected",147,"147"],["Assets really moved",612,"612",true]],"why":"The report is a symptom. Look for the process behind it.","note":"Illustrative figures."}
:::

The setting is a large estate of 140 properties that runs IBM Maximo 7.6.1.x on SQL SERVER. A separate condition survey system sends data every night at 02:00, under its own integration user. The load updates condition scores, attributes and sometimes an asset’s location.

Preventive maintenance (PM) then creates work orders at each asset’s current location. Engineers drive to wherever the register says, and some sites are an hour away.

:::warn
**Nobody at IBM will write a fix for a problem like this.** Base support for Maximo 7.6.1.x ended on 30 September 2025. The one-year paid Extended Support ended in September 2026. Paid Sustained Support, for up to five years, needs 7.6.1.3 or later, a current subscription and an upgrade roadmap. It gives existing fixes and how-to help, but no new defect or security fixes. This site is below 7.6.1.3, so it cannot buy even that.
:::

## Follow the Ticket Through Three Levels

:::fig chain
{"title":"One Ticket, Four Decisions","alt":"The path of the ticket on day one. At 09:10 Level 1 logs a P4 and routes it because a process made the change. Level 2 measures about 600 assets and raises the priority to P2 at 11:30. At 12:15 the service owner pauses the load. Level 3 finds the cause and the exact damage.","items":[["headphones","Level 1, 09:10","Logs P4, routes it"],["search","Level 2, 11:30","Measures, raises to P2"],["user-cog","Owner, 12:15","Pauses the load"],["terminal","Level 3","Finds cause and extent"]],"key":0,"good":"**Routed:** the load is stopped the same day.","bad":"**Fixed by hand:** the load runs again tonight."}
:::

### Level 1 Routes the Ticket

The planner’s ticket is a P4: a small problem with a workaround. Level 1 opens the history of each record. The 02:00 load changed all five.

The knowledge base has a rule: location changes made by an automated process go to Level 2. So Level 1 sends the five asset numbers, the change time, the process name, the integration user and a link to the rule.

This is the most important moment of the story. A fix by hand would have closed the ticket and hidden the pattern.

### Level 2 Measures the Scale

Level 2 does not touch the database. In the Assets application, it filters the records that the integration user changed during last night’s load. It then compares their locations with the last asset export. About 600 assets in 38 properties have moved.

Then it looks downstream. PM has already created next week’s work orders at the wrong properties. Level 2 raises the priority and writes the reason on the ticket:

“Systematic location change by the nightly survey load; about 600 assets in 38 properties; future PM work orders affected; the load runs again tonight.”

A changed priority is not a mistake. A changed priority without a written reason is.

## Contain the Damage Before You Fix It

A paused interface also stops good updates. So Level 2 recommends, and the service owner decides.

| Question | Answer here |
|---|---|
| Will the load run again before a fix is ready? | Yes, tonight at 02:00 |
| Does the damage grow with each run? | Yes |
| Does anything urgent need tonight’s data? | No |

The owner pauses the load. The decision log records the time, the decision, who made it, the reason and the review point. This kept the incident to two working days.

:::tip
**Prefer a safe mode to a full pause.** If the load can update condition scores without locations, use that. Agree how to replay the held updates later, in the right order.
:::

## Find the Rule That Guessed

The survey system had changed its property codes. It dropped a leading zero, so B07 became B7. The load looked for a partial match and took the first result.

```sql
-- Fragile (illustrative): partial match, first one wins
SELECT TOP 1 l.location
FROM   locations l
WHERE  l.location LIKE '%' + @survey_ref + '%';
```

B7 now matched B70 to B79, but never B07 itself. With no defined order, the first row returned won. Other short codes failed the same way. Records with no match were skipped without a message. Testing missed all this, because the test data still used the old codes.

```sql
-- Robust (illustrative): exact match on a normalised code, within the site
SELECT l.location
FROM   locations l
WHERE  l.siteid        = @siteid
  AND  l.propcode_norm = @survey_ref_norm;   -- both sides normalised the same way
-- no row, or more than one row: write the record to the exception file with a reason
```

To **normalise** a code is to bring it to one standard form: trim it, use upper case and remove leading zeros from the number. Agree the rule with the source owner, and apply it to both sides. B7 and B07 then become the same key.

Any change that the rule does not absorb gives no match, and the record goes to an exception file for review. The missing zero did not cause the incident. It exposed a load that guessed when it should have stopped.

## Measure the Exact Extent From Two Sources

:::fig flow
{"title":"Two Independent Sources, One List","alt":"Two sources feed a read-only comparison. Source one: the electronic audit table A_ASSET on a current read-only copy shows what changed, who changed it and when. Source two: last night's backup restored as MAXBAK shows where each asset was before. The comparison produces the extent list of 612 assets, which the survey team confirms.","groups":[{"title":"Evidence","icon":"database","color":"navy","items":[["clipboard-list","Audit table: what changed"],["archive","Restored backup: what was true before"]]},{"title":"Compare","icon":"git-compare","color":"blue","items":[["eye","Read-only queries"],["hard-drive","On a copy, never live"]]},{"title":"Extent list","icon":"list-checks","color":"green","items":[["target","612 assets"],["users","Checked by the survey team"]]}]}
:::

**Electronic audit.** This site had switched on Maximo’s electronic audit for the LOCATION attribute of assets. Each change is written to the table `A_ASSET`, with the user (`EAUDITUSERNAME`) and the time (`EAUDITTIMESTAMP`). Bruno Portaluri’s Maximo blog explains the set-up clearly. Check the audit columns in your own release.

Electronic audit records only changes made through Maximo. If a load writes directly to the tables, it leaves no rows in `A_ASSET`. Then compare the backup with a current copy instead.

**Backup.** The backup from before the load is restored to a non-production database, here called MAXBAK. The two sources come from different moments. The audit rows come from a current read-only copy of production.

:::warn
**Never run these queries on live production.** And do not rely on asset move history alone. Whether a direct location update writes it depends on how the change was made and on your release.
:::

### The Extent List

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

If an asset changed more than once in the window, keep only its latest audit row. For example, use `ROW_NUMBER() OVER (PARTITION BY assetnum, siteid ORDER BY eaudittimestamp DESC)`.

### Work Orders That Took a Wrong Location

```sql
WITH moved AS (
  SELECT DISTINCT assetnum, siteid   -- see the note below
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

This works when LOCATION is the only audited attribute. If other attributes are audited too, use the extent list from the first query in place of `moved`. Otherwise you also pick up assets that did not move.

### Counts to Compare Before and After

```sql
SELECT siteid, location, COUNT(*) AS assets
FROM   asset
GROUP BY siteid, location;
```

Run it against the backup, and after the fix against a fresh read-only copy of production. Then add the counts up to property level through your location hierarchy.

### Changes for ORACLE and DB2

| Item | SQL SERVER | ORACLE | DB2 |
|---|---|---|---|
| Schema prefix | `dbo.` | Schema owner, e.g. `maximo.` | Schema, e.g. `maximo.` |
| Timestamp | `'2026-11-12T01:30:00'` | `TIMESTAMP '2026-11-12 01:30:00'` | `TIMESTAMP('2026-11-12-01.30.00')` |
| Restored copy | `maxbak.dbo.asset` | Database link or staging table | Federated nickname or staging table |
| First row only | `TOP 1` | `FETCH FIRST 1 ROW ONLY` | `FETCH FIRST 1 ROW ONLY` |

### What the List Showed

| Measure | Count |
|---|---|
| Assets updated by the load that night | 1,940 |
| Assets with a changed location | 612 |
| Location changes the survey team confirmed as real | 0 |
| Properties that lost assets | 21 |
| Properties that wrongly gained assets | 17 |
| Future PM work orders at wrong locations | 147 |
| Of these, already started | 0 |

The 21 and 17 properties make 38, which matches Level 2’s estimate. The team also checked the list against the planners’ own.

:::warn
**Ask whether any move was real before you reverse anything.** To put a real move back is corruption too.
:::

## Repair Through the Application, Not the Database

:::fig columns
{"title":"Two Ways to Correct 612 Assets","alt":"Two correction routes compared. The application or integration route applies business rules, writes audit and history, and keeps related data consistent; use it by default. The direct database route bypasses business rules, writes history only if the script does so, and can leave related data inconsistent; use it only when unavoidable, following vendor guidance and exhaustive tests.","cols":[{"title":"Application or integration","icon":"shield-check","color":"green","fit":"Use this by default.","points":[["y","Business rules are applied"],["y","Audit and history are written"],["y","Related data stays consistent"]]},{"title":"Direct database update","icon":"triangle-alert","color":"red","fit":"Only when unavoidable.","points":[["n","Business rules are bypassed"],["n","History only if scripted"],["n","Related data can break"],["-","Needs vendor guidance and full tests"]]}]}
:::

The application route sends the correct locations through a supported mechanism. Examples are an inbound integration and MxLoader, the tool by Bruno Portaluri. The team used this route for the 612 locations. The database only built the list and proved the result.

With the load still paused, the team worked in this order:

1. Build the correction from the extent list. Set aside any asset that was moved again after the load, and check it by hand.
2. Test it on a copy of production, and check it against the list.
3. Export the affected assets and work orders before the change, and have a backup.
4. Get approval from the service owner and the data owner, then apply it.
5. Run the work order query again, in case PM has created more since. Cancel every one that still has a wrong location and has not started, here 147, with a recorded reason. A quiet edit would hide what happened. Then check the next due date and counter of each PM, because the first generation may have moved them on. Generate the work orders again at the right properties.
6. Compare asset counts by property with the backup: 140 of 140 matched. Check twenty assets in the application.

Attach the evidence to the change record: the list, the survey team’s confirmation, the method and load file, the test results, the export, the approvals and the reconciliation.

**Tell the planners the same day.** They received four short sentences. These properties are affected. Do not issue next week’s planned work for them yet. Reactive work is not affected. We will confirm by 18:00 tomorrow. The confirmation arrived on time, and no maintenance was done in the wrong place.

## Make the Load Fail Safely

Five questions led from the symptom to the process:

1. Why were 612 locations wrong? The load matched the wrong properties.
2. Why? It used a partial match and took the first result.
3. Why was there no error? Unclear records had no exception route.
4. Why did nobody notice 612 moves? There was no volume limit or alert.
5. Why was the format change a surprise? Nobody had agreed notice with the owner of the survey system.

:::fig change
{"title":"From a Load That Guesses to One That Stops","alt":"Comparison of load designs. Matching changes from partial, first one wins, to exact on a normalised key within the site. Unclear records change from skipped to an exception file reviewed daily. Volume changes from no limit to a threshold that stops and alerts. Fields change from any field to only owned and audited fields. Source format changes from assumed stable to checked, stopping if unexpected. Identity changes from a shared user to one user for each interface.","left":"Fails dangerously","right":"Fails safely","rows":[["search","Partial match, first one wins","target","Exact match, one site"],["eye","Unclear records are skipped","file-text","Exception file, daily review"],["trending-up","No volume limit","octagon-alert","A limit that stops and alerts"],["pencil","Can change any field","lock","Only its own fields, audited"],["file-code","Format assumed stable","scan-search","Unexpected format stops the run"],["users","Shared generic user","user-cog","One user for each interface"]]}
:::

Monitoring changes too. Do not record only success or failure. Compare the number of changes for each field with its normal range.

One rule would have stopped this incident: **if a run would move more than 20 assets, stop and alert.** On a normal night, fewer than ten move. The load would have stopped at 02:00, and someone would have read the alert at 07:30.

Most loads write to a staging table first. Run this check before the apply step, and stop if it returns a row:

```sql
SELECT COUNT(*) AS location_changes
FROM   stage.survey_asset s
JOIN   dbo.asset a ON a.assetnum = s.assetnum AND a.siteid = s.siteid
WHERE  COALESCE(s.location, '#') <> COALESCE(a.location, '#')
HAVING COUNT(*) > 20;      -- the agreed threshold; normal nights are under 10
```

The query is for SQL SERVER, with illustrative names. If an empty location in your feed means “no change”, add `AND s.location IS NOT NULL`. Otherwise every such row counts as a move. Log the count every night, even when it passes: run the same query without the `HAVING` line. The history shows whether 20 is still the right limit.

| Action | Owner |
|---|---|
| Exact match, and a limit of 20 location changes for each run | Integration developer |
| Exception file with daily review | Data owner |
| Notice of format changes, with test data before release | Service owner |
| Audit on every field the load changes | Maximo administrator |
| Knowledge article: “who or what changed it?” | Support lead |

The support lead also keeps a five-line note: symptom, cause, extent, fix, and recommendations with owners.

Three months later, the survey system changed its format again. This time it was announced, tested with sample data and absorbed with no incident.

## Recognise the Same Pattern Elsewhere

:::fig quad
{"title":"Small Tickets With a Process Behind Them","alt":"Three invented examples of the same pattern. Units: a vehicle feed switches from miles to metres and maintenance fires too early. Keys: an HR sync loses the employee number, matches on name and date of birth and merges people. Scripts: a bulk decommissioning script uses the wrong list and closes live sites.","items":[["gauge","Units","Miles become metres; maintenance starts too early","blue"],["key","Keys","HR data matched by name merges two people","purple"],["terminal","Scripts","A tidy-up script closes live sites","coral"]]}
:::

The HR example is also a personal data incident, so involve your data protection lead at once.

:::checklist
{"title":"When a data problem arrives","items":[["message-circle-question-mark","Ask who or what made the change"],["route","Route process-made problems; do not fix them by hand"],["pencil","Raise the priority with a written reason"],["user-cog","Let the service owner decide on containment, and log it"],["scale","Measure from audit and backup, read-only, on a copy"],["users","Confirm real changes with the data owner"],["shield-check","Correct through the application, with export and approvals"],["message-circle","Tell the users in plain sentences the same day"],["octagon-alert","Change the load so that it stops when it is unsure"]]}
:::

For the wider method, read [what good Level 1 to 3 support looks like](/insights-good-level-1-to-3-support).

## Sources

Web sources were checked from 20 to 22 December 2026. The queries are illustrative. Never correct production data without testing, a backup and approval.

- [IBM, end of support for Maximo Asset Management 7.6.1.x](https://www.ibm.com/support/pages/node/6570953)
- [IBM, comparison of Extended and Sustained Support](https://www.ibm.com/support/pages/node/7008619)
- [IBM Documentation, exporting and importing data with the REST API](https://www.ibm.com/docs/SSWT9A_7.6.1.2/com.ibm.mif.doc/gp_intfrmwk/rest_api/c_export_impo_data.html)
- [IBM Community, WO Record Management discussion](https://community.ibm.com/community/user/discussion/wo-record-management)
- [Bruno Portaluri, MaximoDev blog: electronic audit and MxLoader](https://maximodev.blogspot.com/)
