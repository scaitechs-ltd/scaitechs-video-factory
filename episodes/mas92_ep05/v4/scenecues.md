---
title: MAS92 Database on Azure, scene cues v4 (rewrite 22 Dec 2026)
clearance: public
families: "addendum 22 Dec: every scene tagged family=drawn|photo|slide; photo scenes carry query and fallback"
engine: renderer/v3 (cues_v3_plan.py -> director.py -> gate_v3.py)
series_position: "after Where Should Maximo Application Suite 9.2 Run?"
next_title: "Choosing the Maximo Database on AWS"
---

# Choosing the Maximo Database on Azure

**Series:** Moving to Maximo Application Suite 9.2. **Presenter:** Mark (AI-generated presenter, labelled on screen). **Challenger:** placeholder voice "Challenger" (no name, no face).
**Format:** long, 16:9 1920x1080, target 13:30 including the 20 s end card.
**Own look:** opening = two near-identical database tiles, "Azure SQL Database" and "Azure SQL Managed Instance"; a red UNSUPPORTED stamp lands on the first. Hero diagram = an elimination tree that prunes itself branch by branch. Signature device = a zone-failure outage timeline (02:10 to 05:40). Motif: three availability-zone columns. Azure outline colour only, no logos. No episode numbers on screen.
**Palette:** Azure outline #0078D4, DB2 Maximo blue #1F5FBF, ORACLE #C62828, SQL SERVER slate #8A99AD, red #C62828 for unsupported, amber #E0A100, green #2E7D32, navy #0B1726, off-white #F5F7FA. Fonts Inter / JetBrains Mono.
**Asset policy:** Pexels, Pixabay or Unsplash only; no logos, no recognisable people. Organisations synthetic, tagged "Synthetic example".

---

## 0. Hook

### Part 1: Hook, rules and the shortlist
[[T01 hook_burst | id=Z01 | family=photo | text="Two Azure SQLs. One breaks support." | broll="Two identical server racks side by side, symmetrical, cool light" | kw="two server racks symmetrical; twin racks data centre" | src="Pexels video" | motion="two tiles slide in: 'Azure SQL Database' and 'Azure SQL Managed Instance'; a red UNSUPPORTED stamp slams onto the first; the second gets a green tick" | beats=0.5;3.3;6.0;8.8 | sfx=whoosh | query="two server racks symmetrical" | fallback="drawn illustration: Two Azure SQLs. One breaks support. (engine plate, same caption)"]]
**MARK:** There are two Azure SQL services with almost the same name. One of them is a supported home for Maximo. The other is not.
[[T02 presenter | id=Z02 | family=drawn | slot=[MARK ON SCREEN] | lower_third="Mark, AI-generated presenter, SCAITECHS Academy" | text="The database decides your recovery time" | motion="name card slides in; AI label top right; three zone columns behind" | beats=0.5;4.5;8.4;12.4]]
I'm Mark, an AI-generated presenter. In this video we choose the database for Maximo Manage on Azure, and we look at why the database, not the cluster, usually decides how fast you recover.
[[TS title_slide | id=Z03 | family=slide | text="Choosing the Maximo Database on Azure" | series="Moving to Maximo Application Suite 9.2" | subtitle="What is supported, what fails, what to ask" | motion="title slides in; three zone columns light behind it" | beats=0.6;1.6]]
What is supported, where each option fails, and what to ask in writing.
[[T14 timeline | id=Z04 | family=slide | text="What you will get" | steps="Two rules; Microsoft's list, read precisely; DB2 in the cluster; DB2 on virtual machines; SQL SERVER on Managed Instance; ORACLE on Azure; Kafka and MongoDB; The matrix and the questions" | motion="roadmap line draws; eight milestones pop as named" | beats=0.8;2.4;4.0;5.6;7.2;8.8;10.4;12.0]]
Two rules first, then Microsoft's list read precisely, then four real options and the trap in each, the suite's other data stores, and a scored matrix with the questions to send IBM.

---

## 1. Two rules

