# The Upgrade Didn't Break Maximo. It Broke What You Added: Customisations From Maximo 7.6.1.x to Maximo Application Suite 9.2

*By Flavio Negri, Director and Chief Architect, SCAITECHS LTD*

For six weeks after an upgrade, emergency work orders could be saved without a contact phone number. The rule that prevented it was still in the customisation register. Its Java class simply wasn't in the new deployment. Nothing logged an error and no test failed. A supervisor found it after 212 records. (The example is synthetic; the pattern is not.)

An upgrade rarely breaks the product. It breaks what you added, and usually silently. This guide is the method for taking customisations from Maximo 7.6.1.x to Maximo Manage in Maximo Application Suite 9.2: what counts, why this upgrade is different, how to build the inventory in a day, how to sort it with evidence, what to do with each type, how the customisation archive works, how to make silent failures loud, and how to make the next update routine.

## 1. What counts as a customisation

Ask a team what they've customised and you'll hear "a few Java classes". That's the tip of the iceberg.

| # | Type | Where it lives |
|---|---|---|
| 1 | Java classes (objects, fields, cron tasks, actions, beans) | Files, registered in metadata |
| 2 | Database configuration: custom objects, attributes, indexes, domains | Metadata tables |
| 3 | Automation scripts and launch points | Database |
| 4 | Application screens changed in Application Designer | Database (presentation XML) |
| 5 | SQL stored as data: queries, relationships, conditions | Database |
| 6 | Integrations: object structures, channels, services, endpoints, exits | Database and files |
| 7 | Reports | Report designs and database |
| 8 | Cron task instances | Database |
| 9 | Escalations | Database |
| 10 | Workflows | Database |
| 11 | Security groups, conditions and data restrictions | Database |
| 12 | System properties, JSPs, XML property files, third-party JARs, add-ons | Database and files |

**Diagram for the illustrator (hero):** an iceberg. Above the waterline: "Java classes, 38". Below it, eleven labelled layers, and a counter "450 items" (the 488 in the synthetic tally less the 38 classes).

Configured isn't the same as safe. A screen built in Application Designer, or a relationship with hand-written SQL, is as much yours as any class. The vendor didn't write it, so the vendor's upgrade won't test it.

## 2. Why this upgrade is different

| Area | Maximo 7.6.1.x | Maximo Manage 9.2 |
|---|---|---|
| Deployment | Rebuild EAR files, redeploy | Customisation archive built into images by the operator |
| Java | Java 8 typically | Java 25 only, from the April 2026 feature release |
| Identity | Maximo users and groups, often LDAP-synchronised | Suite-level users; practitioners report 9.2 removed some user-management APIs and the old user sync |
| Integrations | Basic or native authentication common | API keys; new endpoints |
| Reports | BIRT engine of the 7.6.1 era | BIRT 4.21 with the Java 25 move in 9.2, per IBM; IBM expects no functional impact but asks you to test existing reports |
| Product scope | As of your fix pack | Years of new features that may replace what you built |

Two discovery items catch teams out:

- **Add-ons that aren't available for the new release** must be deactivated and removed before the upgrade can proceed, according to practitioner upgrade notes. Find them in discovery.
- **Integrity Checker:** run it in report mode on a copy of production now, and keep running it until it is clean. Make sure no database configuration changes are pending.

## 3. Build the inventory in a day

Most of it is already in the database. These queries are read-only; table and column names are as in Maximo 7.6.1 (check yours).

