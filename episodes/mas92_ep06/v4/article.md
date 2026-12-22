# Choosing the Maximo Database on AWS

*By Flavio Negri, SCAITECHS LTD*

Aurora is a brilliant database. It is not a database Maximo Manage supports. Manage supports three families, DB2, ORACLE and SQL SERVER, and that rule survives every cloud modernisation programme that would like all databases on PostgreSQL by next year. The second surprise on AWS is the migration tooling: the AWS Database Migration Service loads DB2 targets only from DB2 sources, so it will not convert ORACLE or SQL SERVER to DB2 for you.

This guide builds the AWS shortlist for the Maximo Manage database, explains what a managed database service really changes for Maximo, covers DB2 on EC2 and in the cluster, S3 for attachments and backups, the quotas and prerequisites that stop installations, and ends with a scored matrix for an ORACLE estate and the questions to send IBM. The Azure equivalent is the previous guide; storage performance arithmetic is in the AWS sizing guide.

---

## 1. What is off the list

- **PostgreSQL and Aurora are not Maximo Manage databases.** A reporting copy for analytics is a separate conversation; the main database must be DB2, ORACLE or SQL SERVER at versions IBM lists in its compatibility reports.
- **The upgrade keeps your engine.** Same engine, new home, is the lowest-risk path; a move to DB2 is its own project.

Write the first point into the cloud team's roadmap so the Maximo database is not scheduled for a migration it cannot make. Compatibility is a list of combinations IBM actually tested, release by release.

| If you run today | Lowest-risk AWS home |
|---|---|
| SQL SERVER | SQL SERVER on Amazon RDS or on EC2 |
| ORACLE | ORACLE on Amazon RDS or on EC2 |
| DB2 | DB2 on Amazon RDS, on EC2, or in the OpenShift cluster |

---

## 2. The AWS shortlist

| Option | Host access | Who patches | Standby |
|---|---|---|---|
| Amazon RDS for SQL SERVER | No | AWS, in your maintenance window | Multi-AZ |
| Amazon RDS for ORACLE | No | AWS, in your maintenance window | Multi-AZ |
| Amazon RDS for DB2 | No | AWS, in your maintenance window | Multi-AZ (synchronous standby in another zone) |
| Your engine on EC2 | Yes | You | You build it (HADR, Data Guard, Always On) |
| DB2 in the OpenShift cluster (ROSA or self-managed) | Via operator | Operator and you | HADR you design |

Keep the database in the cluster's virtual network, in private subnets, with security groups that admit only the suite's pods. Every hop between Manage and its database shows up in every screen.

For managed RDS services, **get IBM's support position for Maximo Manage at your release in writing before the purchase order**.

**Diagram for the illustrator (tile grid):** 24 outlined service tiles in AWS orange outlines (no logos). Most grey out row by row; five remain lit as above; a tile "Aurora PostgreSQL" carries a red "not a Manage database" tag.

---

## 3. What "managed" really means for Maximo

### Settings you can reach, and settings you can't

Maximo depends on database settings: registry variables on DB2, initialisation parameters on ORACLE, isolation and collation settings on SQL SERVER. On RDS you change settings through parameter groups, and only those the service exposes.

**Action:** list every setting in IBM's Maximo guidance for your engine and confirm each one is reachable on the service.

```sh
aws rds modify-db-parameter-group --db-parameter-group-name maximo-db2 \
    --parameters "ParameterName=<name>,ParameterValue=<value>,ApplyMethod=pending-reboot"
# pending-reboot changes wait for a reboot; the maintenance window does not do it for you.
# Plan the outage, then reboot the instance yourself:
aws rds reboot-db-instance --db-instance-identifier <id>
```

*Illustrative: check parameter names in the RDS documentation for your engine.*

### Patching and versions

- Engine patches arrive on the provider's schedule inside your maintenance window. Align it with the Maximo release calendar; never month-end.
- Decide deliberately about **automatic minor version upgrades**. IBM supports specific versions; an automatic upgrade can move you outside the list unnoticed.
- Choose **current-generation instance classes** from the service's list for your engine. Older sizing documents name superseded classes.

### Recovery

RDS for DB2 offers a Multi-AZ standby in another zone with synchronous replication; AWS describes failover in as little as 60 seconds with no data loss (AWS RDS for DB2 FAQs). Test it with Maximo connected, at a busy hour, in a rehearsal environment: watch screens, cron tasks and integration queues recover, not just the login page.