[[CW chapter_wipe | id=Z05 | family=drawn | text="Two rules" | hold=0.5 | sfx=whoosh | motion="0.6 s zone-column wipe"]]
[[PH photo | id=Z06h0 | family=photo | text="Cloud regions, real buildings" | photo="Full-bleed real photo: data centre exterior aerial; no identifiable faces, no logos" | kw="data centre exterior aerial" | query="data centre exterior aerial" | fallback="drawn illustration: data centre building" | src="Pexels, Pixabay or Unsplash" | motion="slow Ken Burns 100 to 107%; caption lower left" | beats=0.8;4.4]]
Rule one: Maximo Manage supports three database families: DB2, ORACLE and SQL SERVER.
[[T07 comparison | id=Z06 | family=slide | pip=Mark | text="Two rules before any option" | cols="Rule; What it means" | rows="Three families / DB2, ORACLE, SQL SERVER; Engine kept in the upgrade / a change of engine is its own project; Managed service / IBM's position in writing" | motion="rows build; the 'engine kept' row gets a padlock; Mark PiP lower right" | beats=1.0;4.4;7.8;11.2;14.6;18.0]]
Rule two: the upgrade keeps your engine. If you run SQL SERVER today, the simplest Azure answer is SQL SERVER in a new home. A move to DB2 is a project of its own.
[[KT kinetic | id=Z07 | family=drawn | text="Same engine, new home: lowest risk." | motion="a SQL SERVER cylinder slides from an on-premises box into an Azure outline unchanged" | sfx=tick | beats=0.8;4.8]]
Same engine, new home, is almost always the lowest-risk path for the upgrade itself.
[[PH photo | id=Z08 | family=photo | text="Microsoft shop ≠ any Azure database" | photo="Full-bleed: row of identical-looking keys on a table, one slightly different, shallow focus" | kw="keys on table close up; similar keys row" | src="Pexels or Unsplash" | motion="Ken Burns 100 to 106%; caption lower left" | beats=0.8;4.2;7.5;10.9;14.2;17.6;20.9;24.3;27.6 | query="keys on table close up" | fallback="drawn illustration: Microsoft shop ≠ any Azure database (engine plate, same caption)"]]
And a third rule, learned the hard way: being a Microsoft shop does not mean any Azure database will do. The names are close; the support statements are not. Supported means something specific: IBM will take a support case for Maximo Manage running on that database, at your release, without first asking you to reproduce the problem somewhere else. That is the test every option in this video has to pass.

---

## 2. Microsoft's list, read precisely

[[CW chapter_wipe | id=Z09 | family=drawn | text="Microsoft's list, read precisely" | hold=0.5 | sfx=whoosh | motion="0.6 s zone-column wipe"]]
[[T15 challenger | id=Z10 | family=drawn | who=[CHALLENGER] | text="We're a Microsoft shop. Isn't it obviously Azure SQL?" | motion="question card slides in from the right; words appear with the voice; music dips" | beats=0.8;4.0]]
**[CHALLENGER]:** We are a Microsoft shop. Isn't the answer obviously Azure SQL Database?
[[T06 matrix | id=Z11 | family=slide | text="Microsoft Learn, August 2026" | cols="Status; Service" | rows="Tested and supported / Azure SQL Managed Instance; Tested and supported / IBM DB2 Warehouse on Cloud Pak for Data 5; Not supported / Azure SQL Database; Not supported / Azure Cosmos DB; Reported to work, not tested / ORACLE Exadata over an interconnect" | motion="badge wall builds row by row: two green, two red, one amber" | beats=1.0;4.3;7.6;10.9;14.2;17.5;20.8]]
**MARK:** No. Microsoft's reference architecture for the suite, updated in August 2026, is precise. Tested and supported: Azure SQL Managed Instance, and IBM DB2 Warehouse on Cloud Pak for Data 5. Not supported: Azure SQL Database and Cosmos DB. And ORACLE Exadata, reached over an interconnect, is described as reportedly successful but not officially tested.
[[T11 pitfall | id=Z12 | family=drawn | text="'Microsoft supports DB2' is not what it says" | fix="Fix: quote the exact product, and confirm Manage support with IBM" | motion="a slide reading 'DB2: supported' gets a red underline; zooms to the exact phrase 'DB2 Warehouse on Cloud Pak for Data 5'; card flips to the fix" | beats=0.8;4.5;8.2;11.9;15.6;19.3;23.0;26.7;30.4]]
Quote it exactly. The page does not say "DB2 is supported". It names one product, DB2 Warehouse on Cloud Pak for Data 5. And it notes that some suite applications cannot share a database, so confirm with IBM which applies to Maximo Manage at your release, and get it in writing. Microsoft's own example is a single DB2 Warehouse that cannot serve Health together with Manage and Monitor, so the database count can grow as you add applications.
[[T04 architecture | id=Z13 | family=drawn | text="The elimination tree" | motion="tree from 'Maximo Manage database on Azure': branch 'Azure SQL Database' and 'Cosmos DB' prune off in red; remaining branches: 'DB2 in the cluster', 'DB2 on VMs', 'SQL SERVER on Managed Instance', 'ORACLE'; each gets a small trap icon" | beats=1.0;4.6;8.3;11.9;15.5;19.1;22.8;26.4]]
So the tree prunes quickly, and it prunes the option most teams would have picked first, which is exactly why this check belongs at the start of the design, not in a support case after go-live. What is left is four real options: DB2 inside the cluster, DB2 on Azure virtual machines, SQL SERVER on Managed Instance, and ORACLE. Each has one trap worth knowing before you choose.

