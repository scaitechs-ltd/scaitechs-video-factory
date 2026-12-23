---
title: Sizing Maximo Application Suite 9.2 on AWS: Storage, IOPS, Quotas and Cost
lead: On AWS, storage thresholds, instance limits and account quotas surprise teams more often than cores do. This guide shows how to measure your month-end peak, choose a database volume that can carry it, request the right quotas in time, and explain the bill to your sponsor.
theme: maximo
photo: fiber
---
## A Volume Can Be Big Enough and Still Too Slow

A Maximo database held 250 GiB of data, so someone allocated a 300 GiB volume on Amazon RDS, the managed database service of AWS. The storage type was gp3, the general-purpose type.

Month-end needed about 7,800 IOPS (read and write operations per second). The volume delivered 3,000, and nobody could raise it. For DB2 on RDS, gp3 volumes under 400 GiB have a fixed baseline. Allocating 400 GiB, only 100 GiB more, gave four times the performance.

:::fig bars
{"title":"100 GiB More, Four Times the IOPS","alt":"Bar chart of IOPS for DB2 on Amazon RDS gp3 storage. The 300 GiB volume delivers 3,000 IOPS. The month-end peak needs 7,800. The 400 GiB volume delivers a baseline of 12,000, which leaves headroom of about 4,200.","items":[["300 GiB volume delivers",3000,"3,000",true],["Month-end peak needs",7800,"7,800"],["400 GiB volume delivers",12000,"12,000"]],"why":"Size database storage for speed at month-end, not for gigabytes.","note":"Illustrative demand. Baselines from AWS documentation, DB2 on RDS gp3."}
:::

This guide uses the invented estate from [users to nodes](/insights-mas92-sizing-users-to-nodes): 520 users at the same time, 19 Manage pods and 73 cores, including the suite foundation and 25% headroom. All its figures are planning values. Replace them with your own.

## Know the Threshold of Your Engine

| Engine on RDS gp3 | Below the threshold | At or above the threshold |
|---|---|---|
| DB2 | 20 to 399 GiB: 3,000 IOPS, 125 MiB/s, fixed | 400 GiB or more: 12,000 IOPS, 500 MiB/s |
| ORACLE | 20 to 199 GiB: 3,000 IOPS, 125 MiB/s, fixed | 200 GiB or more: 12,000 IOPS, 500 MiB/s |
| SQL SERVER | No threshold | 3,000 IOPS, 125 MiB/s; you can provision more |

Above the threshold, DB2 and ORACLE volumes can be provisioned from 12,000 to 64,000 IOPS.

For most Maximo databases, crossing the threshold is enough, at a modest cost. Plan the size first: RDS storage can be increased later, but not reduced on the same instance. Pay for provisioned IOPS storage (io2) only when the measured demand is higher than gp3 can deliver. Check throughput too, the amount of data moved per second. It matters for backups and large reports.

:::tip
**The threshold belongs to RDS only.** If DB2 runs on your own EC2 servers or inside OpenShift, its volumes are EBS volumes. EBS gp3 has its own baseline, and you provision IOPS and throughput separately from size. Check the EBS documentation.
:::

On such self-managed volumes the same logic holds. Size for measured load, check the EBS bandwidth of the instance, and keep data and logs on separate volumes. A volume lives in one zone. To survive the loss of a zone you need a standby in another zone, not a volume that moves.

## Measure IOPS on Today's System

You cannot size storage for a number you have not measured. Measure for four weeks, including a month-end, every 15 minutes. Measure users and the database over the same weeks, so that you can compare the peaks.

| Engine | Where to look |
|---|---|
| DB2 | Table-space and buffer-pool monitoring functions; disk statistics of the server |
| ORACLE | Workload repository reports: physical reads, writes and redo per second |
| SQL SERVER | Virtual file statistics for each file; performance counters |
| Any | Storage array or virtual-disk statistics from the hosting platform |

Record reads and writes separately, the peak and not the average, and throughput beside IOPS. Screens are limited by IOPS. Backups and large reports are limited by throughput.