### Licensing

RDS for DB2 can use your own IBM licences (BYOL) or hourly licences through AWS Marketplace, priced per core. Existing licences with support often favour BYOL; a fresh purchase may favour hourly, which turns an up-front cost into a running one you can stop. Model both over five years, including the standby instance.

---

## 4. DB2 on EC2, or in the cluster

- **On EC2:** HADR primary and standby in two availability zones, each with its own block storage. Block volumes are zonal; the standby, not a moving volume, is your zone recovery. Send backups and archive logs to S3, copy to a second region if the recovery target requires it, and rehearse a full restore onto fresh instances.
- **In the cluster:** the same zone rule applies (see the minute-by-minute zone failure in the Azure guide). Use block storage classes sized for IOPS, not just capacity. If you need shared files for attachments rather than S3, use a shared file system that many pods can mount.

Self-run means patching, backups, monitoring and licences are yours. For a team fresh from an ORACLE-to-DB2 conversion, familiarity can be worth more than convenience.

---

## 5. The tooling trap

| Move | AWS Database Migration Service |
|---|---|
| ORACLE → RDS for ORACLE | Supported (homogeneous) |
| SQL SERVER → RDS for SQL SERVER | Supported (homogeneous) |
| DB2 → RDS for DB2 | Supported |
| ORACLE or SQL SERVER → DB2 | **Not supported**: DB2 targets only from DB2 LUW or DB2 for z/OS sources |

An engine change on AWS is a conversion project like anywhere else: Maximo creates the DB2 schema, an ETL tool loads the data, and the stored SQL is rewritten and proven first (see the ORACLE to DB2 guide).

For same-engine moves, native methods are often simpler: RDS for SQL SERVER can restore native backups from S3; ORACLE has its export and import tools. Time them in rehearsal with Maximo stopped, and keep the source untouched until sign-off.

---

## 6. S3: attachments, backups, exports

**Diagram for the illustrator (data-flow map):** Manage pods → database (blue arrow); Manage → S3 bucket "attachments" (orange outline); database → S3 bucket "backups" with a lifecycle arrow into an archive tier; Manage → S3 "exports".

- **Attachments.** Manage supports S3 for attached documents through its own configuration, removing the shared file volume. In many estates attachments outweigh the database: drawings, photos, certificates, signed permits.
  - Migrate documents in bulk before cutover, then only the delta.
  - Reconcile attachment records against objects in the bucket.
  - Test restoring a record *with* its documents.
- **Backups and archive logs** to a separate bucket with lifecycle rules.
- **Edition limits.** On RDS for DB2, Standard Edition tops out at much smaller instance classes than Advanced Edition (AWS instance class table, Dec 2026). If the database may outgrow them, decide the edition now.
- **Exports.** Since Manage 9.1, background export of large lists can write files to S3.
- **Bucket hygiene:** encryption on, versioning on, access limited to the suite's identity.

---

## 7. Quotas and prerequisites

IBM's prerequisites for installing the suite on AWS include:

- [ ] an installation identity with the required permissions
- [ ] an SSH key pair
- [ ] the licence file in an S3 bucket
- [ ] the IBM entitlement key
- [ ] the Red Hat pull secret
- [ ] raised service quotas

**Quotas say no before IBM does.** The suite creates many instances and volumes; default quotas for vCPUs, block storage, elastic addresses and load balancers are often too low. Request increases a week ahead. A rehearsal environment next to production can double what you need.

If this list is more than your team wants to own, IBM also offers the suite as a service on AWS (see the platform guide); the prerequisites become IBM's and your work moves to integrations and testing.

---

## 8. Scoring the survivors: an ORACLE estate

### Worked example (synthetic weights)

| Criterion | Weight | RDS for ORACLE | ORACLE on EC2 | DB2 on RDS (after conversion) |
|---|---|---|---|---|
| Upgrade risk | 30 | 5 | 5 | 2 |
| Recovery design | 25 | 4 | 3 | 4 |
| Operating effort | 20 | 4 | 2 | 4 |
| Five-year cost | 15 | 2 | 3 | 4 |
| Written IBM support | 10 | 3 | 4 | 3 |
| **Total** | 100 | **3.90** | **3.50** | **3.30** |

