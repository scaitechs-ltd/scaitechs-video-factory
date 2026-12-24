---
title: Choose the Right Maximo Database on Azure
lead: Two Azure databases have almost the same name, and only one is listed as supported for Maximo Application Suite. This article compares four options for Maximo Manage on Azure, the trap in each one, and how to score them for your own estate.
theme: maximo
photo: fiber
---
## Two Rules Remove Most Options

1. **Maximo Manage supports three families:** DB2, ORACLE and SQL SERVER.
2. **The upgrade keeps your engine.** If you run SQL SERVER today, the simplest answer is SQL SERVER in a new home. A move to DB2 is a separate project, before or after the upgrade.

“Supported” has a precise meaning here. IBM will take a support case for Maximo Manage on that database, at your release, without asking you to reproduce it elsewhere first. Get that confirmed in writing for every option below. On Azure the database, not the cluster, usually decides how fast you recover.

## Read Microsoft's List Word by Word

This is the list in Microsoft's guide to the suite on Azure, published on 6 August 2026 and updated on 18 August 2026.

:::fig columns
{"title":"What Microsoft Says About Each Database","alt":"Three groups from Microsoft's page. Tested and supported: Azure SQL Managed Instance, and IBM DB2 Warehouse on Cloud Pak for Data 5. Not supported: Azure SQL Database and Azure Cosmos DB. Reported to work but not officially tested: ORACLE Exadata, in ORACLE's cloud or on a virtual machine, reached over an interconnect.","cols":[{"title":"Supported","icon":"circle-check","color":"green","fit":"Tested by Microsoft","points":[["y","Azure SQL Managed Instance"],["y","DB2 Warehouse on Cloud Pak for Data 5"]]},{"title":"Not supported","icon":"circle-x","color":"red","fit":"Do not plan these","points":[["n","Azure SQL Database"],["n","Azure Cosmos DB"]]},{"title":"Not tested","icon":"message-circle-question-mark","color":"yellow","fit":"Reported to work","points":[["q","ORACLE Exadata over an interconnect"]]}]}
:::

:::warn
**Quote the list exactly.** The page does not say “DB2 is supported”. It names one product: DB2 Warehouse on Cloud Pak for Data 5. Confirm with IBM what applies to Maximo Manage at your release.
:::

Some applications cannot share a database. Microsoft's example is one DB2 Warehouse that cannot serve Health together with Manage and Monitor. So the number of databases can grow as you add applications.

:::fig quad
{"title":"Four Options, and the Trap in Each","alt":"Four options for the Maximo Manage database on Azure with their traps. DB2 in the OpenShift cluster: its disk stays in one zone. DB2 on virtual machines: the machine limits the disk speed. SQL SERVER on Managed Instance: the update policy is a one-way switch. ORACLE: support and network delay need checking.","items":[["boxes","DB2 in the cluster","Trap: the disk stays in one zone","teal"],["server","DB2 on virtual machines","Trap: the machine limits the disk","blue"],["cloud-cog","SQL SERVER on Managed Instance","Trap: the update policy is one-way","purple"],["database","ORACLE","Trap: support and network delay","coral"]]}
:::

## DB2 in the Cluster: The Disk Does Not Move

DB2 runs inside OpenShift under IBM's operator, installed beside the suite. It is the most integrated choice. The trap appears when an availability zone, one group of data centres in the region, fails. This example is invented:

| Time | What happens |
|---|---|
| 02:10 | Zone 1 cannot be reached |
| 02:10 to 03:40 | The DB2 pod stays on the lost node. OpenShift waits until it knows the node is down, because two instances that write to one disk would corrupt it |
| 03:40 | The node is confirmed down. The pod is started in zone 2 |
| 03:45 | Its disk belongs to zone 1 and cannot attach in zone 2 |
| 05:40 | Zone 1 is back. The pod starts there again and attaches its disk |

That is three and a half hours of outage. No data was lost, but the design had assumed that the pod would move. The disk in this example is zonal. Azure also has zone-redundant disks for some disk types and regions. Ask IBM and test before you rely on them.

