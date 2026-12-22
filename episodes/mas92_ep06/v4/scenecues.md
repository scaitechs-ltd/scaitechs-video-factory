---
title: MAS92 Database on AWS, scene cues v4 (rewrite 22 Dec 2026)
clearance: public
engine: renderer/v3 (cues_v3_plan.py -> director.py -> gate_v3.py)
series_position: "after Choosing the Maximo Database on Azure"
next_title: "Sizing Maximo Application Suite 9.2: From Users to Nodes"
families: "addendum 22 Dec: every scene tagged family=drawn|photo|slide; photo scenes carry query and fallback"
---

# Choosing the Maximo Database on AWS

**Series:** Moving to Maximo Application Suite 9.2. **Presenter:** Mark (AI-generated presenter, labelled on screen). **Challenger:** placeholder voice "Challenger" (no name, no face).
**Format:** long, 16:9 1920x1080, target 13:30 including the 20 s end card.
**Own look:** opening = a grid of generic AWS-style service tiles (no logos, orange outlines) where everything greys out except a few Maximo-eligible tiles. Hero diagram = a data-flow map: Manage to the database, attachments to S3, backups to archive storage. Signature device = a stack of "ask IBM this" question cards that flip one by one. Motif: orange outline grid. No episode numbers on screen.
**Palette:** AWS outline #FF9900 (outlines only, no logos), DB2 Maximo blue #1F5FBF, ORACLE #C62828, SQL SERVER slate #8A99AD, amber #E0A100, green #2E7D32, navy #0B1726, off-white #F5F7FA. Fonts Inter / JetBrains Mono.
**Asset policy:** Pexels, Pixabay or Unsplash only; no logos, no recognisable people. Organisations synthetic, tagged "Synthetic example".

---

## 0. Hook

### Part 1: Hook, the shortlist and managed services
[[T01 hook_burst | id=W01 | family=photo | text="Brilliant. Just not a Maximo database." | broll="Slow push along a row of server racks with orange indicator lights, no logos" | kw="server racks orange lights; data centre aisle warm light" | query="server racks orange lights data centre" | fallback="drawn illustration: a service tile grid greying out" | src="Pexels video" | motion="grid of 24 outlined service tiles; most grey out row by row; five tiles stay lit; a tile labelled 'Aurora PostgreSQL' gets a red 'not a Manage database' tag" | beats=0.5;1.5;2.5;3.5 | sfx=whoosh]]
**MARK:** Aurora is a brilliant database. It just isn't a database Maximo Manage supports.
[[T02 presenter | id=W02 | family=drawn | slot=[MARK ON SCREEN] | lower_third="Mark, AI-generated presenter, SCAITECHS Academy" | text="Possibly supported is not a design decision" | motion="name card slides in; AI label top right; orange outline grid behind" | beats=0.5;4.2;7.9;11.6]]
I'm Mark, an AI-generated presenter. In this video we choose the Maximo Manage database on AWS, and we turn every "possibly supported" into a written answer before it becomes a design.
[[TS title_slide | id=W03 | family=slide | text="Choosing the Maximo Database on AWS" | series="Moving to Maximo Application Suite 9.2" | subtitle="Shortlist, traps, and the questions to ask" | motion="title slides in; question cards fan out behind it one by one" | beats=0.6;1.6]]
The shortlist, the traps, and the questions to ask.
[[T14 timeline | id=W04 | family=slide | text="What you will get" | steps="What's off the list; The AWS shortlist; What managed really means; DB2 on EC2; The tooling trap; S3 and attachments; Quotas and prerequisites; The matrix and the questions" | motion="roadmap line draws; eight milestones pop as named" | beats=0.8;2.8;4.8;6.8;8.8;10.8;12.8;14.8]]
We start with what is off the list, build the AWS shortlist, look at what a managed database really changes, then DB2 on EC2, the migration tool trap, S3, quotas, and a scored matrix with the questions for IBM.

---

## 1. What's off the list

