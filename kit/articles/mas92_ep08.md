---
title: Sizing Maximo Application Suite 9.2: From Users to Nodes
lead: Your old servers tell you what was bought ten years ago, not what you need now. This guide takes you from real user measurements to a number of cluster nodes that survives the loss of a zone. Every multiplication is shown, so you can check it and repeat it with your own figures.
theme: maximo
photo: network
---
## The Whole Calculation in One View

:::fig chain
{"title":"From 2,000 Names to 9 Nodes","alt":"A chain of five boxes. 2,000 named users become 520 users at the same time at the peak. They need 19 Manage pods. With the suite foundation and headroom that makes 73 cores. The result is 6 nodes for the load, or 9 nodes to survive the loss of a zone.","items":[["users","2,000 names","from the licence report"],["activity","520 at peak","at the same time"],["boxes","19 pods","for Maximo Manage"],["cpu","73 cores","with foundation, headroom"],["server","9 nodes","6 carry the load"]],"key":4,"note":"Illustrative figures."}
:::

A **pod** is one running copy of a program in OpenShift. A **node** is a server that runs pods. The example uses Azure, but the method works on any cloud. The [AWS guide](/insights-mas92-sizing-aws-storage-iops-cost) adds storage, quotas and cost.

All figures are invented planning values. Replace them with your measurements and confirm them with a load test.

## Count People Who Work at the Same Time

The number of named users only helps you check licences. The input for sizing is the **peak of concurrent users**: people with an open session at the same moment. In the example it is 520. Of these, 120 are heavy users, such as planners and schedulers with large lists.

:::fig bars
{"title":"An Hourly Average Hides the Peak","alt":"Bar chart of concurrent users in the same busy period. The hourly average shows about 410 users. Measured every 15 minutes, the real peak is 520 users.","items":[["Hourly average",410,"about 410",true],["15-minute peak",520,"520"]],"why":"Sizing from the average leaves 110 people without capacity.","note":"Illustrative figures."}
:::

:::checklist
{"title":"How to measure","items":[["calendar","Measure at least four weeks, including a month-end"],["timer","Count sessions every 15 minutes, or more often"],["key","Use the login tracking of Maximo; switch it on now if it is off"],["map","With several time zones, measure each region: peaks can add up"],["chart-line","Look at the shape: a level that lasts all month-end week matters most, but a Monday spike must still fit"]]}
:::

This read-only query returns one row for each session: a login, ended by the next tracked event of the same user. First check the result values on your system with `SELECT attemptresult, COUNT(*) FROM logintracking GROUP BY attemptresult`.

```sql
SELECT userid, login_at, end_at
FROM (
  SELECT userid, attemptresult, attemptdate AS login_at,
         LEAD(attemptdate) OVER (PARTITION BY userid ORDER BY attemptdate) AS end_at
  FROM   logintracking
  WHERE  attemptresult IN ('LOGIN', 'LOGOUT', 'TIMEOUT')
  AND    attemptdate >= CURRENT DATE - 35 DAYS
  -- ORACLE: SYSDATE - 35; SQL SERVER: DATEADD(day, -35, GETDATE())
) s
WHERE  attemptresult = 'LOGIN'
ORDER  BY login_at;
```

Export the rows to a workbook. For each 15-minute slot, count the sessions that were open:

```
=COUNTIFS(login_col,"<"&slot_end, end_col,">"&slot_start)
 + COUNTIFS(login_col,"<"&slot_end, end_col,"")
```

The highest slot is your peak. Two things can make the result wrong. A session without a tracked logout runs until the next login of that user, which can be days later, or has no end.

Before you count, limit each session: if the end is empty or more than 12 hours after the login, use the login time plus 12 hours. If one user has two sessions open, the query ends the first one too early, and the result is too low. Compare one busy hour with the sessions that your servers report.

## Turn Users Into Pods

IBM publishes how many users one Manage user interface (UI) pod can serve:

| Workload | Users per UI pod |
|---|---|
| Typical | 50 to 75 |
| Heavy work order or scheduling use | 30 to 40 |

Plan with the low number until your load test says otherwise. Save-time scripts, large custom lists and complex start centres reduce the real number.

```
Typical users   400 / 50 per pod  =  8 pods
Heavy users     120 / 30 per pod  =  4 pods
UI pods at peak                   = 12
+ 1 for restarts and node drains  = 13 UI pods
Cron 2 + Integration 2 + Report 2 =  6   (from measured load on today's servers)
Manage pods total                 = 19
```

Manage splits its work into bundles, and each bundle has its own type of pod. Size each one from its own measurement.

:::fig quad
{"title":"Four Bundles, Four Measurements","alt":"Four types of Manage pod and the measurement for each. User interface: concurrent users at the peak. Cron: scheduled work, where more copies do not make one task faster. Integration: messages in the busiest hour. Report: heavy reports that run at the same time.","items":[["monitor","User interface","Concurrent users at the peak","sky"],["clock","Cron","Scheduled work; more copies do not speed up one task","yellow"],["shuffle","Integration","Messages in the busiest hour","teal"],["file-text","Report","Heavy reports at the same time, from the usage log","coral"]]}
:::

