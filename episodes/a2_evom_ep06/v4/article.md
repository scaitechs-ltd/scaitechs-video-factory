# Predict Day One: Six Queries to Run Before a Maximo 7.6.1.x to MRI Evolution Go-Live

*Maximo to MRI Evolution migration series · Flavio Negri, SCAITECHS LTD*

At 07:40 on the first Monday after Go-Live, the help desk of a leisure-centre chain opened MRI Evolution and found 3,400 overdue planned-maintenance tasks. The weekend's first scheduling run had done exactly what it was told. Hundreds of schedules had been overdue in Maximo for months: pool-plant checks actually done on paper, gym-equipment inspections for kit sold two years earlier, a block of water-hygiene tasks whose last-done date had never been recorded. Maximo had lived with them quietly. The new system turned each one into a live, overdue task, on every engineer's mobile list and on the customer self-service portal, where compliance suddenly looked catastrophic.

Nothing in the migration had failed. Every ledger equation closed. The data was migrated faithfully, and that was the problem.

Day-one failures like this are predictable. Each one leaves a fingerprint in the source that a short query can find weeks before cut-over. This article gives six of those queries, what each predicts, and what to do with the result. It deliberately does not repeat the scope, mapping, architecture or reconciliation methods covered elsewhere in the series; it is the pre-flight check that sits on top of them.

All organisations and numbers are synthetic. MRI Software is not affiliated with SCAITECHS LTD. Queries use SQL SERVER syntax on a restored copy of the source; adapt for DB2 or ORACLE.

---

## 1. Why day one is different from every dry run

Dry runs prove that data arrives. They rarely prove what the target **does** with it once live processes start: schedulers generate work, service-level clocks tick, mobile devices sync, portals publish, people search. Most day-one incidents are the target's correct behaviour applied to data that was "fine" in Maximo because Maximo's processes had worked around it for years.

So the question for each query is not "is this data wrong?" but "what will the new system do with it on Monday morning?"

| # | Query | Predicts | Who decides |
|---|---|---|---|
| 1 | Overdue and odd-frequency schedules | A flood of overdue PPM tasks | Planning lead |
| 2 | Zombie help-desk calls | Instant service-level breaches | Help-desk lead |
| 3 | Probable duplicate buildings | Calls logged against the wrong building | Estates data owner |
| 4 | Characters that won't survive a round trip | Garbled names, rejected rows | Migration lead |
| 5 | Codes a spreadsheet will damage | Lost leading zeros, dates, scientific notation | Migration lead and data owners |
| 6 | Text longer than the target allows | Silent truncation of instructions | Planning lead and data owners |

## 2. Query 1: overdue and odd-frequency schedules

```sql
SELECT 'EM-01 PPM flood risk' AS result_set, pm.siteid,
       COUNT(*) AS active_schedules,
       SUM(CASE WHEN pm.nextdate < DATEADD(day, -30, GETDATE()) THEN 1 ELSE 0 END) AS overdue_30d_plus,
       SUM(CASE WHEN pm.nextdate IS NULL THEN 1 ELSE 0 END)                       AS no_next_date,
       SUM(CASE WHEN pm.laststartdate IS NULL AND pm.lastcompdate IS NULL
                THEN 1 ELSE 0 END)                                                AS never_run,
       SUM(CASE WHEN pm.frequnit = 'WEEKS' AND pm.frequency IN (3, 6, 12)
                THEN 1 ELSE 0 END)                                                AS suspicious_weeks
FROM pm
WHERE EXISTS (SELECT 1 FROM synonymdomain s          -- internal value, not the label
              WHERE s.domainid = 'PMSTATUS' AND s.value = pm.status AND s.maxvalue = 'ACTIVE')
GROUP BY pm.siteid
ORDER BY overdue_30d_plus DESC;
```

**What it predicts.** Every active schedule overdue in Maximo becomes an overdue task in the target on its first generation run. "Never run" schedules often mean the work happens elsewhere, or not at all. A frequency of 3, 6 or 12 **weeks** deserves a second look: in many estates it is a quarterly, six-monthly or annual task keyed with the wrong unit. Compare with the SFG20 schedule the task should follow.

**What to do.** With the planning lead, give each overdue schedule one of three treatments, recorded as a numbered rule:

| Treatment | When | Effect |
|---|---|---|
| Reset | Work is being done; the last-done date was not recorded | Load with an evidenced last-done date; next due date follows |
| One catch-up task | Work genuinely overdue and needed | One task with a realistic target date, not the whole backlog |
| Retire | Asset gone or schedule obsolete | Excluded by rule; archived |

For statutory schedules (SFG20 marks them red), a reset needs evidence that the work was done. Without it, the honest outcome is a catch-up task and a compliance conversation **before** Go-Live.

