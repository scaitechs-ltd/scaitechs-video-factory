---
title: From Maximo 7.6 to Maximo Application Suite 9.2: The Route in One Page
lead: You know that you must leave Maximo 7.6, but not where to begin. This page shows the whole route: what to find out first, what to convert, what to rebuild and how to size it. For each step you get the one point to remember and the article to read next.
theme: maximo
photo: network
---
## The Clock Matters More Than the Technology

| Date | What happened | What it means for you |
|---|---|---|
| 2022 | Last fix pack for Maximo 7.6.1 | IBM will not fix defects found today in this product |
| 30 Sep 2025 | Base support ended | IBM offered paid support, with conditions |
| 25 Jun 2026 | IBM announced Maximo Application Suite 9.2 | This is the long-term target |
| 30 Sep 2026 | The year of paid Extended Support ended | Of the paid options, only Sustained Support remains |
| 30 Apr 2027 | Dual support for 7.6.1.x ends | If you traded perpetual 7.6 licences for the suite, your right to use 7.6 ends too |
| 30 Sep 2030 | Last date of any support on IBM's lifecycle page | The end of the road |

**Sustained Support** gives help with known problems and no new fixes. It runs for up to five years. IBM's conditions for paid support are a current subscription, version 7.6.1.3 or later, and a plan to upgrade.

It buys time for a controlled move. It does not buy fixes for new security problems. Every month you wait, people who understand the old system may leave.

:::fig change
{"title":"What Changes Around Your Data","alt":"Four changes from Maximo 7.6.1 to Maximo Application Suite 9.2. WebSphere on named servers becomes containers on Red Hat OpenShift, managed by operators. The older Java becomes Java 25 only. Sign-in and configuration of one product become identity and configuration handled by the suite. Existing licences become AppPoints. The business data stays almost the same.","left":"Maximo 7.6.1","right":"Suite 9.2","rows":[["server","WebSphere on named servers","container","Containers on OpenShift"],["code","Custom code for old Java","code","Java 25 only"],["users","Users managed in Maximo","lock","Identity handled by the suite"],["key","Existing licences","award","AppPoints"]],"base":{"icon":"database","title":"Your business data stays","text":"It survives the move almost untouched."}}
:::

## Follow the Route in This Order

:::fig steps
{"title":"Four Stages, Nothing Skipped","alt":"Four stages in order. Find it: discovery on the old system. Convert it: ORACLE to DB2, if you choose it, and the reports. Rebuild it: Java, identity and OpenShift. Choose and size it: where it runs, the database and the sizing.","items":[["scan-search","Find it: discovery"],["shuffle","Convert it: database and reports"],["hammer","Rebuild it: Java, identity, OpenShift"],["scale","Choose and size it"]],"hot":0,"hotlabel":"Start here","cols":4}
:::

Each stage uses the results of the one before. In practice some overlap, but none can replace discovery.

## Find It: Look for What Nobody Knows

**Remember:** when a Maximo migration fails, the cause is usually something that nobody knew was there.

[Discovery](/insights-mas92-pre-migration-discovery) takes five weeks and only reads the source system. It combines a set of queries with about ten short interviews.

- **The queries** count custom objects, ORACLE-dialect SQL saved inside Maximo, database code and jobs, growth by year, sequences behind their data, and the reports people really run.
- **The interviews** find the rest: the yearly report without an owner, or the system that quietly collects a file every night.

You get a backlog. Each item has a decision (retire, move as it is, move and test again, or rework), an estimate and an owner. You also get one written decision: does the database or the application change first?

## Convert It: Fix the SQL, Not the Copy

### The Database

**Remember:** the data copy almost never fails. The ORACLE SQL that people saved as data does.

The upgrade keeps your database engine. A Maximo on ORACLE becomes a Manage on ORACLE. If you want DB2, that is a separate project. Where discovery allows it, the safest order is to move to DB2 on the same Maximo release, stabilise, then upgrade.

:::fig quad
{"title":"Four Silent Traps on DB2","alt":"Four problems that give no error during the load. Empty text: DB2 joins text with NULL and returns NULL, so names vanish. Dates: subtracting timestamps gives a packed number, where one day is 1,000,000. Locks: a large report can lock a whole table while others wait for ever. Sequences: they must restart above the highest value, as the last step.","bg":"red","items":[["user","Empty text","Names vanish when one part is NULL","coral"],["calendar","Dates","One day comes back as 1,000,000","purple"],["lock","Locks","One report can freeze every screen","yellow"],["key","Sequences","Reset them last, or keys repeat","blue"]]}
:::

For the locks, check the DB2 lock timeout. The value -1 means that a waiting user waits for ever.

The full method is in [moving from ORACLE to DB2](/insights-mas92-maximo-oracle-to-db2).

### The Reports

**Remember:** the worst report is not the one that fails. It is the one that runs and returns the wrong rows.

