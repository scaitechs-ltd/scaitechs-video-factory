---
title: What Maximo Application Suite 9.2 Really Changes: Java 25, Identity and the Upgrade
lead: Building the cluster takes days, but the customisations take months. This guide shows an upgrade team what changes in version 9.2, which checks to run before the step that cannot be undone, which two keys to save, and how three rehearsals turn a risky night into a plan.
theme: maximo
photo: plant
---
## Four Changes Matter More Than the AI Features

IBM announced version 9.2 on 25 June 2026. The news was about AI and field features: Maximo Condition Insight, the assistant on mobile, safety and permits. A team that comes from Maximo 7.6.1 should look first at four other changes.

:::fig change
{"title":"What Changes for an Upgrade Team","alt":"Four changes. Manage on Java 17 becomes Java 25 only, with no compatibility mode. Users held in the suite core and in Manage, with a copy between the two, become users only in the relational database. User management APIs, deprecated in 9.1, are removed. AI agents had no built-in access; now a native MCP server exposes Manage with API keys.","left":"Versions 9.0 and 9.1","right":"Version 9.2","rows":[["cog","Java 11, then Java 17","zap","Java 25 only"],["users","Users in the core and in Manage","database","Users only in the relational database"],["code","Old user APIs still work","trash-2","Old user APIs are removed"],["minus","No built-in access for AI agents","plug","Native MCP server with API keys"]]}
:::

Two platform points complete the picture:

- **OpenShift.** Practitioners recommend OpenShift 4.18 or later for 9.2, upgraded and tested before the suite. Microsoft prefers even-numbered releases for production, because they have longer support. Confirm the exact combination in IBM's Software Product Compatibility Reports.
- **Licences.** The suite uses AppPoints. The most economical plan usually comes from real login data, not from the old licence list. Give this work an owner.

## Check Your Starting Point First

| You run today | Route to 9.2 |
|---|---|
| Maximo 7.6.1.2 or 7.6.1.3 | Build the suite, restore a database copy, activate Manage against it |
| Maximo 7.6.0 | Out of support for years. Go to 7.6.1.3 first, unless IBM confirms your level (7.6.0.10 is documented for earlier versions) |
| Suite 8.10 or 8.11 | Upgrade one version at a time; standard support for 8 ended in April 2026 |

IBM's policy allows a direct upgrade of the suite only from the version immediately before. Check the exact source levels in IBM's documentation for your target catalog. Record the answer with its date. The article on [the upgrade path](/insights-mas92-upgrade-path) goes deeper.

A new 9.2 system with a data migration is a different project. You design configuration, workflows and security again. The upgrade keeps the configuration that works. Decide on purpose, with evidence from [discovery](/insights-mas92-pre-migration-discovery).

## Climb Seven Steps, and Respect the Sixth

:::fig steps
{"title":"The Upgrade in Seven Steps","alt":"Seven steps. One: OpenShift at a supported release. Two: IBM's operator catalog, with a dated version. Three: licence service, MongoDB and database. Four: the suite core. Five: a copy of the 7.6.1 database restored. Six, the critical step and point of no return: activate Manage, which upgrades the schema. Seven: validate with real users.","items":[["layers","OpenShift at a supported release"],["calendar","Dated operator catalog"],["database","Licence service, MongoDB, database"],["boxes","Suite core"],["download","Restore the 7.6.1 copy"],["zap","Activate Manage"],["users","Validate as users"]],"cols":4,"hot":5,"hotlabel":"no return"}
:::

- **Catalog:** use a dated catalog, and read the release notes and community reports for it. Test it first, then promote the same catalog, unchanged, to production. Leave operator approval on automatic: IBM strongly discourages manual approval, and its automation supports automatic approval only.
- **Dependencies:** have the licence file ready. Decide if MongoDB and DB2 run inside or outside the cluster.
- **Suite core:** you need the entitlement key, the Red Hat pull secret, certificates, a domain and an identity provider.
- **Restore:** use a fresh copy for each rehearsal. Before activation, cut the copy off from live partners and live mail. It still holds the production endpoints and active cron tasks, so it could send real messages.

IBM's command-line tool runs the installation inside the cluster, typically in a couple of hours. It can connect Manage to an existing database, as its migration example shows.