[[CW chapter_wipe | id=W05 | family=drawn | text="What's off the list" | hold=0.5 | sfx=whoosh | motion="0.6 s orange-grid wipe"]]
[[PH photo | id=W06 | family=photo | text="Modernise everything? Not the Maximo database." | photo="Full-bleed: construction crane over a new glass building, dusk" | kw="construction crane glass building dusk; modern building crane" | query="construction crane glass building dusk" | fallback="drawn illustration: a crane lifting a database cylinder, crossed out" | src="Pexels or Unsplash" | motion="Ken Burns 100 to 106%; caption lower left" | beats=0.8;4.7;8.6;12.5;16.4]]
Cloud modernisation material often points every database at PostgreSQL, or at Aurora. For many applications that is good advice. For Maximo Manage it is not, because Manage supports three database families: DB2, ORACLE and SQL SERVER. PostgreSQL and Aurora are not among them.
[[T15 challenger | id=W07 | family=drawn | who=[CHALLENGER] | text="Our cloud team wants everything on Aurora." | motion="question card slides in from the right; words appear with the voice; music dips" | beats=0.8;5.6]]
**[CHALLENGER]:** Our cloud team wants every database on Aurora by next year. Can't Maximo just join in?
[[KT kinetic | id=W08 | family=drawn | text="Three families. No exceptions." | motion="three cylinders, DB2, ORACLE, SQL SERVER, light up; a fourth, PostgreSQL, greys out" | sfx=tick | beats=0.8;4.3;7.7;11.2]]
**MARK:** Not as its main database. A reporting copy for analytics is a separate conversation. Three families, no exceptions. Write that into the cloud team's roadmap now, so the Maximo database is not scheduled for a migration it cannot make.
[[PH photo | id=W08a | family=photo | text="Tested combinations only" | photo="Full-bleed real photo: laboratory test tubes in a rack, cool light; no identifiable faces, no logos" | kw="test tubes rack lab" | query="test tubes rack laboratory cool light" | fallback="drawn illustration: a rack of labelled test tubes, three highlighted" | src="Pexels, Pixabay or Unsplash" | motion="slow Ken Burns 100 to 107%; caption lower left" | beats=0.8;3.8;6.8]]
Compatibility is not a matter of taste. It is a list of combinations somebody actually tested, release by release.
[[KT kinetic | id=W08b | family=drawn | text="Supported = tested by IBM." | motion="a compatibility report page; three database rows tick; the rest stay blank" | sfx=tick | beats=0.8;4.0;7.2;10.4;13.6;16.8]]
The rule exists because IBM tests Maximo against specific database products and versions, and publishes them in its compatibility reports. A database outside that list may work in a demo. It will not get you a support case resolved at two in the morning.
[[T07 comparison | id=W09 | family=slide | pip=Mark | text="The rule from the previous video, on AWS" | cols="If you run today; The lowest-risk AWS home" | rows="SQL SERVER / SQL SERVER on RDS or EC2; ORACLE / ORACLE on RDS or EC2; DB2 / DB2 on RDS, on EC2, or in the cluster" | motion="rows slide in; each arrow stays within its own colour; Mark PiP lower right" | beats=1.0;4.2;7.3;10.5;13.6]]
And the rule from the Azure video holds here too. The upgrade keeps your engine, so same engine, new home is usually the lowest-risk path, and a move to DB2 is a project of its own.

---

## 2. The AWS shortlist

[[CW chapter_wipe | id=W10 | family=drawn | text="The AWS shortlist" | hold=0.5 | sfx=whoosh | motion="0.6 s orange-grid wipe"]]
[[T04 architecture | id=W11 | family=drawn | text="Five places for the Manage database" | motion="five tiles build in a row: 'RDS for SQL SERVER', 'RDS for ORACLE', 'RDS for DB2', 'Engine on EC2 (you run it)', 'DB2 in the OpenShift cluster'; each gets a small badge: managed or self-run" | beats=1.0;4.5;8.0;11.5;15.0;18.4;21.9;25.4;28.9;32.4]]
On AWS the shortlist has five entries. Three managed services: Amazon RDS for SQL SERVER, RDS for ORACLE and RDS for DB2. Your engine on EC2 virtual machines, which you run yourself. And DB2 inside the OpenShift cluster, managed by IBM's operator. Whichever you pick, keep the database in the same virtual network as the cluster, in private subnets, with security groups that let only the suite's pods in. Every hop you add between Manage and its database shows up in every screen.
[[T06 matrix | id=W12 | family=slide | text="What each entry gives you" | cols="Host access; Who patches; Standby" | rows="RDS services / no / AWS, in your window / Multi-AZ; Engine on EC2 / yes / you / you build it; DB2 in the cluster / via operator / operator and you / HADR you design" | motion="grid builds row by row; 'no host access' cells glow amber" | beats=1.0;4.3;7.6;11.0;14.3;17.6]]
They differ in three ways that matter to Maximo: whether you can reach the host, who applies patches and when, and how the standby works. RDS gives you a standby in another availability zone, patching inside your maintenance window, and no operating system access at all.
[[PH photo | id=W13 | family=photo | text="Same engine, new home" | photo="Full-bleed: moving boxes stacked in a bright empty office, no people" | kw="moving boxes empty office; boxes new office" | query="moving boxes empty office bright" | fallback="drawn illustration: a database cylinder carried into a new building" | src="Pexels or Unsplash" | motion="Ken Burns 100 to 106%; caption lower left" | beats=0.8;4.2;7.7;11.1;14.5;17.9;21.4;24.8]]
For a SQL SERVER or ORACLE estate, the matching RDS service is the natural same engine, new home choice. It is also the option most AWS account teams will propose first, which is fine, as long as the support answer from IBM arrives before the purchase order, not after it. But managed changes the questions you must ask, so take the next chapter slowly.

