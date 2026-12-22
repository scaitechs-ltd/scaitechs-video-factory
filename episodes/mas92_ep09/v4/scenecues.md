---
title: MAS92 Sizing on AWS, scene cues v4 (rewrite 22 Dec 2026)
clearance: public
engine: renderer/v3 (cues_v3_plan.py -> director.py -> gate_v3.py)
series_position: "last episode of the series; teaser points to the Integration series"
next_title: "Maximo Application Suite 9 Integration"
families: "addendum 22 Dec: every scene tagged family=drawn|photo|slide; photo scenes carry query and fallback"
---

# Sizing Maximo Application Suite 9.2 on AWS: Storage, IOPS, Quotas and Cost

**Series:** Moving to Maximo Application Suite 9.2. **Presenter:** Mark (AI-generated presenter, labelled on screen). **Challenger:** placeholder voice "Challenger" (no name, no face).
**Format:** long, 16:9 1920x1080, target 13:30 including the 20 s end card. Same synthetic estate as the previous video, so the compute answer is recapped, not repeated.
**Own look:** opening = an IOPS line that climbs at month-end and hits a flat ceiling at 3,000 while a queue of red requests piles up. Hero diagram = a baseline heat calendar (a month of squares, month-end glowing). Signature device = a cost dial with three needles (on demand, committed, licence model). Motif: orange outline grid. No episode numbers on screen.
**Palette:** AWS outline #FF9900 (outlines only, no logos), Maximo blue #1F5FBF, red #C62828 for ceilings, amber #E0A100, green #2E7D32, navy #0B1726, off-white #F5F7FA. Fonts Inter / JetBrains Mono.
**Asset policy:** Pexels, Pixabay or Unsplash only; no logos, no recognisable people. Estate synthetic, tagged "Synthetic example: planning values".
**Numbers rule:** exact figures on screen; spoken figures rounded; IOPS spoken as "I-O-P-S" by the voice layer, written "IOPS" in captions.

---

## 0. Hook

### Part 1: Hook, the method recap and workers
[[T01 hook_burst | id=V01 | family=photo | text="Needed 7,800. Got 3,000." | broll="Macro of a hard disk platter spinning, cool light" | kw="hard disk platter macro; disk drive spinning close" | query="hard disk platter macro spinning" | fallback="drawn illustration: a gauge stuck at 3,000" | src="Pexels video" | motion="IOPS line climbs through month-end and flattens hard at 3,000; red request blocks pile up behind the ceiling; '7,800 needed' label pulses" | beats=0.5;3.5;6.6;9.6 | sfx=whoosh]]
**MARK:** Two hundred and fifty gigabytes of data. Month-end needed seven thousand eight hundred IOPS. The database volume delivered three thousand, and it could not be raised.
[[T02 presenter | id=V02 | family=drawn | slot=[MARK ON SCREEN] | lower_third="Mark, AI-generated presenter, SCAITECHS Academy" | text="On AWS, storage and quotas change the answer" | motion="name card slides in; AI label top right; orange outline grid behind" | beats=0.5;4.2;7.9;11.6]]
I'm Mark, an AI-generated presenter. On AWS, the cores are rarely the hard part of sizing Maximo. Storage thresholds, account quotas and the pricing model change the answer just as much.
[[TS title_slide | id=V03 | family=slide | text="Sizing Maximo Application Suite 9.2 on AWS" | series="Moving to Maximo Application Suite 9.2" | subtitle="Storage, IOPS, quotas and cost" | motion="title slides in; a cost dial with three needles settles behind it" | beats=0.6;1.6]]
Storage, IOPS, quotas and cost, for the same estate as the previous video.
[[T14 timeline | id=V04 | family=slide | text="What you will get" | steps="The method in one minute; Workers on AWS; Database storage thresholds; Instance limits; Quotas; The cost dial; Backups and growth; Prove it" | motion="roadmap line draws; eight milestones pop as named" | beats=0.8;2.5;4.2;5.9;7.7;9.4;11.1;12.8]]
A one-minute recap of the method, then workers on AWS, the storage thresholds that caught our opening database, instance limits, quotas, the cost dial, backups and growth, and the load test that proves it.

