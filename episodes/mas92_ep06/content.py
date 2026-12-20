# Episode 6 content: Choosing the Maximo Database on AWS: DB2, ORACLE or SQL SERVER.
# Source of truth: Guide 06 "Choosing the Maximo Database on AWS" v2.0 (scaitechs.com, Guides); long-video script v2.0.
# Narration = captions. Presenter-free version: presenter lines are narration, challenger questions are spoken by the narrator and shown as a card.
# Synthetic examples only. No prices quoted. Items the guide marks "to confirm for your release" stay phrased that way.
from series_mas92_extra import add_disclaimer, ep_meta, title_sec, end_sec

TITLE = "Choosing the Maximo Database on AWS: DB2, ORACLE or SQL SERVER"
EP = ep_meta(6, "Guide 06 'Choosing the Maximo Database on AWS' v2.0 (scaitechs.com, Guides)", version="2.0", narration="2.0")
EP["title"] = TITLE
EP["date"] = "20 December 2026"

_t = title_sec(6)
_t["narration"] = "Moving to Maximo Application Suite 9.2, episode six: choosing the Maximo database on AWS. DB2, ORACLE or SQL SERVER."
_t["visual"]["title"] = TITLE


def q(text, at, sub=None, start="A question we often hear"):
    """Challenger question card: the narrator asks it, the screen shows it."""
    return {"kind": "cards", "heading": "A question we often hear", "start": start, "items": [
        {"t": text, "b": sub or "", "s": "amber", "at": at}]}