---

## 3. What managed really means

[[CW chapter_wipe | id=W14 | family=drawn | text="What managed really means" | hold=0.5 | sfx=whoosh | motion="0.6 s orange-grid wipe"]]
[[T11 pitfall | id=W15 | family=drawn | text="The setting you can't reach" | fix="Fix: list every required setting and check it is exposed" | motion="a tuning checklist; three items show a 'needs host access' padlock; card shakes; flips to the fix with a parameter group icon" | beats=0.8;4.4;8.0;11.6;15.2;18.8;22.4]]
Maximo has database settings it depends on: registry variables on DB2, initialisation parameters on ORACLE, isolation and collation settings on SQL SERVER. On a managed service you change settings through parameter groups, and only the ones the service exposes. So list every setting IBM's Maximo guidance asks for, and check that each one is reachable before you commit.
[[T08 metric | id=W15b | family=drawn | text="14 asked. 11 exposed." | motion="two counters: required settings tick to 14; settings the parameter group exposes tick to 11; the missing 3 flash amber and drop into a 'written question to IBM' tray" | beats=0.8;4.5;8.5;12.5 | sfx=tick]]
In a synthetic estate, the DBA's list had fourteen settings, and the parameter group exposed eleven. The other three became a written question to IBM before the purchase order, not a surprise after it.
[[T12 code | id=W16 | family=slide | text="Ask for settings, not host access" | lang=shell | motion="a parameter-group change types in; a second line shows a reboot-required flag; a 'reboot it yourself' tag slides in" | beats=1.0;4.7;8.4;12.1;15.8;19.5;23.2;26.9 | label="Illustrative: check the service documentation"]]
Changes that need a restart wait until the instance is rebooted, and the maintenance window does not do that for you, so plan the reboot yourself. Engine patches arrive on the provider's schedule. Agree that schedule with the Maximo release calendar, so a database patch never lands on month-end. Decide deliberately whether minor engine versions upgrade automatically. IBM supports specific versions, so an automatic upgrade can move you outside the list without anyone noticing.
[[KT kinetic | id=W16b | family=drawn | text="Current-generation classes. Checked." | motion="instance class chips scroll; older generation chips grey out; a current one glows" | sfx=tick | beats=0.8;4.5;8.1;11.8;15.5;19.2;22.8;26.5;30.2;33.9;37.5;41.2]]
And pick current-generation instance classes from the service's own list for your engine. Older sizing documents often name classes that have since been superseded, and the newer ones usually give more for the same money. Check the edition too. On RDS for DB2, Standard Edition stops at much smaller instance classes than Advanced Edition, so if the database may outgrow them, make the edition decision now, not in year three. Storage on these services has its own performance thresholds and limits, and they are easy to get wrong for a busy Maximo database. We put that arithmetic on screen in the sizing on AWS video.
[[T08 metric | id=W17 | family=drawn | text="Multi-AZ failover: about a minute" | motion="counter: standby in a second zone, synchronous replication; failover timer runs to about 60 s; Manage pods reconnect one by one" | beats=0.8;4.5;8.2;11.9;15.6;19.3;23.0;26.7;30.4 | sfx=tick]]
The reward is recovery. RDS for DB2, for example, offers a Multi-AZ standby in a second zone with synchronous replication, and AWS describes failover in as little as sixty seconds, with no data loss. Test it with Maximo connected, because the application must reconnect cleanly too. Run the test at a busy hour in a rehearsal environment, watch how long screens hang, and check that cron tasks and integration queues carry on after the switch, not just the login page.
[[PH photo | id=W18 | family=photo | text="Licences: bring your own, or by the hour" | photo="Full-bleed: stack of contract documents with a pen, top-down" | kw="contract documents pen top down; legal papers desk" | query="contract documents pen top down" | fallback="drawn illustration: two licence cards, 'own licence' and 'hourly'" | src="Pexels or Unsplash" | motion="Ken Burns 100 to 106%; caption lower left" | beats=0.8;4.4;8.0;11.6;15.2;18.8;22.4;26.0]]
Licensing differs too. RDS for DB2 can use your own IBM licences or hourly licences bought through AWS Marketplace, priced per core. Model both over five years before you choose, and include the standby. If you already own IBM licences with support, the bring-your-own route often wins; if you are buying fresh, the hourly route turns a large up-front purchase into a running cost you can stop.

