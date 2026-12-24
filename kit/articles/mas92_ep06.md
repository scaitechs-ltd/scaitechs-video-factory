---
title: Choose the Right Maximo Database on AWS
lead: AWS offers many databases, but Maximo Manage supports only three families, and Aurora is not one of them. This article gives you the real shortlist, the questions that decide between a managed service and your own server, and a scoring method you can defend.
theme: maximo
photo: fiber
---
## Aurora and PostgreSQL Are Off the List

Maximo Manage supports DB2, ORACLE and SQL SERVER, at the versions IBM lists in its compatibility reports. Those reports show the combinations that IBM really tested, release by release.

Write this into the plan of your cloud team now. Otherwise somebody may schedule the Maximo database for a move to PostgreSQL that it cannot make. A copy for reports is a separate matter.

The upgrade also keeps your engine. **The same engine in a new home is the path with the lowest risk.** A move to DB2 is a project of its own, before or after the upgrade.

:::fig matrix
{"title":"The Lowest-Risk Home for Your Engine","alt":"Three engines and their homes on AWS. SQL SERVER: Amazon RDS or EC2. ORACLE: Amazon RDS or EC2. DB2: Amazon RDS, EC2 or inside the OpenShift cluster. Aurora and PostgreSQL are not Maximo Manage databases.","note":"Aurora and PostgreSQL: not databases for Maximo Manage.","heads":["Amazon RDS","EC2","In the cluster"],"rows":[{"icon":"database","label":"SQL SERVER","color":"sqlserver","cells":["Yes","Yes","No"]},{"icon":"database","label":"ORACLE","color":"oracle","cells":["Yes","Yes","No"]},{"icon":"database","label":"DB2","color":"db2","cells":["Yes","Yes","Yes"]}]}
:::

Amazon RDS is the managed database service of AWS. EC2 is a virtual server that you run yourself.

## Three Ways to Run It

:::fig columns
{"title":"Who Does the Work?","alt":"Three ways to run the database on AWS. Amazon RDS for SQL SERVER, ORACLE or DB2: no access to the host, AWS patches in your maintenance window, standby through Multi-AZ. Your engine on EC2: full host access, you patch, and you build the standby with HADR, Data Guard or Always On. DB2 in the OpenShift cluster: access through the operator, patching by the operator and you, and a standby with HADR that you design.","cols":[{"title":"Amazon RDS","icon":"cloud-cog","color":"blue","fit":"All three engines","points":[["y","AWS patches, in your window"],["y","Standby through Multi-AZ"],["n","No access to the host"]]},{"title":"EC2","icon":"server","color":"teal","fit":"All three engines","points":[["y","Full access to the host"],["-","You patch"],["-","You build the standby"]]},{"title":"In the cluster","icon":"boxes","color":"purple","fit":"DB2 only","points":[["-","Access through the operator"],["-","The operator and you patch"],["-","You design the standby (HADR)"]]}]}
:::

The usual standby tools on EC2 are HADR for DB2, Data Guard for ORACLE and Always On for SQL SERVER.

Keep the database in the same virtual network as the cluster, in private subnets. In the security group, let in only the worker nodes and your approved administration hosts. A security group normally sees the node, not the pod. Use OpenShift network rules to limit which projects can reach the database. Every extra step between Manage and its database shows on every screen.

:::warn
**Get IBM's position in writing before the purchase order.** Ask if IBM supports Maximo Manage, at your release, on the exact RDS service you want.
:::

## A Managed Service Takes Some Control Away

### Check That You Can Reach Every Setting

Maximo depends on database settings: registry variables on DB2, initialisation parameters on ORACLE, and isolation and collation on SQL SERVER. On RDS you change many settings through **parameter groups**, and only the ones that the service shows.

For SQL SERVER, isolation is an option of the database itself, and you choose the server collation when you create the instance. You cannot change that server collation later. Some features use option groups. Many changes wait for a reboot, and the maintenance window does not do that reboot for you.

List every setting in IBM's guidance for your engine, and confirm each one. If a setting is missing, ask IBM before you commit.

```sh
aws rds modify-db-parameter-group --db-parameter-group-name maximo-db2 \
    --parameters "ParameterName=<name>,ParameterValue=<value>,ApplyMethod=pending-reboot"
# Illustrative: check the parameter names for your engine

# pending-reboot changes wait for a reboot. Plan the outage, then reboot yourself:
aws rds reboot-db-instance --db-instance-identifier <id>
```

