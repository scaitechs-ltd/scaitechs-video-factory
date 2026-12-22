# Maximo 7.6.1.x to Maximo Application Suite 9.2: The Route in One Page

*By Flavio Negri, SCAITECHS LTD*

Base support for IBM Maximo 7.6.1 ended on 30 September 2025. The last fix pack for that release shipped in 2022. IBM announced Maximo Application Suite 9.2 on 25 June 2026, and from the April 2026 feature release onwards Maximo Manage runs on Java 25 only, with no compatibility mode. If you still run Maximo 7.6.1 on ORACLE or SQL SERVER, the question is no longer whether you move, but in which order you change things and how you avoid the failures that never show up as errors.

This page is the map for a ten-part series that answers that question. Each stop has a video of about thirteen minutes and a written guide like this one, with SQL, checklists and worked examples. Here you get the route, the single most important finding from each stop, and a reading plan by role.

---

## 1. Why the clock matters more than the technology

Three dates frame every Maximo 7.6.1 estate in 2027 planning rounds.

| Date | What happened | What it means for you |
|---|---|---|
| 2022 | Last fix pack for Maximo 7.6.1 | Defects found today will not be fixed in the product |
| 30 September 2025 | End of base support for Maximo 7.6.1 | IBM offered one year of paid Extended Support (to 30 September 2026) and up to five years of paid Sustained Support, with conditions listed for both: current subscription, 7.6.1.3 or later, and an upgrade roadmap |
| 30 September 2026 | One-year Extended Support period ends | Only paid Sustained Support remains: help with known issues, no new fixes. IBM's lifecycle page lists 30 September 2030 as the last date of any support |
| 25 June 2026 | Maximo Application Suite 9.2 announced | The current long-term target, with Java 25, AI features and a native MCP server for agent integration |

Extended support was a bridge, not a destination, and for most estates it has already ended. Sustained support buys time for a controlled move; it does not buy fixes for new security issues in a stack that is no longer developed. Every month on the bridge is a month in which the people who understand the old system may leave.

The technology change is also bigger than a version number suggests. Maximo 7.6.1 runs as Java EE applications in WebSphere on servers you know by name. Maximo Application Suite 9.2 runs Maximo Manage in containers on Red Hat OpenShift, managed by operators, with identity, licensing (AppPoints) and configuration handled by the suite. The business data survives the move almost untouched. Nearly everything around it changes.

---

## 2. The shape of the route

The series follows one route with four movements. The order is deliberate: each stop assumes you have done the one before.

```
FIND IT            CONVERT IT                     REBUILD IT                         CHOOSE AND SIZE IT
Discovery  ──►  ORACLE to DB2 ──► Reports  ──►  What 9.2 changes ──► OpenShift  ──►  Where it runs ──► Database (Azure)
                                                                     for admins        ──► Database (AWS) ──► Sizing method ──► Sizing on AWS
```

**Diagram for the illustrator (metro map):** one horizontal metro line in Maximo blue with ten stations, grouped under four coloured brackets: Find it (one station), Convert it (two), Rebuild it (two), Choose and size it (five). A "Start here" pin sits on Discovery. Under the line, a thin date strip shows 2022 (last fix pack), 30 Sep 2025 (end of base support) and 25 Jun 2026 (9.2 announced). No episode numbers on the stations, titles only.

---

## 3. Find it: Pre-Migration Discovery

**The one thing to remember:** most Maximo migrations do not fail on hard technical problems. They fail on things nobody knew were there.

Discovery is a five-week, read-only exercise on the source system. It combines a pack of read-only SQL scripts with about ten short interviews. The scripts count custom objects and attributes, find ORACLE-dialect SQL stored inside Maximo (saved queries, conditions, relationships, escalations), list database code that Maximo itself does not know about (packages, triggers, procedures, scheduled database jobs), measure growth by year, check sequences against the data they feed, and show which reports people actually run.

The interviews find what queries cannot: the yearly regulatory report with no owner, the warehouse system that silently collects a nightly file, the finance figure that is checked against Maximo every month.