---

## 4. DB2 on EC2, or in the cluster

### Part 2: Self-run DB2, the tooling trap, S3 and quotas
[[CW chapter_wipe | id=W19 | family=drawn | text="DB2 on EC2, or in the cluster" | hold=0.5 | sfx=whoosh | motion="0.6 s orange-grid wipe"]]
[[T04 architecture | id=W20 | family=drawn | text="HADR across two zones" | motion="two availability zones; EC2 primary with its own block volume in zone A, standby with its own volume in zone B; replication arrow; a dotted 'volume cannot move zones' note under each volume" | beats=1.0;4.6;8.1;11.7;15.2;18.8]]
If you need full control, run DB2 on EC2 yourself: a HADR primary and standby in two availability zones, each with its own block storage. Block volumes live in one zone and cannot follow an instance to another, so the standby, not a moving volume, is your zone recovery.
[[KT kinetic | id=W21 | family=drawn | text="Volumes stay in their zone." | motion="a volume icon tries to cross a zone line and bounces back" | sfx=tick | beats=0.8;4.2;7.6;10.9;14.3;17.7;21.1;24.4;27.8;31.2]]
The same rule applies to DB2 inside the cluster, which is the zone trap we walked through minute by minute in the Azure video. The cloud is different; the physics are the same. Inside the cluster, choose block storage classes for the database volumes, sized for operations per second, not only gigabytes. If you still need shared files for attachments rather than S3, a shared file system that many pods can mount is the equivalent of the Azure Files option.
[[PH photo | id=W22 | family=photo | text="Self-run means you run it" | photo="Full-bleed: technician's hands at a server rack keyboard tray, cold light, no face" | kw="technician hands server rack keyboard; data centre hands keyboard" | query="technician hands server rack keyboard" | fallback="drawn illustration: a checklist pinned to a rack" | src="Pexels or Unsplash" | motion="Ken Burns 100 to 106%; caption lower left" | beats=0.8;4.2;7.6;11.0;14.4;17.8;21.2;24.6;28.0]]
Self-run means patching, backups, monitoring and licences are yours, on the same terms as a data centre, minus the hardware. For a team fresh from an ORACLE to DB2 conversion, that familiarity can be worth more than the convenience of a managed service. Send DB2 backups and archive logs to S3, keep copies in a second region if the recovery target asks for it, and rehearse a full restore onto fresh instances.

---

## 5. The tooling trap

