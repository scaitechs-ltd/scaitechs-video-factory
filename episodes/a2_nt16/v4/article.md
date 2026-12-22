# Ask the Database First: Reading an Inherited Maximo Through MAXOBJECT, MAXATTRIBUTE, MAXRELATIONSHIP, QUERY and ACTION

*By Flavio Negri, Director and Chief Architect, SCAITECHS LTD*

You've inherited a Maximo: ten years old, several support teams, documentation last updated long ago. Before you fix or plan anything, ask the database what it is. One read-only query against MAXATTRIBUTE can tell you, in under a second, that the system holds 211 fields IBM never shipped. In the synthetic example in this guide, nobody at the handover meeting had mentioned them.

Maximo describes itself in its own metadata tables. Five of them answer five questions:

| Question | Table | One row per |
|---|---|---|
| What exists? | MAXOBJECT (and MAXOBJECTCFG) | Business object |
| What does each object hold? | MAXATTRIBUTE (and MAXATTRIBUTECFG) | Attribute |
| How is it connected? | MAXRELATIONSHIP | Named relationship |
| What do people look for? | QUERY | Saved query |
| What does it do on its own? | ACTION (with ACTIONGROUP) | Action |

This guide gives the queries, how to read the answers, a master-data snapshot, a gathering workbook and a ten-day plan. Column names are those of Maximo 7.6.1.x; most are unchanged in Maximo Manage 9.2, but check them in Database Configuration on your release before relying on any script.

**Diagram for the illustrator (hero):** "the database interview": five question cards, each pointing at a database cylinder; each answer arrives as a small result grid, never as bullets.

## 1. Ground rules

1. **Read-only account**, never an administrator login.
2. **A copy of production** if possible: some queries scan large tables.
3. **Every query saved with the date it ran**, so numbers can be reproduced.
4. **One workbook** for all results.
5. **No personal data:** counts and structures, not names. Where an owner column holds user IDs, report their status, not who they are.

Why metadata first? The data tells you what happened; the metadata tells you what the system was built to do, and what people later tried to make it do. Read the blueprint before counting bricks.

## 2. What exists? (MAXOBJECT)

```sql
SELECT persistent, userdefined, isview, COUNT(*) AS objects
  FROM maxobject
 GROUP BY persistent, userdefined, isview
 ORDER BY persistent DESC, userdefined DESC;
```

- **Persistent** objects are tables (or views when `isview` is set).
- **Non-persistent** objects exist in memory only, typically behind dialogs.
- **User-defined** objects were created by someone at your organisation, not shipped by IBM.

List the user-defined ones with their table names:

```sql
SELECT objectname, entityname, description, persistent
  FROM maxobject
 WHERE userdefined = 1
 ORDER BY objectname;
```

### Real sizes from the catalogue, not COUNT(*)

Counting every table with `COUNT(*)` is slow on 1,400 tables. The database catalogue keeps estimates from statistics. Note the statistics date: the numbers are only as fresh as the last run.

```sql
-- DB2 (CARD = -1 when statistics were never collected)
SELECT o.objectname, o.userdefined, t.card AS row_estimate, t.stats_time
  FROM maxobject o
  JOIN syscat.tables t ON t.tabname = o.entityname AND t.tabschema = 'MAXIMO'
 WHERE o.persistent = 1
 ORDER BY t.card DESC;

-- ORACLE
SELECT o.objectname, o.userdefined, t.num_rows AS row_estimate, t.last_analyzed
  FROM maxobject o
  JOIN all_tables t ON t.table_name = o.entityname AND t.owner = 'MAXIMO'
 WHERE o.persistent = 1
 ORDER BY t.num_rows DESC NULLS LAST;

-- SQL SERVER (actual counts from partition statistics)
SELECT o.objectname, o.userdefined, SUM(p.row_count) AS row_count
  FROM maxobject o
  JOIN sys.tables t ON t.name = o.entityname
  JOIN sys.dm_db_partition_stats p ON p.object_id = t.object_id AND p.index_id IN (0, 1)
 WHERE o.persistent = 1
 GROUP BY o.objectname, o.userdefined
 ORDER BY row_count DESC;
```

Replace `MAXIMO` with your schema owner. Every table is now labelled standard or custom, with its size.

**Synthetic result:** 37 user-defined objects; 9 empty; one custom table of 4.1 million rows whose purpose nobody at the handover could explain.

### Pending changes nobody applied

MAXOBJECTCFG holds the definitions as edited in Database Configuration. If a row is flagged as changed, someone started a change and never applied it:

```sql
SELECT objectname, changed
  FROM maxobjectcfg
 WHERE changed <> 'N'
 ORDER BY objectname;
```

