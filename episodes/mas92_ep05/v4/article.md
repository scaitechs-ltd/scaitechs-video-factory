# Choosing the Maximo Database on Azure

*By Flavio Negri, SCAITECHS LTD*

There are two Azure SQL services with almost the same name. Microsoft lists one of them, Azure SQL Managed Instance, as tested and supported for IBM Maximo Application Suite. It lists the other, Azure SQL Database, as not supported. Being a Microsoft shop does not mean any Azure database will do, and on Azure the database, not the cluster, usually decides how quickly you recover from a failure.

This guide reads Microsoft's support list precisely, works through the four real options for Maximo Manage on Azure and the trap in each, covers the suite's other data stores (Kafka, MongoDB, attachments), and ends with a scored matrix and the questions to send IBM. The platform decision (where OpenShift runs) is covered in the previous guide; the AWS equivalent of this guide is the next one.

---

## 1. Two rules before any option

1. **Three families.** Maximo Manage supports DB2, ORACLE and SQL SERVER.
2. **The upgrade keeps your engine.** If you run SQL SERVER today, the simplest Azure answer is SQL SERVER in a new home. A move to DB2 is its own project, timed by discovery.

"Supported" has a precise meaning here: IBM will take a support case for Maximo Manage on that database, at your release, without first asking you to reproduce it elsewhere. Every option below must pass that test, confirmed in writing.

---

## 2. Microsoft's list, read precisely

Microsoft Learn, "Deploy IBM Maximo Application Suite on Azure" (published 6 August 2026, updated 18 August 2026):

| Status | Service |
|---|---|
| Tested and supported | Azure SQL Managed Instance |
| Tested and supported | IBM DB2 Warehouse on Cloud Pak for Data 5 |
| Not supported | Azure SQL Database |
| Not supported | Azure Cosmos DB |
| Reportedly successful, not officially tested | ORACLE Exadata (on OCI, or on a VM) reached over an interconnect |

Two cautions:
- **Quote it exactly.** The page does not say "DB2 is supported". It names one product: DB2 Warehouse on Cloud Pak for Data 5. Confirm with IBM what applies to Maximo Manage at your release.
- **Some applications cannot share a database.** Microsoft's example is a single DB2 Warehouse that cannot serve Health together with Manage and Monitor. The number of databases can grow as you add applications.

**Diagram for the illustrator (elimination tree):** root "Maximo Manage database on Azure". Two branches (Azure SQL Database, Cosmos DB) are cut off in red with "not supported". Four branches remain, each ending in a small trap icon: DB2 in the cluster (zone), DB2 on VMs (VM disk cap), SQL SERVER on Managed Instance (update policy), ORACLE (support and latency).

---

## 3. Option one: DB2 inside OpenShift

DB2 runs in the cluster under IBM's operator, installed alongside the suite. It is the most integrated choice.

### The zone trap

A synthetic zone failure, minute by minute:

| Time | Event |
|---|---|
| 02:10 | Availability zone 1 becomes unreachable |
| 02:10–03:40 | The DB2 pod stays on the unreachable node. OpenShift does not start a replacement until the node is confirmed down (fenced), because two instances writing to one disk would corrupt it |
| 03:40 | Node fenced; pod rescheduled to zone 2 |
| 03:45 | Its zonal disk cannot attach in zone 2 |
| 05:40 | Service restored from a standby built in a hurry |

Three and a half hours of outage, no data lost, caused by a design that assumed the pod would move.

### The design that avoids it

- A **DB2 HADR** primary and standby in different zones, each with its own storage; fail over to the standby rather than waiting for a pod.
- The standby serves **read-only reporting**, so month-end reports stop competing with planners.
- **Storage:** Microsoft's guidance points to Azure Files Premium (NFS, ReadWriteMany) for DB2 Warehouse, with zone-redundant storage (ZRS) and a private endpoint, or OpenShift Data Foundation when DB2 Warehouse comes through Cloud Pak for Data. Do **not** use Azure Blob through the CSI driver for these volumes: it does not support hard links. Use single-writer storage where only the database writes.
- **Backups leave the cluster:** archive logs and backups to zone-redundant object storage (another region if your recovery target needs it), and a tested restore into an empty cluster before go-live.