---

## 3. DB2 in the cluster

### Part 2: The four options
[[CW chapter_wipe | id=Z14 | family=drawn | text="DB2 in the cluster" | hold=0.5 | sfx=whoosh | motion="0.6 s zone-column wipe"]]
[[BR broll | id=Z15 | family=photo | text="Option one: DB2 inside OpenShift" | broll="Slow orbit around shipping containers stacked in a yard, overcast light" | kw="stacked shipping containers orbit; container yard slow" | src="Pexels video" | motion="slow orbit; caption lower left" | beats=0.8;4.3;7.7;11.2 | query="stacked shipping containers orbit" | fallback="drawn illustration: Option one: DB2 inside OpenShift (engine plate, same caption)"]]
Option one runs DB2 inside OpenShift, managed by IBM's operator. It is the most integrated choice: the suite installs it, the operator manages it, and it lives next to Manage.
[[PH photo | id=Z15b | family=photo | text="Backups leave the cluster" | photo="Full-bleed: external hard drives in a fireproof safe, shallow focus" | kw="backup drives safe; external drives storage box" | src="Pexels or Unsplash" | motion="Ken Burns 100 to 106%; caption lower left" | beats=0.8;4.4;8.0;11.6;15.2;18.8;22.4 | query="backup drives safe" | fallback="drawn illustration: Backups leave the cluster (engine plate, same caption)"]]
Inside the cluster, backups and archive logs still have to leave it. Send them to zone-redundant object storage, in another region if your recovery target demands it, and test a full restore into an empty cluster at least once before go-live. A database that can only be restored into the cluster that just failed is not backed up.
[[T09 chart | id=Z16 | family=drawn | text="Zone failure, synthetic timeline" | motion="timeline from 02:00 to 06:00: at 02:10 zone 1 goes dark; DB2 pod stays 'Terminating' on the unreachable node; 03:40 node fenced; pod rescheduled but its disk is zonal and cannot attach in zone 2; 05:40 restored from standby; red bar spans the outage" | beats=1.0;4.6;8.2;11.7;15.3;18.9;22.5;26.1;29.6;33.2;36.8 | illustrative=true | sfx=tick]]
The trap is the zone. In a synthetic example, zone one fails at ten past two. The database pod sits on an unreachable node, and OpenShift will not start a second copy until that node is confirmed dead, because two databases writing to one disk would be worse. When the pod is finally rescheduled, its disk lives in zone one and cannot attach in zone two. Service returns at twenty to six. Three and a half hours of outage, with no data lost, caused entirely by a design that assumed the pod would move.
[[T04 architecture | id=Z17 | family=drawn | text="HADR across zones" | motion="three zone columns; primary DB2 in zone 1, standby in zone 2, each with its own disk; a replication arrow; on zone 1 failure the standby takes over in seconds; Manage reconnects" | beats=1.0;4.5;8.0;11.6;15.1;18.6;22.1;25.7;29.2;32.7;36.2;39.8;43.3;46.8]]
The fix is designed in, not bolted on. Run a DB2 HADR primary and standby in different zones, each with its own storage, and fail over to the standby instead of waiting for a pod to move. The standby can also take read-only reporting, so month-end reports stop competing with planners. Use single-writer storage for the database volumes themselves, and keep shared storage for what genuinely needs many writers. For storage, Microsoft's guidance points to Azure Files Premium over NFS for DB2 Warehouse, with zone-redundant storage and a private endpoint, or OpenShift Data Foundation when DB2 Warehouse comes through Cloud Pak for Data.
[[PH photo | id=Z17p1 | family=photo | text="Zones fail one at a time" | photo="Full-bleed real photo: three buildings campus aerial; no identifiable faces, no logos" | kw="three buildings campus aerial" | query="three buildings campus aerial" | fallback="drawn illustration: three blocks on a campus" | src="Pexels, Pixabay or Unsplash" | motion="slow Ken Burns 100 to 107%; caption lower left" | beats=0.8;5.6]]
And never use Blob storage through the CSI driver, because it does not support hard links.
[[KT kinetic | id=Z18 | family=drawn | text="The pod won't move itself." | motion="pod icon stuck on a dark node; padlock; words punch in" | sfx=tick | beats=0.8;5.6]]
Remember the one-line version: in a zone failure, the database pod does not simply move itself.

