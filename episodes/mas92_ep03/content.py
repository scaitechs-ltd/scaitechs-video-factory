# Episode 3 content: Maximo Application Suite 9.2 on OpenShift with DB2.
# Source of truth: Guide03_Maximo76_to_MAS92_OpenShift_Db2_Cloud_v1.2 (scaitechs.com, Guides).
# Narration = captions. Items the guide marks "to be confirmed" are left out or phrased as "confirm with IBM".
from series_mas92_extra import add_disclaimer, ep_meta, title_sec, end_sec, fits_visual

EP = ep_meta(3, "Guide 03 'Upgrading Maximo 7.6 to Maximo Application Suite 9.2 on Red Hat OpenShift with DB2' v1.2 (scaitechs.com, Guides)", version="1.2", narration="1.1")
EP["sections"] = [
 title_sec(3),

 {"id": "01", "chapter": "Hook", "narration":
  "Moving from Maximo 7.6 to Maximo Application Suite 9.2 is not a fix pack. "
  "The business data survives largely intact, because the existing database is upgraded in place when Maximo Manage is activated against it. "
  "Almost everything around the database changes: the runtime, the deployment model, identity, storage and the way you patch. "
  "This episode walks through that change, and how to run it as a controlled programme.",
  "visual": {"kind": "cards", "heading": "Not a fix pack", "cols": 2, "items": [
     {"t": "The data survives", "b": "The database is upgraded in place on activation", "s": "green", "at": "The business data survives"},
     {"t": "Everything around it changes", "b": "Runtime · deployment · identity · storage · patching", "s": "amber", "at": "Almost everything around the database changes"}]}},

 {"id": "02", "chapter": "Where This Episode Fits", "bar": "Where it fits", "narration":
  "Here is where this episode fits. On the left is on-premises Maximo 7.6 on WebSphere. In the middle is the migration path. "
  "On the right is Maximo Application Suite 9.2 on Red Hat OpenShift, with DB2, on Azure or AWS. "
  "This episode covers the upgrade itself, and the platform that replaces the WebSphere cell.",
  "visual": fits_visual(2, "This episode: the upgrade and the platform", "Prerequisites · upgrade sequence · WebSphere to OpenShift · rehearsals",
                        "On the left is on-premises Maximo 7.6", "In the middle is the migration path", "On the right is Maximo Application Suite 9.2", "This episode covers the upgrade")},

 {"id": "03", "chapter": "Key Facts for Planning", "bar": "Key facts", "narration":
  "A few facts frame the plan. Maximo Application Suite 9.2 was released on 25 June 2026. "
  "Maximo 7.6.1 reached the end of standard support on 30 September 2025, and Maximo 7.6.0 in September 2021. "
  "The direct upgrade sources are Maximo Asset Management 7.6.0.10, 7.6.1.2 or 7.6.1.3. "
  "Maximo Manage 9.2 runs on Java 25, so custom Java classes need recompiling and retesting. "
  "And cross-platform upgrades are not supported. If the source is Oracle or SQL Server and DB2 is the target, plan a separate data migration.",
  "visual": {"kind": "cards", "heading": "Key facts for planning", "cols": 3, "items": [
     {"t": "Released 25 June 2026", "b": "Maximo Application Suite 9.2", "s": "blue", "at": "was released on 25 June 2026"},
     {"t": "7.6 out of standard support", "b": "7.6.1: 30 September 2025 · 7.6.0: September 2021", "s": "red", "at": "reached the end of standard support"},
     {"t": "Direct sources", "b": "7.6.0.10 · 7.6.1.2 · 7.6.1.3", "at": "The direct upgrade sources"},
     {"t": "Java 25", "b": "Recompile and retest custom Java", "s": "amber", "at": "runs on Java 25"},
     {"t": "Same database platform", "b": "A platform change is a separate migration", "s": "amber", "at": "cross-platform upgrades are not supported"}]}},

 {"id": "04", "chapter": "Reference Architecture", "narration":
  "Both clouds can run the same logical design. One Red Hat OpenShift cluster per environment tier, or a shared non-production cluster with namespace separation. "
  "Inside it run Suite Core and Maximo Manage, with DB2 either in the cluster through the Db2u operator, or external. "
  "Around them sit MongoDB for Core, the Suite License Service, the foundational services and a certificate manager. "
  "On Azure, Microsoft names Azure Red Hat OpenShift as the preferred platform. On AWS, the managed equivalent is Red Hat OpenShift Service on AWS, known as ROSA. "
  "Plan the network for more than 800 pods, and define both shared and single-writer storage classes. "
  "For production, prefer an even-numbered OpenShift release with extended update support.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "cards", "heading": "One logical design, two clouds", "end": "Plan the network", "items": [
       {"t": "Cluster per tier", "b": "Or a shared non-production cluster with namespaces", "at": "One Red Hat OpenShift cluster per environment tier"},
       {"t": "Core, Manage and DB2", "b": "Db2u in the cluster, or external", "s": "blue", "at": "Inside it run Suite Core"},
       {"t": "Shared services", "b": "MongoDB · Suite License Service · foundational services · certificates", "at": "Around them sit MongoDB"},
       {"t": "Azure or AWS", "b": "Azure Red Hat OpenShift · ROSA", "s": "navy", "at": "On Azure, Microsoft names"}]},
     {"kind": "cards", "heading": "Decide early", "start": "Plan the network", "items": [
       {"t": "Network", "b": "Room for more than 800 pods", "at": "more than 800 pods"},
       {"t": "Storage classes", "b": "Shared (RWX) and single-writer (RWO)", "s": "amber", "at": "define both shared"},
       {"t": "OpenShift release", "b": "Even-numbered, extended update support", "at": "prefer an even-numbered"}]}]}},

 {"id": "05", "chapter": "Prerequisites", "narration":
  "Before the upgrade, check seven prerequisites. The source must be at a supported level, with add-ons that have a Manage equivalent. "
  "The database platform stays the same: DB2 to DB2, Oracle to Oracle, SQL Server to SQL Server. "
  "Metadata must be clean, so run the Integrity Checker in report mode and fix every error. "
  "Document and disable custom triggers, procedures and views, and reapply them afterwards. "
  "Keep the Maximo 7.6 encryption property values, because Manage needs them to read encrypted data. "
  "Build the customisation archive, a zip that mirrors the old folder structure. "
  "And note what does not migrate, such as Maximo Archiving and the old LDAP synchronisation configuration.",
  "visual": {"kind": "check", "heading": "Seven prerequisites", "items": [
     {"t": "Supported source level and add-ons", "at": "The source must be at a supported level"},
     {"t": "Same database platform", "at": "The database platform stays the same"},
     {"t": "Clean metadata: Integrity Checker", "at": "Metadata must be clean"},
     {"t": "Custom triggers, procedures, views disabled", "at": "Document and disable custom triggers"},
     {"t": "Encryption property values kept", "at": "Keep the Maximo 7.6 encryption"},
     {"t": "Customisation archive built", "at": "Build the customisation archive"},
     {"t": "Unsupported items noted", "s": "amber", "at": "note what does not migrate"}]}},

 {"id": "06", "chapter": "The Upgrade Sequence", "bar": "Upgrade sequence", "narration":
  "The sequence itself has eight steps. Build the OpenShift cluster and storage classes. "
  "Install the platform dependencies, including MongoDB, the Suite License Service and DB2. "
  "Install Suite Core and configure identity, mail and certificates. "
  "Restore a copy of the production database onto the target DB2. "
  "Install Manage with the same components and industry solutions, pointed at the restored database, with the encryption keys and archive address. "
  "Activate: Manage upgrades the database and builds the server images. "
  "Rerun the Integrity Checker, and check users, attachments, reports and integrations. "
  "Then smoke test, followed by full regression and performance tests. "
  "Remember that the schema upgrade is one way. Always rehearse on a restored copy, and keep the original backup.",
  "visual": {"kind": "flow", "heading": "The upgrade sequence", "w": 300, "nodes": [
     {"t": "1. Cluster", "b": "OpenShift and storage classes", "at": "Build the OpenShift cluster"},
     {"t": "2. Dependencies", "b": "MongoDB · licensing · DB2", "at": "Install the platform dependencies"},
     {"t": "3. Suite Core", "b": "Identity, mail, certificates", "at": "Install Suite Core"},
     {"t": "4. Restore", "b": "Production copy onto DB2", "at": "Restore a copy"},
     {"t": "5. Install Manage", "b": "Same components; keys; archive", "at": "Install Manage with the same"},
     {"t": "6. Activate", "b": "Database upgraded, images built", "s": "blue", "at": "Activate: Manage upgrades"},
     {"t": "7. Verify", "b": "Integrity Checker, users, attachments", "at": "Rerun the Integrity Checker"},
     {"t": "8. Test", "b": "Smoke, regression, performance", "s": "green", "at": "Then smoke test"}],
     "band": {"t": "One way only", "b": "Rehearse on a restored copy; keep the original backup", "s": "amber", "at": "the schema upgrade is one way"}}},

 {"id": "07", "chapter": "From WebSphere to OpenShift", "bar": "WebSphere to OpenShift", "narration":
  "For teams who know WebSphere, most familiar ideas still exist, in a new place. "
  "The deployment manager becomes operators, which reconcile custom resources such as the Manage workspace. "
  "JVM clusters for user interface, integration, cron and reports become Manage server bundles, each with its own pod count. "
  "Building and deploying the EAR becomes a customisation archive, referenced by address, built on activation. "
  "Service integration bus queues become Liberty JMS, or Kafka. "
  "And log files on disk become pod logs, read with the oc command and forwarded centrally.",
  "visual": {"kind": "window", "title": "Where familiar settings now live", "rows": [
     {"t": "Deployment manager  →  Operators", "b": "Reconcile custom resources, such as the Manage workspace", "at": "The deployment manager becomes operators"},
     {"t": "JVM clusters  →  Server bundles", "b": "User interface, mea (integration), cron, report: each with its own pod count", "at": "JVM clusters for user interface"},
     {"t": "EAR build  →  Customisation archive", "b": "Referenced by address; images built on activation", "at": "Building and deploying the EAR"},
     {"t": "SIB queues  →  Liberty JMS or Kafka", "b": "The Liberty JMS server is a single pod", "at": "Service integration bus queues"},
     {"t": "Log files  →  Pod logs", "b": "Read with oc logs; forwarded centrally", "at": "log files on disk become pod logs"}],
     "side": [{"t": "Same Maximo, new platform", "b": "Configuration is declared and reconciled, not patched by hand", "s": "navy", "at": "most familiar ideas still exist"}],
     "note": "Mock-up, synthetic"}},

 {"id": "07b", "chapter": "Identity, Licences and Certificates", "bar": "Identity and trust", "narration":
  "Three areas catch teams late. First, identity. The suite handles sign-in itself, through LDAP, SAML or OpenID Connect, and the old directory synchronisation set-up does not migrate. "
  "Map every human and system account before the first rehearsal, and move integrations to API keys. "
  "Treat any RMI-based batch client as a rewrite item. "
  "Second, licences. AppPoints replace named and concurrent Maximo licences, so build the licence model from real login data, not from the old contract. "
  "Third, certificates. Trust now runs in three directions: inbound routes, outbound end points and internal services. "
  "Use a custom domain with certificates you control, and register every outbound end point early.",
  "visual": {"kind": "cards", "heading": "Identity, licences and certificates", "items": [
     {"t": "Identity", "b": "LDAP, SAML or OpenID Connect · map every account · API keys for integrations", "s": "blue", "at": "First, identity"},
     {"t": "RMI clients", "b": "Rewrite items", "s": "red", "at": "RMI-based batch client"},
     {"t": "AppPoints", "b": "Licence model from real login data", "s": "amber", "at": "Second, licences"},
     {"t": "Certificates", "b": "Inbound, outbound, internal · custom domain", "s": "navy", "at": "Third, certificates"}]}},

 {"id": "08", "chapter": "Pitfalls for WebSphere Teams", "bar": "Pitfalls", "narration":
  "Experienced teams fall into the same traps. Editing a live pod: the operator reverts it at the next reconcile. "
  "A JVM heap close to the pod memory limit: the pod is killed for running out of memory. "
  "Running critical integrations on the Liberty JMS server, which is a single pod and not highly available. "
  "Automatic approval of operator updates, which can upgrade production unexpectedly. "
  "Forgetting egress: a locked-down cluster cannot reach mail, directory or partner end points until rules are opened. "
  "And restarting to fix everything. Deleting a pod is the new restart, and it hides the evidence, so collect logs and events first.",
  "visual": {"kind": "cards", "heading": "Pitfalls for WebSphere teams", "cols": 3, "items": [
     {"t": "Editing live pods", "b": "Reverted at the next reconcile", "s": "red", "at": "Editing a live pod"},
     {"t": "Heap near the pod limit", "b": "Out-of-memory kills", "s": "red", "at": "A JVM heap close to"},
     {"t": "Single-pod JMS", "b": "Not highly available", "s": "amber", "at": "single pod and not highly available"},
     {"t": "Auto-approved updates", "b": "Manual approval in production", "s": "amber", "at": "Automatic approval of operator updates"},
     {"t": "Egress forgotten", "b": "Mail, directory, partners blocked", "s": "amber", "at": "Forgetting egress"},
     {"t": "Restart first", "b": "Collect logs and events first", "s": "red", "at": "restarting to fix everything"}]}},

 {"id": "09", "chapter": "Shape of the Programme", "bar": "The programme", "narration":
  "For most organisations, we recommend a three-phase programme. "
  "A platform foundation phase: cluster, storage, DB2, MongoDB, identity and certificates. "
  "An upgrade rehearsal phase, with at least two full rehearsals on a production-sized copy of the database. "
  "And a cutover phase, with a defined fallback window. "
  "For a mid-sized estate with moderate customisation, five to eight months of elapsed time is realistic. "
  "Plan a four to six week ramp-up for WebSphere administrators, paired with platform engineers. "
  "And raise firewall and DNS requests in week one, because they often take longer than the build.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "flow", "heading": "A three-phase programme", "end": "For a mid-sized estate", "nodes": [
       {"t": "Foundation", "b": "Cluster · storage · DB2 · MongoDB · identity · certificates", "at": "A platform foundation phase"},
       {"t": "Rehearsal", "b": "At least two full rehearsals, production-sized", "s": "blue", "at": "An upgrade rehearsal phase"},
       {"t": "Cutover", "b": "With a defined fallback window", "s": "green", "at": "And a cutover phase"}]},
     {"kind": "cards", "heading": "Time and people", "start": "For a mid-sized estate", "items": [
       {"t": "Five to eight months", "b": "Mid-sized estate, moderate customisation", "s": "navy", "at": "five to eight months"},
       {"t": "Four to six week ramp-up", "b": "Administrators paired with platform engineers", "at": "four to six week ramp-up"},
       {"t": "Week one requests", "b": "Firewall and DNS", "s": "amber", "at": "raise firewall and DNS requests"}]}]}},

 {"id": "10", "chapter": "Tips", "narration":
  "A few tips. Restore the Maximo 7.6 database on the target DB2 early, and run the Integrity Checker there. "
  "Keep a one-page decision log for storage classes and access modes, which cannot easily be changed later. "
  "Script the attachment copy, and run it incrementally during rehearsals. "
  "Separate the user interface, integration, cron and report bundles from the first non-production environment. "
  "Turn on DB2 archive logging before the first rehearsal. "
  "Keep a do not edit pods rule visible on the team board. "
  "And build a synthetic smoke-test pack: one work order lifecycle, one purchase order, one message each way, and one report.",
  "visual": {"kind": "cards", "heading": "Tips", "cols": 3, "items": [
     {"t": "Restore early", "b": "Run the Integrity Checker on the target", "at": "Restore the Maximo 7.6 database"},
     {"t": "Decision log", "b": "Storage classes and access modes", "at": "one-page decision log"},
     {"t": "Incremental attachments", "b": "Only the delta at cutover", "at": "Script the attachment copy"},
     {"t": "Separate bundles early", "b": "Realistic performance tests", "at": "Separate the user interface"},
     {"t": "Archive logging", "b": "Before the first rehearsal", "s": "amber", "at": "Turn on DB2 archive logging"},
     {"t": "Smoke-test pack", "b": "Work order, purchase order, messages, report", "s": "green", "at": "synthetic smoke-test pack"}]}},

 {"id": "11", "chapter": "Checklist", "narration":
  "Here is a short checklist. Source at a supported level, on the same database platform. OpenShift version checked against the IBM compatibility report. "
  "Storage classes defined and tested. Customisation archive built on Java 25 from source control. "
  "Server bundles separated and sized. Operator catalog pinned, with manual approval in production. "
  "Two timed rehearsals complete. And the fallback plan and go or no-go criteria signed off.",
  "visual": {"kind": "check", "heading": "Checklist", "items": [
     {"t": "Supported source, same database platform", "at": "Source at a supported level"},
     {"t": "OpenShift version checked", "at": "OpenShift version checked"},
     {"t": "Storage classes defined and tested", "at": "Storage classes defined"},
     {"t": "Archive built on Java 25", "at": "Customisation archive built"},
     {"t": "Bundles separated and sized", "at": "Server bundles separated"},
     {"t": "Catalog pinned, manual approval", "at": "Operator catalog pinned"},
     {"t": "Two timed rehearsals", "at": "Two timed rehearsals"},
     {"t": "Fallback and go or no-go signed off", "at": "fallback plan"}]}},

 end_sec("12", 3,
  "Read the full guide, with the mapping table, the day-two runbook outline and a worked example, at www.scaitechs.com, in Guides. "
  "Next in the series, episode four: OpenShift, Azure and DB2 for Maximo teams. Subscribe to follow the series. Thanks for watching.",
  title="Maximo Application Suite 9.2 on OpenShift with DB2"),
]

# sequential section ids
for _k, _s in enumerate(EP["sections"]):
    _s["id"] = f"{_k:02d}"
add_disclaimer(EP)
