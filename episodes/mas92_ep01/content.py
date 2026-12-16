# Episode 1 content: Moving Maximo 7.6 from Oracle to DB2 on Azure.
# Source of truth: Guide01_Oracle_to_Db2_Azure_MAS92_v1.2 (scaitechs.com, Guides).
# Narration = captions. Items the guide marks "to be confirmed" are left out or phrased as "confirm with IBM".
from series_mas92_extra import add_disclaimer, ep_meta, title_sec, end_sec, fits_visual

EP = ep_meta(1, "Guide 01 'Moving Maximo 7.6 from Oracle to DB2 on Azure' v1.2 (scaitechs.com, Guides)", version="1.2", narration="1.1")
EP["sections"] = [
 title_sec(1),

 {"id": "01", "chapter": "Hook", "narration":
  "Many Maximo 7.6 estates still run on Oracle. IBM stopped fixes and support for Maximo 7.6.0 on 30 September 2021, so the move to Maximo Application Suite is already overdue. "
  "At the same time, many teams want to leave Oracle and land on DB2 in Azure. "
  "This episode shows how to do both, without turning one hard project into two failed ones.",
  "visual": {"kind": "cards", "heading": "Two changes, one programme", "items": [
     {"t": "Out of support", "b": "Maximo 7.6.0: no IBM fixes since 30 September 2021", "s": "red", "at": "IBM stopped fixes"},
     {"t": "Leave Oracle", "b": "Land on DB2 in Azure", "s": "blue", "at": "many teams want to leave Oracle"},
     {"t": "Keep them apart", "b": "Two controlled steps, not one risky leap", "s": "navy", "at": "without turning one hard project"}]}},

 {"id": "02", "chapter": "Where This Episode Fits", "bar": "Where it fits", "narration":
  "Here is where this episode fits. On the left is on-premises Maximo 7.6, with its WebSphere servers, its database, its reports and integrations. "
  "In the middle is the migration path. On the right is Maximo Application Suite 9.2 on Red Hat OpenShift, on Azure or AWS. "
  "This episode covers the database: moving the Maximo data from Oracle to DB2, with Azure as the target.",
  "visual": fits_visual(1, "This episode: the database move", "Oracle to DB2 · target on Azure · before or after the upgrade, never inside it",
                        "On the left is on-premises Maximo 7.6", "In the middle is the migration path", "On the right is Maximo Application Suite 9.2", "This episode covers the database")},

 {"id": "03", "chapter": "Why Move Off Oracle", "narration":
  "First, a fact that surprises people. Oracle is not forced out. Maximo Manage still supports Oracle, SQL Server and DB2. "
  "Moving to DB2 is a choice, driven by cost, operating model and alignment with the suite. "
  "The main reasons are clear. You remove a separately licensed Oracle estate. You align with the database that IBM's own tooling deploys and automates by default. "
  "And you simplify the Azure landing zone. "
  "Be careful with the business case, though. Moving Oracle to Azure does not remove its licence cost, and the DB2 entitlement under the suite should be confirmed with IBM in writing. "
  "Staying on Oracle is reasonable too. That applies with an enterprise Oracle agreement with spare capacity, or a strong Oracle DBA team. "
  "It also applies with a heavy PL/SQL estate that would cost more to convert than the licence saving.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "cards", "heading": "Why move to DB2", "end": "Be careful with the business case", "items": [
       {"t": "Oracle is not forced out", "b": "Manage supports Oracle, SQL Server and DB2", "s": "amber", "at": "Oracle is not forced out"},
       {"t": "Licence", "b": "Remove a separately licensed Oracle estate", "s": "green", "at": "You remove a separately licensed"},
       {"t": "Alignment", "b": "The database IBM's tooling deploys and automates", "s": "green", "at": "You align with the database"},
       {"t": "Landing zone", "b": "A simpler Azure design", "s": "green", "at": "simplify the Azure landing zone"}]},
     {"kind": "cards", "heading": "Check the case, and know when to stay", "start": "Be careful with the business case", "cols": 2, "items": [
       {"t": "Oracle on Azure still costs", "b": "Licensing follows Oracle's own cloud policy", "s": "amber", "at": "Moving Oracle to Azure does not remove"},
       {"t": "DB2 entitlement", "b": "Confirm with IBM in writing", "s": "amber", "at": "the DB2 entitlement under the suite"},
       {"t": "Stay: agreement and skills", "b": "Spare Oracle capacity, a strong DBA team", "s": "navy", "at": "Staying on Oracle is reasonable"},
       {"t": "Stay: heavy PL/SQL", "b": "Conversion costs more than the saving", "s": "navy", "at": "heavy PL/SQL estate"}]}]}},

 {"id": "04", "chapter": "The Rule That Shapes the Plan", "bar": "The sequencing rule", "narration":
  "One IBM rule shapes everything. You cannot upgrade an Oracle-based Maximo Asset Management into a DB2-based Maximo Manage. "
  "The platform change is a separate migration, done either before the upgrade or after it, never inside it. "
  "There is also no IBM-documented procedure for converting a Maximo database from Oracle to DB2. "
  "Community methods exist, but prove them in your own rehearsals and confirm them with IBM Support. "
  "That leaves three sequencing options. Option one: upgrade on Oracle, then convert to DB2. "
  "Option two: convert to DB2 on Maximo 7.6, then upgrade. "
  "Option three: a single combined move, which is not an IBM upgrade path. "
  "Our view is to choose between options one and two. Option one suits estates whose Oracle licence can run a few more months, with a heavy PL/SQL inventory. "
  "Option two suits estates where Oracle must be retired early. Keep option three for estates that are being redesigned anyway.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "cards", "heading": "The rule that shapes the plan", "end": "That leaves three sequencing options", "cols": 3, "items": [
       {"t": "No platform change in the upgrade", "b": "Oracle-based 7.6 cannot become DB2-based Manage in one step", "s": "red", "at": "You cannot upgrade an Oracle-based"},
       {"t": "A separate migration", "b": "Before or after the upgrade, never inside it", "s": "navy", "at": "The platform change is a separate migration"},
       {"t": "No IBM conversion procedure", "b": "Prove community methods in rehearsal; confirm with IBM Support", "s": "amber", "at": "no IBM-documented procedure"}]},
     {"kind": "cards", "heading": "Three sequencing options", "start": "That leaves three sequencing options", "cols": 3, "items": [
       {"t": "1. Upgrade, then convert", "b": "Oracle licence can run on; heavy PL/SQL", "s": "green", "at": "Option one: upgrade on Oracle"},
       {"t": "2. Convert, then upgrade", "b": "Oracle must be retired early", "s": "green", "at": "Option two: convert to DB2"},
       {"t": "3. Single combined move", "b": "Not an IBM upgrade path: redesigns only", "s": "red", "at": "Option three: a single combined move"}]}]}},

 {"id": "05", "chapter": "Target Architectures on Azure", "bar": "Azure targets", "narration":
  "On Azure, Microsoft's guidance prefers Azure Red Hat OpenShift for the suite. For the DB2 database there are three realistic options. "
  "Option A is DB2 inside the OpenShift cluster, deployed by the DB2 operator. It is automated and aligned with the suite, and it suits most new landings. "
  "Option B is DB2 on Azure virtual machines. It gives full DBA control, with high availability through HADR and Pacemaker. "
  "Option C is DB2 Warehouse on Cloud Pak for Data, the tested pattern in Microsoft's guide, at the cost of an extra platform. "
  "We found no first-party managed DB2 service on Azure. "
  "Whichever you choose, get four things right early. The in-cluster route needs both ReadWriteOnce and ReadWriteMany storage classes. "
  "Avoid Azure Blob storage through CSI drivers, because it lacks hard-link support. "
  "Switch DB2 from circular logging to archive logging before go-live. And spread worker nodes across availability zones.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "cards", "heading": "DB2 options on Azure", "end": "Whichever you choose", "items": [
       {"t": "A. DB2 in the cluster", "b": "DB2 operator · automated · most new landings", "s": "blue", "at": "Option A is DB2 inside"},
       {"t": "B. DB2 on Azure VMs", "b": "Full DBA control · HADR with Pacemaker", "at": "Option B is DB2 on Azure virtual machines"},
       {"t": "C. DB2 Warehouse on Cloud Pak for Data", "b": "Tested in Microsoft's guide · extra platform", "at": "Option C is DB2 Warehouse"}],
      "note": "No first-party managed DB2 service on Azure found in public sources"},
     {"kind": "cards", "heading": "Get these right early", "start": "Whichever you choose", "items": [
       {"t": "Storage classes", "b": "ReadWriteOnce and ReadWriteMany", "at": "needs both ReadWriteOnce"},
       {"t": "Avoid Blob CSI", "b": "No hard-link support", "s": "red", "at": "Avoid Azure Blob storage"},
       {"t": "Archive logging", "b": "Not circular logging, before go-live", "s": "amber", "at": "Switch DB2 from circular logging"},
       {"t": "Availability zones", "b": "Spread the worker nodes", "at": "spread worker nodes"}]}]}},

 {"id": "06", "chapter": "The Data Move Pattern", "bar": "Data move pattern", "narration":
  "With no IBM conversion tool for this case, the pattern we recommend has seven steps. "
  "First, freeze the source release: source and target must be at the identical Maximo release, fix pack and add-ons. "
  "Second, let Maximo create a clean target schema on DB2, rather than translating Oracle DDL. "
  "Third, deploy custom objects through Database Configuration or migration packages, so Maximo creates them. "
  "Fourth, compare the metadata, such as MAXOBJECT, MAXATTRIBUTE and MAXSEQUENCE, before any data moves. "
  "Fifth, move the data table by table, with constraints and triggers held, using an ETL tool or a scripted unload and load. "
  "Sixth, reset sequences above the highest value moved. "
  "Seventh, re-enable constraints, run RUNSTATS, run the Integrity Checker in report mode, and reconcile.",
  "visual": {"kind": "flow", "heading": "The data move pattern", "w": 330, "nodes": [
     {"t": "1. Freeze the release", "b": "Identical release, fix pack, add-ons", "at": "First, freeze the source release"},
     {"t": "2. Clean DB2 schema", "b": "Created by Maximo, not translated", "at": "Second, let Maximo create"},
     {"t": "3. Custom objects", "b": "Database Configuration or migration packages", "at": "Third, deploy custom objects"},
     {"t": "4. Compare metadata", "b": "MAXOBJECT · MAXATTRIBUTE · MAXSEQUENCE", "at": "Fourth, compare the metadata"},
     {"t": "5. Move the data", "b": "Table by table, constraints held", "at": "Fifth, move the data"},
     {"t": "6. Reset sequences", "b": "Above the highest value moved", "s": "amber", "at": "Sixth, reset sequences"},
     {"t": "7. Enable and check", "b": "RUNSTATS · Integrity Checker · reconcile", "s": "green", "at": "Seventh, re-enable constraints"}]}},

 {"id": "07", "chapter": "The PL/SQL Estate", "narration":
  "The main costs are rarely in the Maximo tables. They sit in custom SQL scattered across where clauses, automation scripts, reports and integrations. "
  "Above all, they sit in the PL/SQL that has grown around the database: packages, procedures, triggers and scheduled jobs. "
  "Build an inventory from the data dictionary, and record the caller of every object. "
  "Then decide per object. Retire anything with no observed callers. Replace trigger logic with automation scripts, escalations or cron tasks. "
  "Convert only what remains. "
  "Do not create the Maximo database with Oracle compatibility settings, and keep converted code in a separate schema. "
  "Autonomous transactions and database links need refactoring. Oracle Scheduler jobs must each be mapped, or they will be silently dropped. "
  "Finally, scan every text column that can hold SQL for Oracle functions, such as NVL, DECODE, ROWNUM and SYSDATE, and track the hit list to zero.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "flow", "heading": "Inventory, decide, then convert", "end": "Do not create the Maximo database", "nodes": [
       {"t": "Inventory", "b": "Data dictionary · caller for every object", "at": "Build an inventory"},
       {"t": "Retire", "b": "No observed callers", "s": "green", "at": "Retire anything"},
       {"t": "Replace", "b": "Automation scripts, escalations, cron tasks", "s": "green", "at": "Replace trigger logic"},
       {"t": "Convert", "b": "Only what remains", "s": "amber", "at": "Convert only what remains"}]},
     {"kind": "cards", "heading": "Watch for", "start": "Do not create the Maximo database", "items": [
       {"t": "Compatibility settings", "b": "Not on the Maximo database; isolate converted code", "s": "red", "at": "Do not create the Maximo database"},
       {"t": "Autonomous transactions, database links", "b": "Refactor them", "s": "amber", "at": "Autonomous transactions"},
       {"t": "Oracle Scheduler jobs", "b": "Map each one, or lose it silently", "s": "amber", "at": "Oracle Scheduler jobs"},
       {"t": "Oracle SQL in metadata", "b": "NVL, DECODE, ROWNUM, SYSDATE: hit list to zero", "at": "scan every text column"}]}]}},

 {"id": "08", "chapter": "Validation and Rehearsals", "bar": "Validation", "narration":
  "Validation should be layered, and automated so that it runs the same way in every rehearsal. "
  "Compare structures. Compare row counts for every table, with zero tolerance. Compare checksums by key range, so a difference points to the exact rows. "
  "Reconcile business totals, such as open work orders by status, inventory values and purchase order totals. "
  "Check that every sequence is above the highest key. "
  "Run the Integrity Checker in report mode, never in repair mode unless Maximo support directs it. "
  "Then run functional smoke tests. "
  "Agree acceptance criteria and sign-off owners before the first rehearsal. "
  "Budget for at least three full, timed rehearsals, and freeze configuration between the last rehearsal and production. "
  "Keep Oracle read-only, not shut down, until the business signs off.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "check", "heading": "Layered validation, every rehearsal", "end": "Agree acceptance criteria", "items": [
       {"t": "Structures: tables, columns, indexes, sequences", "at": "Compare structures"},
       {"t": "Row counts for every table, zero tolerance", "at": "Compare row counts"},
       {"t": "Checksums by key range", "at": "Compare checksums"},
       {"t": "Business totals: work orders, inventory, purchasing", "at": "Reconcile business totals"},
       {"t": "Sequences above the highest key", "at": "Check that every sequence"},
       {"t": "Integrity Checker in report mode", "at": "Run the Integrity Checker"},
       {"t": "Functional smoke tests", "at": "functional smoke tests"}]},
     {"kind": "cards", "heading": "Rehearse until it is boring", "start": "Agree acceptance criteria", "items": [
       {"t": "Criteria first", "b": "Acceptance and sign-off owners before rehearsal one", "at": "Agree acceptance criteria"},
       {"t": "Three timed rehearsals", "b": "Then a configuration freeze", "s": "navy", "at": "at least three full, timed rehearsals"},
       {"t": "Oracle read-only", "b": "Not shut down, until sign-off", "s": "green", "at": "Keep Oracle read-only"}]}]}},

 {"id": "09", "chapter": "Top Risks", "narration":
  "Six risks deserve a place on every register. Unknown external systems that read or write Oracle directly, and break at cutover. "
  "A PL/SQL estate that is larger than estimated. Sequences that are not realigned, causing duplicate keys after go-live. "
  "Date and time mapping that loses time or shifts dates. Multi-byte text that exceeds DB2 byte lengths. "
  "And backup that is not production-ready, because circular logging was left on.",
  "visual": {"kind": "cards", "heading": "Top risks", "cols": 3, "items": [
     {"t": "Hidden direct callers", "b": "Find them by sampling sessions over weeks", "s": "red", "at": "Unknown external systems"},
     {"t": "PL/SQL bigger than estimated", "b": "Inventory in the first two weeks", "s": "red", "at": "A PL/SQL estate that is larger"},
     {"t": "Sequences not realigned", "b": "Scripted reset, verified each rehearsal", "s": "red", "at": "Sequences that are not realigned"},
     {"t": "Dates shifted", "b": "Map from Maximo attribute types", "s": "amber", "at": "Date and time mapping"},
     {"t": "Multi-byte text", "b": "Measure byte lengths early", "s": "amber", "at": "Multi-byte text"},
     {"t": "Circular logging left on", "b": "Archive logging, restore test, failover test", "s": "amber", "at": "circular logging was left on"}]}},

 {"id": "10", "chapter": "Tips", "narration":
  "A few tips from the guide. Never translate Maximo DDL: let Maximo build the schema, and move only data. "
  "Compare MAXATTRIBUTE on both sides before loading anything, because most load failures trace back to metadata. "
  "Generate sequence resets from MAXSEQUENCE with a query, and keep it in version control. "
  "Run RUNSTATS straight after the load, before the first user logs in. "
  "Set the DB2 workload setting for Maximo on day one. "
  "Purge audit and logging tables before the move, the cheapest way to shorten the window. "
  "And rehearse the rollback decision, not just the cutover.",
  "visual": {"kind": "cards", "heading": "Tips", "cols": 3, "items": [
     {"t": "Never translate DDL", "b": "Maximo builds the schema", "at": "Never translate Maximo DDL"},
     {"t": "Compare MAXATTRIBUTE", "b": "Before loading anything", "at": "Compare MAXATTRIBUTE"},
     {"t": "Scripted sequence resets", "b": "In version control", "at": "Generate sequence resets"},
     {"t": "RUNSTATS after the load", "b": "Before the first user", "at": "Run RUNSTATS straight after"},
     {"t": "Purge first", "b": "Audit and logging tables", "s": "green", "at": "Purge audit and logging"},
     {"t": "Rehearse rollback", "b": "The decision, not just the cutover", "s": "navy", "at": "rehearse the rollback decision"}]}},

 {"id": "11", "chapter": "Checklist", "narration":
  "Here is a short checklist. Licence position for DB2 and Oracle confirmed in writing. Supported versions checked in the IBM software product compatibility report, known as the SPCR. "
  "Sequencing option chosen and justified. PL/SQL inventory complete, with a decision per object. "
  "Archive logging, backups and restores tested. Three timed rehearsals with reconciliation. "
  "And rollback criteria agreed before cutover.",
  "visual": {"kind": "check", "heading": "Checklist", "items": [
     {"t": "Licence position confirmed in writing", "at": "Licence position for DB2"},
     {"t": "Versions checked in the SPCR", "at": "Supported versions checked"},
     {"t": "Sequencing option chosen and justified", "at": "Sequencing option chosen"},
     {"t": "PL/SQL inventory, decision per object", "at": "PL/SQL inventory complete"},
     {"t": "Archive logging, backups and restores tested", "at": "Archive logging, backups"},
     {"t": "Three timed rehearsals with reconciliation", "at": "Three timed rehearsals"},
     {"t": "Rollback criteria agreed", "at": "rollback criteria agreed"}]}},

 end_sec("12", 1,
  "Read the full guide, with the effort template, the risk register and a worked example, at www.scaitechs.com, in Guides. "
  "Next in the series, episode two: migrating BIRT and Cognos reports to Maximo Application Suite 9.2. Subscribe to follow the series. Thanks for watching."),
]
add_disclaimer(EP)
