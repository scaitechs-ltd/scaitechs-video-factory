# What Maximo Application Suite 9.2 Really Changes: Java 25, Identity and the Upgrade

*By Flavio Negri, SCAITECHS LTD*

Your custom Maximo classes were compiled for Java 8. From the April 2026 feature release, Maximo Manage runs on Java 25 only, with no compatibility mode. That single line explains why, on a move from Maximo 7.6.1 to Maximo Application Suite 9.2, the cluster takes an afternoon while the customisations take months.

This guide covers what is genuinely new in 9.2 for an upgrade team, the supported starting points, the upgrade ladder rung by rung, the encryption keys you must keep, Java 25 in practice, the identity and API changes, the database decisions inside the upgrade, and how to rehearse a step that only goes one way. Day-to-day OpenShift operations, the database platform choice and sizing each have their own guide in this series.

---

## 1. What is new in 9.2 for an upgrade team

IBM announced Maximo Application Suite 9.2 on 25 June 2026. The announcement leads with AI and field features (Maximo Condition Insight, Maximo Assistant on mobile, safety and permit features, and an MCP server for agent integration). For a team upgrading from Maximo 7.6.1, four changes matter more:

| Area | 9.0 / 9.1 | 9.2 |
|---|---|---|
| Manage Java runtime | Java 11 in Java 8 compatibility mode, then Java 17 (March 2025 to March 2026) | **Java 25 only** from the April 2026 feature release, no compatibility mode |
| Users and groups | Held by the suite core (MongoDB) and synchronised to Manage | **Relational database only**; core-to-Manage user sync removed (except Real Estate and Facilities), with its cron task and status page |
| User management APIs | Three API families deprecated in 9.1 | **Removed**: user creation, workspace assignment, role assignment |
| AI agents | — | **Native MCP server** exposing Manage to agents with API-key authentication |

Two platform points complete the picture:
- **OpenShift.** Practitioner guidance recommends OpenShift 4.18 or later for 9.2, upgraded and validated before the suite. Microsoft's Azure guidance prefers even-numbered releases for production because they carry Extended Update Support. Always confirm the exact combination in IBM's Software Product Compatibility Reports.
- **Licensing.** The suite is licensed in AppPoints. The most economical plan usually comes from real login data (who logs in, how often, concurrently), not from the old licence list. Make licensing a workstream with an owner.

---

## 2. Supported starting points

| Starting point | Route to 9.2 |
|---|---|
| Maximo 7.6.1.2 or 7.6.1.3 | Migration: build the suite, restore a copy of the 7.6.1 database, activate Manage against it |
| Maximo 7.6.0.x | Bring to 7.6.1.x first (7.6.0 has been out of support for years) |
| Maximo Application Suite 8.10 or 8.11 | Upgrade one version at a time: IBM's policy allows a direct upgrade only from the version immediately before (8.x standard support ended in April 2026) |

Check IBM's upgrade documentation for the exact source levels accepted by your target catalog, and record the answer with its date.

**Upgrade or reimplement?** A fresh 9.2 implementation with a data migration is a different project: you redesign configuration, workflows and security. The upgrade keeps configuration that works. Decide deliberately, with discovery's evidence.

**Diagram for the illustrator (migration, not in-place):** left, three WebSphere servers on a Maximo 7.6.1 database; right, an OpenShift cluster with the suite. A database backup icon travels from left to right. The left servers grey out with the label "stop before activation".

---

## 3. The upgrade ladder

| Rung | What happens | Prerequisites and checks |
|---|---|---|
| 1. OpenShift aligned | Cluster at a release supported for 9.2 | Upgrade and validate OpenShift first |
| 2. Operator catalog | IBM's catalog source applied for the chosen release | Pin a dated catalog version; leave operator approval on automatic; read release notes and community reports for it |
| 3. Dependencies | Licence service, MongoDB, database | Licence file; decide in-cluster or external for MongoDB and DB2 |
| 4. Suite core | Core installed; domain, certificates, identity provider | Entitlement key, Red Hat pull secret, certificates |
| 5. Restore | Copy of the 7.6.1 database restored to the target database server | Fresh copy per rehearsal |
| 6. **Activate Manage** | Manage connects and **upgrades the schema in place** | Pre-activation checklist below. One-way |
| 7. Validate | User-level tests | Roles, work orders, cron tasks, reports, integrations |