Record who started it and why before anything else. Apply or discard it in a test system first: in the worked example below, one pending change would have dropped a column a report still used.

## 3. What does each object hold? (MAXATTRIBUTE)

Each row describes an attribute: type (MAXTYPE), length, required flag, domain, default value, field class, and whether it is user-defined.

### Custom fields on standard objects

```sql
SELECT objectname, COUNT(*) AS custom_fields
  FROM maxattribute
 WHERE userdefined = 1 AND persistent = 1
   AND objectname IN (SELECT objectname FROM maxobject WHERE userdefined = 0)
 GROUP BY objectname
 ORDER BY custom_fields DESC;
```

Objects that share a table, such as WORKORDER and WOACTIVITY, can list the same field twice: count it once.

### Are they used?

For each custom field, count how many rows hold a value. Generate the statements from the metadata:

```sql
-- ORACLE/DB2 form; SQL SERVER uses + for concatenation
SELECT 'SELECT ''' || objectname || '.' || attributename || ''' AS fld, COUNT(*) AS total, COUNT('
       || columnname || ') AS filled FROM ' || entityname || ' UNION ALL'
  FROM maxattribute
 WHERE userdefined = 1 AND persistent = 1
   AND objectname IN (SELECT objectname FROM maxobject WHERE userdefined = 0);
```

Run the output (removing the last `UNION ALL`). **Synthetic result:** of 211 custom fields, 64 are filled in more than half of the rows, 97 in under 5%, and 50 have never been filled. That is a requirements conversation with evidence on the table.

### Signals of data quality in the metadata

| Signal | What it usually means | Follow-up query |
|---|---|---|
| Required, with a default value | Users never really chose the value | Distribution of values: one dominant value? |
| Short length on a description field | Truncated history | Count values at maximum length |
| Coded field with no domain | Free text pretending to be a code | Distinct values and their counts |
| Same field in several custom objects | A design that grew without a model | Compare definitions |
| Field class on a custom attribute | Logic hidden in Java | Add to the customisation register |

### Domains

Gather the domains too (MAXDOMAIN with ALNDOMAIN, NUMERICDOMAIN, SYNONYMDOMAIN, MAXTABLEDOMAIN and CROSSOVERDOMAIN). **Synonym domains matter most**: two sites can use different names for the same internal status value, and every report and integration must know which is which.

```sql
SELECT domainid, maxvalue, value, description, siteid, orgid, defaults
  FROM synonymdomain
 ORDER BY domainid, maxvalue, value;
```

## 4. How is it connected? (MAXRELATIONSHIP)

A relationship has a parent object, a child object and a where clause. Screens, reports, conditions and scripts reach related records through it.

```sql
SELECT parent, name, child, cardinality, whereclause
  FROM maxrelationship
 ORDER BY parent, name;
```

Classify each as standard, standard but modified, or custom by comparing with a clean installation of the same release and fix pack. Naming conventions help but are not reliable.

### Reading a where clause

```sql
-- Relationship on LOCATIONS -> WORKORDER (illustrative)
siteid = :siteid
and location = :location
and historyflag = 0
and status not in (select value from synonymdomain
                    where domainid = 'WOSTATUS' and maxvalue = 'CAN')
```

- Words prefixed with a colon (`:siteid`, `:location`) are **bind variables** filled from the parent record.
- Read as: open work orders on the same site and location, excluding any status whose internal value is CAN, whatever each site calls it.
- Note what it **leaves out**: history records and cancelled work. When users say "the system doesn't show those", a where clause is usually why.

Flag database-specific SQL in where clauses (`NVL`, `SYSDATE`, `ISNULL`, `GETDATE`, outer-join `(+)`): it breaks if the database engine ever changes.

## 5. What do people look for? (QUERY)

```sql
SELECT q.app, q.clausename, q.description, q.ispublic, q.owner, u.status AS owner_status
  FROM query q
  LEFT JOIN maxuser u ON u.userid = q.owner
 ORDER BY q.ispublic DESC, q.app, q.clausename;
```

**Synthetic result:** 1,840 saved queries: 212 public, 1,093 private with active owners, 535 owned by people who have left.

- Queries owned by leavers are archive candidates, after a look at the public ones.
- **Public queries are requirements in disguise.** "Priority 1 jobs on statutory assets older than seven days" is a rule someone needed enough to save. In any migration or redesign, each one needs a home: a query, a report, a dashboard, or a recorded decision that it's no longer needed.
- **Default queries** decide what users see when an application opens, and so shape their sense of normal. List them per application and per group.

Reading the public clauses, sorted by application, takes an afternoon and is the fastest education in how the organisation really works.

## 6. What does it do on its own? (ACTION)

