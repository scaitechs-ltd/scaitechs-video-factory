# Two Moves, Not One: Maximo 7.6.1.x on ORACLE to DB2, Then Maximo Application Suite 9.2

*By Flavio Negri, Director and Chief Architect, SCAITECHS LTD*

Friday evening the system shows 18,412 open work orders. On Monday morning it shows 18,377. Over the weekend you moved the database from ORACLE to DB2 and upgraded Maximo 7.6.1 to Maximo Application Suite 9.2. Which of the two moves lost 35 work orders?

You can't tell, and neither can your test team, your DBA or IBM support. That is the case for splitting the journey into two separate moves, each proven on its own. This guide sets out the route as a programme: the support clock, seven decision gates and the evidence each one needs, the queries to run this week, how to prove step one, what step two changes, and a worked 46-week timeline.

## 1. The route in one picture

| Stage | Release | Database | What changes |
|---|---|---|---|
| Start | Maximo 7.6.1.2 or 7.6.1.3 | ORACLE | — |
| Step 0 (optional) | Maximo 7.6.1.3 | ORACLE | Fix pack only |
| Step one | Same 7.6.1.x release | DB2 | Database engine only |
| Gate: stable through a month end | | | Nothing: you observe |
| Step two | Maximo Application Suite 9.2 (Manage) | DB2 | Release, runtime, Java, identity |

**Diagram for the illustrator:** a horizontal route with three stations (ORACLE grey-red, DB2 blue, Maximo Application Suite 9.2 on DB2 blue with a container ring). A dashed diagonal shortcut from the first to the last station is struck through in red, labelled "both in one weekend". A "proof" stamp sits on the middle station.

Two reasons drive the split.

**IBM keeps the database family fixed during the upgrade.** The upgrade to Maximo Manage runs against your existing database; it does not convert an ORACLE database into a DB2 one. The engine change is a migration of its own, before or after the upgrade.

**One change at a time makes defects attributable.** If only the engine changed, a mismatch is a data or SQL-dialect problem. If only the release changed, it's an upgrade problem with vendor documentation behind it. When both change together, every defect has two suspects.

Doing the engine change *first* is almost always better: step two then becomes a plain upgrade on a database you already trust, and that is the path IBM documents most thoroughly.

## 2. The support clock

These dates set your pace. They are taken from IBM support pages (see sources) and were checked on 22 December 2026.

| Date | Event |
|---|---|
| 12 April 2022 | IBM announces end of support for Maximo Asset Management 7.6.1.x |
| 30 September 2025 | Regular base support ends |
| September 2026 | The one paid year of extended support, bought from the end of base support, runs out; only sustained support (no new fixes) can remain |
| 25 June 2026 | Maximo Application Suite 9.2 announced and available |
| April 2026 release onwards | Maximo Manage runs on Java 25 only |
| 30 April 2027 | Dual support for 7.6.1.x under the suite licence ends |

**Diagram:** a timeline strip from 2022 to 2027 with a playhead at "late December 2026". The 30 April 2027 milestone pulses amber.

### The extended-support trap

When IBM announced the end of support, it offered one year of extended support and up to five years of sustained support, for purchase. Counted from the end of base support, that one year of extended support ran out in September 2026. What can remain today is sustained support, which covers help with known problems and existing fixes, not new ones; IBM's lifecycle page gives 30 September 2030 as the last date of any support, so confirm your terms. The eligibility conditions included being current on subscription and support, being on **7.6.1.3 or later**, and showing that an upgrade roadmap to the suite was being prepared.

Two practical consequences:

1. **A system on 7.6.1.2 does not meet the stated fix pack condition.** Don't build a plan that assumes vendor support of any kind while the programme runs. Get any arrangement confirmed by IBM in writing, for your contract.
2. **The fix pack becomes a real decision.** Applying 7.6.1.3 adds a production change and a regression cycle. Skipping it may leave you without any support option. That is gate G1.

If your suite licence came through a trade-up from 7.6, read its terms for a migration deadline. That date belongs on the first slide of the plan.

## 3. Seven gates

A gate is a meeting with a recorded decision, based on evidence that exists *before* the meeting. If the evidence doesn't exist, the gate doesn't open.

**Diagram (hero):** a departure-board panel with seven rows, G1 to G7. Each row has a gate code, a one-line question and a status flap (AMBER, GO, HOLD).