**Operator approval and the catalog.** Leave operator approval on automatic, as IBM advises. Control change with a dated catalog instead: test it first, then promote the same one, unchanged, to production. IBM strongly discourages manual approval of operator updates, and its own automation is designed to work with automatic approval only.

IBM's command-line tool runs the installation as a pipeline inside the cluster (typically a couple of hours) and can point Manage at an existing database, as shown in its "EAM 7 to MAS 9" migration example.

### Pre-activation checklist

- [ ] MAXVARS shows the database as a version 7 database ready for upgrade (see the CLI migration example)
- [ ] No pending database configuration changes (MAXOBJECTCFG, MAXSYSINDEXES)
- [ ] Integrity Checker clean in report mode
- [ ] Custom triggers listed; disable those that would interfere with the upgrade scripts
- [ ] Customisation archive rebuilt from source for Java 25, same build as tested
- [ ] Encryption keys set explicitly (section 4)
- [ ] **7.6.1 servers stopped**: the upgraded database cannot serve them again

**Diagram for the illustrator (ladder):** a vertical ladder of seven rungs, lit from the bottom. Rung 6, "Activate Manage", is red with a "point of no return" flag.

### Copy-ready checks for the restored copy

Run these read-only checks on each restored copy before activation. They work on DB2 and ORACLE (column names from Maximo 7.6.1; confirm them on your system).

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