```sql
SELECT type, COUNT(*) AS actions
  FROM action
 GROUP BY type
 ORDER BY actions DESC;

-- members of group actions
SELECT action AS group_action, member, sequence
  FROM actiongroup
 ORDER BY action, sequence;

-- actions called from workflow
SELECT DISTINCT a.action, a.type, a.value
  FROM action a
  JOIN wfaction w ON w.action = a.action;
```

Action types include setting a value, changing status, running an application action, calling a custom class and running a group of actions. Escalations (through their escalation points) and workflows call them.

Each action is a change nobody types. Trace each one back to what calls it and forward to what it changes. In a handover, these are what surprise the new team: statuses that change overnight, values that rewrite themselves, emails no one admits to sending.

- An action nothing calls is a retirement candidate.
- An action that calls a custom class goes on the customisation register.
- Look at communication templates the same way: which escalation or workflow sends each one, to whom, and whether anyone has acted on one in the last year.

## 7. Master data at a glance

| Object | Count | Active | Newest record | Why it matters |
|---|---|---|---|---|
| Sites and organisations | 6 | 6 | — | Scope of everything else |
| Locations | 18,400 | 17,900 | Last week | Hierarchy health |
| Assets | 52,300 | 47,100 | Yesterday | Register size |
| Items | 9,800 | 7,200 | Last month | Inventory scope |
| Persons and labour | 1,240 | 860 | Last week | Users, crafts, rates |
| Job plans | 2,150 | 1,620 | Last quarter | PM quality |
| PMs | 6,480 | 5,900 | Last month | Work generation |

(Synthetic.) Ratios reveal as much as counts. Check active PMs that point at inactive assets:

```sql
SELECT COUNT(*) AS active_pms_on_inactive_assets
  FROM pm p
  JOIN asset a ON a.assetnum = p.assetnum AND a.siteid = p.siteid
 WHERE p.status = 'ACTIVE'
   AND a.status IN (SELECT value FROM synonymdomain
                     WHERE domainid = 'LOCASSETSTATUS' AND maxvalue = 'DECOMMISSIONED');
```

And check the location hierarchy: locations with no parent in any hierarchy, and hierarchies with a single level. Orphaned locations mean assets nobody can find from the top of a site, and totals that silently leave them out.

```sql
-- Locations that sit in no hierarchy at all (read-only)
SELECT l.siteid, COUNT(*) AS locations_outside_any_hierarchy
  FROM locations l
 WHERE NOT EXISTS (SELECT 1 FROM lochierarchy h
                    WHERE h.location = l.location AND h.siteid = l.siteid)
 GROUP BY l.siteid;
```

### Two more quick checks

**Open work on decommissioned assets.** Work raised against assets the register says are gone means the status model isn't trusted on the floor, or the register is wrong. Either is a finding.

```sql
SELECT w.siteid, COUNT(*) AS open_wo_on_decommissioned_assets
  FROM workorder w
  JOIN asset a ON a.assetnum = w.assetnum AND a.siteid = w.siteid
 WHERE w.historyflag = 0 AND w.istask = 0
   AND a.status IN (SELECT value FROM synonymdomain
                     WHERE domainid = 'LOCASSETSTATUS' AND maxvalue = 'DECOMMISSIONED')
 GROUP BY w.siteid;
```

**Newest record in each custom table.** Generate one statement per user-defined persistent object that has a change or create date, run the output, and sort by the newest date. A table whose newest row is years old is either finished (a one-off import) or abandoned (a module somebody stopped using). Ask which in the handover meeting.

```sql
-- ORACLE/DB2 form; generates statements, reads nothing itself
SELECT 'SELECT ''' || o.objectname || ''' AS obj, MAX(' || a.columnname || ') AS newest FROM '
       || o.entityname || ' UNION ALL'
  FROM maxobject o
  JOIN maxattribute a ON a.objectname = o.objectname
 WHERE o.userdefined = 1 AND o.persistent = 1
   AND a.attributename IN ('CHANGEDATE', 'CREATEDATE');
```

Column names vary between custom objects; tables without either date need a judgement call, or the highest unique ID compared between two dates.

## 8. The gathering workbook

| Tab | Content |
|---|---|
| Cover | System, release and fix pack, database, date, who ran what, account used |
| Objects | MAXOBJECT inventory with catalogue sizes; pending changes |
| Attributes | Custom fields with fill rates; metadata quality signals; domains |
| Relationships | Classified list; flagged database-specific SQL |
| Queries | Public and default queries; owner status |
| Actions | By type; callers; custom classes |
| Master data | The snapshot above; hierarchy checks |
| Findings | Numbered findings, each with evidence, owner and proposed action |
| Queries used | Every SQL statement, dated |

A findings line should stand on its own when forwarded. For example:

