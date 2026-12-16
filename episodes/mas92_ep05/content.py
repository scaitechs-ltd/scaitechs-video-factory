# Episode 5 content: Choosing the Maximo Database on Azure.
# Source of truth: Guide05_Azure_Database_Options_Maximo_MAS92 v1.1 (scaitechs.com, Guides).
# Narration = captions. Items the guide marks "to be confirmed" are left out or phrased as "confirm with IBM".
from series_mas92_extra import add_disclaimer, ep_meta, title_sec, end_sec, fits_visual

EP = ep_meta(5, "Guide 05 'Choosing the Target Database on Microsoft Azure when Moving Maximo 7.6 to Maximo Application Suite 9.2' v1.1 (scaitechs.com, Guides)", version="1.2", narration="1.1")
EP["sections"] = [
 title_sec(5),

 {"id": "01", "chapter": "Hook", "narration":
  "Which database should Maximo Manage use on Azure? There are at least eight candidates, and they are not equal. "
  "Some are tested and supported. Some are supported engines on a hosting model nobody has named. One is simply not supported. "
  "This episode sorts them, and gives you a decision tree you can use in a design workshop.",
  "visual": {"kind": "cards", "heading": "Eight candidates, not equal", "items": [
     {"t": "Tested and supported", "b": "Named by Microsoft or IBM", "s": "green", "at": "Some are tested and supported"},
     {"t": "Confirm with IBM", "b": "Supported engine, unnamed hosting model", "s": "amber", "at": "Some are supported engines"},
     {"t": "Not supported", "b": "Do not design on it", "s": "red", "at": "One is simply not supported"}]}},

 {"id": "02", "chapter": "Where This Episode Fits", "bar": "Where it fits", "narration":
  "Here is where this episode fits. On the left is on-premises Maximo 7.6, on Oracle, SQL Server or DB2. "
  "In the middle is the migration path, where the database and hosting are chosen. On the right is Maximo Application Suite 9.2 on Azure. "
  "This episode covers the choice of the Manage database on Azure, and what it means for reporting and integration.",
  "visual": fits_visual(1, "This episode: the database on Azure", "Options · support status · decision tree · migration impact · Microsoft Fabric",
                        "On the left is on-premises Maximo 7.6", "In the middle is the migration path", "On the right is Maximo Application Suite 9.2", "This episode covers the choice")},

 {"id": "03", "chapter": "Two IBM Rules", "narration":
  "Two IBM rules shape every decision. First, the database platform cannot change during the upgrade. "
  "IBM lists upgrading from one database platform to another as unsupported, with Oracle to DB2 as its example. "
  "Second, Maximo Manage supports the same database families as Maximo Asset Management: DB2, Oracle and SQL Server. "
  "So the question on Azure is not which engine is supported. It is which hosting model of each engine is supported. "
  "Generate the IBM software product compatibility report, the SPCR, for your exact Manage release, and save it with the decision. Repeat it at every release, because support statements change with each one.",
  "visual": {"kind": "cards", "heading": "Two rules that shape every decision", "items": [
     {"t": "Rule 1: no platform change", "b": "Not during the upgrade; Oracle to DB2 is IBM's example", "s": "red", "at": "First, the database platform cannot change"},
     {"t": "Rule 2: three families", "b": "DB2, Oracle and SQL Server, as in Maximo Asset Management", "s": "green", "at": "Second, Maximo Manage supports"},
     {"t": "The real question", "b": "Which hosting model of each engine? Keep the SPCR with the decision", "s": "navy", "at": "So the question on Azure"}]}},

 {"id": "04", "chapter": "The Options on Azure", "bar": "The options", "narration":
  "Now the options. Azure SQL Database is not supported: Microsoft says so for Maximo Application Suite on Azure. "
  "Azure SQL Managed Instance is tested and supported, according to Microsoft, but confirm the version and update policy in the SPCR. "
  "DB2 through the Db2u operator inside OpenShift is documented by IBM. "
  "SQL Server, DB2 or Oracle on Azure virtual machines use supported engines, but the hosting model is not named, so confirm it with IBM. "
  "Oracle Database@Azure places Exadata inside Azure data centres. The Exadata service is the closest to Oracle on premises, but confirm support with IBM. "
  "Avoid Autonomous Database, which the community reports is not supported.",
  "visual": {"kind": "cards", "heading": "Database options for Manage on Azure", "cols": 3, "items": [
     {"t": "Azure SQL Database", "b": "Not supported", "s": "red", "at": "Azure SQL Database is not supported"},
     {"t": "Azure SQL Managed Instance", "b": "Tested and supported, per Microsoft; check SPCR", "s": "green", "at": "Azure SQL Managed Instance is tested"},
     {"t": "Db2u in OpenShift", "b": "Documented by IBM", "s": "green", "at": "DB2 through the Db2u operator"},
     {"t": "SQL Server, DB2, Oracle on VMs", "b": "Supported engines; confirm hosting with IBM", "s": "amber", "at": "on Azure virtual machines use supported engines"},
     {"t": "Oracle Database@Azure", "b": "Exadata service: confirm with IBM", "s": "amber", "at": "Oracle Database@Azure places Exadata"},
     {"t": "Autonomous Database", "b": "Avoid", "s": "red", "at": "Avoid Autonomous Database"}]}},

 {"id": "05", "chapter": "The Decision Tree", "narration":
  "Use a decision tree in the design workshop. Is the source Oracle? If so, does the organisation want to keep Oracle as a strategic database? "
  "If it does, Oracle on Azure virtual machines with Data Guard, or Oracle Database@Azure once IBM confirms support. "
  "If not, choose the target family. A Microsoft-centric estate points to Azure SQL Managed Instance. "
  "The IBM default with the lowest licence cost inside the suite points to DB2. Either way, the conversion is a separate project. "
  "If the source is already DB2, keep DB2: Db2u in the cluster, or DB2 on virtual machines for an independent lifecycle. "
  "If it is SQL Server, choose Managed Instance when IBM confirms the update policy, or SQL Server on virtual machines.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "flow", "heading": "Decision tree: Oracle source", "end": "If the source is already DB2", "nodes": [
       {"t": "Source Oracle?", "b": "Yes: continue", "at": "Is the source Oracle?"},
       {"t": "Keep Oracle?", "b": "Strategic database, skills, licences", "at": "does the organisation want to keep Oracle"},
       {"t": "Yes: Oracle on Azure", "b": "VMs with Data Guard; Database@Azure once IBM confirms", "s": "blue", "at": "Oracle on Azure virtual machines with Data Guard"},
       {"t": "No: SQL MI or DB2", "b": "Microsoft-centric, or IBM default and lowest licence cost", "s": "blue", "at": "choose the target family"},
       {"t": "Separate project", "b": "The conversion, before or after", "s": "amber", "at": "the conversion is a separate project"}]},
     {"kind": "cards", "heading": "Decision tree: DB2 or SQL Server source", "start": "If the source is already DB2", "cols": 2, "items": [
       {"t": "DB2 source: keep DB2", "b": "Db2u in the cluster, or VMs for an independent lifecycle", "s": "green", "at": "If the source is already DB2"},
       {"t": "SQL Server source", "b": "Managed Instance if IBM confirms the update policy; otherwise VMs", "s": "green", "at": "If it is SQL Server"}]}]}},

 {"id": "06", "chapter": "Migration Impact", "narration":
  "When the platform does change, there are two variants. Convert first, on Maximo 7.6, then upgrade. Or upgrade first on the existing platform, then convert. "
  "Practitioners judge the risks to be similar. The deciding factors are usually end-of-support dates, the age of the source database and where the team's skills are strongest. "
  "The effort differs sharply by pair. Oracle to Oracle, and SQL Server to Managed Instance, are low to medium. "
  "Oracle to SQL Server, Oracle to DB2 and SQL Server to DB2 are high. "
  "They involve data types, case sensitivity, sequences, and SQL hidden in metadata and reports. Oracle to DB2 also means rewriting PL/SQL.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "cards", "heading": "Two variants of a platform change", "end": "The effort differs sharply", "cols": 3, "items": [
       {"t": "Convert first", "b": "On Maximo 7.6, then upgrade", "at": "Convert first"},
       {"t": "Upgrade first", "b": "On the existing platform, then convert", "at": "Or upgrade first"},
       {"t": "Deciding factors", "b": "Support dates · source age · team skills", "s": "navy", "at": "The deciding factors"}]},
     {"kind": "cards", "heading": "Effort by source and target", "start": "The effort differs sharply", "cols": 3, "items": [
       {"t": "Low to medium", "b": "Oracle to Oracle · SQL Server to Managed Instance", "s": "green", "at": "are low to medium"},
       {"t": "High", "b": "Oracle to SQL Server · Oracle to DB2 · SQL Server to DB2", "s": "red", "at": "SQL Server to DB2 are high"},
       {"t": "Why high", "b": "Data types, case, sequences, hidden SQL; PL/SQL for DB2", "s": "amber", "at": "They involve data types"}]}]}},

 {"id": "07", "chapter": "Licensing, Resilience and Placement", "bar": "Licensing and resilience", "narration":
  "Several considerations cut across every option. Licensing: Oracle virtual CPU counting, Azure Hybrid Benefit, and the DB2 entitlement in your own contract. "
  "For Oracle on Azure, constrained virtual CPU sizes improve licence efficiency. "
  "Resilience: plan zone and region recovery for the database, and for attachments, MongoDB and configuration too. "
  "Placement: keep the database close to the Manage pods, and measure latency from the worker nodes. "
  "Networking: use private endpoints, and keep subnets of /27 or larger for database services. "
  "And collation: moving to or from SQL Server can create case-sensitivity collisions, so profile unique keys early.",
  "visual": {"kind": "cards", "heading": "Cross-cutting considerations", "cols": 3, "items": [
     {"t": "Licensing", "b": "Oracle vCPUs · Azure Hybrid Benefit · DB2 entitlement", "s": "amber", "at": "Licensing: Oracle virtual CPU"},
     {"t": "Constrained vCPU sizes", "b": "Oracle licence efficiency", "s": "green", "at": "constrained virtual CPU sizes"},
     {"t": "Resilience", "b": "Database, attachments, MongoDB, configuration", "at": "Resilience: plan zone"},
     {"t": "Placement", "b": "Measure latency from the worker nodes", "at": "Placement: keep the database"},
     {"t": "Private endpoints", "b": "Subnets of /27 or larger", "at": "Networking: use private endpoints"},
     {"t": "Collation", "b": "Profile case collisions early", "s": "red", "at": "case-sensitivity collisions"}]}},

 {"id": "08", "chapter": "Reporting with Microsoft Fabric", "bar": "Microsoft Fabric", "narration":
  "Reporting is part of the database decision. Microsoft Fabric can take a copy of Maximo data through mirroring, for the SQL Server family and Oracle, or through pipelines, for DB2. "
  "Never point Fabric at Manage as a writable database. "
  "Keep BIRT for operational documents, such as work order prints, and move analytics to Power BI. "
  "Mirroring has limits on data types, tables and large objects. So pilot it with the fifty most-used tables, from a non-production copy, and compare row counts.",
  "visual": {"kind": "flow", "heading": "Reporting with Microsoft Fabric", "nodes": [
     {"t": "Manage database", "b": "Operational; never written by Fabric", "s": "red", "at": "Never point Fabric at Manage"},
     {"t": "Mirroring or pipelines", "b": "SQL Server family and Oracle: mirroring · DB2: pipelines", "at": "through mirroring"},
     {"t": "Power BI analytics", "b": "BIRT stays for operational documents", "s": "blue", "at": "move analytics to Power BI"},
     {"t": "Pilot first", "b": "Fifty most-used tables; compare row counts", "s": "green", "at": "pilot it with the fifty"}]}},

 {"id": "09", "chapter": "Recommendations by Profile", "bar": "By profile", "narration":
  "The guide ends with recommendations by organisation profile. An Oracle shop: Oracle on Azure virtual machines now, and evaluate Oracle Database@Azure once IBM confirms support. "
  "A Microsoft shop: Azure SQL Managed Instance, with Fabric mirroring. "
  "A cost-driven organisation: Db2u in the cluster, using the suite entitlement, after checking the contract. "
  "Minimum change: the same engine as today, on Azure virtual machines. "
  "And a regulated, high-availability profile: DB2 with HADR, or Oracle with Data Guard, on virtual machines.",
  "visual": {"kind": "cards", "heading": "Recommendation by profile", "cols": 5, "items": [
     {"t": "Oracle shop", "b": "Oracle on VMs now; Database@Azure once IBM confirms", "at": "An Oracle shop"},
     {"t": "Microsoft shop", "b": "Azure SQL Managed Instance", "at": "A Microsoft shop"},
     {"t": "Cost-driven", "b": "Db2u in the cluster; check the contract", "at": "A cost-driven organisation"},
     {"t": "Minimum change", "b": "Same engine on VMs", "at": "Minimum change"},
     {"t": "Regulated, HA", "b": "DB2 HADR or Oracle Data Guard on VMs", "at": "a regulated, high-availability profile"}]}},

 {"id": "09b", "chapter": "Azure-Native Services", "bar": "Azure services", "narration":
  "The database is only one part of the landing zone. The guide maps the suite to Azure-native services. "
  "Microsoft Entra ID provides single sign-on through SAML federation, replacing the old WebSphere directory set-up. Watch for user names that do not match. "
  "Azure Key Vault holds database passwords, API keys and certificates, synchronised into OpenShift secrets. "
  "Azure API Management can publish selected Maximo REST interfaces, with OAuth validation and rate limiting in front of them. "
  "Azure Monitor and Log Analytics collect pod logs and events, replacing log files on local disks. "
  "For attachments, Azure Blob storage has no native S3 interface. "
  "So the practical options are a volume on Azure Files Premium over NFS, or an S3-compatible gateway, which you should confirm with IBM.",
  "visual": {"kind": "cards", "heading": "Integrating with Azure-native services", "cols": 3, "items": [
     {"t": "Microsoft Entra ID", "b": "SAML single sign-on; watch user-name matching", "s": "blue", "at": "Microsoft Entra ID provides"},
     {"t": "Azure Key Vault", "b": "Passwords, API keys, certificates into OpenShift secrets", "at": "Azure Key Vault holds"},
     {"t": "Azure API Management", "b": "OAuth validation and rate limiting in front of REST", "at": "Azure API Management can publish"},
     {"t": "Azure Monitor", "b": "Pod logs and events, not local log files", "at": "Azure Monitor and Log Analytics"},
     {"t": "Attachments", "b": "Azure Files NFS volume, or an S3-compatible gateway", "s": "amber", "at": "For attachments"}]}},

 {"id": "10", "chapter": "Top Risks", "narration":
  "The top risks are predictable. An unsupported hosting model chosen without IBM confirmation. A platform change attempted during the upgrade. "
  "Long upgrade runs on SQL Server, where date and text conversions can take days. Oracle-specific SQL hidden in metadata and reports. "
  "And incomplete recovery, where the database is restored but attachments, MongoDB or configuration are not.",
  "visual": {"kind": "cards", "heading": "Top risks", "cols": 5, "items": [
     {"t": "Unconfirmed hosting", "b": "Raise an IBM case; log the answer", "s": "red", "at": "An unsupported hosting model"},
     {"t": "Change in the upgrade", "b": "Separate projects", "s": "red", "at": "A platform change attempted"},
     {"t": "Long SQL Server runs", "b": "Rehearse with large tiers", "s": "amber", "at": "Long upgrade runs"},
     {"t": "Hidden Oracle SQL", "b": "Automated scans", "s": "amber", "at": "Oracle-specific SQL hidden"},
     {"t": "Incomplete recovery", "b": "Full-stack DR tests", "s": "red", "at": "incomplete recovery"}]}},

 {"id": "11", "chapter": "Checklist", "narration":
  "Three tips before the checklist. Search metadata tables and BIRT designs for vendor functions such as ROWNUM, NVL, DECODE and SYSDATE, to size the SQL rewrites. "
  "Size the upgrade tier generously for rehearsals, then scale it down after go-live. "
  "And put the database certificate in the suite's JDBC configuration from day one. "
  "Here is a short checklist. The SPCR generated, with the database version and hosting model confirmed by IBM in writing. "
  "Any platform change planned as a separate project. Integrity Checker clean. Case-collision and SQL syntax scans complete. "
  "Latency measured from the worker nodes. Backup and recovery tested for the whole stack. "
  "And the licence position confirmed for every engine.",
  "visual": {"kind": "check", "heading": "Checklist", "items": [
     {"t": "SPCR generated; IBM confirmation in writing", "at": "The SPCR generated"},
     {"t": "Platform change as a separate project", "at": "Any platform change planned"},
     {"t": "Integrity Checker clean", "at": "Integrity Checker clean"},
     {"t": "Case-collision and syntax scans", "at": "Case-collision and SQL syntax scans"},
     {"t": "Latency measured from worker nodes", "at": "Latency measured"},
     {"t": "Whole-stack backup and recovery tested", "at": "Backup and recovery tested"},
     {"t": "Licence position for every engine", "at": "licence position confirmed"}]}},

 end_sec("12", 5,
  "Read the full guide, with ten scenarios and the Azure integration patterns, at www.scaitechs.com, in Guides. "
  "Next in the series, episode six: choosing the Maximo database on AWS. Subscribe to follow the series. Thanks for watching."),
]

# sequential section ids
for _k, _s in enumerate(EP["sections"]):
    _s["id"] = f"{_k:02d}"
add_disclaimer(EP)