:::fig flow
{"title":"The Design That Avoids It","alt":"Three groups. Zone 1 holds the DB2 primary with its own storage. HADR keeps the standby in zone 2 in step, with its own storage and read-only reports. Outside the cluster, zone-redundant object storage holds backups and archive logs.","groups":[{"title":"Zone 1","icon":"database","color":"blue","items":[["star","DB2 primary"],["hard-drive","Its own storage"]]},{"title":"Zone 2","icon":"database","color":"teal","items":[["repeat","DB2 standby (HADR)"],["hard-drive","Its own storage"],["chart-column","Read-only reports"]]},{"title":"Outside","icon":"cloud","color":"navy","items":[["archive","Backups, archive logs"],["map","Second region if needed"]]}]}
:::

- **HADR** is the DB2 function that keeps a standby in step with the primary. When a zone fails, switch to the standby. Do not wait for a pod.
- **The standby can serve read-only reports,** so they stop competing with planners. You must switch on the DB2 feature “reads on standby”. It uses the uncommitted read level, so a report can show changes that are not yet final. Agree which reports may run there.
- **Storage for DB2 Warehouse:** Microsoft points to Azure Files Premium over NFS, with zone-redundant storage and a private endpoint. If DB2 Warehouse comes through Cloud Pak for Data, OpenShift Data Foundation is the alternative.
- **Use single-writer storage** where only the database writes.
- **Test a restore** into an empty cluster before go-live.

:::warn
**Do not use Azure Blob through the CSI driver for these volumes.** It does not support hard links.
:::

## DB2 on Virtual Machines: The Machine Sets the Speed

Most database administrators know this option. The trap is a published limit: every Azure virtual machine size has a maximum disk speed. IOPS means reads and writes each second.

:::fig bars
{"title":"You Get the Lower Number","alt":"Three bars in an illustrative example. The premium disk is rated at 7,500 IOPS. The virtual machine allows 3,200 IOPS uncached. The database gets 3,200 IOPS, the lower number.","note":"IOPS. Illustrative figures: check your sizes.","items":[["The disk you bought",7500,"7,500"],["Limit of the machine",3200,"3,200",true],["What the database gets",3200,"3,200",true]],"why":"Choose the machine for the storage you bought, not only for its cores."}
:::

Choose memory-optimised sizes with high disk throughput. Keep data and logs on separate disks. Check if the disk type belongs to one zone, because that decides where a standby can live.

You now own the HADR pair, patching, backups to zone-redundant storage, monitoring and the DB2 licences. In return you have full control, and a recovery design that your team understands. After a [conversion from ORACLE to DB2](/insights-mas92-maximo-oracle-to-db2), that is valuable: one new thing at a time.

## SQL SERVER on Managed Instance: One Switch Is Final

This is the classic path with the same engine in a new home. SQL SERVER on your own Azure virtual machines is another route. You keep control of every setting, but the disk limits and the daily work of the section above are then yours. Confirm support with IBM for both routes.

- **Migration.** Microsoft offers methods based on the transaction log. They keep source and target in step until the final switch, so cutover can take minutes instead of hours. With Log Replay Service into the Business Critical tier, the switch can take much longer, because the data must first be copied to the replicas. For that tier, compare it with the Managed Instance link. Rehearse with Maximo stopped, as on the real night.
- **Tier.** General Purpose uses remote storage. Business Critical keeps data on local storage with replicas, and includes a readable secondary: a natural home for heavy reports.
- **Your work.** Slow queries, locks at month-end and indexes are still yours. The tier limits storage speed, as a virtual machine does.
- **Settings.** Maximo's guidance on collation, isolation and statistics still applies. Check that the service offers each setting. Choose the collation and the time zone of the instance before you create it, because you cannot change them later.
- **Licences.** Microsoft's hybrid benefit may let you use licences you already own, if they have active Software Assurance or are subscriptions. Ask your licensing team before the business case.

:::warn
**The update policy can remove your way out.** An instance follows a fixed SQL SERVER version, or it is “always up to date”. The change to always up to date is one-way. After it, you cannot restore the databases to a SQL SERVER on your own premises. A fixed version does not stay available for ever, so check its end date with Microsoft. Decide this with your exit plan.
:::

## ORACLE: Ask About Support, Then Measure

| Route | Status |
|---|---|
| ORACLE on Azure virtual machines, run by you | Confirm support for Maximo Manage with IBM |
| ORACLE Exadata over an interconnect | Reported to work, not officially tested (Microsoft) |
| ORACLE database services inside Azure regions | Confirm support with IBM, and licensing under your ORACLE agreement |