---

## 1. The method in one minute

[[CW chapter_wipe | id=V05 | family=drawn | text="The method in one minute" | hold=0.5 | sfx=whoosh | motion="0.6 s orange-grid wipe"]]
[[T09 chart | id=V06 | family=drawn | text="A month of load, square by square (synthetic)" | motion="heat calendar of 30 days × 24 hours builds day by day; weekday mornings warm; the last three working days glow red; a '520 peak' tag pins on day 29 at 10:00" | beats=1.0;4.7;8.3;12.0;15.7;19.3;23.0;26.7;30.3;34.0 | illustrative=true | sfx=tick]]
The method does not change with the cloud. Measure four weeks including a month-end, at fifteen-minute intervals. In this synthetic estate the heat calendar shows the same story every month: warm weekday mornings, and a red band across the last three working days, peaking at five hundred and twenty concurrent users. Capture the database's own load over the same weeks: operations per second and throughput from the database's monitoring views, or from the storage layer, at the same fifteen-minute resolution, so compute and storage peaks line up.
[[T05 migration_path | id=V07 | family=drawn | text="The waterfall, recapped" | steps="520 peak users; 19 Manage pods; 73 cores; 6 nodes; 9 nodes zone-safe" | motion="a path draws left to right; each station drops in with its number as the previous one shrinks into it" | beats=1.0;4.2;7.5;10.7;14.0;17.2 | sfx=tick]]
From the previous video: five hundred and twenty peak users become nineteen Manage pods, about seventy-three cores with headroom and the suite's foundation, six worker nodes of sixteen cores, and nine to survive the loss of an availability zone. Now we put that on AWS.
[[PH photo | id=V08 | family=photo | text="Same estate, different bill" | photo="Full-bleed: calculator and printed invoice on a desk, top-down, soft light" | kw="calculator invoice desk top down; bill calculator paper" | query="calculator invoice desk top down" | fallback="drawn illustration: a bill with three highlighted lines" | src="Pexels or Unsplash" | motion="Ken Burns 100 to 106%; caption lower left" | beats=0.8;4.0;7.2;10.4;13.6;16.8]]
Same estate, same pods, different bill. And three AWS-specific details can each break the design if nobody checks them. The storage threshold on the database. The instance's own storage limit. And your account's quotas. We take them in that order, then turn to cost.

---

## 2. Workers on AWS