The SQL SERVER counters below only grow. Sample them every 15 minutes, subtract one sample from the next, and divide by 900 seconds. The ORACLE query returns rates per second for the last minute only, so run it every minute and keep the highest values of each 15 minutes.

```sql
-- SQL SERVER: cumulative reads, writes and bytes for the Maximo database
SELECT SYSDATETIME() AS sampled_at,
       SUM(num_of_reads) AS reads, SUM(num_of_writes) AS writes,
       SUM(num_of_bytes_read) AS bytes_read, SUM(num_of_bytes_written) AS bytes_written
FROM   sys.dm_io_virtual_file_stats(DB_ID('<maximo-db>'), NULL);

-- ORACLE: per-second rates of the last minute (sample every minute;
-- the DBA_HIST views need the Diagnostics Pack licence)
SELECT SYSDATE AS sampled_at, metric_name, ROUND(value) AS per_second
FROM   v$sysmetric
WHERE  metric_name IN ('Physical Read Total IO Requests Per Sec',
                       'Physical Write Total IO Requests Per Sec',
                       'Physical Read Total Bytes Per Sec',
                       'Physical Write Total Bytes Per Sec')
AND    group_id = 2;
```

For DB2 on Linux, the operating system gives the cleanest number. Run `iostat -dxk 900 >> db_iostat.log` on the database server. It records reads, writes and kilobytes per second for each disk, averaged over 15 minutes. Ignore the first report: it shows the average since the server started. AIX has other `iostat` options, so check its manual. On Windows, use Disk Reads/sec and Disk Writes/sec in Performance Monitor.

After go-live on RDS, CloudWatch gives the same numbers:

```sh
aws cloudwatch get-metric-statistics --namespace AWS/RDS --metric-name WriteIOPS \
  --dimensions Name=DBInstanceIdentifier,Value=<id> --statistics Maximum --period 900 \
  --start-time <ISO start> --end-time <ISO end> --region <region>
# repeat for ReadIOPS, ReadThroughput, WriteThroughput, DiskQueueDepth
```

One call returns at most 1,440 values. At 15-minute intervals that is 15 days, so use two calls for four weeks.

## Go From Measurement to Volume in Five Steps

:::fig steps
{"title":"From a Measured Peak to a Volume","alt":"Five steps. One: take the month-end peak, 7,800 IOPS, and add 25 percent, which gives 9,750. Two: choose a volume whose baseline is higher, 400 GiB for DB2 with 12,000. Three: check throughput the same way, 180 becomes 225 megabytes per second. Four, the critical step: check the storage limit of the instance. Five: record the year when growth reaches the limit.","items":[["chart-line","Peak plus 25%: 9,750 IOPS"],["hard-drive","Choose 400 GiB: 12,000 IOPS"],["gauge","Throughput: 180 becomes 225 MB/s"],["server","Check the instance limit"],["calendar","Record when growth reaches it"]],"cols":5,"hot":3,"hotlabel":"often forgotten","note":"Illustrative figures for DB2 on RDS gp3."}
:::

## Check the Instance Behind the Volume

Every RDS and EC2 instance class has its own limit for storage bandwidth and IOPS. A fast volume behind a small instance delivers only what the instance allows.

:::case
{"title":"The Perfectly Flat Line","what":"In a test, a volume of 12,000 IOPS showed a flat line at month-end, well below its rating.","why":"The database instance had a lower storage limit than the volume.","fix":"The team moved one instance size up, and the flat line disappeared."}
:::

:::checklist
{"title":"The database instance","items":[["gauge","Storage IOPS above the month-end peak plus headroom"],["server","Instance storage bandwidth at least equal to the volume's"],["memory-stick","Memory for buffer pools that hold the most-used data"],["layers-2","A standby in a second zone, the same size as the primary"],["calendar-check","An instance class of the current generation"]]}
:::

The standby must have the same size because, after a failover, the standby is production. RDS Multi-AZ does this for you. On your own servers, check it.