-- 5. Custom triggers to review before the upgrade scripts run
-- DB2:    SELECT trigname, tabname, valid FROM syscat.triggers WHERE trigschema = CURRENT SCHEMA;
-- ORACLE: SELECT trigger_name, table_name, status FROM user_triggers;
```

Save the output of every check with the rehearsal number. Integration processing classes and user exits sit in the integration framework tables and in the customisation archive; list those from the archive's source tree.

### Validate like a user

| Operator view (necessary) | User view (sufficient) |
|---|---|
| All pods Running | Real roles log in and see their start centres |
| Operator status Ready | A work order saves, routes through workflow and closes |
| No errors in the log | Cron tasks ran; heaviest reports ran; one message per integration flowed |

---

## 4. The two keys you must keep

Maximo encrypts stored secrets (endpoint passwords, SMTP credentials, LDAP bind passwords) with two keys, usually referred to as crypto and cryptox. Many 7.6.1 systems still use the default keys. On activation, Manage can generate new keys and re-encrypt the stored values.

If the generated keys are lost, IBM provides a reset, but every encrypted value is lost with it. Practitioner reports describe exactly this after a cluster rebuild between rehearsals.

**What to do:**
1. In discovery, check the change tracker (SYSCHANGETRACKER) for the history of encryption settings on the 7.6.1 system.
2. Set both keys explicitly in the Manage workspace configuration (the `MXE_SECURITY_CRYPTO_KEY` and `MXE_SECURITY_CRYPTOX_KEY` settings) before the first activation.
3. Store them in your secrets vault with the catalog version and date.
4. Use the same keys in every rehearsal and in production.

**Synthetic example.** A team rehearsed successfully once, rebuilt the cluster, and found every outbound integration failing authentication in rehearsal two. The first activation had generated keys that nobody kept. Every endpoint password was re-entered by hand.

---

## 5. Java 25 in practice

IBM's support announcement gives the timeline and the actions:

| Period | Maximo Manage runtime |
|---|---|
| Up to February 2025 (8.6, 8.7, 9.0, early 9.1) | Java 11 in Java 8 compatibility mode |
| March 2025 to March 2026 | Java 17 |
| April 2026 feature release onwards (9.2) | Java 25 only, no compatibility mode |

IBM's action list:
1. Recompile Java customisations with Java 25.
2. Upgrade conflicting JARs (ant.jar is named).
3. Move Maximo industry solutions and add-ons to their Java 25 versions.
4. Test customisations, reports, automation scripts and web services.

IBM also upgraded the Liberty runtime to support Java 25.

**What usually breaks:** your own business logic usually compiles. Failures come from around it: old third-party libraries, APIs removed or restricted in newer Java, reflection techniques that the module system no longer allows. Hence the rule: **rebuild the customisation archive from source**, and rebuild it again after every rehearsal fix.

**Where custom classes hide** (from discovery):
- `MAXOBJECT.CLASSNAME`, `MAXATTRIBUTE.CLASSNAME` (field and object classes)
- `CRONTASKDEF.CLASSNAME` (cron tasks)
- integration processing classes, user exits and handlers
- custom UI controls and beans in the archive

**Automation scripts** are not compiled into the archive, so nothing fails at build time. Group them by language (`SELECT scriptlanguage, COUNT(*) FROM autoscript GROUP BY scriptlanguage`) and test each family on the target. Partners report script engine differences for older JavaScript scripts on newer Java.

---

## 6. Identity and integrations

In 9.2:
- user and group data live only in the relational database;
- the core-to-Manage user synchronisation is removed (except for Real Estate and Facilities), with its cron task and status page;
- the user creation, workspace assignment and role assignment API families are removed.

**Consequence:** any joiner/mover/leaver script or identity integration that calls those APIs fails after the upgrade. Find every caller in discovery and agree the replacement, whether that is your identity provider's group synchronisation or a supported interface listed in IBM's documentation for your release.

**Authentication.** In the suite, API keys are IBM's supported route for integration clients; BASIC and MAXAUTH header authentication from 7.6.1 should not be relied on (test what your release still accepts). Integrations that send a username and password must move to API keys. A Base64 MAXAUTH header is trivially decoded, so this is a security improvement as well as a requirement.

**The MCP server** adds a new integration surface: AI agents call Manage with API keys. Treat agents as integration clients: their own keys, least privilege, expiry, and a named owner.

---

## 7. DB2 inside the upgrade

If DB2 runs inside the cluster:

| Decision | Guidance |
|---|---|
| Resource type | Use `Db2uInstance`; `Db2uCluster` is deprecated |
| Archive log storage | Size it from your log volume; do not leave the default |
| Storage access modes | Choose carefully; some cannot change after creation |
| DB2 11 to 12 | Partner sources report a DB2 Warehouse licence file and an upgrade flag are required, or DB2 12 runs on a 30-day trial. **Verify with IBM before relying on it** |
| MongoDB | Still a dependency in 9.2 with its own version, backup and recovery plan |

**Attached documents** need storage every Manage pod can read and write: a ReadWriteMany volume, mounted through the Manage workspace, with the attached-document path properties pointing to it. With ReadWriteOnce storage the first pod starts and the others stay Pending. Since Manage 9.1, attachments can also be stored in object storage (S3 or Azure Blob), which removes the shared volume from the design.

Database placement, high availability and recovery on Azure and AWS are covered in the two database guides of this series.

---

## 8. Rehearsing a one-way door

Activation cannot be undone on the database it touched, so rehearse on copies:

1. Restore a fresh copy of production for each rehearsal.
2. Run the full ladder with the pinned catalog and the stored keys.
3. Time every rung.
4. Throw the copy away.

Three rehearsals: the first finds problems, the second proves fixes, the third proves timing. Practitioners report the same rehearsal failures repeatedly: activation against the wrong copy, an archive not rebuilt after the last fix, an Integrity Checker report never clean, and custom triggers left enabled.

The operators offer a failure-control rollback that restores the database and images, but it is slow. A good rehearsal is faster than any rollback.

### The go-live night

| Step | Duration source |
|---|---|
| Freeze | Agreed change window |
| Final backup | Measured in rehearsal 3 |
| Restore | Measured in rehearsal 3 |
| Activate | Measured in rehearsal 3 |
| Smoke tests | Scripted, by role |
| Business checks | Owners on call |
| Go / no-go | Named decision maker |

### Where the time really goes (synthetic plan)

| Workstream | Typical duration |
|---|---|
| Cluster and suite build | Days to two weeks |
| Customisations and Java 25 | About four months |
| Integrations and identity | About three months, overlapping |
| Rehearsals | Three, spread over the last third |

Staff the plan accordingly: one platform engineer can build the cluster; the custom code, integrations and testing need people who know the business for most of the programme.

---

## 9. A rehearsal log template

| Field | Rehearsal 1 | Rehearsal 2 | Rehearsal 3 |
|---|---|---|---|
| Catalog version | pinned | same | same |
| Database copy taken | date/time | | |
| Keys used | vault reference | same | same |
| Archive build | build N | N+1 | N+2 |
| Restore duration | | | |
| Activation duration | | | |
| Defects found / fixed | | | |
| Validation by role passed | | | |
| Go/no-go rehearsed | — | — | yes |

The log turns three rehearsals into evidence a steering group can read.

---

## 10. Common questions

**Can we stay on Java 17 for a while?** Not on 9.2 feature releases from April 2026; IBM states they are based exclusively on Java 25 with no compatibility mode. Plan the rebuild as part of the upgrade.

**Our customisations were written by a partner who has gone. What now?** Discovery should have found the source. If it is lost, decompiling is a legal and quality risk; plan to rewrite the logic, often as automation scripts.

**Do automation scripts need Java 25 changes?** They are not compiled into the archive, but they run on the new platform. Test every family; older JavaScript scripts deserve particular attention.

**Is the MCP server a security risk?** It is an integration surface like any other. Treat agents as integration clients with their own API keys, least privilege, expiry and an owner.

**What if activation fails half-way in production?** That is why the original database copy is preserved and the go/no-go point exists. Restore the copy, reconnect the old servers, and analyse.

---

## 11. Pitfalls practitioners report (generalised)

| Pitfall | Prevention |
|---|---|
| Activation run against the wrong database copy | Name copies by date and purpose; check before activating |
| Customisation archive not rebuilt after a fix | Build from source on every change; record the build number |
| Integrity Checker never fully clean | Make "clean" a gate, not a goal |
| Custom triggers left enabled during upgrade scripts | List and disable per IBM guidance; re-enable and test after |
| Encryption keys regenerated and lost | Set keys explicitly before the first activation |
| User provisioning broken after upgrade | Find callers of removed APIs in discovery |
| Attached documents missing for two of three pods | ReadWriteMany storage or object storage, decided in design |

---

## Template to copy: rehearsal pack

Keep one workbook per programme, suggested name `upgrade-rehearsal-pack.xlsx`, with three sheets: the rehearsal log from section 9, the pre-activation check results (one column per rehearsal, one row per check above), and the go-live night timetable from section 8 with measured durations. By rehearsal three, the timetable column is filled with real numbers rather than estimates, and the go/no-go decision maker signs the sheet.

---

## Sources

- IBM Support, "IBM Maximo Manage transition to Java 25: Maximo Application Suite 9.2 support announcement": https://www.ibm.com/support/pages/ibm-maximo-manage-transition-java-25-maximo-application-suite-92-support-announcement
- IBM, "Introducing Maximo Application Suite 9.2" (25 June 2026): https://www.ibm.com/new/announcements/introducing-maximo-application-suite-9-2
- IBM Maximo Application Suite CLI, "Migration from EAM 7 to MAS 9": https://ibm-mas.github.io/cli/examples/eam-migration/
- IBM Maximo Application Suite CLI, "Maximo Operator Catalog" (automatic approval, dated catalogs): https://ibm-mas.github.io/cli/catalogs/
- IBM Docs, "Upgrading Maximo Application Suite" (n-1 upgrade policy): https://www.ibm.com/docs/SSRHPA_cd/appsuite/install/upgrade.html
- Microsoft Learn, "Deploy IBM Maximo Application Suite on Azure" (OpenShift version guidance): https://learn.microsoft.com/en-us/azure/architecture/example-scenario/apps/deploy-ibm-maximo-application-suite
- IBM Docs, "What's new in Maximo Manage 9.1" (attachments in object storage): https://www.ibm.com/docs/SSLPL8_cd/com.ibm.mam.doc/overview/c_wn_manage_91.html
- IBM Community blog, "Maximo Integrations in MAS 9.1 and 9.2: What Really Changed" (3 Dec 2026), community.ibm.com (identity and API changes)
- IBM Community, thread on upgrading 7.6.1.2 to MAS 9.1 and encryption keys (Sept 2025), community.ibm.com; IBM technote on crypto/cryptox key mismatch (Apr 2025)
- IBM technote, "How to set attached documents file storage in Maximo Manage" (Jul 2026), ibm.com/support

---

*Disclaimer: this article gives general information only, not professional advice. All organisations and figures in the examples are synthetic. Release details change frequently; validate every point against IBM's documentation and compatibility reports for your exact catalog, and with your own testing. Items marked as partner reports must be verified with IBM before use. SCAITECHS LTD accepts no responsibility for errors in calculations, information or advice, or for decisions based on this content. IBM, Maximo and Db2 are trademarks of IBM. Red Hat and OpenShift are trademarks of Red Hat, Inc.*
