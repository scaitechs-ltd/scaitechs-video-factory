# Episode 6 content: Choosing the Maximo Database on AWS.
# Source of truth: Guide06_AWS_Database_Options_Maximo_MAS92 v1.1 (scaitechs.com, Guides).
# Narration = captions. Items the guide marks "to be confirmed" are left out or phrased as "confirm with IBM".
from series_mas92_extra import add_disclaimer, ep_meta, title_sec, end_sec, fits_visual

EP = ep_meta(6, "Guide 06 'Choosing the Target Database on Amazon Web Services when Moving Maximo 7.6 to Maximo Application Suite 9.2' v1.1 (scaitechs.com, Guides)", version="1.2", narration="1.1")
EP["sections"] = [
 title_sec(6),

 {"id": "01", "chapter": "Hook", "narration":
  "On AWS, the database question looks easy. Amazon RDS runs Oracle, SQL Server and DB2, so surely Maximo Manage can use any of them. "
  "The truth is more careful than that. An engine that IBM supports is not the same as a managed service that IBM supports. "
  "And one of the most talked-about AWS services is not a database at all. "
  "This episode sorts out the options, the tools and the traps.",
  "visual": {"kind": "cards", "heading": "It looks easy on AWS", "items": [
     {"t": "Amazon RDS runs all three", "b": "Oracle, SQL Server and DB2", "s": "blue", "at": "Amazon RDS runs Oracle"},
     {"t": "Engine is not service", "b": "Supported engine, but is the managed service supported?", "s": "amber", "at": "An engine that IBM supports"},
     {"t": "Not a database", "b": "One famous service has another job", "s": "red", "at": "is not a database at all"}]}},

 {"id": "02", "chapter": "Where This Episode Fits", "bar": "Where it fits", "narration":
  "Here is where this episode fits. On the left is on-premises Maximo 7.6, on Oracle, SQL Server or DB2. "
  "In the middle is the migration path, where the database and hosting are chosen. On the right is Maximo Application Suite 9.2, here on Red Hat OpenShift Service on AWS. "
  "This episode covers the choice of the Manage database on AWS, with reporting and integration around it.",
  "visual": fits_visual(1, "This episode: the database on AWS", "Options · support status · decision tree · migration tooling · S3 data lake",
                        "On the left is on-premises Maximo 7.6", "In the middle is the migration path", "On the right is Maximo Application Suite 9.2", "This episode covers the choice")},

 {"id": "03", "chapter": "Key Messages", "narration":
  "Start with four key messages. Maximo Manage supports three database families: DB2, Oracle and SQL Server. "
  "The upgrade cannot change the database platform, and IBM gives Oracle to DB2 as its example. "
  "Whether IBM supports each Amazon RDS service for Manage 9.2 is not clearly stated in public IBM material. So get the answer in writing, per service and version. "
  "And the lowest-risk path is usually same engine, new home. That means Oracle to Amazon RDS for Oracle, or SQL Server to Amazon RDS for SQL Server, subject to IBM confirmation. "
  "A move to DB2 brings licence and alignment benefits, but it adds a conversion project.",
  "visual": {"kind": "cards", "heading": "Four key messages", "cols": 2, "items": [
     {"t": "Three families", "b": "DB2, Oracle, SQL Server", "s": "green", "at": "Maximo Manage supports three database families"},
     {"t": "No platform change in the upgrade", "b": "Oracle to DB2 is IBM's own example", "s": "red", "at": "The upgrade cannot change"},
     {"t": "Managed services: confirm in writing", "b": "Per service and version", "s": "amber", "at": "Whether IBM supports each Amazon RDS service"},
     {"t": "Same engine, new home", "b": "Usually the lowest-risk path", "s": "navy", "at": "the lowest-risk path is usually"}]}},

 {"id": "04", "chapter": "Amazon S3 Is Not a Database", "bar": "S3 is not a database", "narration":
  "That famous service is Amazon S3. It is object storage, with no SQL engine, no transactions and no referential integrity. Manage cannot run its schema on it. "
  "But S3 does four jobs very well. It stores attachments, because Manage can be configured to use S3 buckets for documents. "
  "It stores backups, from Amazon RDS, from DB2 in the cluster and from the cluster itself. "
  "It hosts the reporting data lake, where copies of Maximo tables are queried without touching the live database. "
  "And it can stage integration files, replacing an SFTP server, with events that trigger the next step.",
  "visual": {"kind": "cards", "heading": "Amazon S3: four proper jobs", "cols": 5, "items": [
     {"t": "Not a database", "b": "No SQL, no transactions, no integrity", "s": "red", "at": "It is object storage"},
     {"t": "Attachments", "b": "Manage documents in S3 buckets", "s": "green", "at": "It stores attachments"},
     {"t": "Backups", "b": "RDS, in-cluster DB2, the cluster", "s": "green", "at": "It stores backups"},
     {"t": "Reporting data lake", "b": "Copies of Maximo tables", "s": "green", "at": "reporting data lake"},
     {"t": "Integration staging", "b": "Instead of an SFTP server", "s": "green", "at": "stage integration files"}]}},

 {"id": "05", "chapter": "The Options on AWS", "bar": "The options", "narration":
  "Now the operational database options. Amazon RDS for Oracle and Amazon RDS for SQL Server are managed, with no operating system access, and are the same engine as many sources. "
  "Amazon RDS for DB2 is managed DB2, with high availability run by AWS. For all three, confirm Manage support with IBM. "
  "DB2 inside OpenShift, through the Db2u operator, is the path IBM documents, often with no extra database licence. "
  "Self-managed DB2, Oracle or SQL Server on Amazon EC2 gives maximum control, with your own licences and runbooks. "
  "Amazon RDS Custom adds operating system access to a managed service, again subject to IBM confirmation. "
  "And Amazon Aurora PostgreSQL, or any other engine, is not supported for Manage.",
  "visual": {"kind": "cards", "heading": "Database options for Manage on AWS", "cols": 3, "items": [
     {"t": "RDS for Oracle or SQL Server", "b": "Managed; same engine as the source; confirm with IBM", "s": "amber", "at": "Amazon RDS for Oracle and Amazon RDS for SQL Server"},
     {"t": "RDS for DB2", "b": "Managed DB2; confirm with IBM", "s": "amber", "at": "Amazon RDS for DB2 is managed DB2"},
     {"t": "Db2u in OpenShift", "b": "Documented by IBM; check your entitlement", "s": "green", "at": "DB2 inside OpenShift"},
     {"t": "Self-managed on EC2", "b": "Maximum control; your licences", "at": "Self-managed DB2, Oracle or SQL Server"},
     {"t": "RDS Custom", "b": "OS access; confirm with IBM", "s": "amber", "at": "Amazon RDS Custom adds"},
     {"t": "Aurora PostgreSQL", "b": "Not supported for Manage", "s": "red", "at": "Amazon Aurora PostgreSQL"}]}},

 {"id": "06", "chapter": "The Decision Tree", "narration":
  "Work through six questions, and stop at the first answer that settles the choice. "
  "One: are you moving to the IBM-run software as a service? Then IBM runs the database, and non-DB2 sources must be converted first. "
  "Two: is there a firm strategy to exit Oracle or SQL Server licences within three years? Then target DB2. "
  "Three: has IBM confirmed the matching Amazon RDS engine in writing? Then use it. "
  "Four: does the DBA team need operating system access? Then use EC2, or RDS Custom once IBM confirms. "
  "Five, for DB2: who runs it? Db2u for a small, cost-sensitive team, RDS for DB2 for an AWS-run service, or EC2 for strict tier separation. "
  "Six: will heavy reporting hit the operational database? Then add a reporting copy.",
  "visual": {"kind": "flow", "heading": "Six questions, in order", "w": 320, "nodes": [
     {"t": "1. IBM-run SaaS?", "b": "IBM runs DB2; convert non-DB2 sources first", "at": "One: are you moving"},
     {"t": "2. Exit licences?", "b": "Firm plan within three years: DB2", "at": "Two: is there a firm strategy"},
     {"t": "3. IBM confirmed RDS?", "b": "Same engine on RDS", "s": "green", "at": "Three: has IBM confirmed"},
     {"t": "4. OS access needed?", "b": "EC2, or RDS Custom once confirmed", "at": "Four: does the DBA team"},
     {"t": "5. Who runs DB2?", "b": "Db2u · RDS for DB2 · EC2", "s": "blue", "at": "Five, for DB2"},
     {"t": "6. Heavy reporting?", "b": "Add a reporting copy", "at": "Six: will heavy reporting"}]}},

 {"id": "07", "chapter": "Migration Tools and Traps", "bar": "Tools and traps", "narration":
  "For a same-engine move, the native tools work well. For a move to DB2, there are traps. "
  "AWS Database Migration Service does not cover Oracle or SQL Server to DB2. Its schema conversion lists no such path. "
  "So the reliable route is an ETL reload into an empty schema built by Maximo itself. "
  "Do not rely on DB2's Oracle compatibility mode as a shortcut. It is not officially supported for Maximo, so rewrite custom code in native DB2 SQL. "
  "Hidden database code is the next trap: triggers, procedures, jobs and database links that are not in the Maximo data dictionary. "
  "Inventory them with one query per engine, and compare the result with what Maximo knows about.",
  "visual": {"kind": "cards", "heading": "Migration tools and traps", "cols": 2, "items": [
     {"t": "No DMS path to DB2", "b": "Not from Oracle, not from SQL Server", "s": "red", "at": "does not cover Oracle or SQL Server to DB2"},
     {"t": "ETL reload", "b": "Into an empty schema built by Maximo", "s": "green", "at": "the reliable route is an ETL reload"},
     {"t": "No compatibility shortcut", "b": "Rewrite in native DB2 SQL", "s": "red", "at": "Do not rely on DB2's Oracle compatibility mode"},
     {"t": "Hidden database code", "b": "One inventory query per engine", "s": "amber", "at": "Hidden database code"}]}},

 {"id": "08", "chapter": "Reporting on AWS", "narration":
  "Reporting can move off the operational database, into a Maximo data lake on S3. The pattern has five stages. "
  "Capture: for Amazon RDS for Oracle, zero-ETL integration to Amazon Redshift needs no pipeline to run. For SQL Server, AWS Database Migration Service can stream changes into S3. "
  "Store: land the data as Parquet or Iceberg tables, in raw, curated and published zones. "
  "Catalogue: use the AWS Glue Data Catalog, with Lake Formation for column and row security, for example to hide personal data. "
  "Query: Amazon Athena for ad hoc SQL, Amazon Redshift for dashboards and heavy joins. "
  "Visualise: dashboards on top. BIRT stays for operational documents.",
  "visual": {"kind": "flow", "heading": "The Maximo data lake on Amazon S3", "nodes": [
     {"t": "Capture", "b": "Zero-ETL from RDS for Oracle · DMS changes for SQL Server", "at": "Capture: for Amazon RDS"},
     {"t": "Store", "b": "Parquet or Iceberg · raw, curated, published", "at": "Store: land the data"},
     {"t": "Catalogue", "b": "Glue Data Catalog · Lake Formation security", "at": "Catalogue: use"},
     {"t": "Query", "b": "Athena ad hoc · Redshift for dashboards", "at": "Query: Amazon Athena"},
     {"t": "Visualise", "b": "Dashboards; BIRT for operational documents", "s": "green", "at": "Visualise: dashboards"}]}},

 {"id": "09", "chapter": "Recommendations by Profile", "bar": "By profile", "narration":
  "The guide recommends by profile. A large Oracle shop with paid licences and strong DBAs: Amazon RDS for Oracle, or Oracle on EC2 until IBM confirms RDS. "
  "A large SQL Server shop: Amazon RDS for SQL Server. "
  "An organisation exiting Oracle with a small DBA team: Amazon RDS for DB2. "
  "A cost-sensitive organisation with a DB2 entitlement in its contract: Db2u in OpenShift. "
  "A regulated organisation needing operating system controls: self-managed on EC2, or RDS Custom. "
  "And an organisation that wants no platform operations at all: the IBM-run service on AWS.",
  "visual": {"kind": "cards", "heading": "Recommendation by profile", "cols": 3, "items": [
     {"t": "Oracle shop", "b": "RDS for Oracle, or EC2 until IBM confirms", "at": "A large Oracle shop"},
     {"t": "SQL Server shop", "b": "RDS for SQL Server", "at": "A large SQL Server shop"},
     {"t": "Exiting Oracle, small team", "b": "RDS for DB2", "at": "exiting Oracle with a small DBA team"},
     {"t": "Cost-sensitive", "b": "Db2u, with entitlement in contract", "at": "A cost-sensitive organisation"},
     {"t": "Regulated", "b": "EC2 or RDS Custom", "at": "A regulated organisation"},
     {"t": "No platform operations", "b": "IBM-run service on AWS", "s": "navy", "at": "wants no platform operations"}]}},

 {"id": "10", "chapter": "Top Risks", "narration":
  "The top risks echo the key messages. Assuming IBM supports a managed service because it supports the engine. "
  "Combining the platform change with the version upgrade. Relying on AWS migration tooling for a move to DB2. "
  "Latency between Manage pods and the database, so keep the primary in the same region and zone, and measure. "
  "Collation and case-sensitivity changes that alter search results and integration matching. "
  "And disaster recovery that covers only the database, not the cluster, MongoDB, secrets, certificates and attachments.",
  "visual": {"kind": "cards", "heading": "Top risks", "cols": 3, "items": [
     {"t": "Engine is not service", "b": "Written IBM confirmation", "s": "red", "at": "Assuming IBM supports a managed service"},
     {"t": "Change in the upgrade", "b": "Two separate, rehearsed steps", "s": "red", "at": "Combining the platform change"},
     {"t": "Tooling to DB2", "b": "ETL reload instead", "s": "red", "at": "Relying on AWS migration tooling"},
     {"t": "Latency", "b": "Same region and zone; measure", "s": "amber", "at": "Latency between Manage pods"},
     {"t": "Collation", "b": "Regression-test searches", "s": "amber", "at": "Collation and case-sensitivity"},
     {"t": "Database-only DR", "b": "Cover the whole stack", "s": "red", "at": "disaster recovery that covers only"}]}},

 {"id": "11", "chapter": "Tips", "narration":
  "A few tips. Generate the SPCR for the suite and for Manage, and attach both to the architecture decision record. "
  "Run the Integrity Checker at the start, midway and before cutover, and track the error count as a project measure. "
  "Use the RDS end point name in the connection string, never an IP address. "
  "Keep all Manage parameters in a dedicated, version-controlled parameter group. "
  "Size RDS storage with headroom, because the upgrade can grow logs and temporary space. "
  "And turn on performance monitoring from day one, so you have a baseline before users arrive.",
  "visual": {"kind": "cards", "heading": "Tips", "cols": 3, "items": [
     {"t": "SPCR in the decision record", "b": "Suite and Manage", "at": "Generate the SPCR"},
     {"t": "Integrity Checker three times", "b": "Error count as a measure", "at": "Run the Integrity Checker"},
     {"t": "End point name", "b": "Never an IP address", "at": "Use the RDS end point name"},
     {"t": "Parameter group", "b": "Dedicated, version-controlled", "at": "dedicated, version-controlled parameter group"},
     {"t": "Storage headroom", "b": "The upgrade grows logs", "s": "amber", "at": "Size RDS storage with headroom"},
     {"t": "Monitoring from day one", "b": "A baseline before users", "s": "green", "at": "turn on performance monitoring"}]}},

 {"id": "12", "chapter": "Checklist", "narration":
  "Here is a short checklist. Written IBM confirmation for the chosen database service and version. Licence position on AWS confirmed. "
  "Database objects outside the data dictionary inventoried. Vendor-specific SQL in the configuration identified. "
  "Region and zone layout fixed, with a latency test plan. Recovery objectives agreed. "
  "Sequence chosen: convert first, or upgrade first. And two full dress rehearsals, with timings.",
  "visual": {"kind": "check", "heading": "Checklist", "items": [
     {"t": "IBM confirmation for service and version", "at": "Written IBM confirmation"},
     {"t": "Licence position on AWS", "at": "Licence position on AWS"},
     {"t": "Objects outside the dictionary", "at": "Database objects outside"},
     {"t": "Vendor-specific SQL identified", "at": "Vendor-specific SQL"},
     {"t": "Region, zones, latency plan", "at": "Region and zone layout"},
     {"t": "Recovery objectives agreed", "at": "Recovery objectives agreed"},
     {"t": "Convert first or upgrade first", "at": "Sequence chosen"},
     {"t": "Two dress rehearsals, timed", "at": "two full dress rehearsals"}]}},

 end_sec("13", 6,
  "Read the full guide, with ten scenarios and the AWS integration patterns, at www.scaitechs.com, in Guides. "
  "Next in the series, episode seven: choosing the right platform for Maximo Application Suite 9.2. Subscribe to follow the series. Thanks for watching."),
]
add_disclaimer(EP)