The output is a migration backlog where every item has one of four decisions (retire, migrate as is, migrate and retest, rework), an estimate and a named owner, plus one decision written down with its evidence: **which order do you change the database and the application?**

---

## 4. Convert it: ORACLE to DB2, then the reports

### ORACLE to DB2 on the same release

**The one thing to remember:** the data copy almost never fails. What fails is the ORACLE SQL that people saved as data.

IBM does not change your database engine during the upgrade to Maximo Manage: an ORACLE-based Maximo upgrades to an ORACLE-based Manage. If you want DB2, the move is a separate project. Where the evidence from discovery allows it, the safest order is one change at a time: move to DB2 on the same Maximo 7.6.1 release, stabilise, then upgrade.

The traps are well known and mostly silent:
- On ORACLE an empty string is NULL. On DB2 it is a real value, and anything joined with `||` to a NULL becomes NULL, so names vanish from labels and reports.
- Subtracting two timestamps on DB2 returns a packed duration, not a number of days. One minute comes back as 100, one day as 1,000,000, so an escalation that compares the result with "30" fires on almost everything.
- DB2 locks are real. A month-end report can escalate row locks to a table lock and, with the lock timeout still at −1 (wait forever), freeze screens without any error.
- Sequences must be reset above the highest loaded value, as the very last data step.

### BIRT and Cognos reports to DB2

**The one thing to remember:** the worst report is not the one that fails. It is the one that runs and returns the wrong rows.

Every report data set is SQL in an ORACLE or SQL SERVER dialect. The DB2 compatibility vector does not rescue a Maximo database, because its most important settings only apply when the database is created. The reliable route is portable SQL, a production line that retires unused reports before converting anything, and a result-set comparison of every converted report on a frozen snapshot. There is also no IBM deprecation notice for BIRT: it is still the report engine inside Maximo Manage.

---

## 5. Rebuild it: what 9.2 changes, and OpenShift for Maximo people

### What Maximo Application Suite 9.2 really changes

**The one thing to remember:** the cluster takes an afternoon. The customisations take months.

The headline changes for an upgrade from Maximo 7.6.1:
- **Java 25 only** for Maximo Manage from the April 2026 feature release. Recompile custom Java, replace conflicting JARs, and move industry solutions and add-ons to their Java 25 builds.
- **Identity lives in the database.** User and group data are no longer synchronised through MongoDB, and several user-management APIs deprecated in 9.1 are removed in 9.2.
- **Activation is one way.** When Maximo Manage activates against your restored 7.6.1 database, it upgrades the schema in place. Rehearse it on copies, keep the encryption keys, and stop the old servers first.

### OpenShift for Maximo administrators

**The one thing to remember:** change the declaration, never the pod.

The work of a Maximo administrator does not disappear; it is translated. Restarting a server becomes rolling a deployment. Adding a JVM becomes raising a replica count. A property change becomes an edit to a custom resource that an operator reconciles. Logs come from pods, not from SystemOut files on a named server. Editing a file inside a running pod is the one habit to unlearn, because the operator will put it back.

---

## 6. Choose and size it

### Where it runs

**The one thing to remember:** a managed OpenShift is not a managed Maximo.

The options are self-managed OpenShift on cloud VMs or on premises, a managed OpenShift service (Azure Red Hat OpenShift or Red Hat OpenShift Service on AWS), or Maximo Application Suite as a Service. The managed services take over the cluster control plane and its upgrades; they do not install, upgrade or support Maximo. Draw the responsibility line before you compare prices.

### The database, on Azure and on AWS

**The one thing to remember:** the most natural-looking managed database on each cloud is not a Maximo Manage database.

On Azure, Microsoft lists Azure SQL Managed Instance and IBM DB2 Warehouse on Cloud Pak for Data 5 as tested and supported for Maximo Application Suite, and Azure SQL Database as not supported. On AWS, Aurora and PostgreSQL are not among the database families Maximo Manage supports, and the AWS Database Migration Service only loads DB2 targets from DB2 sources, so it will not convert ORACLE or SQL SERVER to DB2 for you. For any managed database service, get IBM's support position in writing for your exact release.