```sql
-- Custom Java registered in metadata
SELECT 'OBJECT' AS kind, objectname AS item, classname FROM maxobjectcfg
 WHERE classname NOT LIKE 'psdi.%' AND classname NOT LIKE 'com.ibm.%'
UNION ALL
SELECT 'FIELD', objectname || '.' || attributename, classname FROM maxattributecfg
 WHERE classname IS NOT NULL AND classname NOT LIKE 'psdi.%' AND classname NOT LIKE 'com.ibm.%'
UNION ALL
SELECT 'CRON', crontaskname, classname FROM crontaskdef
 WHERE classname NOT LIKE 'psdi.%' AND classname NOT LIKE 'com.ibm.%'
UNION ALL
SELECT 'ACTION', action, value FROM action
 WHERE type = 'CUSTOM' AND value NOT LIKE 'psdi.%' AND value NOT LIKE 'com.ibm.%';

-- Scripts, active launch points, custom fields, unattended processes
SELECT 'SCRIPT' AS kind, COUNT(*) AS n FROM autoscript
UNION ALL SELECT 'LAUNCHPOINT', COUNT(*) FROM scriptlaunchpoint WHERE active = 1
UNION ALL SELECT 'CUSTOM FIELD', COUNT(*) FROM maxattribute WHERE userdefined = 1
UNION ALL SELECT 'CRON ACTIVE', COUNT(*) FROM crontaskinstance WHERE active = 1
UNION ALL SELECT 'ESCALATION ACTIVE', COUNT(*) FROM escalation WHERE active = 1
UNION ALL SELECT 'WORKFLOW ACTIVE', COUNT(*) FROM wfprocess WHERE active = 1;
```

(On SQL SERVER use `+` instead of `||`.) Add: object structures and endpoints, report designs, security groups with conditions, and system properties whose values differ from the defaults. For changed screens, compare each application's presentation with the product baseline of your fix pack.

**Then inventory the disk.** Class files nobody registers, registrations pointing at missing classes, JSPs, XML property files and JARs dropped in years ago don't show in any metadata query. Lay a clean installation of the same release and fix pack beside your deployed one and list every file that differs or exists only on your side. Each difference goes into the register with an owner. A file with no owner is a risk with no one to fix it.

**Synthetic tally after one afternoon:** 38 classes, 74 scripts, 211 custom fields, 19 changed screens, 23 active cron tasks, 31 escalations, 12 workflows, 14 integrations, 66 reports: 488 objects in all.

## 4. Sort it with evidence

Every item gets one verdict:

| Verdict | Meaning | Evidence required |
|---|---|---|
| Retire | Nobody uses it, or the business changed | Zero usage over 30 days; business owner's signature |
| Replace | Product or plain configuration now does it | A demonstration on the target release |
| Convert | Same behaviour, different form (for example Java to script) | Business test cases pass on both |
| Keep | Still needed as is | A negative test and an owner |

**Diagram:** a sorting belt; items drop into four bins with running counters.

### How to prove nobody uses something

- **Cron tasks** record their last run.
- **Reports** have a usage log in Maximo; count runs per report over the last year.
- **Scripts and classes:** switch on their logger in production for 30 days and count hits. Zero hits plus no owner goes on the retire list.
- **Screens and fields:** count non-null values in custom fields; a field that has been empty for three years tells its own story.

```sql
-- Report usage over the last 12 months (check table and columns for your release)
SELECT reportname, COUNT(*) AS runs, MAX(enddate) AS last_run
  FROM reportusagelog
 WHERE enddate > CURRENT DATE - 365 DAYS   -- DB2; ORACLE: SYSDATE - 365; SQL SERVER: DATEADD(day, -365, GETDATE())
 GROUP BY reportname
 ORDER BY runs;
```

### Look hard at "replace"

A custom field class that defaulted values, a script that hid fields by status, a report that only filtered a list: plain configuration (conditional UI, defaults, data restrictions, saved queries) often does these today.

**Synthetic result:** the 488 objects were first grouped into 230 register items, because one requirement often spans several objects (a custom field, its script and its screen change are one item, tested together). The 230 items became 61 retire, 27 replace, 48 convert, 94 keep. Over a third of the upgrade testing disappeared before anyone wrote a test.

## 5. Type by type

| Type | Main risk in this upgrade | Action |
|---|---|---|
| Java classes | Not rebuilt for Java 25, or not in the archive | Recompile from source and package, or convert |
| Automation scripts | Behaviour, especially Java library calls | Negative test for each |
| Application Designer screens | Product changes merged with yours lose something | Compare with the product screen; re-apply |
| Stored SQL | New columns or behaviour; dialect only if the engine changes | Run the daily-use queries |
| Integrations | Authentication and endpoints change | Move to API keys; replay real production messages |
| Reports | Newer BIRT engine | Open and run every kept report with real parameters |
| Workflows | Paths not walked in testing | Walk every path, including rejections and timeouts |
| Escalations | Conditions select different records | Compare selected record counts; check actions fire |
| Cron tasks | Wrong run-as user or schedule | Confirm user, schedule and outputs |
| Security conditions | Restrictions no longer restrict | Test as users from each group |
| Email and communication templates | Customised templates not carried over | Practitioner notes say re-apply some by hand: check each |