### Decide When Patches Arrive

- **Match the maintenance window** to your Maximo release calendar. Never use month-end.
- **Choose current instance classes** from the list for your engine. Older sizing documents name classes that have been replaced.

:::warn
**Decide about automatic minor upgrades on purpose.** IBM supports specific versions. An automatic upgrade can take you off the list without anyone noticing.
:::

### Test the Standby with Maximo Connected

RDS for DB2 offers Multi-AZ: a standby in another availability zone (a separate group of data centres in the same region), copied synchronously. AWS describes failover in as little as 60 seconds, with no data loss. Test it in a rehearsal environment at a busy hour. Watch the screens, cron tasks and integration queues recover, not just the login page.

### Compare Two Ways to Pay for DB2

You can bring your own IBM licences, or pay by the hour through AWS Marketplace, priced for each core. Licences that you already own with support often favour the first way. A new purchase may favour the second, because you can stop it. Compare both over five years, and include the standby.

:::tip
**Check the edition limit.** On RDS for DB2, Standard Edition stops at much smaller instance classes than Advanced Edition. If the database may outgrow them, choose the edition now.
:::

## If You Run DB2 Yourself

**On EC2,** place a HADR primary and standby in two availability zones, each with its own storage. HADR is the DB2 function that keeps a second copy in step. A block volume belongs to one zone and cannot move, so the standby is your recovery. Send backups and archive logs to S3, and copy them to a second region if your target needs it. Rehearse a full restore onto new servers.

**In the cluster,** the same rule about zones applies. The [Azure version of this article](/insights-mas92-maximo-database-azure) shows such a failure minute by minute. Choose block storage by IOPS, the number of reads and writes each second, not only by capacity. See [sizing on AWS](/insights-mas92-sizing-aws-storage-iops-cost).

Patching, backups, monitoring and licences are then yours. For a team that has just moved from ORACLE to DB2, a familiar set-up can be worth more than convenience.

## The AWS Migration Tool Will Not Convert to DB2

The AWS Database Migration Service (DMS) loads a DB2 target only from a DB2 source.

:::fig lanes
{"title":"What AWS DMS Can Move","alt":"Four routes. ORACLE to RDS for ORACLE is supported. SQL SERVER to RDS for SQL SERVER is supported. DB2 to RDS for DB2 is supported. ORACLE or SQL SERVER to DB2 is not supported, because DB2 targets accept only DB2 sources.","left":"Source","right":"Target on AWS","lanes":[["ORACLE","oracle","ORACLE","oracle",1,"Same engine: supported"],["SQL SERVER","sqlserver","SQL SERVER","sqlserver",1,"Same engine: supported"],["DB2","db2","DB2","db2",1,"Supported"],["ORACLE","oracle","DB2","db2",0,"Not supported, also from SQL SERVER"]]}
:::

A change of engine is a conversion project, as anywhere else. Maximo creates the DB2 schema, an ETL tool loads the data, and you rewrite and test the stored SQL first. See [moving Maximo from ORACLE to DB2](/insights-mas92-maximo-oracle-to-db2).

For the same engine, the native tools are often simpler. RDS for SQL SERVER can restore native backups from S3. ORACLE has its own export and import tools. Time them in a rehearsal with Maximo stopped, and do not touch the source until sign-off.

## Use S3 for Documents, Backups and Exports

:::fig flow
{"title":"What Goes into S3","alt":"A flow in two groups. On the left Manage and its database. On the right three uses of S3 storage: attachments from Manage, exports of large lists from Manage since version 9.1, and database backups and archive logs in a separate bucket with lifecycle rules that move old files to an archive tier.","groups":[{"title":"Your suite","icon":"layers","color":"blue","items":[["settings","Manage pods"],["database","Manage database"]]},{"title":"S3 buckets","icon":"cloud","color":"teal","items":[["files","Attachments, from Manage"],["file-spreadsheet","Exports of large lists, since 9.1"],["archive","Backups and logs, in their own bucket"]]}]}
:::