[[CW chapter_wipe | id=W23 | family=drawn | text="The tooling trap" | hold=0.5 | sfx=whoosh | motion="0.6 s orange-grid wipe"]]
[[T05 migration_path | id=W24 | family=drawn | text="What the migration service will and won't do" | steps="ORACLE to RDS for ORACLE; SQL SERVER to RDS for SQL SERVER; DB2 to RDS for DB2; ORACLE or SQL SERVER to DB2" | motion="four lanes draw; the first three get green ticks; the fourth lane draws, then is crossed out in red with 'DB2 targets only from DB2 sources'" | beats=1.0;4.7;8.5;12.2;16.0]]
Here is the trap that catches teams planning an engine change on AWS. The AWS Database Migration Service can load a DB2 target only when the source is also DB2. It will not convert ORACLE or SQL SERVER into DB2 for you.
[[T15 challenger | id=W25 | family=drawn | who=[CHALLENGER] | text="So how do we get from ORACLE to DB2 on AWS?" | motion="question card slides in from the left; words appear with the voice; music dips" | beats=0.8;4.4]]
**[CHALLENGER]:** Then how do we get from ORACLE to DB2 on AWS at all?
[[T07 comparison | id=W26 | family=slide | pip=Mark | text="Engine change vs same engine" | cols="Engine change; Same engine" | rows="Your own conversion project / native backup and restore; Schema created by Maximo, data by ETL / or the migration service; Stored SQL rewritten and proven / standard rehearsal" | motion="two columns build; the left column links to an 'ORACLE to DB2' episode tile; Mark PiP lower right" | beats=1.0;4.2;7.5;10.7;13.9;17.2;20.4]]
**MARK:** The same way as anywhere else: as a conversion project. Let Maximo create the DB2 schema, load the data with an ETL tool, and fix the stored SQL first. That is the whole of our ORACLE to DB2 video. For a same-engine move, native backup and restore is often simpler than any service.
[[KT kinetic | id=W26b | family=drawn | text="Same engine: back up, restore, rehearse." | motion="three verbs punch in; a backup file travels into a bucket and out into a database" | sfx=tick | beats=0.8;4.6;8.4;12.2;16.0]]
RDS for SQL SERVER can restore native backups from an S3 bucket, and ORACLE has its own export and import tools. Time both in rehearsal, with Maximo stopped, and keep the source untouched until sign-off, so going back is a connection change.

---

## 6. S3 and attachments

[[CW chapter_wipe | id=W27 | family=drawn | text="S3 and attachments" | hold=0.5 | sfx=whoosh | motion="0.6 s orange-grid wipe"]]
[[T04 architecture | id=W28 | family=drawn | text="Where the data goes" | motion="data-flow map: Manage pods to the database (blue); attachments to an S3 bucket (orange outline); database backups to a second bucket with an archive tier; exports to S3; each arrow draws in turn" | beats=1.0;4.7;8.4;12.2;15.9;19.6]]
S3 is not a database, but it can hold half of your Maximo. Manage supports S3 for attached documents through its own configuration, which removes the need for a shared file volume across pods. Database backups and archive logs go to a second bucket, with lifecycle rules into cheaper archive tiers.
[[PH photo | id=W29 | family=photo | text="Half your Maximo is documents" | photo="Full-bleed: long archive shelves with document boxes, warm light" | kw="archive shelves document boxes; records storage shelves" | query="archive shelves document boxes warm light" | fallback="drawn illustration: shelves of boxes flowing into a bucket" | src="Pexels or Unsplash" | motion="Ken Burns 100 to 106%; caption lower left" | beats=0.8;4.3;7.8;11.3;14.7;18.2;21.7;25.2]]
In many estates, attachments outweigh the database itself: drawings, photos, certificates and signed permits. Plan their migration as carefully as the tables, and test a restore of a record with its documents, not just the record. Move existing documents in bulk before cutover, then only the delta on the night, and reconcile the count of attachment records against the count of objects in the bucket.
[[KT kinetic | id=W30 | family=drawn | text="Encrypt, version, restrict." | motion="three padlock, history and key icons snap onto a bucket outline" | sfx=tick | beats=0.8;4.0;7.2;10.4;13.6;16.8]]
Treat those buckets as production data: encryption on, versioning on, access limited to the suite's own identity. Since Manage 9.1, the background export of large lists can also write its files to S3, so users no longer wait for big downloads in the browser.

---

## 7. Quotas and prerequisites