Every report contains SQL in the dialect of its database. DB2 has a compatibility setting for ORACLE, but its most important parts work only when it is set before the database is created. It does not rescue a Maximo database.

Retire unused reports first. Then write portable SQL, and compare the result of every converted report on a frozen copy. BIRT stays: it is still the report engine in Maximo Manage, and IBM has published no notice to end it. See [BIRT and Cognos reports to DB2](/insights-mas92-birt-cognos-reports-to-db2).

## Rebuild It: Customisations Take the Months

### Java, Identity and Activation

**Remember:** the platform takes weeks. The customisations take months.

- **Java 25 only**, from the April 2026 feature release, with no compatibility mode. Recompile, retest and replace conflicting libraries. Move add-ons to their Java 25 versions.
- **Identity lives in the database.** User and group data no longer pass through MongoDB. Several user APIs that were deprecated in 9.1 are gone in 9.2.
- **Activation goes one way.** When Manage connects to your restored database, it upgrades the tables in place.

:::warn
**Practise activation on copies.** Keep the encryption keys, and stop the old servers first. Before you start a copy, switch off its outbound interfaces, emails, cron tasks and escalations, or it can send real orders and messages. You cannot undo activation on the same database. Keep the original database untouched, or take a full backup just before activation and test the restore. That is your way back.
:::

Read [what really changes in 9.2](/insights-mas92-what-really-changes-java25-identity).

### OpenShift for Administrators

**Remember:** change the declaration, never the pod.

The administrator's work stays, with new names. A server restart becomes a rolling restart. A new JVM becomes a higher replica count. A log file on a server becomes a log from a pod. If you edit a file inside a running pod, the change is lost when the pod is replaced. If you edit a setting that the operator manages, the operator puts the old value back. See [OpenShift for Maximo administrators](/insights-mas92-openshift-for-maximo-administrators).

## Choose and Size It: Measure, Do Not Guess

### Where It Runs

**Remember:** a managed OpenShift is not a managed Maximo.

:::fig columns
{"title":"Who Looks After What","alt":"Three options. Self-managed OpenShift, in the cloud or on site: you run the cluster and Maximo. Managed OpenShift on Azure or AWS: the provider runs the cluster, and you still run Maximo, the database and backups. Suite as a Service: IBM runs the cluster and Maximo.","cols":[{"title":"Self-managed","icon":"server","color":"blue","fit":"Cloud machines or your site","points":[["-","You run the cluster"],["-","You run Maximo"]]},{"title":"Managed OpenShift","icon":"cloud-cog","color":"teal","fit":"On Azure or AWS","points":[["y","The provider runs the cluster"],["-","You run Maximo and its database"]]},{"title":"Suite as a Service","icon":"cloud","color":"purple","fit":"From IBM","points":[["y","IBM runs the cluster"],["y","IBM runs Maximo"]]}]}
:::

Draw this line before you compare prices. See [where to run the suite](/insights-mas92-where-to-run-self-managed-aro-rosa-saas).

### The Database in the Cloud

**Remember:** the managed database that looks most natural in each cloud is not one for Maximo Manage.

| Cloud | Supported or tested | Not for Manage |
|---|---|---|
| Azure, by Microsoft's list | Azure SQL Managed Instance; IBM DB2 Warehouse on Cloud Pak for Data 5 | Azure SQL Database |
| AWS | DB2, ORACLE and SQL SERVER families | Aurora and PostgreSQL |

:::warn
**The AWS migration service will not convert your database to DB2.** AWS Database Migration Service loads DB2 targets only from DB2 sources. For any managed database, ask IBM for its support position **in writing**, for your exact release.
:::

Continue with the database [on Azure](/insights-mas92-maximo-database-azure) or [on AWS](/insights-mas92-maximo-database-aws).

### The Size

**Remember:** six servers tell you what was bought, not what is needed.

:::fig chain
{"title":"From People to Machines","alt":"A chain of four boxes. Count the peak of concurrent users over a full business cycle. Convert them to Manage user interface pods with IBM's guidance of 50 to 75 users for each pod, or 30 to 40 for heavy use. Add the suite foundation, about 13 vCPU for a standard base install. Place the pods so that the service survives the loss of a whole zone.","items":[["users","Peak users","include month-end"],["boxes","Manage pods","50 to 75 users each"],["layers","Suite foundation","about 13 vCPU"],["server","Machines","survive losing a zone"]],"key":0,"note":"Heavy work order or scheduling use: 30 to 40 users for each pod."}
:::

The pod figures are IBM's guidance. Microsoft quotes the 13 vCPU for a standard base install of the suite core. On AWS, storage speed, service quotas and the licence model change the bill as much as the processors do. See [from users to machines](/insights-mas92-sizing-users-to-nodes) and [sizing on AWS](/insights-mas92-sizing-aws-storage-iops-cost).

## Upgrade Now and Move the Database Later?