Manage supports S3 for attached documents, so attachments no longer need a shared file volume. Interfaces that exchange files may still need one. Without S3, you need a shared file system that many pods can mount. In many estates the attachments are larger than the database: drawings, photos, certificates and signed permits.

1. Move the documents in bulk before cutover, then only the changes.
2. Check that every stored file in the attachment records has its object in the bucket. Compare names, not only counts: links to web addresses have no file, and one document can belong to many records.
3. Restore a record **with** its documents as a test.

Turn on encryption and versioning for every bucket. Give each bucket its own access rule: Manage reaches the attachments and exports, and only the backup identity reaches the backups. Use lifecycle rules to move old backups to cheaper storage. Keep recent ones in normal storage, because a restore from some archive tiers can take hours.

## Quotas Can Stop You Before IBM Does

:::checklist
{"title":"Ready before you install the suite on AWS","items":[["user-cog","An installation identity with the right permissions"],["key","An SSH key pair"],["file-text","The licence file in an S3 bucket"],["lock","The IBM entitlement key"],["download","The Red Hat pull secret"],["trending-up","Service quotas raised"]]}
:::

The suite creates many instances and volumes. Default quotas for vCPUs, block storage, elastic addresses and load balancers are often too low. Ask for more a week ahead. A rehearsal environment beside production can double what you need.

If your team does not want to own this list, IBM also offers the suite as a service on AWS. Your work then moves to integrations and testing.

## Score the Options That Remain

This invented example is for an ORACLE estate. Each score from 1 to 5 is multiplied by its weight.

| Criterion | Weight | RDS for ORACLE | ORACLE on EC2 | DB2 on RDS, after conversion |
|---|---|---|---|---|
| Upgrade risk | 30 | 5 | 5 | 2 |
| Recovery design | 25 | 4 | 3 | 4 |
| Operating effort | 20 | 4 | 2 | 4 |
| Five-year cost | 15 | 2 | 3 | 4 |
| Written IBM support | 10 | 3 | 4 | 3 |
| **Total** | 100 | **3.90** | **3.50** | **3.30** |

RDS for ORACLE: (5×30 + 4×25 + 4×20 + 2×15 + 3×10) / 100 = 3.90.

Now suppose a licence renewal is near, and cost matters more. The new weights are: upgrade risk 20, recovery 20, effort 15, cost 35 and support 10.

:::fig bars
{"title":"A Licence Renewal Changes the Winner","alt":"Totals with the new weights. DB2 on RDS 3.50, RDS for ORACLE 3.40 and ORACLE on EC2 3.35. DB2 on RDS moves narrowly to the top.","note":"Illustrative figures.","items":[["DB2 on RDS",3.5,"3.50"],["RDS for ORACLE",3.4,"3.40"],["ORACLE on EC2",3.35,"3.35"]],"why":"Take this result to finance, with the estimate for the conversion beside it."}
:::

Keep the matrix in a spreadsheet, so that people can change a weight and see the effect: `=SUMPRODUCT(weights, scores)/SUM(weights)`. Add a sheet for the database settings (reachable: yes or no) and one for IBM's answers.

## Set a Target for Each Data Store

This example is for RDS for ORACLE. The targets are illustrative, so agree yours with the business.

| Store | Method | Data at risk | Time to recover | Test |
|---|---|---|---|---|
| ORACLE | Multi-AZ, backups, remote snapshots | Seconds or minutes | Minutes (zone), hours (region) | Each quarter; region each year |
| MongoDB | Managed, or cluster with backups | Hours | Hours | Restore each quarter |
| Files | S3 versions, second region if needed | Minutes | Minutes | Restore a record with documents |
| Secrets and keys | Manager outside the cluster | None | Minutes | Rebuild a test system from it |

## How One ORACLE Move Could Look

:::fig steps
{"title":"From ORACLE On-Premises to RDS for ORACLE","alt":"Six steps of an invented example. IBM confirms support in writing and all parameters are reachable. Quotas are raised a week before in both regions. The instance is a current memory-optimised class with more than 200 GiB of gp3 storage for a 12,000 IOPS baseline. Export and import is rehearsed three times. Multi-AZ failover is tested with Manage connected. The source stays read-only until sign-off.","note":"Invented example.","items":[["handshake","IBM confirms support in writing"],["trending-up","Quotas raised a week before, in both regions"],["server","Memory-optimised class, over 200 GiB of gp3"],["repeat","Export and import rehearsed three times"],["shield-check","Failover tested with Manage connected"],["lock","Source read-only until sign-off"]],"cols":3}
:::