### Sizing

**The one thing to remember:** six servers tell you what was bought, not what is needed.

Measure peak concurrent users over a full business cycle, including month-end. Convert them to Maximo Manage pods using IBM's published guidance of about 50 to 75 users per UI pod (30 to 40 for heavy work order or scheduling use). Add the suite foundation, which is not small: Microsoft quotes about 13 vCPU for a standard base install of the suite core. Then place pods on nodes so that you can lose a whole availability zone and keep the service. On AWS, storage performance, service quotas and the licensing model change the bill as much as the cores do.

---

## 7. The order question, answered honestly

A common challenge from sponsors is: *can't we upgrade now and move the database later?* Yes. Both orders are legitimate, because the upgrade keeps your database engine either way.

| Evidence from discovery | Points to |
|---|---|
| Little database code, mostly portable stored SQL | DB2 first on the same release, then upgrade |
| ORACLE licence renewal due soon | DB2 first |
| Tens of thousands of lines of PL/SQL, or many systems reading tables directly | Upgrade on ORACLE first, DB2 as a later project |
| Hundreds of reports with no owner | Retire and rationalise before either step |

The answer is a written decision with evidence and a date, not an opinion.

---

## 8. Reading plan by role

| Role | Start with | Then |
|---|---|---|
| Sponsor or programme manager | This page, Discovery | Where it runs, Sizing method |
| Solution architect | Discovery, What 9.2 changes | Where it runs, both database stops, both sizing stops |
| DBA | ORACLE to DB2 | Database on Azure or AWS, Sizing on AWS (storage) |
| Report developer | Reports to DB2 | ORACLE to DB2 (the SQL traps) |
| Maximo administrator | OpenShift for Maximo administrators | What 9.2 changes |

---

## 9. Glossary in one table

| Term | Meaning in this series |
|---|---|
| Maximo Manage | The core asset management application inside Maximo Application Suite, successor to the Maximo 7.6 application |
| Operator | Software running in OpenShift that keeps a component in the state its custom resource declares |
| Activation | The step in which Maximo Manage connects to a database and upgrades its schema |
| AppPoints | The licensing currency of Maximo Application Suite |
| Bundle | A group of Maximo Manage pods with one role (UI, cron, integration, reporting) |
| Peak concurrent users | The highest number of people logged in at the same time over a business cycle |
| HADR | DB2 High Availability Disaster Recovery, the DB2 standby technology |

---

## 10. What each stop gives you to take away

| Stop | Video | Written guide gives you |
|---|---|---|
| Pre-Migration Discovery | The read-only pack and the interviews | Six queries, interview questions, backlog template, order-of-move decision table |
| ORACLE to DB2 | The five silent SQL traps | Runbook, side-by-side SQL, lock and sequence settings, go-live checklist |
| Reports to DB2 | Conversions that lie | Three-column cookbook, scripted data set checks, parity method |
| What 9.2 really changes | Java 25, identity, the one-way door | Upgrade ladder, pre-activation checklist, key handling, rehearsal plan |
| OpenShift for Maximo administrators | Your old job, translated | Translation table, pod-state table, weekly routine, RACI |
| Where it runs | The responsibility line | Constraint list, weighted scoring with sensitivity, question list |
| Database on Azure | Two Azure SQLs | Microsoft's list read precisely, four options and their traps, matrix |
| Database on AWS | Aurora is not a Manage database | AWS shortlist, managed-service checks, tooling trap, quotas |
| Sizing: users to nodes | Every multiplication on screen | Worked waterfall, zone-loss arithmetic, ceiling register |
| Sizing on AWS | Storage, IOPS, quotas, cost | gp3 thresholds, instance limits, vCPU count, commit-or-flex table |

---

## 11. A realistic programme shape

The series is ordered the way a programme usually runs, but several stops overlap in practice.