[[CW chapter_wipe | id=V09 | family=drawn | text="Workers on AWS" | hold=0.5 | sfx=whoosh | motion="0.6 s orange-grid wipe"]]
[[T04 architecture | id=V10 | family=drawn | text="Nine workers, three zones" | motion="three availability-zone columns; three general-purpose worker nodes per zone build in; each node gets a 300 GB disk tag; three infrastructure nodes drop in beside them for logging and monitoring" | beats=1.0;4.4;7.8;11.3;14.7;18.1;21.5;24.9;28.4;31.8;35.2]]
On AWS the nine workers become general-purpose instances with sixteen virtual CPUs and sixty-four gigabytes, three per availability zone, from a current generation. Each worker gets at least three hundred gigabytes of disk, as IBM recommends, because the suite builds application images on the workers. Use the general-purpose storage type for those worker disks, and spread the workers with one machine set per zone, so the cluster can replace a failed node in the same zone automatically. Add infrastructure nodes for logging and monitoring if your platform team uses them.
[[KT kinetic | id=V10b | family=drawn | text="300 GB per worker. Every worker." | motion="a disk icon stamps onto each of nine worker tiles in turn" | sfx=tick | beats=0.8;4.3;7.8;11.3;14.8]]
Do not trim those disks to save a few pounds. A worker that runs out of disk during an image build fails the update, and it fails it at the worst moment, in the middle of a maintenance window.
[[T07 comparison | id=V11 | family=slide | pip=Mark | text="Managed or self-managed OpenShift on AWS" | cols="Red Hat OpenShift Service on AWS; Self-managed on EC2" | rows="Control plane / run for you / your instances; Upgrades / scheduled with the service / yours; Your quota / workers and infra / everything" | motion="columns build row by row; Mark PiP lower right" | beats=1.0;4.4;7.9;11.3;14.7;18.1;21.6;25.0;28.4]]
With the managed OpenShift service, the cluster's control plane is run for you, so your sizing covers workers and infrastructure nodes. Self-managed on EC2, you size and pay for the control plane instances too. Either way, the Manage arithmetic is the same. If you use visual inspection, its GPU nodes are a separate pool with their own instance family and their own quota, so size and request them separately from the general workers.
[[T11 pitfall | id=V12 | family=drawn | text="Storage cluster forgotten in the budget" | fix="Fix: if you use OpenShift Data Foundation, add three 16-core nodes" | motion="node budget looks complete; a storage layer slides under it needing three more nodes; card flips to the fix" | beats=0.8;4.5;8.3;12.0]]
One thing often missing from the first budget: if you run OpenShift Data Foundation for storage inside the cluster, IBM's guidance is three nodes of sixteen cores and sixty-four gigabytes for it.
[[PH photo | id=V12p2 | family=photo | text="Quotas before installs" | photo="Full-bleed real photo: traffic barrier gate; no identifiable faces, no logos" | kw="traffic barrier gate" | query="traffic barrier gate" | fallback="drawn illustration: barrier gate" | src="Pexels, Pixabay or Unsplash" | motion="slow Ken Burns 100 to 107%; caption lower left" | beats=0.8;4.0;7.2]]
That is a third more nodes, so decide early whether your storage comes from the cluster or from AWS services.

---

## 3. Database storage thresholds