Plan **2 cores and 8 GB for each Manage pod** at the peak. For 19 pods this is 38 cores and 152 GB. It is a planning assumption, and your load test replaces it.

IBM lists a request of 1 core and 2 GB for each additional Manage pod, with a limit of 6 cores and 10 GB. The request is what the cluster reserves. Planning uses the expected peak, so it is higher than the request.

## Add the Foundation Nobody Counts

The suite uses capacity before the first user logs in. It runs its core, identity and licence services, MongoDB, operators, monitoring and logging. Microsoft gives about 13 vCPU for the suite core alone in a standard base installation.

:::fig bars
{"title":"What Fills the 73 Cores","alt":"Bar chart of cores in the example. The suite foundation needs 20 cores, Maximo Manage needs 38, and headroom of 25 percent adds 14.5. The total is 72.5 cores, rounded up to 73.","bg":"ice","items":[["Suite foundation",20,"20"],["Maximo Manage",38,"38"],["Headroom of 25%",14.5,"14.5"]],"why":"20 + 38 + 14.5 = 72.5, rounded up to 73 cores.","note":"Illustrative figures. The foundation includes about 13 vCPU for the core."}
:::

Memory follows the same steps: 64 GB for the foundation, 152 GB for Manage and 54 GB of headroom make **270 GB**.

The database is outside this budget when it runs on its own servers or as a managed service. If DB2 Warehouse runs in the cluster, add at least 6.1 cores and 18 GB for each instance, as IBM advises.

:::tip
**Use IBM's sizing calculator as well.** The calculator contains IBM's experience, and your arithmetic contains your measurements. If they disagree strongly, one input is wrong. Find out which one.
:::

## Turn Cores and Memory Into Nodes

Microsoft recommends current general-purpose sizes, such as the Dsv6 series. A worker with 16 vCPU and 64 GB has about 14 cores and 56 GB left for your pods, after the system takes its part.

| Check | Needed | Per node | Nodes |
|---|---|---|---|
| Cores | 73 | 14 | 5.2, so **6** |
| Memory | 270 GB | 56 GB | 4.8, so 5 |

The larger answer wins: **6 nodes**. Always round up. Never round a requirement down to fit a budget. Change the zone policy instead, and record that decision.

A node is also the unit that you lose in a failure and empty during maintenance. Several medium nodes are therefore kinder than a few very large ones. Some teams also separate node pools for Manage, for the suite foundation, and for logging and monitoring.

:::warn
**Keep the limit overcommit below 300% on each node, for CPU and memory.** The cluster places pods by their requests, but pods can grow to their limits. This is IBM guidance.
:::

## Decide What Happens When a Zone Fails

An availability zone is one or more separate data centres in a cloud region. If one of three zones fails, the other two must carry everything.

:::fig columns
{"title":"One Zone Fails at Month-End","alt":"Two designs compared when one of three zones fails. Six nodes, two in each zone: four nodes remain, 4 of the 6 needed, so service is degraded or stops at month-end. Nine nodes, three in each zone: six nodes remain, the full need, so service continues.","cols":[{"title":"6 nodes, 2 per zone","icon":"triangle-alert","color":"coral","fit":"Lower monthly cost","points":[["-","4 nodes remain"],["n","4 of the 6 needed"],["n","Slow or stopped at month-end"]]},{"title":"9 nodes, 3 per zone","icon":"shield-check","color":"green","fit":"Three more nodes to pay","points":[["-","6 nodes remain"],["y","The full need"],["y","Service continues"]]}],"note":"Illustrative figures."}
:::

The arithmetic is short. Six nodes must fit in two zones, so each zone needs three, and three zones need nine.

Nodes alone are not enough: the volumes, MongoDB and the Maximo database must also survive the loss of a zone. Test this before go-live. Nine nodes also leave room for cluster upgrades, which normally empty one worker node at a time. Still choose a quiet time, because users on a stopped pod can lose their session. Microsoft's minimum is two workers in each zone.

Two zones can also work for the workers, if each zone can carry the full load alone. MongoDB and the cluster control plane still need three zones, because a majority of their members must survive. Three zones spread the cost of spare capacity better.

**This is a business decision.** Show the sponsor the monthly cost of three extra nodes beside the cost of a bad month-end. Record the choice.

## Keep Headroom and Growth Apart

Headroom covers peaks inside one day. Growth covers years. With 10% more users each year, the example grows like this:

| Year | Peak users | Typical and heavy | UI pods, with 1 spare |
|---|---|---|---|
| 0 | 520 | 400 and 120 | 13 |
| 3 | 692 | 532 and 160 | 18 |

Write the limits you will meet in a **ceiling register**, with the year you expect to reach each one. Include UI pods per node, nodes per zone, the core and memory limits of the database edition, subnet addresses and storage speed. A limit you know is a budget line. A limit you discover is an incident.