## Place Nine Workers in Three Zones

Six workers carry the load. Nine workers, three in each availability zone, also survive the loss of one zone. Use current general-purpose instances with 16 vCPU and 64 GiB. Create one machine set for each zone, so that a failed node is replaced in the same zone.

:::warn
**Give each worker at least 300 GB of disk.** This is IBM guidance, because the suite builds application images on the workers. A worker that runs out of disk makes the update fail in the middle of the window.
:::

Some node groups are easy to forget:

- **Infrastructure nodes** for logging and monitoring, if your platform team uses them.
- **GPU nodes** for visual inspection. They are a separate pool, with their own instance family and quota.
- **OpenShift Data Foundation nodes.** If storage comes from inside the cluster, IBM guidance is three nodes of 16 cores and 64 GB. Decide early between this and AWS storage services.

With Red Hat OpenShift Service on AWS (ROSA), the control plane is run for you. You size workers and infrastructure nodes, and you schedule the upgrades. In the classic version, the control plane instances run in your own AWS account, so add them to the bill and to the vCPU quota. On your own EC2 servers, you size and upgrade everything.

## Request Quotas a Week Early

AWS counts vCPUs, so count them the same way.

```
Workers          9 x 16 vCPU = 144
Infrastructure   3 x  8 vCPU =  24
Rehearsal env    9 x 16 vCPU = 144
Total before databases        = 312 vCPU
```

A new account starts with much lower quotas. Request compute, block storage, elastic address and load balancer quotas one week before the installation. Do it for every environment, every account and every region, including the disaster recovery region.

:::warn
**An installation that stops at 70% leaves half-built resources to clean up.** Confirm that the quotas are approved, not only requested.
:::

The vCPU quota for standard on-demand instances has its own code:

```sh
aws service-quotas get-service-quota --service-code ec2 --quota-code L-1216C47A --region <region>
aws service-quotas request-service-quota-increase --service-code ec2 --quota-code L-1216C47A \
  --desired-value <vcpus> --region <region>
aws service-quotas list-service-quotas --service-code ebs --region <region> \
  --query "Quotas[].[QuotaName,Value]" --output table
```

## Commit Only What Runs Every Hour

Three choices move the bill most: how you buy compute, whose database licence you use, and how fast the storage is. Licences can be your own or paid by the hour through the service, as the [AWS database guide](/insights-mas92-maximo-database-aws) explains.

:::fig bars
{"title":"Where the Money Goes","alt":"Bar chart of invented cost shares for the suite on AWS: workers 38 percent, database with standby 30 percent, storage 14 percent, other costs 12 percent, network 6 percent.","bg":"ice","items":[["Workers",38,"38%"],["Database and standby",30,"30%"],["Storage and backups",14,"14%"],["Nodes, monitoring, support",12,"12%"],["Network",6,"6%"]],"why":"Prices change by region and over time. Use the AWS pricing pages for real amounts.","note":"Illustrative shares, not prices."}
:::

:::fig columns
{"title":"Commit for Years or Pay on Demand","alt":"Two columns. Commit for one to three years: production workers, the production database and standby, and steady non-production. Keep on demand: the rehearsal environment, load-test capacity and temporary migration tools.","cols":[{"title":"Commit for 1 to 3 years","icon":"lock","color":"green","fit":"It runs every hour","points":[["y","Production workers"],["y","Production database and standby"],["y","Steady non-production"]]},{"title":"Keep on demand","icon":"timer","color":"yellow","fit":"You will delete it","points":[["-","Rehearsal environment"],["-","Load-test capacity"],["-","Temporary migration tools"]]}]}
:::

Commit in stages: the production baseline after the load test, and more after two month-ends confirm the usage. Two lines of the bill often surprise the sponsor:

- **A Multi-AZ database is two instances on the bill, every hour.** It is the price of recovery in a minute or two instead of hours.
- **Traffic between zones is charged.** A cluster over three zones moves data all day. Measure it in the first month.

## Plan for Backups and Growth