---

## 4. Option two: DB2 on Azure virtual machines

Familiar to most DBAs, outside the cluster.

### The VM disk cap

Every Azure VM size has a published limit on disk IOPS and throughput. Attach a disk rated above that limit and you get the VM's number.

| | Value |
|---|---|
| Premium disk rating (example) | 7,500 IOPS |
| VM uncached disk limit (example size) | 3,200 IOPS |
| **What the database gets** | **3,200 IOPS** |

*Figures illustrative; check the specification pages for your chosen sizes.*

Size the VM for the storage you bought, not only for cores. Choose memory-optimised sizes with high disk throughput, keep data and logs on separate disks, and check whether the disk type is zonal, because that decides where a standby can live.

### What you now own

HADR pair across zones, patching and fix packs, backups to zone-redundant storage, monitoring, and DB2 licences. In return: full control and a recovery design your DBAs understand. After an ORACLE-to-DB2 conversion, that familiarity is valuable: one new thing at a time.

---

## 5. Option three: SQL SERVER on Azure SQL Managed Instance

Tested and supported by Microsoft for the suite. The classic same-engine, new-home path.

- **Migration:** Microsoft offers log-based methods for Managed Instance that keep source and target in step until a short final switch, so cutover can be minutes of replay rather than hours of copying. Rehearse with Maximo stopped, as on the real night.
- **Tier:** General Purpose uses remote storage. Business Critical keeps data on local storage with replicas and includes a readable secondary, a natural home for heavy Maximo reports.
- **The trap: the update policy.** A Managed Instance can follow a fixed SQL SERVER version policy or "always up to date". Moving to always-up-to-date is one-way, and afterwards databases cannot be restored to an on-premises SQL SERVER. That removes an exit route; decide it with your exit plan.
- **Managed is not unmonitored.** Heavy queries, month-end locking and index needs remain yours; the service tier caps storage performance just as a VM does.
- **Licensing:** existing SQL SERVER licences may be applied through Microsoft's hybrid benefit. Ask your licensing team before the business case.

---

## 6. Option four: ORACLE

| Route | Status |
|---|---|
| ORACLE on Azure VMs, run by you | Confirm Maximo Manage support with IBM |
| ORACLE Exadata reached over an interconnect | Reportedly successful, not officially tested (Microsoft) |
| ORACLE database services inside Azure regions | Confirm with IBM (support) and under your ORACLE agreement (licensing) |

**Measure latency before committing.** Maximo is chatty: a few milliseconds per query add up to seconds per screen. Replay the slowest screens and the heaviest cron task from inside the cluster against the candidate database and compare with today.

---

## 7. The other data stores

| Store | Default | Recovery note |
|---|---|---|
| Kafka (if used, e.g. for monitoring data) | Strimzi inside the cluster | Microsoft warns data is likely lost in a regional disaster. **Azure Event Hubs is not supported as the Kafka endpoint**, even though it speaks the protocol. For stronger recovery use a managed Kafka such as Confluent on Azure |
| MongoDB | In the cluster | A managed service (e.g. MongoDB Atlas) for a stronger recovery story |
| Attachments | Shared file volume | Since Manage 9.1, attachments, images and logs can be stored in Azure Blob through Maximo's own settings |

A managed OpenShift backup protects the cluster's configuration and nothing else. Write a recovery time for each store into the design and test each separately. Attachments are the store teams forget until a restore test shows records without their documents.

---

## 8. Scoring the survivors

### Worked example: a SQL SERVER estate (synthetic weights)

| Criterion | Weight | DB2 in cluster | DB2 on VMs | SQL SERVER on Managed Instance |
|---|---|---|---|---|
| Upgrade risk | 30 | 2 | 2 | 5 |
| Recovery design | 25 | 3 | 4 | 4 |
| Operating effort | 20 | 3 | 2 | 4 |
| Five-year cost | 15 | 4 | 3 | 3 |
| Team skills | 10 | 2 | 4 | 4 |
| **Total** | 100 | **2.75** | **2.85** | **4.15** |

