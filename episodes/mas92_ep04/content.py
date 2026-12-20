# Episode 4 content: OpenShift, Azure and DB2 for Maximo Teams (remake, presenter-free narration).
# Source: Guide 04 'OpenShift, Azure and DB2 for Maximo Teams' v2.1 and long-video script v2.1 (scaitechs.com, Guides).
# Narration = captions. All scenarios are synthetic. Commands are illustrative. Items the guide marks "to be confirmed" are phrased as "to confirm".
from series_mas92_extra import add_disclaimer, ep_meta, title_sec, end_sec

EP = ep_meta(4, "Guide 04 'OpenShift, Azure and DB2 for Maximo Teams' v2.1 (scaitechs.com, Guides)", version="2.1", narration="2.1")
EP["date"] = "20 December 2026"

_t = title_sec(4)
_t["narration"] = "Moving to Maximo Application Suite 9.2. Episode four: OpenShift, Azure and DB2, for the people who will run it every day."

EP["sections"] = [
 _t,

 {"id": "01", "chapter": "Maximo Is Still Maximo", "bar": "Still Maximo", "narration":
  "If you've run Maximo for years, here's the good news. Maximo is still Maximo. "
  "Same applications, same security model, same automation scripts, integration framework and BIRT reports. What changes is the platform underneath. "
  "Red Hat OpenShift replaces the WebSphere cell. Operators replace the install runbook. "
  "The suite has a front door, called Core, for login, licences and administration, and applications such as Manage, which runs as separate bundles for users, cron, integration and reports. "
  "Data lives in DB2, plus a small MongoDB for Core settings. "
  "A question we often hear: so what do I actually need to learn first? "
  "Ten concepts, three habits, and one honest conversation about who owns what. That's this episode.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "code2", "heading": "Same Maximo, new platform", "end": "A question we often hear",
      "left": {"title": "Maximo 7.6.1.2", "rows": [
        {"t": "Applications, security, automation scripts", "b": "Integration framework · BIRT reports", "s": "green", "at": "Same applications"},
        {"t": "WebSphere cell", "b": "Deployment manager · JVM servers", "at": "replaces the WebSphere cell"},
        {"t": "Install runbook", "at": "replace the install runbook"},
        {"t": "NFS share"}]},
      "right": {"title": "Maximo Application Suite 9.2 on Azure Red Hat OpenShift", "rows": [
        {"t": "Same applications, same model", "s": "green", "at": "Same applications"},
        {"t": "Red Hat OpenShift", "b": "Operators reconcile the declared state", "s": "blue", "at": "Red Hat OpenShift replaces"},
        {"t": "Core", "b": "Login · licences · administration", "s": "navy", "at": "called Core"},
        {"t": "Manage bundles", "b": "ui · cron · mea · report", "at": "separate bundles"},
        {"t": "DB2 + MongoDB", "b": "RWO disks and RWX shares", "at": "Data lives in DB2"}]}},
     {"kind": "cards", "heading": "What to learn first", "start": "A question we often hear", "items": [
       {"t": "A question we often hear", "b": "So what do I actually need to learn first?", "s": "navy", "at": "A question we often hear"},
       {"t": "Ten concepts", "s": "blue", "at": "Ten concepts"},
       {"t": "Three habits", "s": "blue", "at": "three habits"},
       {"t": "Who owns what", "b": "One honest conversation", "s": "amber", "at": "who owns what"}]}]}},

 {"id": "02", "chapter": "Ten Concepts in Ninety Seconds", "bar": "Ten concepts", "narration":
  "A container is one packaged process, built from an image. A pod runs one or more containers together, and it's disposable. "
  "A deployment keeps the right number of pods running. A service gives those pods one internal name. "
  "A route gives them an outside address. A namespace, or project, keeps one environment's pieces together. "
  "An operator reads a custom resource, which describes what you want, and keeps creating deployments until the cluster matches it. "
  "A persistent volume claim asks a storage class for disk that survives restarts. "
  "Secrets and config maps carry passwords and settings. And nodes, the servers, come from machine sets. "
  "Behind all ten sit three habits. The operator owns the running state, so you change the declaration, not the pod. "
  "Pods are disposable, so nothing written inside a container survives a restart. "
  "And the platform is shared, so some decisions that used to be yours now belong to someone else.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "cards", "heading": "Ten concepts", "cols": 5, "end": "Behind all ten", "spot": False, "items": [
       {"t": "Container", "b": "Built from an image", "at": "A container is one packaged process"},
       {"t": "Pod", "b": "Disposable", "at": "A pod runs one or more"},
       {"t": "Deployment", "b": "Right number of pods", "at": "A deployment keeps"},
       {"t": "Service", "b": "One internal name", "at": "A service gives"},
       {"t": "Route", "b": "Outside address", "at": "A route gives"},
       {"t": "Namespace", "b": "One environment", "at": "A namespace, or project"},
       {"t": "Operator + custom resource", "b": "What you want", "s": "blue", "at": "An operator reads a custom resource"},
       {"t": "PVC + storage class", "b": "Disk that survives", "at": "A persistent volume claim"},
       {"t": "Secret + config map", "b": "Passwords and settings", "at": "Secrets and config maps"},
       {"t": "Node + MachineSet", "b": "The servers", "at": "come from machine sets"}]},
     {"kind": "cards", "heading": "Three habits", "start": "Behind all ten", "items": [
       {"t": "1. The operator owns the running state", "b": "Change the declaration, not the pod", "s": "blue", "at": "The operator owns the running state"},
       {"t": "2. Pods are disposable", "b": "Nothing inside a container survives a restart", "s": "amber", "at": "Pods are disposable, so"},
       {"t": "3. The platform is shared", "b": "Some decisions now belong to someone else", "s": "navy", "at": "the platform is shared"}]}]}},

 {"id": "03", "chapter": "Old World, New World", "bar": "Old world, new world", "narration":
  "Here's the table worth pinning next to your desk for three months. "
  "Restarting a misbehaving server becomes a rollout restart, which replaces pods one by one. "
  "Adding capacity for month-end means raising the replica count in the Manage workspace. "
  "Heap sizes, JDBC details and customisations all move into declared configuration. "
  "A fix pack becomes a move to a newer operator catalog. "
  "And instead of tailing the SystemOut log, you read pod logs, or collect a must-gather for IBM Support. "
  "Some things don't change at all. The logging application, cron task setup, and your DB2 backup commands are still there. "
  "In one synthetic example, logins slowed at month-end. An administrator scaled the user interface deployment from two pods to four, and the slowdown eased. "
  "Twenty minutes later, there were two pods again. "
  "A question we often hear: who scaled it back down? "
  "The Manage operator. It reconciled the deployment back to the two replicas declared in the workspace. "
  "The fix was to raise the count in the workspace configuration, and add a runbook line: scale bundles there, never on the deployment.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "code2", "heading": "Old world, new world", "end": "Some things don't change", "note": "Commands are illustrative",
      "left": {"title": "Maximo 7.6.1.2 on WebSphere", "rows": [
        {"t": "Restart a JVM", "at": "Restarting a misbehaving server"},
        {"t": "Add capacity for month-end", "at": "Adding capacity for month-end"},
        {"t": "Heap · maximo.properties · buildmaximoear", "at": "Heap sizes, JDBC details"},
        {"t": "Apply a fix pack", "at": "A fix pack becomes"},
        {"t": "Read SystemOut.log", "at": "instead of tailing"}]},
      "right": {"title": "Maximo Application Suite 9.2 on Azure Red Hat OpenShift", "rows": [
        {"t": "oc rollout restart deployment/<bundle>", "s": "blue", "at": "Restarting a misbehaving server"},
        {"t": "Raise bundle replicas in the ManageWorkspace", "s": "blue", "at": "Adding capacity for month-end"},
        {"t": "Workspace JVM options · JDBC in the admin dashboard · customisation archive", "s": "blue", "at": "Heap sizes, JDBC details"},
        {"t": "mas update to a newer catalog", "s": "blue", "at": "A fix pack becomes"},
        {"t": "oc logs -f <pod> · mas must-gather", "s": "blue", "at": "instead of tailing"}]}},
     {"kind": "cards", "heading": "Still the same", "start": "Some things don't change", "end": "In one synthetic example", "items": [
       {"t": "Logging application", "s": "green", "at": "The logging application"},
       {"t": "Cron Task Setup", "s": "green", "at": "cron task setup"},
       {"t": "DB2 backup commands and tablespace queries", "s": "green", "at": "your DB2 backup commands"}]},
     {"kind": "cards", "heading": "Synthetic scenario: the replica count that came back", "start": "In one synthetic example", "items": [
       {"t": "A water utility", "b": "Four ui pods at month-end: 2 → 4", "s": "amber", "at": "In one synthetic example"},
       {"t": "Twenty minutes later", "b": "4 → 2", "s": "red", "at": "Twenty minutes later"},
       {"t": "A question we often hear", "b": "Who scaled it back down? The Manage operator", "s": "navy", "at": "A question we often hear"},
       {"t": "Fix", "b": "Scale bundles in the workspace, never on the deployment", "s": "green", "at": "The fix was to raise the count"}]}]}},

 {"id": "04", "chapter": "Azure Red Hat OpenShift: Managed, Not Hands-off", "bar": "Azure Red Hat OpenShift", "narration":
  "Azure Red Hat OpenShift is managed, but not hands-off. Microsoft and Red Hat run the control plane and the platform monitoring. "
  "You add worker nodes, start upgrades, test your applications on new versions, and back up your own data. "
  "In practice, the cluster is kept alive for you. The suite, Manage, DB2, MongoDB, their backups and their monitoring are all yours. "
  "A question we often hear: can we switch the cluster off at night to save money? "
  "No. Microsoft's support policy says workers must not be scaled to zero, the cluster must not be shut down, and deallocating any virtual machine in the cluster resource group isn't supported. "
  "Savings come from right-sizing and reserved capacity. "
  "The same policy keeps at least three workers, leaves cluster operators managed, and warns against configuration changes the documentation doesn't support. "
  "Upgrades are yours to start. Check IBM's compatibility information first, upgrade non-production, then run the Manage smoke tests: "
  "login, one work order end to end, a cron task, an integration message each way, and a report. "
  "Nodes are drained one at a time, so bundles with two or more replicas stay available. Single-replica bundles blink.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "code2", "heading": "Who runs what", "end": "A question we often hear",
      "left": {"title": "Microsoft and Red Hat", "rows": [
        {"t": "Control plane", "s": "navy", "at": "run the control plane"},
        {"t": "Platform monitoring", "s": "navy", "at": "the platform monitoring"}]},
      "right": {"title": "Your organisation", "rows": [
        {"t": "Worker nodes and cluster upgrades", "s": "blue", "at": "You add worker nodes"},
        {"t": "Testing on new versions", "s": "blue", "at": "test your applications"},
        {"t": "Suite, Manage, DB2, MongoDB", "b": "Backups, monitoring, network policies", "s": "blue", "at": "are all yours"}]}},
     {"kind": "check", "heading": "Not supported on Azure Red Hat OpenShift", "start": "A question we often hear", "end": "Upgrades are yours to start", "items": [
       {"t": "Switch it off at night? No", "s": "red", "at": "A question we often hear"},
       {"t": "No scaling workers to zero, no shutdown, no deallocating VMs", "s": "red", "at": "workers must not be scaled to zero"},
       {"t": "Save with right-sizing and reserved capacity", "s": "green", "at": "Savings come from right-sizing"},
       {"t": "At least three workers and three control plane nodes", "s": "amber", "at": "keeps at least three workers"},
       {"t": "All cluster operators stay Managed", "s": "amber", "at": "leaves cluster operators managed"},
       {"t": "No undocumented MachineConfig or KubeletConfig changes", "s": "amber", "at": "warns against configuration changes"}]},
     {"kind": "flow", "heading": "Upgrades are yours to start", "start": "Upgrades are yours to start", "nodes": [
       {"t": "Check IBM compatibility", "at": "Check IBM's compatibility information"},
       {"t": "Upgrade non-production", "at": "upgrade non-production"},
       {"t": "Manage smoke tests", "b": "Login · work order · cron · messages · report", "s": "blue", "at": "run the Manage smoke tests"},
       {"t": "Production", "b": "In an agreed window", "s": "green"}],
      "band": {"t": "Nodes drained one at a time", "b": "Two or more replicas stay available; single-replica bundles blink", "s": "amber", "at": "Nodes are drained one at a time"}}]}},

 {"id": "05", "chapter": "How a Request Reaches Manage", "bar": "Request path", "narration":
  "Follow one user opening a work order. The name resolves through Azure DNS. "
  "Traffic reaches the load balancer, then the OpenShift router, which matches the host name and handles the certificate. "
  "A service balances across ready pods. A user interface pod serves the page, Core handles the login, and Manage queries DB2 over an encrypted connection. "
  "When something fails, the hop tells you where to look. "
  "A router page saying the application isn't available means no ready pod behind the service. "
  "A name resolution error is DNS, not OpenShift. "
  "Outbound traffic matters as much. Partners see your firewall or load balancer address, never a pod. Agree which one before you give out an address. "
  "In one synthetic case, every outbound purchase order failed at midnight with a handshake error. "
  "The supplier had renewed its certificate under a new authority that Manage didn't trust. "
  "In the old world, the WebSphere administrator imported the chain. In the new world, nobody owned the task. "
  "Keep one certificate register, with an owner for every entry.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "flow", "heading": "Seven hops to a work order", "w": 280, "end": "Outbound traffic matters", "nodes": [
       {"t": "1. Azure DNS", "b": "nslookup", "at": "The name resolves through Azure DNS"},
       {"t": "2. Load balancer", "b": "Firewall rules", "at": "Traffic reaches the load balancer"},
       {"t": "3. OpenShift router", "b": "TLS · oc get routes", "at": "then the OpenShift router"},
       {"t": "4. Service", "b": "oc get endpoints", "at": "A service balances"},
       {"t": "5. ui bundle pod", "b": "oc get pods", "at": "A user interface pod serves"},
       {"t": "6. Core login", "b": "Core logs", "at": "Core handles the login"},
       {"t": "7. DB2", "b": "JDBC with TLS", "s": "blue", "at": "Manage queries DB2"}],
      "band": {"t": "The hop tells you where to look", "b": "'Application not available' = no ready pod · name resolution error = DNS", "s": "navy", "at": "the hop tells you where to look"}},
     {"kind": "cards", "heading": "Outbound traffic", "start": "Outbound traffic matters", "items": [
       {"t": "Egress address", "b": "Partners see the firewall or load balancer IP, never a pod IP", "s": "navy", "at": "Partners see your firewall"},
       {"t": "A logistics business", "b": "Every purchase order to a supplier fails at midnight (synthetic)", "s": "red", "at": "In one synthetic case"},
       {"t": "Cause", "b": "New certificate authority not trusted · nobody owned the task", "s": "amber", "at": "nobody owned the task"},
       {"t": "Fix", "b": "One certificate register, an owner for every entry", "s": "green", "at": "Keep one certificate register"}]}]}},

 {"id": "06", "chapter": "DB2 Choices and Settings on Azure", "bar": "DB2 on Azure", "narration":
  "Now the database. There's no single right answer for where DB2 runs. There's the answer that meets your recovery targets with the team you have. "
  "In the cluster, DB2 is installed automatically and upgraded by the operator, but a cluster outage takes the database with it. "
  "On Azure virtual machines, your DBAs keep classic administration and mature HADR with Pacemaker, and the database survives cluster rebuilds. "
  "A sensible pattern is in-cluster for development and test, and for production whichever option meets your recovery objectives. "
  "Check one setting before anything else. The automation's default workload value is analytics. "
  "For Manage, set it to Maximo: that's what IBM's own DB2 instance example for the suite uses, and what IBM's Manage performance guidance recommends. "
  "Use the DB2 Warehouse instance type, keep row-organised tables, raise the sequence cache to fifty, and set the same time zone for DB2 and the suite. "
  "In one synthetic rehearsal, a load of 1.8 million historical work orders failed after two hours: transaction log full. "
  "DB2 still had the laboratory default of thirty gigabytes for logs, the load committed every fifty thousand rows, and archived logs shared the same volume. "
  "A question we often hear: what changed after that? "
  "Commits every thousand rows, primary and secondary logs reviewed, archived logs moved to their own volume, and a log usage alert at seventy per cent. "
  "Laboratory defaults are a starting point, never a production size.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "code2", "heading": "Where DB2 runs", "end": "Check one setting", "note": "IBM DB2 Bring Your Own Cloud on Azure: suite support to confirm",
      "left": {"title": "In-cluster DB2 (Db2u operator)", "rows": [
        {"t": "Installed and upgraded by the operator", "s": "green", "at": "In the cluster, DB2 is installed"},
        {"t": "A cluster outage takes the database", "s": "red", "at": "a cluster outage takes the database"},
        {"t": "Best fit: development and test", "s": "blue", "at": "in-cluster for development and test"}]},
      "right": {"title": "DB2 on Azure VMs", "rows": [
        {"t": "Classic DBA administration", "s": "green", "at": "your DBAs keep classic administration"},
        {"t": "Mature HADR with Pacemaker", "s": "green", "at": "mature HADR with Pacemaker"},
        {"t": "Survives cluster rebuilds", "s": "blue", "at": "survives cluster rebuilds"},
        {"t": "Production: whichever meets your recovery objectives", "s": "navy", "at": "for production whichever option"}]}},
     {"kind": "check", "heading": "Settings card", "start": "Check one setting", "end": "In one synthetic rehearsal", "items": [
       {"t": "DB2_WORKLOAD: ANALYTICS (tool default) → MAXIMO", "s": "amber", "at": "set it to Maximo"},
       {"t": "Instance type: DB2 Warehouse (db2wh)", "at": "Use the DB2 Warehouse instance type"},
       {"t": "Row-organised tables", "at": "keep row-organised tables"},
       {"t": "Sequence cache 50", "at": "raise the sequence cache"},
       {"t": "Same time zone for DB2 and the suite", "at": "set the same time zone"},
       {"t": "One partition, no MPP"}]},
     {"kind": "cards", "heading": "Synthetic scenario: transaction log full", "start": "In one synthetic rehearsal", "items": [
       {"t": "A housing association", "b": "1.8 million historical work orders, log full after two hours (SQL0964C)", "s": "red", "at": "In one synthetic rehearsal"},
       {"t": "Cause", "b": "30 GB laboratory default · commits every 50,000 rows · archived logs on the same volume", "s": "amber", "at": "the laboratory default"},
       {"t": "A question we often hear", "b": "What changed after that?", "s": "navy", "at": "A question we often hear"},
       {"t": "Fix", "b": "Commits every 1,000 rows · logs reviewed · own archive volume · alert at 70%", "s": "green", "at": "Commits every thousand rows"}]}]}},

 {"id": "07", "chapter": "Reading the Cluster", "bar": "Reading the cluster", "narration":
  "Learn to read pod status the way you once read the SystemOut log. "
  "Pending means the pod can't be placed: no room, a taint, or a storage claim not bound. "
  "Running but not ready means Liberty is still starting, or Manage can't reach DB2. "
  "Crash loop back-off means it starts and exits, again and again. "
  "Out-of-memory killed means the heap was set larger than the container allows. "
  "And check the operators daily. A failing operator doesn't stop running pods, but it stops your changes being applied. "
  "In one synthetic weekend, a heavy report and a DB2 reorganisation ran on the same node as the only cron pod. "
  "The node ran short of memory, the cron pod was evicted, and its replacement couldn't fit anywhere. "
  "Nobody noticed until Monday, when planners found no preventive maintenance work orders. "
  "A question we often hear: but wasn't the cluster monitoring green? "
  "It was. A green cluster with stopped cron tasks is still an outage. "
  "The fix was a tainted machine set for DB2, realistic requests and limits, an alert for any pod not ready for ten minutes, and a Maximo-level check that key cron tasks have run.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "window", "title": "Pod status decoder", "end": "And check the operators daily", "rows": [
       {"t": "Pending", "b": "Can't be placed: no room, a taint, an unbound claim", "s": "amber", "at": "Pending means"},
       {"t": "Running but not Ready", "b": "Liberty still starting, or can't reach DB2", "at": "Running but not ready"},
       {"t": "CrashLoopBackOff", "b": "Starts and exits, again and again", "s": "red", "at": "Crash loop back-off"},
       {"t": "OOMKilled", "b": "Heap larger than the container allows", "s": "red", "at": "Out-of-memory killed"}],
      "side": [{"t": "oc describe pod <pod>", "b": "oc logs --previous <pod>", "s": "navy", "at": "Learn to read pod status"}],
      "note": "Mock-up, synthetic"},
     {"kind": "cards", "heading": "Daily: is every operator healthy?", "start": "And check the operators daily", "end": "In one synthetic weekend", "items": [
       {"t": "oc get csv -A | grep -v Succeeded", "b": "Daily check", "s": "navy", "at": "check the operators daily"},
       {"t": "A failing operator", "b": "Running pods continue; your changes stop being applied", "s": "amber", "at": "A failing operator"}]},
     {"kind": "cards", "heading": "Synthetic scenario: a quiet weekend", "start": "In one synthetic weekend", "items": [
       {"t": "A transport operator", "b": "No preventive maintenance work orders generated over a weekend", "s": "red", "at": "In one synthetic weekend"},
       {"t": "Cause", "b": "Report and reorg on the cron pod's node · cron pod evicted, replacement Pending", "s": "amber", "at": "the cron pod was evicted"},
       {"t": "A question we often hear", "b": "But wasn't the cluster monitoring green?", "s": "navy", "at": "A question we often hear"},
       {"t": "Fix", "b": "Tainted DB2 machine set · requests and limits · not-ready alert · cron checks", "s": "green", "at": "The fix was a tainted machine set"}]}]}},

 {"id": "08", "chapter": "Who Does What", "narration":
  "The biggest change for a Maximo administrator is the line between your work and the platform team's. "
  "You own everything declared in the suite and Manage resources, and everything inside Maximo. "
  "The platform team owns the cluster, nodes, storage classes, networking and access. "
  "The DBA owns DB2 configuration, backups and restores. Security signs off certificates and identity. "
  "Agree that line in writing before go-live, including who may run a rollout restart in production.",
  "visual": {"kind": "cards", "heading": "Who does what", "items": [
     {"t": "Maximo technical administrator", "b": "Suite and Manage resources · everything inside Maximo", "s": "blue", "at": "You own everything declared"},
     {"t": "Platform team", "b": "Cluster · nodes · storage classes · networking · access", "s": "navy", "at": "The platform team owns"},
     {"t": "DBA", "b": "DB2 configuration, backups and restores", "at": "The DBA owns"},
     {"t": "Security", "b": "Certificates and identity", "at": "Security signs off"},
     {"t": "Agree it in writing", "b": "Before go-live, including who may run a rollout restart", "s": "amber", "at": "Agree that line in writing"}]}},

 {"id": "09", "chapter": "Checklist", "narration":
  "Then work the checklist. Changes made in the workspace, never on a deployment. Nothing written inside a container. "
  "DB2 on tainted nodes. Workload set to Maximo, logs sized for real loads. One certificate register. Egress addresses confirmed with partners. "
  "Alerts on pods, volumes, certificates, backups and log usage, plus Maximo checks for cron tasks and integration queues. "
  "And a timed disaster recovery rehearsal with Manage connected. "
  "A question we often hear: if I had to pick one habit? "
  "Collect the evidence before you restart anything. A restart wipes the logs that explain what went wrong. "
  "Take the previous logs and a must-gather first, then restart.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "check", "heading": "Checklist", "end": "A question we often hear", "items": [
       {"t": "Changes in the workspace, never on a deployment", "at": "Changes made in the workspace"},
       {"t": "Nothing written inside a container", "at": "Nothing written inside a container"},
       {"t": "DB2 on tainted nodes", "at": "DB2 on tainted nodes"},
       {"t": "Workload MAXIMO, logs sized for real loads", "at": "Workload set to Maximo"},
       {"t": "One certificate register", "at": "One certificate register"},
       {"t": "Egress addresses confirmed", "at": "Egress addresses confirmed"},
       {"t": "Alerts plus Maximo checks", "at": "Alerts on pods"},
       {"t": "Timed DR rehearsal, Manage connected", "at": "timed disaster recovery rehearsal"}]},
     {"kind": "cards", "heading": "One habit", "start": "A question we often hear", "items": [
       {"t": "A question we often hear", "b": "If I had to pick one habit?", "s": "navy", "at": "A question we often hear"},
       {"t": "Evidence first", "b": "A restart wipes the logs", "s": "amber", "at": "Collect the evidence"},
       {"t": "Previous logs + must-gather", "b": "Then restart", "s": "green", "at": "Take the previous logs"}]}]}},

 {"id": "10", "chapter": "Close", "narration":
  "Declare it, don't edit it. Know which hop failed, and who owns it. Size for production, and alert on what the business feels. "
  "The full guide, with the oc command sheet and the old-world, new-world table, is at www.scaitechs.com, in Guides.",
  "visual": {"kind": "cards", "heading": "Three takeaways", "items": [
     {"t": "Declare it, don't edit it", "s": "blue", "at": "Declare it, don't edit it"},
     {"t": "Know your hop, know your owner", "s": "navy", "at": "Know which hop failed"},
     {"t": "Size for production, alert like the business", "s": "green", "at": "Size for production"}]}},

 end_sec("11", 4,
  "The rest of the series is on the channel and the website. "
  "The voice is AI-generated and the examples are synthetic. Thanks for watching.",
  title="OpenShift, Azure and DB2 for Maximo Teams"),
]

# sequential section ids
for _k, _s in enumerate(EP["sections"]):
    _s["id"] = f"{_k:02d}"
add_disclaimer(EP)