In the leisure-centre chain, this query six weeks earlier would have shown about 3,400 schedules overdue by more than 30 days, roughly 900 of them never run. The planning review takes about two days. The Monday incident took three weeks to clear.

*Illustrator: a Go-Live week calendar. On Monday a stack of task cards rains down and buries a help-desk icon. Rewind: the same cards sort into three trays (reset, catch-up, retire); Monday now shows a neat pile of forty.*

## 3. Query 2: zombie help-desk calls

```sql
SELECT 'EM-02 Zombie calls' AS result_set, t.siteid, t.ticketid, t.status, t.reportdate,
       MAX(wl.createdate) AS last_activity
FROM ticket t
LEFT JOIN worklog wl ON wl.recordkey = t.ticketid AND wl.class = 'SR'
WHERE t.class = 'SR' AND t.historyflag = 0
  AND t.reportdate < DATEADD(day, -90, GETDATE())
GROUP BY t.siteid, t.ticketid, t.status, t.reportdate
HAVING MAX(wl.createdate) IS NULL OR MAX(wl.createdate) < DATEADD(day, -60, GETDATE());
```

**What it predicts.** Calls "open" for months with no activity are usually finished work nobody closed. Migrate them with their original dates (as you must, for honest service-level reporting) and they appear on day one as breached, on dashboards and portals that managers and customers can see.

Ninety and sixty days are starting points, not rules. Tune them to your service levels: an estate with planned project work may have legitimate calls open for months. The query produces a list for a person to review; it never closes anything by itself.

**What to do.** Before the freeze, the help-desk lead runs a close-out campaign on the list: close what is done, re-prioritise what is real. What remains migrates with its true dates and a line in the Go-Live briefing, so nobody is surprised by the breach count.

In the leisure-centre chain the zombie list held about 600 calls: 450 were finished work, closed in two afternoons; 90 were real and were re-prioritised; 60 duplicated other calls. Without the campaign all 600 would have opened on Monday as breaches. A close-out campaign often shrinks the open-call migration by a third or more, and every call you do not migrate is one fewer chance of a wrong date, priority or building.

## 4. Query 3: probable duplicate buildings

```sql
-- Same normalised name within an organisation, different codes, both with the BUILDING role
SELECT 'EM-03 Probable duplicate buildings' AS result_set, l.orgid,
       UPPER(LTRIM(RTRIM(l.description))) AS norm_name,
       COUNT(*) AS codes,
       STRING_AGG(CONCAT(l.siteid, '/', l.location, ' @', COALESCE(l.saddresscode, '-')), ', ') AS candidates
FROM locations l
JOIN map.location_role r ON r.siteid = l.siteid AND r.location = l.location AND r.role = 'BUILDING'
GROUP BY l.orgid, UPPER(LTRIM(RTRIM(l.description)))
HAVING COUNT(*) > 1;
```

Maximo has no built-in "building" type; buildings are identified by your location role table (see the mapping episode), a classification or a naming convention. Where service addresses are populated, show them alongside to help the owner decide.

**What it predicts.** Two records for one real building, often from two teams or an acquisition. In the target half the assets sit under one and half under the other; the help desk logs a call against whichever comes first in the search list, and the engineer goes to the wrong plant room.

**What to do.** The order matters:

1. The estates owner chooses the surviving code.
2. The other code is recorded as an alias against the survivor's legacy reference, so anyone searching for the old code still finds the building.
3. Every asset, schedule and open call that pointed at the old code is re-pointed in the mapping tables **before** the load, never patched in the target afterwards.

```sql
-- Records still pointing at a code that has been merged away (expected after step 3: no rows)
SELECT 'ASSET' AS object_name, a.siteid, a.assetnum AS record, m.old_location
FROM asset a JOIN map.building_merge m ON m.siteid = a.siteid AND m.old_location = a.location
UNION ALL
SELECT 'OPEN CALL', t.siteid, t.ticketid, m.old_location
FROM ticket t JOIN map.building_merge m ON m.siteid = t.siteid AND m.old_location = t.location
WHERE t.class = 'SR' AND t.historyflag = 0;
```

`map.building_merge` (site, old location, surviving location, decided by, date) is the table the estates owner signs. Add PMs and in-scope work orders to the union the same way. If assets sit in rooms below the merged building, the nearest-building query from the mapping episode re-files them automatically once the role table changes.

## 5. Query 4: characters that won't survive a round trip

```sql
SELECT 'EM-04 Risky characters' AS result_set, w.siteid, w.wonum, w.description
FROM workorder w
JOIN recon.v_wo_bucket b ON b.siteid = w.siteid AND b.wonum = w.wonum AND b.bucket = 'IN-SCOPE'
WHERE w.description LIKE '%[^ -~]%' COLLATE Latin1_General_BIN
   OR CHARINDEX(CHAR(9),  w.description) > 0
   OR CHARINDEX(CHAR(10), w.description) > 0
   OR CHARINDEX(CHAR(13), w.description) > 0;
```