The storage goes above 200 GiB because gp3 then starts at 12,000 IOPS for ORACLE. Attachments moved to S3, and snapshots went to a second region. The engine did not change during the upgrade. DB2 stays an option for the next licence renewal.

## Questions You May Have

**Can we keep Maximo 7.6.1 on EC2 while we plan?** Yes, as a change of hosting. It is not the upgrade, and it does not extend support or your right to use 7.6.1. Dual support ends on 30 April 2027, so check your licence terms.

**Is RDS Custom an option?** Not for ORACLE: AWS ends support for RDS Custom for ORACLE on 31 March 2027. If you need access to the host, plan for ORACLE on EC2. For SQL SERVER, it gives more access to the host than standard RDS. Treat it as a separate option, with its own question to IBM.

**Must the engine version stay the same?** The same version makes the move simpler, but IBM's list for your release decides.

## Check Before You Sign

Ask AWS what the service really offers in your region. The engine names for RDS for DB2 are `db2-se` and `db2-ae`.

```sh
# Engine versions on offer, to compare with IBM's compatibility reports for your release
aws rds describe-db-engine-versions --engine db2-ae --region <region> \
  --query "DBEngineVersions[].EngineVersion" --output text
```

Then check the size limit of the edition, and the upgrade setting of an existing instance:

```sh
# Instance classes on offer for that engine and edition (check the edition cap here)
aws rds describe-orderable-db-instance-options --region <region> \
  --engine db2-ae --engine-version <version> \
  --query "OrderableDBInstanceOptions[].DBInstanceClass" --output text

# On an existing instance: is automatic minor upgrade where you decided it should be?
aws rds describe-db-instances --db-instance-identifier <id> --region <region> \
  --query "DBInstances[0].[DBInstanceClass,MultiAZ,AutoMinorVersionUpgrade]"
```

Ask IBM four questions, in writing, and file the answers with their dates:

1. Is this managed service supported for Maximo Manage at our release?
2. Which settings must we be able to reach, and are they on this service?
3. Which applications of the suite may share the database?
4. Which recovery approach does IBM support for it?

Then answer one for yourself: **if we leave this service, how do we take the database with us?** Snapshots and native backups give a different answer for each engine.

:::checklist
{"items":[["circle-x","Nobody has planned Aurora or PostgreSQL for Maximo"],["settings","Every required setting is reachable on the service"],["refresh-cw","Automatic minor upgrades are a decision, not a default"],["shuffle","DMS is not planned for a change to DB2"],["scale","The standby is the same size as the primary"],["lock","Buckets are encrypted and versioned"],["trending-up","Quotas are raised in every region and environment"],["file-text","IBM's answers are filed with dates"]]}
:::

## Sources

- [AWS, using DB2 as a target for the Database Migration Service](https://docs.aws.amazon.com/dms/latest/userguide/CHAP_Target.DB2.html)
- [AWS, Amazon RDS for DB2 questions and answers: licensing and Multi-AZ](https://aws.amazon.com/rds/db2/faqs/)
- [AWS, Amazon RDS for DB2 instance classes](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/Db2.Concepts.General.InstanceClasses.html)
- [AWS, Amazon RDS for DB2 user guide](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/CHAP_Db2.html)
- [AWS, overview of parameter groups](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/parameter-groups-overview.html)
- [AWS, end of support for RDS Custom for ORACLE (31 March 2027)](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/RDS-Custom-for-Oracle-end-of-support.html)
- [IBM, DB2 is now available on Amazon RDS](https://www.ibm.com/new/announcements/ibm-db2-is-now-available-on-amazon-rds)
- IBM Docs, Prerequisites for installing Maximo Application Suite on AWS, and Configuring S3 storage for attachments
- [IBM Docs, what's new in Maximo Manage 9.1: exports to S3](https://www.ibm.com/docs/SSLPL8_cd/com.ibm.mam.doc/overview/c_wn_manage_91.html)
- [Red Hat Cloud Experts, Maximo Application Suite on ROSA](https://cloud.redhat.com/experts/rosa/mas/)
