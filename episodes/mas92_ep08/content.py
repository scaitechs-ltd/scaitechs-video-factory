# Episode 8 content: Sizing Maximo Application Suite 9.2 on Azure.
# Source of truth: Guide 08 "Sizing Maximo Application Suite 9.2 on Azure" v2.1 (scaitechs.com, Guides); long-video script v2.1.
# Narration = captions. Presenter-free version: presenter lines are narration, challenger questions are spoken by the narrator and shown as a card.
# All estates and figures are synthetic. Per-pod capacities, the mobile factor and VM disk caps are planning values to confirm for your release and region.
# No prices, no AppPoint counts.
from series_mas92_extra import add_disclaimer, ep_meta, title_sec, end_sec

EP = ep_meta(8, "Guide 08 'Sizing Maximo Application Suite 9.2 on Azure' v2.1 (scaitechs.com, Guides)", version="2.1", narration="2.1")
EP["date"] = "20 December 2026"

_t = title_sec(8)
_t["narration"] = ("Moving to Maximo Application Suite 9.2, episode eight: sizing it on Azure, "
                   "from business facts to pods, nodes and database disks, with every step of the arithmetic shown.")


def q(text, at, sub=None, start="A question we often hear"):
    """Challenger question card: the narrator asks it, the screen shows it."""
    return {"kind": "cards", "heading": "A question we often hear", "start": start, "items": [
        {"t": text, "b": sub or "", "s": "amber", "at": at}]}