Yes, you can. Both orders are valid, because the upgrade keeps your engine. Let the evidence decide.

| Evidence from discovery | Points to |
|---|---|
| Little database code, mostly portable SQL | DB2 first, then upgrade |
| ORACLE licence renewal due soon | DB2 first |
| Tens of thousands of lines of PL/SQL, or many systems reading tables | Upgrade on ORACLE first, DB2 later |
| Hundreds of reports without an owner | Retire and tidy before either step |

Write the answer down, with the evidence and a date.

## See the Shape of a Programme

:::fig timeline
{"title":"An Example Year","alt":"An example programme over twelve months. Discovery in months one and two. Decisions in months two and three. Database conversion, if chosen, in months three to seven. Platform build in months five and six. Upgrade rehearsals in months eight to ten. Go-live and close support in months eleven and twelve.","total":12,"items":[["Discovery",1,2,"blue"],["Decisions",2,3,"sky"],["Database conversion",3,7,"green"],["Platform build",5,6,"purple"],["Upgrade rehearsals",8,10,"yellow"],["Go-live and support",11,12,"coral"]],"note":"Months. Illustrative figures."}
:::

| Phase | Example duration |
|---|---|
| Discovery | 5 weeks |
| Decisions | 3 to 6 weeks, with some overlap |
| Database conversion, if chosen | 3 to 6 months |
| Platform build | 2 to 6 weeks |
| Upgrade rehearsals | 2 to 4 months |
| Go-live and close support | 4 to 8 weeks |

The cluster is never the longest part. Customisations, Java 25, integrations and reports are. And decisions made without discovery get made again: the most expensive new plans start with “we found something in month four”.

## Start With the Articles for Your Role

| Role | Start with | Then |
|---|---|---|
| Sponsor, programme manager | This page, discovery | Where it runs, sizing |
| Solution architect | Discovery, what 9.2 changes | Where it runs, databases, sizing |
| DBA | ORACLE to DB2 | Database on Azure or AWS, sizing on AWS |
| Report developer | Reports to DB2 | The SQL traps in ORACLE to DB2 |
| Maximo administrator | OpenShift for administrators | What 9.2 changes |

These words appear in all of them:

| Word | Meaning |
|---|---|
| Maximo Manage | The core asset management application in the suite; it follows Maximo 7.6 |
| Operator | Software in OpenShift that keeps a component as its declaration says |
| Activation | The step in which Manage connects to a database and upgrades its tables |
| AppPoints | The licence units of the suite |
| Bundle | A group of Manage pods with one role |
| Peak concurrent users | The most people logged in at one time in a business cycle |
| HADR | High Availability Disaster Recovery, the DB2 standby technology |

## Five Questions Sponsors Ask

- **Can we stay on ORACLE or SQL SERVER?** Yes. Manage supports DB2, ORACLE and SQL SERVER. DB2 is a choice about cost, skills and platform.
- **Can we move our current servers to the cloud?** You can host Maximo 7.6.1 on cloud machines. This does not extend dual support, which ends on 30 April 2027, or your right to use 7.6.1. The suite runs only on OpenShift.
- **Will a managed OpenShift run Maximo for us?** No. Updates of the suite, the database and backups stay with you, unless you choose the suite as a service.
- **How long will it take?** It depends almost entirely on customisations and integrations. Discovery gives you the estimate.
- **What is the biggest risk?** To believe that a load without errors is a success. The silent traps all pass the load.

:::tip
**Keep a route tracker on one sheet**, for example `maximo-route-tracker.xlsx`. Give each step an owner by role, the evidence that closes it, the date and the decision it supports. “Done” then points to evidence, not to an opinion.
:::

## Sources

- [IBM Support, Maximo Manage and Java 25 in version 9.2 (April 2026)](https://www.ibm.com/support/pages/ibm-maximo-manage-transition-java-25-maximo-application-suite-92-support-announcement)
- [IBM, Introducing Maximo Application Suite 9.2 (25 June 2026)](https://www.ibm.com/new/announcements/introducing-maximo-application-suite-9-2)
- [IBM Support, end of support for Maximo 7.6.1.x](https://www.ibm.com/support/pages/node/6570953)
- [IBM Support, dual support ending 30 April 2027](https://www.ibm.com/support/pages/node/7274656)
- [IBM Support, lifecycle of Maximo 7.6.1.x](https://www.ibm.com/support/pages/node/6573081)
- [Microsoft Learn, deploy IBM Maximo Application Suite on Azure (18 August 2026)](https://learn.microsoft.com/en-us/azure/architecture/example-scenario/apps/deploy-ibm-maximo-application-suite)
- [AWS, DB2 as a target for Database Migration Service](https://docs.aws.amazon.com/dms/latest/userguide/CHAP_Target.DB2.html)
- [IBM, sizing guidance](https://ibm-mas.github.io/mas-performance/mas/sizing/guidance/)