Do not forget the other environments. A common pattern is one shared non-production cluster at about half of production. Add a temporary full-size environment for rehearsals, with a database of production size, and delete it after go-live.

## Reserve Addresses and Disk Early

The suite with its standard applications runs more than 800 pods. Address ranges are hard to change later, so involve the network team before the cluster exists.

| Network part on Azure | Microsoft guidance |
|---|---|
| Virtual network | /16, where the landing zone allows it |
| Control plane and workers | At least /24 each |
| Private endpoints | /27 or larger |
| Bastion | /26 |
| Pods | Around /21, if a different network plug-in takes pod addresses from your range |

- **Worker disk:** at least 300 GB for each node, as IBM recommends. The suite builds application images on the workers.
- **Disk speed:** check the uncached IOPS and throughput limits of each VM size, for workers and database servers.
- **Shared volumes on Azure:** use Azure Files Premium (NFS) where needed, with zone-redundant storage and private endpoints. Do not use Blob through the CSI driver for these volumes.
- **Worker sizes on Azure:** choose Ds or Das sizes with premium storage support. Visual inspection needs separate nodes with NVIDIA GPUs.
- **Control plane:** on Azure Red Hat OpenShift the service manages it, outside your worker budget. You still pay for its virtual machines, so add them to the cost.

## Size the Database From Its Own Load

| Input | How to measure it | Example |
|---|---|---|
| CPU at the month-end peak | Server monitoring, every 15 minutes | 6 of 16 cores busy |
| IOPS at the peak | Database or storage monitoring | 7,800 |
| Throughput at the peak | The same | 180 MB/s |
| Most-used data | Buffer pool hit ratios, data growth | 120 GB |
| Growth | Data growth query from [discovery](/insights-mas92-pre-migration-discovery) | 12% more data per year |

IOPS are read and write operations per second. Size storage from them, not from gigabytes. Use the same 25% headroom and the same zone policy. The standby has the size of the primary. On Azure, compare the disk limits of the VM with the IOPS, as the [Azure database guide](/insights-mas92-maximo-database-azure) explains.

## Prove It With a Load Test

:::fig steps
{"title":"A Load Test You Can Trust","alt":"Six steps for a load test: script real month-end work; use a database of production size; run at the measured peak plus headroom; increase the load in steps and wait until memory is stable; record the response time of each user journey; change the plan to match the results.","items":[["clipboard-list","Script real month-end work"],["database","Use a production-size database"],["users","Run peak load plus headroom"],["trending-up","Raise the load in steps"],["timer","Record time for each journey"],["pencil","Adjust the plan, up or down"]],"cols":3}
:::

Run the test before go-live, and point integrations and emails at test systems, never at live ones. Include planners with large lists, technicians who close work orders, reports and integrations. Add think time between clicks. Hold each step until memory is stable.

| Example | Planned | Measured | Action |
|---|---|---|---|
| Cores per UI pod | 2.0 | 1.6 | Keep the spare for growth |
| Heavy users per pod | 30 | 34 | Keep the plan |
| Nodes | 9 | 9 | Keep |

## Build a Workbook You Can Run Again

Use one sheet for each step, for example in `maximo-sizing-workbook.xlsx`. Each step is a formula on the one before, so a new input changes the result.

| Sheet | Content |
|---|---|
| Inputs | Named, peak and heavy users; messages and heavy reports in the peak hour; cron load; database IOPS; growth; zone policy |
| Sessions | Login export and 15-minute counts |
| Pods | Users per pod, one spare, other bundles |
| Cores | Pods × plan per pod, plus foundation, plus headroom |
| Nodes | `=MAX(ROUNDUP(cores/usable_cores,0), ROUNDUP(memory/usable_memory,0))` |
| Zones | `=ROUNDUP(nodes/(zones-1),0)*zones` |
| Ceilings | One row for each limit, with its year |

For the example, the zone formula is `ROUNDUP(6/2,0)*3 = 9`. Write the source beside every input and an owner beside every assumption. Calculate again at every major release, after a large change in the organisation, and when a limit is less than one year away.

:::checklist
{"title":"Check before you sign the number","items":[["users","The input is concurrent users, not licences"],["timer","Peaks come from 15-minute counts, not hourly averages"],["boxes","Each bundle has its own size"],["layers","The suite foundation is in the budget"],["shield","The loss of a zone is in the arithmetic"],["trending-up","Headroom and growth are separate"],["network","Subnets have room for future pods"],["hard-drive","Worker disks have 300 GB or more"],["activity","A load test is planned before go-live"]]}
:::

## Sources

- [IBM, Maximo Application Suite sizing guidance](https://ibm-mas.github.io/mas-performance/mas/sizing/guidance/)
- [Microsoft Learn, Deploy IBM Maximo Application Suite on Azure](https://learn.microsoft.com/en-us/azure/architecture/example-scenario/apps/deploy-ibm-maximo-application-suite) (updated 18 August 2026)
- IBM Docs, Maximo Application Suite capacity planning and sizing calculator