---

## 4. DB2 on virtual machines

[[CW chapter_wipe | id=Z19 | family=drawn | text="DB2 on virtual machines" | hold=0.5 | sfx=whoosh | motion="0.6 s zone-column wipe"]]
[[T08 metric | id=Z20 | family=drawn | text="Disk says 7,500. VM says 3,200." | motion="two counters: premium disk rated 7,500 IOPS; VM uncached limit 3,200 IOPS; a ceiling line drops on the disk counter; the effective value flashes 3,200" | beats=0.8;4.2;7.7;11.1;14.5;18.0;21.4;24.8;28.3;31.7;35.1;38.6;42.0 | illustrative=true | sfx=tick]]
Option two runs DB2 on Azure virtual machines, outside the cluster, which is familiar to most DBAs. The trap is the virtual machine's own limit. Every Azure VM size has a cap on disk throughput and operations per second, published in its specification. Attach a fast premium disk to a VM whose cap is lower, and you get the VM's number, not the disk's. Size the VM for the storage you bought, not only for its cores. Choose memory-optimised sizes with high disk throughput for the database, keep data and logs on separate disks, and check whether your chosen disk type is zonal, because that decides where a standby can live.
[[T13 checklist | id=Z21 | family=slide | text="DB2 on VMs: what you now own" | items="HADR pair across two zones; Patching and fix packs; Backups to zone-redundant storage; Monitoring and alerting; Licences for DB2" | motion="items tick; each gets an owner chip 'DBA team'" | sfx=tick | beats=0.8;4.6;8.4;12.2;16.0;19.8;23.6]]
You also own everything a managed service would hide: the HADR pair across zones, patching, backups to zone-redundant storage, monitoring, and the DB2 licences. In return you get full control, and a recovery design your DBAs already understand. For an estate that has just converted from ORACLE to DB2, that familiarity is worth a lot: one new thing at a time.

---

## 5. SQL SERVER on Managed Instance