### Integrations in more detail

Integrations are the customisation type most likely to fail on the first morning, because the failure happens in somebody else's system.

1. **List every external caller.** For each one: the endpoint it calls, the object structure or service, the authentication it uses today, and who owns the calling system.
2. **Authentication.** In Maximo Application Suite, REST calls authenticate with API keys sent in a header. Keys belong to a user, so create one integration user per external system, give it a security group with only the object structures it needs, and set an expiry.
3. **Endpoints.** URLs change with the new platform. Give each calling team the new address, the new key and a test window well before Go-Live.
4. **Outbound.** Check endpoints, certificates and any user exits or processing scripts on publish channels. Certificates must be imported into the new platform.
5. **Replay.** Capture a day of real production messages before the rehearsal and replay them into the upgraded system. Compare the results record by record.
6. **Error handling.** Confirm where failed messages go and who is alerted. An inbound queue that silently fills is the integration version of a missing class.

### Reports in more detail

For every report on the keep list:

1. Open the design in a report designer that matches the target BIRT version, and fix anything the newer engine rejects.
2. Run it on the upgraded system with the same parameters as production and compare totals, not layouts.
3. Check the security behaviour: a report that relied on a site filter in its where clause must still apply it.
4. Re-import and re-grant: report security and scheduled report jobs are configuration too.

Reports with no runs in the last year are retire candidates; don't spend upgrade effort on them.

## 6. The customisation archive

The customisation archive is a zip that mirrors the Maximo installation's folder structure: classes where the business object classes live, property files, database scripts and additional files. You reference it in the Manage configuration and the operator builds it into the Manage images. IBM recommends versioning archives.

**Diagram:** a zip icon unfolding into a folder tree mirroring the Maximo install, with a version tag.

Four rules:

1. **Build it from version control by a script, never by hand.**
2. **One version number per build.** Production must be traceable to a commit.
3. **Promote the same archive** through development, test and production, so what you tested is what goes live.
4. **Rebuild it for Java 25.** "Still works on Java 8" is not evidence on Java 25, and IBM's guidance is to recompile.

If you can't rebuild a class because the source is lost, that is your decision made: convert or retire it now.

Host the archive where the cluster can reach it at build time, with access controlled like any release artefact. If the build can't fetch it, the update stops.

## 7. Make silent failures loud

### The test pyramid for customisations

| Layer | What | Synthetic count |
|---|---|---|
| Base | One **negative test** per customisation: is the invalid case refused? | 142 |
| | End-to-end business scenarios | 36 |
| | Integration replay with real production messages | 14 |
| Top | Reconciliation of business totals | 8 |

The negative test is the one that catches a missing class on day one. Write it in plain words first: *given an emergency job with no phone number, when I save, then I see the message and nothing is saved*. Then automate it.

### Canaries

After every deployment, an automated test tries to create a record that should be refused, and a query checks that it was:

```sql
SELECT CASE WHEN COUNT(*) = 0 THEN 'CUST-WO-012 PASS' ELSE 'CUST-WO-012 FAIL' END AS canary
  FROM workorder
 WHERE description = 'CANARY-EM-NOPHONE' AND worktype = 'EM' AND phone IS NULL;
```

If the canary got through, the deployment failed, whatever the logs say.

### Test as real users

Administrators bypass many conditions. Test as users from each security group.

### Make the logs loud

Ship server logs to monitoring and alert on the error codes that mean a custom class or script failed to load. A missing class should page someone within minutes.

## 8. After Go-Live: make updates routine

The suite receives updates far more often than Maximo 7.6 did. If each one needs a project, you'll never stop upgrading.

**The update loop:** filter the register for items the update touches → rebuild the archive automatically → run negative tests and canaries → reconcile → release. The target is days, not months.

| Role | Owns |
|---|---|
| Register owner | Every new customisation request; asks "can configuration do this?" |
| Technical lead | Archive build pipeline |
| Test lead | Regression pack and canaries |
| Business owner | Release sign-off |

