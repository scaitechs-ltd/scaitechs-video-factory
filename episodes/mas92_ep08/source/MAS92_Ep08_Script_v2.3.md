---
peer_review: "Peer review P3b, 21 Dec 2026 (three independent reviews R1 facts, R2 house style and confidentiality, R3 video quality; see PeerReview_MAS92_Ep08_v1.0.md). Supersedes MAS92_Ep08_Script_v2.2.md (1MPnukOvKamD_SiP0DG5cFZfDULjyVW9Y). Narration changes are listed in the peer review file; presenter is Mark (Gemini Charon)."
clearance: public
title: MAS92_Ep08 long-video script v2.3
episode: MAS92_Ep08
version: v2.3
supersedes: MAS92_Ep08_Script_v2.2.md | 1MPnukOvKamD_SiP0DG5cFZfDULjyVW9Y
source_article: Guide 08 v2.1, Sizing Maximo Application Suite 9.2 on Azure
author: Flavio Negri
date: 2026-12-21
review: R01 conversion; subscriber download promise removed (R13); figures kept as Guide 08 v2.1 (medium data 1,348 GiB, small data 297 GiB, medium temp 68 GiB); Standard_E20s_v5 kept (listed on Microsoft's Esv5 series page). Gemini, please check the arithmetic in chapters 03, 04, 06, 07 and 09, and do not re-raise the E20s_v5 point.
---
# Sizing Maximo Application Suite 9.2 on Azure: From Users to Pods, Worker Nodes and DB2 Disks

WORDS: 1949

## 01 Size the workload, not the hardware
BAR: Workload, not hardware
NARRATION:
I'm Mark, an AI-generated presenter, and this is Moving to Maximo Application Suite 9.2. The most common sizing mistake is to copy the old servers. Six application servers on four eight-core machines tells you what was bought, but it doesn't tell you what's needed.
Size from the workload instead: concurrent users, transactions, integration messages, reports and database input and output, measured for at least four weeks, including month end and your known peaks. And remember the engine is already decided. The upgrade keeps the database platform, so an ORACLE estate goes to ORACLE on Azure, a DB2 estate to DB2, and a SQL SERVER estate to SQL SERVER.
QUESTION: Can't we just run IBM's sizing calculator and be done with it?
Use it, and cross-check it. A calculator needs good inputs, and the inputs are exactly what this episode is about. Every figure you'll see is from a synthetic medium estate, and the per-pod capacities are planning values to replace with your own load test.
SCREEN: cards
HEADING: Size the workload
- Not the hardware | Old server counts show what was bought | what was bought
- Measure four weeks | Users, messages, reports, database input and output | measured for at least four weeks
- Engine is fixed | The upgrade keeps the database platform | keeps the database platform

## 02 The inputs table
BAR: The inputs table
NARRATION:
Every number in the design should trace back to one row of a single inputs table. That means users by type, how many are logged in at the peak, mobile devices, cron task minutes, integration messages, report runs, and the database figures. Most of it already sits in IBM Maximo 7.6.1.2: login tracking, cron task history, message tracking and the report usage log.
Here's the synthetic medium estate. There are forty premium users, nine hundred base users and just over a thousand limited users. Multiply each group by its measured peak share and add them up, and you get five hundred concurrent users.
Concurrency is the most sensitive input, so derive it twice. Little's law says concurrent sessions equal logins per hour times average session length. A thousand logins in the peak hour, at half an hour each, gives five hundred again. If the session sampler disagrees, look for sessions ending by timeout, or a peak hour that isn't the real peak.
SCREEN: window
HEADING: Synthetic medium estate
- Inputs table | Every design number traces back to one row | one row of a single inputs table
- Peak users | 40 premium, 900 base, 1,075 limited: 500 concurrent | five hundred concurrent users
- Little's law | 1,000 logins times half an hour: 500 | derive it twice

## 03 From users to pods
BAR: From users to pods
NARRATION:
Maximo Manage runs in server bundles, and each bundle scales on its own. That's the most useful property for sizing, because every workload you measured maps to one bundle.
Start with mobile, because it is the load most often forgotten. Three hundred devices, eighty per cent syncing at shift start, at a quarter of a browser user's load, give sixty equivalent users. For the user interface bundle, five hundred and sixty users at fifty per pod is eleven point two, so twelve pods, plus one spare for restarts, which makes thirteen. Cron has a hundred and ten busy minutes in the peak hour, so it needs two pods. Integration needs one pod for the messages and one more for resilience. Reports use Little's law again: seven and a half concurrent runs, at four per pod, round up to two pods. Add one stand-alone JMS server, and the total is twenty pods.
QUESTION: Why not just add pods whenever an interface gets slow?
Because a sequential inbound queue processes one message at a time to keep the order. More integration pods speed up continuous queues and REST traffic, but they don't speed up a sequential queue. That fix belongs in the interface design, not the pod count.
SCREEN: code2
HEADING: Pods per bundle, medium estate
- ui | (500 + 60) ÷ 50 = 11.2, round up, plus spare: 13 | so twelve pods, plus one spare
- cron, mea, report | 2, 2 and 2 pods | Cron has a hundred and ten busy minutes
- Total | 20 pods including one stand-alone JMS | the total is twenty pods

## 04 From pods to worker nodes
BAR: From pods to nodes
NARRATION:
Each bundle pod requests two virtual cores and eight gig of memory. Twenty pods means forty cores and a hundred and sixty gig. Then add what IBM Maximo 7.6.1.2 never had: the suite core, the licensing service, the operators and MongoDB, which come to fourteen cores and fifty-six gig. That's fixed overhead, even for a small estate. Add thirty per cent headroom, and you need just over seventy cores and about two hundred and eighty-one gig.
A D16s_v5 worker gives about thirteen point six cores and fifty-one gig you can actually allocate. That means six nodes by CPU and six by memory. Add one spare, round up to a multiple of three availability zones, and the medium estate lands on nine workers.
Before you settle on the size, check three things. The largest pod must fit with room to spare. Losing one node must be survivable without a long queue of pods waiting to restart. And the size must be supported by Azure Red Hat OpenShift, at install time or as a later change, so confirm for your release and region.
SCREEN: flow
HEADING: From pods to nine workers
- Requests | 54 cores and 216 gig, then 30 per cent headroom | Add thirty per cent headroom
- Allocatable | D16s_v5: 13.6 cores, 51.2 gig | thirteen point six cores
- Nodes | 6 plus 1 spare, rounded to 3 zones: 9 | lands on nine workers

## 05 One node or one zone?
BAR: One node or one zone?
NARRATION:
Surviving the loss of one node and surviving the loss of a whole zone are different promises. Decide which one you're making, and write it down.
If a zone fails, the other two zones must carry the full load. Divide what you need by twice the allocatable capacity of a node, and round up to get the nodes per zone. For the medium estate, seventy point two cores divided by twenty-seven point two is two point five eight, so three per zone, and nine nodes pass. For a synthetic large estate, nine bigger nodes survive one node failing. After losing a zone, though, they can schedule every pod with none of the headroom left, and the CPU sits at about eighty-two per cent of what is allocatable at the peak. Zone tolerance there needs twelve nodes.
In one synthetic example, a water company declared nine nodes highly available. In a planned failure test they stopped a whole zone, and at the simulated peak, response times doubled. The business chose to accept degraded service, wrote a runbook to scale down report and cron pods when a zone is lost, and planned the twelve-node option for the next budget.
SCREEN: check
HEADING: Node failure versus zone failure
- Medium estate | 70.2 ÷ 27.2 = 2.58, so 3 per zone | three per zone, and nine nodes pass
- Large estate | Survives one node; zone loss leaves no headroom | none of the headroom left
- Runbook | Scale down report and cron pods in a zone loss | scale down report and cron pods

## 06 Sizing DB2 on Azure
BAR: Sizing DB2 on Azure
NARRATION:
On the database side, the engine follows the source. Microsoft states that Azure SQL Managed Instance and DB2 are tested and supported with IBM, and that Azure SQL Database isn't. Let's size DB2 on an Azure virtual machine for the medium estate.
Start from the cores actually used at the peak, not the size of the old server. Ten cores, at a target of sixty per cent utilisation, with ten per cent growth, gives eighteen point three, so nineteen. DB2 memory is the larger of today's memory plus twenty per cent, or eight gig per core. Today's ninety-six gig plus twenty per cent is about a hundred and fifteen, and nineteen cores at eight gig is a hundred and fifty-two, so the larger figure wins. Keep fifteen per cent for the operating system, and the virtual machine needs almost a hundred and seventy-nine gig.
That rules out the E20s_v5, which Microsoft lists in its Esv5 series with twenty cores and a hundred and sixty gig, because it is too small. It picks the E32s_v5, with thirty-two cores and two hundred and fifty-six gig. Notice that memory, not CPU, made the choice.
SCREEN: code2
HEADING: DB2 virtual machine, medium estate
- Cores | 10 ÷ 0.6 × 1.1 = 18.3, so 19 | gives eighteen point three, so nineteen
- Memory | max(115.2, 152) = 152; VM needs 178.8 gig | the larger figure wins
- Size | E20s_v5 too small; E32s_v5 chosen | It picks the E32s_v5

## 07 Capacity and the disk cap
BAR: Capacity and disk cap
NARRATION:
Data capacity covers three years of growth plus thirty per cent. Here the rule matters: compute from unrounded values and round up once, at the end. Six hundred gig growing twenty per cent a year reaches one thousand and thirty-six point eight gig in three years. Times one point three is one thousand three hundred and forty-seven point eight four, which rounds up to 1,348 gig. Temporary space is five per cent of that unrounded figure, sixty-seven point four, so 68 gig, with a thousand IOPS. The small estate follows the same rule and lands on 297 gig.
Input and output take the ninety-fifth percentile plus thirty per cent. Nine thousand data IOPS becomes eleven thousand seven hundred, and two hundred and fifty megabytes a second becomes three hundred and twenty-five.
QUESTION: We'll just put more disks on it if we need more IOPS, won't we?
Only up to a point. Every Azure virtual machine size caps total uncached disk input and output, however many disks you attach. So add data, log and temporary IOPS together, and check them against the cap for that size. Here it's fifteen thousand and forty against a cap of about fifty-one thousand, so it passes, but confirm the cap for your region.
SCREEN: check
HEADING: Round up once, then check the cap
- Data capacity | 1,036.8 × 1.3 = 1,347.84, so 1,348 GiB | rounds up to 1,348 gig
- Temporary space | 5 per cent of unrounded: 68 GiB | so 68 gig, with a thousand IOPS
- Cap check | 11,700 + 2,340 + 1,000 = 15,040 IOPS | fifteen thousand and forty

## 08 Logs, files and non-production
BAR: Logs, files, non-prod
NARRATION:
The transaction log decides commit time, and commit time is what a planner feels when saving a work order. Give active logs their own disk, at about twice the active log space, which is sixty-four gig for the medium estate. Send archive logs somewhere else, sized for three days, which is about five hundred and six gig here.
In a synthetic example, active and archive logs shared one disk. A quarterly preventive maintenance run produced three times the usual log volume, archiving fell behind, and Manage stopped accepting saves at ten past two in the morning. Size the archive from the busiest batch, not the average day, and alert at seventy per cent.
Attachments live on a shared file service that every pod can read and write. On Azure Files premium, performance follows the provisioned size: thirteen hundred and ninety gig gives a baseline of four thousand three hundred and ninety IOPS.
Non-production often costs as much as production, so size each environment for its purpose. For the medium estate, development, test and acceptance share one cluster of six workers, and the performance environment exists only during test windows.
SCREEN: cards
HEADING: Logs, files and non-production
- Active log | Own disk, about twice the active log: 64 GiB | Give active logs their own disk
- Archive log | Three days, sized from the busiest batch | from the busiest batch
- Non-production | Dev, test and acceptance on six workers | share one cluster of six workers

## 09 Headroom versus growth
BAR: Headroom versus growth
NARRATION:
Headroom and growth are different allowances, and they shouldn't be merged. Headroom, thirty per cent in this guide, covers peaks above the measured ninety-fifth percentile, uneven pod load and the unknowns of a new platform. It is there from day one. Growth covers planned change: more users, more sites and more integrations.
Worker nodes can be added later, so growth doesn't need to be bought on day one. Database storage, by contrast, is easier to size for the horizon at the start, which is why the data disk already carries three years.
Take ten per cent workload growth a year for three years. Concurrency rises to about six hundred and sixty-six, the user interface bundle to sixteen pods, and the total to twenty-five. That still fits nine workers for a single node failure. For a zone failure, it needs four per zone, which means twelve nodes. So the medium design loses zone tolerance as soon as it needs twenty-three pods, because memory after a zone loss runs short, and the year that happens in your forecast is the date to plan the next three nodes.
SCREEN: flow
HEADING: Plan the growth date
- Headroom | Thirty per cent, present from day one | It is there from day one
- Growth | Add worker nodes later; size disks for the horizon | can be added later
- Zone limit | At 23 pods memory after a zone loss runs short: 12 nodes | loses zone tolerance

## 10 Prove it with a load test
BAR: Prove it: load tests
NARRATION:
Every number so far is a plan, and the load test turns it into evidence. Script the top business transactions, model the peak hour, and step the load from a quarter of the peak to a hundred and twenty-five per cent. Run an eight-hour soak test, then drain a node and fail over the database. In one synthetic utility, the load test at half past seven showed nine-second responses, because mobile load had never been turned into pods. Two more user interface pods and a smaller first download fixed it before go-live.
QUESTION: Does this sizing also tell us how many app points we need?
It doesn't, and nor should it. Sizing produces the facts IBM needs, while app points are set by IBM and your agreement. Bring the inputs table and ask in writing how each user type counts, how integration accounts and mobile devices count, when a concurrent point is returned after a timeout, and whether non-production consumes any.
SCREEN: check
HEADING: Turn the plan into evidence
- Step test | 25 to 125 per cent of the peak | step the load from a quarter
- Resilience | Soak, drain a node, fail over the database | drain a node
- App points | Ask IBM in writing, with the inputs table | ask in writing

## 11 Close
BAR: Close
NARRATION:
To sum up, size the workload and not the hardware. Show every step of the arithmetic, so anyone can check it, and prove it with a load test before go-live. The guide works the small, medium and large estates end to end, and the article on the topic page at scaitechs.com has the full detail. The video on choosing the right platform covers the decision that comes before sizing.
This video is general information only, not professional advice. SCAITECHS LTD accepts no responsibility for errors, calculations, information or advice. All companies, people, sites and figures in the examples are synthetic. Per-pod capacities and disk caps are planning values to confirm for your release. The presenter and the voice are AI-generated.
SCREEN: cards
HEADING: Three takeaways
- Workload first | Size the workload and not the hardware | size the workload and not the hardware
- Show the arithmetic | Every step visible and checkable | Show every step of the arithmetic
- Prove it | Load test before go-live | prove it with a load test

## SHORT
HOOK: Six servers tells you what was bought, not what's needed.
NARRATION:
When teams size Maximo Application Suite 9.2 on Azure, the most common mistake is to copy the old servers. Size the workload instead, and show every step of the arithmetic.
Here is a synthetic medium estate. Forty premium users, nine hundred base users and just over a thousand limited users, multiplied by their peak shares, give five hundred concurrent users. Check that with Little's law: a thousand logins in the peak hour, at half an hour each, gives five hundred again.
Mobile adds sixty equivalent users. At fifty users per pod, the user interface bundle needs twelve pods plus a spare. Add cron, integration, reports and one stand-alone JMS server, and you have twenty pods. With the suite's own components and thirty per cent headroom, that is just over seventy cores, which fits nine D16s_v5 workers across three zones.
Now the question most designs skip. Surviving one node and surviving a whole zone are different promises. For the medium estate, three nodes per zone pass the zone test. For a larger synthetic estate, nine bigger nodes survive one node but lose all their headroom when a zone goes dark.
On the database, memory picks the size. DB2 needs a hundred and fifty-two gig, so the virtual machine needs about a hundred and seventy-nine, which rules out the E20s_v5 and picks the E32s_v5. Data capacity is computed once and rounded up once, landing on 1,348 gig.
Then prove it with a load test before go-live: step the load up to a hundred and twenty-five per cent of the peak, run an eight-hour soak, drain a node and fail over the database. In one synthetic utility, that test found nine-second responses at half past seven, because mobile load had never been turned into pods. The article on the topic page at scaitechs.com has the full detail, and every company and figure in it is synthetic.
SCREEN: flow
HEADING: Sizing in four steps
- Users | 500 concurrent, checked with Little's law | five hundred concurrent users
- Pods and nodes | 20 pods on nine workers | you have twenty pods
- Zone test | One node and one zone are different promises | different promises

## REEL
HOOK: Nine nodes survive one node failing, but not always a whole zone.
NARRATION:
Most Azure designs for Maximo Application Suite 9.2 promise high availability, but which failure are you promising to survive? Losing one node is not the same as losing a whole zone. If a zone fails, the other two must carry the full load. In one synthetic example, nine nodes passed every check until a planned zone test, when response times doubled at the simulated peak. The fix was a runbook to scale down report and cron pods, and twelve nodes in the next budget. Decide which promise you're making, and write it down.
SCREEN: check
HEADING: One node or one zone?
- Zone loss | The other two must carry the full load | carry the full load
- Write it down | Decide which promise you are making | Decide which promise you're making

## PRONUNCIATION
TERM | spoken as
SCAITECHS | Sky Tecks
scaitechs.com | Sky Tecks dot com
Maximo Application Suite 9.2 | Maximo Application Suite nine point two
IBM Maximo 7.6.1.2 | I B M Maximo seven point six point one point two
DB2 | D B two
ORACLE | ORR-uh-kul
SQL SERVER | sequel server
Azure SQL | Azure sequel
JMS | J M S
REST | rest
IOPS | eye ops
D16s_v5 | D sixteen S, version five
E20s_v5 | E twenty S, version five
E32s_v5 | E thirty-two S, version five
Esv5 | E S version five
GiB | gig
1,348 | one thousand three hundred and forty-eight
297 | two hundred and ninety-seven
68 | sixty-eight
MongoDB | Mongo D B
Guide 08 v2.1 | guide oh eight, version two point one

## CHANGES
- Converted to R01 format: eleven chapters with BAR, NARRATION, QUESTION lines and one SCREEN each; SHORT and REEL added.
- Removed the subscriber workbook download promise (R13); the close now points to the article on the topic page at scaitechs.com.
- Figures kept exactly as Guide 08 v2.1: medium data 1,348 GiB (round up once), small data 297 GiB, medium temporary space 68 GiB at 1,000 IOPS; now spoken in a new chapter 07.
- Gemini claim that Standard_E20s_v5 does not exist rejected: Microsoft's Esv5 series page lists it with 20 vCPU and 160 GiB; the narration now says so explicitly.
- Lengthened from about 1,500 to 1,949 spoken words using Guide 08 v2.1 sections 6A.6 and 6B.3: the DB2 memory comparison, the rounding rule, data IOPS and throughput, log and archive sizes, and a new chapter on headroom versus growth (year-three zone-tolerance date).
- The synthetic transport-operator and app-point timeout anecdotes were dropped to make room; arithmetic unchanged.
- No MxLoader or third-party tool is mentioned, so no tool credit is needed.
- Close now carries the full disclaimer; stand-alone one to four word sentences removed.