Managed Instance arithmetic: (5×30 + 4×25 + 4×20 + 3×15 + 4×10) / 100 = 415 / 100 = 4.15.

For an ORACLE estate the picture changes: there is no fully tested managed ORACLE path, so DB2 options rise. If undecided, run the matrix twice (engine you have; DB2) and add the conversion project's cost, from discovery, to the DB2 run.

### Five-year cost drivers (synthetic shares)

| Driver | Share |
|---|---|
| Compute | 34% |
| Storage and IOPS | 22% |
| People | 20% |
| Licences | 18% |
| Network | 6% |

Storage performance is the line most often underestimated. Reserved capacity for long-running compute and existing licences are the levers most often forgotten.

---

## 9. Questions for IBM, in writing

1. Is this exact database service supported for Maximo Manage at our release?
2. Which suite applications may share it?
3. What recovery approach does IBM support for it?
4. Are there limits on version or update policy?

Keep the answers dated. A dated answer from IBM is worth more than any slide.

---

## 10. A recovery design per data store (example for DB2 on VMs)

| Store | Method | Recovery point target | Recovery time target | Test |
|---|---|---|---|---|
| DB2 (Manage) | HADR across zones; backups and archive logs to ZRS storage; copy to second region | Minutes | Under 1 hour (zone); hours (region) | Quarterly failover and restore |
| MongoDB | Managed service or in-cluster with backups | Hours | Hours | Quarterly restore |
| Kafka (if used) | Managed Kafka for critical data; otherwise accept loss | Per use case | Per use case | Annual |
| Attachments | Azure Blob with versioning and redundancy | Minutes | Minutes | Restore a record with documents |
| Secrets and keys | Vault, outside the cluster | n/a | Minutes | Rebuild a non-production cluster from vault |

*Targets are illustrative; agree yours with the business.*

---

## 11. Common questions

**Can we use Azure SQL Database for reporting copies?** A reporting replica is not the Manage database, so the support statement does not apply to it in the same way. Keep it clearly separate and owned.

**Is DB2 included with the suite?** Licensing depends on your contract and the deployment; confirm entitlements with IBM before you choose DB2 in the cluster.

**Does Managed Instance need special Maximo settings?** Maximo's SQL SERVER guidance (collation, isolation, statistics) still applies; check each setting is available in the service.

**How do we test a zone failure safely?** In a rehearsal environment: stop the nodes in one zone and time recovery of the database and Manage end to end, with users simulated.

---

## 12. Worked example: SQL SERVER estate to Managed Instance (synthetic)

| Step | Detail |
|---|---|
| Constraints | UK region; Microsoft lists Managed Instance as tested and supported; IBM confirms support for Manage at the target release in writing |
| Tier | Business Critical, for local storage and a readable secondary for reports |
| Update policy | Fixed SQL SERVER version policy retained, to keep restore-to-on-premises as an exit route |
| Migration method | Log-based replay rehearsed three times; final switch measured at 18 minutes |
| Recovery | Zone-redundant configuration; tested failover with Manage connected; Manage reconnected in under two minutes |
| Attachments | Moved to Azure Blob through Maximo's settings; shared file volume removed |
| Kafka | Not used |
| Result | Upgrade carried no engine change; month-end reporting moved to the readable secondary |

---

## 13. Pitfalls checklist

- [ ] Nobody has written "Azure SQL" without saying which one
- [ ] Microsoft's list quoted exactly in the design
- [ ] Zone behaviour of every database volume understood
- [ ] VM or tier storage limits checked against measured IOPS
- [ ] Update policy decided with the exit plan
- [ ] Event Hubs not used as the suite's Kafka
- [ ] Recovery time agreed and tested per data store
- [ ] IBM's answers filed with dates

---

## Glossary