### Part 2: Storage, instance limits, quotas
[[CW chapter_wipe | id=V13 | family=drawn | text="Database storage thresholds" | hold=0.5 | sfx=whoosh | motion="0.6 s orange-grid wipe"]]
[[T06 matrix | id=V14 | family=slide | text="RDS general-purpose storage: the threshold" | cols="Engine; Below threshold; At or above threshold" | rows="DB2 / under 400 GiB: 3,000 IOPS fixed / 400 GiB+: 12,000 IOPS baseline, more can be provisioned; ORACLE / under 200 GiB: 3,000 IOPS fixed / 200 GiB+: 12,000 IOPS baseline, more can be provisioned; SQL SERVER / no threshold / 3,000 baseline, more can be provisioned" | motion="grid builds; the 'fixed' cells glow red; the threshold sizes pulse" | beats=1.0;4.6;8.3;11.9;15.5;19.2;22.8]]
Here is the opening explained. On Amazon RDS, the general-purpose storage type has a threshold. For DB2, below four hundred gibibytes you get a baseline of three thousand IOPS, and you cannot provision more. At four hundred or above, the baseline jumps to twelve thousand, and you can provision more on top. For ORACLE the threshold is two hundred.
[[PH photo | id=V14p0 | family=photo | text="Storage is the hidden bill" | photo="Full-bleed real photo: hard disk platter macro; no identifiable faces, no logos" | kw="hard disk platter macro" | query="hard disk platter macro" | fallback="drawn illustration: disk platter" | src="Pexels, Pixabay or Unsplash" | motion="slow Ken Burns 100 to 107%; caption lower left"]]
SQL SERVER has no threshold.
[[T08 metric | id=V15 | family=drawn | text="250 GiB → 3,000 IOPS. 400 GiB → 12,000." | motion="two counters side by side: 250 GiB volume shows 3,000 IOPS against a 7,800 demand line in red; 400 GiB volume shows 12,000 IOPS above the demand line in green" | beats=0.8;4.6;8.3;12.1;15.8;19.6 | illustrative=true | sfx=tick]]
Our database held two hundred and fifty gibibytes of data, so somebody allocated three hundred, and it was stuck at three thousand. Month-end needed nearly eight thousand. Allocating four hundred, a hundred more than the data needed, quadrupled the baseline.
[[PH photo | id=V15p0 | family=photo | text="Operations per second, not gigabytes" | photo="Full-bleed real photo: speedometer needle dashboard close no logo; no identifiable faces, no logos" | kw="speedometer needle dashboard close no logo" | query="speedometer needle dashboard close no logo" | fallback="drawn illustration: speed gauge (engine plate, same caption)" | src="Pexels, Pixabay or Unsplash" | motion="slow Ken Burns 100 to 107%; caption lower left" | beats=0.8;4.2;7.6;11.0;14.4]]
The extra storage cost a small fraction of one bad month-end. Nobody had made a mistake with gigabytes. The mistake was asking only about gigabytes, and nobody on the project had read the storage table for that engine.
[[KT kinetic | id=V16 | family=drawn | text="Size storage for IOPS, not gigabytes." | motion="a gigabyte ruler swaps for an IOPS gauge; words punch in" | sfx=tick | beats=0.8;6.0]]
So size database storage for operations per second, measured at month-end on today's system, not for gigabytes.
[[T15 challenger | id=V16b | family=drawn | who=[CHALLENGER] | text="Why not provisioned IOPS from day one?" | motion="question card slides in from the left; words appear with the voice; music dips" | beats=0.8;4.4]]
**[CHALLENGER]:** Why not just buy provisioned IOPS storage from day one and stop worrying?
[[T07 comparison | id=V16c | family=slide | text="Threshold first, provisioned only if needed" | cols="General-purpose at the threshold; Provisioned IOPS" | rows="12,000 IOPS baseline included / pay for every IOPS; Fits most Maximo databases / for measured demand above the baseline; Throughput 500 MiB/s baseline / provisioned separately" | motion="two columns build row by row; the left column glows as the default; the right column unlocks only when a demand line crosses 12,000" | beats=0.8;4.3;7.8;11.3;14.7;18.2;21.7;25.2]]
**MARK:** Because for most Maximo databases, crossing the threshold on general-purpose storage already gives four times the baseline at a modest price. Pay for provisioned performance only when measured demand goes beyond what the threshold delivers. And check throughput as well as operations: the baseline also rises from about a hundred and twenty-five to five hundred mebibytes per second, which matters for backups and big reports.
[[PH photo | id=V17 | family=photo | text="Measure today's peak first" | photo="Full-bleed: close-up of a pressure gauge on industrial pipework" | kw="pressure gauge pipework close; industrial gauge dial" | query="pressure gauge industrial pipework close" | fallback="drawn illustration: a dial gauge with a red peak marker" | src="Pexels or Unsplash" | motion="Ken Burns 100 to 106%; caption lower left" | beats=0.8;4.3;7.9;11.4;14.9;18.5;22.0]]
Get that number from today's database: read and write operations per second at fifteen-minute intervals across the same four weeks, peak not average. Add the same headroom you used for compute, and choose the volume size and storage type that clear it. For very high demand, the provisioned-IOPS storage type goes much further, at a higher price.

---

## 4. Instance limits