| Gate | Question | Evidence required | Typical owner |
|---|---|---|---|
| G1 | Apply 7.6.1.3 first? | IBM's written position on support and upgrade source level; regression test estimate | Sponsor, on the architect's advice |
| G2 | Is DB2 really the target? | Discovery results: ORACLE licence cost, PL/SQL estate, stored-SQL counts, skills | Sponsor and architect |
| G3 | Design and sizing approved | DB2 design for step one; cluster and DB2 design for step two; sizing from measured concurrency | Architect |
| G4 | Step one rehearsal passed | Two full rehearsals on production-sized copies, timed, reconciled | Test lead and DBA |
| G5 | Step one stable through a month end | Month-end close, interfaces, PM generation and archive jobs all clean on DB2 | Business owner |
| G6 | Step two rehearsal passed | Upgrade rehearsed on a fresh DB2 production copy; customisations retested | Test lead |
| G7 | ORACLE retired | Archive strategy done; no report, interface or extract still reads ORACLE | DBA and data owner |

### G1: apply 7.6.1.3 first?

| Option | For | Against |
|---|---|---|
| Apply 7.6.1.3 on ORACLE first, then step one | Meets the published extended-support condition; step one runs on the final 7.6.1 level | One more production change, a few more weeks |
| Step one on 7.6.1.2, fix pack later on DB2 | Platform move not delayed | Two changes close together, on the platform you know least |
| Step one on 7.6.1.2, straight to step two | Fewest changes | Confirm 7.6.1.2 is an accepted upgrade source for your configuration; no support in the gap |

Our view: apply 7.6.1.3 on ORACLE first unless IBM confirms in writing that you don't need it. It keeps the one-change-at-a-time rule and removes a question that otherwise hangs over every later gate.

### G2: is DB2 really the target?

Maximo Manage supports DB2, ORACLE and SQL SERVER. ORACLE is not forced out by the suite. The reasons to move are:

- **Licence cost**, when ORACLE is a separately licensed estate.
- **Operating model:** the suite can install and run DB2 inside the cluster through operators.
- **One support stack** instead of two vendors.

Test each with numbers. If none is strong and your PL/SQL estate around Maximo is large, staying on ORACLE is a legitimate answer. That's why discovery comes before G2.

### G5: why a month end

Many defects appear only at month end: financial interfaces, long-horizon preventive maintenance generation, archive jobs, scheduled reports with larger volumes and batch integrations. Start step two before step one has survived one, and you risk discovering a database defect in the middle of an upgrade, which is the situation the two-step route exists to prevent.

## 4. Three queries to run this week

These are read-only. Run them on a copy if your change process requires it. Adjust schema names to yours.

### Query 1: where does ORACLE-specific SQL hide inside Maximo?

Maximo stores SQL as data: saved queries, relationship where clauses, conditional expressions, escalation conditions, workflow conditions and automation scripts. Any of them may use ORACLE-only syntax.

```sql
-- ORACLE, read-only. Counts candidate rows per table.
SELECT 'QUERY' AS src, COUNT(*) AS n FROM query
 WHERE UPPER(clause) LIKE '%NVL(%' OR UPPER(clause) LIKE '%SYSDATE%'
    OR UPPER(clause) LIKE '%DECODE(%' OR clause LIKE '%(+)%'
    OR UPPER(clause) LIKE '%ROWNUM%' OR UPPER(clause) LIKE '%TO_DATE(%'
UNION ALL
SELECT 'MAXRELATIONSHIP', COUNT(*) FROM maxrelationship
 WHERE UPPER(whereclause) LIKE '%NVL(%' OR UPPER(whereclause) LIKE '%SYSDATE%'
    OR UPPER(whereclause) LIKE '%DECODE(%' OR whereclause LIKE '%(+)%'
UNION ALL
SELECT 'CONDITION', COUNT(*) FROM condition
 WHERE UPPER(expression) LIKE '%NVL(%' OR UPPER(expression) LIKE '%SYSDATE%'
UNION ALL
SELECT 'ESCALATION', COUNT(*) FROM escalation
 WHERE UPPER(condition) LIKE '%NVL(%' OR UPPER(condition) LIKE '%SYSDATE%'
UNION ALL
SELECT 'AUTOSCRIPT', COUNT(*) FROM autoscript
 WHERE UPPER(source) LIKE '%SYSDATE%' OR UPPER(source) LIKE '%NVL(%';
```

