# Episode 5 content: Choosing the Maximo Database on Azure: DB2, ORACLE or SQL SERVER (remake, presenter-free narration).
# Source: Guide 05 'Choosing the Maximo Database on Azure' v2.1 and long-video script v2.1 (scaitechs.com, Guides).
# Narration = captions. All scenarios are synthetic. No prices. Support positions IBM has not stated publicly are phrased as "to confirm with IBM".
from series_mas92_extra import add_disclaimer, ep_meta, title_sec, end_sec

FULL_TITLE = "Choosing the Maximo Database on Azure: DB2, ORACLE or SQL SERVER"
EP = ep_meta(5, "Guide 05 'Choosing the Maximo Database on Azure' v2.1 (scaitechs.com, Guides)", version="2.1", narration="2.1")
EP["date"] = "20 December 2026"
EP["title"] = FULL_TITLE

_t = title_sec(5)
_t["visual"]["title"] = FULL_TITLE
_t["narration"] = "Moving to Maximo Application Suite 9.2. Episode five: choosing the Maximo database on Azure. DB2, ORACLE or SQL SERVER."

EP["sections"] = [
 _t,

 {"id": "01", "chapter": "Why the Database Comes First", "bar": "Database first", "narration":
  "Most cloud designs start with the cluster and treat the database as a detail. For Maximo Manage, that order is backwards. "
  "The database decides your recovery time, your licence bill, your reporting options and how hard the migration will be. "
  "In this episode we compare every way to host the Maximo Manage database on Azure, narrow them to four realistic options, score them in a decision matrix, "
  "and walk through five synthetic failures that show what goes wrong when the choice is made by default. "
  "A question we often hear: we're a Microsoft shop. Isn't the answer obviously Azure SQL? "
  "It depends which Azure SQL you mean. One of them isn't supported at all. Let's start with the rules.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "cards", "heading": "The database decides", "cols": 4, "end": "In this episode", "items": [
       {"t": "Recovery", "b": "Your recovery time", "s": "blue", "at": "your recovery time"},
       {"t": "Licences", "b": "Your licence bill", "s": "amber", "at": "your licence bill"},
       {"t": "Reporting", "b": "Your reporting options", "s": "navy", "at": "your reporting options"},
       {"t": "Migration effort", "b": "How hard the move will be", "at": "how hard the migration will be"}]},
     {"kind": "flow", "heading": "In this episode", "start": "In this episode", "end": "A question we often hear", "nodes": [
       {"t": "Every hosting option", "b": "On Azure", "at": "we compare every way"},
       {"t": "Four realistic options", "s": "blue", "at": "narrow them to four"},
       {"t": "Decision matrix", "s": "navy", "at": "score them in a decision matrix"},
       {"t": "Five synthetic failures", "s": "red", "at": "five synthetic failures"}]},
     {"kind": "cards", "heading": "Isn't it obviously Azure SQL?", "start": "A question we often hear", "items": [
       {"t": "A question we often hear", "b": "We're a Microsoft shop. Isn't the answer obviously Azure SQL?", "s": "navy", "at": "A question we often hear"},
       {"t": "Which Azure SQL?", "b": "One of them isn't supported at all", "s": "amber", "at": "It depends which Azure SQL"}]}]}},

 {"id": "02", "chapter": "Two Rules Before Any Option", "bar": "Two rules", "narration":
  "Rule one. IBM does not support changing the database platform during the upgrade. Its own example is ORACLE to DB2. "
  "If you want a different database, that's a separate migration, done either before the upgrade, on Maximo 7.6.1, or after it, on Manage 9.2. "
  "Rule two. Maximo Manage supports the same three database families as before: DB2, ORACLE and SQL SERVER. "
  "So on Azure, the real question isn't which engine. It's which hosting model of each engine is supported. "
  "We use four labels throughout. Supported, where an IBM document says so. "
  "Tested and supported, where Microsoft states that it and IBM tested it. "
  "To confirm with IBM, where no public statement exists. And not supported. "
  "The Software Product Compatibility Report, the SPCR, has the final word on versions. Generate it for your exact release.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "cards", "heading": "Two rules", "end": "We use four labels", "items": [
       {"t": "Rule 1: no platform change inside the upgrade", "b": "Maximo 7.6.1.x on ORACLE ✗→ Maximo Manage 9.2 on DB2 · a separate migration, before or after", "s": "red", "at": "Rule one"},
       {"t": "Rule 2: same three families", "b": "DB2 · ORACLE · SQL SERVER", "s": "blue", "at": "Rule two"},
       {"t": "The real question", "b": "Which hosting model of each engine is supported?", "s": "navy", "at": "the real question isn't which engine"}]},
     {"kind": "cards", "heading": "Four labels", "cols": 4, "start": "We use four labels", "note": "The SPCR for your exact release has the final word on versions", "items": [
       {"t": "Supported (IBM)", "s": "green", "at": "Supported, where an IBM document"},
       {"t": "Tested and supported (per Microsoft)", "s": "blue", "at": "Tested and supported, where Microsoft"},
       {"t": "To confirm with IBM", "s": "amber", "at": "To confirm with IBM, where"},
       {"t": "Not supported", "s": "red", "at": "And not supported"}]}]}},

 {"id": "03", "chapter": "The Shortlist: In and Out", "bar": "The shortlist", "narration":
  "Here's the full list. Azure SQL Database, single or elastic pool: excluded. "
  "Microsoft's own architecture page says it isn't supported for the suite. "
  "It's the most tempting option for a Microsoft shop, and the one to drop first. Keep it for reporting marts, not for Manage. "
  "SQL database in Microsoft Fabric is out too. It shares the engine family Microsoft lists as unsupported, and it's built for small software-as-a-service apps. "
  "On ORACLE Database@Azure, avoid Autonomous Database, which the community reports as not supported for Manage. "
  "That leaves four realistic options. DB2 inside the OpenShift cluster through the DB2U operator. DB2 on Azure virtual machines. "
  "ORACLE, on virtual machines or ORACLE Database@Azure. And SQL SERVER, as Azure SQL Managed Instance or on virtual machines. "
  "A question we often hear: which of those has the strongest support statement? "
  "Two. IBM documents the DB2U operator for Manage. Microsoft states that it and IBM tested and support Managed Instance. "
  "Every virtual machine option runs a supported engine, but the hosting model itself is still one to confirm with IBM.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "cards", "heading": "Out of the list", "end": "That leaves four realistic options", "items": [
       {"t": "Azure SQL Database", "b": "Single or elastic pool: not supported for the suite · keep it for reporting marts", "s": "red", "at": "Azure SQL Database, single or elastic pool"},
       {"t": "SQL database in Microsoft Fabric", "b": "Not a Manage database", "s": "red", "at": "SQL database in Microsoft Fabric is out too"},
       {"t": "Autonomous Database", "b": "On ORACLE Database@Azure: reported as not supported for Manage", "s": "red", "at": "avoid Autonomous Database"}]},
     {"kind": "cards", "heading": "Four realistic options", "cols": 2, "start": "That leaves four realistic options", "end": "A question we often hear", "items": [
       {"t": "1. DB2U in the cluster", "s": "blue", "at": "DB2 inside the OpenShift cluster"},
       {"t": "2. DB2 on Azure VMs", "s": "blue", "at": "DB2 on Azure virtual machines"},
       {"t": "3. ORACLE on VMs or ORACLE Database@Azure", "s": "navy", "at": "ORACLE, on virtual machines"},
       {"t": "4. SQL SERVER: Managed Instance or VMs", "s": "navy", "at": "And SQL SERVER, as Azure SQL Managed Instance"}]},
     {"kind": "cards", "heading": "Strongest support statements", "start": "A question we often hear", "items": [
       {"t": "A question we often hear", "b": "Which has the strongest support statement?", "s": "navy", "at": "A question we often hear"},
       {"t": "DB2U operator", "b": "Documented by IBM for Manage", "s": "green", "at": "IBM documents the DB2U operator"},
       {"t": "Managed Instance", "b": "Tested and supported, per Microsoft", "s": "green", "at": "Microsoft states that it and IBM tested"},
       {"t": "Virtual machine options", "b": "Supported engine; hosting model to confirm with IBM", "s": "amber", "at": "Every virtual machine option"}]}]}},

 {"id": "04", "chapter": "DB2 in the Cluster or on Virtual Machines", "bar": "DB2: cluster or VMs", "narration":
  "DB2U is IBM's default path and the most automated. It also uses the DB2 entitlement in the suite, so check your contract. "
  "But it has one weakness that most designs miss. When a node fails, the DB2 pod doesn't move to another node, because of how stateful workloads and disk attachments behave. "
  "And a premium disk on a zonal machine can't follow the pod into another zone. "
  "In one synthetic example, a database worker node failed at ten past two in the morning. Manage stayed down until twenty to six. "
  "The night shift couldn't close safety-critical work orders. "
  "The resilience test before go-live had only deleted the pod, which restarted on the same healthy node, so it proved nothing. "
  "The fix was an HADR standby in a second zone, a tested takeover runbook, and a new test that powers off the node. "
  "DB2 on virtual machines takes the database out of the cluster. A primary in one zone, a standby in another, Pacemaker for automatic takeover, "
  "a load balancer holding the virtual address, and an auxiliary standby in a second region for disaster recovery. "
  "It's proven, and its lifecycle is independent of OpenShift upgrades. The price is skills: someone must own Pacemaker, HADR and patching. "
  "A question we often hear: and the entitlement covers those virtual machines? "
  "That's a question for IBM. The licensing document for the previous release caps DB2 Standard Edition per server, and how standbys are counted isn't stated. Get it in writing.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "cards", "heading": "DB2U in the cluster", "end": "In one synthetic example", "items": [
       {"t": "IBM's default path", "b": "Most automated · uses the suite's DB2 entitlement: check your contract", "s": "blue", "at": "DB2U is IBM's default path"},
       {"t": "Node failure", "b": "The DB2 pod doesn't move to another node", "s": "red", "at": "When a node fails"},
       {"t": "Zonal disks", "b": "A premium disk can't follow the pod into another zone", "s": "amber", "at": "can't follow the pod into another zone"}]},
     {"kind": "cards", "heading": "Synthetic scenario: the node that never came back", "start": "In one synthetic example", "end": "DB2 on virtual machines takes", "items": [
       {"t": "A light-rail operator", "b": "Database node lost at 02:10. Manage back at 05:40", "s": "red", "at": "In one synthetic example"},
       {"t": "Why the test missed it", "b": "Deleting the pod restarted it on the same healthy node", "s": "amber", "at": "had only deleted the pod"},
       {"t": "Fix", "b": "HADR standby in a second zone · takeover runbook · power-off test", "s": "green", "at": "The fix was an HADR standby"}]},
     {"kind": "flow", "heading": "DB2 on Azure virtual machines", "start": "DB2 on virtual machines takes", "end": "A question we often hear", "nodes": [
       {"t": "Primary", "b": "Zone 1", "s": "blue", "at": "A primary in one zone"},
       {"t": "Principal standby", "b": "Zone 2 · NEARSYNC", "at": "a standby in another"},
       {"t": "Pacemaker + load balancer", "b": "Automatic takeover · virtual IP for Manage", "s": "navy", "at": "Pacemaker for automatic takeover"},
       {"t": "Auxiliary standby", "b": "Second region · SUPERASYNC", "at": "an auxiliary standby"}],
      "band": {"t": "Proven, independent of OpenShift upgrades", "b": "The price is skills: Pacemaker, HADR and patching", "s": "amber", "at": "The price is skills"}},
     {"kind": "cards", "heading": "Entitlement", "start": "A question we often hear", "items": [
       {"t": "A question we often hear", "b": "Does the entitlement cover those virtual machines?", "s": "navy", "at": "A question we often hear"},
       {"t": "A question for IBM", "b": "Per-server caps · standby counting not stated", "s": "amber", "at": "That's a question for IBM"},
       {"t": "Get it in writing", "s": "green", "at": "Get it in writing"}]}]}},

 {"id": "05", "chapter": "ORACLE on Azure", "narration":
  "For an ORACLE estate, ORACLE on Azure is the closest thing to a lift. No conversion, the same skills, and the upgrade stays the only big change. "
  "Use virtual machines with Data Guard, or ORACLE Database@Azure with the Exadata or Base Database services, after you have IBM's written position. "
  "Two synthetic traps. A port operator bought fast disks with generous performance, and still waited four seconds to save a work order. "
  "The virtual machine size had a lower disk cap than the disks, and redo logs shared a volume with data. "
  "The fix: a size with a higher cap, a constrained vCPU variant to avoid extra licences, and a dedicated redo volume. "
  "And a food manufacturer passed technical review with two ORACLE standbys, while the licence model counted only the primary. "
  "The licence review caught it three months before go-live. Count every standby and every non-production copy before you size anything.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "code2", "heading": "ORACLE on Azure", "end": "Two synthetic traps",
      "left": {"title": "ORACLE on Azure VMs", "rows": [
        {"t": "No conversion, same skills", "s": "green", "at": "the closest thing to a lift"},
        {"t": "Data Guard, observer in a third zone", "s": "blue", "at": "virtual machines with Data Guard"}]},
      "right": {"title": "ORACLE Database@Azure", "rows": [
        {"t": "Exadata or Base Database Service ✓", "s": "green", "at": "the Exadata or Base Database services"},
        {"t": "Autonomous ✗", "s": "red"},
        {"t": "After IBM's written position", "s": "amber", "at": "after you have IBM's written position"}]}},
     {"kind": "cards", "heading": "Two synthetic traps", "start": "Two synthetic traps", "items": [
       {"t": "A port operator", "b": "Saving a work order takes four seconds", "s": "red", "at": "A port operator"},
       {"t": "Fix", "b": "Higher disk cap · constrained vCPU · dedicated redo volume", "s": "green", "at": "The fix: a size with a higher cap"},
       {"t": "A food manufacturer", "b": "Two standbys, zero licences budgeted", "s": "red", "at": "a food manufacturer"},
       {"t": "Rule", "b": "Count every standby and non-production copy", "s": "green", "at": "Count every standby"}]}]}},

 {"id": "06", "chapter": "SQL SERVER and the Update Policy", "bar": "SQL SERVER update policy", "narration":
  "For a SQL SERVER estate, Managed Instance is the natural target: managed patching, backups, zone redundancy and native mirroring into Microsoft Fabric. "
  "But one setting now matters more than any other: the update policy. Moving to a newer policy is one-way. "
  "And the Always-up-to-date policy restores only to another Always-up-to-date instance, never to a boxed SQL SERVER. "
  "The Azure portal now creates new instances with the 2025 policy by default, while other tools default to 2022. Set it explicitly in your infrastructure code. "
  "In a synthetic example, a university team chose Always-up-to-date to get Fabric mirroring. "
  "During acceptance, IBM Support asked for a defect to be reproduced on a certified version. There was no way back. "
  "They rebuilt the instance, reran the upgrade, and fed reporting through pipelines instead of mirroring. "
  "A question we often hear: so mirroring is risky? "
  "Mirroring is useful, but test it with your data. In another synthetic case, mirroring skipped row-version columns and truncated long descriptions over one megabyte. "
  "A row-by-row comparison of fifty key tables caught it during the reporting pilot.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "window", "title": "Managed Instance update policies", "end": "In a synthetic example", "rows": [
       {"t": "SQL Server 2022 update policy", "b": "Restore to boxed SQL SERVER: yes · default in other tools", "s": "green", "at": "other tools default to 2022"},
       {"t": "SQL Server 2025 update policy", "b": "One-way from 2022 · portal default for new instances", "s": "amber", "at": "with the 2025 policy by default"},
       {"t": "Always-up-to-date update policy", "b": "Restores only to another Always-up-to-date instance", "s": "red", "at": "the Always-up-to-date policy restores only"}],
      "side": [{"t": "Moving to a newer policy is one-way", "b": "Set the policy in code", "s": "navy", "at": "Moving to a newer policy is one-way"}],
      "note": "Policy names as Microsoft writes them"},
     {"kind": "cards", "heading": "Synthetic scenarios", "start": "In a synthetic example", "items": [
       {"t": "A university estates team", "b": "IBM asks for a certified version. There is no way back", "s": "red", "at": "In a synthetic example"},
       {"t": "Fix", "b": "Rebuild, rerun the upgrade, reporting through pipelines", "s": "green", "at": "They rebuilt the instance"},
       {"t": "A question we often hear", "b": "So mirroring is risky?", "s": "navy", "at": "A question we often hear"},
       {"t": "Test it with your data", "b": "Row-version columns skipped, long descriptions truncated: caught by a 50-table comparison", "s": "amber", "at": "test it with your data"}]}]}},

 {"id": "07", "chapter": "The Decision Matrix", "bar": "Decision matrix", "narration":
  "The decision tree removes options that can't work. The matrix ranks what's left. Nine criteria, six options, scores from one to five. "
  "The criteria are support certainty, operations effort, resilience, licence exposure, reporting, independence from OpenShift, exit flexibility, and migration effort from your source. "
  "Profile A: a Microsoft shop with a SQL SERVER source. Managed Instance scores four point three five, well ahead of the rest. Clear answer. "
  "Profile B: an ORACLE source, driven by cost. Now the top four options sit within half a point of each other. "
  "That's normal for an ORACLE estate, and it means the matrix has done its job. "
  "The decision now rests on two facts you can obtain: IBM's written support statement for each hosting model, and real licence quotes. "
  "Three rules keep it honest. An option IBM won't confirm in writing leaves the matrix. "
  "An option without tested automatic failover scores two at most on resilience. "
  "And licence scores come from quotes, never from prices found online. "
  "A question we often hear: can I use your scores as they are? "
  "Use them as a starting point only. Rescore with your own evidence, and record the weights, scores and IBM answers in your design log.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "cards", "heading": "Nine criteria, six options", "cols": 3, "end": "Profile A", "items": [
       {"t": "Support certainty", "at": "support certainty"},
       {"t": "Operations effort", "at": "operations effort"},
       {"t": "HA and DR maturity", "at": "resilience"},
       {"t": "Licence exposure", "at": "licence exposure"},
       {"t": "Reporting and Fabric", "at": "reporting, independence"},
       {"t": "Independence from OpenShift", "at": "independence from OpenShift"},
       {"t": "Exit flexibility", "at": "exit flexibility"},
       {"t": "Migration from SQL SERVER", "at": "migration effort from your source"},
       {"t": "Migration from ORACLE", "at": "migration effort from your source"}]},
     {"kind": "code2", "heading": "Two profiles", "start": "Profile A", "end": "Three rules keep it honest", "note": "Synthetic weights and scores, out of 5",
      "left": {"title": "Profile A: SQL SERVER source, Microsoft shop", "rows": [
        {"t": "Managed Instance 4.35", "s": "green", "at": "Managed Instance scores"},
        {"t": "SQL SERVER on VMs 3.65"},
        {"t": "Clear answer", "s": "blue", "at": "Clear answer"}]},
      "right": {"title": "Profile B: ORACLE source, cost-driven", "rows": [
        {"t": "Managed Instance 3.60", "at": "Profile B"},
        {"t": "DB2U 3.50", "at": "Profile B"},
        {"t": "DB2 on VMs 3.20 · ORACLE on VMs 3.15", "at": "Profile B"},
        {"t": "Within half a point", "b": "Decide on IBM's written statement and real licence quotes", "s": "amber", "at": "within half a point"}]}},
     {"kind": "cards", "heading": "Three rules keep it honest", "start": "Three rules keep it honest", "items": [
       {"t": "No written IBM support", "b": "Score 0, leave the matrix", "s": "red", "at": "An option IBM won't confirm"},
       {"t": "No tested failover", "b": "Resilience 2 at most", "s": "amber", "at": "without tested automatic failover"},
       {"t": "Licence scores from quotes", "b": "Never list prices", "s": "navy", "at": "licence scores come from quotes"},
       {"t": "A question we often hear", "b": "Use our scores as a starting point only; rescore and log", "s": "green", "at": "A question we often hear"}]}]}},

 {"id": "08", "chapter": "Cost Drivers and Questions for IBM", "bar": "Costs and questions", "narration":
  "We don't quote prices. They change with region, agreement and negotiation. "
  "What doesn't change is what drives the bill: compute sized for peaks, standby copies, licences counted under each vendor's cloud rules, "
  "storage performance, backup retention, rehearsal environments, people, and extended support while the decision drags on. "
  "Model three states: rehearsal, steady state and a disaster recovery test. Separate one-off costs from recurring ones. "
  "And price the exit, because an instance you can't restore elsewhere has a cost too. "
  "Then send IBM the written questions: what the DB2 entitlement covers, how standbys and test copies are counted, "
  "which update policies are certified, and whether your exact hosting model is supported.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "cards", "heading": "What drives the bill (no prices)", "cols": 4, "end": "Model three states", "items": [
       {"t": "Compute", "b": "Sized for peaks", "at": "compute sized for peaks"},
       {"t": "Standbys", "at": "standby copies"},
       {"t": "Licences", "b": "Each vendor's cloud rules", "s": "amber", "at": "licences counted"},
       {"t": "Storage performance", "at": "storage performance"},
       {"t": "Backup retention", "at": "backup retention"},
       {"t": "Rehearsal environments", "at": "rehearsal environments"},
       {"t": "People", "at": "people, and extended support"},
       {"t": "Extended support", "s": "red", "at": "extended support while"}]},
     {"kind": "cards", "heading": "Three habits", "start": "Model three states", "end": "Then send IBM", "items": [
       {"t": "Model three states", "b": "Rehearsal · steady state · DR test", "s": "blue", "at": "Model three states"},
       {"t": "One-off vs recurring", "s": "navy", "at": "Separate one-off costs"},
       {"t": "Price the exit", "s": "amber", "at": "price the exit"}]},
     {"kind": "check", "heading": "Written questions for IBM", "start": "Then send IBM", "items": [
       {"t": "What the DB2 entitlement covers", "at": "what the DB2 entitlement covers"},
       {"t": "How standbys and test copies are counted", "at": "how standbys and test copies"},
       {"t": "Which update policies are certified", "at": "which update policies"},
       {"t": "Your exact hosting model, in writing", "at": "whether your exact hosting model"}]}]}},

 {"id": "09", "chapter": "Close", "narration":
  "Choose the database before the cluster, and choose it with evidence, not defaults. "
  "Drop what isn't supported. Test real failures: power off nodes and fail zones, don't just delete pods. "
  "And decide with IBM's written answers and real quotes. "
  "The full guide, with the comparison table, decision tree, matrix and selection checklist, is at www.scaitechs.com, in Guides.",
  "visual": {"kind": "cards", "heading": "Three takeaways", "items": [
     {"t": "Drop what is not supported", "s": "red", "at": "Drop what isn't supported"},
     {"t": "Test the failure, not the pod", "s": "amber", "at": "Test real failures"},
     {"t": "Decide with IBM's answers and real quotes", "s": "green", "at": "decide with IBM's written answers"}]}},

 end_sec("10", 5,
  "Next in the series: choosing the Maximo database on AWS. "
  "The voice is AI-generated and the examples are synthetic. Thanks for watching.",
  title=FULL_TITLE),
]

# sequential section ids
for _k, _s in enumerate(EP["sections"]):
    _s["id"] = f"{_k:02d}"
add_disclaimer(EP)