:::warn
**On the go-live night, stop the 7.6.1 servers before the final backup.** In a rehearsal, production keeps running, but no 7.6.1 server may use the copy. Activation upgrades the database schema in place. The upgraded database cannot serve the old servers again.
:::

## Run These Checks on Every Restored Copy

:::checklist
{"title":"Before activation","items":[["database","MAXVARS shows a version 7 database, ready for upgrade"],["list-checks","No database configuration changes are pending"],["scan-search","The Integrity Checker is clean in report mode"],["bug","Custom triggers are listed, and disabled if they would disturb the upgrade"],["package","The customisation archive is rebuilt for Java 25, the same build as tested"],["key","Both encryption keys are set on purpose"],["plug","Live endpoints and live mail are cut off in a rehearsal copy"],["octagon-alert","No 7.6.1 server uses this copy; on the go-live night, production stopped before the final backup"]]}
:::

These queries only read data. They work on DB2 and ORACLE. The column names come from Maximo 7.6.1, so confirm them on your system.

```sql
-- 1. Version marker: IBM's CLI migration example reads it to confirm a version 7 database
SELECT varname, varvalue FROM maxvars WHERE varname = 'MAXUPG';

-- 2. Pending database configuration: every query should return zero rows
SELECT objectname, changed FROM maxobjectcfg WHERE changed <> 'N';
SELECT objectname, attributename, changed FROM maxattributecfg WHERE changed <> 'N';
SELECT name, changed FROM maxsysindexes WHERE changed <> 'N';

-- 3. Custom Java classes to rebuild and test on Java 25
SELECT 'OBJECT' AS kind, objectname AS item, classname FROM maxobject
 WHERE classname IS NOT NULL AND classname NOT LIKE 'psdi.%' AND classname NOT LIKE 'com.ibm.%'
UNION ALL
SELECT 'ATTRIBUTE', objectname || '.' || attributename, classname FROM maxattribute
 WHERE classname IS NOT NULL AND classname NOT LIKE 'psdi.%' AND classname NOT LIKE 'com.ibm.%'
UNION ALL
SELECT 'CRONTASK', crontaskname, classname FROM crontaskdef
 WHERE classname NOT LIKE 'psdi.%' AND classname NOT LIKE 'com.ibm.%';

-- 4. Automation scripts by language (each family gets its own test pass)
SELECT scriptlanguage, COUNT(*) AS scripts FROM autoscript GROUP BY scriptlanguage;

-- 5. Triggers to review before the upgrade scripts run. The list includes Maximo's own
--    triggers (for example for ROWSTAMP): never disable those, only your custom ones.
--    Sign in as the Maximo schema owner, or the list can be empty or wrong
-- DB2:    SELECT trigname, tabname, valid FROM syscat.triggers WHERE trigschema = CURRENT SCHEMA;
-- ORACLE: SELECT trigger_name, table_name, status FROM user_triggers;
```

Save the output with the number of the rehearsal. These queries do not find everything. Integration classes, user exits, handlers, and custom screen controls and beans are in the integration tables and in the archive. List them from the source code.

## Save the Two Encryption Keys

Maximo encrypts stored passwords for endpoints, mail and LDAP. It uses two keys, usually called **crypto** and **cryptox**. Many 7.6.1 systems still use the default keys. At activation, Manage can generate new keys and encrypt the values again. If your 7.6.1 system already has its own keys, find them first and give them to Manage, or it cannot read the stored values.

:::warn
**If generated keys are lost, every encrypted value is lost with them.** IBM offers a reset, but it does not bring the values back.
:::

:::case
{"title":"The Second Rehearsal That Could Not Connect","what":"A team rebuilt the cluster after a good first rehearsal, but used the already upgraded database again. In the second rehearsal, every outbound integration failed to sign in.","why":"The first activation had generated new keys, and nobody had kept them.","fix":"Every endpoint password was typed again by hand. The keys now live in the vault."}
:::