| # | Finding | Evidence | Owner | Proposed action | Decide by |
|---|---|---|---|---|---|
| F-07 | 412 active PMs point at decommissioned assets | PM and asset query in section 7, run on day 8, result attached | Planning lead | Suspend after a planner review of a sample of 20 | Day 15 |
| F-11 | 3 configuration changes pending in Database Configuration | MAXOBJECTCFG query, day 3 | System administrator | Apply in test first; check dependent reports | Day 12 |

**Diagram:** a workbook with nine tabs sliding in; each tab fills from a console.

## 9. A ten-day plan

| Days | Activity |
|---|---|
| 1–2 | Access, ground rules, copy of production if available |
| 3–4 | Objects and attributes, including fill rates |
| 5 | Relationships |
| 6 | Queries |
| 7 | Actions, escalations, workflow callers, templates |
| 8 | Master data snapshot and hierarchy checks |
| 9–10 | Findings written and walked through with the system owner |

### No database access?

Use slower doors. Database Configuration shows objects and attributes on screen. The REST API can export most of these tables given a user with suitable object-structure permissions. A spreadsheet loader in query mode, such as MxLoader (the free tool by Bruno Portaluri), can pull them too. The questions stay the same.

## 10. Worked example (synthetic)

A new team takes over the support of an organisation's Maximo with two weeks of handover. Ten days of questions produced:

| Finding | Action | Result |
|---|---|---|
| 211 custom fields, 50 never filled | Hidden, then retired after a quarter | No complaints |
| 3 pending configuration changes | Applied in a test system first | One would have dropped a column used by a report |
| 535 saved queries owned by leavers | Archived after reading the public ones | Cleaner lists for users |
| 8 actions calling undocumented custom classes | Added to the customisation register | Owners named |
| 412 active PMs on inactive assets | Suspended | About 1,000 unworkable work orders a year avoided |

On day eleven the team had a plan built on evidence rather than on the handover slides.

Present the findings as decisions for the system owner, not as criticism of whoever built the system: most of what you find was a reasonable answer to a problem at the time.

## 11. Pitfalls

- Starting with the data, not the metadata.
- `COUNT(*)` on every table on a live system.
- Trusting naming conventions to identify customisations.
- Reading screens but not where clauses.
- Archiving queries without reading the public ones.
- Ignoring actions because "nobody runs them": the system does.
- Collecting personal data you don't need.

## 12. Checklist

- [ ] Read-only access agreed; copy of production requested
- [ ] MAXOBJECT inventory with catalogue sizes; user-defined objects listed
- [ ] Pending configuration changes recorded with owner and reason
- [ ] Custom attributes with fill rates; metadata quality signals followed up
- [ ] Domains and synonyms gathered
- [ ] Relationships classified; database-specific SQL flagged
- [ ] Saved and default queries listed with owner status; public ones read
- [ ] Actions by type, caller and custom class; templates traced
- [ ] Master data snapshot and hierarchy checks
- [ ] Workbook complete; findings walked through with the system owner

## Take-away template: the gathering workbook

Suggested structure (we plan to publish a blank copy on our website):

| Tab | Content |
|---|---|
| Cover | System, release and fix pack, database, date, who ran which query, read-only account used |
| 1 Objects | MAXOBJECT summary and user-defined list with catalogue row estimates and statistics date |
| 2 Attributes | Custom fields per object, fill rates, data-quality signals |
| 3 Relationships | Custom and modified where clauses, with database-specific functions flagged |
| 4 Queries | Public queries by application, owner status (active or left), default queries |
| 5 Actions | Each action, what calls it, what it changes, custom classes flagged |
| Master data | Counts, active counts, newest record date, the ratio checks |
| Findings | Numbered finding, evidence, owner, decision, due date |

Paste each query from this article into the tab it feeds, with the date it was run.

## Disclaimer

General information only, not professional advice. SQL is illustrative and read-only: confirm table and column names and status values for your release, and run it on a copy where you can. Examples and numbers are synthetic. SCAITECHS LTD accepts no responsibility for errors in calculations, information or advice in this article, or for decisions based on it.

## Sources (public pages, checked 22 December 2026)

1. IBM DB2 documentation, "SYSCAT.TABLES catalog view": https://www.ibm.com/docs/en/db2/11.5?topic=views-syscattables
2. ORACLE Database Reference, "ALL_TABLES": https://docs.oracle.com/en/database/oracle/oracle-database/19/refrn/ALL_TABLES.html
3. Microsoft Learn, "sys.dm_db_partition_stats (Transact-SQL)": https://learn.microsoft.com/en-us/sql/relational-databases/system-dynamic-management-views/sys-dm-db-partition-stats-transact-sql
4. Bruno Portaluri, MaximoDev blog (MxLoader author): https://bportaluri.com/