[[CW chapter_wipe | id=V18 | family=drawn | text="Instance limits" | hold=0.5 | sfx=whoosh | motion="0.6 s orange-grid wipe"]]
[[T11 pitfall | id=V19 | family=drawn | text="Fast volume, slow instance" | fix="Fix: check the instance's own storage bandwidth" | motion="a 12,000 IOPS volume attaches to a small instance; the pipe between them narrows; delivered IOPS drop to the instance limit; card flips to the fix" | beats=0.8;4.4;8.1;11.7;15.3;18.9;22.6;26.2;29.8;33.5;37.1;40.7;44.3;48.0;51.6]]
The second detail is the instance. Every instance class has its own limit on storage bandwidth and operations per second. Attach a fast volume to a small instance and you get the instance's number. It is the same trap as the Azure virtual machine cap, with different names. In a synthetic example, a twelve thousand IOPS volume sat behind an instance class rated well below that, and the month-end test showed the instance's ceiling as a perfectly flat line. One size up in the same family removed it, for less than a day's consultancy. And start from the current generation that the service lists for your engine. RDS for DB2 offers seventh-generation classes beside the older sixth, so compare price per core before copying a class from an old sizing document.
[[T13 checklist | id=V20 | family=slide | text="Database instance checklist" | items="Storage IOPS above month-end peak plus headroom; Instance storage bandwidth above the volume's; Memory for the buffer pool; Standby in a second zone sized the same; Current-generation class" | motion="items tick one by one; the bandwidth item flashes amber then green" | sfx=tick | beats=0.8;4.3;7.9;11.4;15.0;18.6;22.1;25.6;29.2]]
So the database instance needs four checks: storage operations above the month-end peak with headroom, instance storage bandwidth at least as high as the volume's, enough memory for the database's buffer pools, and a standby in a second zone sized exactly the same, because after a failover, the standby is production. Memory deserves its own line: the database's buffer pools should hold the hot working set, so month-end reads come from memory, not from disk.
[[KT kinetic | id=V21 | family=drawn | text="The standby is production, eventually." | motion="primary and standby swap places; the smaller standby strains under the load" | sfx=tick | beats=0.8;5.2]]
A standby sized smaller to save money turns a zone failure into a slow-motion outage.

---

## 5. Quotas

[[CW chapter_wipe | id=V22 | family=drawn | text="Quotas" | hold=0.5 | sfx=whoosh | motion="0.6 s orange-grid wipe"]]
[[T12 code | id=V23 | family=slide | text="Count the virtual CPUs before AWS does" | lang=text | motion="lines type in and sum: workers 9 × 16 = 144; infrastructure 3 × 8 = 24; rehearsal environment 144; total 312 vCPU; a default quota bar sits far below it in red" | beats=1.0;4.3;7.7;11.0;14.4 | label="Synthetic example: planning values"]]
The third detail is your account's quotas. Count virtual CPUs the way AWS does. Nine workers at sixteen is one hundred and forty-four. Three infrastructure nodes add twenty-four. A full-size rehearsal environment next to production doubles the workers.
[[PH photo | id=V23p1 | family=photo | text="Throughput, not capacity" | photo="Full-bleed real photo: water pipe flow industrial; no identifiable faces, no logos" | kw="water pipe flow industrial" | query="water pipe flow industrial" | fallback="drawn illustration: pipe flow" | src="Pexels, Pixabay or Unsplash" | motion="slow Ken Burns 100 to 107%; caption lower left" | beats=0.8;4.0;7.2]]
You are past three hundred virtual CPUs before the database, and default quotas in a new account are far lower.
[[KT kinetic | id=V23b | family=drawn | text="312 vCPU before the database." | motion="the total counter rolls to 312 and stamps onto a quota request form" | sfx=tick | beats=0.8;4.4;8.0]]
Write that number on the quota request before anyone opens a ticket, with the region and the date you need it by.
[[T15 challenger | id=V24 | family=drawn | who=[CHALLENGER] | text="Can't we raise quotas when we hit them?" | motion="question card slides in from the right; words appear with the voice; music dips"]]
**[CHALLENGER]:** Can't we just raise the quotas when we hit them?
[[PH photo | id=V25 | family=photo | text="Approvals take days, installs take hours" | photo="Full-bleed: barrier gate at a car park exit, raised halfway, dusk" | kw="car park barrier gate dusk; parking barrier arm" | query="car park barrier gate dusk" | fallback="drawn illustration: a barrier arm across a road" | src="Pexels or Unsplash" | motion="Ken Burns 100 to 106%; caption lower left" | beats=0.8;4.1;7.5;10.8;14.2;17.5;20.9;24.2;27.6]]
**MARK:** You can, but approvals can take days, and an installation that stops at seventy per cent leaves half-built resources to clean up. Request compute, storage, address and load balancer quotas a week before the install, for every region and every environment, and keep the approvals with the plan. The service quotas console shows the current values per region, so check them for the disaster recovery region too, not only the primary.