**Measure the network delay before you commit.** Maximo sends many small queries. A few milliseconds on each one add up to seconds on a screen. From inside the cluster, replay the slowest screens and the heaviest cron task against the new database. Compare the times with today.

## Do Not Forget the Other Data Stores

:::fig matrix
{"title":"Three More Stores to Recover","alt":"Three other data stores with their default and a stronger choice. Kafka, if used: Strimzi in the cluster by default; a managed Kafka such as Confluent on Azure is stronger; Azure Event Hubs is not supported. MongoDB: in the cluster by default; a managed service such as MongoDB Atlas is stronger. Attachments: a shared file volume by default; Azure Blob through Maximo's own settings since Manage 9.1.","heads":["Default","Stronger choice"],"rows":[{"icon":"shuffle","label":"Kafka, if used","color":"purple","cells":["Strimzi, in the cluster","Managed Kafka, such as Confluent on Azure"]},{"icon":"database","label":"MongoDB","color":"green","cells":["In the cluster","Managed, such as MongoDB Atlas"]},{"icon":"files","label":"Attachments","color":"blue","cells":["A shared file volume","Azure Blob, in Maximo's settings since 9.1"]}]}
:::

The settings since Manage 9.1 also cover images and logs.

:::warn
**Azure Event Hubs is not supported as the Kafka of the suite,** even though it speaks the same protocol. Microsoft also warns that data in the default Kafka is likely lost in a regional disaster.
:::

A backup of managed OpenShift protects the configuration of the cluster and nothing else. Write a recovery time for each store into the design, and test each one. This example is for DB2 on virtual machines. The targets are illustrative. Backups and archive logs of DB2 go to zone-redundant storage.

| Store | Method | Data at risk | Time to recover | Test |
|---|---|---|---|---|
| DB2 | HADR across zones, backups, remote copy | Minutes | Under 1 hour (zone), hours (region) | Failover and restore each quarter |
| MongoDB | Managed, or cluster with backups | Hours | Hours | Restore each quarter |
| Kafka, if used | Managed if critical, or accept loss | Varies | Varies | Each year |
| Files | Blob, versioned and redundant | Minutes | Minutes | Restore a record with documents |
| Secrets and keys | A vault outside the cluster | None | Minutes | Rebuild a test cluster |

Teams often forget attachments until a restore test shows records without their documents.

## Score the Options for Your Estate

This invented example is for a SQL SERVER estate. Each score from 1 to 5 is multiplied by its weight.

| Criterion | Weight | DB2 in cluster | DB2 on machines | Managed Instance |
|---|---|---|---|---|
| Upgrade risk | 30 | 2 | 2 | 5 |
| Recovery design | 25 | 3 | 4 | 4 |
| Operating effort | 20 | 3 | 2 | 4 |
| Five-year cost | 15 | 4 | 3 | 3 |
| Team skills | 10 | 2 | 4 | 4 |
| **Total** | 100 | **2.75** | **2.85** | **4.15** |

Managed Instance: (5×30 + 4×25 + 4×20 + 3×15 + 4×10) / 100 = 4.15.

For an ORACLE estate the picture changes. No managed ORACLE path is fully tested, so the DB2 options rise. If you are undecided, run the matrix twice, once for your engine and once for DB2. Add the cost of the conversion to the DB2 run.

:::fig bars
{"title":"Where the Money Goes in Five Years","alt":"Shares of a five-year cost in an invented example: compute 34 percent, storage and IOPS 22 percent, people 20 percent, licences 18 percent and network 6 percent.","note":"Illustrative shares.","bg":"green","items":[["Compute",34,"34%"],["Storage and IOPS",22,"22%",true],["People",20,"20%"],["Licences",18,"18%"],["Network",6,"6%"]],"why":"Storage speed is the cost most often underestimated."}
:::

Two ways to save are often forgotten: reserved capacity for servers that always run, and licences that you already own.

Keep the matrix in a spreadsheet, so that people can change a weight and see the effect: `=SUMPRODUCT(weights, scores)/SUM(weights)`. Add a sheet for the recovery targets and one for IBM's answers: who answered, and when.

## How One SQL SERVER Move Could Look