The counts are a size estimate, not a verdict. With DB2's ORACLE compatibility enabled at creation time (section 5), many of these functions work as they are. The count tells you how big the test is.

### Query 2: what PL/SQL surrounds Maximo?

```sql
-- ORACLE, read-only. Replace MAXIMO with your schema owner.
SELECT object_type, COUNT(*) AS n
  FROM all_objects
 WHERE owner = 'MAXIMO'
   AND object_type IN ('PACKAGE','PACKAGE BODY','PROCEDURE','FUNCTION','TRIGGER','VIEW','MATERIALIZED VIEW')
 GROUP BY object_type
 ORDER BY n DESC;
```

Maximo's own views and triggers will appear too. Compare the list with a clean 7.6.1 installation of the same fix pack, or filter on naming conventions, to find what your DBAs added. Also list scheduler jobs (`ALL_SCHEDULER_JOBS`) and database links (`ALL_DB_LINKS`). No Maximo tool moves any of these for you. Each one needs an owner and a verdict: rewrite for DB2, replace with an automation script, cron task or report, or retire.

### Query 3: how big is it?

```sql
-- ORACLE, read-only.
SELECT ROUND(SUM(bytes)/1024/1024/1024, 1) AS gb
  FROM dba_segments
 WHERE owner = 'MAXIMO';
```

Size drives the export and load window, and so the shape of the cutover weekend. Also note the ten largest tables. In most estates these are audit, transaction and history tables, and they decide whether you archive before the move.

## 5. Step one: the same release on DB2

### Create the database the right way

DB2 has an ORACLE compatibility feature, set with the `DB2_COMPATIBILITY_VECTOR` registry variable (for example `db2set DB2_COMPATIBILITY_VECTOR=ORA`, then restart the instance). According to IBM's DB2 documentation, some parts of it, including the DATE, NUMBER and VARCHAR2 behaviours, take effect only for databases created *after* the variable is set. Set it after creating the Maximo database and those parts silently don't apply. Confirm the exact bits and their effects for your DB2 level, and record the value in the design.

### The traps that break Monday

| Trap | What happens | Prevention |
|---|---|---|
| ORACLE SQL stored as data | A saved query or relationship errors, or returns different rows | Query 1 inventory; run every flagged item on DB2 in rehearsal |
| Empty string vs NULL | ORACLE stores `''` as NULL; DB2 may not, depending on creation settings. A filter on blanks finds a different set | Decide the setting at creation; test the 20 most used filters on both systems |
| Sequences behind the data | First new record fails with a duplicate key | After the load, reset every sequence above its column maximum; script it |
| Statistics missing | Monday is slow; the optimiser guesses | Collect statistics (RUNSTATS) and rebuild indexes after the load |
| PL/SQL and jobs forgotten | Nightly extract or interface silently stops | Query 2 inventory, owner per object |
| Different software on source and target | Load fails on columns nobody touched | Same release, fix pack, add-ons and customisations on both sides |

### Moving the rows

Whether you use IBM's database migration tooling, an ETL product or your own export and load scripts, the pattern is the same:

1. Freeze: users out, cron tasks stopped, inbound integrations queued.
2. Export from ORACLE.
3. Convert data types to the DB2 equivalents agreed in the design.
4. Load in dependency order.
5. Reset sequences, rebuild indexes, collect statistics.
6. Reconcile (section 6), then smoke-test.

### The cutover weekend, hour by hour (synthetic)

| Time | Activity | Exit criterion |
|---|---|---|
| Fri 18:00 | Users out, integrations queued, final ORACLE backup | Backup verified |
| Fri 20:00 | Export starts | Export complete, row counts logged |
| Sat 06:00 | Load complete | Load logs clean |
| Sat 10:00 | Sequences, indexes, statistics, Integrity Checker | No errors |
| Sat 14:00 | Reconciliation and smoke tests | Section 6 checks pass |
| Sat 18:00 | Go or no-go | Signed by the business owner |
| Sunday | Spare day | — |

**Diagram:** a clock-face timeline with a moving hand, each hour block coloured by activity, and a go/no-go diamond at 18:00 on Saturday.

Rollback in step one is simple because ORACLE is untouched: point the application back at ORACLE, release the integration queue and investigate. Keep that option open until Monday evening at least.

## 6. Proving step one

Row counts tell you nothing vanished. They don't tell you nothing changed. Use four layers of evidence:

| Layer | What to compare | Pass criterion |
|---|---|---|
| Row counts | Every table, source vs target | Identical |
| Business totals | Open work orders by site and status; inventory value by storeroom; open PO value; asset count by status | Identical |
| Saved queries | Result counts for every public query and the top 20 by use | Identical, or explained |
| Reports | Totals of the 20 most used reports with the same parameters | Identical |

The business-totals query is deliberately plain so it runs unchanged on both engines:

```sql
SELECT siteid, status, COUNT(*) AS wos
  FROM workorder
 WHERE historyflag = 0 AND istask = 0
 GROUP BY siteid, status
 ORDER BY siteid, status;
```

Export both results and compare them cell by cell in a spreadsheet. Any difference is a defect until it's explained.

**Diagram:** a reconciliation grid (rows: work orders, assets, purchase orders, inventory; columns: the four layers). Cells start red and turn green column by column; one cell stays amber with the note "PO totals differ by 2, explained: test data".

Then hold gate G5: run production on DB2 through at least one month end before step two starts.

## 7. Step two: the upgrade on DB2

Step two is now an upgrade on a database you trust. It still changes four big things.

1. **Runtime.** Maximo moves from an application server to containers on Red Hat OpenShift, run by operators.
2. **Java.** From the April 2026 feature release onwards, Maximo Manage runs on Java 25 only, with no compatibility mode. IBM asks customers to recompile Java customisations with Java 25, upgrade conflicting libraries and test automation scripts, reports and web services. Rebuild your customisation archive from source.
3. **Identity.** Users and security move under suite-level administration. Plan user loads and single sign-on early.
4. **Encryption keys.** When Manage activates against your database, it may generate new encryption keys and re-encrypt stored secrets. Store the keys the same day. If they are lost, stored encrypted values such as endpoint passwords have to be re-entered.

Before each rehearsal:

- run the Integrity Checker until it is clean;
- confirm no configuration changes are pending (Database Configuration);
- rebuild the customisation archive for Java 25;
- stop the 7.6 servers before activation: once the schema is upgraded, that database can't serve 7.6 again;
- rehearse on a **fresh copy of DB2 production taken after G5**, never on an older copy. An older copy rehearses a system that no longer exists.

## 8. Worked example (synthetic)

An invented regional maintenance organisation runs Maximo 7.6.1.2 on ORACLE: one production instance, about 400 users, 14 integrations, 96 BIRT reports, a 600 GB database. Query 1 finds 412 flagged saved queries, 96 relationships, 38 conditions and 27 scripts. Query 2 finds 37 PL/SQL objects added by DBAs and 9 scheduler jobs.

| Phase | Weeks | Gate at the end |
|---|---|---|
| Discovery | 8 | G1, G2 |
| Fix pack 7.6.1.3 on ORACLE | 6 | — |
| Step one build and two rehearsals | 10 | G3, G4 |
| Step one live, stabilise through a month end | 6 | G5 |
| Step two build and two rehearsals | 12 | G6 |
| Hypercare and ORACLE retirement | 4 | G7 |
| **Total** | **46** | |

**Diagram:** a Gantt bar of six phases with gate diamonds on the boundaries and two "Go-Live weekend" flags.

What the discovery changed: 22 of the 37 PL/SQL objects turned out to be unused, and 9 became automation scripts or cron tasks. Of the 412 flagged queries, 380 ran unchanged on DB2 with compatibility enabled at creation; 32 needed rewriting, mostly outer-join syntax. The second rehearsal finished three hours faster than the first because the team archived five years of closed work order history first.

**The calendar problem.** Forty-six weeks is about eleven months. From late December 2026 to the end of dual support on 30 April 2027 is about four months. An organisation starting now cannot finish this route before that date. That isn't a reason to combine the moves; it's a reason to talk to IBM and the board now about the support position for the gap, and to decide G1 and G2 in January.

### Roles

| Role | Accountable for |
|---|---|
| Sponsor | G1, G2; the support conversation with IBM |
| Architect | Design, sizing, the gate evidence packs |
| DBA | Queries 1–3, the database build, sequences, statistics, rollback |
| Technical lead | Customisations, Java 25 rebuild, the customisation archive |
| Business owner | Business totals sign-off, G5 |
| Test lead | Rehearsals, reconciliation, G4 and G6 |

Where two people could claim the final word on a Go-Live, decide in writing which one has it.

## 9. Pitfalls