RDS for ORACLE: (5×30 + 4×25 + 4×20 + 2×15 + 3×10) / 100 = 390 / 100 = 3.90.

### Sensitivity: a licence renewal on the table

Reweight to upgrade risk 20, recovery 20, effort 15, five-year cost 35, support 10:

| | RDS for ORACLE | ORACLE on EC2 | DB2 on RDS |
|---|---|---|---|
| Total | 3.40 | 3.35 | **3.50** |

DB2 moves narrowly to the top. That is the conversation to have with finance, with discovery's conversion estimate beside you.

---

## 9. Questions for IBM, in writing

1. Is this managed service supported for Maximo Manage at our release?
2. Which required settings must be reachable, and are they on this service?
3. Which suite applications may share it?
4. Which recovery approach does IBM support for it?

And one for your own records: if we leave this service, how do we take the database with us? Snapshots and native backups answer differently per engine.

---

## 10. A recovery design per data store (example for RDS for ORACLE)

| Store | Method | Recovery point target | Recovery time target | Test |
|---|---|---|---|---|
| ORACLE (Manage) | RDS Multi-AZ; automated backups; cross-region snapshot copy | Seconds to minutes | Minutes (zone); hours (region) | Quarterly failover, annual region restore |
| MongoDB | Managed service or in-cluster with backups | Hours | Hours | Quarterly restore |
| Attachments | S3 with versioning; cross-region replication if needed | Minutes | Minutes | Restore a record with documents |
| Secrets and keys | Secrets manager outside the cluster | n/a | Minutes | Rebuild non-production from secrets |

*Targets are illustrative; agree yours with the business.*

---

## 11. Common questions

**Can we keep Maximo 7.6.1 on EC2 while we plan?** Yes, as a hosting move. It buys time, not support, and it is not the upgrade.

**Is RDS Custom an option?** Not for ORACLE: AWS ends support for RDS Custom for Oracle on 31 March 2027, so if you need host access, plan for ORACLE on EC2. For SQL SERVER, it gives more host access than standard RDS; treat it as a separate option with its own IBM support question.

**Do we need the same engine version on RDS as on premises?** Use a version IBM lists for your Maximo release; matching your current version simplifies the move, but the list decides.

**Where do Maximo's database-specific settings go on RDS?** Into parameter groups and option groups, where exposed. Anything not exposed is a question for IBM before you commit.

---

## 12. Worked example: ORACLE estate to RDS for ORACLE (synthetic)

| Step | Detail |
|---|---|
| Constraints | Region approved; IBM confirms Manage support for the RDS engine version at the target release in writing; all required ORACLE parameters available through parameter groups |
| Instance | Current-generation memory-optimised class; storage above the 200 GiB gp3 threshold for a 12,000 IOPS baseline |
| Recovery | Multi-AZ; failover tested with Manage connected; cross-region snapshot copy for regional recovery |
| Migration | ORACLE export and import, rehearsed three times; source kept read-only until sign-off |
| Attachments | Moved to S3 through Maximo's settings |
| Quotas | Raised a week before installation in both regions |
| Result | No engine change during the upgrade; DB2 left as a future option to revisit at licence renewal |

---

## 13. Pitfalls checklist

- [ ] Nobody has scheduled the Maximo database for Aurora or PostgreSQL
- [ ] Every required database setting confirmed reachable on the service
- [ ] Automatic minor version upgrades decided deliberately
- [ ] DMS not planned for an engine change to DB2
- [ ] Standby sized the same as the primary
- [ ] Attachments, backups and exports in encrypted, versioned buckets
- [ ] Quotas raised in every region and environment
- [ ] IBM's answers filed with dates

---

## Glossary

| Term | Meaning in this guide |
|---|---|
| Amazon RDS | AWS's managed relational database service; for Maximo Manage the relevant engines are DB2, ORACLE and SQL SERVER |
| Multi-AZ | An RDS standby in a second availability zone, kept in step synchronously and promoted on failure |
| Parameter group | The only route to database settings on RDS; it exposes some settings, not all |
| Standard / Advanced Edition | RDS for DB2 editions; Standard is capped at smaller instance classes |
| Bring your own licence / hourly licence | Using IBM licences you already own, or paying per core per hour through AWS Marketplace |
| AWS DMS | Database Migration Service; loads DB2 targets only from DB2 sources |
| Recovery point / time target | How much recent data may be lost, and how long Maximo may be down |

