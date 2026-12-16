# Episode 8 content: Sizing Maximo Application Suite 9.2 on Azure.
# Source of truth: Guide08_Azure_Sizing_Resources_Maximo_MAS92 v1.1 (scaitechs.com, Guides).
# Narration = captions. Items the guide marks "to be confirmed" are left out or phrased as "confirm with IBM".
from series_mas92_extra import add_disclaimer, ep_meta, title_sec, end_sec, fits_visual

EP = ep_meta(8, "Guide 08 'Sizing Maximo Application Suite 9.2 on Azure' v1.1 (scaitechs.com, Guides)", version="1.2", narration="1.1")
EP["sections"] = [
 title_sec(8),

 {"id": "01", "chapter": "Hook", "narration":
  "How big should the cluster be? The tempting answer is to copy the old hardware list. "
  "That leads to oversized clusters for small estates, and undersized ones where the old servers were already saturated. "
  "This episode shows a better way for Azure: measure the workload you have, translate it into pods, nodes and storage, then measure again after you move.",
  "visual": {"kind": "flow", "heading": "Measure, translate, measure again", "nodes": [
     {"t": "Not the hardware list", "b": "Over-sized or under-sized clusters", "s": "red", "at": "copy the old hardware list"},
     {"t": "Measure", "b": "The workload you have", "at": "measure the workload you have"},
     {"t": "Translate", "b": "Pods, nodes and storage", "s": "blue", "at": "translate it into pods"},
     {"t": "Measure again", "b": "After you move", "s": "green", "at": "measure again after you move"}]}},

 {"id": "02", "chapter": "Where This Episode Fits", "bar": "Where it fits", "narration":
  "Here is where this episode fits. On the left is on-premises Maximo 7.6, whose workload we measure. "
  "In the middle is the migration path, where resources are sized, tested and right-sized. On the right is Maximo Application Suite 9.2 on Azure. "
  "This episode covers sizing for Oracle, DB2 and SQL Server estates moving to Azure.",
  "visual": fits_visual(1, "This episode: sizing on Azure", "Baseline · server bundles · requests and limits · worker nodes · storage · database · right-sizing",
                        "On the left is on-premises Maximo 7.6", "In the middle is the migration path", "On the right is Maximo Application Suite 9.2", "This episode covers sizing")},

 {"id": "03", "chapter": "Starting Point", "narration":
  "Three facts set the starting point. The source must be Maximo 7.6.0.10, 7.6.1.2 or 7.6.1.3, so an older estate needs an intermediate step, which changes the baseline. "
  "The database platform cannot change during the upgrade, so the target engine is decided by the source engine. "
  "And the architecture changes. Maximo 7.6 ran as an EAR on WebSphere, usually split into user interface, cron, integration and report clusters. "
  "Manage 9.2 runs as server bundles on Red Hat OpenShift, each with its own pod count. "
  "On top sit components that did not exist before: Suite Core, the licensing service, MongoDB and the operators. They add a fixed overhead.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "cards", "heading": "The starting point", "end": "And the architecture changes", "cols": 2, "items": [
       {"t": "Supported source", "b": "7.6.0.10 · 7.6.1.2 · 7.6.1.3, or an intermediate step first", "s": "amber", "at": "The source must be"},
       {"t": "Same engine", "b": "The source decides the target engine", "s": "red", "at": "the target engine is decided"}]},
     {"kind": "cards", "heading": "Manage server bundles", "start": "And the architecture changes", "cols": 3, "items": [
       {"t": "ui", "b": "User interface", "s": "blue", "at": "Manage 9.2 runs as server bundles"},
       {"t": "cron", "b": "Background jobs and cron tasks", "s": "blue", "at": "Manage 9.2 runs as server bundles"},
       {"t": "mea", "b": "Integration and web services", "s": "blue", "at": "Manage 9.2 runs as server bundles"},
       {"t": "report", "b": "Reporting", "s": "blue", "at": "Manage 9.2 runs as server bundles"},
       {"t": "standalonejms", "b": "JMS servers for integration queues", "at": "Manage 9.2 runs as server bundles"},
       {"t": "Fixed overhead", "b": "Suite Core · licensing · MongoDB · operators", "s": "amber", "at": "They add a fixed overhead"}]}]}},

 {"id": "04", "chapter": "Measure Before You Size", "bar": "Measure first", "narration":
  "Measure for at least four weeks, and make sure the window includes the business peaks. "
  "Month-end close, Monday morning start of shift, large preventive maintenance runs, and integration bursts are typical. "
  "Capture concurrency, not licences. A simple job can count the rows in MAXSESSION every five minutes, and keep the history. "
  "Count cron tasks and escalations, integration messages per hour, report runs per hour, and the attachment volume and growth. "
  "On the application servers, capture heap after garbage collection, threads and CPU for each type of JVM. "
  "On the database, capture the engine's own baseline, the top 20 SQL statements, and 95th percentile I/O and latency.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "cards", "heading": "Capture window", "end": "Capture concurrency, not licences", "cols": 2, "items": [
       {"t": "At least four weeks", "b": "Including the peaks", "s": "navy", "at": "Measure for at least four weeks"},
       {"t": "Typical peaks", "b": "Month-end · Monday morning · PM runs · integration bursts", "s": "amber", "at": "Month-end close"}]},
     {"kind": "check", "heading": "What to capture", "start": "Capture concurrency, not licences", "items": [
       {"t": "Concurrent sessions every five minutes", "at": "count the rows in MAXSESSION"},
       {"t": "Cron, escalations, messages, report runs, attachments", "at": "Count cron tasks"},
       {"t": "Heap after GC, threads, CPU per JVM type", "at": "capture heap after garbage collection"},
       {"t": "Database baseline, top 20 SQL, 95th percentile I/O", "at": "capture the engine's own baseline"}]}]}},

 {"id": "05", "chapter": "From Workloads to Bundles", "bar": "Workloads to bundles", "narration":
  "Now map each measured workload to a bundle. User interface JVMs become the ui bundle, sized by peak concurrent users. "
  "Cron JVMs become the cron bundle, sized by cron tasks, escalations and preventive maintenance runs. "
  "Integration JVMs become the mea bundle, sized by messages per peak hour. "
  "Report JVMs become the report bundle, and the old messaging engine becomes the standalonejms bundle. "
  "IBM's performance guidance is to isolate these workloads on different bundles in production. "
  "Keep the all-in-one bundle for small or non-production environments. "
  "Users per ui pod is the most sensitive assumption in the whole exercise. "
  "IBM's performance team publishes reference figures of roughly 50 to 75 users per Manage user interface pod for a standard workload, and 30 to 40 for heavy work order or scheduling use. Confirm they still hold for 9.2. "
  "Start from the users per user interface JVM you measured on premises, and validate with a load test.",
  "visual": {"kind": "window", "title": "Mapping workloads to server bundles", "rows": [
     {"t": "UI cluster JVMs  →  ui", "b": "Peak concurrent users ÷ users per pod, plus spare", "at": "User interface JVMs become the ui bundle"},
     {"t": "Cron cluster JVMs  →  cron", "b": "Cron tasks, escalations, PM generation", "at": "Cron JVMs become"},
     {"t": "Integration JVMs  →  mea", "b": "Messages per peak hour, web service calls", "at": "Integration JVMs become"},
     {"t": "Report JVMs  →  report;  SIB  →  standalonejms", "b": "Report runs per hour; queue depth and throughput", "at": "Report JVMs become"}],
     "side": [
       {"t": "Isolate workloads", "b": "Separate bundles in production; all-in-one for small or test", "s": "green", "at": "isolate these workloads"},
       {"t": "Users per ui pod", "b": "IBM reference: 50 to 75 standard, 30 to 40 heavy. Start from measured users per UI JVM", "s": "amber", "at": "Users per ui pod is the most sensitive"}],
     "note": "Mock-up, synthetic"}},

 {"id": "06", "chapter": "Requests, Limits and Heap", "bar": "Requests and heap", "narration":
  "Kubernetes schedules pods by their requests, and constrains them by their limits. "
  "Requests decide how many pods fit on a node, and therefore how many worker nodes you need. Set them close to measured usage at peak. "
  "Limits cap what a pod can burst to. Low requests copied from samples overpack nodes and cause starvation at peak. "
  "On heap, IBM notes that without an explicit maximum, the JVM uses 75 percent of container memory. "
  "A practical approach: take the peak heap after garbage collection, add 30 to 50 percent, and size the pod memory limit so that 75 percent of it covers that figure. "
  "Then set the memory request equal to, or close to, the limit. Memory, unlike CPU, cannot be throttled, so an overcommitted node kills pods.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "cards", "heading": "Requests and limits", "end": "On heap, IBM notes", "cols": 3, "items": [
       {"t": "Requests", "b": "Decide packing and node count: near measured peak", "s": "blue", "at": "Requests decide how many pods"},
       {"t": "Limits", "b": "Cap the burst", "at": "Limits cap what a pod"},
       {"t": "Sample values", "b": "Too low: overpacked nodes", "s": "red", "at": "Low requests copied from samples"}]},
     {"kind": "flow", "heading": "Sizing the heap and the pod", "start": "On heap, IBM notes", "nodes": [
       {"t": "Default heap", "b": "75% of container memory without an explicit maximum", "at": "the JVM uses 75 percent"},
       {"t": "Peak heap after GC", "b": "Measured on premises", "at": "take the peak heap"},
       {"t": "Add 30 to 50%", "b": "Headroom and nursery", "at": "add 30 to 50 percent"},
       {"t": "Memory request ≈ limit", "b": "Memory cannot be throttled", "s": "amber", "at": "set the memory request equal"}]}]}},

 {"id": "07", "chapter": "Worker Nodes: A Worked Example", "bar": "Worker nodes", "narration":
  "The guide sizes a synthetic water company at three sizes: 100, 500 and 2,000 peak concurrent users. "
  "Workers spread across three zones, with at least two per zone, plus one spare node. "
  "The small case needs six Standard_D16s_v5 workers. It is floor-bound: the minimum of six, not the workload, sets the size. "
  "The medium case needs nine Standard_D16s_v5 workers, and it is memory-bound. "
  "The large case needs nine Standard_D32s_v5 workers. Its CPU limits add up to about 1.37 times the allocatable CPU. "
  "That is acceptable, because not all pods burst at once, but it must be watched in production. "
  "Use separate machine sets for Manage and in-cluster DB2, so they cannot starve each other.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "cards", "heading": "Worked example: three sizes (synthetic)", "end": "That is acceptable", "items": [
       {"t": "Small · 100 users", "b": "6 × Standard_D16s_v5 · floor-bound", "at": "The small case"},
       {"t": "Medium · 500 users", "b": "9 × Standard_D16s_v5 · memory-bound", "at": "The medium case"},
       {"t": "Large · 2,000 users", "b": "9 × Standard_D32s_v5 · CPU limits ≈ 1.37 × allocatable", "s": "amber", "at": "The large case"}],
      "note": "Three zones, at least two workers per zone, plus one spare"},
     {"kind": "cards", "heading": "Rules of thumb", "start": "That is acceptable", "cols": 2, "items": [
       {"t": "Watch limit overcommit", "b": "Not all pods burst at once", "s": "amber", "at": "That is acceptable"},
       {"t": "Separate machine sets", "b": "Manage and Db2u cannot starve each other", "s": "green", "at": "Use separate machine sets"}]}]}},

 {"id": "08", "chapter": "Storage on Azure", "narration":
  "Storage needs both types. Single-writer block storage comes from Azure managed disks, usually Premium SSD. "
  "Shared storage comes from Azure Files Premium over NFS. Do not use Azure Blob storage with CSI drivers, because it lacks hard-link support. "
  "Plan at least 300 gigabytes of operating system disk per worker. "
  "Attachments, build archives and DB2 metadata and backups go on shared storage. MongoDB, Kafka and DB2 data and logs go on block storage. "
  "Azure Files Premium is billed on provisioned capacity, so size the attachment share from the baseline volume plus growth.",
  "visual": {"kind": "cards", "heading": "Storage classes on Azure", "cols": 3, "items": [
     {"t": "Block: Premium SSD", "b": "MongoDB · Kafka · DB2 data and logs", "s": "blue", "at": "Single-writer block storage"},
     {"t": "Shared: Azure Files NFS", "b": "Attachments · build archives · DB2 metadata and backups", "s": "blue", "at": "Shared storage comes from"},
     {"t": "Avoid Blob CSI", "b": "No hard links", "s": "red", "at": "Do not use Azure Blob"},
     {"t": "300 GB per worker", "b": "Operating system disk", "at": "300 gigabytes"},
     {"t": "Provisioned capacity", "b": "Size attachments from baseline plus growth", "s": "amber", "at": "billed on provisioned capacity"}]}},

 {"id": "09", "chapter": "Database Sizing per Engine", "bar": "Database sizing", "narration":
  "The database method is the same for every engine. CPU: peak cores used, divided by a target utilisation such as 60 percent, multiplied by growth. "
  "Memory: the current cache plus an uplift, with a floor per virtual CPU. "
  "Storage: current size compounded by growth, plus room for the upgrade itself, because activation upgrades the schema. "
  "I/O: the 95th percentile peak plus headroom. On Azure, the virtual machine size caps total I/O, however many disks you attach. "
  "Latency: keep the primary database in the same region, and ideally the same zone, as the Manage pods, with round trips under 10 milliseconds. "
  "Two engine notes. For Oracle, a constrained virtual CPU size can avoid doubling the licence count. "
  "And on managed tiers, log write throughput often hits its limit before CPU does.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "flow", "heading": "One method for every engine", "end": "Two engine notes", "nodes": [
       {"t": "CPU", "b": "Peak cores ÷ 60% target × growth", "at": "CPU: peak cores used"},
       {"t": "Memory", "b": "Cache plus uplift; floor per vCPU", "at": "Memory: the current cache"},
       {"t": "Storage", "b": "Growth plus upgrade room", "at": "Storage: current size"},
       {"t": "I/O", "b": "95th percentile plus headroom; VM caps", "s": "amber", "at": "I/O: the 95th percentile"},
       {"t": "Latency", "b": "Same region and zone · under 10 ms", "s": "green", "at": "Latency: keep the primary database"}]},
     {"kind": "cards", "heading": "Engine notes", "start": "Two engine notes", "cols": 2, "items": [
       {"t": "Oracle licences", "b": "Constrained vCPU sizes", "s": "amber", "at": "For Oracle, a constrained"},
       {"t": "Managed tiers", "b": "Log write throughput limits first", "s": "amber", "at": "log write throughput"}]}]}},

 {"id": "10", "chapter": "Measure After You Move", "bar": "Measure after", "narration":
  "Sizing is a hypothesis until you measure after the move. Put platform and database monitoring in place before load testing. "
  "Run load tests at peak, soak tests, and failure tests against agreed service level objectives. A useful target is that a standard transaction completes in two seconds or less. "
  "Compare the top 20 SQL statements with the baseline, and re-run that list after every engine or schema change. "
  "Review sizing monthly for the first quarter, and only then buy reservations for the steady state.",
  "visual": {"kind": "flow", "heading": "Measure after you move", "nodes": [
     {"t": "Monitoring first", "b": "Platform and database", "at": "Put platform and database monitoring"},
     {"t": "Load, soak, failure", "b": "Against agreed objectives", "s": "blue", "at": "Run load tests at peak"},
     {"t": "Top 20 SQL", "b": "Compared with the baseline", "at": "Compare the top 20"},
     {"t": "Right-size monthly", "b": "Then reserve the steady state", "s": "green", "at": "Review sizing monthly"}]}},

 {"id": "11", "chapter": "Top Risks", "narration":
  "The top risks are worth repeating. Sizing from the hardware inventory instead of the workload. Ignoring an intermediate upgrade step. "
  "Planning a database platform change inside the upgrade. Low requests copied from samples. "
  "Virtual machine I/O caps overlooked. Unsupported services, such as Azure SQL Database or Cosmos DB. "
  "And attachment storage discovered late.",
  "visual": {"kind": "cards", "heading": "Top risks", "cols": 3, "items": [
     {"t": "Hardware, not workload", "b": "Measure instead", "s": "red", "at": "Sizing from the hardware inventory"},
     {"t": "Intermediate step ignored", "b": "Changes baseline and timeline", "s": "amber", "at": "Ignoring an intermediate"},
     {"t": "Platform change in the upgrade", "b": "Not supported", "s": "red", "at": "Planning a database platform change"},
     {"t": "Sample requests", "b": "Overpacked nodes", "s": "amber", "at": "Low requests copied"},
     {"t": "VM I/O caps", "b": "Performance plateaus", "s": "amber", "at": "Virtual machine I/O caps"},
     {"t": "Unsupported services", "b": "Azure SQL Database, Cosmos DB", "s": "red", "at": "Unsupported services"}]}},

 {"id": "12", "chapter": "Checklist", "narration":
  "Here is a short checklist. Source version confirmed, with any intermediate step planned. Four-week capture window including month-end. "
  "Concurrency sampler running. IBM sizing calculator run and reconciled with your own model. "
  "Bundles mapped, with users per pod justified. Node count respecting two workers per zone, plus one spare. "
  "Database support and licence position confirmed. And a right-sizing review booked for each month of the first quarter.",
  "visual": {"kind": "check", "heading": "Checklist", "items": [
     {"t": "Source version and any intermediate step", "at": "Source version confirmed"},
     {"t": "Four-week capture including month-end", "at": "Four-week capture window"},
     {"t": "Concurrency sampler running", "at": "Concurrency sampler running"},
     {"t": "IBM calculator reconciled with own model", "at": "IBM sizing calculator"},
     {"t": "Bundles mapped; users per pod justified", "at": "Bundles mapped"},
     {"t": "Two workers per zone, plus one spare", "at": "Node count respecting"},
     {"t": "Database support and licences confirmed", "at": "Database support and licence"},
     {"t": "Monthly right-sizing, first quarter", "at": "right-sizing review"}]}},

 end_sec("13", 8,
  "Read the full guide, with the sizing workbook and the worked example, at www.scaitechs.com, in Guides. "
  "Next in the series, episode nine: sizing Maximo Application Suite 9.2 on AWS. Subscribe to follow the series. Thanks for watching.",
  title="Sizing Maximo Application Suite 9.2 on Azure"),
]
add_disclaimer(EP)