:::fig steps
{"title":"From SQL SERVER On-Premises to Managed Instance","alt":"Six steps of an invented example. IBM confirms support for Manage in writing. The Business Critical tier is chosen for local storage and a readable secondary. The update policy stays on a fixed version to keep an exit route. The Managed Instance link is rehearsed three times and the final switch takes 18 minutes. A zone failover is tested and Manage reconnects in under two minutes. Attachments move to Azure Blob.","note":"Invented example.","items":[["handshake","IBM confirms support in writing"],["layers","Business Critical tier, readable secondary"],["lock","Fixed version policy keeps the exit open"],["repeat","Managed Instance link; 3 rehearsals, 18 minutes"],["shield-check","Failover tested; Manage back in under 2 minutes"],["files","Attachments move to Azure Blob"]],"cols":3,"bg":"navy"}
:::

The region was in the UK, the instance was zone-redundant, and Kafka was not used. The engine did not change during the upgrade, and month-end reports moved to the readable secondary.

## Questions You May Have

**Can we use Azure SQL Database for a reporting copy?** A copy is not the Manage database, so the support statement does not apply in the same way. Keep it clearly separate, with its own owner.

**Is DB2 included with the suite?** That depends on your contract and your deployment. Confirm it with IBM before you choose DB2 in the cluster.

**How do we test a zone failure safely?** Use a rehearsal environment with simulated users. Stop the worker nodes in one zone, in a way that your OpenShift support terms allow, and time the recovery of the database and Manage from end to end.

## Check Before You Sign

These commands settle the traps above. Property names can differ between versions of the tool. Use `--help` if a query returns nothing.

```sh
# Is the VM size offered in every zone of the region, and not restricted for this subscription?
az vm list-skus --location <region> --size <size, e.g. Standard_E16ds_v5> --zone --output table

# The VM's own storage cap: the number you actually get, whatever disk you attach
az vm list-skus --location <region> --size <size> \
  --query "[0].capabilities[?name=='UncachedDiskIOPS' || name=='UncachedDiskBytesPerSecond']" \
  --output table
```

Two more checks cover your quota and the one-way switch:

```sh
# Regional quota headroom for the VM family
az vm list-usage --location <region> --output table

# Managed Instance: service tier and update policy (the one-way switch)
az sql mi show --resource-group <rg> --name <instance> \
  --query "{tier:sku.tier, updatePolicy:databaseFormat}"
```

Ask IBM four questions, in writing:

1. Is this exact database service supported for Maximo Manage at our release?
2. Which applications of the suite may share it?
3. Which recovery approach does IBM support for it?
4. Are there limits on the version or the update policy?

:::checklist
{"items":[["pencil","Nobody writes “Azure SQL” without saying which one"],["file-text","The design quotes Microsoft's list exactly"],["map","You know what each database volume does when a zone fails"],["gauge","Storage limits are checked against measured IOPS"],["lock","The update policy is decided with the exit plan"],["circle-x","Event Hubs is not used as the Kafka of the suite"],["timer","Each data store has a tested recovery time"],["handshake","IBM's answers are filed with dates"]]}
:::

On AWS the shortlist is different: see [the Maximo database on AWS](/insights-mas92-maximo-database-aws). For capacity, see [sizing on Azure](/guides-mas92-sizing-azure).

## Sources

- [Microsoft Learn, deploy IBM Maximo Application Suite on Azure](https://learn.microsoft.com/en-us/azure/architecture/example-scenario/apps/deploy-ibm-maximo-application-suite)
- [Microsoft Learn, Azure SQL Managed Instance: update policy, tiers and migration](https://learn.microsoft.com/en-us/azure/azure-sql/managed-instance/)
- [Microsoft Learn, sizes and disk limits of Azure virtual machines](https://learn.microsoft.com/en-us/azure/virtual-machines/sizes/overview)
- [IBM Docs, what's new in Maximo Manage 9.1: attachments in object storage](https://www.ibm.com/docs/SSLPL8_cd/com.ibm.mam.doc/overview/c_wn_manage_91.html)
- [IBM Docs, DB2 High Availability Disaster Recovery](https://www.ibm.com/docs/en/db2/11.5?topic=availability-high-disaster-recovery-hadr)
- [Kubernetes, how StatefulSets behave when a node fails](https://kubernetes.io/docs/concepts/workloads/controllers/statefulset/)