---

## 6. The cost dial

### Part 3: Cost, backups, proof and close
[[CW chapter_wipe | id=V26 | family=drawn | text="The cost dial" | hold=0.5 | sfx=whoosh | motion="0.6 s orange-grid wipe"]]
[[T09 chart | id=V27 | family=drawn | text="Three needles on one dial (synthetic shares)" | motion="dial with three needles: compute pricing (on demand to committed), database licence model (own licence to hourly), storage (gigabytes vs IOPS); a stacked bar beneath shows workers 38%, database 30%, storage 14%, network 6%, other 12%" | beats=1.0;4.4;7.8;11.2;14.6;18.0;21.4;24.8 | illustrative=true | sfx=tick]]
Three settings move the bill more than anything else. How you buy compute: on demand, or committed for one to three years through savings plans or reservations, which suits workers that run every hour. How you license the database: your own licences, or hourly licences through the service. And how much you pay for storage performance, which we just saw can be cheap insurance.
[[T06 matrix | id=V28 | family=slide | text="What to commit, what to keep flexible" | cols="Commit for years; Keep on demand" | rows="Production workers / rehearsal environment; Production database and standby / load-test capacity; Steady non-production / temporary migration tools" | motion="two columns fill; committed items lock with a small padlock" | beats=1.0;4.7;8.4;12.1;15.8;19.5;23.2]]
Commit what runs every hour for years: production workers, the production database and its standby, and steady non-production. Keep on demand what you will delete: the rehearsal environment, load-test capacity and migration tooling. Commit in stages: buy for the production baseline after the load test, not before, and add more once the first two month-ends have confirmed the real usage.
[[KT kinetic | id=V29 | family=drawn | text="Multi-AZ means two databases on the bill." | motion="one database icon duplicates into a second zone; a '× 2' stamp" | sfx=tick | beats=0.8;4.5;8.2;11.9;15.6;19.2;22.9;26.6;30.3;34.0]]
And remember that a Multi-AZ database is two instances on the bill, every hour. That is the price of recovering in a minute instead of hours, and it belongs in the business case in plain sight. Network is the quiet line on the bill. Traffic between availability zones is charged, and a zone-spread cluster with a cross-zone database standby moves data between zones all day. It is usually small next to compute, but measure it in the first month rather than discovering it in the first invoice.

---

## 7. Backups and growth