[[CW chapter_wipe | id=Z22 | family=drawn | text="SQL SERVER on Managed Instance" | hold=0.5 | sfx=whoosh | motion="0.6 s zone-column wipe"]]
[[T05 migration_path | id=Z23 | family=drawn | text="Same engine, new home" | steps="SQL SERVER on premises; Backup and restore or migration service; Azure SQL Managed Instance; Maximo Application Suite 9.2" | motion="cylinder travels lane by lane; at each stage a green tick; the final stage connects to the suite" | beats=1.0;4.4;7.7;11.1;14.4;17.8;21.1;24.5;27.8;31.2]]
Option three is for SQL SERVER estates: Azure SQL Managed Instance, which Microsoft lists as tested and supported. It is the classic same engine, new home path, with familiar tools for the move itself. Microsoft offers log-based migration methods for Managed Instance that keep the source and target in step until a short final switch, so the cutover window can be minutes of replay rather than hours of copying.
[[PH photo | id=Z23p2 | family=photo | text="Storage decides speed" | photo="Full-bleed real photo: hard drives array close; no identifiable faces, no logos" | kw="hard drives array close" | query="hard drives array close" | fallback="drawn illustration: drive array" | src="Pexels, Pixabay or Unsplash" | motion="slow Ken Burns 100 to 107%; caption lower left"]]
Rehearse it with Maximo stopped, exactly as on the real night.
[[KT kinetic | id=Z23b | family=drawn | text="Pick the tier for the recovery you need." | motion="two tier cards: General Purpose (remote storage) and Business Critical (local storage, readable replica); the second gets a 'reports here' tag" | sfx=tick | beats=0.8;4.5;8.2;11.8;15.5;19.2]]
Pick the service tier for the recovery and performance you need. The General Purpose tier uses remote storage. The Business Critical tier keeps data on local storage with replicas, and includes a readable secondary, which is a natural home for Maximo's heavy reports, the same way a DB2 standby is.
[[T11 pitfall | id=Z24 | family=drawn | text="Update policy: a one-way switch" | fix="Fix: decide the update policy before go-live, with your exit plan" | motion="a policy switch flips from 'SQL Server 2022' to 'Always up to date'; a 'no way back' padlock clicks; a backup arrow to on-premises SQL SERVER crosses out; card flips to the fix" | beats=0.8;4.5;8.1;11.8;15.5;19.1;22.8]]
The trap is the update policy. A Managed Instance can track a fixed SQL SERVER version, or always run the newest engine. Moving to always up to date is a one-way switch, and afterwards you cannot restore those databases to an on-premises SQL SERVER. That quietly removes an exit route, so decide it with your exit plan in mind.
[[PH photo | id=Z25 | family=photo | text="Managed does not mean unmonitored" | photo="Full-bleed: car dashboard gauges at night, glowing, no brand visible" | kw="car dashboard gauges night; instrument panel glow" | src="Pexels or Unsplash" | motion="Ken Burns 100 to 106%; caption lower left" | beats=0.8;4.1;7.4;10.7;14.0 | query="car dashboard gauges night" | fallback="drawn illustration: Managed does not mean unmonitored (engine plate, same caption)"]]
Managed also does not mean unmonitored. Maximo's heaviest queries, its locks at month-end and its index needs are still yours to watch, and the service tier you pick caps the storage performance just as a VM does.

---

## 6. ORACLE on Azure

[[CW chapter_wipe | id=Z26 | family=drawn | text="ORACLE on Azure" | hold=0.5 | sfx=whoosh | motion="0.6 s zone-column wipe"]]
[[T07 comparison | id=Z27 | family=slide | text="ORACLE options, with their status" | cols="Option; Status" | rows="ORACLE on Azure VMs / you run it; confirm with IBM; ORACLE Exadata over an interconnect / reported to work, not tested; ORACLE service inside Azure regions / confirm with IBM and Oracle" | motion="rows build; status cells amber; a 'get it in writing' stamp at the bottom" | beats=1.0;4.4;7.9;11.3;14.7;18.2;21.6]]
Option four is for ORACLE estates. You can run ORACLE yourself on Azure virtual machines, or reach ORACLE Exadata over an interconnect, which Microsoft describes as reported to work but not tested. Whichever you consider, the support position for Maximo Manage at your release comes from IBM, in writing, and the licensing position comes from your ORACLE agreement, also in writing.
[[KT kinetic | id=Z28 | family=drawn | text="Latency is part of the design." | motion="two regions with a link; a latency counter ticks; a query timeline stretches" | sfx=tick | beats=0.8;4.1;7.5;10.8]]
And measure latency between the cluster and the database before you commit. Maximo is a chatty application, and a few milliseconds per query add up to seconds per screen.
[[PH photo | id=Z28b | family=photo | text="Measure before you commit" | photo="Full-bleed: stopwatch on a desk beside a laptop, shallow focus" | kw="stopwatch desk laptop; timer close up desk" | src="Pexels or Unsplash" | motion="Ken Burns 100 to 106%; caption lower left" | beats=0.8;4.1;7.4;10.6;13.9;17.2 | query="stopwatch desk laptop" | fallback="drawn illustration: Measure before you commit (engine plate, same caption)"]]
A simple test settles it: replay the slowest Maximo screens and the heaviest cron task against the candidate database from inside the cluster, and compare with today. If a screen that took one second now takes three, the network path decided your architecture for you.