:::fig chain
{"title":"Keep the Same Keys From Start to Finish","alt":"A chain of four boxes. One: read the history of encryption settings in SYSCHANGETRACKER on the old system. Two, highlighted: set both keys in the Manage workspace before the first activation. Three: store them in the secrets vault with the catalog version and date. Four: use the same keys in every rehearsal and in production.","items":[["search","Look back","SYSCHANGETRACKER on 7.6.1"],["key","Set both keys","before the first activation"],["lock","Store them","vault, catalog version, date"],["repeat","Use them again","every rehearsal and production"]],"key":1}
:::

The settings in the Manage workspace are `MXE_SECURITY_CRYPTO_KEY` and `MXE_SECURITY_CRYPTOX_KEY`.

## Rebuild Custom Code for Java 25

Your custom classes were compiled for Java 8. Manage 9.2 runs them on Java 25 only.

| Period | Java in Maximo Manage |
|---|---|
| Up to February 2025: 8.6, 8.7, 9.0, early 9.1 | Java 11 in Java 8 compatibility mode |
| March 2025 to March 2026 | Java 17 |
| From the April 2026 feature release: 9.2 | Java 25 only, no compatibility mode |

IBM names four actions. It also upgraded the Liberty runtime for Java 25.

1. Compile the Java customisations again with Java 25.
2. Upgrade JAR files that conflict. IBM names `ant.jar`.
3. Move industry solutions and add-ons to their Java 25 versions.
4. Test customisations, reports, automation scripts and web services.

Your own business logic usually compiles. Failures come from around it: old libraries, Java functions that were removed or restricted, and reflection, a technique that the newer module system limits.

:::tip
**Always rebuild the archive from source.** Build it again after every fix in a rehearsal, and record the build number.
:::

If the source code is lost, decompiling is a legal and quality risk. Plan to write the logic again, often as automation scripts.

Automation scripts are not compiled into the archive, so nothing fails when you build. Group them by language and test each group on the target. Partners report differences for older JavaScript scripts on newer Java.

## Find Every Caller of the Old User APIs

In 9.2, users and groups live only in the relational database. The copy between the suite core and Manage is gone, with its cron task and status page. Before 9.1 it ran from the suite to Manage; in 9.1 it ran mainly from Manage to the suite. Real Estate and Facilities is the exception. Three groups of APIs are also gone: user creation, workspace assignment and role assignment.

Any script for people who join, move or leave fails after the upgrade if it calls those APIs. Find every caller during discovery and agree the replacement. It can be group synchronisation in your identity provider, or a supported interface in IBM's documentation.

:::fig quad
{"title":"Three Kinds of Access to Review","alt":"Three kinds of access. User scripts: scripts that call the removed APIs fail and need a supported replacement. Integrations: replace user names and passwords with API keys. AI agents: treat them as integration clients, with their own keys, minimum rights, an expiry date and an owner.","bg":"theme","items":[["users","User scripts","Replace every call to a removed API","coral"],["plug","Integrations","Replace passwords with API keys","yellow"],["message-circle","AI agents","Own key, minimum rights, expiry, owner","teal"]]}
:::

API keys are IBM's supported route for integrations in the suite. Do not rely on the BASIC or MAXAUTH headers of 7.6.1, and test what your release still accepts. A MAXAUTH header in Base64 is easy to decode, so the change also improves security. See [connecting AI agents through the MCP server](/insights-mas92-maximo-mcp-server-external-agents).

## Decide Storage and DB2 Details Early

| If DB2 runs in the cluster | What to do |
|---|---|
| Resource type | Use `Db2uInstance`; `Db2uCluster` is deprecated |
| Archive logs | Size the storage from your log volume, not the default |
| Access modes | Choose carefully; some cannot change later |
| MongoDB | Still needed in 9.2, with its own version, backup and recovery plan |

:::warn
**Have the DB2 12 licence file before you start.** A new DB2 12 installation without it runs as a 30-day trial. An upgrade from DB2 11 to 12 fails without it.
:::

**Attached documents** need storage that every Manage pod can read and write, called ReadWriteMany. Mount it through the Manage workspace and set the document path properties to it. With ReadWriteOnce, the first pod starts and the others wait. You can use object storage instead, and no shared volume is needed: S3 for several releases, Azure Blob since Manage 9.1.

The guides for [Azure](/insights-mas92-maximo-database-azure) and [AWS](/insights-mas92-maximo-database-aws) cover where to place the database.