Storage keeps growing after go-live, with snapshots, archive logs and attachments. In some estates attachments grow larger than the database. A field team that photographs every job can add more in one year than ten years of work orders.

:::fig chain
{"title":"The Life of a Backup","alt":"A chain of four boxes. The database creates automated snapshots and archive logs, used for recovery to a point in time. Long-term backup files are kept in S3, and after 30 days a rule moves them to a cheaper archive tier. If the recovery target requires it, copies also go to a second region.","bg":"theme","items":[["database","Database","production"],["clock","Recent copies","snapshots and archive logs"],["archive","S3 archive tier","backup files over 30 days"],["map-pin","Second region","if the target requires it"]],"note":"The 30 days are an example. Agree retention with the business and the auditors."}
:::

On RDS, automated backups are kept for 35 days at most. Manual snapshots stay until you delete them, but RDS has no archive tier for them. For cheaper long-term copies, check whether your engine can write native backup files to S3. Retention is also a budget decision. Keep the documents that people need during a breakdown instantly available.

To estimate attachment growth, take documents per month, average size and the trend of the last two years. Then keep a **ceiling register**: a list of limits, with the year you expect to reach each one. Include these:

- the gp3 threshold and IOPS limit of the database volume;
- the storage bandwidth of the instance;
- the account quotas in each region;
- the growth of attachments per year;
- the core and memory limits of the database edition.

## Prove It With a Load Test

Test on AWS with a database of production size, at month-end load plus headroom. Watch IOPS, queue depth and latency on the database volume as closely as the screens.

| Example | Planned | Measured |
|---|---|---|
| IOPS at load (7,800 × 1.25) | 9,750 | 8,600 |
| Volume | 400 GiB gp3 | Keep: baseline 12,000 |
| Instance bandwidth headroom | 20% | 31% |

Keep the scripts and results, with the date and the catalog version. Run them again before every major update. The rehearsal environment should be full size, or its timings mean little. Delete it after go-live.

## If You Know the Azure Version

The method is the same. The limits have different names.

| Topic | Azure | AWS |
|---|---|---|
| Workers | Ds or Das v6 general purpose | Current general purpose, 16 vCPU and 64 GiB |
| Managed control plane | Azure Red Hat OpenShift | ROSA |
| Disk limits | Uncached disk caps of the VM | EBS bandwidth of the instance |
| Managed database storage | Tier and VM limits | gp3 threshold, then provisioned IOPS |
| Quotas | Regional vCPU for each VM family | vCPU, EBS, addresses, load balancers per region |
| Commitments | Reservations, savings plans | Savings plans, reservations |

On both platforms the managed control plane is outside your worker budget.

## Before You Install

Keep the evidence in one workbook, for example `maximo-sizing-aws.xlsx`. Add four sheets to the sizing workbook: IOPS samples, the threshold check for your engine, the quota requests with dates, and the committed and on-demand costs.

:::checklist
{"items":[["server","Node counts are final for each zone, with GPU and storage nodes"],["hard-drive","Workers have 300 GB of disk in the machine sets"],["database","The database volume is chosen for IOPS and throughput"],["gauge","Instance limits are verified for database and workers"],["layers-2","The standby has the size of the primary"],["map-pin","Quotas are approved in all regions and environments"],["archive","Backup flow, retention and second-region copies are agreed"],["calendar","Commitments are staged and on-demand items have a deletion date"],["activity","Load-test scripts are ready, with an agreed date"]]}
:::

## Sources

- [AWS, Amazon RDS DB instance storage](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/CHAP_Storage.html)
- [AWS, Amazon RDS for DB2 FAQs](https://aws.amazon.com/rds/db2/faqs/)
- [IBM, Maximo Application Suite sizing guidance](https://ibm-mas.github.io/mas-performance/mas/sizing/guidance/)
- IBM Docs, Prerequisites for installing Maximo Application Suite on AWS (service quotas)
- [Red Hat Cloud Experts, Maximo Application Suite on ROSA](https://cloud.redhat.com/experts/rosa/mas/)
