# Episode 9 content: Sizing Maximo Application Suite 9.2 on AWS (remake v2.0, presenter-free narration).
# Source: Guide 09 "Sizing Maximo Application Suite 9.2 on AWS" v2.0 (scaitechs.com, Guides); long-video script v2.0.
# Narration = captions. One synthetic medium estate throughout; illustrative planning figures only, not IBM sizing figures; no prices.
from series_mas92_extra import add_disclaimer, ep_meta, title_sec, end_sec

EP = ep_meta(9, "Guide 09 'Sizing Maximo Application Suite 9.2 on AWS' v2.0 (scaitechs.com, Guides)", version="2.0", narration="2.0")
EP["date"] = "20 December 2026"
EP["sections"] = [
 title_sec(9),

 {"id": "01", "chapter": "Why Sizing Goes Wrong", "bar": "Why sizing goes wrong", "narration":
  "Most sizing mistakes are made in the first fortnight. Someone copies the number of named users from a licence report, "
  "multiplies it by a rule of thumb, and turns it into a node count before anyone has looked at what the system actually does. "
  "The result is either a cluster twice the size it needs to be, or a database that runs out of I/O on the first month-end. "
  "Today we follow one synthetic estate from measurement to nodes, database and storage, and we show every multiplication on screen. "
  "A question we often hear: can't I just use IBM's sizing figures and be done? "
  "Use them, but feed them the right input. IBM's own figures are published for reference only, "
  "and they only work if you start from peak concurrent users measured on your own system.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "cards", "heading": "Two ways sizing goes wrong", "end": "A question we often hear", "items": [
       {"t": "Named users × rule of thumb", "b": "A node count before any measurement", "s": "red", "at": "copies the number of named users"},
       {"t": "Twice the size it needs", "b": "Half the nodes idle", "s": "amber", "at": "a cluster twice the size"},
       {"t": "Out of I/O on the first close", "b": "Database gauge in the red at month-end", "s": "red", "at": "runs out of I/O"}]},
     {"kind": "cards", "heading": "A question we often hear", "start": "A question we often hear", "cols": 2, "items": [
       {"t": "\u201cCan't I just use IBM's sizing figures?\u201d", "b": "", "s": "navy", "at": "can't I just use IBM's sizing figures"},
       {"t": "Yes, with the right input", "b": "Reference only; start from measured peak concurrent users", "s": "green", "at": "feed them the right input"}]}]}},

 {"id": "02", "chapter": "Measure Before You Size", "bar": "Measure first", "narration":
  "A baseline is a set of measurements taken over a defined window. Three rules make it useful. "
  "Capture a full business cycle, a month at least, including month-end. "
  "Capture at one to fifteen minute intervals, because hourly averages hide the bursts that cause time-outs. "
  "And label every peak with its business cause, or you will size the wrong tier. "
  "Each measurement drives one part of the design. Concurrent users drive the user interface pods. "
  "Cron, integration and report activity drive their own bundles. Database CPU, memory and I/O drive the instance class and storage. "
  "Here is the estate we'll size: six hundred peak concurrent users, thirty per cent of them heavy users in work orders and scheduling, on a DB2 database. "
  "Every number on this card was measured, not assumed.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "check", "heading": "Three rules for a useful baseline", "end": "Each measurement drives", "items": [
       {"t": "A full business cycle, including month-end", "at": "Capture a full business cycle"},
       {"t": "1 to 15 minute intervals, not hourly averages", "at": "one to fifteen minute intervals"},
       {"t": "Every peak labelled with its business cause", "at": "label every peak"}]},
     {"kind": "flow", "heading": "Each measurement drives one part", "start": "Each measurement drives", "end": "Here is the estate", "nodes": [
       {"t": "Peak concurrent users", "b": "ui bundle; heavy share sets users per pod", "s": "blue", "at": "Concurrent users drive"},
       {"t": "Cron, integration, reports", "b": "cron, mea and report bundles", "at": "Cron, integration and report activity"},
       {"t": "Database CPU, memory, I/O", "b": "Instance class and storage", "at": "Database CPU, memory and I/O"}]},
     {"kind": "cards", "heading": "Synthetic medium estate (measured)", "start": "Here is the estate", "cols": 3, "items": [
       {"t": "600 peak concurrent users", "b": "95th percentile", "s": "blue", "at": "six hundred peak concurrent users"},
       {"t": "30% heavy users", "b": "Work orders and scheduling", "s": "amber", "at": "thirty per cent of them heavy"},
       {"t": "DB2 host", "b": "16 vCPU at 55% · 64 GiB in use", "at": "on a DB2 database"},
       {"t": "Extra bundles", "b": "cron 2 · mea 2 · report 2 · standalonejms 1"},
       {"t": "Data and indexes", "b": "900 GiB"},
       {"t": "Peak I/O", "b": "6,000 IOPS · 180 MiB/s", "s": "green", "at": "measured, not assumed"}],
      "note": "Synthetic estate. Illustrative figures."}]}},

 {"id": "03", "chapter": "Sizing Each Manage Bundle", "bar": "Manage bundles", "narration":
  "Maximo Manage lets you split the work into server bundles: user interface, cron, integration, reports and a stand-alone message server. "
  "Size each one from its own measurement, not from one blended number. The all-in-one bundle is for development and small test environments. "
  "For the user interface, IBM's performance team publishes reference ranges of fifty to seventy-five users per pod for a standard workload, "
  "and thirty to forty for heavy work order or scheduler use. We plan with the mid-points: sixty and thirty-five. "
  "Four hundred and twenty standard users need seven pods. A hundred and eighty heavy users need just over five. "
  "Twelve point one four rounds up to thirteen, and ten per cent spare rounds up to two. Fifteen user interface pods. "
  "A question we often hear: fifteen pods for six hundred users? That sounds like a lot. "
  "Heavy users are the reason. Thirty per cent of the users take almost half the pods. "
  "Measure that share honestly; it moves the answer more than any other input. "
  "Add the other bundles from their own baselines, two cron, two integration, two report and one message server, and the estate runs twenty-two Manage pods.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "cards", "heading": "Manage server bundles", "end": "For the user interface", "cols": 3, "items": [
       {"t": "ui", "b": "User interface", "s": "blue", "at": "server bundles"},
       {"t": "cron", "b": "Scheduled tasks"},
       {"t": "mea", "b": "Integration"},
       {"t": "report", "b": "Reports"},
       {"t": "standalonejms", "b": "Message server", "at": "stand-alone message server"},
       {"t": "all", "b": "Development and small test only", "s": "amber", "at": "all-in-one bundle"}]},
     {"kind": "check", "heading": "Worked calculation: ui pods", "start": "For the user interface", "end": "A question we often hear", "items": [
       {"t": "Rule: standard ÷ 60 + heavy ÷ 35, round up, + 10% spare", "s": "navy", "at": "We plan with the mid-points"},
       {"t": "600 × 70% = 420 standard; 420 ÷ 60 = 7.00 pods", "at": "Four hundred and twenty standard users"},
       {"t": "600 × 30% = 180 heavy; 180 ÷ 35 = 5.14 pods", "at": "A hundred and eighty heavy users"},
       {"t": "7.00 + 5.14 = 12.14 → 13; spare 13 × 10% = 1.3 → 2", "at": "Twelve point one four"},
       {"t": "ui replicas = 13 + 2 = 15", "s": "blue", "at": "Fifteen user interface pods"}]},
     {"kind": "cards", "heading": "A question we often hear", "start": "A question we often hear", "cols": 3, "items": [
       {"t": "\u201cFifteen pods for six hundred users?\u201d", "b": "", "s": "navy", "at": "fifteen pods for six hundred users"},
       {"t": "Heavy users are the reason", "b": "30% of users take almost half the pods", "s": "amber", "at": "Heavy users are the reason"},
       {"t": "22 Manage pods", "b": "15 ui + 2 cron + 2 mea + 2 report + 1 standalonejms", "s": "blue", "at": "twenty-two Manage pods"}]}]}},

 {"id": "04", "chapter": "From Pods to Worker Nodes", "bar": "Pods to worker nodes", "narration":
  "The pods run on Red Hat OpenShift Service on AWS, ROSA for short. Pods are placed on worker nodes by their requests, "
  "so we plan each Manage pod at two virtual CPUs and eight gigabytes, close to what it really uses in steady state. "
  "Twenty-two pods ask for forty-four virtual CPUs and a hundred and seventy-six gigabytes. "
  "Then add the foundation: the suite core, MongoDB, the licensing service, and the OpenShift platform components that run on workers when the control plane is hosted. "
  "That brings us to fifty-six and two hundred and twenty-four. Only about ninety per cent of a node can be allocated, "
  "and we plan to run at seventy per cent of that, so we divide by nought point six three. "
  "On m6i.4xlarge nodes, sixteen virtual CPUs and sixty-four gigabytes each, both CPU and memory give five point five six, so six nodes, plus one spare. "
  "Seven worker nodes. Notice that CPU and memory agree exactly. That's what happens when the pod ratio, one to four, matches the node family ratio. "
  "Mismatch them and you pay for capacity nobody can use. "
  "A question we often hear: can I let the autoscaler deal with peaks instead? "
  "Not for user interface pods. Manage sessions are stateful, and scaling in disconnects users. "
  "Treat replicas as a planned setting, and use node autoscaling only to give room for planned changes and failures.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "check", "heading": "Worked calculation: requests to gross capacity", "end": "On m6i.4xlarge nodes", "items": [
       {"t": "ROSA with hosted control planes; each Manage pod planned at 2 vCPU, 8 GiB", "s": "navy", "at": "ROSA for short"},
       {"t": "Manage requests: 22 × 2 = 44 vCPU; 22 × 8 = 176 GiB", "at": "Twenty-two pods ask for"},
       {"t": "Foundation: + 12 vCPU; + 48 GiB (suite core, MongoDB, licensing, platform)", "at": "Then add the foundation"},
       {"t": "Total requests: 56 vCPU; 224 GiB", "s": "blue", "at": "fifty-six and two hundred and twenty-four"},
       {"t": "÷ (0.9 allocatable × 0.7 target) = ÷ 0.63 → 88.89 vCPU; 355.56 GiB", "at": "divide by nought point six three"}]},
     {"kind": "check", "heading": "Worked calculation: worker nodes", "start": "On m6i.4xlarge nodes", "end": "A question we often hear", "items": [
       {"t": "Node: m6i.4xlarge = 16 vCPU, 64 GiB (1 : 4, like the pods)", "s": "navy", "at": "sixty-four gigabytes each"},
       {"t": "CPU: 88.89 ÷ 16 = 5.56 → 6 nodes", "at": "both CPU and memory give"},
       {"t": "Memory: 355.56 ÷ 64 = 5.56 → 6 nodes", "at": "so six nodes"},
       {"t": "Plus 1 spare = 7 worker nodes", "s": "blue", "at": "Seven worker nodes"},
       {"t": "r6i, r7i (1 : 8) suit in-cluster DB2 and MongoDB, not Manage bundles", "s": "amber", "at": "Mismatch them"}]},
     {"kind": "cards", "heading": "A question we often hear", "start": "A question we often hear", "cols": 3, "items": [
       {"t": "\u201cCan the autoscaler handle peaks?\u201d", "b": "", "s": "navy", "at": "can I let the autoscaler"},
       {"t": "Not for ui pods", "b": "Stateful sessions; scaling in disconnects users", "s": "red", "at": "Not for user interface pods"},
       {"t": "Replicas are planned", "b": "Node autoscaling only for changes and failures", "s": "green", "at": "Treat replicas as a planned setting"}]}]}},

 {"id": "05", "chapter": "Losing a Zone, Keeping the Service", "bar": "Losing a zone", "narration":
  "One spare node protects you from losing one node. It doesn't protect you from losing an Availability Zone. That needs a second check. "
  "Spread the seven nodes three, two and two. Remove the biggest zone. Four nodes remain: sixty-four virtual CPUs and two hundred and fifty-six gigabytes. "
  "A zone failure is a short, accepted period of high load, so we drop the seventy per cent target and only divide by nought point nine. "
  "We need sixty-two point two and two hundred and forty-eight point nine. It passes, by two virtual CPUs. "
  "In one synthetic example, a team ran exactly three nodes at ninety-two per cent of requests. "
  "During an OpenShift upgrade the first node drained, the new node arrived in the wrong zone, pods stayed pending, and the maintenance window ran out. "
  "The fix was two nodes per zone, planned at seventy per cent.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "cards", "heading": "Zone-loss check", "end": "In one synthetic example", "cols": 3, "items": [
       {"t": "Zones: 3 + 2 + 2 nodes", "b": "Seven nodes spread", "at": "three, two and two"},
       {"t": "Zone A lost", "b": "The biggest zone, 3 nodes", "s": "red", "at": "Remove the biggest zone"},
       {"t": "Left: 4 × (16 vCPU, 64 GiB)", "b": "64 vCPU · 256 GiB", "at": "Four nodes remain"},
       {"t": "Need: requests ÷ 0.9", "b": "62.2 vCPU · 248.9 GiB", "s": "amber", "at": "only divide by nought point nine"},
       {"t": "Pass, narrowly", "b": "2 vCPU and 7 GiB to spare", "s": "green", "at": "It passes"}]},
     {"kind": "cards", "heading": "Synthetic scenario: a transport operator", "start": "In one synthetic example", "cols": 3, "items": [
       {"t": "Three nodes at 92%", "b": "One per zone", "s": "amber", "at": "three nodes at ninety-two per cent"},
       {"t": "Upgrade stalls", "b": "Pods pending; window runs out", "s": "red", "at": "pods stayed pending"},
       {"t": "Fix", "b": "Two nodes per zone, planned at 70%", "s": "green", "at": "The fix was two nodes per zone"}],
      "note": "Synthetic scenario."}]}},

 {"id": "06", "chapter": "Sizing the DB2 Database", "bar": "Sizing DB2", "narration":
  "The database method is the same for every engine. Measured use, times a safety factor of one point two, times growth. "
  "We assume ten per cent growth a year for three years: one point three three one. "
  "Sixteen virtual CPUs at fifty-five per cent is eight point eight busy. With safety and growth, fourteen. "
  "Memory in use of sixty-four gigabytes becomes a hundred and nine point seven once we leave thirty per cent for the operating system and agents. "
  "r6i.4xlarge covers both. Storage grows to fifteen hundred and fifty-eight gigabytes, and peak I/O to about ten thousand four hundred IOPS. "
  "A question we often hear: so that's the database done? "
  "Not quite. On Amazon RDS for DB2 Standard Edition, r6i.4xlarge is the largest class on offer in that family. "
  "This estate lands exactly on the ceiling. Any further growth means a newer class or a different edition, and that's a licence conversation. "
  "Find it at sizing time, not at the first capacity alarm. "
  "And note that IBM's support for Amazon RDS for DB2 as the Manage database is still to be confirmed in writing for your release.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "check", "heading": "Worked calculation: DB2 database", "end": "A question we often hear", "items": [
       {"t": "Growth: 10% a year for 3 years = 1.1³ = 1.331", "s": "navy", "at": "one point three three one"},
       {"t": "vCPU: 16 × 0.55 = 8.80 → × 1.2 = 10.56 → × 1.331 = 14.06 vCPU", "at": "eight point eight busy"},
       {"t": "Memory: 64 × 1.2 = 76.8 → ÷ 0.7 = 109.7 GiB", "at": "a hundred and nine point seven"},
       {"t": "Class: db.r6i.4xlarge = 16 vCPU, 128 GiB → covers both", "s": "blue", "at": "covers both"},
       {"t": "Storage: 900 × 1.331 × 1.3 = 1,558 GiB · 10,382 IOPS · 312 MiB/s", "at": "Storage grows to"}]},
     {"kind": "cards", "heading": "A question we often hear", "start": "A question we often hear", "cols": 3, "items": [
       {"t": "\u201cSo that's the database done?\u201d", "b": "", "s": "navy", "at": "so that's the database done"},
       {"t": "Amazon RDS for DB2 Standard Edition", "b": "Largest db.r6i class is 4xlarge: this estate is on the ceiling", "s": "red", "at": "lands exactly on the ceiling"},
       {"t": "Options when growth arrives", "b": "db.r7i (Standard, up to 8xlarge) or Advanced Edition (licence change)", "s": "amber", "at": "a newer class or a different edition"},
       {"t": "Find it at sizing time", "b": "Not at the first capacity alarm", "s": "green", "at": "Find it at sizing time"},
       {"t": "To confirm for your release", "b": "IBM support for Amazon RDS for DB2 as the Manage database", "s": "amber", "at": "still to be confirmed in writing"}]}]}},

 {"id": "07", "chapter": "Storage Thresholds That Bite", "bar": "Storage thresholds", "narration":
  "Storage on AWS has thresholds, and they differ by engine. On Amazon RDS for DB2, gp3 gives three thousand IOPS below four hundred gigabytes, "
  "and twelve thousand from four hundred upwards. "
  "In a synthetic example, a team allocated three hundred and fifty gigabytes to keep a margin. "
  "On the first month-end, cron and close reports ran together and screens took half a minute. "
  "The volume sat flat at three thousand IOPS. Moving to four hundred and fifty fixed it. "
  "Size I/O to the peak window, and know the threshold for your engine. "
  "There's a second ceiling: the instance itself. Every class has its own storage bandwidth limit, and small classes only reach their maximum in short bursts. "
  "Size month-end against the baseline figure. Our estate needs about three hundred and twelve megabytes a second, comfortably inside the r6i.4xlarge baseline. "
  "For attachments, use Amazon EFS with elastic throughput and a regional file system. "
  "Bursting mode can run out of credits during a bulk load. And never put database files on EFS.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "cards", "heading": "Amazon RDS for DB2: gp3 baseline steps", "end": "There's a second ceiling", "cols": 3, "items": [
       {"t": "Below 400 GiB", "b": "3,000 IOPS · 125 MiB/s", "s": "amber", "at": "three thousand IOPS below four hundred"},
       {"t": "400 GiB and above", "b": "12,000 IOPS · 500 MiB/s", "s": "green", "at": "twelve thousand from four hundred"},
       {"t": "Synthetic: 350 GiB allocated", "b": "First month-end: screens take 20 to 30 seconds", "s": "red", "at": "three hundred and fifty gigabytes"},
       {"t": "Flat at 3,000 IOPS", "b": "Cron and close reports together", "s": "red", "at": "The volume sat flat"},
       {"t": "Fix: 450 GiB", "b": "12,000 IOPS baseline", "s": "green", "at": "Moving to four hundred and fifty"},
       {"t": "Size to the peak window", "b": "Know your engine's threshold", "s": "navy", "at": "Size I/O to the peak window"}],
      "note": "Synthetic scenario."},
     {"kind": "cards", "heading": "Instance ceiling and shared storage", "start": "There's a second ceiling", "cols": 2, "items": [
       {"t": "r6i.2xlarge", "b": "EBS baseline 312.5 MB/s, 12,000 IOPS", "s": "amber", "at": "its own storage bandwidth limit"},
       {"t": "r6i.4xlarge", "b": "625 MB/s, 20,000 IOPS: covers 312 MiB/s, 10,382 IOPS", "s": "green", "at": "comfortably inside"},
       {"t": "Attachments: Amazon EFS", "b": "800 + 15 × 36 = 1,340 GiB · Regional · Elastic throughput", "s": "blue", "at": "For attachments"},
       {"t": "Never on EFS", "b": "Database data or active logs", "s": "red", "at": "never put database files"}]}]}},

 {"id": "08", "chapter": "Non-Production and Growth", "bar": "Non-production and growth", "narration":
  "Non-production is often a third to a half of the bill, because it gets copied from production. Size each environment for its purpose instead. "
  "Development, test and user acceptance together come to six nodes, against seven in production. "
  "Sharing one MongoDB and one licensing service across the three, if IBM's support statement allows it, brings that to five. "
  "Scaling the pools down outside working hours cuts node hours by about seventy per cent. "
  "Now growth. At eight per cent more users a year, six hundred becomes seven hundred and fifty-six in year three. "
  "Rerun the same steps and the cluster needs an eighth node. "
  "A question we often hear: then why not build eight nodes now, to be safe? "
  "Because adding a node takes minutes, and changing a database class means a failover. "
  "Grow what is hard to change; measure what is easy to change. "
  "Size the database for three years, size the cluster for today plus margin, and write down the year each component reaches its limit. "
  "Apply each headroom layer once: utilisation target, spare node, safety factor and growth. "
  "Stack them twice and the cluster ends up thirty to fifty per cent too big.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "check", "heading": "Non-production: one shared cluster", "end": "Now growth", "items": [
       {"t": "Manage: 3 + 8 + 14 = 25 vCPU; 12 + 32 + 56 = 100 GiB", "at": "Development, test and user acceptance"},
       {"t": "Foundation (three instances plus platform): 22 vCPU; 88 GiB", "at": "come to six nodes"},
       {"t": "47 vCPU; 188 GiB → ÷ 0.63 = 74.6; 298.4 → 5 + 1 spare = 6 nodes", "s": "blue", "at": "against seven in production"},
       {"t": "Shared MongoDB and licensing (to confirm for your release): 5 nodes", "s": "amber", "at": "brings that to five"},
       {"t": "Scale down outside working hours: about 70% fewer node hours", "at": "Scaling the pools down"}]},
     {"kind": "check", "heading": "Growth: year three", "start": "Now growth", "end": "A question we often hear", "items": [
       {"t": "Users: 600 × 1.08³ = 756", "at": "seven hundred and fifty-six"},
       {"t": "ui: 529.2 ÷ 60 + 226.8 ÷ 35 = 15.30 → 16, + 2 spare = 18", "at": "Rerun the same steps"},
       {"t": "Manage pods 18 + 7 = 25 → 62 vCPU, 248 GiB requests", "at": "the cluster needs"},
       {"t": "Gross 98.4 vCPU ÷ 16 = 6.15 → 7 + 1 spare = 8 nodes", "s": "blue", "at": "an eighth node"}]},
     {"kind": "cards", "heading": "A question we often hear", "start": "A question we often hear", "cols": 2, "items": [
       {"t": "\u201cWhy not build eight nodes now?\u201d", "b": "", "s": "navy", "at": "why not build eight nodes now"},
       {"t": "Grow what is hard to change", "b": "Database for three years; cluster for today plus margin", "s": "green", "at": "Grow what is hard to change"},
       {"t": "Record each limit", "b": "The year each component reaches it", "s": "blue", "at": "write down the year"},
       {"t": "Each headroom layer once", "b": "Stacked twice: 30 to 50% too big", "s": "red", "at": "Apply each headroom layer once"}]}]}},

 {"id": "09", "chapter": "Close", "bar": "Takeaways", "narration":
  "Measure concurrency, not licences. Do the arithmetic per bundle, per node and per zone. "
  "And record every ceiling with the year you expect to reach it.",
  "visual": {"kind": "cards", "heading": "Three takeaways", "cols": 3, "items": [
     {"t": "Measure concurrency, not licences", "b": "7 × m6i.4xlarge", "s": "blue", "at": "Measure concurrency, not licences"},
     {"t": "Per bundle, per node, per zone", "b": "db.r6i.4xlarge · 1,558 GiB gp3 · Multi-AZ", "s": "navy", "at": "per bundle, per node and per zone"},
     {"t": "Record every ceiling", "b": "EFS Regional, Elastic", "s": "green", "at": "record every ceiling"}],
   "note": "Synthetic estate. Illustrative figures, not IBM sizing figures."}},

 end_sec("10", 9,
  "The full guide, with three estates sized end to end and the arithmetic for each, is on the SCAITECHS website. "
  "Subscribers can download the sizing workbook from the members' area. "
  "Next in the series: pre-migration discovery, before you move to Maximo Application Suite 9.2. "
  "Thanks for watching. The voice in this video is AI-generated. "
  "Examples and figures are synthetic; always validate with the vendor's documentation and your own load testing.",
  title="Sizing Maximo Application Suite 9.2 on AWS"),
]
EP["sections"][-1]["visual"]["next"] = "Episode 10: Pre-Migration Discovery"
add_disclaimer(EP)