| Phase | Typical duration (synthetic) | Stops that apply |
|---|---|---|
| Discovery | 5 weeks | Discovery |
| Decisions | 3–6 weeks, overlapping | Where it runs, both database stops, sizing |
| Database conversion (if chosen) | 3–6 months | ORACLE to DB2, Reports |
| Platform build | 2–6 weeks | OpenShift for administrators, sizing |
| Upgrade rehearsals | 2–4 months | What 9.2 changes |
| Go-live and hypercare | 4–8 weeks | All |

**Diagram for the illustrator (programme Gantt):** six horizontal bars on a 12-month axis, overlapping as in the table; discovery first and short; conversion and rehearsals the longest; a diamond at go-live.

Two observations from real programmes, generalised:
- **The cluster is never the long pole.** Building OpenShift and installing the suite takes days to weeks. Customisations, Java 25 rebuilds, integrations and report conversion take months.
- **Decisions made without discovery get remade.** The most expensive replans start with "we found something in month four".

---

## 12. Five questions sponsors ask

**Can we skip DB2 and stay on ORACLE or SQL SERVER?** Yes. Maximo Manage supports all three families. DB2 is a choice driven by cost, skills and platform, not a requirement of the upgrade.

**Can we go straight to the cloud with our current servers?** You can host Maximo 7.6.1 on cloud virtual machines, which buys time but not support. The suite itself only runs on OpenShift.

**Will a managed OpenShift service run Maximo for us?** No. It runs the cluster. Suite updates, the database, backups and Maximo itself remain yours unless you choose Maximo Application Suite as a Service.

**How long will it take?** It depends almost entirely on customisation and integration volume, which is why discovery comes first and produces the estimate.

**What is the single biggest risk?** Treating a successful data load as success. Every silent failure in this series passed the load without an error.

---

## Template to copy: the route tracker

One sheet that follows the programme from discovery to sizing, suggested file name `maximo-route-tracker.xlsx`. One row per stop of the route; columns for the owner (role), the evidence that closes the stop (for example "read-only pack run and backlog agreed", "rehearsal three timed", "IBM's written support answer filed"), the date it closed, and the decision it fed. A sponsor can read the whole programme on one screen, and every "done" points to evidence rather than to an opinion.

---

## Sources

- IBM Support, "IBM Maximo Manage transition to Java 25: Maximo Application Suite 9.2 support announcement" (modified April 2026): https://www.ibm.com/support/pages/ibm-maximo-manage-transition-java-25-maximo-application-suite-92-support-announcement
- IBM, "Introducing Maximo Application Suite 9.2" (25 June 2026): https://www.ibm.com/new/announcements/introducing-maximo-application-suite-9-2
- IBM Support, "End of Support for IBM Maximo Asset Management 7.6.1.x" (base support end 30 Sept 2025; one year Extended, up to five years Sustained; conditions): https://www.ibm.com/support/pages/node/6570953
- IBM Support, Maximo Asset Management 7.6.1.x lifecycle entry (last date of Extended/Sustained support 30 Sept 2030): https://www.ibm.com/support/pages/node/6573081
- Microsoft Learn, "Deploy IBM Maximo Application Suite on Azure" (updated 18 August 2026): https://learn.microsoft.com/en-us/azure/architecture/example-scenario/apps/deploy-ibm-maximo-application-suite
- AWS documentation, "Using IBM Db2 LUW as a target for AWS DMS": https://docs.aws.amazon.com/dms/latest/userguide/CHAP_Target.DB2.html
- IBM Maximo Application Suite performance guidance, "Sizing guidance": https://ibm-mas.github.io/mas-performance/mas/sizing/guidance/

---

*Disclaimer: this article gives general information only, not professional advice. All organisations and figures in examples are synthetic. Product capabilities and support statements change between releases; validate every point against the vendor's documentation for your exact release and with your own testing. SCAITECHS LTD accepts no responsibility for errors in calculations, information or advice, or for decisions based on this content. IBM, Maximo and Db2 are trademarks of IBM. Azure is a trademark of Microsoft. AWS is a trademark of Amazon.com, Inc. or its affiliates.*