EP["sections"] = [
 _t,

 {"id": "01", "chapter": "Size the Workload, Not the Hardware", "bar": "Workload, not hardware", "narration":
  "The most common sizing mistake is to copy the old servers. Six application servers on four eight-core machines tells you what was bought. "
  "It doesn't tell you what's needed. "
  "Size from the workload instead: concurrent users, transactions, messages, reports and database input and output, "
  "measured for at least four weeks, including month end and your known peaks. "
  "And remember the engine is already decided. The upgrade keeps the database platform, so an ORACLE estate goes to ORACLE on Azure, "
  "a DB2 estate to DB2, and a SQL SERVER estate to SQL SERVER. "
  "A question we often hear: can't we just run IBM's sizing calculator and be done? "
  "Use it, and cross-check it. A calculator needs good inputs, and the inputs are exactly what this episode is about.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "code2", "heading": "Size the workload, not the hardware", "end": "A question we often hear",
      "left": {"title": "Hardware inventory (what was bought)", "rows": [
        {"t": "6 JVMs", "b": "On 4 × 8-core servers", "s": "red", "at": "copy the old servers"},
        {"t": "Not what's needed", "s": "red", "at": "It doesn't tell you what's needed"}]},
      "right": {"title": "Workload (what's needed)", "rows": [
        {"t": "480 concurrent users", "s": "green", "at": "Size from the workload instead"},
        {"t": "11,000 messages per hour · 9,000 database IOPS", "s": "green", "at": "database input and output"},
        {"t": "At least four weeks", "b": "Including month end and known peaks", "at": "at least four weeks"},
        {"t": "Engine already decided", "b": "The upgrade keeps the database platform", "s": "navy", "at": "the engine is already decided"}]},
      "note": "All figures synthetic"},
     q("Can't we just run IBM's sizing calculator and be done?", "can't we just run IBM's sizing calculator",
       "Use it, and cross-check it: a calculator needs good inputs")]}},

 {"id": "02", "chapter": "The Inputs Table", "bar": "Inputs table", "narration":
  "Every number in the design should trace back to one row of a single inputs table. "
  "Users by type, how many are logged in at the peak, mobile devices, cron task minutes, integration messages, report runs, and the database figures. "
  "Most of it already sits in Maximo: login tracking, cron task history, message tracking and the report usage log. "
  "Here's a synthetic medium estate. Forty premium users, nine hundred base, just over a thousand limited. "
  "Multiply each by its measured peak share and add them up: five hundred concurrent users. "
  "Concurrency is the most sensitive input, so derive it twice. "
  "Little's law says concurrent sessions equal logins per hour times average session length. "
  "A thousand logins at half an hour each gives five hundred. "
  "If the session sampler disagrees, look for sessions ending by timeout, or a peak hour that isn't the real peak.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "window", "title": "Inputs table (illustrative)", "end": "Here's a synthetic medium estate", "rows": [
        {"t": "Named users by type · peak share logged in", "b": "LOGINTRACKING · MAXSESSION", "at": "Users by type"},
        {"t": "Mobile devices · cron busy minutes", "b": "CRONTASKHISTORY", "at": "mobile devices, cron task minutes"},
        {"t": "Messages per peak hour · report runs", "b": "Message tracking · REPORTUSAGELOG", "at": "integration messages, report runs"},
        {"t": "Database cores, memory, IOPS, MB/s, log rate, size", "b": "DB2 monitoring views", "at": "the database figures"}],
      "side": [
        {"t": "One table", "b": "Every number traces back to a row", "s": "navy", "at": "trace back to one row"},
        {"t": "Already in Maximo", "b": "Most of the inputs", "s": "green", "at": "Most of it already sits in Maximo"}]},
     {"kind": "code2", "heading": "Peak concurrency, derived twice", "start": "Here's a synthetic medium estate",
      "left": {"title": "By user type", "rows": [
        {"t": "Premium 40 × 60% = 24", "at": "Forty premium users"},
        {"t": "Base 900 × 35% = 315", "at": "nine hundred base"},
        {"t": "Limited 1,075 × 15% = 161.25", "at": "just over a thousand limited"},
        {"t": "Total 500.25 → 500", "s": "green", "at": "five hundred concurrent users"}]},
      "right": {"title": "Little's law", "rows": [
        {"t": "Logins per hour × session length", "at": "Little's law says"},
        {"t": "1,000 × 0.5 h = 500", "s": "green", "at": "A thousand logins at half an hour each"},
        {"t": "Sampler shows 380?", "b": "Check timeouts and the true peak hour", "s": "amber", "at": "If the session sampler disagrees"}]},
      "note": "All figures synthetic"}]}},

 {"id": "03", "chapter": "From Users to Pods", "bar": "Users to pods", "narration":
  "Maximo Manage runs in server bundles, and each bundle scales on its own. "
  "That's the most useful property for sizing: every workload you measured maps to one bundle. "
  "First, mobile. Three hundred devices, eighty per cent syncing at shift start, at a quarter of a browser user's load: sixty equivalent users. "
  "The UI bundle: five hundred and sixty users at fifty per pod is eleven point two, so twelve, plus one spare for restarts: thirteen. "
  "Cron: a hundred and ten busy minutes in the peak hour, so two pods. "
  "Integration: one pod for the messages, one more for resilience. "
  "Reports: Little's law again, seven and a half concurrent runs, so two pods. "
  "Add one stand-alone JMS server, and the total is twenty pods. "
  "A question we often hear: why not just add pods when an interface gets slow? "
  "Because a sequential inbound queue processes one message at a time to keep the order. "
  "More integration pods speed up continuous queues and REST traffic. They don't speed up a sequential queue. "
  "That fix is in the interface design, not the pod count.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "window", "title": "Pods per bundle: medium estate (synthetic planning values)", "w": 1060, "end": "A question we often hear", "rows": [
        {"t": "Mobile: 300 × 80% × 0.25 = 60 equivalent users", "at": "First, mobile"},
        {"t": "ui: (500 + 60) ÷ 50 = 11.2 → 12, + 1 spare = 13", "s": "blue", "at": "The UI bundle"},
        {"t": "cron: 110 busy minutes ÷ 60 = 1.83 → 2  ·  mea: 1 + 1 resilience = 2", "at": "Cron: a hundred and ten busy minutes"},
        {"t": "report: 180 × 2.5 min ÷ 60 = 7.5 concurrent ÷ 4 → 2  ·  standalonejms 1", "at": "Reports: Little's law again"},
        {"t": "Total = 20 pods", "s": "green", "at": "the total is twenty pods"}],
      "side": [
        {"t": "Server bundles", "b": "Each scales on its own", "s": "navy", "at": "each bundle scales on its own"},
        {"t": "One workload, one bundle", "b": "Replace planning values with your load test", "s": "amber", "at": "maps to one bundle"}]},
     q("Why not just add pods when an interface gets slow?", "why not just add pods",
       "A sequential queue processes one message at a time: fix the interface design")]}},

 {"id": "04", "chapter": "From Pods to Worker Nodes", "bar": "Pods to nodes", "narration":
  "Each bundle pod requests two virtual cores and eight gig. Twenty pods: forty cores and a hundred and sixty gig. "
  "Then add what Maximo 7.6.1.2 never had: the suite core, licensing service, operators and MongoDB. "
  "That's fixed overhead, even for a small estate. Add thirty per cent headroom: just over seventy cores and two hundred and eighty gig. "
  "A D sixteen, version five worker gives about thirteen point six cores and fifty-one gig you can actually allocate. "
  "Six nodes by CPU, six by memory. Add one spare, round up to a multiple of three availability zones, and the medium estate lands on nine workers. "
  "Before you settle on the size, check three things. The largest pod must fit with room to spare. "
  "Losing one node must be survivable. "
  "And the size must be supported by Azure Red Hat OpenShift, at install time or as a later change.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "window", "title": "Worker nodes: medium estate (synthetic)", "w": 1060, "end": "Before you settle on the size", "rows": [
        {"t": "Bundles: 20 × 2 vCPU = 40 vCPU · 20 × 8 GiB = 160 GiB", "at": "Twenty pods: forty cores"},
        {"t": "+ Suite components 14 vCPU · 56 GiB → 54 vCPU · 216 GiB", "b": "Suite core, licensing, operators, MongoDB", "at": "the suite core, licensing service"},
        {"t": "× 1.3 headroom → 70.2 vCPU · 280.8 GiB", "at": "Add thirty per cent headroom"},
        {"t": "CPU 70.2 ÷ 13.6 = 5.16 → 6 · memory 280.8 ÷ 51.2 = 5.48 → 6", "at": "Six nodes by CPU"},
        {"t": "+ 1 spare = 7 → three zones → 9 × Standard_D16s_v5", "s": "green", "at": "lands on nine workers"}],
      "side": [
        {"t": "Standard_D16s_v5", "b": "Allocatable 13.6 vCPU (85%) · 51.2 GiB (80%)", "s": "navy", "at": "you can actually allocate"}]},
     {"kind": "check", "heading": "Node-size check", "start": "Before you settle on the size", "items": [
        {"t": "Largest pod fits with room to spare", "at": "The largest pod must fit"},
        {"t": "Blast radius of one node acceptable", "at": "Losing one node must be survivable"},
        {"t": "Size supported by ARO at install or Day 2", "at": "supported by Azure Red Hat OpenShift"}]}]}},

 {"id": "05", "chapter": "One Node or One Zone?", "bar": "Node or zone", "narration":
  "Surviving the loss of one node and surviving the loss of a whole zone are different promises. "
  "Decide which one you're making, and write it down. "
  "If a zone fails, the other two zones must carry the full load. For the medium estate, nine nodes pass. "
  "For a synthetic large estate, nine bigger nodes survive one node, but after losing a zone they can schedule every pod, with none of the headroom left. "
  "In one synthetic example, a water company declared nine nodes highly available. "
  "In a planned failure test they stopped a whole zone, and at the simulated peak, response times doubled. "
  "The business chose to accept degraded service, wrote a runbook to scale down report and cron pods when a zone is lost, "
  "and planned the twelve-node option for the next budget.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "code2", "heading": "One node or one zone?", "end": "In one synthetic example",
      "left": {"title": "Medium estate: 9 × D16s_v5", "rows": [
        {"t": "Nodes per zone = need ÷ (2 × allocatable)", "b": "Two zones carry the full load", "at": "the other two zones must carry the full load"},
        {"t": "70.2 ÷ 27.2 = 2.58 → 3 per zone", "b": "9 nodes: zone tolerant", "s": "green", "at": "nine nodes pass"}]},
      "right": {"title": "Large estate: 9 × D32s_v5", "rows": [
        {"t": "One node lost: fine", "s": "green", "at": "nine bigger nodes survive one node"},
        {"t": "One zone lost: 163.2 vCPU vs 174.2 needed", "b": "82% of allocatable CPU at peak, no headroom", "s": "red", "at": "with none of the headroom left"},
        {"t": "Zone tolerance needs 12 nodes", "s": "amber", "at": "after losing a zone"}]}},
     {"kind": "cards", "heading": "Synthetic scenario: a water company", "start": "In one synthetic example", "cols": 3, "items": [
        {"t": "The claim", "b": "Nine nodes, highly available", "s": "amber", "at": "declared nine nodes highly available"},
        {"t": "Zone failure test", "b": "Response times doubled at peak", "s": "red", "at": "response times doubled"},
        {"t": "The decision", "b": "Accept degraded service · runbook · 12 nodes next budget", "s": "green", "at": "chose to accept degraded service"}]}]}},

 {"id": "06", "chapter": "Sizing DB2 on Azure", "bar": "DB2 on Azure", "narration":
  "On the database side, the engine follows the source. Microsoft states that Azure SQL Managed Instance and DB2 are tested and supported with IBM, "
  "and that Azure SQL Database isn't. Let's size DB2 on an Azure virtual machine for the medium estate. "
  "Start from cores actually used at the peak, not the size of the old server. Ten cores, at a target of sixty per cent, with ten per cent growth, gives nineteen. "
  "Memory is the larger of today's memory plus twenty per cent, or eight gig per core: a hundred and fifty-two. "
  "Keep fifteen per cent for the operating system, and the virtual machine needs almost a hundred and eighty gig. "
  "That rules out the E twenty and picks the E thirty-two, version five. "
  "Data capacity covers three years of growth plus thirty per cent; input and output take the ninety-fifth percentile plus thirty per cent. "
  "A question we often hear: we'll put more disks on it if we need more IOPS, right? "
  "Only up to a point. Every Azure virtual machine size caps total uncached disk input and output, however many disks you attach. "
  "So add data, log and temporary IOPS together, and check them against the cap for that size. "
  "Here, fifteen thousand against a cap of about fifty-one thousand: it passes.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "cards", "heading": "The engine follows the source", "end": "Start from cores actually used", "cols": 3, "items": [
        {"t": "DB2", "b": "DB2U in cluster · DB2 on Azure VMs", "s": "blue", "at": "the engine follows the source"},
        {"t": "ORACLE · SQL SERVER", "b": "On Azure VMs · Azure SQL Managed Instance (tested and supported, per Microsoft)", "s": "blue", "at": "Azure SQL Managed Instance and DB2 are tested"},
        {"t": "Azure SQL Database", "b": "Not supported, per Microsoft", "s": "red", "at": "Azure SQL Database isn't"}]},
     {"kind": "window", "title": "DB2 on an Azure VM: medium estate (synthetic)", "w": 1100, "start": "Start from cores actually used", "end": "A question we often hear", "rows": [
        {"t": "vCPU = 10 ÷ 0.6 × 1.1 = 18.3 → 19", "at": "Ten cores, at a target of sixty per cent"},
        {"t": "Memory = max(96 × 1.2, 19 × 8) = max(115.2, 152) = 152 GB", "at": "Memory is the larger"},
        {"t": "VM ≥ 152 ÷ 0.85 = 178.8 GiB: E20s_v5 (160) too small → E32s_v5 (32 vCPU, 256 GiB)", "s": "green", "at": "picks the E thirty-two"},
        {"t": "Data = 600 × 1.2³ = 1,036.8 × 1.3 = 1,347.84 → 1,348 GiB", "at": "Data capacity covers three years"},
        {"t": "IOPS 9,000 × 1.3 = 11,700 · throughput 250 × 1.3 = 325 MB/s", "at": "the ninety-fifth percentile"}]},
     {"kind": "cards", "heading": "A question we often hear", "start": "A question we often hear", "cols": 2, "items": [
        {"t": "More disks for more IOPS?", "b": "Only up to a point", "s": "amber", "at": "we'll put more disks on it"},
        {"t": "The VM cap", "b": "Every size caps total uncached disk I/O", "s": "red", "at": "caps total uncached disk input and output"},
        {"t": "Data 11,700 + Log 2,340 + Temp 1,000 = 15,040 IOPS", "s": "blue", "at": "add data, log and temporary IOPS together"},
        {"t": "≤ cap 51,200: passes", "b": "VM cap: confirm for your region", "s": "green", "at": "it passes"}]}]}},

 {"id": "07", "chapter": "Logs, Storage and Non-Production", "bar": "Logs, storage, non-production", "narration":
  "The transaction log decides commit time, and commit time is what a planner feels when saving a work order. "
  "Give active logs their own disk, at about twice the active log space. Send archive logs somewhere else, sized for three days. "
  "In a synthetic example, active and archive logs shared one disk. "
  "A quarterly preventive maintenance run produced three times the usual log volume, archiving fell behind, "
  "and Manage stopped accepting saves at ten past two in the morning. "
  "Size the archive from the busiest batch, not the average day, and alert at seventy per cent. "
  "A question we often hear: and the attachments, where do they live? "
  "On a shared file service that every pod can read and write. "
  "On Azure Files premium, performance follows the provisioned size: about fourteen hundred gig gives a recommended four thousand three hundred and ninety IOPS. "
  "If mobile downloads at shift start need more, provision the performance, not extra capacity. "
  "Non-production often costs as much as production. Size each environment for its purpose. "
  "For the medium estate, development, test and acceptance share one cluster of six workers, "
  "and the performance environment exists only during test windows. "
  "One synthetic operator gave forty training users their own six-node cluster. The first cost review found it.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "cards", "heading": "Logs on their own disks", "end": "A question we often hear", "cols": 2, "items": [
        {"t": "Active log", "b": "256 MiB × (40 + 60) = 25 GiB → disk ≈ 2× → 64 GiB", "s": "blue", "at": "Give active logs their own disk"},
        {"t": "Archive log", "b": "2 MB/s × 86,400 ÷ 1,024 = 168.8 GB a day · three days ≈ 506 GB", "s": "blue", "at": "Send archive logs somewhere else"},
        {"t": "Synthetic: log disk full at 02:10", "b": "Shared disk · quarterly PM run · saves stopped", "s": "red", "at": "stopped accepting saves"},
        {"t": "Size from the busiest batch", "b": "Alert at 70%", "s": "green", "at": "Size the archive from the busiest batch"}]},
     {"kind": "cards", "heading": "Attachments", "start": "A question we often hear", "end": "Non-production often costs", "cols": 2, "items": [
        {"t": "And the attachments?", "b": "A question we often hear", "s": "amber", "at": "where do they live"},
        {"t": "Shared read-write storage", "b": "Every pod can read and write", "s": "blue", "at": "every pod can read and write"},
        {"t": "Azure Files premium NFS, provisioned v2", "b": "1,390 GiB → 3,000 + 1,390 = 4,390 IOPS · 100 + 139 = 239 MiB/s", "s": "green", "at": "performance follows the provisioned size"},
        {"t": "Need more?", "b": "Provision performance, not capacity · check your region", "s": "amber", "at": "provision the performance"}]},
     {"kind": "code2", "heading": "Non-production", "start": "Non-production often costs",
      "left": {"title": "Medium estate (synthetic)", "rows": [
        {"t": "Dev 16 · Test 20 · UAT 26 = 62 vCPU, 248 GiB", "at": "Size each environment for its purpose"},
        {"t": "× 1.2 = 74.4 vCPU, 297.6 GiB → 6 × D16s_v5", "s": "green", "at": "share one cluster of six workers"},
        {"t": "Performance environment", "b": "Only during test windows", "at": "only during test windows"}]},
      "right": {"title": "Synthetic trap", "rows": [
        {"t": "Six nodes for forty training users", "s": "red", "at": "forty training users"},
        {"t": "Found at the first cost review", "s": "amber", "at": "The first cost review found it"}]}}]}},

 {"id": "08", "chapter": "Prove It: Load Tests and App Points", "bar": "Prove it", "narration":
  "Every number so far is a plan. The load test turns it into evidence. "
  "Script the top business transactions, model the peak hour, and step the load from a quarter of the peak to a hundred and twenty-five per cent. "
  "Run an eight-hour soak test, then drain a node and fail over the database. "
  "In one synthetic utility, the load test at half past seven showed nine-second responses: mobile load had never been turned into pods. "
  "Two more UI pods and a smaller first download fixed it before go-live. "
  "A question we often hear: and licensing? Does this sizing tell us how many app points we need? "
  "No. Sizing produces the facts IBM needs; app points are set by IBM and your agreement. "
  "Bring the inputs table and ask in writing: how each user type counts, how integration accounts and mobile devices count, "
  "when a concurrent point is returned after a timeout, and whether non-production consumes any. "
  "One synthetic company ran out of concurrent points at quarter past nine, because abandoned sessions held them until timeout.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "flow", "heading": "Prove it with a load test", "end": "A question we often hear", "nodes": [
        {"t": "Step test", "b": "25% to 125% of peak · target 2 seconds or less", "s": "blue", "at": "step the load"},
        {"t": "Soak test", "b": "8 hours or more", "s": "blue", "at": "eight-hour soak test"},
        {"t": "Drain a node", "s": "blue", "at": "drain a node"},
        {"t": "Fail over the database", "s": "blue", "at": "fail over the database"},
        {"t": "Synthetic utility", "b": "9 s at 07:30 · 280 devices · +2 UI pods fixed it", "s": "red", "at": "nine-second responses"}]},
     {"kind": "check", "heading": "App points: ask IBM in writing", "start": "A question we often hear", "items": [
        {"t": "Sizing gives facts; IBM and your agreement set app points", "s": "navy", "at": "app points are set by IBM"},
        {"t": "How each user type counts", "at": "how each user type counts"},
        {"t": "Integration accounts and mobile devices", "at": "how integration accounts and mobile devices count"},
        {"t": "Concurrent point returned after a timeout", "at": "returned after a timeout"},
        {"t": "Does non-production consume any?", "at": "whether non-production consumes any"},
        {"t": "Synthetic: points ran out at 09:15", "s": "red", "at": "ran out of concurrent points"}]}]}},

 {"id": "09", "chapter": "Takeaways", "narration":
  "Size the workload, not the hardware. Show every step of the arithmetic, so anyone can check it. "
  "And prove it with a load test before go-live.",
  "visual": {"kind": "cards", "heading": "Three takeaways", "items": [
     {"t": "Size the workload", "b": "Not the hardware", "s": "blue", "at": "Size the workload, not the hardware"},
     {"t": "Show every step", "b": "So anyone can check it", "s": "navy", "at": "Show every step of the arithmetic"},
     {"t": "Prove it", "b": "Load test before go-live", "s": "green", "at": "prove it with a load test"}]}},

 end_sec("10", 8,
  "The full guide, with the small, medium and large estates worked end to end, is at www.scaitechs.com, in Guides. "
  "Subscribers can download the sizing workbook from the members' area. "
  "Next in the series, episode nine: sizing Maximo Application Suite 9.2 on AWS. "
  "Thanks for watching. The voice in this video is AI-generated, and the examples are synthetic."),
]
add_disclaimer(EP)