[[CW chapter_wipe | id=V30 | family=drawn | text="Backups and growth" | hold=0.5 | sfx=whoosh | motion="0.6 s orange-grid wipe"]]
[[T09 chart | id=V31 | family=drawn | text="Storage that grows by itself (synthetic)" | motion="stacked area over five years: database, backups and snapshots, archive logs, attachments in S3; attachments overtake the database in year 2; a lifecycle rule bends the backup curve down" | beats=1.0;4.2;7.5;10.7;14.0;17.2 | illustrative=true | sfx=tick]]
Storage keeps growing after go-live, and not only in the database. Snapshots, archive logs and attachments grow every day. In many estates attachments overtake the database within two years. A field workforce that photographs every completed job can add more data in a year than the work order tables hold after a decade.
[[PH photo | id=V31p1 | family=photo | text="Evidence, not hope" | photo="Full-bleed real photo: engineer checking gauge clipboard back view; no identifiable faces, no logos" | kw="engineer checking gauge clipboard back view" | query="engineer checking gauge clipboard back view" | fallback="drawn illustration: clipboard and gauge (engine plate, same caption)" | src="Pexels, Pixabay or Unsplash" | motion="slow Ken Burns 100 to 107%; caption lower left" | beats=0.8;4.7;8.6;12.5;16.4]]
Lifecycle rules that move older backups and documents to cheaper tiers keep that curve under control. Agree with the business which documents must stay instantly available, because a drawing needed during a breakdown cannot wait hours to come back from an archive tier.
[[T04 architecture | id=V31b | family=drawn | text="Where backups go, and for how long" | motion="database snapshots flow to a backup store; archive logs stream alongside; a lifecycle arrow moves 30-day-old copies to an archive tier; a copy arrow crosses to a second region; retention labels pop" | beats=1.0;4.3;7.7;11.0;14.4;17.7;21.1;24.4]]
Design the backup flow once, with retention agreed by the business and the auditors. Automated snapshots and archive logs for point-in-time recovery, older copies moved to an archive tier, and copies in a second region if the recovery target demands it. Every arrow in that picture is storage you pay for each month, so the retention you choose is also a budget decision.
[[T13 checklist | id=V32 | family=slide | text="Add to the ceiling register" | items="Database storage threshold and IOPS ceiling; Instance storage bandwidth; Account quotas per region; Attachment growth per year; Database edition limits" | motion="items tick; each gets a 'year reached' chip" | sfx=tick | beats=0.8;4.0;7.2;10.4;13.6;16.8]]
Add the AWS ceilings to the register from the previous video: the storage threshold and IOPS ceiling, instance bandwidth, account quotas per region, attachment growth, and the core and memory limits of your database edition, each with the year you expect to reach it.

---

## 8. Prove it

[[CW chapter_wipe | id=V33 | family=drawn | text="Prove it" | hold=0.5 | sfx=whoosh | motion="0.6 s orange-grid wipe"]]
[[BR broll | id=V34 | family=photo | text="Load test the storage, not just the screens" | broll="Empty race track at dawn, slow aerial, no people" | kw="race track aerial dawn; empty circuit drone" | query="empty race track aerial dawn" | fallback="drawn illustration: a track with a stopwatch overlay" | src="Pexels video" | motion="slow aerial; caption lower left" | beats=0.8;4.7;8.5;12.4]]
Run the load test on AWS with a production-sized database, and watch storage as closely as screens: operations per second, queue depth and latency on the database volume, at month-end load plus headroom.
[[T12 code_diff | id=V35 | family=slide | text="Plan vs measured, storage edition" | lang=text | motion="two columns: planned IOPS 9,750 vs measured 8,600; volume 400 GiB vs keep; instance bandwidth headroom 20% vs measured 31%" | beats=1.0;4.5;8.0;11.4;14.9;18.4;21.9;25.3;28.8 | label="Synthetic example: planning values"]]
In our synthetic test, month-end plus headroom needed about eight thousand six hundred IOPS against a plan of nearly ten thousand, comfortably inside the twelve thousand baseline. The plan held, and the evidence now sits next to it. Keep the test scripts, and the results, with the date and the catalog version. You will run them again before every major update, and each time they tell you whether the ceiling register is still right.

---

## 9. Close

