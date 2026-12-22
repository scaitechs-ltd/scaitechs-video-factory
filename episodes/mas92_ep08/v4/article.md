# Sizing Maximo Application Suite 9.2: From Users to Nodes

*By Flavio Negri, SCAITECHS LTD*

Six servers with eight cores each tells you what was bought ten years ago. It does not tell you what Maximo Manage in Maximo Application Suite 9.2 needs now. This guide sizes a synthetic estate from real measurements to a node count that survives the loss of an availability zone, with every multiplication shown so you can check it. The worked example uses Azure; the method is cloud-neutral, and the AWS guide that follows adds storage, quotas and cost.

All figures below are **synthetic planning values**. Replace them with your measurements and confirm them with a load test.

---

## 1. Measure the right thing

| Number | Use |
|---|---|
| Named users (2,000 in the example) | Licensing cross-check only |
| **Peak concurrent users** (520) | The sizing input |
| Heavy users at peak (120) | Planners and schedulers in large lists and scheduling tools |

**How to measure:**
- At least **four weeks, including a month-end**, at **15-minute** intervals or finer.
- Source: Maximo's login tracking (count active sessions per 15-minute slot). If login tracking is off, switch it on now.
- Hourly averages hide peaks: in the example the hourly average at peak is about 410, the real 15-minute peak 520.
- If users span time zones, measure per region; peaks can stack.
- Prefer the plateau that lasts all month-end week over a single Monday spike.

**Copy-ready: sessions from login tracking.** This read-only query turns Maximo's login tracking into one row per session: each login, ended by the same user's next tracked event. Check the result values on your system first with `SELECT attemptresult, COUNT(*) FROM logintracking GROUP BY attemptresult`.

```sql
SELECT userid, login_at, end_at
FROM (
  SELECT userid, attemptresult, attemptdate AS login_at,
         LEAD(attemptdate) OVER (PARTITION BY userid ORDER BY attemptdate) AS end_at
  FROM   logintracking
  WHERE  attemptresult IN ('LOGIN', 'LOGOUT', 'TIMEOUT')
  AND    attemptdate >= CURRENT DATE - 35 DAYS          -- ORACLE: SYSDATE - 35; SQL SERVER: DATEADD(day, -35, GETDATE())
) s
WHERE  attemptresult = 'LOGIN'
ORDER  BY login_at;
```

Export the rows to the sizing workbook and count, for each 15-minute slot, the sessions with `login_at` before the slot ends and `end_at` after it starts (or still open): `=COUNTIFS(login_col,"<"&slot_end, end_col,">"&slot_start) + COUNTIFS(login_col,"<"&slot_end, end_col,"")`. The highest slot is your peak concurrent users. Sessions that end without a tracked logout run until the user's next login, so the result errs slightly high, which is the safe side.

A licence usage report counts people, not simultaneous sessions. Use it as a cross-check, never as the input.

**Diagram for the illustrator:** a four-week line of concurrent sessions with weekday humps; a red marker on the month-end peak (520); an hourly-average overlay flattening it to 410.

---

## 2. Users to pods

IBM's Maximo Application Suite performance guidance gives users per Manage UI pod:

| Workload | Users per UI pod |
|---|---|
| Typical | 50 to 75 |
| Heavy work order or scheduling use | 30 to 40 |

Plan at the **low end** until your load test says otherwise. Customisations (save-time scripts, large custom lists, complex start centres) push the real number down.

### The calculator

```
Typical users   400 / 50 per pod  =  8 pods
Heavy users     120 / 30 per pod  =  4 pods
UI pods at peak                   = 12
+ 1 for restarts and node drains  = 13 UI pods
Cron 2 + Integration 2 + Report 2 =  6   (from measured load on today's servers)
Manage pods total                 = 19
```

Size each bundle from its own baseline:
- **UI**: concurrent users, as above.
- **Cron**: scheduled work; more replicas do not make one task faster.
- **Integration (MEA)**: messages per hour at the busiest hour.
- **Report**: concurrent heavy reports, from the report usage log.

### Pods to resources

Planning assumption: **2 cores and 8 GB per Manage pod at peak** (validate in the load test).