EP["sections"] = [
 _t,

 {"id": "01", "chapter": "Managed Services Change the Question", "bar": "The question", "narration":
  "On AWS, every Maximo database engine comes in a managed flavour. That's attractive, and it raises a question public documentation doesn't answer: "
  "does IBM support Maximo Manage on that managed service, or only on the engine itself? "
  "In this episode we list every hosting option for the Manage database on AWS, cut it to four realistic choices, score them in a decision matrix, "
  "and look at four synthetic failures that show where each choice breaks. "
  "A question we often hear: if IBM supports ORACLE, surely Amazon RDS for ORACLE is fine? "
  "It may well be. But may well be isn't a design decision. By the end, you'll know exactly what to ask, and whom.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "cards", "heading": "Engine or managed service?", "end": "A question we often hear", "cols": 2, "items": [
        {"t": "DB2", "b": "Self-managed · Amazon RDS for DB2 ?", "s": "blue", "at": "every Maximo database engine"},
        {"t": "ORACLE", "b": "Self-managed · Amazon RDS for ORACLE ?", "s": "blue", "at": "on that managed service"},
        {"t": "SQL SERVER", "b": "Self-managed · Amazon RDS for SQL SERVER ?", "s": "blue", "at": "only on the engine itself"},
        {"t": "This episode", "b": "All options · four realistic choices · matrix · four synthetic failures", "s": "navy", "at": "cut it to four realistic choices"}]},
     q("If IBM supports ORACLE, surely Amazon RDS for ORACLE is fine?", "surely Amazon RDS for ORACLE is fine",
       "'May well be' is not a design decision")]}},

 {"id": "02", "chapter": "Three Families, One Rule, and S3", "bar": "Three families, one rule", "narration":
  "Maximo Manage supports three database families: DB2, ORACLE and SQL SERVER. PostgreSQL is not among them, and that includes Amazon Aurora. "
  "If you see AWS material recommending PostgreSQL as an ORACLE modernisation target, it isn't written for Maximo. "
  "The governing rule is the same as on any cloud. The upgrade can't change the database platform. "
  "A move to DB2 is a separate project, either before the upgrade, on Maximo 7.6.1, or after it, on Manage 9.2. "
  "And one point that comes up in almost every workshop: Amazon S3 is object storage, not a database. It has no SQL engine and no transactions. "
  "What it does very well is hold Manage attachments, database and cluster backups, the reporting data lake, and integration files.",
  "visual": {"kind": "cards", "heading": "Three families, one rule, and Amazon S3", "cols": 3, "items": [
     {"t": "DB2 · ORACLE · SQL SERVER", "b": "The three supported families", "s": "green", "at": "supports three database families"},
     {"t": "No PostgreSQL", "b": "Not Aurora, not RDS for PostgreSQL, not MySQL or MariaDB", "s": "red", "at": "PostgreSQL is not among them"},
     {"t": "No platform change in the upgrade", "b": "Maximo 7.6.1.2 on ORACLE cannot become Manage 9.2 on DB2 in one step", "s": "red", "at": "can't change the database platform"},
     {"t": "DB2 is a separate project", "b": "Before the upgrade, or after it", "s": "amber", "at": "A move to DB2 is a separate project"},
     {"t": "Amazon S3 is not a database", "b": "Object storage: no SQL engine, no transactions", "s": "red", "at": "Amazon S3 is object storage"},
     {"t": "What S3 does well", "b": "Attachments · backups · reporting data lake · integration files", "s": "green", "at": "What it does very well"}]}},

 {"id": "03", "chapter": "The Shortlist on AWS", "bar": "The shortlist", "narration":
  "Here's the full list. Amazon RDS for ORACLE, for SQL SERVER and for DB2. DB2 inside the OpenShift cluster through the DB2U operator. "
  "Any of the three engines self-managed on Amazon EC2. And RDS Custom, which gives you operating system access on a managed service. "
  "Look at the support column. The DB2U operator is documented by IBM. For every RDS service, IBM's public position isn't stated. "
  "An IBM technote on cloud databases exists, but only logged-in customers can read it. "
  "So each managed service is to confirm for your release, and the answer must be in writing. "
  "In practice, design workshops end up comparing four options. DB2 in the cluster on ROSA. "
  "DB2 on EC2 with HADR, or its managed twin, Amazon RDS for DB2. ORACLE on RDS or EC2. "
  "And SQL SERVER on RDS or EC2, where the version is supported.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "window", "title": "Hosting options for the Manage database on AWS (illustrative)", "end": "In practice, design workshops", "rows": [
        {"t": "Amazon RDS for ORACLE · for SQL SERVER · for DB2", "b": "IBM support for Manage 9.2: to confirm for your release", "s": "amber", "at": "Amazon RDS for ORACLE, for SQL SERVER"},
        {"t": "DB2U operator in OpenShift", "b": "IBM support for Manage 9.2: documented by IBM", "s": "green", "at": "through the DB2U operator"},
        {"t": "Self-managed on Amazon EC2", "b": "DB2, ORACLE or SQL SERVER · your licences and runbooks", "at": "self-managed on Amazon EC2"},
        {"t": "Amazon RDS Custom", "b": "Operating system access · to confirm for your release", "s": "amber", "at": "And RDS Custom"}],
      "side": [
        {"t": "Documented", "b": "Only the DB2U operator", "s": "green", "at": "The DB2U operator is documented by IBM"},
        {"t": "Not stated", "b": "Every RDS service: ask IBM", "s": "amber", "at": "IBM's public position isn't stated"},
        {"t": "In writing", "b": "Per service and version", "s": "navy", "at": "the answer must be in writing"}]},
     {"kind": "cards", "heading": "Four realistic options", "start": "In practice, design workshops", "cols": 2, "items": [
        {"t": "1. DB2U on ROSA", "b": "DB2 in the cluster", "s": "blue", "at": "DB2 in the cluster on ROSA"},
        {"t": "2. DB2 on EC2 with HADR", "b": "Or Amazon RDS for DB2", "s": "blue", "at": "DB2 on EC2 with HADR"},
        {"t": "3. ORACLE on RDS or EC2", "b": "Same engine as many sources", "s": "blue", "at": "ORACLE on RDS or EC2"},
        {"t": "4. SQL SERVER on RDS or EC2", "b": "Where the version is supported", "s": "blue", "at": "where the version is supported"}]}]}},

 {"id": "04", "chapter": "DB2 in the Cluster: the Zone Trap", "bar": "The zone trap", "narration":
  "DB2U on ROSA is IBM's default, most automated path, and it can use the DB2 entitlement in the suite. Check your contract. "
  "The storage split is well documented: EBS for data, logs and temporary space, EFS for metadata and backups. Never put DB2 data on EFS. "
  "Now the trap. An EBS volume lives in one Availability Zone. If that zone goes, the DB2 pod can't restart elsewhere. It waits. "
  "In a synthetic example, a transport operator assumed that a cluster across three zones meant a database across three zones. "
  "In a planned game day they stopped one zone's worker nodes. The pod stayed pending. "
  "Restoring from S3 backup took four hours and ten minutes, against a one-hour objective. "
  "They built DB2U HADR across two zones and asked IBM to confirm the procedure for their operator version. "
  "A question we often hear: doesn't the installation tooling set up HADR for me? "
  "Not yet. The operator offers HADR, but IBM's automation doesn't configure it today; the improvement is planned. "
  "Build it, test it, and confirm the procedure with IBM.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "flow", "heading": "DB2U on ROSA: storage and zones", "end": "In a synthetic example", "nodes": [
        {"t": "Default path", "b": "Most automated · DB2 entitlement in the suite: check your contract", "s": "blue", "at": "IBM's default, most automated path"},
        {"t": "EBS", "b": "Data, logs, temporary space", "s": "green", "at": "EBS for data, logs and temporary space"},
        {"t": "EFS", "b": "Metadata and backups · never DB2 data", "s": "amber", "at": "EFS for metadata and backups"},
        {"t": "Zone lost", "b": "EBS stays in its zone · pod pending", "s": "red", "at": "An EBS volume lives in one Availability Zone"}]},
     {"kind": "cards", "heading": "Synthetic scenario: a transport operator", "start": "In a synthetic example", "end": "A question we often hear", "cols": 3, "items": [
        {"t": "Assumption", "b": "Three-zone cluster = three-zone database", "s": "amber", "at": "assumed that a cluster across three zones"},
        {"t": "Game day", "b": "One zone stopped · pod pending · restore 4 h 10 min vs 1 h objective", "s": "red", "at": "Restoring from S3 backup"},
        {"t": "Fix", "b": "DB2U HADR across two zones · procedure confirmed with IBM", "s": "green", "at": "They built DB2U HADR across two zones"}]},
     q("Doesn't the installation tooling set up HADR for me?", "doesn't the installation tooling set up HADR",
       "Not yet: build it, test it, confirm the procedure with IBM")]}},

 {"id": "05", "chapter": "DB2 on EC2 or Amazon RDS for DB2", "bar": "DB2 on EC2 or RDS", "narration":
  "DB2 on EC2 takes the database out of the cluster. A primary in one zone, a standby in another, Pacemaker for automatic takeover, "
  "and an auxiliary standby in a second region. One AWS detail: subnets don't span zones, so a classic floating address doesn't work. "
  "IBM documents an overlay IP, routed through the VPC route table, instead. "
  "Amazon RDS for DB2 is the managed twin. AWS runs patching, backups and Multi-AZ. "
  "But there's no operating system access, so the DB2 settings that IBM's automation applies from inside the database server "
  "must be reproduced through parameter groups and admin procedures. "
  "And a major version upgrade is a backup and restore, not an in-place step. "
  "In a synthetic example, a housing association planned RDS for DB2 and cited an AWS blog as proof of support. "
  "The design authority asked for IBM's written position. The answer took six weeks and came with conditions. "
  "The team kept the target, mapped every required setting, and rehearsed the upgrade on RDS before committing.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "code2", "heading": "DB2 outside the cluster", "end": "In a synthetic example", "left": {"title": "DB2 on EC2 with HADR", "rows": [
        {"t": "Primary", "b": "Zone A", "at": "A primary in one zone"},
        {"t": "Principal standby", "b": "Zone B · Pacemaker takeover", "at": "a standby in another"},
        {"t": "Auxiliary standby", "b": "Second region", "at": "an auxiliary standby in a second region"},
        {"t": "Overlay IP", "b": "Through the VPC route table · subnets don't span zones", "s": "amber", "at": "IBM documents an overlay IP"}]},
      "right": {"title": "Amazon RDS for DB2 (managed twin)", "rows": [
        {"t": "Run by AWS", "b": "Patching, backups, Multi-AZ", "s": "green", "at": "AWS runs patching, backups and Multi-AZ"},
        {"t": "No operating system access", "b": "Settings via parameter groups and admin procedures", "s": "amber", "at": "there's no operating system access"},
        {"t": "Major version upgrade", "b": "Backup and restore, not in place", "s": "amber", "at": "a major version upgrade is a backup and restore"},
        {"t": "IBM support for Manage 9.2", "b": "To confirm for your release", "s": "red", "at": "Amazon RDS for DB2 is the managed twin"}]}},
     {"kind": "cards", "heading": "Synthetic scenario: a housing association", "start": "In a synthetic example", "cols": 3, "items": [
        {"t": "The claim", "b": "A blog post cited as proof of support", "s": "red", "at": "cited an AWS blog as proof of support"},
        {"t": "The answer", "b": "Six weeks, with conditions", "s": "amber", "at": "The answer took six weeks"},
        {"t": "The fix", "b": "Every setting mapped · upgrade rehearsed on RDS", "s": "green", "at": "mapped every required setting"}]}]}},

 {"id": "06", "chapter": "ORACLE and SQL SERVER: Same Engine, New Home", "bar": "Same engine, new home", "narration":
  "For many estates, the lowest-risk path is the same engine in a new home: ORACLE to RDS for ORACLE, or SQL SERVER to RDS for SQL SERVER. "
  "Same SQL, same skills. On RDS for ORACLE you gain managed patching and zero-ETL into Amazon Redshift for reporting. "
  "You lose operating system access, so inventory scheduler jobs, file utilities and database links first. "
  "Two synthetic traps. A port authority moved ORACLE to EC2 on fast io2 volumes, and saves ran three times slower. "
  "The instance had a lower storage bandwidth limit than the volumes, and the primary sat in a different zone from most Manage pods. "
  "The fix: a larger instance class, the primary moved next to Manage, and redo logs on their own volume. "
  "The slower of volume and instance always wins. "
  "And a water company created its SQL SERVER instance from a template with the default collation. "
  "Searches changed, and an integration that matched supplier codes without regard to case started creating duplicates. "
  "On RDS, collation is fixed at creation. They rebuilt the instance and wrote the collation into code. "
  "A question we often hear: should I take the newest engine RDS offers? "
  "Not before you check. RDS offers newer ORACLE and SQL SERVER releases than many Maximo estates run. "
  "Which ones IBM certifies for Manage 9.2 is in the SPCR, not the console.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "cards", "heading": "Same engine, new home", "end": "Two synthetic traps", "cols": 2, "items": [
        {"t": "ORACLE to Amazon RDS for ORACLE", "b": "Lowest migration risk, subject to IBM confirmation", "s": "blue", "at": "ORACLE to RDS for ORACLE"},
        {"t": "SQL SERVER to Amazon RDS for SQL SERVER", "b": "Lowest migration risk, subject to IBM confirmation", "s": "blue", "at": "SQL SERVER to RDS for SQL SERVER"},
        {"t": "Gain", "b": "Managed patching · zero-ETL into Amazon Redshift", "s": "green", "at": "you gain managed patching"},
        {"t": "Lose", "b": "OS access: inventory jobs, file utilities, database links first", "s": "amber", "at": "You lose operating system access"}]},
     {"kind": "cards", "heading": "Two synthetic traps", "start": "Two synthetic traps", "end": "A question we often hear", "cols": 2, "items": [
        {"t": "Port authority: saves three times slower", "b": "Instance bandwidth below the volumes · primary in another zone", "s": "red", "at": "saves ran three times slower"},
        {"t": "Fix", "b": "Larger instance class · primary next to Manage · redo logs on their own volume", "s": "green", "at": "The fix: a larger instance class"},
        {"t": "Water company: duplicate supplier codes", "b": "Default collation from a template", "s": "red", "at": "with the default collation"},
        {"t": "Fix", "b": "Collation fixed at creation: rebuild, and write it into code", "s": "green", "at": "They rebuilt the instance"}]},
     q("Should I take the newest engine RDS offers?", "should I take the newest engine RDS offers",
       "Check the IBM SPCR for Manage 9.2, not the console")]}},

 {"id": "07", "chapter": "The Decision Matrix", "bar": "Decision matrix", "narration":
  "Agree the weights before anyone scores. Then score each option from one to five, with evidence for every number. "
  "This example is a synthetic organisation that runs ORACLE today, has a small database team and a one-hour recovery objective. "
  "Support certainty carries a quarter of the weight, migration effort a fifth. "
  "Then come high availability and disaster recovery fit, operational effort, licence position, alignment with IBM tooling, reporting options and skills. "
  "ORACLE on RDS scores three point seven three, ORACLE on EC2 three point six nine. They lead because the source is ORACLE. "
  "DB2U follows at three point four six. "
  "The matrix also carries a gate. Any option scoring one or two on support certainty isn't a candidate until IBM answers in writing. "
  "Keep it visible, to show what a yes from IBM would change. "
  "A question we often hear: and if our strategy is to leave ORACLE? "
  "Then raise the weights for alignment and licence position, and rescore. DB2U or DB2 on EC2 come first. "
  "Record the result in an architecture decision record, with IBM's answers attached.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "window", "title": "Decision matrix: weights (synthetic example)", "w": 1000, "end": "ORACLE on RDS scores", "rows": [
        {"t": "IBM support certainty 25%", "b": "Gate: a score of 1 or 2 is not a candidate", "s": "navy", "at": "Support certainty carries a quarter"},
        {"t": "Migration effort from current source 20%", "at": "migration effort a fifth"},
        {"t": "HA and DR fit 15% · operational effort 10%", "at": "disaster recovery fit, operational effort"},
        {"t": "Licence 10% · IBM tooling and SaaS 8% · reporting 7% · skills 5%", "at": "alignment with IBM tooling, reporting options and skills"}],
      "side": [
        {"t": "Weights first", "b": "Agreed before anyone scores", "at": "Agree the weights before anyone scores"},
        {"t": "Score 1 to 5", "b": "Evidence for every number", "at": "with evidence for every number"},
        {"t": "Example", "b": "ORACLE source · small DBA team · 1-hour recovery objective", "s": "blue", "at": "runs ORACLE today"}]},
     {"kind": "window", "title": "Weighted scores (synthetic example)", "w": 1000, "start": "ORACLE on RDS scores", "end": "A question we often hear", "rows": [
        {"t": "ORACLE on RDS  3.73  ·  ORACLE on EC2  3.69", "b": "Lead because the source is ORACLE", "s": "green", "at": "ORACLE on RDS scores"},
        {"t": "DB2U on ROSA  3.46  ·  DB2 on EC2  3.38", "s": "blue", "at": "DB2U follows"},
        {"t": "Amazon RDS for DB2  2.98", "b": "Dimmed by the gate until IBM answers", "s": "amber", "at": "The matrix also carries a gate"},
        {"t": "SQL SERVER on RDS  2.49", "b": "Dimmed by the gate until IBM answers", "s": "amber", "at": "isn't a candidate until IBM answers in writing"}],
      "side": [
        {"t": "The gate", "b": "Support certainty 1 or 2 = not a candidate", "s": "red", "at": "Any option scoring one or two"},
        {"t": "Keep it visible", "b": "Shows what a yes from IBM would change", "s": "navy", "at": "Keep it visible"}]},
     q("And if our strategy is to leave ORACLE?", "if our strategy is to leave ORACLE",
       "Raise alignment and licence weights, rescore, record the decision with IBM's answers")]}},

 {"id": "08", "chapter": "Tooling Gaps and the SaaS Question", "bar": "Tooling and SaaS", "narration":
  "If you do head for DB2, know the tooling gap. AWS DMS has no ORACLE or SQL SERVER to DB2 path. "
  "The sound approach is an empty Maximo schema on DB2 at the same version, your configuration applied, "
  "then the data reloaded table by table, and sequences reset. "
  "Don't use DB2's ORACLE compatibility mode as a shortcut: IBM doesn't officially support it for Maximo. "
  "One question settles everything early. Are you heading for Maximo Application Suite as a Service? "
  "AWS guidance says the database must then be supplied in DB2 format. Choosing ORACLE or SQL SERVER now only postpones the conversion. "
  "We don't quote prices. Ask every vendor how standbys and test copies are counted, check ORACLE's cloud licensing rules, "
  "and confirm what the DB2 entitlement covers before anything is sized.",
  "visual": {"kind": "multi", "scenes": [
     {"kind": "flow", "heading": "The route to DB2 on AWS", "end": "One question settles everything early", "nodes": [
        {"t": "AWS DMS", "b": "No ORACLE or SQL SERVER to DB2 path", "s": "red", "at": "AWS DMS has no ORACLE or SQL SERVER to DB2 path"},
        {"t": "Empty Maximo schema", "b": "On DB2, same version", "s": "blue", "at": "an empty Maximo schema on DB2"},
        {"t": "Configuration", "b": "Applied first", "s": "blue", "at": "your configuration applied"},
        {"t": "ETL reload", "b": "Table by table · reset MAXSEQUENCE", "s": "green", "at": "the data reloaded table by table"},
        {"t": "No compatibility mode", "b": "Not officially supported for Maximo", "s": "red", "at": "compatibility mode as a shortcut"}]},
     {"kind": "cards", "heading": "The SaaS question and cost drivers", "start": "One question settles everything early", "cols": 2, "items": [
        {"t": "Maximo Application Suite as a Service?", "b": "Yes: the database must be supplied as DB2", "s": "navy", "at": "Are you heading for Maximo Application Suite as a Service"},
        {"t": "ORACLE or SQL SERVER now", "b": "Only postpones the conversion", "s": "amber", "at": "only postpones the conversion"},
        {"t": "No prices quoted", "b": "Instance size · standbys · storage performance · backups · rehearsals · people", "at": "We don't quote prices"},
        {"t": "Licences", "b": "Standbys and test copies · ORACLE cloud rules · DB2 entitlement", "s": "amber", "at": "how standbys and test copies are counted"}]}]}},

 {"id": "09", "chapter": "Takeaways", "narration":
  "A multi-zone cluster isn't a multi-zone database, and a blog post isn't a support statement. "
  "Same engine, new home is usually the lowest risk, if IBM confirms it. "
  "Test the loss of a zone, not just a pod. And decide with IBM's written answers and real quotes.",
  "visual": {"kind": "cards", "heading": "Three takeaways", "items": [
     {"t": "Same engine, new home", "b": "If IBM confirms it", "s": "blue", "at": "Same engine, new home is usually the lowest risk"},
     {"t": "Test the zone, not the pod", "b": "A multi-zone cluster isn't a multi-zone database", "s": "amber", "at": "Test the loss of a zone"},
     {"t": "Decide with IBM's answers", "b": "And real quotes", "s": "green", "at": "decide with IBM's written answers"}]}},

 end_sec("10", 6,
  "The full guide, with the comparison table, decision tree, matrix and selection checklist, is at www.scaitechs.com, in Guides. "
  "For the Azure view of the same decision, watch episode five. "
  "Next in the series, episode seven: choosing the right platform for Maximo Application Suite 9.2. "
  "Thanks for watching. The voice in this video is AI-generated, and the examples are synthetic.", title=TITLE),
]
add_disclaimer(EP)