[[CW chapter_wipe | id=W31 | family=drawn | text="Quotas and prerequisites" | hold=0.5 | sfx=whoosh | motion="0.6 s orange-grid wipe"]]
[[T11 pitfall | id=W32 | family=drawn | text="Install stops at 70%: quota reached" | fix="Fix: raise service quotas a week before the install" | motion="install progress bar stops at 70%; a 'limit exceeded' banner; card shakes; flips to the fix with a quota request form" | beats=0.8;4.2;7.6;11.0;14.4;17.8;21.2;24.6;28.0]]
Your AWS account will often say no before IBM does. The suite creates many instances and volumes, and default service quotas for virtual CPUs and storage are lower than a production install needs. Request the increases a week ahead, because approvals are not instant. Check more than compute: block storage, elastic addresses and load balancers all have limits, and a rehearsal environment built next to production can quietly double what you need.
[[T13 checklist | id=W33 | family=slide | text="IBM's AWS prerequisites" | items="Installation identity with the right permissions; SSH key pair; Licence file in an S3 bucket; IBM entitlement key; Red Hat pull secret; Service quotas raised" | motion="items tick one by one; the quota item flashes amber, then green" | sfx=tick | beats=0.8;4.4;8.1;11.7;15.4;19.0;22.6;26.3;29.9;33.6;37.2]]
IBM's prerequisites for installing on AWS read like a shopping list: an installation identity with the right permissions, an SSH key pair, the licence file in an S3 bucket, the IBM entitlement key, the Red Hat pull secret, and raised quotas. Gather them once, store them safely, and reuse them for every rehearsal. If that list looks like more than your team wants to own, remember the alternative from the platform video: IBM also offers the suite as a service on AWS, where these prerequisites become IBM's, and your work moves to integrations and testing.

---

## 8. The matrix and the questions

### Part 3: The matrix, questions and close
[[CW chapter_wipe | id=W34 | family=drawn | text="The matrix and the questions" | hold=0.5 | sfx=whoosh | motion="0.6 s orange-grid wipe"]]
[[T06 matrix | id=W35 | family=slide | text="An ORACLE estate on AWS (synthetic weights)" | cols="Weight; RDS for ORACLE; ORACLE on EC2; DB2 on RDS (after conversion)" | rows="Upgrade risk / 30 / 5 / 5 / 2; Recovery design / 25 / 4 / 3 / 4; Operating effort / 20 / 4 / 2 / 4; Five-year cost / 15 / 2 / 3 / 4; Written IBM support / 10 / 3 / 4 / 3" | motion="grid builds; totals count up: 3.90, 3.50, 3.30; weights shown as bars" | beats=1.0;4.3;7.5;10.8;14.0 | illustrative=true]]
Score the survivors with your own weights. This synthetic example is an ORACLE estate, the opposite of the Azure example. RDS for ORACLE leads at just under four, thanks to low upgrade risk and a managed standby.
[[PH photo | id=W35p0 | family=photo | text="AWS regions, real places" | photo="Full-bleed real photo: data centre corridor cold aisle; no identifiable faces, no logos" | kw="data centre corridor cold aisle" | query="data centre corridor cold aisle" | fallback="drawn illustration: cold aisle racks" | src="Pexels, Pixabay or Unsplash" | motion="slow Ken Burns 100 to 107%; caption lower left" | beats=0.8;3.6;6.4]]
DB2 on RDS scores well on cost and recovery, but the conversion project drags its upgrade risk down.
[[T09 chart | id=W36 | family=drawn | text="Move one weight: licence cost" | motion="the 'five-year cost' weight slider rises from 15 to 35; the DB2 bar climbs past both ORACLE options to the top: 3.50 against 3.40 and 3.35; slider returns" | beats=1.0;4.3;7.6;10.9;14.2;17.6;20.9;24.2;27.5;30.8 | illustrative=true | sfx=tick]]
Now raise the weight on five-year cost, which is what happens when an ORACLE licence renewal is on the table. The DB2 option climbs to the top, narrowly. That is the conversation to have with finance, with the discovery estimate for the conversion beside you. Model licences both ways, your own and hourly through the service, add reserved pricing for instances that will run for years, and remember the standby is a second instance that costs money every hour.
[[T13 checklist | id=W37 | family=slide | text="Ask IBM, in writing" | items="Is this RDS service supported for Maximo Manage at our release?; Which required settings must be reachable?; Which suite applications may share it?; What recovery approach do you support?" | motion="question cards flip into a 'sent' tray one by one" | sfx=tick | beats=0.8;4.3;7.8;11.4;14.9;18.4;21.9;25.4;29.0;32.5;36.0]]
Then ask IBM in writing, with dates. Is this managed service supported for Maximo Manage at our release? Which required settings must be reachable? Which suite applications may share it? And which recovery approach does IBM support? A "may well be supported" is not a design decision. Ask one more question for your own records: if we ever leave this service, how do we take the database with us? Snapshots and native backups answer it differently for each engine, and the answer is cheap to get now and expensive to discover later.

---

## 9. Close