| | Value |
|---|---|
| Cores | 19 × 2 = 38 |
| Memory | 19 × 8 GB = 152 GB |

For reference, IBM lists each additional Manage pod at a request of 1 core / 2 GB and a limit of 6 cores / 10 GB.

---

## 3. The foundation nobody counts

Before the first user logs in, the suite runs its core, identity and licence services, MongoDB, operators, monitoring and logging. Microsoft's guidance puts the suite core alone at about **13 vCPU** for a standard base install.

| Block | Cores | Memory |
|---|---|---|
| Foundation (core ~13 vCPU + dependencies; planning value) | 20 | 64 GB |
| Manage | 38 | 152 GB |
| **Workload** | **58** | **216 GB** |
| Headroom 25% (peaks inside the day) | +14.5 | +54 GB |
| **Requirement** | **72.5 → 73** | **270 GB** |

**The database is outside this budget** when it runs on VMs or a managed service; size it from its own measured load. If DB2 Warehouse runs in the cluster, IBM's guidance is at least **6.1 cores and 18 GB per instance**; add it explicitly.

Cross-check with IBM's sizing calculator. A large disagreement means one input is wrong; find which.

**Diagram for the illustrator (node budget):** one stacked bar: foundation (grey, 20), Manage (blue, 38), headroom (amber, 15), with a small label on the foundation: "Core ≈ 13 vCPU (Microsoft)".

---

## 4. Pods to nodes

Microsoft recommends current-generation general-purpose sizes such as the Dsv6 series for all workloads except GPU-based visual inspection. Example: 16 vCPU / 64 GB workers, with about **14 cores and 56 GB usable** after system reservations.

| Check | Needed | Per node | Nodes |
|---|---|---|---|
| Cores | 73 | 14 | 73 / 14 = 5.2 → **6** |
| Memory | 270 GB | 56 GB | 270 / 56 = 4.8 → 5 |
| **Answer** | | | **6 (the larger)** |

**Node size trade-off.** A node is also the unit you lose and drain. Medium nodes, more of them, make failure and maintenance arithmetic kinder than a few very large nodes. Some teams separate node pools (Manage, suite foundation, infrastructure for logging and monitoring).

**Overcommit.** Pods are scheduled on requests but burst to limits. IBM's guidance: keep CPU and memory **limit overcommit below 300%** per node.

---

## 5. Lose a zone

| Design | Zone lost | Remaining | Result at peak |
|---|---|---|---|
| 6 nodes, 2 per zone | 1 of 3 | 4 nodes (two thirds of need) | Degraded / outage at month-end |
| **9 nodes, 3 per zone** | 1 of 3 | 6 nodes (full need) | Service continues |

Arithmetic: 6 nodes must fit in 2 zones → 3 per zone → 3 × 3 zones = **9 nodes**. This is also well above Microsoft's minimum of two workers per availability zone, and it covers rolling cluster upgrades that drain nodes one at a time.

**It is a business decision.** Show the sponsor the monthly cost of three extra nodes beside the cost of a degraded month-end, and record the choice.

**Diagram for the illustrator:** three zone columns; zone 3 greys out; pods migrate into zones 1 and 2; in the 6-node version four pods overflow in red, in the 9-node version all pods land in green.

---

## 6. Headroom is not growth

Headroom covers peaks within a day. Growth covers years. Keep them separate.

| Year | Peak users (+10%/yr) | Typical / heavy | UI pods (incl. +1) |
|---|---|---|---|
| 0 | 520 | 400 / 120 | 13 |
| 3 | 692 | 532 / 160 | 11 + 6 + 1 = **18** |

About five more UI pods by year three (heavy users grow too).

### The ceiling register

| Ceiling | Today | Reached in |
|---|---|---|
| UI pods per node at peak | — | — |
| Nodes per zone | 3 | — |
| Database edition core and memory limits | — | Year 3 (example) |
| Subnet address space | /24 workers | — |
| Storage performance per volume | — | — |

A ceiling you know is a budget line; one you discover is an incident.

### Non-production

Test, training, development and upgrade rehearsal environments need clusters too; rehearsals need a production-sized database for honest timings. A common pattern: one shared non-production cluster at about half of production, plus a temporary full-size rehearsal environment deleted after go-live.