[[CW chapter_wipe | id=V36 | family=drawn | text="Close" | hold=0.5 | sfx=whoosh | motion="0.6 s orange-grid wipe"]]
[[KT kinetic | id=V37 | family=drawn | text="IOPS. Instances. Quotas. Commitments." | motion="four words punch in on four beats" | sfx=tick | beats=0.8;3.6;6.4]]
Four takeaways. Size database storage for IOPS, and know your engine's threshold. Check every instance's own storage limit.
[[T03 pip | id=V38 | family=drawn | pip=Mark | main="recap list builds; the full metro line lights end to end: the series is complete; a new line labelled 'Integration' appears below with its first station pulsing" | text="Next: the Maximo Application Suite 9 Integration series" | motion="Mark PiP lower right; recap builds; the full route lights; new series line appears" | beats=1.0;4.4;7.7;11.1;14.5;17.8;21.2;24.5;27.9;31.3;34.6;38.0]]
**MARK:** Raise quotas a week early. And commit only what runs every hour for years. That completes the route, from discovery to a sized cluster. Discovery, the database conversion, the reports, the upgrade, the platform, the database choice and the sizing: each step built on the one before. Next, our integration series: what breaks between Maximo 7.6.1 and the suite, from authentication to queues, and how to find it before your partners do.
[[EC end_card | id=V39 | family=drawn | text="Flavio Negri, Director and Chief Architect, SCAITECHS LTD" | next="Next: Maximo Integration after the Move to Maximo Application Suite 9: the Series Guide" | pointers="Playlist: Moving to Maximo Application Suite 9.2; sizing workbook on scaitechs.com" | disclaimer="General information only, not professional advice. All figures are synthetic planning values. Validate with AWS and IBM documentation and your own load tests. SCAITECHS LTD accepts no responsibility for errors in calculations, information or advice." | ai_notice="Mark is an AI-generated presenter. The voice is synthetic." | motion="end card elements slide in staggered; next tile pulses" | beats=1.5;3.0]]
**MARK:** Thanks for watching. Every figure was a synthetic planning value and I am AI-generated, so validate with AWS and IBM documentation and your own tests.

---

## Data payloads (YAML, keyed by scene id)

```yaml
data:
  V04:
    milestones: ["Method", "Workers", "Storage thresholds", "Instance limits", "Quotas", "Cost dial", "Backups and growth", "Prove it"]
  V06:
    illustrative: true
    grid: "30 days x 24 hours, concurrent sessions"
    peak: {day: 29, hour: "10:00", users: 520}
  V07:
    waterfall: [["Peak concurrent users", 520], ["Manage pods", 19], ["Cores incl. headroom and foundation", 73], ["Worker nodes (16 vCPU)", 6], ["Zone-loss safe", 9]]
  V14:
    columns: ["Engine", "Below threshold", "At or above threshold"]
    rows:
      - ["DB2", "20-399 GiB: 3,000 IOPS / 125 MiB/s, not provisionable", "400+ GiB: 12,000 IOPS / 500 MiB/s baseline; 12,000-64,000 provisionable"]
      - ["ORACLE", "20-199 GiB: 3,000 IOPS / 125 MiB/s, not provisionable", "200+ GiB: 12,000 IOPS / 500 MiB/s baseline; 12,000-64,000 provisionable"]
      - ["SQL SERVER", "no threshold", "3,000 IOPS / 125 MiB/s baseline; more provisionable"]
    source: "AWS documentation, Amazon RDS DB instance storage (gp3)"
  V15:
    counters:
      - {label: "300 GiB volume (250 GiB data): IOPS", value: 3000}
      - {label: "Month-end demand: IOPS", value: 7800}
      - {label: "400 GiB volume: baseline IOPS", value: 12000}
  V23:
    code: |
      Workers          9 x 16 vCPU = 144
      Infrastructure   3 x  8 vCPU =  24
      Rehearsal env    9 x 16 vCPU = 144
      Total before databases        = 312 vCPU
  V27:
    illustrative: true
    shares: {"Workers": 38, "Database (incl. standby)": 30, "Storage": 14, "Network": 6, "Other": 12}
  V35:
    left: |
      Planned IOPS (7,800 x 1.25)  9,750
      Volume                       400 GiB gp3
      Instance bandwidth headroom  20%
    right: |
      Measured IOPS at load        8,600
      Volume                       keep 400 GiB (12,000 baseline)
      Instance bandwidth headroom  31%
```