---

## 7. Kafka and MongoDB

### Part 3: Other data stores, the matrix and close
[[CW chapter_wipe | id=Z29 | family=drawn | text="Kafka and MongoDB" | hold=0.5 | sfx=whoosh | motion="0.6 s zone-column wipe"]]
[[T11 pitfall | id=Z30 | family=drawn | text="'Event Hubs speaks Kafka' is not enough" | fix="Fix: a real Kafka: in-cluster, or a managed Kafka service" | motion="Event Hubs tile with a 'Kafka protocol' badge; the suite's Kafka connector rejects it in red; card flips to the fix" | beats=0.8;4.3;7.8;11.3;14.8]]
The database is not the suite's only data store. If you use Kafka, for example for monitoring data, note that Microsoft states Azure Event Hubs is not supported as the Kafka endpoint, even though it speaks the Kafka protocol.
[[T04 architecture | id=Z31 | family=drawn | text="Two regions, three stores" | motion="two regions; DB2 or SQL replication arrow in blue; MongoDB arrow in blue when it is a managed service; Strimzi Kafka in the cluster with a red X on its cross-region path" | beats=1.0;4.4;7.9;11.3;14.7;18.2;21.6]]
The default Kafka runs inside the cluster, and Microsoft warns that its data is likely lost in a regional disaster. If that matters, use a managed Kafka service such as Confluent on Azure.
[[PH photo | id=Z31p3 | family=photo | text="DBAs still own recovery" | photo="Full-bleed real photo: server room technician back view; no identifiable faces, no logos" | kw="server room technician back view" | query="server room technician back view" | fallback="drawn illustration: technician in a server aisle" | src="Pexels, Pixabay or Unsplash" | motion="slow Ken Burns 100 to 107%; caption lower left" | beats=0.8;3.9;6.9;10.0]]
The same reasoning applies to MongoDB: in-cluster by default, with a managed service such as MongoDB Atlas as the option when you need a stronger recovery story.
[[T15 challenger | id=Z32 | family=drawn | who=[CHALLENGER] | text="One backup for the whole cluster?" | motion="question card slides in from the left; words appear with the voice; music dips"]]
**[CHALLENGER]:** Can't we keep every store in the cluster and back up the whole cluster in one go?
[[KT kinetic | id=Z33 | family=drawn | text="Each store: its own recovery." | motion="three store icons each get their own recovery clock" | sfx=tick | beats=0.8;4.2;7.5;10.9;14.2;17.6]]
**MARK:** You can back it up in one go. You cannot recover it in one go. As the platform video showed, a cluster backup protects the cluster, and nothing else. Each store needs its own recovery method and its own tested recovery time. Write the recovery time for each store into the design, and test each one separately.
[[PH photo | id=Z33a | family=photo | text="The store everyone forgets" | photo="Full-bleed real photo: archive boxes on warehouse shelving, soft light; no identifiable faces, no logos" | kw="archive boxes warehouse shelves" | query="archive boxes warehouse shelves" | fallback="drawn illustration: shelves of document boxes" | src="Pexels, Pixabay or Unsplash" | motion="slow Ken Burns 100 to 107%; caption lower left" | beats=0.8;4.1;7.5;10.8]]
Think about attachments for a moment, because they are the store most teams forget until the first restore test, when the documents are missing and the records are not.
[[KT kinetic | id=Z33b | family=drawn | text="Attachments can live in Blob." | motion="paperclip icons flow from a shared volume into an Azure Blob container outline" | sfx=tick | beats=0.8;4.1;7.4;10.7;14.0]]
One store gets easier. Since Manage 9.1, attachments, images and logs can be kept in Azure Blob storage through Maximo's own settings, rather than on a shared file volume, which takes one recovery problem off the list.

