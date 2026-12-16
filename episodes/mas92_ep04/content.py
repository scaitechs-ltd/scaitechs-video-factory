# Episode 4 content: OpenShift, Azure and DB2 for Maximo Teams.
# Source of truth: Guide04_MAS92_OpenShift_Azure_Db2_Primer_v1.2 (scaitechs.com, Guides).
# Narration = captions. Items the guide marks "to be confirmed" are left out or phrased as "confirm with IBM".
from series_mas92_extra import add_disclaimer, ep_meta, title_sec, end_sec, fits_visual

EP = ep_meta(4, "Guide 04 'Maximo Application Suite 9.2 on Red Hat OpenShift, Azure and DB2: a practitioner's primer' v1.2 (scaitechs.com, Guides)", version="1.3", narration="1.2")
EP["sections"] = [
 title_sec(4),

 {"id": "01", "chapter": "Hook", "narration":
  "You know Maximo well. You have tuned WebSphere, written automation scripts and fixed integrations at two in the morning. "
  "But you have never run Maximo on containers. "
  "This episode gives you the vocabulary, the shape of the platform and the daily habits you need. "
  "With them, you can explain the target design to your team, ask platform engineers the right questions, and spot common mistakes early.",
  "visual": {"kind": "cards", "heading": "A primer for Maximo people", "items": [
     {"t": "You know Maximo", "b": "WebSphere, scripts, integrations", "s": "green", "at": "You know Maximo well"},
     {"t": "Containers are new", "b": "A different vocabulary and different habits", "s": "amber", "at": "never run Maximo on containers"},
     {"t": "This episode", "b": "Vocabulary · shape · daily habits", "s": "navy", "at": "This episode gives you"}]}},

 {"id": "02", "chapter": "Where This Episode Fits", "bar": "Where it fits", "narration":
  "Here is where this episode fits. On the left is on-premises Maximo 7.6. In the middle is the migration path. "
  "On the right is Maximo Application Suite 9.2 on Red Hat OpenShift. "
  "This episode covers the target platform: OpenShift, Azure and DB2, explained for Maximo teams.",
  "visual": fits_visual(2, "This episode: the target platform", "Ten OpenShift concepts · Azure specifics · DB2 choices · install · day-two habits",
                        "On the left is on-premises Maximo 7.6", "In the middle is the migration path", "On the right is Maximo Application Suite 9.2", "This episode covers the target platform")},

 {"id": "03", "chapter": "Ten Concepts, Part One", "bar": "Ten concepts (1)", "narration":
  "Start with ten concepts. A container is a packaged application with everything it needs to run. "
  "A pod is one or more containers that run together, and it is the unit that starts, stops and moves between machines. "
  "A deployment keeps a set number of identical pods running, and replaces any that fail. "
  "A service gives those pods one stable internal name. "
  "And a route publishes a service to the outside world with a host name, so users and partners can reach it.",
  "visual": {"kind": "cards", "heading": "Ten concepts: part one", "cols": 5, "items": [
     {"t": "Container", "b": "A packaged application", "at": "A container is"},
     {"t": "Pod", "b": "Containers that run together; starts, stops, moves", "at": "A pod is"},
     {"t": "Deployment", "b": "Keeps a set number of pods running", "at": "A deployment keeps"},
     {"t": "Service", "b": "One stable internal name", "at": "A service gives"},
     {"t": "Route", "b": "An external host name", "at": "a route publishes"}]}},

 {"id": "04", "chapter": "Ten Concepts, Part Two", "bar": "Ten concepts (2)", "narration":
  "Five more. A namespace, also called a project, groups related resources and permissions. "
  "An operator is software that installs and runs an application, by reading a custom resource that describes what you want. "
  "A persistent volume claim asks for storage, and a storage class says what kind of storage it gets. "
  "Secrets and config maps hold passwords and settings outside the container image. "
  "And nodes are the machines, created in groups by MachineSets. "
  "Here is how they fit together. A MachineSet gives you nodes. An operator reads a custom resource and creates deployments in a namespace. "
  "Pods get settings from config maps and secrets, storage from claims, an internal name from a service, and an external address from a route.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "cards", "heading": "Ten concepts: part two", "end": "Here is how they fit together", "cols": 5, "items": [
       {"t": "Namespace", "b": "Groups resources and permissions", "at": "A namespace, also called"},
       {"t": "Operator", "b": "Reads a custom resource, runs the application", "s": "blue", "at": "An operator is software"},
       {"t": "Volume claim and storage class", "b": "Storage, and its kind", "at": "A persistent volume claim"},
       {"t": "Secret and config map", "b": "Passwords and settings", "at": "Secrets and config maps"},
       {"t": "Node and MachineSet", "b": "Machines, created in groups", "at": "nodes are the machines"}]},
     {"kind": "flow", "heading": "How the ten fit together", "start": "Here is how they fit together", "nodes": [
       {"t": "MachineSet", "b": "Gives you nodes", "at": "A MachineSet gives you nodes"},
       {"t": "Operator", "b": "Reads a custom resource", "s": "blue", "at": "An operator reads a custom resource"},
       {"t": "Deployments and pods", "b": "In a namespace", "at": "creates deployments in a namespace"},
       {"t": "Settings and storage", "b": "Config maps, secrets, claims", "at": "Pods get settings"},
       {"t": "Service and route", "b": "Internal name, external address", "s": "green", "at": "an external address from a route"}]}]}},

 {"id": "05", "chapter": "How the Suite Is Assembled", "bar": "The four layers", "narration":
  "Now picture the suite as four layers. At the bottom is infrastructure: an Azure virtual network, load balancers, DNS, and disk and file storage. "
  "Above it is the platform: Red Hat OpenShift, normally Azure Red Hat OpenShift, with its nodes, router, registry and monitoring. "
  "Next come the shared services: the certificate manager, MongoDB for Core settings, the Suite License Service for AppPoints, and DB2 through the Db2u operator. "
  "At the top sit Suite Core, which handles sign-in, licences and administration, and Maximo Manage, the application you know, running as several server bundles.",
  "visual": {"kind": "flow", "heading": "Four layers, bottom to top", "nodes": [
     {"t": "Infrastructure", "b": "Virtual network · load balancers · DNS · disk and file storage", "at": "At the bottom is infrastructure"},
     {"t": "Platform", "b": "Azure Red Hat OpenShift · nodes · router · registry · monitoring", "at": "Above it is the platform"},
     {"t": "Shared services", "b": "Certificates · MongoDB · Suite License Service · Db2u", "at": "Next come the shared services"},
     {"t": "Suite and applications", "b": "Suite Core · Maximo Manage server bundles", "s": "blue", "at": "At the top sit Suite Core"}]}},

 {"id": "06", "chapter": "Azure Specifics", "narration":
  "On Azure, Microsoft states that Azure Red Hat OpenShift is the preferred platform for the suite, where it meets your needs. "
  "Microsoft and Red Hat run the control plane, with a single joint support route. Self-managed OpenShift is for cases that need more control. "
  "Storage comes in two flavours. Block disks, Azure Disk Premium SSD, serve databases. Azure Files Premium over NFS serves anything shared. "
  "Avoid Azure Blob storage through CSI, and SMB file shares, because they lack the hard links some pods need. "
  "The secure transfer required setting on the storage account blocks NFS mounts. "
  "Check your virtual CPU quota first, because 44 cores is the install minimum. "
  "And create new clusters with managed identities, because you cannot convert later.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "cards", "heading": "Azure Red Hat OpenShift", "end": "Storage comes in two flavours", "cols": 2, "items": [
       {"t": "Preferred platform", "b": "Per Microsoft, where it meets your needs", "s": "blue", "at": "Azure Red Hat OpenShift is the preferred"},
       {"t": "Joint support", "b": "Microsoft and Red Hat run the control plane", "at": "Microsoft and Red Hat run"}]},
     {"kind": "cards", "heading": "Storage and set-up traps", "start": "Storage comes in two flavours", "cols": 3, "items": [
       {"t": "Block: Premium SSD", "b": "Databases (ReadWriteOnce)", "s": "green", "at": "Block disks"},
       {"t": "Shared: Azure Files NFS", "b": "Doclinks, DB2 metadata (ReadWriteMany)", "s": "green", "at": "Azure Files Premium over NFS"},
       {"t": "Avoid Blob CSI and SMB", "b": "No hard links", "s": "red", "at": "Avoid Azure Blob storage"},
       {"t": "Secure transfer setting", "b": "Blocks NFS mounts", "s": "amber", "at": "secure transfer required"},
       {"t": "44-core quota", "b": "The install minimum", "s": "amber", "at": "44 cores"},
       {"t": "Managed identities", "b": "At creation; no later conversion", "s": "amber", "at": "managed identities"}]}]}},

 {"id": "07", "chapter": "DB2 Choices and Settings", "bar": "DB2 choices", "narration":
  "For DB2 on Azure there are two established routes. In-cluster Db2u, installed by the Maximo Application Suite command-line tool or the Ansible collection. "
  "Or DB2 on Azure virtual machines, run by your DBA team, with HADR and Pacemaker for high availability. "
  "A managed DB2 offering in your own Azure subscription also exists, but confirm suite support with IBM. "
  "Whatever the route, check the Manage settings. Use row-organised tables. "
  "Set the DB2 workload to Maximo, because the automation defaults to an analytics setting. "
  "Increase the sequence cache to 50. Keep the DB2 and Manage server time zones identical. "
  "Give DB2 a dedicated, tainted MachineSet. And run the DB2 setup for Manage before users arrive.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "cards", "heading": "DB2 routes on Azure", "end": "Whatever the route", "items": [
       {"t": "In-cluster Db2u", "b": "Installed by the mas CLI or Ansible", "s": "blue", "at": "In-cluster Db2u"},
       {"t": "DB2 on Azure VMs", "b": "Your DBAs · HADR with Pacemaker", "at": "DB2 on Azure virtual machines"},
       {"t": "Managed DB2 in your subscription", "b": "Confirm suite support with IBM", "s": "amber", "at": "A managed DB2 offering"}]},
     {"kind": "check", "heading": "Manage settings to check", "start": "Whatever the route", "items": [
       {"t": "Row-organised tables", "at": "Use row-organised tables"},
       {"t": "DB2 workload set to Maximo, not analytics", "s": "amber", "at": "Set the DB2 workload to Maximo"},
       {"t": "Sequence cache 50", "at": "sequence cache to 50"},
       {"t": "DB2 and Manage time zones identical", "at": "time zones identical"},
       {"t": "Dedicated, tainted MachineSet for DB2", "at": "dedicated, tainted MachineSet"},
       {"t": "DB2 setup for Manage before users arrive", "at": "run the DB2 setup for Manage"}]}]}},

 {"id": "07b", "chapter": "DNS, Certificates and Cost", "bar": "DNS and cost", "narration":
  "Two more Azure topics matter early: DNS and cost. The default cluster domain produces browser trust warnings, because its certificate authority is not trusted. "
  "For anything beyond a sandbox, delegate a sub-domain you control to an Azure DNS zone, and use your own certificates. "
  "On cost, the Azure Red Hat OpenShift licence is billed per worker virtual CPU, and both licence and machines can be reserved. "
  "Fewer, larger worker nodes waste less to per-node overhead. "
  "Scale non-production machine sets down out of hours, and share one non-production cluster across environments by namespace where policy allows.",
  "visual": {"kind": "cards", "heading": "DNS, certificates and cost levers", "cols": 3, "items": [
     {"t": "Custom domain", "b": "Delegated sub-domain; your own certificates", "s": "amber", "at": "delegate a sub-domain"},
     {"t": "Licence per worker vCPU", "b": "Reserve licence and machines", "at": "billed per worker virtual CPU"},
     {"t": "Fewer, larger workers", "b": "Less per-node overhead", "s": "green", "at": "Fewer, larger worker nodes"},
     {"t": "Scale down out of hours", "b": "Non-production machine sets", "s": "green", "at": "Scale non-production machine sets"},
     {"t": "Shared non-production", "b": "One cluster, namespaces per environment", "at": "share one non-production cluster"}]}},

 {"id": "08", "chapter": "Install with the mas CLI", "bar": "Install flow", "narration":
  "The install is driven by the Maximo Application Suite command-line tool, which runs as a container. "
  "Prepare your entitlement key and the AppPoint licence file. Have a cluster ready, with both storage classes, DNS and a certificate approach decided. "
  "Choose the operator catalog version, and keep OpenShift, catalog and tool versions aligned. "
  "Run the tool and answer the prompts. Before it starts, it prints an equivalent non-interactive command. "
  "Save it in source control: it becomes your repeatable build for every environment. "
  "Then watch the pipeline install the dependencies, then Core, then Manage, and verify each route.",
  "visual": {"kind": "flow", "heading": "Install with the mas CLI", "w": 320, "nodes": [
     {"t": "Entitlements", "b": "Entitlement key · AppPoint licence file", "at": "Prepare your entitlement key"},
     {"t": "Cluster ready", "b": "Storage classes · DNS · certificates", "at": "Have a cluster ready"},
     {"t": "Catalog", "b": "Versions aligned", "at": "Choose the operator catalog"},
     {"t": "Run and answer", "b": "Interactive prompts", "at": "Run the tool and answer"},
     {"t": "Save the command", "b": "Repeatable build in source control", "s": "green", "at": "Save it in source control"},
     {"t": "Watch and verify", "b": "Dependencies, Core, Manage, routes", "at": "watch the pipeline"}]}},

 {"id": "09", "chapter": "Day-Two Habits", "bar": "Day-two habits", "narration":
  "Day-two operations need new habits. Your daily tools are the OpenShift console and the oc command: get pods, read logs, read events, describe, and restart a rollout. "
  "When something fails, read the events first, because they answer most questions. "
  "Run must-gather before opening a support case, and attach the output. "
  "Never change a running pod. Customisations go into the build, through the customisation archive, never onto a live server. "
  "And expect smaller, more frequent upgrades: several catalog updates a year, rather than one big upgrade every few years.",
  "visual": {"kind": "cards", "heading": "Day-two habits", "cols": 3, "items": [
     {"t": "Console and oc", "b": "Pods · logs · events · describe · rollout restart", "s": "blue", "at": "Your daily tools"},
     {"t": "Events first", "b": "They answer most questions", "s": "green", "at": "read the events first"},
     {"t": "must-gather", "b": "Before every support case", "at": "Run must-gather"},
     {"t": "Never change a running pod", "b": "Customisations go into the build", "s": "red", "at": "Never change a running pod"},
     {"t": "Smaller, frequent upgrades", "b": "Several catalog updates a year", "s": "navy", "at": "expect smaller, more frequent upgrades"}]}},

 {"id": "10", "chapter": "Pitfalls", "narration":
  "A few pitfalls appear again and again. In-cluster Kafka data is likely to be lost in a disaster recovery. "
  "The default cluster domain, left beyond a sandbox, gives untrusted certificates that break users and integrations. "
  "Moving DB2 from version 11 to 12 without a licence file fails or falls back to a trial. "
  "Partner sources report that some user management interfaces are removed in 9.2, so check integrations before upgrading. "
  "Storage access modes and the administrative permission mode cannot be changed later without data loss. "
  "And skipping releases: 9.0 must go through 9.1 to reach 9.2.",
  "visual": {"kind": "cards", "heading": "Pitfalls", "cols": 3, "items": [
     {"t": "In-cluster Kafka in DR", "b": "Data likely lost", "s": "red", "at": "In-cluster Kafka"},
     {"t": "Default domain", "b": "Untrusted certificates", "s": "red", "at": "The default cluster domain"},
     {"t": "DB2 11 to 12, no licence file", "b": "Fails or falls back to trial", "s": "amber", "at": "without a licence file"},
     {"t": "Removed user interfaces", "b": "Check integrations first", "s": "amber", "at": "some user management interfaces"},
     {"t": "Irreversible choices", "b": "Access modes, permission mode", "s": "red", "at": "cannot be changed later"},
     {"t": "Skipping releases", "b": "9.0 goes through 9.1", "s": "amber", "at": "skipping releases"}]}},

 {"id": "11", "chapter": "Talking Points for the Team", "bar": "Talking points", "narration":
  "Finally, talking points for your team. Maximo is still Maximo: Manage 9.2 is the application we know, now in containers. "
  "What changes is the platform: operators replace the install runbook, and configuration is declared, not patched by hand. "
  "Core is the front door for sign-in, licences and administration. Manage runs as separate bundles that scale independently. "
  "Data lives in DB2 and a small MongoDB. Every environment is built from the same command and catalog version. "
  "And the first risks are the OpenShift version, storage, DNS and certificates, Java 25 and removed interfaces.",
  "visual": {"kind": "check", "heading": "Talking points", "items": [
     {"t": "Maximo is still Maximo, now in containers", "at": "Maximo is still Maximo"},
     {"t": "Operators replace the install runbook", "at": "What changes is the platform"},
     {"t": "Core: sign-in, licences, administration", "at": "Core is the front door"},
     {"t": "Data in DB2 and a small MongoDB", "at": "Data lives in DB2"},
     {"t": "Same command and catalog everywhere", "at": "Every environment is built"},
     {"t": "First risks: version, storage, DNS, certificates, Java 25", "s": "amber", "at": "the first risks"}]}},

 end_sec("12", 4,
  "Read the full primer, with the command cheat sheet, the learning pack and a weekend study plan, at www.scaitechs.com, in Guides. "
  "Next in the series, episode five: choosing the Maximo database on Azure. Subscribe to follow the series. Thanks for watching."),
]

# sequential section ids
for _k, _s in enumerate(EP["sections"]):
    _s["id"] = f"{_k:02d}"
add_disclaimer(EP)
