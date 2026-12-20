# Episode 3 content: Maximo Application Suite 9.2 on OpenShift with DB2 (remake, presenter-free narration).
# Source: Guide 03 'Maximo Application Suite 9.2 on OpenShift with DB2' v2.1 and long-video script v2.1 (scaitechs.com, Guides).
# Narration = captions. All scenarios are synthetic. Items the guide marks "to be confirmed" are phrased as "to confirm".
from series_mas92_extra import add_disclaimer, ep_meta, title_sec, end_sec

EP = ep_meta(3, "Guide 03 'Maximo Application Suite 9.2 on OpenShift with DB2' v2.1 (scaitechs.com, Guides)", version="2.1", narration="2.1")
EP["date"] = "20 December 2026"

_t = title_sec(3)
_t["narration"] = "Moving to Maximo Application Suite 9.2. Episode three: running it on Red Hat OpenShift, with DB2 underneath."

EP["sections"] = [
 _t,

 {"id": "01", "chapter": "Not a Fix Pack", "narration":
  "Here's the first thing to accept. Moving from Maximo 7.6.1.2 to Maximo Application Suite 9.2 is not a fix pack. "
  "Your business data survives almost intact. Nearly everything around it changes. "
  "The database is upgraded in place when Maximo Manage is activated against it. "
  "Around it, the runtime, platform, identity, licensing, customisation build and patching are all new. "
  "Manage 9.2 also runs on Java 25, so every custom class must be recompiled and retested. "
  "A question we often hear: so where does the time actually go on these programmes? The cluster? "
  "Usually not. The cluster is a few weeks of work. The biggest schedule risk is the customisation estate and the integrations. "
  "For a mid-sized estate, plan five to eight months, and at least two full rehearsals on a production-sized copy.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "cards", "heading": "Not a fix pack", "end": "A question we often hear", "items": [
       {"t": "Maximo 7.6.1.2", "b": "WebSphere cell · deployment manager · EAR file · VMM", "at": "Moving from Maximo 7.6.1.2"},
       {"t": "DB2 stays", "b": "Upgraded in place when Manage is activated", "s": "green", "at": "The database is upgraded in place"},
       {"t": "Maximo Application Suite 9.2", "b": "Liberty containers · operators · customisation archive · suite identity · AppPoints · Java 25", "s": "blue", "at": "are all new"}]},
     {"kind": "cards", "heading": "Where does the time go?", "start": "A question we often hear", "items": [
       {"t": "A question we often hear", "b": "Where does the time actually go? The cluster?", "s": "navy", "at": "A question we often hear"},
       {"t": "The cluster", "b": "A few weeks of work", "at": "The cluster is a few weeks"},
       {"t": "The real risk", "b": "Customisation estate and integrations", "s": "amber", "at": "The biggest schedule risk"},
       {"t": "Five to eight months", "b": "At least two full rehearsals, production-sized", "s": "blue", "at": "plan five to eight months"}]}]}},

 {"id": "02", "chapter": "The Upgrade Route", "bar": "Upgrade route", "narration":
  "The direct sources are Maximo 7.6.0.10, 7.6.1.2, or 7.6.1.3. And the database platform must stay the same. "
  "DB2 to DB2, ORACLE to ORACLE, SQL SERVER to SQL SERVER. If you're on ORACLE and want DB2, that's a separate project first. Episode one covers it. "
  "Before the first rehearsal, run the Integrity Checker and fix every error. "
  "Document and disable custom triggers, procedures and views, then reapply them. "
  "Keep the crypto property values from the old system, because Manage needs them to read encrypted data. "
  "And build the customisation archive from source control, not from a copy of the old installation folder. "
  "Then the sequence: cluster and storage, dependencies, Core, a restored copy of production on the target DB2, and Manage activated against it. "
  "Activation upgrades the schema, one way. Always rehearse on a copy, and keep the original backup.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "cards", "heading": "The upgrade route", "end": "Before the first rehearsal", "items": [
       {"t": "Direct sources", "b": "Maximo 7.6.0.10 · 7.6.1.2 · 7.6.1.3 → Maximo Manage 9.2", "s": "blue", "at": "The direct sources"},
       {"t": "Same database platform", "b": "DB2 to DB2 · ORACLE to ORACLE · SQL SERVER to SQL SERVER", "at": "the database platform must stay the same"},
       {"t": "ORACLE → DB2 in the same step", "b": "Not supported: a separate project first", "s": "red", "at": "that's a separate project first"}]},
     {"kind": "check", "heading": "Preconditions", "start": "Before the first rehearsal", "end": "Then the sequence", "items": [
       {"t": "Integrity Checker clean", "at": "run the Integrity Checker"},
       {"t": "No pending MAXOBJECTCFG / MAXSYSINDEXES changes"},
       {"t": "Custom triggers, procedures and views documented and disabled", "at": "Document and disable custom triggers"},
       {"t": "Crypto property values kept", "at": "Keep the crypto property values"},
       {"t": "Customisation archive built from source control", "at": "build the customisation archive"},
       {"t": "Java 25 rebuild", "s": "amber"}]},
     {"kind": "flow", "heading": "The sequence", "start": "Then the sequence", "nodes": [
       {"t": "Cluster and storage", "b": "OpenShift, storage classes", "at": "Then the sequence"},
       {"t": "Dependencies", "b": "MongoDB · licensing · DB2", "at": "dependencies, Core"},
       {"t": "Core 9.2", "b": "Identity, mail, certificates", "at": "Core, a restored copy"},
       {"t": "Restore", "b": "Production copy onto the target DB2", "at": "a restored copy of production"},
       {"t": "Activate Manage", "b": "Schema upgraded, images built", "s": "blue", "at": "Manage activated against it"}],
       "band": {"t": "One way only", "b": "Rehearse on a copy; keep the original backup", "s": "amber", "at": "Activation upgrades the schema"}}]}},

 {"id": "03", "chapter": "Operators", "narration":
  "Everything in the cluster is installed and kept in shape by operators. "
  "A catalog source points at IBM's Maximo Operator Catalog, refreshed roughly monthly. "
  "A subscription asks for one operator on a named channel. An install plan lists what will change. "
  "And the custom resource describes what you want: the suite, the Manage workspace, the DB2 instance. "
  "The operator keeps reconciling the cluster back to that description. "
  "So the first working rule is simple. Change the custom resource, never the child. "
  "An edit to a deployment the operator owns will be put back at the next reconcile. "
  "In one synthetic example, production Manage moved to a newer patch level in the middle of a working Tuesday, and users were logged out mid-transaction. Nobody had planned it. "
  "A question we often hear: how does that happen without anyone pressing a button? "
  "Automatic install plan approval, and a catalog source pointing at a moving tag. A routine catalog refresh did the rest. "
  "The fix: manual approval for every production subscription, and a catalog pinned to a dated version and promoted from test through change control.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "flow", "heading": "How operators work", "end": "So the first working rule", "nodes": [
       {"t": "Catalog source", "b": "IBM Maximo Operator Catalog, about monthly", "at": "A catalog source points"},
       {"t": "Subscription", "b": "One operator, named channel (9.2.x)", "at": "A subscription asks"},
       {"t": "Install plan", "b": "What will change", "at": "An install plan lists"},
       {"t": "Custom resource", "b": "Suite · Manage workspace · DB2 instance", "s": "blue", "at": "the custom resource describes"},
       {"t": "Pods", "b": "Deployments created and kept in shape", "at": "keeps reconciling"}],
       "band": {"t": "Reconcile", "b": "The operator keeps bringing the cluster back to the declared state", "s": "navy", "at": "back to that description"}},
     {"kind": "code2", "heading": "Old habit, new rule", "start": "So the first working rule", "end": "In one synthetic example",
      "left": {"title": "Maximo 7.6.1.2 habit", "rows": [
        {"t": "Edit the server, restart", "at": "Change the custom resource, never the child"},
        {"t": "Fix pack on a planned weekend"},
        {"t": "Restart to fix it"}]},
      "right": {"title": "Maximo Application Suite 9.2 rule", "rows": [
        {"t": "Change the custom resource", "s": "green", "at": "Change the custom resource, never the child"},
        {"t": "Pinned catalog, promoted test → production", "s": "green"},
        {"t": "Edits to owned deployments are put back", "s": "amber", "at": "will be put back"}]}},
     {"kind": "cards", "heading": "Synthetic scenario: an unplanned patch", "start": "In one synthetic example", "items": [
       {"t": "A logistics company", "b": "Production moved to a new patch level at 11:20 on a Tuesday", "s": "red", "at": "In one synthetic example"},
       {"t": "A question we often hear", "b": "How does that happen without anyone pressing a button?", "s": "navy", "at": "A question we often hear"},
       {"t": "Cause", "b": "Automatic install plan approval · catalog on a moving tag", "s": "amber", "at": "Automatic install plan approval"},
       {"t": "Fix", "b": "Manual approval in production · catalog pinned to a dated version", "s": "green", "at": "The fix: manual approval"}]}]}},

 {"id": "04", "chapter": "DB2 in the Cluster", "bar": "DB2 in the cluster", "narration":
  "Most clusters built with IBM's tooling run DB2 inside the cluster, through the DB2 Universal Operator. "
  "There are two kinds of custom resource. The older DB2U cluster is marked deprecated. Start new deployments on DB2U instance. "
  "You can't switch between them in place; that's a migration. "
  "Each DB2 pod needs several volumes, and the access mode can't be changed later without rebuilding the volume. "
  "Data, active logs and temporary space go on read-write-once block storage. "
  "Metadata, backups and archived logs go on read-write-many shares. "
  "The tool defaults are laboratory sizes. Size data at two and a half to three times your current database, and size archived logs from what you measure in rehearsal. "
  "Then the settings that matter. The DB2 Warehouse instance type, as in IBM's own example. Workload set to Maximo. Row-organised tables. "
  "One partition, because no suite application supports partitioned DB2. "
  "Memory requests equal to limits, on a dedicated, tainted node. "
  "And archive logging switched on, because the default is circular logging, which allows offline backups only. "
  "A question we often hear: is circular logging really that bad for a test environment? "
  "For a sandbox, it's fine. For anything needing online backup, point-in-time recovery or HADR, it's a blocker. Decide per environment.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "code2", "heading": "Two kinds of DB2 custom resource", "end": "Each DB2 pod needs",
      "left": {"title": "Db2uCluster", "rows": [
        {"t": "Older API", "b": "Deprecated in the ibm-mas db2 role", "s": "amber", "at": "The older DB2U cluster"},
        {"t": "Archive logs RWO by default"}]},
      "right": {"title": "Db2uInstance", "rows": [
        {"t": "Recommended for new deployments", "s": "green", "at": "Start new deployments"},
        {"t": "Archive logs RWX by default"},
        {"t": "No switch in place: moving between them is a migration", "s": "red", "at": "that's a migration"}]}},
     {"kind": "cards", "heading": "Volumes for each DB2 pod", "start": "Each DB2 pod needs", "end": "Then the settings that matter", "items": [
       {"t": "Access mode is fixed", "b": "Changing it means rebuilding the volume", "s": "amber", "at": "the access mode can't be changed"},
       {"t": "RWO block disks", "b": "data · activelogs · tempts · auditlogs", "s": "blue", "at": "read-write-once block storage"},
       {"t": "RWX shares", "b": "meta · archivelogs · backup", "s": "navy", "at": "read-write-many shares"},
       {"t": "Size from rehearsal", "b": "Data 2.5 to 3 × today · archive logs as measured (not the 30Gi default)", "s": "green", "at": "The tool defaults are laboratory sizes"}]},
     {"kind": "check", "heading": "Settings that matter", "start": "Then the settings that matter", "end": "A question we often hear", "items": [
       {"t": "Instance type: DB2 Warehouse (db2wh)", "at": "The DB2 Warehouse instance type"},
       {"t": "DB2_WORKLOAD = MAXIMO", "at": "Workload set to Maximo"},
       {"t": "Row-organised tables", "at": "Row-organised tables"},
       {"t": "One partition: no DB2 MPP", "at": "One partition"},
       {"t": "Memory requests = limits, dedicated tainted node", "at": "Memory requests equal to limits"},
       {"t": "Archive logging on (LOGARCHMETH1)", "s": "amber", "at": "archive logging switched on"},
       {"t": "sslConnection=true"}]},
     {"kind": "cards", "heading": "Circular logging", "start": "A question we often hear", "items": [
       {"t": "A question we often hear", "b": "Is circular logging really that bad for a test environment?", "s": "navy", "at": "A question we often hear"},
       {"t": "Sandbox", "b": "Fine", "s": "green", "at": "For a sandbox, it's fine"},
       {"t": "Online backup, point-in-time recovery, HADR", "b": "A blocker: decide per environment", "s": "red", "at": "it's a blocker"}]}]}},

 {"id": "05", "chapter": "Storage Classes: Five Rules", "bar": "Storage classes", "narration":
  "On both clouds the pattern is the same. Block disks for databases, network file shares for anything shared, and no object storage pretending to be a file system. "
  "In a synthetic example, attachments worked with one user interface pod. Scaled to three, two pods stayed pending with a volume attach error. "
  "The doc links claim sat on the cluster's default class, which was read-write-once. "
  "The fix was a read-write-many claim, a checksum-verified copy of over a terabyte, and a rule that no Manage claim uses the default class without review. "
  "Five rules prevent most incidents. Bind the volume where the pod first lands, and keep a DB2 node in every zone. "
  "Set reclaim to retain, so deleting a namespace doesn't delete the database. "
  "Size shared storage for throughput. Allow expansion. And test permissions, hard links and locking on every share. "
  "A question we often hear: why does the zone matter so much? "
  "Because a block disk lives in one zone. In one synthetic case, a node pool upgrade left the only DB2 node in zone two, while the disks sat in zone one. "
  "Every Manage pod came back. DB2 stayed pending.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "window", "title": "Storage mapping", "end": "In a synthetic example", "rows": [
       {"t": "RWO (block)", "b": "Azure: Premium SSD managed disks · AWS: EBS gp3 · OpenShift Data Foundation: Ceph RBD", "s": "blue", "at": "Block disks for databases"},
       {"t": "RWX (shared)", "b": "Azure Files Premium (NFS) or Azure NetApp Files · Amazon EFS or FSx for NetApp ONTAP · CephFS", "s": "navy", "at": "network file shares"},
       {"t": "Avoid", "b": "Blob CSI (no hard links) · object storage mounted as a file system", "s": "red", "at": "no object storage pretending"}],
      "side": [{"t": "Same pattern on both clouds", "b": "Block for databases, shares for anything shared", "at": "On both clouds"}],
      "note": "Mock-up, synthetic"},
     {"kind": "cards", "heading": "Synthetic scenario: attachments", "start": "In a synthetic example", "end": "Five rules prevent", "items": [
       {"t": "A water utility", "b": "Attachments worked on one pod, failed on three", "s": "red", "at": "In a synthetic example"},
       {"t": "Cause", "b": "Doc links claim on the default RWO class", "s": "amber", "at": "The doc links claim"},
       {"t": "Fix", "b": "RWX claim · verified copy · no default class without review", "s": "green", "at": "The fix was a read-write-many claim"}]},
     {"kind": "check", "heading": "Five rules", "start": "Five rules prevent", "end": "A question we often hear", "items": [
       {"t": "1. WaitForFirstConsumer, a DB2 node in every zone", "at": "Bind the volume where the pod first lands"},
       {"t": "2. reclaimPolicy: Retain", "at": "Set reclaim to retain"},
       {"t": "3. Size RWX for throughput", "at": "Size shared storage for throughput"},
       {"t": "4. allowVolumeExpansion: true", "at": "Allow expansion"},
       {"t": "5. Test permissions, hard links, locking", "at": "test permissions, hard links and locking"}]},
     {"kind": "cards", "heading": "Why the zone matters", "start": "A question we often hear", "items": [
       {"t": "A question we often hear", "b": "Why does the zone matter so much?", "s": "navy", "at": "A question we often hear"},
       {"t": "One zone per disk", "b": "A block disk lives in one zone", "at": "a block disk lives in one zone"},
       {"t": "Synthetic case", "b": "Disks in zone 1, only DB2 node in zone 2: DB2 Pending", "s": "red", "at": "a node pool upgrade left"}]}]}},

 {"id": "06", "chapter": "HADR: the Standby You Can Trust", "bar": "HADR", "narration":
  "Now resilience. A standby that has never been tested is a theory. Let's look at four patterns, and two ways they quietly fail. "
  "A single pod restarts in minutes, but can't survive losing its zone. "
  "HADR across zones survives that, with no committed work lost in normal operation. "
  "HADR to a second region covers a regional disaster. "
  "External DB2 on virtual machines gives your DBAs a familiar model that outlives any cluster rebuild. "
  "Near sync is the usual choice across zones in one region. Super async is for a distant recovery region. "
  "Now the failures. In one synthetic test, takeover finished in under two minutes, but users saw errors for forty. "
  "Manage still pointed at the old primary. The fix was a stable service name that always selects the current primary, and a runbook check of Manage connections after every takeover. "
  "In another, six months of green dashboards hid a broken standby. A nightly job used a non-logged load, which a standby can't replay. "
  "Set block non-logged to yes, and check tablespace state on the standby every month. "
  "A question we often hear: can we at least run reports on the standby? "
  "Technically, yes. But reads on a standby are a licence question as well as a setting. Check your entitlement first. "
  "And remember: HADR protects DB2 only. MongoDB, Core, Manage and attachments need their own recovery plan.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "cards", "heading": "Four resilience patterns", "end": "Near sync is the usual", "note": "Indicative, synthetic", "items": [
       {"t": "A. Single pod", "b": "Operator restart in minutes; lost with its zone", "s": "amber", "at": "A single pod restarts"},
       {"t": "B. In-cluster HADR across zones", "b": "Survives a zone loss", "s": "blue", "at": "HADR across zones survives"},
       {"t": "C. HADR to a second region", "b": "Regional disaster", "at": "HADR to a second region"},
       {"t": "D. External DB2 on VMs", "b": "HADR and Pacemaker; outlives cluster rebuilds", "s": "navy", "at": "External DB2 on virtual machines"}]},
     {"kind": "flow", "heading": "Synchronisation modes", "start": "Near sync is the usual", "end": "Now the failures", "nodes": [
       {"t": "SYNC", "b": "Safest, slowest"},
       {"t": "NEARSYNC", "b": "Default across zones in one region", "s": "blue", "at": "Near sync is the usual"},
       {"t": "ASYNC", "b": ""},
       {"t": "SUPERASYNC", "b": "Distant recovery region", "s": "navy", "at": "Super async is for"}]},
     {"kind": "cards", "heading": "Two quiet failures (synthetic)", "start": "Now the failures", "end": "A question we often hear", "items": [
       {"t": "A hospital estates provider", "b": "Takeover in two minutes, users down for forty", "s": "red", "at": "In one synthetic test"},
       {"t": "Fix", "b": "Stable service name for the current primary · runbook check of Manage connections", "s": "green", "at": "The fix was a stable service name"},
       {"t": "A housing maintenance group", "b": "Six months of green dashboards; three tablespaces unusable on the standby", "s": "red", "at": "six months of green dashboards"},
       {"t": "BLOCKNONLOGGED = YES", "b": "Check standby tablespace state monthly", "s": "green", "at": "Set block non-logged to yes"}]},
     {"kind": "cards", "heading": "Reports on the standby?", "start": "A question we often hear", "items": [
       {"t": "A question we often hear", "b": "Can we at least run reports on the standby?", "s": "navy", "at": "A question we often hear"},
       {"t": "A licence question", "b": "Check your entitlement first", "s": "amber", "at": "a licence question"},
       {"t": "HADR protects DB2 only", "b": "MongoDB, Core, Manage and attachments need their own plan", "s": "red", "at": "HADR protects DB2 only"}]}]}},

 {"id": "07", "chapter": "Backup Layers and Upgrade Order", "bar": "Backup and upgrades", "narration":
  "A complete backup has eight layers, from the cluster definition in Git to the keys in a vault. DB2 is only one. "
  "Keep copies outside the cluster, or a cluster loss takes them too. "
  "In one synthetic rehearsal, the database upgrade stopped five hours in. Archive logging was on, but the archive log share kept its thirty gigabyte default, and the upgrade wrote many times the daily volume. "
  "Size it from rehearsal, add a margin, and alert at seventy per cent. "
  "For later upgrades, order matters. Back up everything. Bring MongoDB and OpenShift to versions supported at both levels. "
  "Adopt the newest catalog, upgrade DB2 if needed, then Core, then each application. "
  "One trap IBM has confirmed in a technote: some versions of its install tooling set the suite routing mode to path, and after the upgrade to 9.2 the home page can't be reached. "
  "Check it's set to subdomain first.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "cards", "heading": "Eight backup layers", "cols": 4, "end": "In one synthetic rehearsal", "items": [
       {"t": "Cluster definition", "b": "In Git", "at": "from the cluster definition in Git"},
       {"t": "Operator state"},
       {"t": "Suite Core", "b": "MongoDB"},
       {"t": "Licensing"},
       {"t": "Manage database", "b": "DB2", "s": "blue", "at": "DB2 is only one"},
       {"t": "Attachments"},
       {"t": "Customisation archive"},
       {"t": "Secrets and keys", "b": "Copies off the cluster", "s": "navy", "at": "Keep copies outside the cluster"}]},
     {"kind": "cards", "heading": "Synthetic scenario: a full archive log share", "start": "In one synthetic rehearsal", "end": "For later upgrades", "items": [
       {"t": "A rail maintenance organisation", "b": "Archive log share 100 per cent full at 02:00 during rehearsal", "s": "red", "at": "In one synthetic rehearsal"},
       {"t": "Cause", "b": "30 GB default; the upgrade writes many times the daily volume", "s": "amber", "at": "kept its thirty gigabyte default"},
       {"t": "Fix", "b": "Size from rehearsal, add a margin, alert at 70%", "s": "green", "at": "Size it from rehearsal"}]},
     {"kind": "check", "heading": "Order of operations", "start": "For later upgrades", "items": [
       {"t": "1. Verified backup of every layer", "at": "Back up everything"},
       {"t": "2. MongoDB and OpenShift (EUS) to supported versions", "at": "Bring MongoDB and OpenShift"},
       {"t": "3. Newest catalog for the current release", "at": "Adopt the newest catalog"},
       {"t": "4. DB2, if the target needs it", "at": "upgrade DB2 if needed"},
       {"t": "5. Core, then each application", "at": "then Core, then each application"},
       {"t": "6. Integrity Checker, smoke and regression tests"},
       {"t": "Check Suite routingMode = subdomain before 9.2 (IBM technote 7280506)", "s": "amber", "at": "One trap IBM has confirmed"}]}]}},

 {"id": "08", "chapter": "Where to Run DB2", "bar": "Where to run DB2", "narration":
  "So where should DB2 run? In the cluster, it's the standard IBM pattern, and a good fit for new estates. "
  "On virtual machines, your DBAs keep a familiar model with HADR and Pacemaker, and the database survives any cluster rebuild. "
  "Managed services exist on AWS, but support for Manage is still to confirm. "
  "On Azure there's no Microsoft-managed DB2 service, so plan on the cluster or on virtual machines.",
  "visual": {"kind": "cards", "heading": "Where to run DB2", "items": [
     {"t": "In-cluster DB2", "b": "Universal Operator · the standard IBM pattern · good for new estates", "s": "blue", "at": "In the cluster, it's the standard"},
     {"t": "External DB2 on VMs", "b": "HADR and Pacemaker · survives any cluster rebuild", "s": "navy", "at": "On virtual machines"},
     {"t": "Managed DB2 service", "b": "On AWS; Manage support: to confirm for your release · none from Microsoft on Azure", "s": "amber", "at": "Managed services exist on AWS"}]}},

 {"id": "09", "chapter": "Checklist", "narration":
  "Here's the checklist we'd want signed before the first production build. "
  "Same database platform. Integrity Checker clean. Archive built from source on Java 25. "
  "Manual approval in production, catalog pinned. DB2U instance with the right access mode on every volume. "
  "Workload set to Maximo, archive logging on. A storage class named for every claim, set to retain. "
  "A DB2 node in every zone. Takeover rehearsed with users connected. Backups off the cluster, and a timed restore drill. "
  "A question we often hear: if I had to pick one habit? "
  "Test the production shape. None of the six scenarios was a product defect. "
  "Each came from a platform default or an untested assumption, and each was caught by a test that scaled, failed over, restored or patched the way production will.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "check", "heading": "Before the first production build", "end": "A question we often hear", "items": [
       {"t": "Same database platform", "at": "Same database platform"},
       {"t": "Integrity Checker clean", "at": "Integrity Checker clean"},
       {"t": "Archive built from source on Java 25", "at": "Archive built from source"},
       {"t": "Manual approval, catalog pinned", "at": "Manual approval in production"},
       {"t": "Db2uInstance, right access mode per volume", "at": "with the right access mode"},
       {"t": "Workload MAXIMO, archive logging on", "at": "archive logging on"},
       {"t": "Storage class per claim, Retain", "at": "A storage class named"},
       {"t": "A DB2 node in every zone", "at": "A DB2 node in every zone"},
       {"t": "Takeover rehearsed, users connected", "at": "Takeover rehearsed"},
       {"t": "Backups off the cluster, timed restore", "at": "Backups off the cluster"}]},
     {"kind": "cards", "heading": "One habit", "start": "A question we often hear", "items": [
       {"t": "A question we often hear", "b": "If I had to pick one habit?", "s": "navy", "at": "A question we often hear"},
       {"t": "Test the production shape", "b": "Scale, fail over, restore and patch the way production will", "s": "green", "at": "Test the production shape"},
       {"t": "No product defects", "b": "Platform defaults and untested assumptions", "s": "amber", "at": "None of the six scenarios"}]}]}},

 {"id": "10", "chapter": "Close", "narration":
  "Change the resource, not the pod. Put every volume on the right access mode, in the right zone, and keep it. "
  "Rehearse takeover and restore before you need them. "
  "The full guide, with every table from this video, is at www.scaitechs.com, in Guides.",
  "visual": {"kind": "cards", "heading": "Three takeaways", "items": [
     {"t": "Change the resource, not the pod", "s": "blue", "at": "Change the resource, not the pod"},
     {"t": "Right access mode, right zone, retained", "s": "navy", "at": "Put every volume"},
     {"t": "Rehearse takeover and restore", "s": "green", "at": "Rehearse takeover and restore"}]}},

 end_sec("11", 3,
  "Next in the series, episode four: OpenShift, Azure and DB2 for Maximo teams, the day-to-day view. "
  "The voice is AI-generated and the examples are synthetic. Thanks for watching.",
  title="Maximo Application Suite 9.2 on OpenShift with DB2"),
]

# sequential section ids
for _k, _s in enumerate(EP["sections"]):
    _s["id"] = f"{_k:02d}"
add_disclaimer(EP)