[[CW chapter_wipe | id=W38 | family=drawn | text="Close" | hold=0.5 | sfx=whoosh | motion="0.6 s orange-grid wipe"]]
[[PH photo | id=W39 | family=photo | text="Three families. Written answers. Quotas early." | photo="Full-bleed: sunrise over a quiet harbour with containers, no logos" | kw="harbour sunrise containers; port dawn calm" | query="harbour sunrise containers calm" | fallback="drawn illustration: three cylinders at sunrise" | src="Pexels or Unsplash" | motion="Ken Burns 100 to 106%; three takeaways type in" | beats=0.8;5.0;9.2]]
Three takeaways. Manage runs on three database families, and Aurora is not one of them. The migration service will not convert your engine for you.
[[T03 pip | id=W40 | family=drawn | pip=Mark | main="recap list builds; metro line returns with the next station 'Sizing: users to nodes' pulsing; a waterfall chart from users to nodes previews" | text="Next: sizing, from users to nodes" | motion="Mark PiP lower right; recap builds; next station pulses" | beats=1.0;4.6;8.1;11.7;15.3;18.8;22.4]]
**MARK:** And get IBM's answers in writing, and your quotas raised, before the install. The guide on scaitechs.com has the matrix and question sheet. Next, sizing: from users to pods to nodes, with every multiplication on screen.
[[EC end_card | id=W41 | family=drawn | text="Flavio Negri, Director and Chief Architect, SCAITECHS LTD" | next="Next: Sizing Maximo Application Suite 9.2: From Users to Nodes" | pointers="Playlist: Moving to Maximo Application Suite 9.2; guide on scaitechs.com" | disclaimer="General information only, not professional advice. Examples and weights are synthetic. Validate with vendor documentation and your own testing. SCAITECHS LTD accepts no responsibility for errors in calculations, information or advice." | ai_notice="Mark is an AI-generated presenter. The voice is synthetic." | motion="end card elements slide in staggered; next tile pulses" | beats=1.5;3.0]]
**MARK:** Thanks for watching. The examples were synthetic and I am AI-generated, so validate with AWS and IBM documentation and your own tests.

---

## Data payloads (YAML, keyed by scene id)

```yaml
data:
  W04:
    milestones: ["Off the list", "Shortlist", "Managed", "DB2 self-run", "Tooling trap", "S3", "Quotas", "Matrix"]
  W12:
    columns: ["Host access", "Who patches", "Standby"]
    rows:
      - ["RDS services", "No", "AWS, in your maintenance window", "Multi-AZ standby"]
      - ["Engine on EC2", "Yes", "You", "You build it (HADR, Data Guard, Always On)"]
      - ["DB2 in the cluster", "Via operator", "Operator and you", "HADR you design"]
  W16:
    code: |
      aws rds modify-db-parameter-group --db-parameter-group-name maximo-db2 \
          --parameters "ParameterName=<name>,ParameterValue=<value>,ApplyMethod=pending-reboot"
      # pending-reboot: waits for a reboot; the maintenance window does not do it
      aws rds reboot-db-instance --db-instance-identifier <id>
  W17:
    counters:
      - {label: "RDS for DB2 Multi-AZ failover (AWS FAQ)", value: "about 60 s"}
  W24:
    stages: ["ORACLE -> RDS for ORACLE", "SQL SERVER -> RDS for SQL SERVER", "DB2 -> RDS for DB2", "ORACLE or SQL SERVER -> DB2 (not supported by DMS)"]
  W35:
    illustrative: true
    weights: {"Upgrade risk": 30, "Recovery design": 25, "Operating effort": 20, "Five-year cost": 15, "Written IBM support": 10}
    scores:
      "RDS for ORACLE": [5, 4, 4, 2, 3]
      "ORACLE on EC2": [5, 3, 2, 3, 4]
      "DB2 on RDS (after conversion)": [2, 4, 4, 4, 3]
    totals: {"RDS for ORACLE": 3.90, "ORACLE on EC2": 3.50, "DB2 on RDS (after conversion)": 3.30}
  W36:
    illustrative: true
    weights_after: {"Upgrade risk": 20, "Recovery design": 20, "Operating effort": 15, "Five-year cost": 35, "Written IBM support": 10}
    totals_after: {"RDS for ORACLE": 3.40, "ORACLE on EC2": 3.35, "DB2 on RDS (after conversion)": 3.50}
```