---

## 7. Network and storage

**Addresses.** The suite with standard applications deploys more than 800 pods. Microsoft's guidance for ARO: a /16 virtual network where the landing zone allows, at least /24 for the control-plane subnet and /24 for workers, /27 or larger for private endpoints, /26 for a bastion subnet, and around /21 for pods if an alternate network plug-in assigns pod addresses from your range. Address ranges are hard to change later; involve the network team early.

**Disk.** IBM recommends at least **300 GB per worker node**, because the suite builds application images on workers. Size database storage from measured IOPS at month-end, not gigabytes, and remember VM-level disk caps (see the Azure database guide).

---

## 8. Prove it

Script real month-end journeys (planners on large lists, technicians closing work orders, reports, integrations). Run at measured peak plus headroom on the target with a production-sized database. Ramp in steps, hold each step until memory settles, include think time, record response time per journey.

| | Planned | Measured (example) | Action |
|---|---|---|---|
| Cores per UI pod at peak | 2.0 | 1.6 | Keep spare for growth |
| Heavy users per pod | 30 | 34 | Keep plan |
| Nodes | 9 | 9 | Keep |

Adjust the plan to the measurements, in both directions.

---

## 9. The whole waterfall

| Step | Value |
|---|---|
| Named users | 2,000 |
| Peak concurrent users | 520 |
| Manage pods | 19 |
| Cores including headroom | 73 |
| Nodes | 6 |
| Nodes, zone-loss safe | **9** |

---

## 10. Inputs worksheet (fill in for your estate)

| Input | Source | Your value |
|---|---|---|
| Named users | Licence report | |
| Peak concurrent users (15-min, 4 weeks incl. month-end) | Login tracking | |
| Heavy users at peak | Role analysis | |
| Integration messages per peak hour | Message tracking / queue statistics | |
| Concurrent heavy reports at peak | Report usage log | |
| Cron load today (cores at peak) | Server monitoring | |
| Database IOPS and throughput at peak | Database monitoring | |
| Growth per year (users, sites) | Business plan | |
| Zone-loss policy | Sponsor decision | |

---

## 11. Common questions

**Can we use IBM's calculator instead of all this?** Use both. The calculator encodes IBM's experience; your arithmetic encodes your measurements. Disagreement is information.

**Why plan two cores per UI pod when the request is one core?** Requests are what the scheduler reserves; planning uses expected peak usage. Your load test replaces the planning value.

**Do we need three zones?** Not always. Two zones with enough capacity in each can also survive a zone loss; three zones spread the cost of spare capacity more evenly.

**How often should we re-size?** At every major release, after any large organisational change, and whenever the ceiling register says a limit is within a year.

---

## 12. Sizing the database server (when it is outside the cluster)

The node budget above excludes the database. Size it from its own measurements:

| Input | How to measure | Example (synthetic) |
|---|---|---|
| CPU at month-end peak | Database server monitoring, 15-min | 6 of 16 cores busy |
| IOPS at peak | Database or storage monitoring | 7,800 |
| Throughput at peak | Same | 180 MB/s |
| Hot working set | Buffer pool hit ratios, data growth | 120 GB |
| Growth | Query D from discovery | +12% data per year |

Apply the same headroom (25%) and the same zone policy: the standby is sized like the primary. On Azure, check the VM's disk limits against the IOPS figure; on AWS, the storage threshold and instance bandwidth (see the AWS sizing guide).

---

## 13. Pitfalls checklist

- [ ] Licences used as concurrency
- [ ] Hourly averages used instead of 15-minute peaks
- [ ] One blended number instead of per-bundle sizing
- [ ] Suite foundation missing from the node budget
- [ ] Limit overcommit above 300% per node
- [ ] Zone loss not tested in the arithmetic
- [ ] Headroom and growth mixed together
- [ ] Subnets sized for today's pods only
- [ ] Worker disks under 300 GB
- [ ] No load test before go-live

---

## 14. How to read the numbers in this guide