---

## Key takeaways

1. Aurora and PostgreSQL are not Maximo Manage databases.
2. RDS services trade host access for managed patching and Multi-AZ recovery; check every required setting is reachable.
3. AWS DMS loads DB2 targets only from DB2 sources: an engine change is your own conversion project.
4. Use S3 for attachments, backups and exports, with encryption and versioning.
5. Raise quotas early; IBM's AWS prerequisites are a checklist, not a formality.
6. Get IBM's support position in writing, dated.

**Where this fits in the series.** Discovery produces the evidence; the ORACLE to DB2 and reports guides convert what you have; the guide on what 9.2 really changes and the OpenShift guide cover the upgrade and the new operating model; the platform, database and sizing guides turn decisions into a design you can build and defend.

---

## Copy-ready checks and the template

Before the design is signed, confirm on the AWS side what the service really offers in your region (the engine names for RDS for DB2 are `db2-se` and `db2-ae`):

```sh
# Engine versions on offer, to compare with IBM's compatibility reports for your release
aws rds describe-db-engine-versions --engine db2-ae --region <region> \
  --query "DBEngineVersions[].EngineVersion" --output text

# Instance classes on offer for that engine and edition (check the edition cap here)
aws rds describe-orderable-db-instance-options --engine db2-ae --engine-version <version> --region <region> \
  --query "OrderableDBInstanceOptions[].DBInstanceClass" --output text

# On an existing instance: is automatic minor upgrade where you decided it should be?
aws rds describe-db-instances --db-instance-identifier <id> --region <region> \
  --query "DBInstances[0].[DBInstanceClass,MultiAZ,AutoMinorVersionUpgrade]"
```

**Template to copy: the database decision sheet** (suggested file name `maximo-database-aws.xlsx`). Sheet one is the scoring matrix from section 8 with weights in their own column and totals as `=SUMPRODUCT(weights, scores)/SUM(weights)`; copy it once for the licence-renewal sensitivity. Sheet two lists every database setting IBM's Maximo guidance asks for, with a column "reachable in the parameter group: yes / no". Sheet three holds the questions for IBM and the exit question, each with answer, source and date.

---

## Sources

- AWS documentation, "Using IBM Db2 LUW as a target for AWS DMS" ("only supports Db2 LUW as a target when the source is either Db2 LUW or Db2 for z/OS"): https://docs.aws.amazon.com/dms/latest/userguide/CHAP_Target.DB2.html
- AWS, "Amazon RDS for Db2 FAQs" (licensing, Multi-AZ): https://aws.amazon.com/rds/db2/faqs/
- AWS documentation, "Amazon RDS for Db2 instance classes" (classes per edition; r7i/m7i alongside r6i/m6i): https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/Db2.Concepts.General.InstanceClasses.html
- AWS documentation, "Amazon RDS for Db2": https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/CHAP_Db2.html
- AWS documentation, "Overview of parameter groups" (changes that wait for a reboot): https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/parameter-groups-overview.html
- AWS documentation, "RDS Custom for Oracle end of support" (31 March 2027): https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/RDS-Custom-for-Oracle-end-of-support.html
- IBM, "IBM Db2 is now available on Amazon RDS": https://www.ibm.com/new/announcements/ibm-db2-is-now-available-on-amazon-rds
- IBM Docs, "Prerequisites for installing Maximo Application Suite on AWS" and "Configuring S3 storage" for attachments, ibm.com/docs
- IBM Docs, "What's new in Maximo Manage 9.1" (exports to S3): https://www.ibm.com/docs/SSLPL8_cd/com.ibm.mam.doc/overview/c_wn_manage_91.html
- Red Hat Cloud Experts, "Maximo Application Suite on ROSA": https://cloud.redhat.com/experts/rosa/mas/

---

*Disclaimer: this article gives general information only, not professional advice. All organisations, figures and weights are synthetic or illustrative. Support statements and service features change; confirm them in writing with IBM and AWS for your release. SCAITECHS LTD accepts no responsibility for errors in calculations, information or advice, or for decisions based on this content. IBM, Maximo and Db2 are trademarks of IBM. AWS, Amazon RDS, Aurora and S3 are trademarks of Amazon.com, Inc. or its affiliates. ORACLE is a trademark of Oracle Corporation; SQL SERVER is a trademark of Microsoft.*