## Rehearse Three Times on Fresh Copies

Restore a fresh production copy, run all seven steps with the same catalog and keys, time each step, and delete the copy.

:::fig hub
{"title":"What Each Rehearsal Proves","alt":"A central circle, three rehearsals, with three parts. The first rehearsal finds the problems. The second proves that the fixes work. The third proves the timing and includes a practice of the go or no-go decision.","center":["repeat","Three rehearsals"],"items":[["bug","First: find the problems","Expect failures, and log each one"],["wrench","Second: prove the fixes","New archive build, same catalog and keys"],["timer","Third: prove the timing","Practise the go or no-go decision too"]]}
:::

Practitioners report the same failures again and again:

- activation against the wrong copy, so name each copy by date and purpose;
- an archive that was not rebuilt after the last fix;
- an Integrity Checker report that was never clean, so make it a condition to continue;
- custom triggers left enabled; disable them as IBM advises, then enable and test them afterwards.

Keep a rehearsal log: catalog version, copy date, key reference in the vault, archive build, restore time, activation time, defects found and fixed, and tests passed by role. A workbook such as `upgrade-rehearsal-pack.xlsx` can hold the log, the check results and the timetable for the night.

If activation fails in production, start the old servers again on the original 7.6.1 database, which was never upgraded, and analyse. The operators also offer a rollback of the database and images, but it is slow. A good rehearsal is faster than any rollback.

### Test as a User, Not as an Operator

| Necessary: the operator view | Sufficient: the user view |
|---|---|
| All pods are running | Real roles sign in and see their start centres |
| The operator status is Ready | A work order is saved, routed and closed |
| The log shows no errors | Cron tasks, heavy reports and one message for each integration work |

### Plan the Go-Live Night With Measured Times

Plan seven parts: freeze, backup, restore, activation, quick tests by role, business checks with owners on call, and a named person's go or no-go. Take the technical times from the third rehearsal.

## Put the People Where the Time Goes

:::fig timeline
{"title":"Where Six Months Really Go","alt":"Invented plan of 24 weeks. The cluster and suite build takes weeks 1 to 2. Customisations and Java 25 take weeks 3 to 18, about four months. Integrations and identity take weeks 7 to 18, about three months, at the same time. Three rehearsals are spread over the last third, weeks 17 to 24.","total":24,"items":[["Cluster and suite",1,2,"sky"],["Custom code, Java 25",3,18,"coral"],["Integrations, identity",7,18,"yellow"],["Three rehearsals",17,24,"green"]],"note":"Weeks. Illustrative figures."}
:::

One engineer can build the cluster. Code, integrations and tests need people who know the business.

## Sources

- [IBM Support, Maximo Manage transition to Java 25](https://www.ibm.com/support/pages/ibm-maximo-manage-transition-java-25-maximo-application-suite-92-support-announcement)
- [IBM, Introducing Maximo Application Suite 9.2](https://www.ibm.com/new/announcements/introducing-maximo-application-suite-9-2)
- [IBM command-line tool, migration example from version 7](https://ibm-mas.github.io/cli/examples/eam-migration/)
- [IBM command-line tool, Maximo operator catalog (automatic approval, dated catalogs)](https://ibm-mas.github.io/cli/catalogs/)
- [IBM Docs, Upgrading Maximo Application Suite (one version at a time)](https://www.ibm.com/docs/SSRHPA_cd/appsuite/install/upgrade.html)
- [Microsoft Learn, Deploy IBM Maximo Application Suite on Azure](https://learn.microsoft.com/en-us/azure/architecture/example-scenario/apps/deploy-ibm-maximo-application-suite)
- [IBM Docs, What's new in Maximo Manage 9.1](https://www.ibm.com/docs/SSLPL8_cd/com.ibm.mam.doc/overview/c_wn_manage_91.html)
- [IBM, release notes of Maximo Manage 9.2.0](https://ibm-mas.github.io/cli/catalogs/packages/ibm-mas-manage/9.2.0/)
- IBM Community: integrations in 9.1 and 9.2 (3 December 2026); encryption keys (September 2025)
- IBM technotes on a crypto key mismatch (April 2025) and on attached document storage (July 2026)