- **Exact figures are for checking, rounded figures are for talking.** On screen and in this guide we keep decimals (72.5 cores); in meetings say "about seventy-three".
- **Every planning value has an owner and a test.** 2 cores per pod is a planning assumption owned by the architect and replaced by the load test.
- **Divide, then round up.** Node counts always round up; pod counts always round up; never round a requirement down to fit a budget, change the zone policy instead and record that decision.
- **Keep the inputs worksheet with the answer.** A sizing without its inputs cannot be re-run when the estate changes.

**Diagram for the illustrator (calculation waterfall):** six bars from left to right, each starting where the previous ended: named users (2,000, grey), peak concurrent (520, blue), Manage pods (19), cores with headroom (73), nodes (6), zone-safe nodes (9, green). Small multiplication labels between bars.

---

## Azure-specific notes

- **Worker sizes.** Microsoft recommends current-generation Ds or Das series (such as Dsv6) with premium storage support for all workloads except GPU-based visual inspection, which needs NVIDIA GPU nodes.
- **Minimums.** At least two workers per availability zone; on ARO the control plane is managed by the service and is not in your worker budget.
- **Disks.** Check each VM size's uncached disk IOPS and throughput limits against the disks you attach, for workers and for any database VMs.
- **Storage classes.** Azure Files Premium (NFS) for shared volumes where needed; zone-redundant storage with private endpoints; no Blob through the CSI driver for these volumes.
- **Subnets.** Agree /16, /24 and /21 ranges with the network team before the cluster exists.

---

## Key takeaways

1. Size from peak concurrent users at 15-minute resolution over a month-end, never from licences or hourly averages.
2. Convert users to pods per bundle with IBM's guidance, planning at the low end.
3. Add the suite foundation (about 13 vCPU for the core alone, per Microsoft) before Manage.
4. Check nodes by cores and by memory; the larger answer wins.
5. Design for the loss of a zone and let the sponsor choose the cost.
6. Keep headroom and growth separate, and prove everything with a load test.

**Where this fits in the series.** Discovery produces the evidence; the ORACLE to DB2 and reports guides convert what you have; the guide on what 9.2 really changes and the OpenShift guide cover the upgrade and the new operating model; the platform, database and sizing guides turn decisions into a design you can build and defend.

---

## Template to copy: the sizing workbook

Suggested file name `maximo-sizing-workbook.xlsx`, one sheet per step, each step a formula on the one before, so a changed input flows through:

| Sheet | Content |
|---|---|
| 1 Inputs | The worksheet in section 10 |
| 2 Sessions | Login tracking export and the 15-minute slot counts above |
| 3 Pods | Users per pod (typical and heavy), +1 spare, bundles from measured load |
| 4 Cores | Pods × per-pod plan, + foundation, × headroom |
| 5 Nodes | Usable cores and memory per node; `=MAX(ROUNDUP(cores/usable_cores,0), ROUNDUP(memory/usable_memory,0))` |
| 6 Zones | Nodes needed to survive one zone: `=ROUNDUP(nodes/(zones-1),0)*zones` |
| 7 Ceilings | The ceiling register, one row per limit, with the year it is reached |

For the example estate, sheet 6 gives `ROUNDUP(6/2,0)*3 = 9`, the same answer as section 5.

---

## Sources

- IBM Maximo Application Suite performance guidance, "Sizing guidance" (users per UI pod, per-pod request/limit, DB2 Warehouse minimum, overcommit, 300 GB per worker): https://ibm-mas.github.io/mas-performance/mas/sizing/guidance/
- Microsoft Learn, "Deploy IBM Maximo Application Suite on Azure" (Dsv6 guidance, 13 vCPU core, minimum workers per zone, subnet sizing, 800+ pods; updated 18 Aug 2026): https://learn.microsoft.com/en-us/azure/architecture/example-scenario/apps/deploy-ibm-maximo-application-suite
- IBM Docs, Maximo Application Suite capacity planning and sizing calculator, ibm.com/docs

---

*Disclaimer: this article gives general information only, not professional advice. All figures are synthetic planning values for illustration; your estate will differ. Validate with IBM's sizing guidance and tools, your cloud provider's documentation, and your own load tests. SCAITECHS LTD accepts no responsibility for errors in calculations, information or advice, or for decisions based on this content. IBM and Maximo are trademarks of IBM. Azure is a trademark of Microsoft.*