---

## 8. The matrix and the questions

[[CW chapter_wipe | id=Z34 | family=drawn | text="The matrix and the questions" | hold=0.5 | sfx=whoosh | motion="0.6 s zone-column wipe"]]
[[T06 matrix | id=Z35 | family=slide | text="Decision matrix (synthetic weights)" | cols="Weight; DB2 in cluster; DB2 on VMs; SQL SERVER on Managed Instance" | rows="Upgrade risk / 30 / 2 / 2 / 5; Recovery design / 25 / 3 / 4 / 4; Operating effort / 20 / 3 / 2 / 4; Five-year cost / 15 / 4 / 3 / 3; Team skills / 10 / 2 / 4 / 4" | motion="grid builds; totals count up: 2.75, 2.85, 4.15; weights shown as bars" | beats=1.0;4.6;8.2;11.7;15.3;18.9;22.5;26.1;29.6;33.2;36.8 | illustrative=true]]
Score the survivors with your own weights. In this synthetic example for a SQL SERVER estate, upgrade risk carries the biggest weight, so same engine, new home wins clearly, at just over four out of five. For an ORACLE estate the same method looks very different, because there is no fully tested managed path, and DB2 options rise. Run the matrix twice if you are undecided: once for the engine you have, once for DB2, and put the cost of the conversion project into the second run, using the effort estimate discovery gave you.
[[T09 chart | id=Z36 | family=drawn | text="Five-year cost drivers (synthetic shares)" | motion="stacked bar builds: compute 34%, storage and IOPS 22%, licences 18%, people 20%, network 6%; storage segment pulses" | beats=1.0;4.7;8.4;12.1;15.7;19.4;23.1;26.8 | illustrative=true | sfx=tick]]
On cost, look past compute. Storage performance, licences and people often decide the five-year total, and storage performance is the line most often underestimated, as the virtual machine cap showed. Two levers are easy to forget: reserved capacity for compute that will run for years, and existing SQL SERVER licences, which Microsoft's hybrid benefit can apply to Managed Instance. Ask your licensing team before anyone builds the business case, including whether a standby needs its own licence. The answer differs by engine, and running reports on the standby usually changes it.
[[T13 checklist | id=Z37 | family=slide | text="Questions for IBM, in writing" | items="Is this database service supported for Maximo Manage at our release?; Which suite applications may share it?; What recovery do you support for it?; Any limits on version or update policy?" | motion="question cards flip into a 'sent' tray one by one" | sfx=tick | beats=0.8;4.1;7.4;10.7;14.1;17.4;20.7;24.0]]
Then send four questions to IBM and keep the answers with the date. Is this exact database service supported for Maximo Manage at our release? Which suite applications may share it? What recovery approach does IBM support for it? And are there limits on version or update policy? A dated answer from IBM is worth more than any slide, including this one.

---

## 9. Close

