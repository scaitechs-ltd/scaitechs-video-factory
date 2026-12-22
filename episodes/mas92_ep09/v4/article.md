# Sizing Maximo Application Suite 9.2 on AWS: Storage, IOPS, Quotas and Cost

*By Flavio Negri, SCAITECHS LTD*

A Maximo database held 250 GiB of data, so someone allocated a 300 GiB volume on Amazon RDS general-purpose (gp3) storage. Month-end needed about 7,800 IOPS. The volume delivered 3,000 and could not be raised, because for DB2 on RDS gp3 storage, volumes under 400 GiB have a fixed baseline. Allocating 400 GiB, 100 more than the data needed, quadrupled the baseline to 12,000 IOPS.

On AWS the cores are rarely the hard part of sizing Maximo Application Suite 9.2. Storage thresholds, instance limits, account quotas and the pricing model change the answer as much. This guide applies them to the same synthetic estate sized in the previous guide (from users to nodes). All figures are **synthetic planning values**.

---

## 1. The method in one minute

Measure four weeks including a month-end at 15-minute intervals, for users **and** for the database (IOPS and throughput from the database's monitoring views or the storage layer), so compute and storage peaks line up.

| Step | Value (from the previous guide) |
|---|---|
| Peak concurrent users | 520 |
| Manage pods | 19 |
| Cores including foundation and 25% headroom | 73 |
| Worker nodes (16 vCPU / 64 GiB) | 6 |
| Zone-loss safe | **9** (3 per zone) |

**Diagram for the illustrator (heat calendar):** a 30 × 24 grid of squares (days × hours) shaded by concurrent sessions; weekday mornings warm; the last three working days glowing red; a pin "520 peak" on day 29 at 10:00.

---

## 2. Workers on AWS

- Nine general-purpose instances of 16 vCPU / 64 GiB from a current generation, three per availability zone, one machine set per zone so failed nodes are replaced in the same zone.
- **At least 300 GB of disk per worker** (IBM guidance), because the suite builds application images on workers. Do not trim: a worker that runs out of disk fails the update mid-window.
- Infrastructure nodes for logging and monitoring if your platform team uses them.
- **GPU nodes** for visual inspection are a separate pool with their own instance family and quota.

| | Red Hat OpenShift Service on AWS | Self-managed on EC2 |
|---|---|---|
| Control plane | Run for you | Your instances |
| Upgrades | Scheduled with the service | Yours |
| Your sizing and quota | Workers and infrastructure nodes | Everything |

**Storage inside the cluster:** if you run OpenShift Data Foundation, IBM's guidance is three nodes of 16 cores / 64 GB for it, a third more nodes. Decide early whether storage comes from the cluster or from AWS services.

---

## 3. Database storage thresholds

Amazon RDS gp3 baseline performance (AWS documentation):

| Engine | Below threshold | At or above threshold |
|---|---|---|
| DB2 | 20–399 GiB: 3,000 IOPS / 125 MiB/s, **not provisionable** | 400+ GiB: 12,000 IOPS / 500 MiB/s baseline; 12,000–64,000 IOPS provisionable |
| ORACLE | 20–199 GiB: 3,000 IOPS / 125 MiB/s, **not provisionable** | 200+ GiB: 12,000 IOPS / 500 MiB/s baseline; 12,000–64,000 IOPS provisionable |
| SQL SERVER | No threshold | 3,000 IOPS / 125 MiB/s baseline; more provisionable |

### Worked example

| | Volume | Baseline IOPS | Month-end demand | Result |
|---|---|---|---|---|
| As built | 300 GiB | 3,000 | 7,800 | Queueing, slow screens |
| Corrected | 400 GiB | 12,000 | 7,800 | Headroom of about 4,000 |

**Rule:** size database storage for **IOPS and throughput**, measured at month-end peak plus headroom, not for gigabytes.

### Provisioned IOPS from day one?

For most Maximo databases, crossing the gp3 threshold already gives four times the baseline at modest cost. Use provisioned IOPS (io2) only when measured demand exceeds what gp3 delivers. Check throughput too: the baseline rises from 125 to 500 MiB/s at the threshold, which matters for backups and large reports.

---

## 4. Instance limits

Every RDS and EC2 instance class has its own storage bandwidth and IOPS limit. A fast volume behind a small instance delivers the instance's number: the same trap as the Azure VM disk cap. In a synthetic test, a 12,000 IOPS volume sat behind an instance rated well below that, and month-end showed a perfectly flat line at the instance ceiling; one size up removed it.

### Database instance checklist

- [ ] Storage IOPS above month-end peak plus headroom
- [ ] Instance storage bandwidth at least the volume's
- [ ] Memory for buffer pools to hold the hot working set
- [ ] Standby in a second zone, **sized the same** (after failover, the standby is production)
- [ ] Current-generation class

---

## 5. Quotas

Count vCPUs as AWS does:

```
Workers          9 x 16 vCPU = 144
Infrastructure   3 x  8 vCPU =  24
Rehearsal env    9 x 16 vCPU = 144
Total before databases        = 312 vCPU
```

Default quotas in a new account are far lower. Request compute, block storage, elastic address and load balancer quotas **a week before installation**, for every region (including the disaster-recovery region) and every environment. An installation that stops at 70% leaves half-built resources to clean up.

---

## 6. The cost dial

Three settings move the bill most:

1. **Compute purchasing:** on demand, or committed for one to three years (savings plans or reservations) for workers that run every hour.
2. **Database licence model:** your own licences, or hourly licences through the service (see the AWS database guide).
3. **Storage performance:** often cheap insurance, as section 3 shows.

| Commit for years | Keep on demand |
|---|---|
| Production workers | Rehearsal environment |
| Production database and standby | Load-test capacity |
| Steady non-production | Temporary migration tooling |

Commit in stages: production baseline after the load test, more after two month-ends confirm usage.

**Synthetic cost shares:** workers 38%, database including standby 30%, storage 14%, other 12%, network 6%.

- **Multi-AZ means two database instances on the bill**, every hour: the price of recovering in a minute or two instead of hours.
- **Cross-zone traffic is charged.** A zone-spread cluster with a cross-zone standby moves data between zones all day; measure it in the first month.

---

## 7. Backups and growth

Storage keeps growing after go-live: snapshots, archive logs and attachments. In many estates attachments overtake the database within two years (a field workforce photographing every job can add more in a year than a decade of work orders).

**Backup flow:** automated snapshots and archive logs for point-in-time recovery → older copies to an archive tier → copies in a second region if the recovery target requires it. Retention is agreed with business and auditors, and is a budget decision. Keep documents needed during breakdowns instantly available.

**Diagram for the illustrator:** database → snapshots and archive logs → backup store; a lifecycle arrow at 30 days to an archive tier; a copy arrow to a second region; retention labels on each.

### Add to the ceiling register

| Ceiling | Year reached |
|---|---|
| gp3 threshold and IOPS ceiling of the database volume | |
| Instance storage bandwidth | |
| Account quotas per region | |
| Attachment growth per year | |
| Database edition core and memory limits | |

---

## 8. Prove it

Load test on AWS with a production-sized database. Watch storage as closely as screens: IOPS, queue depth and latency on the database volume, at month-end load plus headroom.

| | Planned | Measured (synthetic) |
|---|---|---|
| IOPS at load (7,800 × 1.25) | 9,750 | 8,600 |
| Volume | 400 GiB gp3 | Keep (12,000 baseline) |
| Instance bandwidth headroom | 20% | 31% |

Keep the scripts and results with the date and catalog version; rerun them before every major update.

---

## 9. Takeaways

1. Size database storage for IOPS; know your engine's threshold.
2. Check every instance's own storage limit.
3. Raise quotas a week early, in every region and environment.
4. Commit only what runs every hour for years.

---

## 10. Pre-installation checklist for AWS

- [ ] Workers, infrastructure and GPU node counts final, per zone
- [ ] 300 GB disk per worker in the machine sets
- [ ] Database volume size chosen for IOPS and throughput (threshold crossed if needed)
- [ ] Instance storage bandwidth verified for database and workers
- [ ] Standby sized the same as primary
- [ ] vCPU, storage, address and load balancer quotas approved in all regions
- [ ] Backup flow and retention agreed; second-region copies decided
- [ ] Commitments planned in stages; on-demand items listed for deletion
- [ ] Load-test scripts ready; target date agreed

---

## 11. Common questions

**Does the gp3 threshold apply to EC2 volumes we manage ourselves?** No. The threshold is an RDS behaviour. Self-managed EBS gp3 volumes have their own baseline and can be provisioned separately; check the EBS documentation.

**Should the rehearsal environment be full size?** For timing rehearsals, yes, with a production-sized database. Delete it after go-live and keep it on demand.

**How do we estimate attachment growth?** From today's document tables and file store: documents per month, average size, and the trend over the last two years.

**What is the most common AWS sizing surprise?** Storage performance and account quotas, far more often than cores.

---

## 12. Worked example: putting a price shape on it (synthetic shares, not prices)

| Line | Share | Lever |
|---|---|---|
| Workers (9 × 16 vCPU) | 38% | Commit after the load test |
| Database primary and standby | 30% | Licence model; right-size after two month-ends |
| Storage (database, workers, backups, attachments) | 14% | Threshold crossing; lifecycle rules |
| Other (infrastructure nodes, monitoring, support) | 12% | Shared non-production |
| Network (cross-zone, egress) | 6% | Measure in month one |

Prices change by region and over time, so model them with the current AWS pricing pages; keep the shape to explain where the money goes.

---

## 13. Pitfalls checklist

- [ ] Database volume below the engine's gp3 threshold despite high IOPS
- [ ] Instance storage bandwidth below the volume's performance
- [ ] Standby smaller than primary
- [ ] ODF nodes missing from the budget
- [ ] GPU nodes requested from the general quota
- [ ] Quotas raised in the primary region only
- [ ] Rehearsal environment committed instead of on demand
- [ ] Cross-zone traffic not measured
- [ ] Attachment growth not in the ceiling register

---

## 14. Measuring database IOPS on today's system

You cannot size storage for a number you have not measured. Capture, at 15-minute resolution over the same four weeks as the user measurements:

| Engine | Where to look |
|---|---|
| DB2 | Table-space and buffer-pool monitoring functions (physical reads and writes per interval); operating-system disk statistics on the database server |
| ORACLE | Workload repository reports (physical reads/writes per second, redo per second) |
| SQL SERVER | Virtual file statistics per database file; performance counters for reads and writes per second |
| Any | Storage array or virtual-disk statistics from the hosting platform |

Record **reads and writes separately**, **peak not average**, and **throughput** (MB/s) alongside IOPS: backups and large reports are throughput-bound, screens are IOPS-bound.

**Copy-ready capture.** Sample cumulative counters every 15 minutes and subtract consecutive samples; divide by 900 seconds for per-second rates.

```sql
-- SQL SERVER: cumulative reads, writes and bytes for the Maximo database
SELECT SYSDATETIME() AS sampled_at,
       SUM(num_of_reads) AS reads, SUM(num_of_writes) AS writes,
       SUM(num_of_bytes_read) AS bytes_read, SUM(num_of_bytes_written) AS bytes_written
FROM   sys.dm_io_virtual_file_stats(DB_ID('<maximo-db>'), NULL);

-- ORACLE: current per-second rates (sample every 15 minutes; the DBA_HIST views need the Diagnostics Pack licence)
SELECT SYSDATE AS sampled_at, metric_name, ROUND(value) AS per_second
FROM   v$sysmetric
WHERE  metric_name IN ('Physical Read Total IO Requests Per Sec',
                       'Physical Write Total IO Requests Per Sec',
                       'Physical Read Total Bytes Per Sec',
                       'Physical Write Total Bytes Per Sec')
AND    group_id = 2;
```

For DB2 on Linux or UNIX, the operating system gives the cleanest number: `iostat -dxk 900 >> db_iostat.log` on the database server records reads and writes per second and kilobytes per second for each disk, averaged over each 15 minutes. On Windows, Performance Monitor's Disk Reads/sec and Disk Writes/sec do the same.

After go-live on RDS, the same numbers come from CloudWatch:

```sh
aws cloudwatch get-metric-statistics --namespace AWS/RDS --metric-name WriteIOPS \
  --dimensions Name=DBInstanceIdentifier,Value=<id> --statistics Maximum --period 900 \
  --start-time <ISO start> --end-time <ISO end> --region <region>
# repeat for ReadIOPS, ReadThroughput, WriteThroughput, DiskQueueDepth
```

### From measurement to volume

1. Month-end peak IOPS (e.g. 7,800) × 1.25 headroom = 9,750.
2. Pick the storage type and size whose baseline clears it: for DB2 on RDS gp3, 400 GiB or more gives 12,000.
3. Check throughput the same way (e.g. 180 MB/s × 1.25 = 225 MB/s, inside the 500 MiB/s baseline above the threshold).
4. Check the instance class's storage bandwidth clears both.
5. Record the volume in the ceiling register with the year growth reaches the baseline.

---

## 15. Self-managed volumes for DB2 on EC2 or in the cluster

When DB2 runs on EC2 or inside OpenShift, its volumes are EBS volumes managed by you or by the cluster's storage class, not RDS storage. The RDS threshold does not apply; EBS gp3 has its own baseline and lets you provision IOPS and throughput separately from size. The same logic holds: size for measured IOPS and throughput, check the instance's EBS bandwidth, keep data and logs on separate volumes, and remember volumes are zonal, so a standby in another zone, not a moving volume, is the zone recovery.

---

## What differs from the Azure version of this sizing

| Topic | Azure | AWS |
|---|---|---|
| Worker family | Ds/Das v6 general purpose | Current-generation general purpose, 16 vCPU / 64 GiB |
| Managed control plane | ARO, outside your worker budget | ROSA, outside your worker budget |
| Disk limits | VM uncached disk caps | Instance EBS bandwidth limits |
| Managed database storage | Tier and VM limits | RDS gp3 threshold, then provisioned IOPS |
| Quotas | Regional vCPU quotas per VM family | Service quotas per region (vCPU, EBS, addresses, load balancers) |
| Commitments | Reservations, savings plans | Savings plans, reservations |

The method is the same; the ceilings have different names.

---

## Key takeaways

1. Size database storage for measured IOPS and throughput, and know your engine's gp3 threshold on RDS (400 GiB for DB2, 200 GiB for ORACLE).
2. Check every instance's own storage bandwidth; a fast volume behind a small instance is a slow volume.
3. Size the standby exactly like the primary.
4. Count vCPUs as AWS does and raise quotas a week before installation, in every region and environment.
5. Commit only what runs every hour for years, in stages, after the load test.
6. Put storage growth, especially attachments, into the ceiling register.

**Where this fits in the series.** Discovery produces the evidence; the ORACLE to DB2 and reports guides convert what you have; the guide on what 9.2 really changes and the OpenShift guide cover the upgrade and the new operating model; the platform, database and sizing guides turn decisions into a design you can build and defend.

---

## Copy-ready quota check and the template

The vCPU quota for standard on-demand instances has its own code; check it, then request the arithmetic from section 5 (312 vCPUs before databases in the example) plus margin:

```sh
aws service-quotas get-service-quota --service-code ec2 --quota-code L-1216C47A --region <region>
aws service-quotas request-service-quota-increase --service-code ec2 --quota-code L-1216C47A \
  --desired-value <vcpus> --region <region>
aws service-quotas list-service-quotas --service-code ebs --region <region> \
  --query "Quotas[].[QuotaName,Value]" --output table
```

Repeat for the disaster recovery region and every account that hosts an environment.

**Template to copy: the AWS sizing workbook** (suggested file name `maximo-sizing-aws.xlsx`). Start from the sizing workbook of the previous guide and add four sheets: database IOPS capture (15-minute samples, peak, × 1.25), the storage threshold check per engine (400 GiB for DB2, 200 GiB for ORACLE, none for SQL SERVER), the quota request (each quota, current value, needed value, request date, approval date), and the cost dial (committed versus on-demand per line, with the Multi-AZ standby as its own line).

---

## Sources

- AWS documentation, "Amazon RDS DB instance storage" (gp3 thresholds and baselines, io2 ranges): https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/CHAP_Storage.html
- AWS, "Amazon RDS for Db2 FAQs" (Multi-AZ, licensing): https://aws.amazon.com/rds/db2/faqs/
- IBM Maximo Application Suite performance guidance, "Sizing guidance" (300 GB per worker, ODF node requirements, users per pod): https://ibm-mas.github.io/mas-performance/mas/sizing/guidance/
- IBM Docs, "Prerequisites for installing Maximo Application Suite on AWS" (service quotas), ibm.com/docs
- Red Hat Cloud Experts, "Maximo Application Suite on ROSA": https://cloud.redhat.com/experts/rosa/mas/

---

*Disclaimer: this article gives general information only, not professional advice. All figures are synthetic planning values; AWS limits and prices change, so check current documentation and pricing for your region. Validate with IBM's sizing guidance and your own load tests. SCAITECHS LTD accepts no responsibility for errors in calculations, information or advice, or for decisions based on this content. IBM, Maximo and Db2 are trademarks of IBM. AWS and Amazon RDS are trademarks of Amazon.com, Inc. or its affiliates.*