`recon.v_wo_bucket` is the bucket view from the reconciliation episode (built with an outer join, so it loses nothing).

**What it predicts.** Accented names, £ and € signs, curly quotes pasted from email, tabs and line breaks. Valid in the source; broken when a template file is saved in the wrong encoding, when a CSV parser meets an unexpected line break, or when a tab shifts every column to the right.

**What to do.** Agree one file encoding (UTF-8 is usual; confirm what the target's import accepts), quote every text field, replace tabs, decide per field whether line breaks are kept or flattened. Then round-trip these exact records through a dry run and compare fingerprints. They are your best test cases because they are the most likely to break: put twenty of them into every dry run on purpose, and check them by eye in the target as well as by hash.

## 6. Query 5: codes a spreadsheet will damage

```sql
SELECT 'EM-05 Codes at risk' AS result_set, 'ASSET' AS object_name, a.siteid, a.assetnum AS code,
       CASE WHEN a.assetnum LIKE '0%'                                      THEN 'Leading zero'
            WHEN a.assetnum NOT LIKE '%[^0-9]%' AND LEN(a.assetnum) > 15   THEN 'Long number'
            WHEN a.assetnum LIKE '%[0-9]E[0-9]%'                           THEN 'Looks like scientific notation'
            WHEN a.assetnum LIKE '[0-9]%-%-%' OR a.assetnum LIKE '[0-9]%/%/%' THEN 'Looks like a date'
       END AS risk
FROM asset a
WHERE a.assetnum LIKE '0%'
   OR (a.assetnum NOT LIKE '%[^0-9]%' AND LEN(a.assetnum) > 15)
   OR a.assetnum LIKE '%[0-9]E[0-9]%'
   OR a.assetnum LIKE '[0-9]%-%-%' OR a.assetnum LIKE '[0-9]%/%/%';
```

Run the same pattern on locations, items, GL accounts and supplier codes.

**What it predicts.** Somebody will open a template file in a spreadsheet "just to check". Asset `00412` becomes `412`. Code `3E10` becomes thirty billion. `12-10-07` becomes a date. Save, upload, and the legacy reference no longer matches anything.

**What to do.** Never open load files in a spreadsheet; review them in a text viewer or by query. If business users must review in a spreadsheet, give them a copy generated with every column typed as text, and never load the reviewed copy back.

## 7. Query 6: text longer than the target allows

```sql
-- Replace 255 with the length of the target field agreed for your release
SELECT 'EM-06 Truncation risk' AS result_set, ld.ldownertable,
       COUNT(*) AS over_limit, MAX(LEN(ld.ldtext)) AS longest
FROM longdescription ld
JOIN workorder w ON w.workorderid = ld.ldkey AND ld.ldownertable = 'WORKORDER'
JOIN recon.v_wo_bucket b ON b.siteid = w.siteid AND b.wonum = w.wonum AND b.bucket = 'IN-SCOPE'
WHERE LEN(ld.ldtext) > 255
GROUP BY ld.ldownertable;
```

Repeat for job plans and job tasks: task instructions are where long text matters most. Two cautions. Maximo 7.6 long descriptions are usually stored as rich text, so `LEN` counts HTML markup as well as words; strip tags (or compare plain-text exports) before deciding what is over the limit. And if `LDTEXT` is a legacy `NTEXT` column on your installation, cast it to `NVARCHAR(MAX)` before using `LEN`.

The quickest way to learn the real limit is empirical: load one test record with a deliberately long text into the target's test environment, export it back, and measure what survived. Ten minutes, and it beats any assumption.

**What it predicts.** If the target field is shorter than the source text, an import rejects the row or truncates silently. Silent truncation of a safety instruction ("isolate at panel B before…") is the worst outcome in this list.

**What to do.** Confirm target field lengths with MRI for your release. Move over-length text to an attached document or a field that takes it, log every case, and never truncate instructions without the planning lead's sign-off.

## 8. From results to a day-one plan

| Result | Becomes |
|---|---|
| Schedules sorted into reset, catch-up, retire | Numbered rules; a realistic first-week PPM load |
| Zombie calls closed or re-prioritised | A smaller, honest open-call list; a Go-Live briefing |
| Duplicate buildings merged | Role-table changes; aliases recorded |
| Risky characters and spreadsheet codes | A file-handling standard; round-trip test cases |
| Long text | Field-length decisions; attachment rules |

Then rehearse day one itself, once, in test, after the final dry run: run the first PPM generation, open the help desk's main views, sync one engineer's device, open the self-service portal. Count what appears. If any number surprises the people who will see it on Monday, you have found your incident a week early.

### 8.1 Triage for what remains

| Severity | Definition | Example | Response |
|---|---|---|---|
| Blocking | A business process cannot run | Calls cannot be logged against a building | Fix before Go-Live or roll back |
| Major | Runs, with significant manual work | 400 catch-up tasks need manual planning | Fix in week one; named owner |
| Minor | Cosmetic or rare | Curly quotes shown as symbols in old notes | Backlog |


### 8.2 The day-one rehearsal script

Run it once in the test environment, after the final dry run and before the go/no-go meeting. Give each step an owner and write down the number that appears.

| Step | Owner | What to record | Surprise threshold |
|---|---|---|---|
| Run the first PPM generation for the Go-Live week | Planning lead | Tasks generated, overdue on creation | Any overdue task not on the catch-up list |
| Open the help desk's main queues | Help-desk lead | Open calls, breached calls, unassigned calls | Breaches not in the Go-Live briefing |
| Sync one engineer's device per trade | Mobile lead | Tasks on device, sync time | A list longer than a working week |
| Open the self-service portal as an ordinary user | Customer-service lead | Compliance figures shown | Any figure nobody has been warned about |
| Search for ten buildings by name | Help-desk lead | Results per search | Two results for one building |
| Open ten task instructions with long text | Planning lead | Text complete or cut | Any instruction cut short |

The rehearsal takes half a day. It is the only test in the programme that looks at the system the way its users will on Monday morning, which is why it finds things no reconciliation query can.

## 9. Lessons

1. The data can be right and day one still fail. Test behaviour, not only content.
2. Maximo's quiet workarounds become the target's loud defaults.
3. Analysts find; owners decide. Every query has a business owner.
4. Run them at least six weeks before cut-over, because owners need time.
5. Rehearse the first Monday, not only the weekend.
6. Brief centre managers and the board before Go-Live on any number they will see that looks worse than last month. A breach you announced is a plan; a breach they discover is an incident.

## 10. Checklist

- [ ] Six queries run on a restored copy; results with named owners.
- [ ] Overdue schedules treated as reset, catch-up or retire; statutory evidence checked.
- [ ] Frequency units reviewed against SFG20 references.
- [ ] Zombie-call close-out done before the freeze.
- [ ] Duplicate buildings merged, aliases recorded.
- [ ] File encoding, quoting and spreadsheet rules written and enforced.
- [ ] Target field lengths confirmed; long text handled.
- [ ] Day one rehearsed in test: PPM generation, help-desk views, mobile, portal.

## 11. Template to download: the day-one readiness sheet

A one-workbook kit: one tab per query (EM-01 to EM-06) with the SQL, the result count per site, the owner who decides and the decision (reset, catch-up, retire; close, re-prioritise, migrate; merge; fix encoding; re-type; move text); the day-one rehearsal script from section 8.2 with a column for the number observed and the name of the person who will see it first on Monday; and a triage log (blocking, major, minor) with owner and target date. Start it six weeks before cut-over.

## 12. Questions we hear

**Do these queries replace the reconciliation checks?** No. Reconciliation proves the data arrived intact; these queries predict how the live system will behave with it. You need both.

**When is too late to run them?** Any time after the last dry run. Owners need weeks, not days, to decide on thousands of schedules or calls.

**What if the target field lengths are not published?** Measure them: load one deliberately long record into test, export it back, and see what survived.

## Sources (public pages)

- SFG20, what SFG20 is (statutory and criticality colours): https://www.sfg20.co.uk/what-is-sfg20
- Buildings.com, "Why CMMS implementations fail" (6 March 2026): https://www.buildings.com/smart-buildings/software-technology/article/55362029/
- Expansive FM, "7 reasons why CAFM implementations fail" (8 August 2026): https://www.expansivefm.com/latest/7-reasons-why-cafm-implementations-fail
- Panorama Consulting, ERP hypercare checklist: https://www.panorama-consulting.com/erp-hypercare-checklist/
- MRI Evolution, G-Cloud 15 service definition: https://assets.applytosupply.digitalmarketplace.service.gov.uk/g-cloud-15/documents/709203/231765895062207-service-definition-document-2026-01-27-1906.pdf

## Disclaimer

General guidance based on public documentation and synthetic examples. SQL is illustrative: test on a copy of your own system and confirm table names, field lengths and syntax for your release. SCAITECHS LTD accepts no responsibility for errors in calculations, information or advice, or for decisions taken on the basis of this material. MRI Software is not affiliated with SCAITECHS LTD. IBM and Maximo are trademarks of IBM; SFG20 is a trademark of its owner.