[[CW chapter_wipe | id=Z38 | family=drawn | text="Close" | hold=0.5 | sfx=whoosh | motion="0.6 s zone-column wipe"]]
[[PH photo | id=Z39 | family=photo | text="Precise names. Designed recovery. Written answers." | photo="Full-bleed: fountain pen on a signed letter, shallow focus" | kw="fountain pen letter signed; pen paper close" | src="Pexels or Unsplash" | motion="Ken Burns 100 to 106%; three takeaways type in" | beats=0.8;4.2;7.6 | query="fountain pen letter signed" | fallback="drawn illustration: Precise names. Designed recovery. Written answers. (engine plate, same caption)"]]
Three takeaways. Read Microsoft's list precisely: Managed Instance yes, Azure SQL Database no. Design recovery per data store, starting with zones.
[[T03 pip | id=Z40 | family=drawn | pip=Mark | main="recap list builds; metro line returns with the next station 'Database on AWS' pulsing; an Aurora tile with a red 'not a Manage database' tag hovers" | text="Next: choosing the Maximo database on AWS" | motion="Mark PiP lower right; recap builds; next station pulses" | beats=1.0;4.4;7.9;11.3;14.7;18.2;21.6]]
**MARK:** And get IBM's support position in writing. The guide on scaitechs.com has the matrix and the question sheet. Next, the same decision on AWS, where Aurora is brilliant, and still not a Maximo database.
[[EC end_card | id=Z41 | family=drawn | text="Flavio Negri, Director and Chief Architect, SCAITECHS LTD" | next="Next: Choosing the Maximo Database on AWS" | pointers="Playlist: Moving to Maximo Application Suite 9.2; guide on scaitechs.com" | disclaimer="General information only, not professional advice. Examples and weights are synthetic. Validate with vendor documentation and your own testing. SCAITECHS LTD accepts no responsibility for errors in calculations, information or advice." | ai_notice="Mark is an AI-generated presenter. The voice is synthetic." | motion="end card elements slide in staggered; next tile pulses" | beats=1.5;3.0]]
**MARK:** Thanks for watching. The examples were synthetic and I am AI-generated, so validate with Microsoft's and IBM's documentation and your own tests.

---

## Data payloads (YAML, keyed by scene id)

```yaml
data:
  Z04:
    milestones: ["Two rules", "Microsoft's list", "DB2 in cluster", "DB2 on VMs", "SQL SERVER on MI", "ORACLE", "Kafka and MongoDB", "Matrix"]
  Z11:
    columns: ["Status", "Service"]
    rows:
      - ["Tested and supported", "Azure SQL Managed Instance"]
      - ["Tested and supported", "IBM DB2 Warehouse on Cloud Pak for Data 5"]
      - ["Not supported", "Azure SQL Database"]
      - ["Not supported", "Azure Cosmos DB"]
      - ["Reportedly successful, not officially tested", "ORACLE Exadata on OCI or VM via interconnect"]
    source: "Microsoft Learn, Deploy IBM Maximo Application Suite on Azure, updated 18 Aug 2026"
  Z16:
    illustrative: true
    events:
      - {t: "02:10", label: "Zone 1 unreachable"}
      - {t: "03:40", label: "Node fenced; pod rescheduled"}
      - {t: "03:45", label: "Zonal disk cannot attach in zone 2"}
      - {t: "05:40", label: "Service restored from standby"}
  Z20:
    illustrative: true
    counters:
      - {label: "Premium disk rating, IOPS", value: 7500}
      - {label: "VM uncached disk limit, IOPS", value: 3200}
  Z23:
    stages: ["SQL SERVER on premises", "Backup/restore or migration service", "Azure SQL Managed Instance", "Maximo Application Suite 9.2"]
  Z27:
    columns: ["Option", "Status"]
    rows: [["ORACLE on Azure VMs", "You run it; confirm with IBM"], ["ORACLE Exadata via interconnect", "Reportedly successful, not tested"], ["ORACLE service inside Azure regions", "Confirm with IBM and Oracle"]]
  Z35:
    illustrative: true
    weights: {"Upgrade risk": 30, "Recovery design": 25, "Operating effort": 20, "Five-year cost": 15, "Team skills": 10}
    scores:
      "DB2 in cluster": [2, 3, 3, 4, 2]
      "DB2 on VMs": [2, 4, 2, 3, 4]
      "SQL SERVER on Managed Instance": [5, 4, 4, 3, 4]
    totals: {"DB2 in cluster": 2.75, "DB2 on VMs": 2.85, "SQL SERVER on Managed Instance": 4.15}
  Z36:
    illustrative: true
    shares: {"Compute": 34, "Storage and IOPS": 22, "Licences": 18, "People": 20, "Network": 6}
```
