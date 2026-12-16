# Episode 9 content: Sizing Maximo Application Suite 9.2 on AWS.
# Source of truth: Guide09_AWS_Sizing_Resources_Maximo_MAS92 v1.1 (scaitechs.com, Guides).
# Narration = captions. Items the guide marks "to be confirmed" are left out or phrased as "confirm with IBM".
from series_mas92_extra import add_disclaimer, ep_meta, title_sec, end_sec, fits_visual

EP = ep_meta(9, "Guide 09 'Sizing Maximo Application Suite 9.2 on AWS' v1.1 (scaitechs.com, Guides)", version="1.3", narration="1.2")
EP["sections"] = [
 title_sec(9),

 {"id": "01", "chapter": "Hook", "narration":
  "Here is a common sizing mistake: counting named users instead of measuring concurrency. "
  "It can make a cluster two to three times too large, or leave it too small at the peak. "
  "This final episode applies the measure, translate and measure again method to AWS, with real AWS limits that change the answer.",
  "visual": {"kind": "cards", "heading": "Measure concurrency, not licences", "items": [
     {"t": "Named users", "b": "The wrong input", "s": "red", "at": "counting named users"},
     {"t": "Two to three times off", "b": "Too large, or too small at peak", "s": "amber", "at": "two to three times too large"},
     {"t": "AWS limits matter", "b": "They change the answer", "s": "navy", "at": "real AWS limits"}]}},

 {"id": "02", "chapter": "Where This Episode Fits", "bar": "Where it fits", "narration":
  "Here is where this episode fits. On the left is on-premises Maximo 7.6, whose workload we measure. "
  "In the middle is the migration path, where resources are sized, tested and right-sized. On the right is Maximo Application Suite 9.2 on AWS. "
  "This episode covers sizing the cluster and the database on AWS.",
  "visual": fits_visual(1, "This episode: sizing on AWS", "Hosting model · IBM reference figures · machine pools · storage · Amazon RDS · right-sizing",
                        "On the left is on-premises Maximo 7.6", "In the middle is the migration path", "On the right is Maximo Application Suite 9.2", "This episode covers sizing")},

 {"id": "03", "chapter": "Starting Point and Hosting", "bar": "Hosting on AWS", "narration":
  "First, the starting point. The source must be Maximo 7.6.0.10, 7.6.1.2 or 7.6.1.3, and the database engine stays the same through the upgrade. "
  "AWS describes three ways to run the suite: the IBM-managed service, a dedicated IBM-managed option, and customer-hosted. "
  "For the customer-hosted route, the sizing depends on the OpenShift model. "
  "With ROSA hosted control planes, the control plane lives in a Red Hat account, but routers, registry and monitoring run on your worker nodes. That overhead must be added to the workers. "
  "ROSA classic keeps the control plane and infrastructure nodes in your account, with seven or nine instances at minimum. "
  "Self-managed OpenShift on EC2 is the third option. Whichever you choose, get IBM's confirmation for the model in writing.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "cards", "heading": "The starting point", "end": "For the customer-hosted route", "cols": 2, "items": [
       {"t": "Supported source, same engine", "b": "7.6.0.10 · 7.6.1.2 · 7.6.1.3", "s": "amber", "at": "The source must be"},
       {"t": "Three ways on AWS", "b": "IBM-managed · dedicated · customer-hosted", "at": "AWS describes three ways"}]},
     {"kind": "cards", "heading": "Customer-hosted OpenShift models", "start": "For the customer-hosted route", "cols": 3, "items": [
       {"t": "ROSA hosted control planes", "b": "Platform components on your workers: add the overhead", "s": "amber", "at": "With ROSA hosted control planes"},
       {"t": "ROSA classic", "b": "Seven or nine instances minimum", "at": "ROSA classic keeps"},
       {"t": "Self-managed on EC2", "b": "Your control plane", "at": "Self-managed OpenShift on EC2"}],
      "note": "Confirm the chosen model with IBM in writing"}]}},

 {"id": "04", "chapter": "Measure Before You Size", "bar": "Measure first", "narration":
  "Start the baseline as soon as the project is approved. It is cheap, and every later decision depends on it. "
  "Cover a full business cycle, at one to fifteen minute granularity. "
  "Measure peak concurrent users, and the share of heavy users, such as planners working in complex work orders or scheduling. "
  "Measure cron, escalation, integration and report workloads separately. "
  "Capture each JVM's live set after garbage collection, and its thread pool use. "
  "On the database, capture CPU, memory, I/O, throughput, latency and the top SQL statements, using each engine's own tools.",
  "visual": {"kind": "check", "heading": "Build the baseline", "items": [
     {"t": "Start as soon as the project is approved", "at": "Start the baseline"},
     {"t": "A full business cycle, 1 to 15 minute granularity", "at": "Cover a full business cycle"},
     {"t": "Peak concurrency and heavy-user share", "at": "Measure peak concurrent users"},
     {"t": "Cron, escalation, integration, reports separately", "at": "Measure cron, escalation"},
     {"t": "JVM live set and thread pools", "at": "Capture each JVM's live set"},
     {"t": "Database CPU, memory, I/O, latency, top SQL", "at": "On the database, capture"}]}},

 {"id": "05", "chapter": "IBM Reference Figures", "bar": "IBM reference figures", "narration":
  "IBM provides a sizing calculator, and its performance site publishes reference figures from a standard workload. "
  "IBM's reference figures are roughly 50 to 75 users per Manage user interface pod for a standard workload, and 30 to 40 for heavy work order or scheduling use. "
  "Each additional Manage pod requests one core and two gigabytes, with limits of six cores and ten gigabytes. "
  "Keep CPU and memory limit overcommit below 300 percent. Give each worker node at least 300 gigabytes of storage. "
  "And an in-cluster DB2 Warehouse needs at least about six cores and 18 gigabytes, on a dedicated worker, or use an external database. "
  "Treat these as a starting point to adjust with your own baseline, not a guarantee, and confirm with IBM that they still hold for 9.2.",
  "visual": {"kind": "cards", "heading": "IBM reference figures (standard workload)", "cols": 3, "items": [
     {"t": "50 to 75 users per pod", "b": "Standard workload", "s": "blue", "at": "roughly 50 to 75 users"},
     {"t": "30 to 40 per pod", "b": "Heavy work order or scheduling use", "s": "amber", "at": "30 to 40 for heavy"},
     {"t": "Per extra Manage pod", "b": "Request 1 core, 2 GB · limit 6 cores, 10 GB", "at": "Each additional Manage pod"},
     {"t": "Overcommit below 300%", "b": "CPU and memory limits", "at": "below 300 percent"},
     {"t": "300 GB per worker", "b": "Node storage", "at": "at least 300 gigabytes"},
     {"t": "In-cluster DB2 Warehouse", "b": "About 6 cores and 18 GB; dedicated worker", "at": "an in-cluster DB2 Warehouse"}],
     "note": "Reference values, not a guarantee; confirm for 9.2 with IBM"}},

 {"id": "06", "chapter": "Pods, Heap and Machine Pools", "bar": "Pods and machine pools", "narration":
  "A pod limit is not a heap size. The Manage pod memory limit also covers Liberty caches, compilation and the monitoring sidecar. "
  "A heap equal to the pod limit gets the pod killed under load, so keep the heap at about 60 percent of the limit, and verify with garbage collection logs. "
  "On ROSA, nodes are grouped into machine pools, and an instance type cannot be changed after the pool is created. "
  "Match the node family to the pod ratio. General purpose families, such as m6i, give one virtual CPU to four gigabytes, which suits Manage bundles. "
  "Memory-optimised families, such as r6i, give one to eight, which suits in-cluster DB2 and MongoDB. "
  "Compute-optimised families are rarely a good fit. And keep one spare node per pool, so an OpenShift upgrade can drain a node safely.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "cards", "heading": "A pod limit is not a heap size", "end": "On ROSA, nodes are grouped", "cols": 2, "items": [
       {"t": "The limit covers more", "b": "Liberty caches, compilation, monitoring sidecar", "s": "amber", "at": "also covers Liberty caches"},
       {"t": "Heap about 60% of limit", "b": "Verify with garbage collection logs", "s": "green", "at": "keep the heap at about 60 percent"}]},
     {"kind": "cards", "heading": "Machine pools on ROSA", "start": "On ROSA, nodes are grouped", "items": [
       {"t": "Fixed instance type", "b": "Per pool, at creation", "s": "amber", "at": "cannot be changed after the pool"},
       {"t": "m-family 1 : 4", "b": "Manage bundles", "s": "blue", "at": "General purpose families"},
       {"t": "r-family 1 : 8", "b": "In-cluster DB2 and MongoDB", "s": "blue", "at": "Memory-optimised families"},
       {"t": "One spare per pool", "b": "Safe node drains during upgrades", "s": "green", "at": "keep one spare node per pool"}]}]}},

 {"id": "07", "chapter": "Worked Example: The Cluster", "bar": "Cluster example", "narration":
  "The guide's worked example uses a synthetic water company at three sizes. "
  "The method: user interface pods equal concurrent users divided by 50, plus ten percent spare. Add the cron, integration, report and messaging pods. "
  "Multiply by the per-pod requests, add the foundation overhead, and divide by the usable capacity of each node. "
  "At about 100 users, that gives four m6i.4xlarge workers. At about 500 users, six m6i.4xlarge workers. "
  "At about 2,000 users, eight m6i.8xlarge workers. "
  "All three stay well under IBM's 300 percent overcommit guidance. "
  "The CPU and memory node counts come out equal, because the pod ratio matches the node family ratio. That is the effect you want.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "flow", "heading": "The cluster calculation", "end": "At about 100 users", "nodes": [
       {"t": "UI pods", "b": "Concurrent users ÷ 50, plus 10% spare", "at": "user interface pods equal"},
       {"t": "Other bundles", "b": "Cron, integration, report, messaging", "at": "Add the cron, integration"},
       {"t": "Requests", "b": "Pods × per-pod requests", "at": "Multiply by the per-pod requests"},
       {"t": "Overhead and nodes", "b": "Add foundation; ÷ usable capacity", "s": "blue", "at": "add the foundation overhead"}]},
     {"kind": "cards", "heading": "Worked example: workers (synthetic)", "start": "At about 100 users", "items": [
       {"t": "~100 users", "b": "4 × m6i.4xlarge", "at": "At about 100 users"},
       {"t": "~500 users", "b": "6 × m6i.4xlarge", "at": "At about 500 users"},
       {"t": "~2,000 users", "b": "8 × m6i.8xlarge", "at": "At about 2,000 users"}],
      "note": "All well under 300% overcommit; CPU and memory node counts equal when ratios match"}]}},

 {"id": "08", "chapter": "Database Sizing on Amazon RDS", "bar": "Database sizing", "narration":
  "For the database, the method is the same for every engine. CPU is the on-premises virtual CPU times peak utilisation, times a 1.2 safety factor, times growth. "
  "Memory is the database memory in use, times 1.2, divided by 0.7. Storage and I/O get headroom and growth. "
  "Then check the instance class's own storage bandwidth, which can cap throughput below what the volume could deliver. "
  "Storage limits on Amazon RDS are engine-specific. With gp3, Oracle gets a 12,000 IOPS baseline from 200 gigabytes, and DB2 from 400 gigabytes. "
  "SQL Server gets a 3,000 IOPS baseline at any size, so provision its IOPS and throughput explicitly. "
  "In the worked example, the largest case is memory-driven, so the instance class moves up to db.r6i.12xlarge. "
  "And keep the latency between Manage and the database under 10 milliseconds for production.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "flow", "heading": "Database sizing method", "end": "Storage limits on Amazon RDS", "nodes": [
       {"t": "CPU", "b": "vCPU × peak × 1.2 × growth", "at": "CPU is the on-premises"},
       {"t": "Memory", "b": "In use × 1.2 ÷ 0.7", "at": "Memory is the database memory"},
       {"t": "Storage and I/O", "b": "Headroom and growth", "at": "Storage and I/O get headroom"},
       {"t": "Class bandwidth", "b": "Can cap the volume", "s": "amber", "at": "check the instance class"}]},
     {"kind": "cards", "heading": "Amazon RDS gp3 baselines differ by engine", "start": "Storage limits on Amazon RDS", "cols": 3, "items": [
       {"t": "Oracle", "b": "12,000 IOPS from 200 GB", "s": "green", "at": "Oracle gets a 12,000"},
       {"t": "DB2", "b": "12,000 IOPS from 400 GB", "s": "green", "at": "DB2 from 400"},
       {"t": "SQL Server", "b": "3,000 IOPS at any size: provision explicitly", "s": "amber", "at": "SQL Server gets a 3,000"},
       {"t": "Memory-driven class", "b": "Largest case: db.r6i.12xlarge", "at": "the largest case is memory-driven"},
       {"t": "Latency", "b": "Under 10 ms for production", "s": "navy", "at": "keep the latency between Manage"}]}]}},

 {"id": "09", "chapter": "Measure After You Move", "bar": "Measure after", "narration":
  "Plan to be wrong, then measure. Build the post-migration measurement plan before go-live, not after the first incident. "
  "Use OpenShift monitoring and Amazon CloudWatch Container Insights for the cluster, and Amazon RDS Database Insights with native tools for the database. "
  "Run load tests at peak, at one and a half times peak, and with failure scenarios. "
  "Agree service level objectives and alerts. "
  "And commit to savings plans or reserved instances only after one to three months of measured use.",
  "visual": {"kind": "flow", "heading": "Plan to be wrong, then measure", "nodes": [
     {"t": "Plan before go-live", "b": "Not after the first incident", "at": "Build the post-migration measurement plan"},
     {"t": "Observability", "b": "OpenShift · Container Insights · Database Insights", "at": "Use OpenShift monitoring"},
     {"t": "Load tests", "b": "Peak · 1.5 × peak · failures", "s": "blue", "at": "Run load tests at peak"},
     {"t": "Objectives and alerts", "b": "Agreed and live", "at": "Agree service level objectives"},
     {"t": "Commit later", "b": "After one to three months", "s": "green", "at": "commit to savings plans"}]}},

 {"id": "10", "chapter": "Top Risks", "narration":
  "The top risks on AWS: sizing from named users. A source version that was not stepped up to a supported level. "
  "Assuming a managed database service is supported by IBM. Hosted control plane overhead not counted on the workers. "
  "Heap set equal to the pod limit. Storage throughput or instance bandwidth set too low, giving a slow month-end. "
  "An integration backlog reprocessed after cutover, saturating the integration pods. "
  "And commitments bought before right-sizing.",
  "visual": {"kind": "cards", "heading": "Top risks", "cols": 4, "items": [
     {"t": "Named users", "b": "Measure concurrency", "s": "red", "at": "sizing from named users"},
     {"t": "Unsupported source", "b": "Fix-pack step first", "s": "amber", "at": "A source version"},
     {"t": "Assumed support", "b": "Written IBM confirmation", "s": "red", "at": "Assuming a managed database"},
     {"t": "Control plane overhead", "b": "Add it to workers", "s": "amber", "at": "Hosted control plane overhead"},
     {"t": "Heap equals limit", "b": "About 60% instead", "s": "red", "at": "Heap set equal"},
     {"t": "Throughput too low", "b": "Provision explicitly", "s": "amber", "at": "Storage throughput or instance bandwidth"},
     {"t": "Integration backlog", "b": "Clear or throttle queues", "s": "amber", "at": "An integration backlog"},
     {"t": "Early commitments", "b": "After right-sizing", "s": "amber", "at": "commitments bought before"}]}},

 {"id": "11", "chapter": "Checklist", "narration":
  "Two tips first. Keep the CPU to memory ratio of your pods aligned with the node family ratio, to avoid stranded capacity. "
  "And rehearse the upgrade on a production-sized copy at least twice, because the duration of the database upgrade step is itself a sizing input for the cutover window. "
  "Here is the final checklist. Source version and database engine confirmed against the compatibility report. "
  "IBM confirmation in writing for the ROSA model and the database service. Baseline covering a full business cycle. "
  "Sizing workbook completed with measured values. Machine pools, instance families and storage classes designed. "
  "Latency measured in the target network. Monitoring in place before load testing. "
  "And right-sizing reviews booked, with commitments deferred until after them.",
  "visual": {"kind": "check", "heading": "Checklist", "items": [
     {"t": "Source and engine checked in the SPCR", "at": "Source version and database engine"},
     {"t": "IBM confirmation: ROSA model and database", "at": "IBM confirmation in writing"},
     {"t": "Full business cycle baseline", "at": "Baseline covering"},
     {"t": "Workbook with measured values", "at": "Sizing workbook completed"},
     {"t": "Pools, families, storage classes", "at": "Machine pools, instance families"},
     {"t": "Latency measured in target network", "at": "Latency measured"},
     {"t": "Monitoring before load tests", "at": "Monitoring in place"},
     {"t": "Right-sizing reviews; commitments later", "at": "right-sizing reviews booked"}]}},

 end_sec("12", 9,
  "Read the full guide, with the sizing workbook and the database calculation, at www.scaitechs.com, in Guides. "
  "That completes the series. Watch it again from episode zero in the playlist, and subscribe for more. Thanks for watching.",
  title="Sizing Maximo Application Suite 9.2 on AWS"),
]
add_disclaimer(EP)