- **Combining both moves "to save a weekend".** You save a weekend and lose the ability to attribute defects.
- **Treating the support position as a detail.** Plans built on support that doesn't exist fail at the first incident.
- **Different software on source and target in step one.** The load fails on columns nobody touched.
- **Setting the DB2 compatibility variable after creating the database.** Parts of it don't apply.
- **Skipping discovery before G2.** PL/SQL and stored SQL surface in rehearsal, when the date is already public.
- **Starting step two before a month end on DB2.** Month-end defects arrive mid-upgrade.
- **Rehearsing step two on an old copy.** You test a system that no longer exists.
- **Losing the encryption keys after activation.** Every stored secret has to be re-entered.
- **Retiring ORACLE too early.** An extract, report or auditor still needs it. G7 needs evidence.

## 10. Checklist

**Discovery**
- [ ] Support position confirmed in writing with IBM
- [ ] Queries 1–3 run; results recorded
- [ ] Every PL/SQL object, job and database link has an owner and a verdict
- [ ] G1 and G2 decisions recorded with reasons

**Step one**
- [ ] DB2 compatibility variable set before database creation; value recorded
- [ ] Same release, fix pack, add-ons and customisations on source and target
- [ ] Sequence reset script tested
- [ ] Two timed rehearsals reconciled on four layers
- [ ] Rollback steps written and rehearsed

**Between the steps**
- [ ] Production stable on DB2 through a month end (G5)

**Step two**
- [ ] Integrity Checker clean; no pending configuration
- [ ] Customisation archive rebuilt for Java 25
- [ ] Rehearsal on a fresh DB2 copy taken after G5
- [ ] Encryption keys stored securely on the day of activation
- [ ] 7.6 servers stopped before activation

**Close**
- [ ] ORACLE archive and retirement evidence signed (G7)

## Take-away template: the two-move gate pack

A workbook we suggest building (or downloading from our website when published) before the first steering meeting:

- **Gates tab:** G1 to G7, one row each: question, evidence required, evidence link, owner, decision (GO / HOLD / AMBER), date, signature.
- **Discovery tab:** the results of Queries 1–3 pasted in, with one row per PL/SQL object, scheduler job and database link, and columns for owner and verdict (rewrite, replace, retire).
- **Reconciliation tab:** the four layers from section 6 as a grid, ORACLE value, DB2 value, difference, explanation.
- **Timeline tab:** the 46-week plan as a bar chart, with a red line for 30 April 2027 and today's date, so the calendar problem is visible on one screen.
- **Cutover tab:** the weekend timetable with exit criteria and a go/no-go sign-off box.

## Disclaimer

General information only, not professional, licensing or security advice. Examples, organisations and numbers are synthetic. SQL is illustrative: test it on a copy and confirm it for your release and database level. SCAITECHS LTD accepts no responsibility for errors in calculations, information or advice in this article, or for decisions based on it. Confirm support terms, upgrade source levels and supported database levels with IBM for your contract.

## Sources (public pages, checked 22 December 2026)

1. IBM Support, "End of Support Announcement (EOS) for Maximo 7.6.1" (modified 4 June 2024; one year of extended and up to five years of sustained support, conditions): https://www.ibm.com/support/pages/node/6570953
2. IBM Support, Maximo Asset Management 7.6.1.x end of base support and dual support note: https://www.ibm.com/support/pages/node/7116771
3. IBM Support, Maximo Asset Management 7.6.1.x lifecycle entry (last date for Extended or Sustained Support 30 September 2030): https://www.ibm.com/support/pages/node/6573081
   IBM Support, "IBM Sustained Support" (existing patches and fixes; no new defect or security fixes): https://www.ibm.com/support/pages/node/7008619
4. IBM Support, dual support under the suite licence ending 30 April 2027 (modified 8 July 2026): https://www.ibm.com/support/pages/node/7274656
5. IBM Support, "IBM Maximo Manage transition to Java 25 from Maximo Application Suite 9.2" (modified 29 April 2026): https://www.ibm.com/support/pages/node/7270573
6. IBM, "Introducing Maximo Application Suite 9.2" (25 June 2026): https://www.ibm.com/new/announcements/introducing-maximo-application-suite-9-2
7. IBM DB2 documentation, "DB2_COMPATIBILITY_VECTOR registry variable": https://www.ibm.com/docs/en/db2/11.5?topic=variables-db2-compatibility-vector