| Term | Meaning in this guide |
|---|---|
| Azure SQL Managed Instance | Microsoft's managed SQL SERVER instance service; tested and supported for the suite on Azure, per Microsoft |
| Azure SQL Database | Microsoft's single-database service with a near-identical name; not supported for the suite on Azure, per Microsoft |
| General Purpose / Business Critical | Managed Instance service tiers: remote storage, or local storage with replicas and a readable secondary |
| Update policy | Whether a Managed Instance tracks a fixed SQL SERVER version or always runs the newest engine; the second is a one-way switch |
| HADR | DB2 High Availability Disaster Recovery: a primary and a standby kept in step |
| Zone-redundant storage (ZRS) | Storage replicated across availability zones in one region |
| VM disk cap | The IOPS and throughput limit of the virtual machine itself, whatever disks are attached |
| Recovery point / time target | How much recent data may be lost, and how long Maximo may be down |

---

## Key takeaways

1. Quote Microsoft precisely: SQL Managed Instance and DB2 Warehouse on Cloud Pak for Data 5 are tested and supported; Azure SQL Database is not.
2. Same engine, new home is the lowest-risk path for the upgrade.
3. In-cluster DB2 needs HADR across zones; a pod will not simply move.
4. VM and tier storage limits cap fast disks.
5. Managed Instance's update policy is a one-way switch: decide it with your exit plan.
6. Event Hubs is not a supported Kafka endpoint for the suite.

**Where this fits in the series.** Discovery produces the evidence; the ORACLE to DB2 and reports guides convert what you have; the guide on what 9.2 really changes and the OpenShift guide cover the upgrade and the new operating model; the platform, database and sizing guides turn decisions into a design you can build and defend.

---

## Copy-ready checks and the template

Three Azure CLI checks settle the traps in this guide before anyone signs the design. Property names can differ by CLI version; check `--help` if a query returns nothing.

```sh
# Is the VM size offered in every zone of the region, and not restricted for this subscription?
az vm list-skus --location <region> --size <size, e.g. Standard_E16ds_v5> --zone --output table

# The VM's own storage cap: the number you actually get, whatever disk you attach
az vm list-skus --location <region> --size <size> \
  --query "[0].capabilities[?name=='UncachedDiskIOPS' || name=='UncachedDiskBytesPerSecond']" --output table

# Regional quota headroom for the VM family
az vm list-usage --location <region> --output table

# Managed Instance: service tier and update policy (the one-way switch)
az sql mi show --resource-group <rg> --name <instance> --query "{tier:sku.tier, updatePolicy:databaseFormat}"
```

**Template to copy: the database decision sheet** (suggested file name `maximo-database-azure.xlsx`). Sheet one is the scoring matrix from section 8 with the weights in their own column and the total as `=SUMPRODUCT(weights, scores)/SUM(weights)`, so a steering group can move a weight and watch. Sheet two is the recovery design per data store from section 10. Sheet three holds the four questions for IBM, with columns for the answer, who gave it and the date.

---

## Sources

- Microsoft Learn, "Deploy IBM Maximo Application Suite on Azure" (6 Aug 2026, updated 18 Aug 2026): https://learn.microsoft.com/en-us/azure/architecture/example-scenario/apps/deploy-ibm-maximo-application-suite
- Microsoft Learn, Azure SQL Managed Instance documentation (update policy, service tiers, migration methods): https://learn.microsoft.com/en-us/azure/azure-sql/managed-instance/
- Microsoft Learn, Azure virtual machine sizes and disk performance limits: https://learn.microsoft.com/en-us/azure/virtual-machines/sizes/overview
- IBM Docs, "What's new in Maximo Manage 9.1" (attachments in object storage): https://www.ibm.com/docs/SSLPL8_cd/com.ibm.mam.doc/overview/c_wn_manage_91.html
- IBM Db2 documentation, High Availability Disaster Recovery (HADR): https://www.ibm.com/docs/en/db2/11.5?topic=availability-high-disaster-recovery-hadr
- Kubernetes documentation, StatefulSet behaviour on node failure: https://kubernetes.io/docs/concepts/workloads/controllers/statefulset/

---

*Disclaimer: this article gives general information only, not professional advice. All organisations, figures, weights and timelines are synthetic or illustrative. Support statements change between releases; confirm them in writing with IBM and Microsoft. SCAITECHS LTD accepts no responsibility for errors in calculations, information or advice, or for decisions based on this content. IBM, Maximo and Db2 are trademarks of IBM. Azure and SQL SERVER are trademarks of Microsoft. ORACLE is a trademark of Oracle Corporation.*