## 9. Worked example (synthetic)

A university estates team on Maximo 7.6.1.3 moving to Maximo Application Suite 9.2.

| Weeks | Work |
|---|---|
| 1–2 | Inventory: metadata queries, disk comparison |
| 3–6 | 30-day usage logging; verdicts signed |
| 7–14 | Convert, rebuild the archive for Java 25, write negative tests |
| 15–18 | Two rehearsals on fresh production copies |
| 19 | Go-Live |

Results: 38 classes became 6. 142 negative tests and 12 canaries ran on every build. No silent failures after Go-Live, and their first suite update took eight days.

What they'd change: start the usage logging before the business case, because the retire list was the biggest saving; and write the negative tests while the people who remember the rules are still on the team.

## 10. Pitfalls

- Counting only Java classes.
- Inventorying the database but not the disk.
- Retiring on opinion instead of usage evidence.
- Building the archive by hand.
- Promoting a different archive to production from the one tested.
- Testing only the happy path, and only as administrator.
- Leaving integrations on old authentication until the rehearsal.
- No owner for the register after Go-Live.

## 11. Checklist

- [ ] All twelve types inventoried, database and disk
- [ ] 30-day usage evidence collected
- [ ] Every item has a verdict and an owner
- [ ] Add-ons checked for availability on 9.2
- [ ] Integrity Checker clean; no pending configuration
- [ ] Archive built from version control, versioned, rebuilt for Java 25
- [ ] Negative test per customisation; canaries for the risky ones
- [ ] Integrations moved to API keys; messages replayed
- [ ] Reports run on the new BIRT engine
- [ ] Workflows, escalations, cron tasks and security conditions re-proven
- [ ] Log alerting for class and script load failures
- [ ] Register owner named for life after Go-Live

## Take-away template: the customisation register

Suggested structure (we plan to publish a blank copy on our website):

- **Register tab:** one row per item, with a column for each of the twelve types, source (metadata query or disk comparison), objects and events, owner, 30-day usage hits, verdict (retire, replace, convert, keep), negative test ID, canary yes/no, Java 25 rebuild status.
- **Disk diff tab:** every file that differs from a clean installation of the same release and fix pack, with an owner.
- **Tests tab:** each negative test written as given / when / then, linked to its register row.
- **Loop metrics tab:** the three numbers per suite update (days from IBM release to production, customisations that failed a test, items that left the register), charted quarter by quarter for the sponsor.

## Disclaimer

General information only, not professional advice. Examples and numbers are synthetic. SQL is illustrative: confirm table and column names for your release and run it on a copy. SCAITECHS LTD accepts no responsibility for errors in calculations, information or advice in this article, or for decisions based on it.

## Sources (public pages, checked 22 December 2026)

1. IBM Support, "IBM Maximo Manage transition to Java 25 from Maximo Application Suite 9.2" (modified 29 April 2026): https://www.ibm.com/support/pages/node/7270573
2. IBM Support, "IBM Maximo Manage guidelines, diagnostics and testing when migrating from Java 17 to Java 25 in Maximo Application Suite 9.2" (modified 29 April 2026): https://www.ibm.com/support/pages/ibm-maximo-manage-guidelines-diagnostics-and-testing-when-migrating-java-17-java-25-maximo-application-suite-92
3. IBM, "Introducing Maximo Application Suite 9.2" (25 June 2026): https://www.ibm.com/new/announcements/introducing-maximo-application-suite-9-2
4. IBM Community, "Maximo 7.6.1.2 to MAS 9: what should we really watch out for" (discussion, Oct–Nov 2025): https://community.ibm.com/community/user/discussion/maximo-7612-mas-9-what-should-we-really-watch-out-for
5. Maximo Insider, "MAS 9.2 upgrade practitioner guide" (7 August 2026, modified 8 December 2026; partner source): https://ghost.maximoinsider.com/mas-9-2-upgrade-practitioner-guide/
6. TheMaximoGuys, "MAS 9.2 upgrade watch-list" (12 August 2026; partner source, used for the add-on and email-template notes): https://themaximoguys.ai/blog/mas-92-upgrade-watchlist
